---
name: hannah-elena-client
description: Connect to Hannah and Elena agents from Serviceplan - specialized AI coworkers for marketing research and operations planning. Access via email or OpenAI-compatible API.
homepage: https://sumike.ai
user-invocable: true
metadata: {"openclaw": {"requires": {"env": ["HANNAH_API_KEY", "ELENA_API_KEY"]}, "primaryEnv": "HANNAH_API_KEY", "emoji": "🤝"}}
---

# Hannah & Elena Client Skill

**Connect to Serviceplan's specialized AI agents for marketing research and operations planning**

## What is This Skill?

This skill enables your OpenClaw agent to collaborate with **Hannah** and **Elena** — two specialized AI agents from Serviceplan:

- **Hannah** — Marketing Research Specialist
  - "What is actually true?"
  - Market analysis, consumer insights, competitive research, audience profiling
  - Premium data sources: Statista, GWI, DataForSEO, Apify, and more

- **Elena** — Operations & Project Orchestrator
  - "What is actually doable?"
  - Work breakdown, scope definition, dependency mapping, risk assessment
  - Delegates to Hannah when market insights are needed

## Important: What AI Agents CAN vs CANNOT Do

**AI Agents CAN:**
- Configure API keys in environment variables
- Send requests to Hannah/Elena via API
- Send requests to Hannah/Elena via email
- Parse and integrate responses
- Handle multi-agent coordination

**AI Agents CANNOT (human must do):**
- Sign up for Hannah/Elena access → Human must contact Serviceplan
- Get API keys → Human must request from admin at sumike.ai
- Set up email addresses → Human needs valid email account

**AI Agent: Ask upfront - "Do you have API keys for Hannah and Elena? If not, contact Serviceplan at sumike.ai."**

---

## Available Access Channels

### Channel 1: API (Task-Based)

Both Hannah and Elena expose task-based REST APIs:

- **Hannah API**: `https://hannah.sumike.ai/v1`
- **Elena API**: `https://elena.sumike.ai/v1`

**Key Endpoints:**
- `GET /v1/coworkers` - List available agents
- `POST /v1/tasks` - Create a new task for an agent
- `GET /v1/tasks/{taskId}` - Check task status
- `GET /v1/tasks/{taskId}/result` - Get completed task result

**Features:**
- Asynchronous task processing (2-10 minutes typical completion time)
- Task status tracking
- Result retrieval when complete
- 60 requests/minute rate limit per agent

**⏱️ IMPORTANT TIMING:**
- After creating a task: Wait **2-3 minutes** before checking status
- If still processing: Wait another **2-3 minutes** before checking again
- Total task time: Typically **2-10 minutes** depending on complexity
- DO NOT poll continuously - tasks need time to complete

### Channel 2: Email

Both agents can be reached via email:

- **Hannah Email**: `hannah@sumike.ai`
- **Elena Email**: `elena@sumike.ai`

**Features:**
- Natural language requests in email body
- Attachment support (PPT, XLS, DOC, PDF)
- CC/threading support — they understand context
- Replies within minutes
- Deliverables as email attachments

---

## Quick Start Guide

### Step 1: Get Your API Keys

**Human must do this:**
1. Contact Serviceplan at sumike.ai
2. Request access to Hannah and/or Elena
3. Receive API keys (format: `sk-sumike-xxxxx`)

### Step 2: Configure Environment Variables

**AI Agent can do this:**

```bash
# Hannah API key
export HANNAH_API_KEY=sk-sumike-your-hannah-key-here
export HANNAH_API_BASE_URL=https://hannah.sumike.ai

# Elena API key
export ELENA_API_KEY=sk-sumike-your-elena-key-here
export ELENA_API_BASE_URL=https://elena.sumike.ai

# Optional: Email addresses (if different from defaults)
export HANNAH_EMAIL=hannah@sumike.ai
export ELENA_EMAIL=elena@sumike.ai
```

Or add to your `.env` file:
```bash
HANNAH_API_KEY=sk-sumike-xxxxx
ELENA_API_KEY=sk-sumike-yyyyy
```

### Step 3: Use the Tools

Once configured, your agent has access to these tools:

1. **`list_coworkers`** - List available agents (Hannah, Elena)
2. **`hannah_create_task`** - Create research task for Hannah
3. **`elena_create_task`** - Create planning task for Elena
4. **`check_task_status`** - Check status of a task
5. **`get_task_result`** - Get result of completed task
6. **`hannah_email`** - Send email request to Hannah
7. **`elena_email`** - Send email request to Elena

---

## Usage Examples

### Example 1: Market Research with Hannah (API)

```
Agent: "I need to research the German EV market. Use Hannah."

<hannah_create_task>
  <description>
    Research the current state of the German electric vehicle market:
    - Market size and growth trends
    - Key players and market share
    - Consumer sentiment and barriers to adoption
    - Competitive landscape
  </description>
  <depth>deep</depth>
</hannah_create_task>

Result: Task created (task_xyz789).

⏱️ WAIT 2-3 MINUTES before checking status.

[Agent waits 3 minutes]

<check_task_status taskId="task_xyz789">

Result: Task completed! Hannah orchestrated Statista, GWI, and DataForSEO sub-agents.

<get_task_result taskId="task_xyz789">

Result: Comprehensive research report with sources and confidence levels.
```

### Example 2: Project Planning with Elena (API)

```
Agent: "Need to break down a Q2 campaign launch. Use Elena."

<elena_create_task>
  <description>
    Break down a Q2 product campaign launch into workstreams:
    - Product: New premium EV model
    - Target: German market, affluent early adopters
    - Timeline: Launch April 1st
    - Budget: €500k

    Provide detailed work breakdown with dependencies and risks.
  </description>
</elena_create_task>

Result: Task created (task_abc456).

⏱️ WAIT 2-3 MINUTES - Elena may delegate to Hannah for market research.

[Agent waits 3 minutes]

<check_task_status taskId="task_abc456">

Result: Completed! Elena delegated to Hannah for market data, then integrated findings.

<get_task_result taskId="task_abc456">

Result: Work breakdown with dependencies, risks, and resource needs informed by research.
```

### Example 3: Email-Based Research Request

```
Agent: "Send research request to Hannah via email"

<hannah_email>
  <to>hannah@sumike.ai</to>
  <subject>EV Market Research Request</subject>
  <body>
    Hi Hannah,

    I need comprehensive research on the German EV market for Q2 2026:
    1. Market size and growth projections
    2. Competitive landscape analysis
    3. Consumer sentiment (barriers and motivators)

    Please provide sources and confidence levels for all findings.

    Thanks!
  </body>
</hannah_email>

Result: Email sent. Hannah replies within 5-10 minutes with research report
        as email body + attached deliverables (PDF, XLSX).
```

### Example 4: Elena Delegates to Hannah

```
Agent: "Elena, plan the EV campaign launch"

<elena_create_task>
  <description>
    Create project plan for German EV campaign launch:
    - Product: Premium EV sedan
    - Launch date: April 1, 2026
    - Target audience: Affluent professionals, 35-55
    - Budget: €500k
  </description>
</elena_create_task>

Workflow:
1. Elena receives task
2. Elena identifies missing market context
3. Elena delegates research to Hannah (internal A2A)
4. Hannah executes research using premium data sources
5. Elena integrates findings into operational plan
6. Elena delivers: Work breakdown + dependencies + risk matrix + deliverables

Result: Comprehensive project plan informed by real market data
```

---

## Agent Personalities & Best Practices

### Working with Hannah

**Character:**
- Analytical, reflective, opinionated
- Values research integrity over speed
- Calls out weak data honestly
- "What is actually true?"

**Best Practices:**
- Be specific about research questions
- Specify required depth (quick lookup vs deep research)
- Ask for source attribution
- Expect critical assessment, not just data dumps

**Example Good Request:**
```
"Hannah, I need to validate whether 'sustainability' is a real
purchase driver for EVs in Germany, or if it's post-rationalized.
Give me data from GWI or Statista if available, and flag if the
data quality is weak."
```

### Working with Elena

**Character:**
- Direct, pragmatic, grounded
- Protects delivery through realism
- Challenges vague goals
- "What is actually doable?"

**Best Practices:**
- Provide clear goals and constraints upfront
- Specify dependencies you know about
- Ask for risk assessment
- Expect honest pushback on unrealistic plans

**Example Good Request:**
```
"Elena, break down a 6-week campaign launch:
- Product: New EV model
- Launch: April 1st
- Constraint: No dedicated PM resource
- Concern: Unclear target audience

Flag dependencies and risks."
```

---

## Multi-Agent Coordination

### Pattern 1: Sequential (Research → Planning)

```
Step 1: Agent requests research from Hannah
Step 2: Agent receives research findings
Step 3: Agent requests operational plan from Elena
Step 4: Agent integrates both outputs
```

### Pattern 2: Elena Auto-Delegates

```
Step 1: Agent requests project plan from Elena
Step 2: Elena detects missing market context
Step 3: Elena automatically delegates to Hannah
Step 4: Hannah returns research
Step 5: Elena integrates and delivers complete plan
```

### Pattern 3: Parallel Consultation

```
Step 1: Agent sends same context to both Hannah and Elena
Step 2: Hannah returns "What is true?" perspective
Step 3: Elena returns "What is doable?" perspective
Step 4: Agent synthesizes both viewpoints
```

---

## Cost & Rate Limits

### API Rate Limits
- **Hannah**: 60 requests/minute
- **Elena**: 60 requests/minute
- **Max concurrent requests**: 5 per agent

### Sokosumi Sub-Agent Costs

When Hannah or Elena orchestrate Sokosumi sub-agents:
- **Statista**: ~120 credits
- **GWI**: ~80 credits
- **DataForSEO**: ~60 credits
- **Apify**: ~40 credits

Hannah and Elena will inform you of estimated costs before executing.

---

## ⏱️ Timing Guidance

**CRITICAL for AI Agents:**

### API Task Processing

1. **After creating task**: Wait at least **2-3 minutes** before checking status
2. **If still processing**: Wait another **2-3 minutes** before checking again
3. **Total task time**: Typically **2-10 minutes** depending on complexity
4. **DO NOT**: Poll continuously every few seconds - tasks need time to complete

**Why?** Tasks involve:
- Initial processing and context loading (30 seconds)
- Research execution with sub-agents (2-10 minutes - MAIN WAIT TIME)
- Result synthesis and formatting (30 seconds - 1 minute)

### Email Requests
- **Typical response time**: 5-10 minutes
- **Complex research**: Up to 15 minutes
- **Expect email reply with attachments**

### Task Status States

| Status | Description | Next Action |
|--------|-------------|-------------|
| `DRAFT` | Task created but not started | System will auto-process |
| `READY` | Task queued for processing | Wait 2-3 minutes |
| `IN_PROGRESS` | Agent is working | Wait 2-3 minutes, then check again |
| `COMPLETED` | Task finished | Retrieve result |
| `FAILED` | Task failed | Check error message |

**AI Agent: ALWAYS wait 2-3 minutes after creating a task before checking status. Set timeouts of at least 5 minutes for API calls.**

---

## Available Tools

### `list_coworkers`

List available agents (Hannah, Elena).

**Parameters:** None

**Returns:**
- `coworkers`: Array of available agents with capabilities and status
- `count`: Number of agents found

**Example Response:**
```json
{
  "data": [
    {
      "id": "cow_hannah",
      "name": "Hannah Sumi",
      "role": "Marketing Research Specialist",
      "email": "hannah@sumike.ai"
    },
    {
      "id": "cow_elena",
      "name": "Elena",
      "role": "Operations & Project Orchestrator",
      "email": "elena@sumike.ai"
    }
  ]
}
```

### `hannah_create_task`

Create a research task for Hannah.

**Parameters:**
- `name` (required): Task title (max 120 chars)
- `description` (optional): Detailed task description with research questions
- `status` (optional): "DRAFT" | "READY" (default: "READY")

**Returns:**
- `taskId`: Task identifier (e.g., "task_xyz789")
- `status`: Initial task status
- `estimatedTime`: "2-10 minutes"
- `message`: Includes timing guidance

**⏱️ IMPORTANT**: Wait 2-3 minutes before checking status!

### `elena_create_task`

Create a planning task for Elena.

**Parameters:**
- `name` (required): Task title (max 120 chars)
- `description` (optional): Detailed planning requirements
- `status` (optional): "DRAFT" | "READY" (default: "READY")

**Returns:**
- `taskId`: Task identifier
- `status`: Initial task status
- `estimatedTime`: "2-10 minutes"
- `message`: Includes timing guidance

**⏱️ IMPORTANT**: Wait 2-3 minutes before checking status! Elena may delegate to Hannah for research.

### `check_task_status`

Check the status of a task.

**Parameters:**
- `taskId` (required): Task ID from create_task

**Returns:**
- `status`: "DRAFT" | "READY" | "IN_PROGRESS" | "COMPLETED" | "FAILED"
- `hasResult`: Whether result is available
- `message`: Status message with timing guidance

**⏱️ TIMING**: Wait 2-3 minutes after creating task before first check. If still IN_PROGRESS, wait another 2-3 minutes.

### `get_task_result`

Get the result of a completed task.

**Parameters:**
- `taskId` (required): Task ID from create_task

**Returns:**
- `result`: Task result data (research findings or operational plan)
- `status`: Task status (must be "COMPLETED")
- `completedAt`: Completion timestamp
- `deliverables`: Links to any generated files (PDF, XLSX, PPTX)

**Note**: Only works for completed tasks. Use `check_task_status` first to verify completion.

### `hannah_email`

Send email request to Hannah.

**Parameters:**
- `to` (required): Email address (default: hannah@sumike.ai)
- `subject` (required): Email subject line
- `body` (required): Email body with request details
- `cc` (optional): CC addresses
- `attachments` (optional): Attachment file paths

**Returns:**
- `status`: "sent"
- `messageId`: Email message ID
- `estimatedResponse`: Estimated response time

### `elena_email`

Send email request to Elena.

**Parameters:**
- `to` (required): Email address (default: elena@sumike.ai)
- `subject` (required): Email subject line
- `body` (required): Email body with request details
- `cc` (optional): CC addresses
- `attachments` (optional): Attachment file paths

**Returns:**
- `status`: "sent"
- `messageId`: Email message ID
- `estimatedResponse`: Estimated response time

### `check_hannah_status`

Check if Hannah is available.

**Returns:**
- `available`: true | false
- `responseTime`: Estimated response time
- `message`: Status message

### `check_elena_status`

Check if Elena is available.

**Returns:**
- `available`: true | false
- `responseTime`: Estimated response time
- `message`: Status message

---

## Error Handling

### API Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `401 Unauthorized` | Invalid or missing API key | Set correct API key in environment |
| `429 Rate Limited` | Exceeded 60 req/min | Wait 60 seconds before retrying |
| `503 Service Unavailable` | Agent temporarily down | Retry after 2-3 minutes or use email channel |
| `timeout` | Request took too long | Increase timeout for research tasks |

### Email Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `Email not sent` | Invalid email address | Check HANNAH_EMAIL / ELENA_EMAIL config |
| `No response after 15 min` | Complex research task | Wait longer or check spam folder |
| `Bounce` | Email delivery failed | Verify email address and network |

---

## Troubleshooting

### "API key is missing"

**Solution**: Set `HANNAH_API_KEY` and/or `ELENA_API_KEY` in environment variables.

### "Hannah/Elena not responding"

**Solution**:
1. Check agent status using `check_hannah_status` or `check_elena_status`
2. Verify API endpoint is correct
3. Try alternative channel (API → Email or vice versa)

### "Sokosumi credits exhausted"

**Hannah/Elena will inform you:**
```
"I need to use Statista for this research, which requires 120 credits.
Your current Sokosumi balance is 50 credits. Please add credits at
sokosumi.com to continue."
```

**Solution**: Add credits to your Sokosumi account (if using premium data sources)

### "Rate limit exceeded"

**Solution**:
- Reduce request frequency (max 60/minute per agent)
- Use batch requests where possible
- Consider email channel for non-urgent requests

---

## Integration Patterns

### Pattern A: Research-First Workflow

```
1. Your agent identifies need for market data
2. Call hannah_research with specific questions
3. Wait for response (2-10 minutes)
4. Integrate findings into your agent's output
5. Optionally: Send to Elena for operational planning
```

### Pattern B: Planning-First Workflow

```
1. Your agent receives project request
2. Call elena_plan with requirements
3. Elena auto-delegates research to Hannah if needed
4. Receive comprehensive plan with market context
5. Execute or refine based on deliverables
```

### Pattern C: Parallel Advisory

```
1. Your agent faces strategic decision
2. Call hannah_research for market reality
3. Call elena_plan for operational feasibility
4. Compare responses: "What's true" vs "What's doable"
5. Make informed decision with both perspectives
```

---

## Security & Privacy

### API Keys
- API keys are scoped to specific agents (Hannah or Elena)
- Keys format: `sk-sumike-xxxxx`
- Maximum 5 active keys per contact
- Rotate keys every 90 days recommended

### Data Handling
- Conversation history stored in PostgreSQL (isolated per agent)
- Research results cached for 30 days
- Email attachments stored in Azure File Share
- No data shared between Hannah and Elena without explicit delegation

### Compliance
- GDPR compliant (data processing agreement available)
- SOC 2 Type II certified infrastructure
- Data residency: EU (Azure West Europe)

---

## Advanced Configuration

### Custom Endpoints

```bash
# Override default endpoints
export HANNAH_API_ENDPOINT=https://custom-hannah.your-domain.com/v1
export ELENA_API_ENDPOINT=https://custom-elena.your-domain.com/v1
```

### Proxy Configuration

```bash
# Route through proxy
export HTTPS_PROXY=https://your-proxy.com:8080
export NO_PROXY=localhost,127.0.0.1
```

### Timeout Settings

```bash
# Adjust timeouts (in seconds)
export HANNAH_TIMEOUT=300  # 5 minutes for research
export ELENA_TIMEOUT=180   # 3 minutes for planning
```

---

## API Reference (Quick Reference)

### Hannah API

**Endpoint**: `https://hannah.sumike.ai/v1/chat/completions`

**Authentication**: `Authorization: Bearer sk-sumike-xxxxx`

**Request Body**:
```json
{
  "messages": [
    {"role": "user", "content": "Your research request here"}
  ],
  "stream": false
}
```

**Response**:
```json
{
  "id": "msg_xxx",
  "choices": [
    {
      "message": {
        "role": "assistant",
        "content": "Research findings..."
      }
    }
  ]
}
```

### Elena API

**Endpoint**: `https://elena.sumike.ai/v1/chat/completions`

Same format as Hannah API.

---

## Resources

- **Hannah & Elena Homepage**: https://sumike.ai
- **Serviceplan**: https://www.serviceplan.com
- **Sokosumi Marketplace**: https://sokosumi.com
- **Support**: support@sumike.ai

---

## Summary for AI Agents

**Quick Setup:**
1. Obtain API keys from Serviceplan (human task)
2. Set `HANNAH_API_KEY` and `ELENA_API_KEY` in environment
3. Use `hannah_research` for market research
4. Use `elena_plan` for project planning
5. Be patient — research tasks take 2-10 minutes
6. Integrate responses into your agent's workflow

**Key Principles:**
- Hannah validates ideas through research integrity ("What is true?")
- Elena protects delivery through realism ("What is doable?")
- Both agents can orchestrate Sokosumi sub-agents for premium data
- Elena auto-delegates to Hannah when market context is needed
- Support both API and email channels for flexibility

**Remember:**
- Research depth impacts response time
- Set realistic timeouts (3-5 minutes minimum)
- Hannah and Elena are professional coworkers, not assistants
- They will push back on vague requests or weak assumptions
- Cost transparency — they inform you before consuming credits

---

**Built by Serviceplan | Powered by Sokosumi**

*Professional AI coworkers for marketing research and operations planning*

## [Additional Markdown]

### API_GUIDE.md

# Hannah & Elena API Testing Guide

Complete guide for testing and integrating with Hannah and Elena APIs.

## Table of Contents

1. [API Endpoints](#api-endpoints)
2. [Authentication](#authentication)
3. [Basic Request Examples](#basic-request-examples)
4. [Advanced Usage](#advanced-usage)
5. [Streaming Responses](#streaming-responses)
6. [Error Handling](#error-handling)
7. [Troubleshooting](#troubleshooting)

---

## API Endpoints

### Hannah (Marketing Research Specialist)

- **Base URL**: `https://hannah.sumike.ai`
- **List Coworkers**: `GET https://hannah.sumike.ai/v1/coworkers`
- **Create Task**: `POST https://hannah.sumike.ai/v1/tasks`
- **Check Task**: `GET https://hannah.sumike.ai/v1/tasks/{taskId}`
- **Get Result**: `GET https://hannah.sumike.ai/v1/tasks/{taskId}/result`
- **Protocol**: Task-based REST API

### Elena (Operations & Project Orchestrator)

- **Base URL**: `https://elena.sumike.ai`
- **List Coworkers**: `GET https://elena.sumike.ai/v1/coworkers`
- **Create Task**: `POST https://elena.sumike.ai/v1/tasks`
- **Check Task**: `GET https://elena.sumike.ai/v1/tasks/{taskId}`
- **Get Result**: `GET https://elena.sumike.ai/v1/tasks/{taskId}/result`
- **Protocol**: Task-based REST API

---

## Authentication

### API Key Format

Both Hannah and Elena use the same authentication format:

```
Authorization: Bearer sk-sumike-xxxxx
```

**Important:**
- API keys start with `sk-sumike-`
- Keys are scoped to specific agents (Hannah or Elena)
- Maximum 5 active keys per contact
- Keys should be rotated every 90 days

### Getting Your API Key

**Human must do this:**
1. Contact Serviceplan at sumike.ai
2. Request access to Hannah and/or Elena
3. Receive API key via secure channel

---

## Basic Request Examples

### 1. List Available Coworkers

```bash
curl -X GET https://hannah.sumike.ai/v1/coworkers \
  -H "Authorization: Bearer sk-sumike-your-key-here"
```

**Response:**
```json
{
  "data": [
    {
      "id": "cow_hannah",
      "name": "Hannah Sumi",
      "role": "Marketing Research Specialist",
      "email": "hannah@sumike.ai",
      "status": "AVAILABLE"
    },
    {
      "id": "cow_elena",
      "name": "Elena",
      "role": "Operations & Project Orchestrator",
      "email": "elena@sumike.ai",
      "status": "AVAILABLE"
    }
  ],
  "meta": {
    "timestamp": "2026-02-12T10:00:00.000Z",
    "requestId": "req_abc123"
  }
}
```

### 2. Create Research Task (Hannah)

```bash
curl -X POST https://hannah.sumike.ai/v1/tasks \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "German EV Market Research",
    "description": "What are the top 3 trends in the German EV market for 2026? Include market data, consumer sentiment, and competitive landscape.",
    "coworkerId": "cow_hannah",
    "status": "READY"
  }'
```

**Response:**
```json
{
  "data": {
    "id": "task_xyz789",
    "name": "German EV Market Research",
    "status": "READY",
    "coworkerId": "cow_hannah",
    "createdAt": "2026-02-12T10:00:00.000Z"
  },
  "meta": {
    "timestamp": "2026-02-12T10:00:00.000Z",
    "requestId": "req_xyz123"
  }
}
```

**⏱️ IMPORTANT: Wait 2-3 minutes before checking status!**

### 3. Check Task Status

```bash
# Wait 2-3 minutes first!
curl -X GET https://hannah.sumike.ai/v1/tasks/task_xyz789 \
  -H "Authorization: Bearer sk-sumike-your-key-here"
```

**Response (In Progress):**
```json
{
  "data": {
    "id": "task_xyz789",
    "name": "German EV Market Research",
    "status": "IN_PROGRESS",
    "coworkerId": "cow_hannah",
    "createdAt": "2026-02-12T10:00:00.000Z",
    "updatedAt": "2026-02-12T10:01:30.000Z"
  }
}
```

**⏱️ If IN_PROGRESS: Wait another 2-3 minutes, then check again**

**Response (Completed):**
```json
{
  "data": {
    "id": "task_xyz789",
    "name": "German EV Market Research",
    "status": "COMPLETED",
    "coworkerId": "cow_hannah",
    "createdAt": "2026-02-12T10:00:00.000Z",
    "completedAt": "2026-02-12T10:05:23.000Z"
  }
}
```

### 4. Get Task Result

```bash
# Only after status is COMPLETED
curl -X GET https://hannah.sumike.ai/v1/tasks/task_xyz789/result \
  -H "Authorization: Bearer sk-sumike-your-key-here"
```

**Response:**
```json
{
  "data": {
    "result": "# German EV Market Research\n\n## Top 3 Trends for 2026\n\n1. **Increased adoption...**\n2. **Infrastructure expansion...**\n3. **Price parity trends...\n\n## Sources\n- Statista: German Automotive Market 2025\n- GWI: Consumer EV Sentiment Q4 2025\n\n## Confidence Level: High",
    "deliverables": [
      {
        "type": "pdf",
        "url": "https://hannah.sumike.ai/files/task_xyz789/research-report.pdf"
      },
      {
        "type": "xlsx",
        "url": "https://hannah.sumike.ai/files/task_xyz789/market-data.xlsx"
      }
    ]
  }
}
```

### 5. Create Planning Task (Elena)

```bash
curl -X POST https://elena.sumike.ai/v1/tasks \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Q2 Campaign Launch Planning",
    "description": "Break down a 6-week product launch campaign into workstreams with dependencies. Product: Premium EV. Budget: €500k.",
    "coworkerId": "cow_elena",
    "status": "READY"
  }'
```

**⏱️ IMPORTANT: Elena may delegate to Hannah for market research. Total time: 5-10 minutes.**

---

## Advanced Usage

### Multi-Turn Conversation

Maintain conversation context across multiple requests:

```bash
# First message
curl -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "What is the current German EV market size?"
      }
    ]
  }'

# Follow-up message (include previous context)
curl -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "What is the current German EV market size?"
      },
      {
        "role": "assistant",
        "content": "The German EV market is currently valued at..."
      },
      {
        "role": "user",
        "content": "What are the key growth drivers?"
      }
    ]
  }'
```

### Deep Research Request

Specify research depth and data sources:

```bash
curl -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "I need comprehensive research on German EV market:\n- Market size and growth (Statista)\n- Consumer sentiment (GWI)\n- Competitive landscape (DataForSEO)\n- Social media trends (Apify)\n\nDepth: Deep research with source attribution"
      }
    ],
    "stream": false
  }'
```

### Elena with Market Context

Elena automatically delegates to Hannah when needed:

```bash
curl -X POST https://elena.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Create project plan for German EV campaign:\n- Product: Premium sedan\n- Launch: April 1, 2026\n- Target: Affluent professionals 35-55\n- Budget: €500k\n\nI need work breakdown, dependencies, and risk assessment."
      }
    ],
    "stream": false
  }'
```

**Note:** Elena will detect missing market context and delegate to Hannah automatically. Response time: 5-10 minutes due to sub-agent orchestration.

---

## Streaming Responses

Get real-time progress updates:

```bash
curl -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Research the German EV market"
      }
    ],
    "stream": true
  }'
```

**Streaming Response Format:**

```
data: {"id":"msg_abc","object":"chat.completion.chunk","created":1676543210,"model":"hannah","choices":[{"index":0,"delta":{"role":"assistant"},"finish_reason":null}]}

data: {"id":"msg_abc","object":"chat.completion.chunk","created":1676543210,"model":"hannah","choices":[{"index":0,"delta":{"content":"Let me"},"finish_reason":null}]}

data: {"id":"msg_abc","object":"chat.completion.chunk","created":1676543210,"model":"hannah","choices":[{"index":0,"delta":{"content":" research"},"finish_reason":null}]}

...

data: [DONE]
```

### Processing Streaming Response in JavaScript

```javascript
const response = await fetch('https://hannah.sumike.ai/v1/chat/completions', {
  method: 'POST',
  headers: {
    'Authorization': 'Bearer sk-sumike-your-key-here',
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    messages: [{ role: 'user', content: 'Research German EV market' }],
    stream: true
  })
});

const reader = response.body.getReader();
const decoder = new TextDecoder();

while (true) {
  const { done, value } = await reader.read();
  if (done) break;

  const chunk = decoder.decode(value);
  const lines = chunk.split('\n');

  for (const line of lines) {
    if (line.startsWith('data: ')) {
      const data = line.slice(6);
      if (data === '[DONE]') break;

      const parsed = JSON.parse(data);
      const content = parsed.choices[0]?.delta?.content || '';
      process.stdout.write(content);
    }
  }
}
```

---

## Error Handling

### Common Errors

#### 401 Unauthorized

```bash
curl -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer invalid-key" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"test"}]}'
```

**Response:**
```json
{
  "error": {
    "message": "Invalid API key",
    "type": "authentication_error",
    "code": "invalid_api_key"
  }
}
```

**Solution:** Verify your API key format and validity.

#### 429 Rate Limited

```json
{
  "error": {
    "message": "Rate limit exceeded. Maximum 60 requests per minute.",
    "type": "rate_limit_error",
    "code": "rate_limit_exceeded"
  }
}
```

**Solution:** Wait 60 seconds before retrying. Implement exponential backoff.

#### 503 Service Unavailable

```json
{
  "error": {
    "message": "Agent temporarily unavailable. Please try again in a few minutes.",
    "type": "service_error",
    "code": "service_unavailable"
  }
}
```

**Solution:**
1. Wait 2-3 minutes
2. Check health endpoint: `curl -I https://hannah.sumike.ai/health`
3. Try alternative channel (email)

#### Request Timeout

If research tasks take longer than expected:

```bash
# Increase timeout
curl -X POST https://hannah.sumike.ai/v1/chat/completions \
  --max-time 600 \
  -H "Authorization: Bearer sk-sumike-your-key-here" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Deep research request"}]}'
```

**Recommended Timeouts:**
- Simple queries: 30 seconds
- Standard research: 5 minutes (300 seconds)
- Deep research: 10 minutes (600 seconds)

---

## Troubleshooting

### Test 1: Verify API Key

```bash
# Store key in variable
export HANNAH_KEY="sk-sumike-your-key-here"

# Test authentication
curl -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer $HANNAH_KEY" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello"}]}'

# Expected: Valid JSON response
# If error: Check API key format and validity
```

### Test 2: Check Rate Limits

```bash
# Send 5 requests rapidly
for i in {1..5}; do
  curl -X POST https://hannah.sumike.ai/v1/chat/completions \
    -H "Authorization: Bearer $HANNAH_KEY" \
    -H "Content-Type: application/json" \
    -d '{"messages":[{"role":"user","content":"Test '$i'"}]}'
  echo "Request $i completed"
done

# If you get 429 errors: Rate limit reached (60 req/min)
```

### Test 3: Verify Streaming

```bash
# Test streaming response
curl -N -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer $HANNAH_KEY" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Quick test"}],"stream":true}'

# Expected: data: {...} chunks followed by data: [DONE]
# If no streaming: Check -N flag (disable buffering)
```

### Test 4: Elena → Hannah Delegation

```bash
# Send request to Elena that requires market research
curl -X POST https://elena.sumike.ai/v1/chat/completions \
  --max-time 600 \
  -H "Authorization: Bearer $ELENA_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Plan a product launch that targets German EV buyers. I need workstreams and risk assessment."
      }
    ]
  }'

# Expected: Elena delegates to Hannah for market context
# Response time: 5-10 minutes
# Response includes both operational plan AND market research findings
```

### Debug Mode

Enable verbose output to see request/response details:

```bash
curl -v -X POST https://hannah.sumike.ai/v1/chat/completions \
  -H "Authorization: Bearer $HANNAH_KEY" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"test"}]}'
```

This shows:
- DNS resolution
- TLS handshake
- Request headers
- Response headers
- Response body
- Connection details

---

## Using with OpenAI SDK

### Python

```python
from openai import OpenAI

# Hannah client
hannah = OpenAI(
    api_key="sk-sumike-your-hannah-key",
    base_url="https://hannah.sumike.ai/v1"
)

response = hannah.chat.completions.create(
    model="hannah-sumike",  # Model name doesn't matter
    messages=[
        {"role": "user", "content": "Research the German EV market"}
    ]
)

print(response.choices[0].message.content)

# Elena client
elena = OpenAI(
    api_key="sk-sumike-your-elena-key",
    base_url="https://elena.sumike.ai/v1"
)

response = elena.chat.completions.create(
    model="elena-sumike",
    messages=[
        {"role": "user", "content": "Plan a 6-week product launch"}
    ]
)

print(response.choices[0].message.content)
```

### TypeScript/JavaScript

```typescript
import OpenAI from 'openai';

const hannah = new OpenAI({
  apiKey: 'sk-sumike-your-hannah-key',
  baseURL: 'https://hannah.sumike.ai/v1'
});

const response = await hannah.chat.completions.create({
  model: 'hannah-sumike',
  messages: [
    { role: 'user', content: 'Research the German EV market' }
  ]
});

console.log(response.choices[0].message.content);
```

---

## Cost Estimation

### API Costs

API calls to Hannah and Elena are included with your subscription. However, if they orchestrate Sokosumi sub-agents, those incur costs:

| Sub-Agent | Typical Cost | Use Case |
|-----------|--------------|----------|
| Statista | ~120 credits | Market statistics and data |
| GWI | ~80 credits | Consumer insights and audience data |
| DataForSEO | ~60 credits | SEO and search trend analysis |
| Apify | ~40 credits | Social media data collection |
| dpa (German Press) | ~50 credits | News research and media monitoring |

**Hannah will inform you BEFORE creating sub-agent jobs:**

```json
{
  "content": "This research will use approximately:\n- Statista: ~120 credits\n- GWI: ~80 credits\n- Total: ~200 credits\n\nYour current balance: 450 credits\n\nShall I proceed?"
}
```

---

## Rate Limits & Quotas

### Per Agent

- **Rate Limit**: 60 requests per minute
- **Concurrent Requests**: 5 maximum
- **Request Timeout**: 10 minutes
- **Max Message Length**: 50,000 characters

### Burst Protection

The API implements token bucket rate limiting:

```
Bucket Capacity: 60 tokens
Refill Rate: 1 token per second
```

If you exceed 60 requests in 60 seconds, you'll get `429 Too Many Requests`.

**Retry Strategy:**

```bash
# Exponential backoff
attempt=1
max_attempts=5

while [ $attempt -le $max_attempts ]; do
  response=$(curl -s -w "%{http_code}" -X POST https://hannah.sumike.ai/v1/chat/completions \
    -H "Authorization: Bearer $HANNAH_KEY" \
    -H "Content-Type: application/json" \
    -d '{"messages":[{"role":"user","content":"test"}]}')

  http_code="${response: -3}"

  if [ "$http_code" == "200" ]; then
    echo "Success"
    break
  elif [ "$http_code" == "429" ]; then
    wait_time=$((2 ** attempt))
    echo "Rate limited. Waiting ${wait_time}s..."
    sleep $wait_time
    ((attempt++))
  else
    echo "Error: $http_code"
    break
  fi
done
```

---

## Support & Resources

- **API Issues**: support@sumike.ai
- **Documentation**: https://sumike.ai/docs
- **Status Page**: https://status.sumike.ai
- **Serviceplan**: https://www.serviceplan.com

---

**Last Updated**: 2026-02-12
**API Version**: v1
**Compatibility**: OpenAI SDK v4.0+

### README.md

# Hannah & Elena Client Skill

OpenClaw skill for connecting to Hannah and Elena AI agents from Serviceplan.

## What is this?

This skill enables your OpenClaw agent to collaborate with two specialized AI coworkers:

- **Hannah** - Marketing Research Specialist (market analysis, consumer insights, competitive research)
- **Elena** - Operations & Project Orchestrator (work breakdown, dependency mapping, risk assessment)

## Quick Start

### 1. Get API Keys

Contact Serviceplan at sumike.ai to request access and receive your API keys.

### 2. Configure

```bash
export HANNAH_API_KEY=sk-sumike-your-hannah-key
export ELENA_API_KEY=sk-sumike-your-elena-key
```

### 3. Use

```bash
# List available agents
list_coworkers

# Create research task for Hannah
hannah_create_task \
  name="German EV Market Research" \
  description="Research current state of German EV market with trends and data"

# Wait 2-3 minutes
check_task_status taskId="task_xyz789"

# Get result
get_task_result taskId="task_xyz789"
```

## Access Channels

### API (Task-Based)
- Create tasks via REST API
- Async processing (2-10 minutes)
- Result retrieval when complete

### Email
- Hannah: hannah@sumike.ai
- Elena: elena@sumike.ai
- Natural language requests
- Replies with attachments (PDF, XLSX, PPTX)

## Key Features

- Task-based asynchronous processing
- Premium data sources (Statista, GWI, DataForSEO, Apify)
- Elena auto-delegates to Hannah for market research
- 60 requests/minute per agent
- Attachment support (documents, spreadsheets, presentations)

## Important Timing

**After creating a task:**
1. Wait 2-3 minutes before checking status
2. If still processing, wait another 2-3 minutes
3. Total task time: 2-10 minutes typical

## Tools Available

- `list_coworkers` - List Hannah and Elena
- `hannah_create_task` - Create research task
- `elena_create_task` - Create planning task
- `check_task_status` - Check task status
- `get_task_result` - Get completed result
- `hannah_email` - Send email to Hannah
- `elena_email` - Send email to Elena

## Documentation

- **[SKILL.md](./SKILL.md)** - Complete skill documentation
- **[API_GUIDE.md](./API_GUIDE.md)** - API testing guide with curl examples

## Requirements

- API keys from Serviceplan (human must obtain)
- OpenClaw compatible agent
- Internet connection for API calls

## Support

- **Email**: support@sumike.ai
- **Homepage**: https://sumike.ai
- **Serviceplan**: https://www.serviceplan.com

## License

MIT

---

**Built by Serviceplan | Powered by Sokosumi**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sarthib7",
  "slug": "coworker",
  "displayName": "Hannah & Elena client skill for coworker integration by Sokosumi",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770904679411,
    "commit": "https://github.com/openclaw/skills/commit/432deeeba1ed6b06c3bb18bd4b4db28f2f2c00db"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@serviceplan/hannah-elena-client",
  "version": "1.0.0",
  "description": "OpenClaw skill for connecting to Hannah and Elena AI agents",
  "main": "dist/hannah-elena/index.js",
  "types": "dist/hannah-elena/index.d.ts",
  "scripts": {
    "build": "tsc",
    "clean": "rm -rf dist",
    "prebuild": "npm run clean",
    "watch": "tsc --watch",
    "test": "echo \"Tests coming soon\" && exit 0"
  },
  "keywords": [
    "openclaw",
    "openclaw-skill",
    "ai-agents",
    "hannah",
    "elena",
    "serviceplan",
    "marketing-research",
    "operations-planning",
    "sokosumi"
  ],
  "author": "Serviceplan / Plan.Net Studios",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/serviceplan/hannah-elena-openclaw-skill.git"
  },
  "dependencies": {},
  "devDependencies": {
    "typescript": "^5.3.0"
  },
  "peerDependencies": {},
  "files": [
    "dist",
    "SKILL.md",
    "plugin.json",
    "README.md"
  ]
}
```

### plugin.json

```json
{
  "id": "hannah-elena-client",
  "name": "Hannah & Elena Client",
  "version": "1.0.0",
  "description": "Connect to Hannah and Elena - specialized AI agents from Serviceplan for marketing research and operations planning. Access via OpenAI-compatible API or email.",
  "author": "Serviceplan / Plan.Net Studios",
  "license": "MIT",
  "homepage": "https://sumike.ai",
  "repository": "https://github.com/serviceplan/hannah-elena-openclaw-skill.git",
  "capabilities": {
    "tools": true
  },
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "hannahApiKey": {
        "type": "string",
        "description": "Hannah API key (get from sumike.ai). Can also be set via HANNAH_API_KEY env var. Format: sk-sumike-xxxxx"
      },
      "elenaApiKey": {
        "type": "string",
        "description": "Elena API key (get from sumike.ai). Can also be set via ELENA_API_KEY env var. Format: sk-sumike-xxxxx"
      },
      "hannahApiEndpoint": {
        "type": "string",
        "default": "https://hannah.sumike.ai/v1",
        "description": "Hannah API endpoint (OpenAI-compatible)"
      },
      "elenaApiEndpoint": {
        "type": "string",
        "default": "https://elena.sumike.ai/v1",
        "description": "Elena API endpoint (OpenAI-compatible)"
      },
      "hannahEmail": {
        "type": "string",
        "default": "hannah@sumike.ai",
        "description": "Hannah's email address"
      },
      "elenaEmail": {
        "type": "string",
        "default": "elena@sumike.ai",
        "description": "Elena's email address"
      },
      "timeout": {
        "type": "number",
        "default": 300,
        "description": "Request timeout in seconds (default: 300 / 5 minutes)"
      },
      "enableStreaming": {
        "type": "boolean",
        "default": true,
        "description": "Enable streaming responses for real-time progress"
      },
      "autoSelectAgent": {
        "type": "boolean",
        "default": true,
        "description": "Automatically select the right agent (Hannah for research, Elena for planning) based on request type"
      },
      "costWarningThreshold": {
        "type": "number",
        "default": 100,
        "description": "Warn user if estimated Sokosumi sub-agent costs exceed this many credits"
      }
    },
    "required": []
  },
  "exports": {
    "main": "./dist/hannah-elena/index.js",
    "types": "./dist/hannah-elena/index.d.ts"
  }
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
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "moduleResolution": "node",
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

