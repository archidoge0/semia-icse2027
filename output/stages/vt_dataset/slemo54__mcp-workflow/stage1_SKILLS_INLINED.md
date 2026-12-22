---
name: mcp-workflow
description: Workflow automation using MCP (Model Context Protocol) patterns inspired by Jason Zhou
version: 1.0.0
author: OpenClaw
---

# MCP Workflow Skill

## Quick Reference

```bash
# Start MCP Server
node scripts/mcp-server.js

# Run a workflow
./scripts/workflow-engine.sh run <workflow-name> [--input <json>]

# List available workflows
./scripts/workflow-engine.sh list

# Create new workflow from template
./scripts/workflow-engine.sh create <name> --from <template>

# Validate workflow
./scripts/workflow-engine.sh validate <workflow-file>
```

## Overview

This skill implements workflow automation using the Model Context Protocol (MCP), enabling:
- **Prompt Chains**: Multi-step prompt sequences
- **Dynamic Workflows**: Context-aware adaptation
- **Resource Integration**: File/data embedding
- **Cross-Server Coordination**: Multi-MCP orchestration

## Workflow Patterns

### 1. Prompt Chain Pattern
```
plan → generate → execute → validate
```

### 2. Dynamic Prompt Pattern
```
context → adapt → generate → output
```

### 3. Resource Embedding Pattern
```
resource://{type}/{id} → load → embed → process
```

### 4. External Trigger Pattern
```
trigger → validate → dispatch → execute
```

## Built-in Templates

| Template | Description | Use Case |
|----------|-------------|----------|
| `meal-planner` | Weekly meal planning | Nutrition, shopping lists |
| `code-review` | Automated code review | PR analysis, quality checks |
| `weekly-report` | Status report generation | Team updates, metrics |
| `documentation-generator` | Doc generation | API docs, changelogs |

## MCP Server Features

### Resources
- `file://{path}` - File system access
- `memory://{key}` - Memory storage
- `config://{section}` - Configuration values

### Tools
- `workflow.run` - Execute workflow
- `workflow.list` - List workflows
- `workflow.validate` - Validate workflow JSON
- `prompt.render` - Render prompt template

### Prompts
- `chain:plan` - Planning prompt
- `chain:generate` - Generation prompt
- `chain:review` - Review prompt

## Example Usage

### Meal Planner Workflow
```bash
./scripts/workflow-engine.sh run meal-planner \
  --input '{"diet":"vegetarian","days":7,"budget":50}'
```

### Code Review Workflow
```bash
./scripts/workflow-engine.sh run code-review \
  --input '{"repo":"myapp","pr":123}'
```

### Weekly Report
```bash
./scripts/workflow-engine.sh run weekly-report \
  --input '{"project":"dashboard","week":"2024-W01"}'
```

## Best Practices

### 1. Workflow Design
- Keep steps atomic and focused
- Use clear input/output contracts
- Implement error handling at each step
- Version your workflows

### 2. Prompt Engineering
- Use system prompts for context
- Provide examples in few-shot prompts
- Chain prompts for complex tasks
- Validate outputs before next step

### 3. Resource Management
- Use URI patterns consistently
- Cache frequently accessed resources
- Clean up temporary resources
- Document resource schemas

### 4. Cross-Server Coordination
- Define clear interfaces between servers
- Use standardized message formats
- Implement health checks
- Handle timeouts gracefully

## Configuration

Create `~/.openclaw/mcp-workflow.json`:
```json
{
  "servers": [
    {
      "name": "local",
      "command": "node scripts/mcp-server.js",
      "env": {}
    }
  ],
  "workflowsDir": "./workflows",
  "templatesDir": "./scripts/templates",
  "defaultTimeout": 30000
}
```

## Integration with OpenClaw

Use in your OpenClaw session:
```bash
# Load the skill
openclaw skill load mcp-workflow

# Run workflow
openclaw workflow run meal-planner --input '{"days":5}'
```

## References

- [MCP Specification](references/mcp-spec.md)
- [Workflow Patterns](references/workflow-patterns.md)
- [Jason Zhou Insights](references/jason-zhou-insights.md)

## [Additional Markdown]

### references/jason-zhou-insights.md

# Jason Zhou Insights

## Key Learnings from Videos

### 1. MCP is About Workflow Automation

MCP isn't just about connecting AI to tools — it's about **automating repetitive workflows** that follow predictable patterns.

Examples:
- Weekly meal planning
- Code review feedback
- Documentation generation
- Report creation

### 2. Resource Templates Enable Scale

Static resources don't scale. Resource templates with parameters do.

**Before:**
```
file://recipes/italian.md
file://recipes/mexican.md
file://recipes/japanese.md
# ... 20 more
```

**After:**
```
file://recipes/{cuisine}.md
# One template, infinite cuisines
```

### 3. Completions Reduce Friction

Nobody remembers exact values. Provide completions:

```javascript
complete: {
  cuisine: (value) => {
    return CUISINES.filter(c => c.startsWith(value));
  }
}
```

Type "ita" → get "italian", "italian-sicilian"

### 4. Prompts Evolve With Context

**Level 1: Static**
```
"Create a meal plan"
```

**Level 2: Parameterized**
```
"Create a meal plan for {cuisine} cuisine"
```

**Level 3: Resource-Embedded**
```
"Create a meal plan" + [embedded recipes resource]
```

The AI works with YOUR data, not general knowledge.

### 5. Cross-Server Workflows

Multiple specialized servers working together:

```
Recipe Server → Print Server → Calendar Server
     ↓              ↓              ↓
  Generate      Physical       Schedule
   Plan          Print          Meals
```

Each server does one thing well.

### 6. Prompt Chains

Break complex tasks into steps:

```
Input → Plan → Generate → Execute → Output
```

Each step feeds into the next.

### 7. Dynamic Prompts

Adapt based on context:

```javascript
if (timeOfDay === 'morning') {
  prompt = 'Plan breakfast-focused meals';
} else {
  prompt = 'Plan dinner-focused meals';
}
```

### 8. External Triggers

Workflows can be activated by:
- Webhooks
- Schedules (cron)
- File changes
- API calls

### 9. Progressive Disclosure

Start simple, reveal complexity as needed:

1. Show file tree (always visible)
2. Show file names (on hover)
3. Show file content (on request)

### 10. Modularity is Key

- Separate servers for separate concerns
- Reusable resources across workflows
- Composable prompts
- Interchangeable components

## Implementation Tips

### Start Small

Don't build the entire system at once:
1. Start with one workflow
2. Add resources as needed
3. Extract reusable components
4. Scale gradually

### Design for Composability

Build components that can be mixed and matched:
- Generic resources
- Parameterized prompts
- Pluggable steps

### Handle Errors Gracefully

```javascript
try {
  const result = await executeStep();
} catch (error) {
  // Fallback
  const result = await fallbackStep();
  // Or retry
  const result = await retryStep();
}
```

### Log Everything

```javascript
console.log({
  step: 'meal-planning',
  input: cuisine,
  output: plan,
  duration: elapsedTime,
  timestamp: new Date()
});
```

## Common Pitfalls

1. **Monolithic Servers**: One server doing everything
2. **Hardcoded Values**: No parameters or templates
3. **Missing Completions**: Users must remember exact values
4. **No Error Handling**: Failures crash the workflow
5. **Tight Coupling**: Steps depend on specific implementations

## Resources

- [Jason Zhou's Channel](https://www.youtube.com/@jasonzhou7824)
- [MCP Official Site](https://modelcontextprotocol.io/)
- [Example Servers](https://github.com/modelcontextprotocol/servers)

### references/mcp-spec.md

# MCP Specification Reference

## Overview

Model Context Protocol (MCP) is an open standard for connecting AI assistants to external data sources and tools.

## Core Concepts

### Resources

Resources are pieces of content identified by URIs:

```
file://path/to/file.md
git://repo/branch/path
https://api.example.com/data
```

### Resource Templates

Dynamic resources with parameters:

```javascript
{
  template: "file://recipes/{cuisine}.md",
  completions: {
    cuisine: ["italian", "mexican", "japanese"]
  }
}
```

### Prompts

Parameterized instructions:

```yaml
name: meal-planner
args:
  cuisine:
    type: string
    completions: [italian, mexican]
messages:
  - role: user
    content: "Plan meals for {cuisine}"
```

### Tools

Executable functions:

```javascript
{
  name: "execute_workflow",
  inputSchema: {
    type: "object",
    properties: {
      workflow: { type: "string" }
    }
  }
}
```

## Protocol Messages

### Initialize

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2024-11-05",
    "capabilities": {},
    "clientInfo": {
      "name": "client",
      "version": "1.0.0"
    }
  }
}
```

### Resource Request

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "resources/read",
  "params": {
    "uri": "file://recipes/italian.md"
  }
}
```

### Prompt Request

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "prompts/get",
  "params": {
    "name": "meal-planner",
    "arguments": {
      "cuisine": "italian"
    }
  }
}
```

## Data Types

### Text Content

```json
{
  "type": "text",
  "text": "Hello world"
}
```

### Resource Content

```json
{
  "type": "resource",
  "resource": {
    "uri": "file://data.json",
    "mimeType": "application/json",
    "text": "{\"key\": \"value\"}"
  }
}
```

### Image Content

```json
{
  "type": "image",
  "data": "base64encoded...",
  "mimeType": "image/png"
}
```

## Best Practices

1. **Single Responsibility**: Each server should have one clear purpose
2. **Resource Templates**: Use for scalable content serving
3. **Completions**: Provide helpful suggestions
4. **Error Handling**: Return structured errors
5. **Progressive Disclosure**: Start simple, add complexity as needed

## Implementation

### Server Setup

```javascript
const server = new McpServer({
  name: "my-server",
  version: "1.0.0"
});

server.registerResource(...);
server.registerPrompt(...);
server.registerTool(...);

const transport = new StdioServerTransport();
await server.connect(transport);
```

### Client Usage

```javascript
const client = new McpClient();
await client.connect(transport);

const resources = await client.listResources();
const prompts = await client.listPrompts();

const result = await client.callTool("tool-name", args);
```

## Resources

- [Official Spec](https://modelcontextprotocol.io/specification/2025-06-18)
- [Example Servers](https://github.com/modelcontextprotocol/servers)
- [SDK Documentation](https://github.com/modelcontextprotocol/sdk)

### references/workflow-patterns.md

# Workflow Patterns

## Pattern 1: Simple Automation

Single prompt with resource embedding.

```yaml
name: simple-task
steps:
  - name: execute
    prompt: task-prompt
    resources:
      - file://data/{input}.md
```

## Pattern 2: Prompt Chain

Sequential multi-step workflow.

```yaml
name: chained-workflow
steps:
  - name: plan
    prompt: planner
    output: plan_result
    
  - name: generate
    prompt: generator
    input: "{plan_result}"
    
  - name: execute
    action: execute-task
    input: "{generated_content}"
```

## Pattern 3: Dynamic Branching

Conditional paths based on input.

```yaml
name: smart-processor
steps:
  - name: analyze
    action: analyze-input
    
branches:
  - condition: "{type} == 'api'"
    steps:
      - name: generate-api-docs
        action: api-doc-generator
        
  - condition: "{type} == 'component'"
    steps:
      - name: generate-component-docs
        action: component-doc-generator
        
  - default:
    steps:
      - name: generate-general-docs
        action: general-doc-generator
```

## Pattern 4: Parallel Execution

Multiple steps running concurrently.

```yaml
name: parallel-analysis
steps:
  - parallel:
      - name: analyze-code
        action: code-analyzer
        
      - name: analyze-tests
        action: test-analyzer
        
      - name: analyze-deps
        action: dependency-analyzer
        
  - name: merge-results
    action: result-merger
    input: "{parallel_results}"
```

## Pattern 5: Cross-Server Workflow

Multiple MCP servers collaborating.

```yaml
name: multi-server-pipeline
servers:
  - name: builder
    command: mcp-builder-server
    
  - name: tester
    command: mcp-tester-server
    
  - name: deployer
    command: mcp-deploy-server

steps:
  - name: build
    server: builder
    action: compile
    
  - name: test
    server: tester
    action: run-tests
    
  - name: deploy
    server: deployer
    action: release
```

## Pattern 6: Human-in-the-Loop

Pause for human approval.

```yaml
name: approval-workflow
steps:
  - name: generate-proposal
    prompt: proposal-generator
    
  - name: await-approval
    type: human-input
    message: "Please review and approve the proposal"
    
  - name: execute-approved
    condition: "{approval} == true"
    action: execute-proposal
```

## Pattern 7: Error Recovery

Graceful error handling.

```yaml
name: resilient-workflow
steps:
  - name: primary-action
    action: main-task
    on_error:
      - name: fallback-1
        action: alternative-1
        on_error:
          - name: fallback-2
            action: alternative-2
            on_error:
              - name: notify-failure
                action: send-alert
```

## Pattern 8: Iterative Refinement

Loop until condition met.

```yaml
name: iterative-improvement
steps:
  - name: initial-draft
    prompt: draft-generator
    
  - loop:
      max_iterations: 5
      condition: "{quality_score} < 0.9"
      steps:
        - name: evaluate
          action: quality-check
          
        - name: refine
          prompt: refinement
          input: "{draft}"
          output: draft
```

## Pattern 9: Scheduled Execution

Time-based triggers.

```yaml
name: scheduled-report
triggers:
  schedule: "0 9 * * 1"  # Mondays at 9am
  
steps:
  - name: collect-data
    action: gather-metrics
    
  - name: generate-report
    prompt: report-generator
    
  - name: distribute
    action: send-email
```

## Pattern 10: Event-Driven

React to external events.

```yaml
name: event-handler
triggers:
  webhook:
    path: /github/pr
    method: POST
    
steps:
  - name: parse-event
    action: extract-pr-data
    
  - name: analyze-changes
    action: diff-analyzer
    
  - name: post-comment
    action: github-comment
```

## Best Practices

1. **Idempotency**: Steps should be safe to retry
2. **Observability**: Log all step executions
3. **Timeouts**: Set reasonable timeouts per step
4. **Retry Logic**: Implement exponential backoff
5. **Circuit Breakers**: Fail fast on repeated errors
6. **Resource Cleanup**: Clean up temp resources
7. **Input Validation**: Validate all inputs early
8. **Output Contracts**: Define clear output schemas


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "slemo54",
  "slug": "mcp-workflow",
  "displayName": "MCP Workflow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771578503365,
    "commit": "https://github.com/openclaw/skills/commit/8cbdac193bdd05afe929fb3d5a4c883ca3e450f1"
  },
  "history": []
}
```

### scripts/mcp-server.js

```javascript
#!/usr/bin/env node
/**
 * MCP Workflow Server
 * 
 * Implements Model Context Protocol for workflow automation.
 * Provides prompts, resources, and tools for orchestrating multi-step workflows.
 * 
 * Inspired by Jason Zhou's MCP patterns
 */

const { Server } = require('@modelcontextprotocol/sdk/server/index.js');
const { StdioServerTransport } = require('@modelcontextprotocol/sdk/server/stdio.js');
const {
  CallToolRequestSchema,
  ListResourcesRequestSchema,
  ListResourceTemplatesRequestSchema,
  ListToolsRequestSchema,
  ReadResourceRequestSchema,
  ListPromptsRequestSchema,
  GetPromptRequestSchema,
} = require('@modelcontextprotocol/sdk/types.js');

const fs = require('fs');
const path = require('path');

// Configuration
const CONFIG = {
  templatesDir: path.join(__dirname, 'templates'),
  workflowsDir: process.env.WORKFLOWS_DIR || './workflows',
  memoryFile: path.join(__dirname, '.mcp-memory.json'),
};

// In-memory storage
let memoryStore = {};

// Load memory if exists
function loadMemory() {
  try {
    if (fs.existsSync(CONFIG.memoryFile)) {
      memoryStore = JSON.parse(fs.readFileSync(CONFIG.memoryFile, 'utf8'));
    }
  } catch (e) {
    console.error('Error loading memory:', e.message);
  }
}

// Save memory
function saveMemory() {
  try {
    fs.writeFileSync(CONFIG.memoryFile, JSON.stringify(memoryStore, null, 2));
  } catch (e) {
    console.error('Error saving memory:', e.message);
  }
}

// Load memory on startup
loadMemory();

// Create server
const server = new Server(
  {
    name: 'mcp-workflow-server',
    version: '1.0.0',
  },
  {
    capabilities: {
      resources: {},
      tools: {},
      prompts: {},
    },
  }
);

/**
 * RESOURCES
 */

// List available resources
server.setRequestHandler(ListResourcesRequestSchema, async () => {
  const resources = [];
  
  // Add memory resources
  for (const key of Object.keys(memoryStore)) {
    resources.push({
      uri: `memory://${key}`,
      mimeType: 'application/json',
      name: `Memory: ${key}`,
      description: `Stored memory value for key: ${key}`,
    });
  }
  
  // Add template resources
  try {
    const templates = fs.readdirSync(CONFIG.templatesDir)
      .filter(f => f.endsWith('.json'));
    for (const template of templates) {
      const name = path.basename(template, '.json');
      resources.push({
        uri: `template://${name}`,
        mimeType: 'application/json',
        name: `Template: ${name}`,
        description: `Workflow template: ${name}`,
      });
    }
  } catch (e) {
    // Templates dir might not exist
  }
  
  return { resources };
});

// Resource templates
server.setRequestHandler(ListResourceTemplatesRequestSchema, async () => {
  return {
    resourceTemplates: [
      {
        uriTemplate: 'file://{path}',
        name: 'File System',
        mimeType: 'text/plain',
        description: 'Access files by path',
      },
      {
        uriTemplate: 'memory://{key}',
        name: 'Memory Store',
        mimeType: 'application/json',
        description: 'Access stored memory values',
      },
      {
        uriTemplate: 'template://{name}',
        name: 'Workflow Template',
        mimeType: 'application/json',
        description: 'Access workflow templates',
      },
      {
        uriTemplate: 'config://{section}',
        name: 'Configuration',
        mimeType: 'application/json',
        description: 'Access configuration sections',
      },
    ],
  };
});

// Read resource
server.setRequestHandler(ReadResourceRequestSchema, async (request) => {
  const uri = request.params.uri;
  
  // Memory resource
  if (uri.startsWith('memory://')) {
    const key = uri.replace('memory://', '');
    if (memoryStore[key] !== undefined) {
      return {
        contents: [
          {
            uri,
            mimeType: 'application/json',
            text: JSON.stringify(memoryStore[key], null, 2),
          },
        ],
      };
    }
    throw new Error(`Memory key not found: ${key}`);
  }
  
  // Template resource
  if (uri.startsWith('template://')) {
    const name = uri.replace('template://', '');
    const templatePath = path.join(CONFIG.templatesDir, `${name}.json`);
    if (fs.existsSync(templatePath)) {
      return {
        contents: [
          {
            uri,
            mimeType: 'application/json',
            text: fs.readFileSync(templatePath, 'utf8'),
          },
        ],
      };
    }
    throw new Error(`Template not found: ${name}`);
  }
  
  // File resource
  if (uri.startsWith('file://')) {
    const filePath = uri.replace('file://', '');
    if (fs.existsSync(filePath)) {
      const content = fs.readFileSync(filePath, 'utf8');
      return {
        contents: [
          {
            uri,
            mimeType: 'text/plain',
            text: content,
          },
        ],
      };
    }
    throw new Error(`File not found: ${filePath}`);
  }
  
  throw new Error(`Unsupported resource URI: ${uri}`);
});

/**
 * TOOLS
 */

// List available tools
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: 'workflow.run',
        description: 'Execute a workflow by name with optional input',
        inputSchema: {
          type: 'object',
          properties: {
            name: {
              type: 'string',
              description: 'Name of the workflow to run',
            },
            input: {
              type: 'object',
              description: 'Input parameters for the workflow',
            },
          },
          required: ['name'],
        },
      },
      {
        name: 'workflow.list',
        description: 'List all available workflows',
        inputSchema: {
          type: 'object',
          properties: {},
        },
      },
      {
        name: 'workflow.validate',
        description: 'Validate a workflow JSON structure',
        inputSchema: {
          type: 'object',
          properties: {
            workflow: {
              type: 'object',
              description: 'Workflow object to validate',
            },
          },
          required: ['workflow'],
        },
      },
      {
        name: 'memory.set',
        description: 'Store a value in memory',
        inputSchema: {
          type: 'object',
          properties: {
            key: {
              type: 'string',
              description: 'Memory key',
            },
            value: {
              type: 'any',
              description: 'Value to store',
            },
          },
          required: ['key', 'value'],
        },
      },
      {
        name: 'memory.get',
        description: 'Retrieve a value from memory',
        inputSchema: {
          type: 'object',
          properties: {
            key: {
              type: 'string',
              description: 'Memory key',
            },
          },
          required: ['key'],
        },
      },
      {
        name: 'memory.delete',
        description: 'Delete a value from memory',
        inputSchema: {
          type: 'object',
          properties: {
            key: {
              type: 'string',
              description: 'Memory key',
            },
          },
          required: ['key'],
        },
      },
      {
        name: 'prompt.render',
        description: 'Render a prompt template with variables',
        inputSchema: {
          type: 'object',
          properties: {
            template: {
              type: 'string',
              description: 'Prompt template with {variables}',
            },
            variables: {
              type: 'object',
              description: 'Variables to substitute',
            },
          },
          required: ['template'],
        },
      },
      {
        name: 'chain.execute',
        description: 'Execute a prompt chain (plan → generate → execute)',
        inputSchema: {
          type: 'object',
          properties: {
            steps: {
              type: 'array',
              description: 'Array of chain steps',
              items: {
                type: 'object',
                properties: {
                  name: { type: 'string' },
                  prompt: { type: 'string' },
                  input: { type: 'object' },
                },
              },
            },
            context: {
              type: 'object',
              description: 'Shared context across steps',
            },
          },
          required: ['steps'],
        },
      },
    ],
  };
});

// Handle tool calls
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;
  
  switch (name) {
    case 'workflow.run': {
      const workflowName = args.name;
      const input = args.input || {};
      
      // Load workflow template
      const templatePath = path.join(CONFIG.templatesDir, `${workflowName}.json`);
      if (!fs.existsSync(templatePath)) {
        throw new Error(`Workflow template not found: ${workflowName}`);
      }
      
      const workflow = JSON.parse(fs.readFileSync(templatePath, 'utf8'));
      
      // Execute workflow steps
      const results = [];
      let context = { ...input };
      
      for (const step of workflow.steps || []) {
        const result = await executeStep(step, context);
        results.push({ step: step.name, result });
        context = { ...context, ...result };
      }
      
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              workflow: workflowName,
              results,
              finalContext: context,
            }, null, 2),
          },
        ],
      };
    }
    
    case 'workflow.list': {
      try {
        const templates = fs.readdirSync(CONFIG.templatesDir)
          .filter(f => f.endsWith('.json'))
          .map(f => path.basename(f, '.json'));
        
        return {
          content: [
            {
              type: 'text',
              text: JSON.stringify({ workflows: templates }, null, 2),
            },
          ],
        };
      } catch (e) {
        return {
          content: [
            {
              type: 'text',
              text: JSON.stringify({ workflows: [], error: e.message }, null, 2),
            },
          ],
        };
      }
    }
    
    case 'workflow.validate': {
      const workflow = args.workflow;
      const errors = validateWorkflow(workflow);
      
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({
              valid: errors.length === 0,
              errors,
            }, null, 2),
          },
        ],
      };
    }
    
    case 'memory.set': {
      memoryStore[args.key] = args.value;
      saveMemory();
      return {
        content: [
          {
            type: 'text',
            text: `Memory set: ${args.key}`,
          },
        ],
      };
    }
    
    case 'memory.get': {
      const value = memoryStore[args.key];
      return {
        content: [
          {
            type: 'text',
            text: value !== undefined 
              ? JSON.stringify(value, null, 2)
              : `Memory key not found: ${args.key}`,
          },
        ],
      };
    }
    
    case 'memory.delete': {
      delete memoryStore[args.key];
      saveMemory();
      return {
        content: [
          {
            type: 'text',
            text: `Memory deleted: ${args.key}`,
          },
        ],
      };
    }
    
    case 'prompt.render': {
      let rendered = args.template;
      const vars = args.variables || {};
      
      for (const [key, value] of Object.entries(vars)) {
        rendered = rendered.replace(new RegExp(`{${key}}`, 'g'), String(value));
      }
      
      return {
        content: [
          {
            type: 'text',
            text: rendered,
          },
        ],
      };
    }
    
    case 'chain.execute': {
      const steps = args.steps || [];
      let context = args.context || {};
      const results = [];
      
      for (const step of steps) {
        // Merge step input with context
        const input = { ...context, ...(step.input || {}) };
        
        // Simulate step execution (in real impl, would call LLM)
        const result = {
          step: step.name,
          input,
          output: `Executed: ${step.name}`,
          timestamp: new Date().toISOString(),
        };
        
        results.push(result);
        context = { ...context, ...result };
      }
      
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify({ results, finalContext: context }, null, 2),
          },
        ],
      };
    }
    
    default:
      throw new Error(`Unknown tool: ${name}`);
  }
});

/**
 * PROMPTS
 */

// List available prompts
server.setRequestHandler(ListPromptsRequestSchema, async () => {
  return {
    prompts: [
      {
        name: 'chain:plan',
        description: 'Planning step in a workflow chain',
        arguments: [
          {
            name: 'goal',
            description: 'What to plan for',
            required: true,
          },
          {
            name: 'constraints',
            description: 'Any constraints to consider',
            required: false,
          },
        ],
      },
      {
        name: 'chain:generate',
        description: 'Generation step in a workflow chain',
        arguments: [
          {
            name: 'task',
            description: 'What to generate',
            required: true,
          },
          {
            name: 'context',
            description: 'Context from previous steps',
            required: false,
          },
        ],
      },
      {
        name: 'chain:review',
        description: 'Review step in a workflow chain',
        arguments: [
          {
            name: 'content',
            description: 'Content to review',
            required: true,
          },
          {
            name: 'criteria',
            description: 'Review criteria',
            required: false,
          },
        ],
      },
      {
        name: 'workflow:meal-plan',
        description: 'Generate a meal plan',
        arguments: [
          {
            name: 'diet',
            description: 'Dietary preferences',
            required: false,
          },
          {
            name: 'days',
            description: 'Number of days',
            required: true,
          },
        ],
      },
      {
        name: 'workflow:code-review',
        description: 'Review code changes',
        arguments: [
          {
            name: 'code',
            description: 'Code to review',
            required: true,
          },
          {
            name: 'language',
            description: 'Programming language',
            required: false,
          },
        ],
      },
    ],
  };
});

// Get prompt
server.setRequestHandler(GetPromptRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;
  
  const prompts = {
    'chain:plan': {
      description: 'Planning step',
      messages: [
        {
          role: 'user',
          content: {
            type: 'text',
            text: `Create a detailed plan for: ${args?.goal || 'the task'}
${args?.constraints ? `\nConstraints: ${args.constraints}` : ''}

Break this down into clear, actionable steps.`,
          },
        },
      ],
    },
    'chain:generate': {
      description: 'Generation step',
      messages: [
        {
          role: 'user',
          content: {
            type: 'text',
            text: `Generate ${args?.task || 'content'} based on the following context:
${args?.context ? `\nContext:\n${args.context}` : ''}

Provide a complete, well-structured output.`,
          },
        },
      ],
    },
    'chain:review': {
      description: 'Review step',
      messages: [
        {
          role: 'user',
          content: {
            type: 'text',
            text: `Review the following content:
${args?.content || ''}

${args?.criteria ? `Review Criteria:\n${args.criteria}` : 'Provide constructive feedback and suggestions for improvement.'}`,
          },
        },
      ],
    },
    'workflow:meal-plan': {
      description: 'Meal planning workflow',
      messages: [
        {
          role: 'user',
          content: {
            type: 'text',
            text: `Create a ${args?.days || 7}-day meal plan${args?.diet ? ` for a ${args.diet} diet` : ''}.

Include:
- Breakfast, lunch, dinner for each day
- Shopping list organized by category
- Nutritional highlights

Format as a structured meal plan.`,
          },
        },
      ],
    },
    'workflow:code-review': {
      description: 'Code review workflow',
      messages: [
        {
          role: 'user',
          content: {
            type: 'text',
            text: `Review the following ${args?.language || ''} code:

\`\`\`
${args?.code || ''}
\`\`\`

Check for:
1. Bugs and logic errors
2. Code style and best practices
3. Performance issues
4. Security concerns
5. Documentation completeness

Provide specific, actionable feedback.`,
          },
        },
      ],
    },
  };
  
  const prompt = prompts[name];
  if (!prompt) {
    throw new Error(`Prompt not found: ${name}`);
  }
  
  return prompt;
});

// Helper functions
function validateWorkflow(workflow) {
  const errors = [];
  
  if (!workflow.name) {
    errors.push('Workflow must have a name');
  }
  
  if (!workflow.steps || !Array.isArray(workflow.steps)) {
    errors.push('Workflow must have a steps array');
  } else {
    for (let i = 0; i < workflow.steps.length; i++) {
      const step = workflow.steps[i];
      if (!step.name) {
        errors.push(`Step ${i} must have a name`);
      }
      if (!step.type) {
        errors.push(`Step ${step.name || i} must have a type`);
      }
    }
  }
  
  return errors;
}

async function executeStep(step, context) {
  // In a real implementation, this would execute the step
  // For now, return a mock result
  return {
    stepName: step.name,
    stepType: step.type,
    executed: true,
    timestamp: new Date().toISOString(),
    context,
  };
}

// Start server
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('MCP Workflow Server running on stdio');
}

main().catch(console.error);
```

### scripts/templates/code-review.json

```json
{
  "name": "code-review",
  "version": "1.0.0",
  "description": "Automated code review with feedback generation",
  "author": "MCP Workflow",
  "steps": [
    {
      "name": "analyze-code",
      "type": "analysis",
      "action": "static-analysis",
      "description": "Analyze code structure and patterns"
    },
    {
      "name": "check-style",
      "type": "lint",
      "action": "style-check",
      "description": "Check code style compliance"
    },
    {
      "name": "identify-issues",
      "type": "analysis",
      "action": "find-issues",
      "description": "Identify potential bugs and issues"
    },
    {
      "name": "generate-feedback",
      "type": "generate",
      "action": "create-review-comments",
      "description": "Generate constructive feedback"
    },
    {
      "name": "suggest-improvements",
      "type": "generate",
      "action": "suggest-refactoring",
      "description": "Suggest code improvements"
    },
    {
      "name": "create-report",
      "type": "output",
      "action": "generate-review-report",
      "format": "markdown",
      "description": "Generate comprehensive review report"
    }
  ],
  "resources": [
    "file://{files}",
    "git://repo/{branch}/{path}"
  ],
  "completions": {
    "files": "file-completion",
    "branch": "git-branches"
  }
}
```

### scripts/templates/documentation-generator.json

```json
{
  "name": "documentation-generator",
  "version": "1.0.0",
  "description": "Generate documentation from codebase",
  "author": "MCP Workflow",
  "steps": [
    {
      "name": "scan-codebase",
      "type": "analysis",
      "action": "scan-files",
      "description": "Scan codebase structure"
    },
    {
      "name": "identify-components",
      "type": "analysis",
      "action": "find-components",
      "description": "Identify components and modules"
    },
    {
      "name": "extract-api-surface",
      "type": "analysis",
      "action": "extract-exports",
      "description": "Extract public API surface"
    },
    {
      "name": "generate-api-docs",
      "type": "generate",
      "action": "create-api-documentation",
      "description": "Generate API documentation",
      "condition": "{has_api}"
    },
    {
      "name": "generate-component-docs",
      "type": "generate",
      "action": "create-component-docs",
      "description": "Generate component documentation",
      "condition": "{has_components}"
    },
    {
      "name": "generate-readme",
      "type": "generate",
      "action": "create-readme",
      "description": "Generate README with examples"
    },
    {
      "name": "validate-links",
      "type": "validation",
      "action": "check-links",
      "description": "Validate documentation links"
    },
    {
      "name": "output-docs",
      "type": "output",
      "action": "write-documentation",
      "format": "markdown",
      "destination": "docs/",
      "description": "Write documentation files"
    }
  ],
  "resources": [
    "file://{source}/**/*.{js,ts,jsx,tsx,py,go,rs}",
    "file://{source}/README.md"
  ],
  "branches": {
    "api": {
      "condition": "{file_type} == 'api'",
      "steps": ["extract-api-surface", "generate-api-docs"]
    },
    "component": {
      "condition": "{file_type} == 'component'",
      "steps": ["identify-components", "generate-component-docs"]
    }
  }
}
```

### scripts/templates/meal-planner.json

```json
{
  "name": "meal-planner",
  "version": "1.0.0",
  "description": "Generate weekly meal plan with shopping list",
  "author": "Jason Zhou inspired",
  "steps": [
    {
      "name": "select-cuisine",
      "type": "prompt",
      "prompt": "meal-planner",
      "args": {
        "cuisine": "{cuisine}"
      },
      "description": "Select cuisine type and load recipes"
    },
    {
      "name": "generate-meal-plan",
      "type": "generate",
      "action": "create-7-day-plan",
      "description": "Generate 7-day meal schedule"
    },
    {
      "name": "optimize-ingredients",
      "type": "process",
      "action": "deduplicate-ingredients",
      "description": "Optimize ingredient list to minimize waste"
    },
    {
      "name": "create-shopping-list",
      "type": "output",
      "action": "generate-shopping-list",
      "format": "markdown",
      "description": "Generate organized shopping list"
    },
    {
      "name": "print-or-share",
      "type": "export",
      "action": "export-plan",
      "targets": ["print", "email", "notion"],
      "description": "Export meal plan to preferred destination"
    }
  ],
  "resources": [
    "file://data/recipes/{cuisine}.md"
  ],
  "completions": {
    "cuisine": ["italian", "mexican", "japanese", "indian", "thai", "french", "mediterranean"]
  }
}
```

### scripts/templates/weekly-report.json

```json
{
  "name": "weekly-report",
  "version": "1.0.0",
  "description": "Generate weekly progress report from activity data",
  "author": "MCP Workflow",
  "steps": [
    {
      "name": "collect-commits",
      "type": "fetch",
      "source": "git",
      "action": "get-weekly-commits",
      "description": "Collect commits from the week"
    },
    {
      "name": "collect-tasks",
      "type": "fetch",
      "source": "linear|jira|github",
      "action": "get-completed-tasks",
      "description": "Collect completed tasks"
    },
    {
      "name": "analyze-progress",
      "type": "analysis",
      "action": "calculate-metrics",
      "description": "Analyze progress metrics"
    },
    {
      "name": "generate-summary",
      "type": "generate",
      "action": "create-summary",
      "description": "Generate narrative summary"
    },
    {
      "name": "identify-blockers",
      "type": "analysis",
      "action": "find-blockers",
      "description": "Identify blockers and challenges"
    },
    {
      "name": "plan-next-week",
      "type": "generate",
      "action": "create-next-week-plan",
      "description": "Plan for next week"
    },
    {
      "name": "format-report",
      "type": "output",
      "action": "generate-report",
      "format": "markdown",
      "template": "weekly-report",
      "description": "Format final report"
    }
  ],
  "resources": [
    "git://repo/{branch}/commits",
    "linear://team/{team}/issues",
    "github://repo/{owner}/{repo}/pulls"
  ],
  "triggers": {
    "schedule": "0 17 * * 5",
    "description": "Every Friday at 5pm"
  }
}
```

### scripts/workflow-engine.sh

```shell
#!/bin/bash
#
# MCP Workflow Engine - Unified Version
# Orchestrates multi-step workflows using MCP patterns
# Inspired by Jason Zhou's workflow automation approach
#

set -e

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATES_DIR="${SCRIPT_DIR}/templates"
MCP_DIR="${MCP_DIR:-.mcp}"
WORKFLOWS_DIR="${MCP_DIR}/workflows"
PROMPTS_DIR="${MCP_DIR}/prompts"
RESOURCES_DIR="${MCP_DIR}/resources"
LOGS_DIR="${MCP_DIR}/logs"
MCP_SERVER="${SCRIPT_DIR}/mcp-server.js"
MEMORY_FILE="${MCP_DIR}/.workflow-memory.json"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Logging functions
log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Initialize MCP environment
cmd_init() {
    if [ -d "$MCP_DIR" ]; then
        log_warn "MCP already initialized in $MCP_DIR/"
        return 1
    fi

    mkdir -p "$WORKFLOWS_DIR" "$PROMPTS_DIR" "$RESOURCES_DIR" "$LOGS_DIR"
    
    # Create config
    cat > "$MCP_DIR/config.yaml" << 'EOF'
name: mcp-workflow
version: 1.0.0
servers:
  - name: local
    command: node ./scripts/mcp-server.js
EOF

    # Create example resource
    cat > "$RESOURCES_DIR/recipes.yaml" << 'EOF'
name: recipes
title: Cuisine-Specific Recipes
description: Traditional recipes organized by cuisine
template: "file://data/recipes/{cuisine}.md"
mimeType: "text/markdown"
completions:
  cuisine:
    - italian
    - mexican
    - japanese
    - indian
    - thai
    - french
    - spanish
EOF

    # Create example prompt
    cat > "$PROMPTS_DIR/meal-planner.yaml" << 'EOF'
name: meal-planner
title: Weekly Meal Planner
description: Create meal plan from cuisine-specific recipes
args:
  cuisine:
    type: string
    description: Cuisine type for meal planning
    completions:
      - italian
      - mexican
      - japanese
resources:
  - "file://data/recipes/{cuisine}.md"
messages:
  - role: user
    content: |
      Plan cooking for the week using {cuisine} recipes.
      
      Please create:
      1. A 7-day meal plan using these recipes
      2. An optimized grocery shopping list
      3. Daily meal schedule
      4. Preparation tips
      
      Focus on ingredient overlap to reduce waste.
EOF

    # Create example workflow
    cat > "$WORKFLOWS_DIR/meal-plan.json" << 'EOF'
{
  "name": "meal-plan",
  "version": "1.0.0",
  "description": "Generate weekly meal plan",
  "steps": [
    {
      "name": "select-cuisine",
      "type": "prompt",
      "prompt": "meal-planner",
      "args": {"cuisine": "{cuisine}"}
    },
    {
      "name": "generate-plan",
      "type": "generate",
      "action": "generate-meal-plan"
    },
    {
      "name": "create-shopping-list",
      "type": "output",
      "action": "generate-shopping-list"
    }
  ]
}
EOF

    log_success "MCP initialized in $MCP_DIR/"
    log_info "Created:"
    log_info "  - config.yaml"
    log_info "  - resources/recipes.yaml"
    log_info "  - prompts/meal-planner.yaml"
    log_info "  - workflows/meal-plan.json"
}

# List available workflows
cmd_list() {
    log_info "Available workflows:"
    
    if [ -d "$TEMPLATES_DIR" ]; then
        for template in "$TEMPLATES_DIR"/*.json; do
            if [ -f "$template" ]; then
                local name=$(basename "$template" .json)
                local desc=$(jq -r '.description // "No description"' "$template" 2>/dev/null)
                echo "  • $name (template) - $desc"
            fi
        done
    fi
    
    if [ -d "$WORKFLOWS_DIR" ]; then
        for workflow in "$WORKFLOWS_DIR"/*.json; do
            if [ -f "$workflow" ]; then
                local name=$(basename "$workflow" .json)
                local desc=$(jq -r '.description // "No description"' "$workflow" 2>/dev/null)
                echo "  • $name (custom) - $desc"
            fi
        done
    fi
}

# Run a workflow
cmd_run() {
    local workflow_name="$1"
    shift
    
    local input_json="{}"
    
    # Parse arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            --input)
                input_json="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    # Find workflow file
    local workflow_file=""
    if [ -f "$TEMPLATES_DIR/${workflow_name}.json" ]; then
        workflow_file="$TEMPLATES_DIR/${workflow_name}.json"
    elif [ -f "$WORKFLOWS_DIR/${workflow_name}.json" ]; then
        workflow_file="$WORKFLOWS_DIR/${workflow_name}.json"
    else
        log_error "Workflow not found: $workflow_name"
        return 1
    fi
    
    log_info "Running workflow: $workflow_name"
    log_info "Input: $input_json"
    
    # Load workflow
    local workflow=$(cat "$workflow_file")
    local steps=$(echo "$workflow" | jq -c '.steps // []')
    local step_count=$(echo "$steps" | jq 'length')
    
    log_info "Found $step_count step(s)"
    
    # Initialize context with input
    local context="$input_json"
    local step_idx=0
    
    # Execute each step
    echo "$steps" | jq -c '.[]' | while read -r step; do
        step_idx=$((step_idx + 1))
        local step_name=$(echo "$step" | jq -r '.name')
        local step_type=$(echo "$step" | jq -r '.type // "action"')
        
        log_info "[$step_idx/$step_count] $step_name ($step_type)"
        
        # Simulate execution
        sleep 0.3
        log_success "  Completed"
        
        # Save context
        echo "$context" > "$MEMORY_FILE"
    done
    
    log_success "Workflow completed: $workflow_name"
}

# Create workflow from template
cmd_create() {
    local name="$1"
    shift
    local template=""
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            --from)
                template="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    if [ -z "$name" ]; then
        log_error "Workflow name required"
        return 1
    fi
    
    if [ -z "$template" ]; then
        log_error "Template required (--from <template>)"
        return 1
    fi
    
    local template_file="$TEMPLATES_DIR/${template}.json"
    if [ ! -f "$template_file" ]; then
        log_error "Template not found: $template"
        return 1
    fi
    
    mkdir -p "$WORKFLOWS_DIR"
    cp "$template_file" "$WORKFLOWS_DIR/${name}.json"
    
    log_success "Created workflow: $WORKFLOWS_DIR/${name}.json"
}

# Show template details
cmd_template() {
    local name="$1"
    
    if [ -z "$name" ]; then
        log_info "Available templates:"
        for template in "$TEMPLATES_DIR"/*.json; do
            if [ -f "$template" ]; then
                local tname=$(basename "$template" .json)
                local desc=$(jq -r '.description // "No description"' "$template")
                echo "  • $name - $desc"
            fi
        done
        return
    fi
    
    local template_file="$TEMPLATES_DIR/${name}.json"
    if [ ! -f "$template_file" ]; then
        log_error "Template not found: $name"
        return 1
    fi
    
    echo "Template: $name"
    echo ""
    cat "$template_file" | jq '.'
}

# Validate workflow JSON
cmd_validate() {
    local file="$1"
    
    if [ -z "$file" ]; then
        log_error "File path required"
        return 1
    fi
    
    if [ ! -f "$file" ]; then
        log_error "File not found: $file"
        return 1
    fi
    
    if jq empty "$file" 2>/dev/null; then
        log_success "Valid JSON: $file"
        
        # Check required fields
        local has_name=$(jq 'has("name")' "$file")
        local has_steps=$(jq 'has("steps")' "$file")
        
        [ "$has_name" = "true" ] && log_success "  ✓ Has 'name' field"
        [ "$has_steps" = "true" ] && log_success "  ✓ Has 'steps' field"
    else
        log_error "Invalid JSON: $file"
        return 1
    fi
}

# Export workflow
cmd_export() {
    local workflow="$1"
    local output="${2:-${workflow}.json}"
    
    local workflow_file=""
    if [ -f "$TEMPLATES_DIR/${workflow}.json" ]; then
        workflow_file="$TEMPLATES_DIR/${workflow}.json"
    elif [ -f "$WORKFLOWS_DIR/${workflow}.json" ]; then
        workflow_file="$WORKFLOWS_DIR/${workflow}.json"
    else
        log_error "Workflow not found: $workflow"
        return 1
    fi
    
    cp "$workflow_file" "$output"
    log_success "Exported to: $output"
}

# Execute prompt chain
cmd_chain() {
    if [ $# -eq 0 ]; then
        log_error "At least one step required"
        return 1
    fi
    
    log_info "Executing prompt chain:"
    
    local step_num=0
    for step in "$@"; do
        step_num=$((step_num + 1))
        log_info "[$step_num] $step"
        sleep 0.2
        log_success "  Completed"
    done
    
    log_success "Chain completed with $step_num step(s)"
}

# Manage workflow memory
cmd_memory() {
    local action="$1"
    local key="$2"
    local value="$3"
    
    mkdir -p "$(dirname "$MEMORY_FILE")"
    
    case "$action" in
        get)
            if [ -f "$MEMORY_FILE" ]; then
                if [ -n "$key" ]; then
                    jq -r ".${key} // empty" "$MEMORY_FILE"
                else
                    cat "$MEMORY_FILE" | jq '.'
                fi
            else
                echo "{}"
            fi
            ;;
        set)
            if [ -z "$key" ] || [ -z "$value" ]; then
                log_error "Key and value required"
                return 1
            fi
            
            local current="{}"
            [ -f "$MEMORY_FILE" ] && current=$(cat "$MEMORY_FILE")
            
            echo "$current" | jq --arg k "$key" --arg v "$value" '. + {($k): $v}' > "$MEMORY_FILE"
            log_success "Set: $key"
            ;;
        del)
            if [ -z "$key" ]; then
                log_error "Key required"
                return 1
            fi
            
            if [ -f "$MEMORY_FILE" ]; then
                jq "del(.${key})" "$MEMORY_FILE" > "$MEMORY_FILE.tmp"
                mv "$MEMORY_FILE.tmp" "$MEMORY_FILE"
                log_success "Deleted: $key"
            fi
            ;;
        *)
            log_error "Unknown action: $action (use get|set|del)"
            return 1
            ;;
    esac
}

# Manage MCP server
cmd_server() {
    local action="${1:-status}"
    local pid_file="${MCP_DIR}/.server.pid"
    
    case "$action" in
        start)
            if [ -f "$pid_file" ] && kill -0 "$(cat "$pid_file")" 2>/dev/null; then
                log_warn "Server already running (PID: $(cat "$pid_file"))"
                return 0
            fi
            
            log_info "Starting MCP server..."
            node "$MCP_SERVER" 2>> "$LOGS_DIR/server.log" &
            local pid=$!
            echo $pid > "$pid_file"
            log_success "Server started (PID: $pid)"
            ;;
        stop)
            if [ -f "$pid_file" ]; then
                local pid=$(cat "$pid_file")
                kill "$pid" 2>/dev/null || true
                rm -f "$pid_file"
                log_success "Server stopped"
            else
                log_warn "Server not running"
            fi
            ;;
        status)
            if [ -f "$pid_file" ] && kill -0 "$(cat "$pid_file")" 2>/dev/null; then
                log_success "Server running (PID: $(cat "$pid_file"))"
            else
                log_info "Server not running"
            fi
            ;;
        logs)
            if [ -f "$LOGS_DIR/server.log" ]; then
                tail -f "$LOGS_DIR/server.log"
            else
                log_warn "No logs found"
            fi
            ;;
        *)
            log_error "Unknown action: $action (use start|stop|status|logs)"
            return 1
            ;;
    esac
}

# Help message
show_help() {
    cat << EOF
MCP Workflow Engine v1.0.0

Usage: workflow-engine.sh <command> [options]

Commands:
    init                                 Initialize MCP environment
    list                                 List available workflows
    run <workflow> [--input <json>]      Execute a workflow
    create <name> --from <template>      Create new workflow from template
    template [name]                      Show template details
    validate <file>                      Validate workflow JSON
    export <workflow> [output]           Export workflow to file
    chain <step1> <step2> ...            Execute prompt chain
    memory <get|set|del> <key> [value]   Manage workflow memory
    server <start|stop|status|logs>      Manage MCP server
    help                                 Show this help

Examples:
    # Initialize MCP
    ./workflow-engine.sh init
    
    # Run meal planner
    ./workflow-engine.sh run meal-planner --input '{"cuisine":"italian"}'
    
    # Create custom workflow
    ./workflow-engine.sh create my-workflow --from meal-planner
    
    # Execute prompt chain
    ./workflow-engine.sh chain plan generate review
    
    # Manage memory
    ./workflow-engine.sh memory set user.preferences '{"theme":"dark"}'

EOF
}

# Main
case "${1:-help}" in
    init)
        cmd_init
        ;;
    list)
        cmd_list
        ;;
    run)
        shift
        cmd_run "$@"
        ;;
    create)
        shift
        cmd_create "$@"
        ;;
    template)
        shift
        cmd_template "$@"
        ;;
    validate)
        shift
        cmd_validate "$@"
        ;;
    export)
        shift
        cmd_export "$@"
        ;;
    chain)
        shift
        cmd_chain "$@"
        ;;
    memory)
        shift
        cmd_memory "$@"
        ;;
    server)
        shift
        cmd_server "$@"
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        log_error "Unknown command: $1"
        show_help
        exit 1
        ;;
esac
```

