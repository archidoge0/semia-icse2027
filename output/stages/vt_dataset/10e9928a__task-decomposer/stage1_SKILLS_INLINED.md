---
name: task-decomposer
description: Decomposes complex user requests into executable subtasks, identifies required capabilities, searches for existing skills at skills.sh, and creates new skills when no solution exists. This skill should be used when the user submits a complex multi-step request, wants to automate workflows, or needs help breaking down large tasks into manageable pieces.
---

# Task Decomposer & Skill Generator

This skill helps decompose complex user requests into executable subtasks, identify required capabilities for each task, search for existing skills from the open skills ecosystem, and automatically create new skills when no existing solution is available.

## Core Workflow

```
User Request → Task Decomposition → Capability Identification → Skill Search → Gap Analysis → Skill Creation → Execution Plan
```

## Phase 1: Task Analysis & Decomposition

When receiving a user request, follow these steps:

### Step 1: Understand User Intent

Analyze the request to identify:
- **Core objective**: What is the end goal?
- **Domains involved**: What areas of expertise are needed?
- **Trigger mechanism**: One-time, scheduled, or event-driven?

Example analysis:
```
User Input: "Help me get email summaries every morning and send them to Slack"

Analysis:
- Core objective: Automated email digest delivery to Slack
- Domains: Email access, content summarization, messaging
- Trigger: Scheduled (daily morning)
```

### Step 2: Decompose into Atomic Tasks

Break down the complex task into minimal executable units:

```yaml
Task Decomposition:
  - task_id: 1
    name: "Access and retrieve email list"
    type: "data_retrieval"
    input: "Email credentials/session"
    output: "List of emails with metadata"
    dependencies: []
    
  - task_id: 2
    name: "Extract key information from emails"
    type: "data_extraction"
    input: "Email list"
    output: "Structured email data"
    dependencies: [1]
    
  - task_id: 3
    name: "Generate email summary"
    type: "content_generation"
    input: "Structured email data"
    output: "Formatted summary text"
    dependencies: [2]
    
  - task_id: 4
    name: "Send message to Slack"
    type: "message_delivery"
    input: "Summary text, Slack webhook/token"
    output: "Delivery confirmation"
    dependencies: [3]
    
  - task_id: 5
    name: "Configure scheduled execution"
    type: "scheduling"
    input: "Workflow script, schedule config"
    output: "Active scheduled job"
    dependencies: [4]
```

## Phase 2: Capability Identification

Map each subtask to a capability type from the universal capability taxonomy.

### Universal Capability Types

| Capability | Description | Search Keywords |
|------------|-------------|-----------------|
| `browser_automation` | Web navigation, interaction, scraping | browser, selenium, puppeteer, playwright, scrape |
| `web_search` | Internet search and information retrieval | search, google, bing, duckduckgo |
| `api_integration` | Third-party API communication | api, rest, graphql, webhook, {service-name} |
| `data_extraction` | Parse and extract structured data | parse, extract, scrape, ocr, pdf |
| `data_transformation` | Convert, clean, transform data | transform, convert, format, clean, etl |
| `content_generation` | Create text, images, or other content | generate, write, create, summarize, translate |
| `file_operations` | Read, write, manipulate files | file, read, write, csv, excel, json, pdf |
| `message_delivery` | Send notifications or messages | notify, send, email, slack, discord, telegram |
| `scheduling` | Time-based task execution | schedule, cron, timer, daily, weekly |
| `authentication` | Identity and access management | auth, oauth, login, token, credentials |
| `database_operations` | Database CRUD operations | database, sql, mongodb, query, store |
| `code_execution` | Run scripts or programs | execute, run, script, shell, python |
| `version_control` | Git and code repository operations | git, github, gitlab, commit, pr, review |
| `testing` | Automated testing and QA | test, jest, pytest, e2e, unit |
| `deployment` | Application deployment and CI/CD | deploy, docker, kubernetes, ci-cd, release |
| `monitoring` | System and application monitoring | monitor, alert, log, metrics, health |

### Capability Identification Process

For each subtask:
1. Analyze the task description and requirements
2. Match to one or more capability types
3. Generate search keywords for skill discovery

Example:
```yaml
Task: "Send message to Slack"
Capability: message_delivery
Search Keywords: ["slack", "notification", "message", "webhook"]
```

## Phase 3: Skill Search

Use the Skills CLI to search for existing skills at https://skills.sh/

### Search Process

For each capability need, search using relevant keywords:

```bash
# Search for skills matching the capability
npx skills find <keyword>

# Examples:
npx skills find slack notification
npx skills find browser automation
npx skills find pdf extract
npx skills find github api
```

### Evaluate Search Results

When results are returned:
```
Install with npx skills add <owner/repo@skill>

owner/repo@skill-name
└ https://skills.sh/owner/repo/skill-name
```

Evaluate each result for:
- **Relevance**: Does it match the required capability?
- **Completeness**: Does it cover all needed functionality?
- **Quality**: Is it well-documented and maintained?

### Generate Capability Mapping

```yaml
Capability Mapping:
  - task_id: 1
    capability: browser_automation
    search_query: "browser email automation"
    found_skills:
      - name: "anthropic/claude-skills@browser-use"
        url: "https://skills.sh/anthropic/claude-skills/browser-use"
        match_score: high
    recommendation: "Install browser-use skill"
    
  - task_id: 4
    capability: message_delivery
    search_query: "slack notification"
    found_skills: []
    recommendation: "Create new skill: slack-notification"
```

## Phase 4: Gap Analysis

Identify tasks without matching skills:

### Built-in Capabilities (No Skill Needed)

These capabilities are typically handled by the agent's native abilities:
- `content_generation` - LLM's native text generation
- `data_transformation` - Basic data manipulation via code
- `code_execution` - Direct script execution
- `scheduling` - System-level cron/scheduler configuration

### Skills Required

For capabilities without built-in support, determine:
1. **Skill exists**: Install from skills.sh
2. **Skill not found**: Create new skill

## Phase 5: Skill Creation

When no existing skill matches a required capability, create a new skill.

### Skill Creation Process

1. **Define scope**: Determine what the skill should do
2. **Design interface**: Define inputs, outputs, and usage patterns
3. **Create SKILL.md**: Write the skill definition file
4. **Add resources**: Include scripts, references, or assets as needed

### Skill Template

```markdown
---
name: {skill-name}
description: {Clear description of what the skill does and when to use it. Written in third person.}
---

# {Skill Title}

{Brief introduction explaining the skill's purpose.}

## When to Use

{Describe scenarios when this skill should be triggered.}

## Prerequisites

{List any required installations, configurations, or credentials.}

## Usage

{Detailed usage instructions with examples.}

### Basic Usage

```bash
{Basic command or code example}
```

### Advanced Usage

{More complex examples and options.}

## Configuration

{Any configuration options or environment variables.}

## Examples

### Example 1: {Use Case}

{Step-by-step example with code.}

## Troubleshooting

{Common issues and solutions.}
```

### Initialize New Skill

```bash
# Create skill using the skills CLI
npx skills init <skill-name>

# Or manually create the structure:
# skill-name/
# ├── SKILL.md (required)
# ├── scripts/ (optional)
# ├── references/ (optional)
# └── assets/ (optional)
```

## Phase 6: Generate Execution Plan

Compile all information into a structured execution plan:

```yaml
Execution Plan:
  title: "{Task Description}"
  
  prerequisites:
    - "{Prerequisite 1}"
    - "{Prerequisite 2}"
  
  skills_to_install:
    - skill: "owner/repo@skill-name"
      command: "npx skills add owner/repo@skill-name -g -y"
      url: "https://skills.sh/owner/repo/skill-name"
  
  skills_to_create:
    - name: "{new-skill-name}"
      capability: "{capability_type}"
      description: "{What it does}"
  
  execution_steps:
    - step: 1
      task: "{Task name}"
      skill: "{skill-name | built-in}"
      action: "{Specific action to take}"
      
    - step: 2
      task: "{Task name}"
      skill: "{skill-name | built-in}"
      action: "{Specific action to take}"
  
  verification:
    - "{How to verify step 1 succeeded}"
    - "{How to verify step 2 succeeded}"
```

## Task Decomposition Principles

### Principle 1: Atomicity
Each subtask should be the minimal executable unit with clear input and output.

### Principle 2: Independence
Minimize dependencies between tasks to allow parallel execution where possible.

### Principle 3: Verifiability
Each task should have a clear way to verify successful completion.

### Principle 4: Reusability
Identify reusable patterns and prefer creating general-purpose skills.

### Principle 5: Single Responsibility
Each task should do one thing well.

## Output Format

Present the decomposition results in a structured format:

```
════════════════════════════════════════════════════════════════
📋 TASK DECOMPOSITION REPORT
════════════════════════════════════════════════════════════════

🎯 Original Request:
{User's original request}

────────────────────────────────────────────────────────────────
📊 SUBTASKS
────────────────────────────────────────────────────────────────
┌─────┬────────────────────────┬───────────────────┬───────────┐
│ ID  │ Task                   │ Capability        │ Status    │
├─────┼────────────────────────┼───────────────────┼───────────┤
│ 1   │ {task name}            │ {capability}      │ Found     │
│ 2   │ {task name}            │ {capability}      │ Built-in  │
│ 3   │ {task name}            │ {capability}      │ Create    │
└─────┴────────────────────────┴───────────────────┴───────────┘

────────────────────────────────────────────────────────────────
🔍 SKILL SEARCH RESULTS
────────────────────────────────────────────────────────────────
Task 1: {task name}
  Search: npx skills find {keywords}
  Found: owner/repo@skill-name
  URL: https://skills.sh/owner/repo/skill-name
  
Task 3: {task name}
  Search: npx skills find {keywords}
  Found: No matching skills
  Action: Create new skill

────────────────────────────────────────────────────────────────
🛠️ SKILLS TO CREATE
────────────────────────────────────────────────────────────────
1. {skill-name}
   Capability: {capability_type}
   Description: {what it does}

────────────────────────────────────────────────────────────────
📝 EXECUTION PLAN
────────────────────────────────────────────────────────────────
Prerequisites:
  • {prerequisite 1}
  • {prerequisite 2}

Steps:
  1. {action} using {skill}
  2. {action} using {skill}
  3. {action} using {skill}

════════════════════════════════════════════════════════════════
```

## Examples

### Example 1: Workflow Automation

**User Request:**
```
Create a workflow that monitors GitHub issues, summarizes new issues, and posts notifications to Discord
```

**Decomposition:**
```yaml
Subtasks:
  1. Monitor GitHub repository for new issues
     Capability: api_integration
     Search: "npx skills find github issues"
     
  2. Extract issue content and metadata
     Capability: data_extraction
     Status: Built-in (code)
     
  3. Generate issue summary
     Capability: content_generation
     Status: Built-in (LLM)
     
  4. Send notification to Discord
     Capability: message_delivery
     Search: "npx skills find discord notification"
     
  5. Configure webhook or polling trigger
     Capability: scheduling
     Status: Built-in (system)
```

### Example 2: Data Pipeline

**User Request:**
```
Search for AI research papers, download PDFs, extract key findings, and save to Notion
```

**Decomposition:**
```yaml
Subtasks:
  1. Search for AI research papers
     Capability: web_search
     Search: "npx skills find academic search"
     
  2. Download PDF files
     Capability: browser_automation
     Search: "npx skills find browser download"
     
  3. Extract text from PDFs
     Capability: data_extraction
     Search: "npx skills find pdf extract"
     
  4. Generate summaries of key findings
     Capability: content_generation
     Status: Built-in (LLM)
     
  5. Save to Notion database
     Capability: api_integration
     Search: "npx skills find notion"
```

## Best Practices

1. **Start with skill search**: Always check https://skills.sh/ before creating new skills
2. **Use specific search terms**: Combine capability keywords with domain terms
3. **Leverage built-in capabilities**: Don't create skills for things the agent can do natively
4. **Create reusable skills**: Design new skills to be general-purpose when possible
5. **Document thoroughly**: New skills should have clear usage instructions
6. **Verify before proceeding**: Confirm skill installation before executing tasks
7. **Handle errors gracefully**: Include fallback strategies in execution plans

## Integration with find-skills

This skill works in conjunction with the `find-skills` skill for discovering existing solutions:

```bash
# Search the skills ecosystem
npx skills find <query>

# Install a discovered skill
npx skills add <owner/repo@skill> -g -y

# Browse all available skills
# Visit: https://skills.sh/
```

## Notes

- Always search for existing skills before creating new ones
- Built-in capabilities (LLM, basic code) don't require skills
- Skill creation requires user confirmation before proceeding
- Complex workflows may need multiple skills working together

## [Additional Markdown]

### README.md

# Task Decomposer & Skill Generator

A powerful skill that helps decompose complex user requests into executable subtasks, identify required capabilities, search for existing skills from the open skills ecosystem, and automatically create new skills when no existing solution is available.

## Features

- **Task Decomposition**: Breaks down complex requests into atomic, executable subtasks
- **Capability Identification**: Maps tasks to a universal capability taxonomy
- **Skill Search**: Searches the [skills.sh](https://skills.sh/) ecosystem for existing solutions
- **Gap Analysis**: Identifies tasks without matching skills
- **Skill Creation**: Generates new skills when no existing solution is found
- **Execution Planning**: Creates structured execution plans with dependencies

## Installation

```bash
npx skills add https://github.com/clawdbot-skills/task-decomposer -g -y
```

## Core Workflow

```
User Request → Task Decomposition → Capability Identification → Skill Search → Gap Analysis → Skill Creation → Execution Plan
```

## Universal Capability Types

| Capability | Description |
|------------|-------------|
| `browser_automation` | Web navigation, interaction, scraping |
| `web_search` | Internet search and information retrieval |
| `api_integration` | Third-party API communication |
| `data_extraction` | Parse and extract structured data |
| `data_transformation` | Convert, clean, transform data |
| `content_generation` | Create text, images, or other content |
| `file_operations` | Read, write, manipulate files |
| `message_delivery` | Send notifications or messages |
| `scheduling` | Time-based task execution |
| `authentication` | Identity and access management |
| `database_operations` | Database CRUD operations |
| `code_execution` | Run scripts or programs |
| `version_control` | Git and code repository operations |
| `testing` | Automated testing and QA |
| `deployment` | Application deployment and CI/CD |
| `monitoring` | System and application monitoring |

## Usage Examples

### Example 1: Workflow Automation

**User Request:**
```
Create a workflow that monitors GitHub issues, summarizes new issues, and posts notifications to Discord
```

**Decomposition Result:**
- Monitor GitHub repository for new issues (api_integration)
- Extract issue content and metadata (built-in)
- Generate issue summary (built-in LLM)
- Send notification to Discord (message_delivery)
- Configure webhook or polling trigger (built-in)

### Example 2: Data Pipeline

**User Request:**
```
Search for AI research papers, download PDFs, extract key findings, and save to Notion
```

**Decomposition Result:**
- Search for AI research papers (web_search)
- Download PDF files (browser_automation)
- Extract text from PDFs (data_extraction)
- Generate summaries of key findings (built-in LLM)
- Save to Notion database (api_integration)

## Task Decomposition Principles

1. **Atomicity**: Each subtask should be the minimal executable unit
2. **Independence**: Minimize dependencies between tasks
3. **Verifiability**: Each task should have a clear verification method
4. **Reusability**: Prefer creating general-purpose skills
5. **Single Responsibility**: Each task should do one thing well

## Best Practices

- Always search [skills.sh](https://skills.sh/) before creating new skills
- Use specific search terms combining capability keywords with domain terms
- Leverage built-in capabilities for things the agent can do natively
- Design new skills to be general-purpose when possible
- Document new skills thoroughly with clear usage instructions
- Verify skill installation before executing tasks
- Include fallback strategies in execution plans

## Related Commands

```bash
# Search the skills ecosystem
npx skills find <query>

# Install a discovered skill
npx skills add <owner/repo@skill> -g -y

# Initialize a new skill
npx skills init <skill-name>
```

## License

MIT

### README_CN.md

# 任务分解器 & 技能生成器

一个强大的技能，帮助将复杂的用户请求分解为可执行的子任务，识别所需能力，从开放技能生态系统中搜索现有技能，并在没有现有解决方案时自动创建新技能。

## 功能特性

- **任务分解**：将复杂请求拆分为原子化、可执行的子任务
- **能力识别**：将任务映射到通用能力分类体系
- **技能搜索**：从 [skills.sh](https://skills.sh/) 生态系统中搜索现有解决方案
- **差距分析**：识别没有匹配技能的任务
- **技能创建**：在没有现有解决方案时生成新技能
- **执行规划**：创建包含依赖关系的结构化执行计划

## 安装

对话框：安装技能 https://github.com/clawdbot-skills/task-decomposer

```bash
npx skills add https://github.com/clawdbot-skills/task-decomposer -g -y
```

## 核心工作流程

```
用户请求 → 任务分解 → 能力识别 → 技能搜索 → 差距分析 → 技能创建 → 执行计划
```

## 通用能力类型

| 能力类型 | 描述 |
|----------|------|
| `browser_automation` | 网页导航、交互、数据抓取 |
| `web_search` | 互联网搜索和信息检索 |
| `api_integration` | 第三方 API 通信 |
| `data_extraction` | 解析和提取结构化数据 |
| `data_transformation` | 数据转换、清洗、变换 |
| `content_generation` | 创建文本、图像或其他内容 |
| `file_operations` | 读取、写入、操作文件 |
| `message_delivery` | 发送通知或消息 |
| `scheduling` | 基于时间的任务执行 |
| `authentication` | 身份和访问管理 |
| `database_operations` | 数据库增删改查操作 |
| `code_execution` | 运行脚本或程序 |
| `version_control` | Git 和代码仓库操作 |
| `testing` | 自动化测试和质量保证 |
| `deployment` | 应用部署和 CI/CD |
| `monitoring` | 系统和应用监控 |

## 使用示例

### 示例 1：工作流自动化

**用户请求：**
```
创建一个工作流，监控 GitHub issues，总结新 issues，并发送通知到 Discord
```

**分解结果：**
- 监控 GitHub 仓库的新 issues（api_integration）
- 提取 issue 内容和元数据（内置能力）
- 生成 issue 摘要（内置 LLM）
- 发送通知到 Discord（message_delivery）
- 配置 webhook 或轮询触发器（内置能力）

### 示例 2：数据管道

**用户请求：**
```
搜索 AI 研究论文，下载 PDF，提取关键发现，并保存到 Notion
```

**分解结果：**
- 搜索 AI 研究论文（web_search）
- 下载 PDF 文件（browser_automation）
- 从 PDF 中提取文本（data_extraction）
- 生成关键发现摘要（内置 LLM）
- 保存到 Notion 数据库（api_integration）

## 任务分解原则

1. **原子性**：每个子任务应该是最小的可执行单元
2. **独立性**：最小化任务之间的依赖关系
3. **可验证性**：每个任务应该有明确的验证方法
4. **可复用性**：优先创建通用的技能
5. **单一职责**：每个任务只做一件事

## 最佳实践

- 在创建新技能之前，始终先在 [skills.sh](https://skills.sh/) 搜索
- 使用具体的搜索词，将能力关键词与领域术语结合
- 利用内置能力处理 AI 代理本身能做的事情
- 设计新技能时尽量使其通用化
- 为新技能编写详细的文档和使用说明
- 在执行任务前验证技能安装
- 在执行计划中包含降级策略

## 相关命令

```bash
# 搜索技能生态系统
npx skills find <关键词>

# 安装发现的技能
npx skills add <owner/repo@skill> -g -y

# 初始化新技能
npx skills init <技能名称>
```

## 许可证

MIT

### assets/skill_template.md

---
name: {{SKILL_NAME}}
description: {{SKILL_DESCRIPTION}}
---

# {{SKILL_TITLE}}

{{SKILL_INTRODUCTION}}

## When to Use

This skill should be used when:

- {{USE_CASE_1}}
- {{USE_CASE_2}}
- {{USE_CASE_3}}

## Prerequisites

### Installation

```bash
{{INSTALLATION_COMMANDS}}
```

### Configuration

{{CONFIGURATION_STEPS}}

## Usage

### Basic Usage

```bash
{{BASIC_USAGE_EXAMPLE}}
```

### Parameters

| Parameter | Description | Required | Default |
|-----------|-------------|----------|---------|
| {{PARAM_1}} | {{PARAM_1_DESC}} | {{REQUIRED}} | {{DEFAULT}} |
| {{PARAM_2}} | {{PARAM_2_DESC}} | {{REQUIRED}} | {{DEFAULT}} |

### Advanced Usage

{{ADVANCED_USAGE}}

## Examples

### Example 1: {{EXAMPLE_1_TITLE}}

{{EXAMPLE_1_DESCRIPTION}}

```bash
{{EXAMPLE_1_CODE}}
```

### Example 2: {{EXAMPLE_2_TITLE}}

{{EXAMPLE_2_DESCRIPTION}}

```bash
{{EXAMPLE_2_CODE}}
```

## Integration

This skill can be combined with:

- {{RELATED_SKILL_1}}: {{INTEGRATION_DESCRIPTION_1}}
- {{RELATED_SKILL_2}}: {{INTEGRATION_DESCRIPTION_2}}

## Troubleshooting

### {{ISSUE_1}}

{{SOLUTION_1}}

### {{ISSUE_2}}

{{SOLUTION_2}}

## Notes

- {{NOTE_1}}
- {{NOTE_2}}

### references/capability_types.md

# Universal Capability Types Reference

This document defines the standard capability types used for task decomposition and skill matching.

## Capability Taxonomy

### 1. Browser Automation (`browser_automation`)

**Description:** Automated interaction with web pages including navigation, clicking, form filling, and data extraction.

**Common Use Cases:**
- Login to websites
- Fill and submit forms
- Extract data from web pages
- Take screenshots
- Automate repetitive web tasks

**Search Keywords:**
```
browser, selenium, puppeteer, playwright, scrape, automation, web, navigate, click, form
```

**Example Search Queries:**
```bash
npx skills find browser automation
npx skills find web scraping
npx skills find puppeteer
```

---

### 2. Web Search (`web_search`)

**Description:** Search the internet for information using search engines.

**Common Use Cases:**
- Find documentation
- Research topics
- Get current news
- Find resources and links

**Search Keywords:**
```
search, google, bing, duckduckgo, web search, internet, query
```

**Example Search Queries:**
```bash
npx skills find web search
npx skills find duckduckgo
npx skills find search engine
```

---

### 3. API Integration (`api_integration`)

**Description:** Communicate with third-party services via REST, GraphQL, or other APIs.

**Common Use Cases:**
- GitHub operations
- Notion database management
- Cloud service integration
- SaaS platform automation

**Search Keywords:**
```
api, rest, graphql, webhook, integration, {service-name}
```

**Example Search Queries:**
```bash
npx skills find github api
npx skills find notion integration
npx skills find stripe
npx skills find twitter api
```

---

### 4. Data Extraction (`data_extraction`)

**Description:** Parse and extract structured data from various sources.

**Common Use Cases:**
- PDF text extraction
- HTML parsing
- OCR from images
- JSON/XML parsing

**Search Keywords:**
```
parse, extract, scrape, ocr, pdf, html, xml, json, regex
```

**Example Search Queries:**
```bash
npx skills find pdf extract
npx skills find ocr
npx skills find html parser
```

---

### 5. Data Transformation (`data_transformation`)

**Description:** Convert, clean, and transform data between formats.

**Common Use Cases:**
- Format conversion (CSV to JSON)
- Data cleaning and normalization
- Schema transformation
- ETL operations

**Search Keywords:**
```
transform, convert, format, clean, etl, migrate, normalize
```

**Example Search Queries:**
```bash
npx skills find data transform
npx skills find csv json
npx skills find etl
```

---

### 6. Content Generation (`content_generation`)

**Description:** Create text, images, or other content. Often handled by LLM natively.

**Common Use Cases:**
- Text summarization
- Translation
- Writing assistance
- Image generation

**Search Keywords:**
```
generate, write, create, summarize, translate, content, ai
```

**Note:** Most content generation is handled by the agent's native LLM capabilities. Search for skills only when specialized generation is needed.

---

### 7. File Operations (`file_operations`)

**Description:** Read, write, and manipulate files in various formats.

**Common Use Cases:**
- Read/write text files
- Process CSV/Excel files
- Handle JSON/YAML configuration
- File compression/decompression

**Search Keywords:**
```
file, read, write, csv, excel, json, yaml, zip, compress
```

**Example Search Queries:**
```bash
npx skills find excel
npx skills find csv process
npx skills find file management
```

---

### 8. Message Delivery (`message_delivery`)

**Description:** Send notifications or messages to external services.

**Common Use Cases:**
- Slack notifications
- Email sending
- Discord messages
- SMS/push notifications

**Search Keywords:**
```
notify, send, email, slack, discord, telegram, sms, push, message
```

**Example Search Queries:**
```bash
npx skills find slack notification
npx skills find discord bot
npx skills find email send
npx skills find telegram
```

---

### 9. Scheduling (`scheduling`)

**Description:** Configure time-based task execution.

**Common Use Cases:**
- Daily scheduled tasks
- Periodic automation
- Cron job configuration
- Timer-based triggers

**Search Keywords:**
```
schedule, cron, timer, daily, weekly, periodic, automation
```

**Note:** Scheduling is typically handled by system-level tools (cron, Task Scheduler). Skills may provide wrapper functionality.

---

### 10. Authentication (`authentication`)

**Description:** Handle identity verification and access management.

**Common Use Cases:**
- OAuth flows
- API key management
- Session handling
- Credential storage

**Search Keywords:**
```
auth, oauth, login, token, credentials, sso, identity
```

**Example Search Queries:**
```bash
npx skills find oauth
npx skills find authentication
```

---

### 11. Database Operations (`database_operations`)

**Description:** Interact with databases for data storage and retrieval.

**Common Use Cases:**
- SQL queries
- NoSQL operations
- Data persistence
- Database migrations

**Search Keywords:**
```
database, sql, mysql, postgres, mongodb, redis, query, storage
```

**Example Search Queries:**
```bash
npx skills find database
npx skills find mongodb
npx skills find sql
```

---

### 12. Code Execution (`code_execution`)

**Description:** Execute scripts, programs, or shell commands.

**Common Use Cases:**
- Run Python scripts
- Execute shell commands
- Process automation
- Build operations

**Search Keywords:**
```
execute, run, script, shell, python, node, bash
```

**Note:** Basic code execution is a built-in capability. Skills provide specialized runtime environments.

---

### 13. Version Control (`version_control`)

**Description:** Manage code repositories and version control operations.

**Common Use Cases:**
- Git operations
- PR/MR management
- Code review automation
- Repository management

**Search Keywords:**
```
git, github, gitlab, bitbucket, commit, pr, merge, review
```

**Example Search Queries:**
```bash
npx skills find github
npx skills find git automation
npx skills find pr review
```

---

### 14. Testing (`testing`)

**Description:** Automated testing and quality assurance.

**Common Use Cases:**
- Unit testing
- Integration testing
- E2E testing
- Test generation

**Search Keywords:**
```
test, jest, pytest, playwright, cypress, e2e, unit, qa
```

**Example Search Queries:**
```bash
npx skills find testing
npx skills find playwright
npx skills find e2e
```

---

### 15. Deployment (`deployment`)

**Description:** Application deployment and CI/CD operations.

**Common Use Cases:**
- Docker operations
- Cloud deployment
- CI/CD pipelines
- Release management

**Search Keywords:**
```
deploy, docker, kubernetes, k8s, ci-cd, aws, vercel, release
```

**Example Search Queries:**
```bash
npx skills find deploy
npx skills find docker
npx skills find vercel
```

---

### 16. Monitoring (`monitoring`)

**Description:** System and application monitoring and alerting.

**Common Use Cases:**
- Health checks
- Log analysis
- Performance monitoring
- Alert configuration

**Search Keywords:**
```
monitor, alert, log, metrics, health, observability, apm
```

**Example Search Queries:**
```bash
npx skills find monitoring
npx skills find alerts
npx skills find logging
```

---

## Built-in vs Skill-Required Capabilities

### Built-in Capabilities (No Skill Needed)

These capabilities are typically handled by the agent's native abilities:

| Capability | Native Support |
|------------|----------------|
| `content_generation` | LLM text generation |
| `data_transformation` | Code-based manipulation |
| `code_execution` | Direct script execution |
| `scheduling` | System cron/scheduler |

### Usually Requires Skills

| Capability | Why Skill Needed |
|------------|------------------|
| `browser_automation` | Requires browser driver |
| `api_integration` | Service-specific logic |
| `data_extraction` | Format-specific parsers |
| `message_delivery` | Platform authentication |

---

## Capability Mapping Examples

### Email Digest to Slack

```yaml
Tasks:
  - Access emails → browser_automation
  - Extract content → data_extraction (built-in)
  - Generate summary → content_generation (built-in)
  - Send to Slack → message_delivery
```

### GitHub Issue Monitor

```yaml
Tasks:
  - Poll GitHub API → api_integration
  - Parse issue data → data_extraction (built-in)
  - Generate summary → content_generation (built-in)
  - Post notification → message_delivery
  - Schedule polling → scheduling (built-in)
```

### PDF Report Generator

```yaml
Tasks:
  - Extract PDF text → data_extraction
  - Transform data → data_transformation (built-in)
  - Generate report → content_generation (built-in)
  - Save to database → database_operations
```

---

## Search Strategy

### 1. Direct Capability Search
```bash
npx skills find {capability_keyword}
```

### 2. Service-Specific Search
```bash
npx skills find {service_name}
```

### 3. Combined Search
```bash
npx skills find {capability} {domain}
# Example: npx skills find automation email
```

### 4. Browse Categories at skills.sh
Visit https://skills.sh/ to browse available skills by category.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "10e9928a",
  "slug": "task-decomposer",
  "displayName": "Decomposes complex user requests into executable subtasks, identifies required capabilities, searches for existing skills at skills.sh, and creates new skills when no solution exists. This skill should be used when the user submits a complex multi-step request, wants to automate workflows, or needs help breaking down large tasks into manageable pieces.",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770134122240,
    "commit": "https://github.com/clawdbot/skills/commit/a1231f2647060d8e31b17b7aa586d802bbdf0602"
  },
  "history": []
}
```

