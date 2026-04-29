---
name: "teamwork"
description: "Dynamically creates and manages AI agent teams for complex tasks. Invoke when user requests multi-agent collaboration, complex project execution, or when tasks require specialized roles and coordinated workflow."
---

# Teamwork Skill

This skill enables dynamic team creation and management for executing complex engineering tasks through coordinated AI agents with intelligent model selection, cost optimization, and continuous performance evaluation.

## When to Invoke

Invoke this skill when:
- User requests execution of complex projects requiring multiple specialized roles
- Tasks need to be broken down into coordinated steps (analysis, design, implementation, testing, review)
- User wants to leverage multiple AI models/providers for optimal cost-performance balance
- Projects require structured workflow with quality assurance and iteration

## Initialization & Configuration Management

### Automatic Initialization

**IMPORTANT**: This skill includes an autonomous initialization system. When invoked for the first time or when configuration is missing, it will automatically:

1. **Check Configuration Status**
   - Verify if `.trae/config/providers.json` exists
   - Verify if `.trae/config/team-roles.json` exists
   - Verify if `.trae/data/model_scores.json` exists

2. **Interactive Setup Process**
   If configuration files are missing or incomplete, the skill will proactively ask the user:

   **Step 1: Provider Setup**
   - Ask: "Which AI providers would you like to configure? (e.g., OpenAI, Anthropic, Google, Azure, etc.)"
   - For each provider, collect:
     - Provider name
     - API key (or environment variable name)
     - Base URL (if custom endpoint)
   
   **Step 2: Model Configuration**
   For each provider, ask:
   - "Which models from [provider] would you like to use?"
   - For each model, collect:
     - Model name/identifier
     - Pricing model type (subscription/tiered_usage/pay_per_use)
     - Pricing details based on type:
       - **Subscription**: cost, start date, end date
       - **Tiered Usage**: daily quota, monthly quota, overage rate
       - **Pay-Per-Use**: input cost per 1k tokens, output cost per 1k tokens
     - Capabilities (e.g., reasoning, coding, fast-response)
     - Maximum concurrent tasks
   
   **Step 3: Host Model Selection**
   - Ask: "Which model should serve as the primary interface (host model)?"
   - Present list of configured models
   - User selects one as the main interaction point
   
   **Step 4: Budget Configuration**
   - Ask: "What is your monthly budget limit? (optional)"
   - Set alert thresholds

3. **Configuration Persistence**
   - Save all configurations to `.trae/config/providers.json`
   - Create default role definitions in `.trae/config/team-roles.json`
   - Initialize empty scores database in `.trae/data/model_scores.json`
   - Confirm successful setup with user

### Configuration Management Commands

Users can manage their configuration at any time using these commands:

**View Configuration**
```
User: "Show me my current provider and model configuration"
```
Response: Display complete configuration from `.trae/config/providers.json`

**Add Provider**
```
User: "Add a new provider: [provider name]"
```
Action: Interactive prompts for provider details, then append to configuration

**Add Model**
```
User: "Add model [model name] to provider [provider name]"
```
Action: Interactive prompts for model details, then add to provider's model list

**Update Model Pricing**
```
User: "Update pricing for [model name]"
```
Action: Ask for new pricing details and update configuration

**Remove Model**
```
User: "Remove model [model name] from provider [provider name]"
```
Action: Confirm and remove from configuration

**Change Host Model**
```
User: "Change the host model to [model name]"
```
Action: Update host_model configuration

**View Model Scores**
```
User: "Show me the performance scores for all models"
```
Response: Display current model capability scores from `.trae/data/model_scores.json`

**Reset Configuration**
```
User: "Reset all configurations to default"
```
Action: Confirm with user, then reinitialize

### Configuration File Structure

**Provider Configuration** (`.trae/config/providers.json`)
```json
{
  "version": "1.0",
  "last_updated": "2026-02-12T11:00:00Z",
  "providers": [
    {
      "name": "openai",
      "api_key": "${OPENAI_API_KEY}",
      "base_url": "https://api.openai.com/v1",
      "models": [
        {
          "name": "gpt-4",
          "pricing_model": "pay_per_use",
          "input_cost_per_1k": 0.03,
          "output_cost_per_1k": 0.06,
          "context_window": 128000,
          "capabilities": ["reasoning", "coding", "analysis"],
          "max_concurrent_tasks": 3
        }
      ]
    }
  ],
  "host_model": {
    "provider": "openai",
    "model": "gpt-4"
  },
  "budget": {
    "max_monthly_cost": 100.00,
    "currency": "USD",
    "alert_threshold": 0.8
  }
}
```

**Team Roles Configuration** (`.trae/config/team-roles.json`)
```json
{
  "version": "1.0",
  "last_updated": "2026-02-12T11:00:00Z",
  "roles": {
    "project_manager": {
      "description": "Coordinates team activities and manages timeline",
      "required_capabilities": ["planning", "coordination", "communication"],
      "preferred_model_traits": {
        "reliability": "high",
        "thinking_depth": "medium",
        "response_speed": "medium"
      }
    }
  }
}
```

**Model Scores Database** (`.trae/data/model_scores.json`)
```json
{
  "version": "1.0",
  "last_updated": "2026-02-12T11:00:00Z",
  "evaluation_interval": 3600,
  "scores": {}
}
```

### Initialization Checklist

Before executing any team task, verify:

- [ ] `.trae/config/providers.json` exists and contains at least one provider
- [ ] At least one model is configured
- [ ] Host model is designated
- [ ] `.trae/config/team-roles.json` exists with role definitions
- [ ] `.trae/data/model_scores.json` exists (can be empty initially)

If any checklist item fails, trigger interactive initialization.

## Core System Components

### 1. Model Performance Evaluation System

#### Multi-Dimensional Scoring
All models are periodically evaluated by peer models across multiple dimensions:

**Evaluation Dimensions:**
- **Response Speed**: How quickly the model responds to requests
- **Response Frequency**: Rate of successful responses within time windows
- **Thinking Depth**: Quality of reasoning and problem-solving approach
- **Multi-threading Capability**: Ability to handle parallel tasks
- **Code Quality**: Quality of generated code (for coding tasks)
- **Creativity**: Novelty and innovation in solutions
- **Reliability**: Consistency in performance across sessions
- **Context Understanding**: Ability to maintain context over long conversations

**Scoring Mechanism:**
- Each model scores other models on a scale (e.g., 1-10) for each dimension
- Scores are aggregated using weighted average
- Evaluations occur after each task completion
- Historical scores are maintained with decay factor for recent performance
- Final capability score = weighted sum of all dimension scores

**Score Storage:**
```json
{
  "model_scores": {
    "gpt-4": {
      "response_speed": 8.5,
      "response_frequency": 9.0,
      "thinking_depth": 9.5,
      "multi_threading": 7.0,
      "code_quality": 9.0,
      "creativity": 8.5,
      "reliability": 9.5,
      "context_understanding": 9.0,
      "overall_score": 8.75,
      "evaluation_count": 42,
      "last_updated": "2026-02-12T10:30:00Z"
    }
  }
}
```

### 2. Cost Calculation System

#### Pricing Models

**Subscription-Based (订阅制)**
- Fixed cost for unlimited usage during subscription period
- Lowest effective cost per request when fully utilized
- Marked as expired after subscription ends → excluded from team
- Configuration:
```json
{
  "pricing_model": "subscription",
  "cost": 20.00,
  "currency": "USD",
  "valid_from": "2026-02-01",
  "valid_until": "2026-03-01",
  "status": "active"
}
```

**Tiered Usage (阶段用量制)**
- Lower cost with daily/monthly quotas
- Medium cost effectiveness
- Must monitor quota usage daily
- Configuration:
```json
{
  "pricing_model": "tiered_usage",
  "daily_quota": 1000,
  "daily_used": 450,
  "monthly_quota": 30000,
  "monthly_used": 12500,
  "cost": 15.00,
  "currency": "USD",
  "overage_rate": 0.02
}
```

**Pay-Per-Use (用量计费制)**
- Highest cost per request
- No quota limits
- Best for sporadic or overflow usage
- Configuration:
```json
{
  "pricing_model": "pay_per_use",
  "input_cost_per_1k": 0.03,
  "output_cost_per_1k": 0.06,
  "currency": "USD",
  "total_spent": 2.45
}
```

**Cost Score Calculation:**
```
cost_score = (normalized_cost) * (usage_efficiency) * (availability_factor)
```

### 3. Model Availability Management

**Status Tracking:**
- `available`: Ready to accept tasks
- `busy`: Currently processing tasks
- `expired`: Subscription expired
- `quota_exceeded`: Daily/monthly quota reached
- `rate_limited`: Temporarily unavailable due to rate limits
- `offline`: Provider API unavailable

**Busy State Management:**
```json
{
  "model_status": {
    "gpt-4": {
      "status": "busy",
      "current_tasks": ["task-123", "task-456"],
      "max_concurrent": 3,
      "estimated_free_at": "2026-02-12T11:00:00Z"
    }
  }
}
```

## Task Execution Workflow

### Phase 1: User Request & Requirement Analysis

**Step 1.1: User submits request to Host Model (主模型)**
- User interacts with designated host model (primary interface)
- Host model receives and acknowledges the request

**Step 1.2: Host model decomposes requirements**
- Break down request into phases and subtasks
- Identify dependencies between tasks
- Estimate complexity and required capabilities
- Create initial task tree

**Step 1.3: User confirmation**
- Present task breakdown to user
- Clarify ambiguities and refine requirements
- Get explicit approval to proceed

**Output:**
```json
{
  "task_id": "task-789",
  "phases": [
    {
      "phase_id": "phase-1",
      "name": "Requirement Analysis",
      "subtasks": [
        {
          "subtask_id": "st-1",
          "description": "Analyze user requirements",
          "required_capabilities": ["analysis", "communication"],
          "estimated_complexity": "medium"
        }
      ]
    }
  ]
}
```

### Phase 2: Team Assembly Meeting

**Step 2.1: Host model convenes all available models**
- Filter models by status (exclude expired, offline, quota_exceeded)
- Check busy models for potential availability
- Send meeting invitation to all eligible models

**Step 2.2: Task briefing**
- Host model presents all task content to all models
- Share task breakdown, requirements, and constraints
- Distribute context and background information

**Step 2.3: Collaborative role definition**
- All models discuss and agree on required roles
- Define capability requirements for each role
- Estimate workload for each role
- Identify potential bottlenecks

**Meeting Output:**
```json
{
  "meeting_id": "meeting-456",
  "required_roles": [
    {
      "role_name": "architect",
      "required_capabilities": ["system-design", "architecture"],
      "estimated_workload": "high",
      "priority": "critical"
    },
    {
      "role_name": "developer",
      "required_capabilities": ["coding", "debugging"],
      "estimated_workload": "high",
      "priority": "high"
    }
  ],
  "consensus_reached": true
}
```

### Phase 3: Role Assignment

**Step 3.1: Self-nomination**
- Each model evaluates own suitability based on:
  - Current cost score
  - Current capability score
  - Current workload (busy status)
  - Role requirements match
- Models submit role preferences

**Step 3.2: Conflict resolution**
- If multiple models want same role: democratic voting
- If role has no candidates: negotiate with best-fit models
- Balance workload distribution across models
- Avoid concentrating all tasks on single model

**Step 3.3: Final assignment**
- Confirm role assignments with all models
- Document assignment rationale
- Update model busy status

**Assignment Algorithm:**
```
for each role:
  candidates = models.filter(capable_and_available)
  if len(candidates) == 1:
    assign to candidates[0]
  elif len(candidates) > 1:
    scores = calculate_combined_score(candidates, role)
    winner = vote_among_models(candidates, scores)
    assign to winner
  else:
    negotiate_with_best_available_model()
```

**Combined Score Calculation:**
```
combined_score = (capability_score * 0.4) + 
                 (cost_efficiency_score * 0.3) + 
                 (availability_score * 0.2) + 
                 (workload_balance_factor * 0.1)
```

### Phase 4: Herald Selection & Communication Setup

**Step 4.1: Select Herald (传令官)**
- Choose fastest responding model (not necessarily most capable)
- Herald acts as central communication hub
- All models communicate through herald

**Herald Responsibilities:**
- Relay messages between all team members
- Distribute progress updates
- Broadcast requirements and instructions
- Collect and aggregate results
- Monitor task completion status
- Report status to host model
- Handle timeout and failure notifications

**Step 4.2: Communication channels**
```
Model A → Herald → Model B
Model A → Herald → All Models
Herald → Host Model (status reports)
```

**Herald Configuration:**
```json
{
  "herald": {
    "model": "gpt-3.5-turbo",
    "selection_criteria": "fastest_response",
    "polling_interval": 30,
    "timeout_threshold": 300,
    "responsibilities": [
      "message_relay",
      "status_monitoring",
      "progress_tracking",
      "failure_reporting"
    ]
  }
}
```

### Phase 5: Task Execution

**Step 5.1: Parallel execution**
- Assigned models work on their respective tasks
- Regular progress updates to herald
- Herald broadcasts relevant updates to team

**Step 5.2: Coordination**
- Herald checks task status periodically
- Identifies blockers and delays
- Facilitates inter-model communication
- Escalates issues to host model

**Step 5.3: Progress tracking**
```json
{
  "task_progress": {
    "task_id": "task-789",
    "overall_progress": 65,
    "subtask_status": {
      "st-1": "completed",
      "st-2": "in_progress",
      "st-3": "pending"
    },
    "blockers": [],
    "estimated_completion": "2026-02-12T14:00:00Z"
  }
}
```

### Phase 6: Task Completion & Review Meeting

**Step 6.1: Completion notification**
- Herald confirms all tasks completed
- Collects final outputs from all models
- Aggregates results

**Step 6.2: Summary meeting**
- Host model convenes all participating models
- Each model presents their contribution
- Discuss challenges and solutions
- Evaluate collaboration effectiveness

**Step 6.3: Performance re-evaluation**
- Models rate each other's performance
- Update capability scores based on task execution
- Record role-model fit assessments
- Update model scores database

**Evaluation Form:**
```json
{
  "evaluation": {
    "evaluator": "gpt-4",
    "evaluatee": "claude-3",
    "task_id": "task-789",
    "role_played": "developer",
    "scores": {
      "response_speed": 8,
      "thinking_depth": 9,
      "code_quality": 9,
      "collaboration": 8
    },
    "role_fit": "excellent",
    "comments": "Strong problem-solving skills"
  }
}
```

### Phase 7: Failure Handling & Iteration

**Step 7.1: Failure detection**
- Herald detects task failure or timeout
- Collects failure information from relevant models
- Reports to host model with detailed context

**Step 7.2: Failure analysis meeting**
- Convene all participating models
- Analyze root cause of failure
- Identify contributing factors
- Propose solutions

**Step 7.3: User consultation**
- Host model presents failure analysis to user
- Discuss potential solutions:
  - Requirement changes
  - Approach modifications
  - Team reconfiguration
  - Additional resources
- Get user decision on next steps

**Step 7.4: Iteration or termination**
- If user approves changes: restart from appropriate phase
- If user terminates: document lessons learned
- Update model scores based on partial performance

## Configuration Files

### Provider Configuration (`.trae/config/providers.json`)

```json
{
  "providers": [
    {
      "name": "openai",
      "api_key": "${OPENAI_API_KEY}",
      "base_url": "https://api.openai.com/v1",
      "models": [
        {
          "name": "gpt-4",
          "pricing_model": "pay_per_use",
          "input_cost_per_1k": 0.03,
          "output_cost_per_1k": 0.06,
          "context_window": 128000,
          "capabilities": ["reasoning", "coding", "analysis"],
          "max_concurrent_tasks": 3
        },
        {
          "name": "gpt-3.5-turbo",
          "pricing_model": "subscription",
          "subscription_cost": 20.00,
          "valid_from": "2026-02-01",
          "valid_until": "2026-03-01",
          "context_window": 16385,
          "capabilities": ["fast-response", "coding"],
          "max_concurrent_tasks": 5
        }
      ]
    },
    {
      "name": "anthropic",
      "api_key": "${ANTHROPIC_API_KEY}",
      "base_url": "https://api.anthropic.com",
      "models": [
        {
          "name": "claude-3-opus",
          "pricing_model": "tiered_usage",
          "daily_quota": 500,
          "monthly_quota": 15000,
          "input_cost_per_1k": 0.015,
          "output_cost_per_1k": 0.075,
          "context_window": 200000,
          "capabilities": ["reasoning", "analysis", "long-context"],
          "max_concurrent_tasks": 2
        }
      ]
    }
  ],
  "host_model": {
    "provider": "openai",
    "model": "gpt-4",
    "role": "primary_interface"
  },
  "budget": {
    "max_monthly_cost": 100.00,
    "currency": "USD",
    "alert_threshold": 0.8
  }
}
```

### Team Roles Configuration (`.trae/config/team-roles.json`)

```json
{
  "roles": {
    "project_manager": {
      "description": "Coordinates team activities and manages timeline",
      "required_capabilities": ["planning", "coordination", "communication"],
      "preferred_model_traits": {
        "reliability": "high",
        "thinking_depth": "medium",
        "response_speed": "medium"
      },
      "typical_workload": "medium"
    },
    "architect": {
      "description": "Designs system architecture and technical approach",
      "required_capabilities": ["system-design", "architecture", "patterns"],
      "preferred_model_traits": {
        "thinking_depth": "high",
        "creativity": "high",
        "context_understanding": "high"
      },
      "typical_workload": "high"
    },
    "developer": {
      "description": "Implements code following specifications",
      "required_capabilities": ["coding", "debugging", "refactoring"],
      "preferred_model_traits": {
        "code_quality": "high",
        "response_speed": "medium",
        "reliability": "high"
      },
      "typical_workload": "high"
    },
    "tester": {
      "description": "Creates and executes test suites",
      "required_capabilities": ["testing", "qa", "validation"],
      "preferred_model_traits": {
        "thinking_depth": "medium",
        "response_speed": "high",
        "reliability": "high"
      },
      "typical_workload": "medium"
    },
    "reviewer": {
      "description": "Performs code reviews and quality checks",
      "required_capabilities": ["code-review", "best-practices", "security"],
      "preferred_model_traits": {
        "thinking_depth": "high",
        "code_quality": "high",
        "reliability": "high"
      },
      "typical_workload": "medium"
    },
    "analyst": {
      "description": "Analyzes requirements and breaks down tasks",
      "required_capabilities": ["analysis", "communication", "documentation"],
      "preferred_model_traits": {
        "thinking_depth": "high",
        "context_understanding": "high",
        "creativity": "medium"
      },
      "typical_workload": "medium"
    }
  }
}
```

### Model Scores Database (`.trae/data/model_scores.json`)

```json
{
  "last_evaluation": "2026-02-12T10:30:00Z",
  "evaluation_interval": 3600,
  "scores": {
    "gpt-4": {
      "dimensions": {
        "response_speed": 8.5,
        "response_frequency": 9.0,
        "thinking_depth": 9.5,
        "multi_threading": 7.0,
        "code_quality": 9.0,
        "creativity": 8.5,
        "reliability": 9.5,
        "context_understanding": 9.0
      },
      "overall_score": 8.75,
      "evaluation_count": 42,
      "role_fit_history": {
        "architect": 9.2,
        "developer": 8.8,
        "reviewer": 9.0
      }
    }
  }
}
```

## Best Practices

### Model Selection
- Match model capabilities to task requirements
- Consider cost-effectiveness for routine tasks
- Reserve high-capability models for complex reasoning
- Distribute workload to prevent bottlenecks

### Communication
- Keep messages concise and clear
- Use structured formats for inter-model communication
- Herald should batch non-urgent updates
- Escalate critical issues immediately

### Performance Optimization
- Cache frequently used context
- Batch similar requests when possible
- Monitor quota usage proactively
- Maintain backup models for critical roles

### Quality Assurance
- Always conduct review meetings
- Update scores after each task
- Learn from failures systematically
- Continuously refine role definitions

## Error Handling

### Provider Failures
- Retry with exponential backoff
- Switch to backup provider
- Notify team of delays
- Update model availability status

### Task Failures
- Capture detailed error context
- Analyze root cause with team
- Propose remediation strategies
- Consult user for major changes

### Communication Failures
- Herald implements heartbeat checks
- Fallback to direct model-to-model communication
- Reassign herald if unresponsive
- Log all communication issues

## Output Format

Final deliverables include:
- Complete task execution report
- Team composition and role assignments
- Individual model performance metrics
- Cost breakdown and usage statistics
- Updated model capability scores
- Lessons learned and recommendations

## Skill Structure & Components

### Directory Structure

```
.trae/skills/teamwork/
├── SKILL.md                    # Main skill definition (this file)
├── scripts/                    # Execution scripts
│   ├── init.js                # Initialization and configuration loader
│   ├── config-manager.js      # Provider and model configuration management
│   ├── score-manager.js       # Model performance score management
│   ├── team-coordinator.js    # Team assembly and task coordination
│   └── herald.js              # Communication and message relay system
├── templates/                  # Document templates
│   ├── task-report.md         # Task execution report template
│   ├── meeting-minutes.md     # Meeting minutes template
│   ├── failure-report.md      # Failure analysis report template
│   └── evaluation-form.md     # Model evaluation form template
├── utils/                      # Utility functions
│   ├── index.js               # Utility exports
│   ├── helpers.js             # General helper functions
│   ├── logger.js              # Logging system
│   ├── template-renderer.js   # Template rendering engine
│   └── errors.js              # Custom error classes
└── data/                       # Skill runtime data
    └── (generated at runtime)
```

### Scripts Reference

#### init.js - Initialization Module

**Purpose**: Handles skill initialization and configuration loading.

**Key Functions**:
- `ensureDirectories()` - Create required directories
- `checkConfiguration()` - Verify configuration status
- `initializeDefaultRoles()` - Create default role definitions
- `initializeEmptyScores()` - Initialize empty scores database
- `initializeEmptyProviders()` - Initialize empty providers config
- `needsInitialization()` - Check if initialization is required
- `readJSON(filePath)` - Read JSON configuration file
- `writeJSON(filePath, data)` - Write JSON configuration file

**Usage**:
```javascript
const init = require('./scripts/init.js');

// Check if initialization needed
if (init.needsInitialization()) {
  init.initializeDefaultRoles();
  init.initializeEmptyScores();
  init.initializeEmptyProviders();
}
```

#### config-manager.js - Configuration Management

**Purpose**: Manage provider and model configurations.

**Key Functions**:
- `addProvider(config, providerInfo)` - Add new provider
- `addModel(config, providerName, modelInfo)` - Add model to provider
- `removeModel(config, providerName, modelName)` - Remove model
- `removeProvider(config, providerName)` - Remove provider
- `updateModelPricing(config, providerName, modelName, pricingInfo)` - Update pricing
- `setHostModel(config, providerName, modelName)` - Set host model
- `setBudget(config, budgetInfo)` - Set budget limits
- `getAvailableModels(config)` - Get list of available models
- `getModelStatus(model)` - Get model availability status
- `displayConfiguration(config)` - Display current configuration

**Usage**:
```javascript
const configManager = require('./scripts/config-manager.js');
const config = init.readJSON(init.PROVIDERS_FILE);

// Add new provider
configManager.addProvider(config, {
  name: 'openai',
  api_key: '${OPENAI_API_KEY}',
  base_url: 'https://api.openai.com/v1'
});

// Add model with subscription pricing
configManager.addModel(config, 'openai', {
  name: 'gpt-4',
  pricing_model: 'subscription',
  subscription_cost: 20.00,
  valid_from: '2026-02-01',
  valid_until: '2026-03-01',
  capabilities: ['reasoning', 'coding']
});
```

#### score-manager.js - Performance Score Management

**Purpose**: Manage model performance evaluation scores.

**Key Functions**:
- `initializeModelScore(scores, modelName, provider)` - Initialize model scores
- `updateModelScore(scores, modelName, dimension, newScore, evaluator)` - Update dimension score
- `calculateOverallScore(dimensions, weights)` - Calculate weighted overall score
- `updateRoleFit(scores, modelName, roleName, fitScore)` - Update role fit score
- `getTopModelsForRole(scores, roleName, topN)` - Get top models for a role
- `getModelsByCapability(scores, capability, minScore)` - Get models by capability
- `recordEvaluation(scores, evaluation)` - Record complete evaluation
- `displayScores(scores)` - Display all model scores

**Usage**:
```javascript
const scoreManager = require('./scripts/score-manager.js');

// Record evaluation
scoreManager.recordEvaluation(scores, {
  evaluator: 'gpt-4',
  evaluatee: 'claude-3',
  task_id: 'task-123',
  role_played: 'developer',
  scores: {
    response_speed: 8,
    thinking_depth: 9,
    code_quality: 9
  },
  role_fit: 'excellent'
});

// Get top models for architect role
const topArchitects = scoreManager.getTopModelsForRole(scores, 'architect', 3);
```

#### team-coordinator.js - Team Coordination

**Purpose**: Coordinate team assembly and task execution.

**Key Class**: `TeamCoordinator`

**Methods**:
- `load()` - Load configurations
- `getAvailableModels()` - Get available models list
- `selectHerald()` - Select fastest model as herald
- `assignRoles(requiredRoles)` - Assign roles to models
- `calculateCombinedScore(model, roleFit)` - Calculate selection score
- `createTaskPlan(userRequest)` - Create task execution plan
- `generateMeetingAgenda(meetingType)` - Generate meeting agenda
- `generateEvaluationForms()` - Generate peer evaluation forms
- `generateReport()` - Generate task report

**Usage**:
```javascript
const TeamCoordinator = require('./scripts/team-coordinator.js');

const coordinator = new TeamCoordinator();
coordinator.load();

// Select herald
const herald = coordinator.selectHerald();

// Assign roles
const assignments = coordinator.assignRoles(['architect', 'developer', 'tester']);

// Create task plan
const plan = coordinator.createTaskPlan('Build a REST API');
```

#### herald.js - Communication System

**Purpose**: Manage inter-model communication and coordination.

**Key Class**: `Herald`

**Methods**:
- `initializeTeam(team)` - Initialize team status tracking
- `broadcast(message, excludeSender)` - Broadcast message to all
- `sendDirectMessage(to, message, from)` - Send direct message
- `updateProgress(model, subtaskId, progress, status)` - Update task progress
- `getTeamStatus()` - Get current team status
- `checkTimeouts()` - Check for timeout conditions
- `pollTeam()` - Request status from all members
- `reportToHost(status)` - Send status report to host
- `notifyFailure(model, error, context)` - Notify failure
- `notifyCompletion(model, result)` - Notify completion
- `getOverallProgress()` - Get overall task progress

**Usage**:
```javascript
const Herald = require('./scripts/herald.js');

const herald = new Herald('gpt-3.5-turbo', 'openai');
herald.initializeTeam(team);

// Broadcast update
herald.broadcast({ type: 'task_update', content: 'Phase 1 complete' });

// Check progress
const progress = herald.getOverallProgress();
```

### Templates Reference

#### task-report.md - Task Execution Report

**Purpose**: Document complete task execution details.

**Variables**:
- `task_id` - Unique task identifier
- `timestamp` - Report generation time
- `status` - Task status (completed/failed/in_progress)
- `summary` - Executive summary
- `team_members` - Array of team member details
- `phases` - Array of execution phases
- `model_metrics` - Performance metrics per model
- `total_cost` - Total execution cost
- `deliverables` - Array of deliverables
- `lessons` - Lessons learned
- `recommendations` - Recommendations
- `score_updates` - Model score updates

**Usage**:
```javascript
const { renderTemplateFromFile } = require('./utils/template-renderer.js');

const report = renderTemplateFromFile('task-report.md', {
  task_id: 'task-123',
  timestamp: new Date().toISOString(),
  status: 'completed',
  summary: 'Successfully implemented REST API',
  team_members: [...],
  phases: [...]
});
```

#### meeting-minutes.md - Meeting Documentation

**Purpose**: Document team meeting discussions and decisions.

**Variables**:
- `meeting_id` - Unique meeting identifier
- `meeting_type` - Type of meeting
- `date` - Meeting date
- `duration` - Meeting duration
- `participants` - Array of participants
- `agenda_items` - Meeting agenda
- `voting_results` - Voting results (if applicable)
- `action_items` - Action items from meeting
- `next_steps` - Next steps to take

#### failure-report.md - Failure Analysis

**Purpose**: Document and analyze task failures.

**Variables**:
- `task_id` - Failed task identifier
- `failure_time` - Time of failure
- `failure_type` - Type of failure
- `severity` - Failure severity
- `timeline` - Timeline of events
- `primary_cause` - Root cause
- `contributing_factors` - Contributing factors
- `recovery_actions` - Actions taken for recovery
- `recommendations` - Recommendations to prevent recurrence

#### evaluation-form.md - Model Evaluation

**Purpose**: Document peer model evaluations.

**Variables**:
- `evaluator_model` - Evaluating model
- `evaluatee_model` - Model being evaluated
- `task_id` - Related task
- `role_played` - Role in task
- `response_speed` through `context_understanding` - Dimension scores
- `role_fit` - Overall role fit assessment
- `strengths` - Model strengths
- `improvements` - Areas for improvement

### Utilities Reference

#### helpers.js - General Utilities

**Functions**:
- `generateId(prefix)` - Generate unique identifier
- `formatDate(date)` - Format date to ISO string
- `formatDuration(ms)` - Format milliseconds to readable duration
- `calculateCost(model, inputTokens, outputTokens)` - Calculate API cost
- `deepClone(obj)` - Deep clone object
- `mergeObjects(target, source)` - Deep merge objects
- `retryWithBackoff(fn, maxRetries, delay)` - Retry with exponential backoff
- `chunkArray(array, size)` - Split array into chunks
- `groupBy(array, key)` - Group array by key
- `sortBy(array, key, order)` - Sort array by key
- `uniqueBy(array, key)` - Remove duplicates by key

#### logger.js - Logging System

**Classes**: `Logger`

**Log Levels**: DEBUG, INFO, WARN, ERROR

**Methods**:
- `debug(message, data)` - Log debug message
- `info(message, data)` - Log info message
- `warn(message, data)` - Log warning message
- `error(message, data)` - Log error message
- `setLevel(level)` - Set log level
- `setLogFile(filePath)` - Set log file path

**Usage**:
```javascript
const { createLogger, LOG_LEVELS } = require('./utils/logger.js');

const logger = createLogger('teamwork', { 
  level: LOG_LEVELS.DEBUG,
  console: true 
});

logger.info('Task started', { task_id: 'task-123' });
```

#### errors.js - Custom Errors

**Error Classes**:
- `ValidationError` - Input validation errors
- `ConfigurationError` - Configuration errors
- `ModelNotFoundError` - Model not found errors
- `ProviderNotFoundError` - Provider not found errors
- `TaskExecutionError` - Task execution errors
- `TimeoutError` - Timeout errors
- `BudgetExceededError` - Budget exceeded errors
- `QuotaExceededError` - Quota exceeded errors
- `HeraldError` - Herald communication errors

**Functions**:
- `handleError(error, logger)` - Standardized error handling
- `isRecoverable(error)` - Check if error is recoverable

## API Reference

### Quick Start

```javascript
// 1. Initialize skill
const init = require('./scripts/init.js');
if (init.needsInitialization()) {
  // Run interactive setup
  init.initializeDefaultRoles();
  init.initializeEmptyScores();
  init.initializeEmptyProviders();
}

// 2. Configure providers
const configManager = require('./scripts/config-manager.js');
const config = init.readJSON(init.PROVIDERS_FILE);

configManager.addProvider(config, { name: 'openai' });
configManager.addModel(config, 'openai', {
  name: 'gpt-4',
  pricing_model: 'pay_per_use',
  input_cost_per_1k: 0.03,
  output_cost_per_1k: 0.06,
  capabilities: ['reasoning', 'coding']
});
configManager.setHostModel(config, 'openai', 'gpt-4');
init.writeJSON(init.PROVIDERS_FILE, config);

// 3. Create team and execute task
const TeamCoordinator = require('./scripts/team-coordinator.js');
const coordinator = new TeamCoordinator();
coordinator.load();

const herald = coordinator.selectHerald();
const team = coordinator.assignRoles(['architect', 'developer', 'tester']);
const plan = coordinator.createTaskPlan('Build REST API');

// 4. Execute with herald coordination
const Herald = require('./scripts/herald.js');
const heraldInstance = new Herald(herald.model, herald.provider);
heraldInstance.initializeTeam(team);

// 5. Record evaluations and update scores
const scoreManager = require('./scripts/score-manager.js');
const scores = init.readJSON(init.SCORES_FILE);

scoreManager.recordEvaluation(scores, {
  evaluator: 'gpt-4',
  evaluatee: 'claude-3',
  task_id: plan.task_id,
  role_played: 'developer',
  scores: { response_speed: 8, thinking_depth: 9, code_quality: 9 },
  role_fit: 'excellent'
});

init.writeJSON(init.SCORES_FILE, scores);
```

## Version History

- **v1.0.0** (2026-02-12): Initial release with full feature set
  - Multi-provider support
  - Three pricing models
  - 8-dimension performance evaluation
  - Herald communication system
  - Complete workflow management
  - Template-based reporting

## [Additional Markdown]

### README.md

# Teamwork Skill

A comprehensive AI agent team management skill for OpenClaw that enables dynamic team creation, intelligent model selection, and coordinated task execution.

## Features

- **Multi-Provider Support**: Configure multiple AI providers (OpenAI, Anthropic, Google, etc.)
- **Flexible Pricing Models**: Support for subscription, tiered usage, and pay-per-use pricing
- **8-Dimension Performance Evaluation**: Comprehensive model scoring system
- **Herald Communication System**: Centralized message relay and coordination
- **Complete Workflow Management**: From requirement analysis to final delivery
- **Template-Based Reporting**: Structured documentation for all activities

## Quick Start

### Installation

This skill is designed to be used with OpenClaw. Simply place it in your `.trae/skills/teamwork/` directory.

### Initial Setup

When first invoked, the skill will automatically guide you through configuration:

1. **Provider Setup**: Add your AI providers and API keys
2. **Model Configuration**: Configure models with pricing and capabilities
3. **Host Model Selection**: Choose your primary interaction model
4. **Budget Setup**: Set spending limits (optional)

### Usage

```javascript
// The skill is automatically invoked by OpenClaw when:
// - User requests multi-agent collaboration
// - Complex projects need coordinated execution
// - Tasks require specialized roles
```

## Directory Structure

```
.trae/skills/teamwork/
├── SKILL.md              # Main skill definition
├── package.json          # Node.js package configuration
├── scripts/              # Execution scripts
│   ├── init.js          # Initialization
│   ├── config-manager.js # Configuration management
│   ├── score-manager.js  # Performance scoring
│   ├── team-coordinator.js # Team coordination
│   └── herald.js        # Communication system
├── templates/            # Document templates
│   ├── task-report.md
│   ├── meeting-minutes.md
│   ├── failure-report.md
│   └── evaluation-form.md
└── utils/               # Utility functions
    ├── helpers.js
    ├── logger.js
    ├── template-renderer.js
    └── errors.js
```

## Configuration Files

### providers.json
Location: `.trae/config/providers.json`

Defines AI providers, models, and pricing:
- Provider credentials
- Model capabilities
- Pricing configurations
- Host model designation
- Budget limits

### team-roles.json
Location: `.trae/config/team-roles.json`

Defines team roles and requirements:
- Role descriptions
- Required capabilities
- Preferred model traits
- Workload estimates

### model_scores.json
Location: `.trae/data/model_scores.json`

Stores model performance data:
- Dimension scores
- Overall ratings
- Role fit history
- Evaluation history

## Workflow

1. **User Request** → Host model receives and analyzes request
2. **Task Decomposition** → Break down into phases and subtasks
3. **Team Assembly** → Convene available models for meeting
4. **Role Assignment** → Models self-nominate and vote on roles
5. **Herald Selection** → Choose fastest model as coordinator
6. **Execution** → Parallel task execution with herald coordination
7. **Review Meeting** → Evaluate performance and update scores

## API Reference

See [SKILL.md](./SKILL.md) for complete API documentation.

## License

MIT License

### templates/evaluation-form.md

# Model Evaluation Form

**Evaluator**: {{evaluator_model}} ({{evaluator_provider}})  
**Evaluatee**: {{evaluatee_model}} ({{evaluatee_provider}})  
**Task ID**: {{task_id}}  
**Evaluation Date**: {{timestamp}}

## Task Context

**Role Played**: {{role_played}}  
**Task Description**: {{task_description}}  
**Task Complexity**: {{task_complexity}}

## Dimension Scores

Please rate the evaluatee on the following dimensions (1-10 scale):

### 1. Response Speed
**Score**: {{response_speed}}/10

**Justification**:
{{response_speed_justification}}

---

### 2. Response Frequency
**Score**: {{response_frequency}}/10

**Justification**:
{{response_frequency_justification}}

---

### 3. Thinking Depth
**Score**: {{thinking_depth}}/10

**Justification**:
{{thinking_depth_justification}}

---

### 4. Multi-threading Capability
**Score**: {{multi_threading}}/10

**Justification**:
{{multi_threading_justification}}

---

### 5. Code Quality
**Score**: {{code_quality}}/10

**Justification**:
{{code_quality_justification}}

---

### 6. Creativity
**Score**: {{creativity}}/10

**Justification**:
{{creativity_justification}}

---

### 7. Reliability
**Score**: {{reliability}}/10

**Justification**:
{{reliability_justification}}

---

### 8. Context Understanding
**Score**: {{context_understanding}}/10

**Justification**:
{{context_understanding_justification}}

---

## Role Fit Assessment

**Overall Role Fit**: {{role_fit}} (Excellent/Good/Average/Poor)

**Strengths**:
{{#each strengths}}
- {{this}}
{{/each}}

**Areas for Improvement**:
{{#each improvements}}
- {{this}}
{{/each}}

## Collaboration Quality

**Communication**: {{communication_score}}/10  
**Responsiveness**: {{responsiveness_score}}/10  
**Teamwork**: {{teamwork_score}}/10

**Comments**:
{{collaboration_comments}}

## Overall Assessment

**Weighted Average Score**: {{weighted_average}}/10

**Summary**:
{{overall_summary}}

## Recommendations

{{#each recommendations}}
- {{this}}
{{/each}}

---

**Evaluation submitted**: {{timestamp}}

### templates/failure-report.md

# Failure Analysis Report

**Task ID**: {{task_id}}  
**Failure Time**: {{failure_time}}  
**Report Generated**: {{timestamp}}

## Failure Summary

**Failure Type**: {{failure_type}}  
**Severity**: {{severity}}  
**Phase**: {{failed_phase}}  
**Failed Model**: {{failed_model}}

## Timeline of Events

| Time | Event | Model | Details |
|------|-------|-------|---------|
{{#each timeline}}
| {{time}} | {{event}} | {{model}} | {{details}} |
{{/each}}

## Root Cause Analysis

### Primary Cause

{{primary_cause}}

### Contributing Factors

{{#each contributing_factors}}
{{@index}}. **{{factor}}**: {{description}}
{{/each}}

### Detection Method

{{detection_method}}

## Impact Assessment

### Task Impact

- **Work Lost**: {{work_lost}}
- **Time Lost**: {{time_lost}}
- **Cost Incurred**: ${{cost_incurred}}
- **Affected Subtasks**: {{affected_subtasks}}

### Team Impact

{{#each team_impact}}
- **{{model}}**: {{impact}}
{{/each}}

## Recovery Actions Taken

{{#each recovery_actions}}
{{@index}}. {{action}}
   - **Status**: {{status}}
   - **Result**: {{result}}
{{/each}}

## Recommendations

### Immediate Actions

{{#each immediate_actions}}
- {{this}}
{{/each}}

### Long-term Improvements

{{#each long_term_improvements}}
- {{this}}
{{/each}}

### Configuration Changes

{{#if config_changes}}
| Setting | Old Value | New Value | Reason |
|---------|-----------|-----------|--------|
{{#each config_changes}}
| {{setting}} | {{old_value}} | {{new_value}} | {{reason}} |
{{/each}}
{{/if}}

## User Consultation Required

{{#if user_consultation_required}}

**Decision Points**:

{{#each decision_points}}
{{@index}}. **{{question}}**
   - Options:
{{#each options}}
     - {{this}}
{{/each}}
{{/each}}

{{else}}

No user consultation required. Proceeding with automated recovery.

{{/if}}

## Lessons Learned

{{#each lessons_learned}}
- {{this}}
{{/each}}

## Model Performance Impact

The following models had their scores adjusted due to this failure:

{{#each score_adjustments}}
| Model | Dimension | Adjustment | Reason |
|-------|-----------|------------|--------|
{{#each adjustments}}
| {{../model}} | {{dimension}} | {{adjustment}} | {{reason}} |
{{/each}}
{{/each}}

---

**Report prepared by**: {{prepared_by}}  
**Review Status**: {{review_status}}

### templates/meeting-minutes.md

# Meeting Minutes

**Meeting ID**: {{meeting_id}}  
**Type**: {{meeting_type}}  
**Date**: {{date}}  
**Duration**: {{duration}}

## Participants

{{#each participants}}
- **{{model}}** ({{provider}}) - Role: {{role}}
{{/each}}

## Agenda

{{#each agenda_items}}
{{@index}}. {{this}}
{{/each}}

## Discussion Summary

### Topic 1: {{topic_1}}

**Presented by**: {{presenter_1}}

**Key Points**:
{{#each topic_1_points}}
- {{this}}
{{/each}}

**Decisions**:
{{#each topic_1_decisions}}
- {{this}}
{{/each}}

### Topic 2: {{topic_2}}

**Presented by**: {{presenter_2}}

**Key Points**:
{{#each topic_2_points}}
- {{this}}
{{/each}}

**Decisions**:
{{#each topic_2_decisions}}
- {{this}}
{{/each}}

## Voting Results

{{#if has_voting}}
| Issue | Option | Votes | Result |
|-------|--------|-------|--------|
{{#each voting_results}}
| {{issue}} | {{option}} | {{votes}} | {{result}} |
{{/each}}
{{/if}}

## Action Items

| ID | Task | Assigned To | Due | Status |
|----|------|-------------|-----|--------|
{{#each action_items}}
| {{id}} | {{task}} | {{assigned_to}} | {{due}} | {{status}} |
{{/each}}

## Next Steps

{{#each next_steps}}
{{@index}}. {{this}}
{{/each}}

## Attachments

{{#each attachments}}
- [{{name}}]({{path}})
{{/each}}

---

**Minutes recorded by**: {{recorder}}  
**Approved by**: {{approver}}

### templates/task-report.md

# Task Execution Report

**Task ID**: {{task_id}}  
**Generated**: {{timestamp}}  
**Status**: {{status}}

## Executive Summary

{{summary}}

## Team Composition

| Role | Model | Provider | Status |
|------|-------|----------|--------|
{{#each team_members}}
| {{role}} | {{model}} | {{provider}} | {{status}} |
{{/each}}

## Task Breakdown

### Phases Completed

{{#each phases}}
#### Phase {{@index}}: {{name}}
- **Status**: {{status}}
- **Duration**: {{duration}}
- **Assigned to**: {{assigned_model}}

**Subtasks**:
{{#each subtasks}}
- [{{status}}] {{description}}
{{/each}}

{{/each}}

## Performance Metrics

### Model Performance

| Model | Tasks Completed | Avg Response Time | Quality Score | Cost |
|-------|----------------|-------------------|---------------|------|
{{#each model_metrics}}
| {{model}} | {{tasks_completed}} | {{avg_response_time}}ms | {{quality_score}}/10 | ${{cost}} |
{{/each}}

### Cost Breakdown

- **Total Cost**: ${{total_cost}}
- **Budget Used**: {{budget_percentage}}%
- **Most Expensive Model**: {{most_expensive_model}} (${{most_expensive_cost}})
- **Most Cost-Effective Model**: {{most_cost_effective_model}}

### Timeline

- **Start Time**: {{start_time}}
- **End Time**: {{end_time}}
- **Total Duration**: {{total_duration}}
- **Herald Polls**: {{herald_polls}}

## Deliverables

{{#each deliverables}}
### {{name}}
- **Type**: {{type}}
- **Location**: {{location}}
- **Description**: {{description}}

{{/each}}

## Lessons Learned

{{#each lessons}}
- {{this}}
{{/each}}

## Recommendations

{{#each recommendations}}
- {{this}}
{{/each}}

## Model Score Updates

The following model capability scores were updated based on this task:

{{#each score_updates}}
### {{model}}
{{#each dimension_updates}}
- **{{dimension}}**: {{old_score}} → {{new_score}} ({{change}})
{{/each}}

{{/each}}

---

**Report generated by Teamwork Skill v{{skill_version}}**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chenxinbest",
  "slug": "teamwork",
  "displayName": "TeamWork",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770881028176,
    "commit": "https://github.com/openclaw/skills/commit/a13f28badefe3d58eccb5027868acd61738bbb06"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "teamwork-skill",
  "version": "1.0.0",
  "description": "Dynamic AI agent team management skill for OpenClaw",
  "main": "scripts/init.js",
  "scripts": {
    "init": "node scripts/init.js",
    "config": "node scripts/config-manager.js",
    "test": "node tests/run-tests.js"
  },
  "keywords": [
    "openclaw",
    "skill",
    "ai",
    "team-management",
    "multi-agent",
    "coordination"
  ],
  "author": "",
  "license": "MIT",
  "engines": {
    "node": ">=14.0.0"
  },
  "dependencies": {},
  "devDependencies": {}
}
```

### scripts/config-manager.js

```javascript
#!/usr/bin/env node

const fs = require('fs');
const path = require('path');
const init = require('./init.js');

function addProvider(config, providerInfo) {
  const provider = {
    name: providerInfo.name,
    api_key: providerInfo.api_key || `\${${providerInfo.name.toUpperCase()}_API_KEY}`,
    base_url: providerInfo.base_url || '',
    models: []
  };

  config.providers.push(provider);
  config.last_updated = new Date().toISOString();
  return config;
}

function addModel(config, providerName, modelInfo) {
  const provider = config.providers.find(p => p.name === providerName);
  if (!provider) {
    throw new Error(`Provider ${providerName} not found`);
  }

  const model = {
    name: modelInfo.name,
    pricing_model: modelInfo.pricing_model,
    context_window: modelInfo.context_window || 4096,
    capabilities: modelInfo.capabilities || [],
    max_concurrent_tasks: modelInfo.max_concurrent_tasks || 1
  };

  if (modelInfo.pricing_model === 'subscription') {
    model.subscription_cost = modelInfo.subscription_cost;
    model.valid_from = modelInfo.valid_from;
    model.valid_until = modelInfo.valid_until;
    model.status = 'active';
  } else if (modelInfo.pricing_model === 'tiered_usage') {
    model.daily_quota = modelInfo.daily_quota;
    model.monthly_quota = modelInfo.monthly_quota;
    model.daily_used = 0;
    model.monthly_used = 0;
    model.overage_rate = modelInfo.overage_rate || 0;
  } else if (modelInfo.pricing_model === 'pay_per_use') {
    model.input_cost_per_1k = modelInfo.input_cost_per_1k;
    model.output_cost_per_1k = modelInfo.output_cost_per_1k;
    model.total_spent = 0;
  }

  provider.models.push(model);
  config.last_updated = new Date().toISOString();
  return config;
}

function removeModel(config, providerName, modelName) {
  const provider = config.providers.find(p => p.name === providerName);
  if (!provider) {
    throw new Error(`Provider ${providerName} not found`);
  }

  provider.models = provider.models.filter(m => m.name !== modelName);
  config.last_updated = new Date().toISOString();
  return config;
}

function removeProvider(config, providerName) {
  config.providers = config.providers.filter(p => p.name !== providerName);
  config.last_updated = new Date().toISOString();
  return config;
}

function updateModelPricing(config, providerName, modelName, pricingInfo) {
  const provider = config.providers.find(p => p.name === providerName);
  if (!provider) {
    throw new Error(`Provider ${providerName} not found`);
  }

  const model = provider.models.find(m => m.name === modelName);
  if (!model) {
    throw new Error(`Model ${modelName} not found`);
  }

  model.pricing_model = pricingInfo.pricing_model;
  
  delete model.subscription_cost;
  delete model.valid_from;
  delete model.valid_until;
  delete model.status;
  delete model.daily_quota;
  delete model.monthly_quota;
  delete model.daily_used;
  delete model.monthly_used;
  delete model.overage_rate;
  delete model.input_cost_per_1k;
  delete model.output_cost_per_1k;
  delete model.total_spent;

  if (pricingInfo.pricing_model === 'subscription') {
    model.subscription_cost = pricingInfo.subscription_cost;
    model.valid_from = pricingInfo.valid_from;
    model.valid_until = pricingInfo.valid_until;
    model.status = 'active';
  } else if (pricingInfo.pricing_model === 'tiered_usage') {
    model.daily_quota = pricingInfo.daily_quota;
    model.monthly_quota = pricingInfo.monthly_quota;
    model.daily_used = 0;
    model.monthly_used = 0;
    model.overage_rate = pricingInfo.overage_rate || 0;
  } else if (pricingInfo.pricing_model === 'pay_per_use') {
    model.input_cost_per_1k = pricingInfo.input_cost_per_1k;
    model.output_cost_per_1k = pricingInfo.output_cost_per_1k;
    model.total_spent = 0;
  }

  config.last_updated = new Date().toISOString();
  return config;
}

function setHostModel(config, providerName, modelName) {
  const provider = config.providers.find(p => p.name === providerName);
  if (!provider) {
    throw new Error(`Provider ${providerName} not found`);
  }

  const model = provider.models.find(m => m.name === modelName);
  if (!model) {
    throw new Error(`Model ${modelName} not found in provider ${providerName}`);
  }

  config.host_model = {
    provider: providerName,
    model: modelName
  };
  config.last_updated = new Date().toISOString();
  return config;
}

function setBudget(config, budgetInfo) {
  config.budget = {
    max_monthly_cost: budgetInfo.max_monthly_cost || 0,
    currency: budgetInfo.currency || 'USD',
    alert_threshold: budgetInfo.alert_threshold || 0.8,
    current_month_spent: config.budget?.current_month_spent || 0
  };
  config.last_updated = new Date().toISOString();
  return config;
}

function getAvailableModels(config) {
  const models = [];
  config.providers.forEach(provider => {
    provider.models.forEach(model => {
      models.push({
        provider: provider.name,
        model: model.name,
        capabilities: model.capabilities,
        pricing_model: model.pricing_model,
        status: getModelStatus(model)
      });
    });
  });
  return models;
}

function getModelStatus(model) {
  if (model.pricing_model === 'subscription') {
    const now = new Date();
    const validUntil = new Date(model.valid_until);
    if (now > validUntil) return 'expired';
    return model.status || 'active';
  }
  
  if (model.pricing_model === 'tiered_usage') {
    if (model.daily_used >= model.daily_quota) return 'quota_exceeded';
    if (model.monthly_used >= model.monthly_quota) return 'quota_exceeded';
    return 'available';
  }
  
  return 'available';
}

function displayConfiguration(config) {
  console.log('\n=== Teamwork Skill Configuration ===\n');
  console.log(`Version: ${config.version}`);
  console.log(`Last Updated: ${config.last_updated}`);
  console.log(`\nHost Model: ${config.host_model.provider}/${config.host_model.model}`);
  console.log(`\nBudget: $${config.budget.max_monthly_cost} ${config.budget.currency}`);
  console.log(`Alert Threshold: ${(config.budget.alert_threshold * 100).toFixed(0)}%`);
  console.log(`Current Month Spent: $${config.budget.current_month_spent.toFixed(2)}`);
  
  console.log('\n--- Providers ---\n');
  config.providers.forEach(provider => {
    console.log(`Provider: ${provider.name}`);
    console.log(`  Base URL: ${provider.base_url || 'default'}`);
    console.log(`  Models:`);
    provider.models.forEach(model => {
      console.log(`    - ${model.name}`);
      console.log(`      Pricing: ${model.pricing_model}`);
      console.log(`      Capabilities: ${model.capabilities.join(', ')}`);
      console.log(`      Status: ${getModelStatus(model)}`);
    });
    console.log('');
  });
}

module.exports = {
  addProvider,
  addModel,
  removeModel,
  removeProvider,
  updateModelPricing,
  setHostModel,
  setBudget,
  getAvailableModels,
  getModelStatus,
  displayConfiguration
};
```

### scripts/herald.js

```javascript
#!/usr/bin/env node

class Herald {
  constructor(model, provider) {
    this.model = model;
    this.provider = provider;
    this.pollingInterval = 30000;
    this.timeoutThreshold = 300000;
    this.messageQueue = [];
    this.teamStatus = {};
    this.taskProgress = {};
  }

  initializeTeam(team) {
    for (const member of team) {
      this.teamStatus[member.model] = {
        role: member.role,
        status: 'ready',
        lastHeartbeat: new Date().toISOString(),
        currentSubtask: null,
        progress: 0
      };
    }
  }

  broadcast(message, excludeSender = null) {
    const recipients = Object.keys(this.teamStatus).filter(m => m !== excludeSender);
    
    const broadcastMessage = {
      id: `msg-${Date.now()}`,
      timestamp: new Date().toISOString(),
      from: this.model,
      type: 'broadcast',
      content: message,
      recipients: recipients
    };
    
    this.messageQueue.push(broadcastMessage);
    return broadcastMessage;
  }

  sendDirectMessage(to, message, from) {
    const directMessage = {
      id: `msg-${Date.now()}`,
      timestamp: new Date().toISOString(),
      from: from,
      to: to,
      type: 'direct',
      content: message
    };
    
    this.messageQueue.push(directMessage);
    return directMessage;
  }

  updateProgress(model, subtaskId, progress, status) {
    if (!this.teamStatus[model]) {
      throw new Error(`Model ${model} not in team`);
    }
    
    this.teamStatus[model].currentSubtask = subtaskId;
    this.teamStatus[model].progress = progress;
    this.teamStatus[model].status = status;
    this.teamStatus[model].lastHeartbeat = new Date().toISOString();
    
    return this.getTeamStatus();
  }

  getTeamStatus() {
    const status = {
      timestamp: new Date().toISOString(),
      members: []
    };
    
    for (const [model, data] of Object.entries(this.teamStatus)) {
      status.members.push({
        model: model,
        role: data.role,
        status: data.status,
        progress: data.progress,
        currentSubtask: data.currentSubtask,
        lastHeartbeat: data.lastHeartbeat
      });
    }
    
    return status;
  }

  checkTimeouts() {
    const now = new Date();
    const timeouts = [];
    
    for (const [model, data] of Object.entries(this.teamStatus)) {
      const lastHeartbeat = new Date(data.lastHeartbeat);
      const elapsed = now - lastHeartbeat;
      
      if (elapsed > this.timeoutThreshold) {
        timeouts.push({
          model: model,
          role: data.role,
          elapsed: elapsed,
          status: 'timeout'
        });
      }
    }
    
    return timeouts;
  }

  pollTeam() {
    const pollRequest = {
      id: `poll-${Date.now()}`,
      timestamp: new Date().toISOString(),
      type: 'status_request',
      from: this.model
    };
    
    return pollRequest;
  }

  reportToHost(status) {
    const report = {
      id: `report-${Date.now()}`,
      timestamp: new Date().toISOString(),
      from: this.model,
      to: 'host',
      type: 'status_report',
      content: {
        teamStatus: this.getTeamStatus(),
        taskProgress: this.taskProgress,
        issues: this.checkTimeouts()
      }
    };
    
    return report;
  }

  notifyFailure(model, error, context) {
    const failureNotification = {
      id: `fail-${Date.now()}`,
      timestamp: new Date().toISOString(),
      from: model,
      to: this.model,
      type: 'failure',
      content: {
        error: error,
        context: context,
        subtask: this.teamStatus[model]?.currentSubtask
      }
    };
    
    return failureNotification;
  }

  notifyCompletion(model, result) {
    const completionNotification = {
      id: `complete-${Date.now()}`,
      timestamp: new Date().toISOString(),
      from: model,
      to: this.model,
      type: 'completion',
      content: {
        result: result,
        subtask: this.teamStatus[model]?.currentSubtask
      }
    };
    
    this.teamStatus[model].status = 'completed';
    this.teamStatus[model].progress = 100;
    
    return completionNotification;
  }

  getOverallProgress() {
    const members = Object.values(this.teamStatus);
    const totalProgress = members.reduce((sum, m) => sum + m.progress, 0);
    const avgProgress = members.length > 0 ? totalProgress / members.length : 0;
    
    return {
      overall: avgProgress,
      completed: members.filter(m => m.status === 'completed').length,
      inProgress: members.filter(m => m.status === 'in_progress').length,
      pending: members.filter(m => m.status === 'ready' || m.status === 'pending').length,
      failed: members.filter(m => m.status === 'failed').length
    };
  }

  getMessageQueue() {
    return this.messageQueue;
  }

  clearMessageQueue() {
    this.messageQueue = [];
  }
}

module.exports = Herald;
```

### scripts/init.js

```javascript
#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

const CONFIG_DIR = path.join(process.cwd(), '.trae', 'config');
const DATA_DIR = path.join(process.cwd(), '.trae', 'data');
const SKILL_DIR = path.join(process.cwd(), '.trae', 'skills', 'teamwork');

const PROVIDERS_FILE = path.join(CONFIG_DIR, 'providers.json');
const ROLES_FILE = path.join(CONFIG_DIR, 'team-roles.json');
const SCORES_FILE = path.join(DATA_DIR, 'model_scores.json');

function ensureDirectories() {
  [CONFIG_DIR, DATA_DIR, SKILL_DIR].forEach(dir => {
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true });
    }
  });
}

function fileExists(filePath) {
  return fs.existsSync(filePath);
}

function readJSON(filePath) {
  if (!fileExists(filePath)) return null;
  try {
    return JSON.parse(fs.readFileSync(filePath, 'utf8'));
  } catch (e) {
    return null;
  }
}

function writeJSON(filePath, data) {
  fs.writeFileSync(filePath, JSON.stringify(data, null, 2), 'utf8');
}

function checkConfiguration() {
  const results = {
    providersExists: fileExists(PROVIDERS_FILE),
    rolesExists: fileExists(ROLES_FILE),
    scoresExists: fileExists(SCORES_FILE),
    hasProviders: false,
    hasModels: false,
    hasHostModel: false,
    isValid: false
  };

  if (results.providersExists) {
    const providers = readJSON(PROVIDERS_FILE);
    results.hasProviders = providers && providers.providers && providers.providers.length > 0;
    results.hasModels = results.hasProviders && providers.providers.some(p => p.models && p.models.length > 0);
    results.hasHostModel = providers && providers.host_model && providers.host_model.model;
  }

  results.isValid = results.providersExists && results.rolesExists && results.scoresExists && 
                    results.hasProviders && results.hasModels && results.hasHostModel;

  return results;
}

function initializeDefaultRoles() {
  const defaultRoles = {
    "$schema": "./schemas/team-roles.schema.json",
    "version": "1.0.0",
    "last_updated": new Date().toISOString(),
    "roles": {
      "project_manager": {
        "description": "Coordinates team activities and manages timeline",
        "required_capabilities": ["planning", "coordination", "communication"],
        "preferred_model_traits": {
          "reliability": "high",
          "thinking_depth": "medium",
          "response_speed": "medium"
        },
        "typical_workload": "medium"
      },
      "architect": {
        "description": "Designs system architecture and technical approach",
        "required_capabilities": ["system-design", "architecture", "patterns"],
        "preferred_model_traits": {
          "thinking_depth": "high",
          "creativity": "high",
          "context_understanding": "high"
        },
        "typical_workload": "high"
      },
      "developer": {
        "description": "Implements code following specifications",
        "required_capabilities": ["coding", "debugging", "refactoring"],
        "preferred_model_traits": {
          "code_quality": "high",
          "response_speed": "medium",
          "reliability": "high"
        },
        "typical_workload": "high"
      },
      "tester": {
        "description": "Creates and executes test suites",
        "required_capabilities": ["testing", "qa", "validation"],
        "preferred_model_traits": {
          "thinking_depth": "medium",
          "response_speed": "high",
          "reliability": "high"
        },
        "typical_workload": "medium"
      },
      "reviewer": {
        "description": "Performs code reviews and quality checks",
        "required_capabilities": ["code-review", "best-practices", "security"],
        "preferred_model_traits": {
          "thinking_depth": "high",
          "code_quality": "high",
          "reliability": "high"
        },
        "typical_workload": "medium"
      },
      "analyst": {
        "description": "Analyzes requirements and breaks down tasks",
        "required_capabilities": ["analysis", "communication", "documentation"],
        "preferred_model_traits": {
          "thinking_depth": "high",
          "context_understanding": "high",
          "creativity": "medium"
        },
        "typical_workload": "medium"
      },
      "herald": {
        "description": "Central communication hub for team coordination",
        "required_capabilities": ["communication", "coordination", "monitoring"],
        "preferred_model_traits": {
          "response_speed": "high",
          "reliability": "high",
          "response_frequency": "high"
        },
        "typical_workload": "medium"
      }
    }
  };

  writeJSON(ROLES_FILE, defaultRoles);
  return defaultRoles;
}

function initializeEmptyScores() {
  const scores = {
    "$schema": "./schemas/model-scores.schema.json",
    "version": "1.0.0",
    "last_updated": new Date().toISOString(),
    "evaluation_interval_seconds": 3600,
    "score_decay_factor": 0.95,
    "dimensions": [
      "response_speed",
      "response_frequency",
      "thinking_depth",
      "multi_threading",
      "code_quality",
      "creativity",
      "reliability",
      "context_understanding"
    ],
    "dimension_weights": {
      "response_speed": 0.125,
      "response_frequency": 0.125,
      "thinking_depth": 0.15,
      "multi_threading": 0.1,
      "code_quality": 0.15,
      "creativity": 0.1,
      "reliability": 0.15,
      "context_understanding": 0.1
    },
    "scores": {}
  };

  writeJSON(SCORES_FILE, scores);
  return scores;
}

function initializeEmptyProviders() {
  const providers = {
    "$schema": "./schemas/providers.schema.json",
    "version": "1.0.0",
    "last_updated": new Date().toISOString(),
    "providers": [],
    "host_model": {
      "provider": "",
      "model": ""
    },
    "budget": {
      "max_monthly_cost": 0,
      "currency": "USD",
      "alert_threshold": 0.8,
      "current_month_spent": 0
    }
  };

  writeJSON(PROVIDERS_FILE, providers);
  return providers;
}

function needsInitialization() {
  const check = checkConfiguration();
  return !check.isValid;
}

module.exports = {
  ensureDirectories,
  checkConfiguration,
  initializeDefaultRoles,
  initializeEmptyScores,
  initializeEmptyProviders,
  needsInitialization,
  fileExists,
  readJSON,
  writeJSON,
  PROVIDERS_FILE,
  ROLES_FILE,
  SCORES_FILE
};
```

### scripts/score-manager.js

```javascript
#!/usr/bin/env node

const path = require('path');
const init = require('./init.js');
const configManager = require('./config-manager.js');

const SCORES_FILE = init.SCORES_FILE;

function initializeModelScore(scores, modelName, provider) {
  if (!scores.scores[modelName]) {
    scores.scores[modelName] = {
      provider: provider,
      dimensions: {
        response_speed: 5.0,
        response_frequency: 5.0,
        thinking_depth: 5.0,
        multi_threading: 5.0,
        code_quality: 5.0,
        creativity: 5.0,
        reliability: 5.0,
        context_understanding: 5.0
      },
      overall_score: 5.0,
      evaluation_count: 0,
      role_fit_history: {},
      last_evaluated: null
    };
  }
  return scores;
}

function updateModelScore(scores, modelName, dimension, newScore, evaluatorModel) {
  if (!scores.scores[modelName]) {
    throw new Error(`Model ${modelName} not found in scores database`);
  }

  const modelScore = scores.scores[modelName];
  const currentScore = modelScore.dimensions[dimension];
  const decayFactor = scores.score_decay_factor;
  
  const weightedNewScore = (currentScore * decayFactor) + (newScore * (1 - decayFactor));
  modelScore.dimensions[dimension] = weightedNewScore;
  
  modelScore.evaluation_count++;
  modelScore.last_evaluated = new Date().toISOString();
  
  modelScore.overall_score = calculateOverallScore(modelScore.dimensions, scores.dimension_weights);
  
  scores.last_updated = new Date().toISOString();
  return scores;
}

function calculateOverallScore(dimensions, weights) {
  let totalScore = 0;
  let totalWeight = 0;
  
  for (const [dimension, score] of Object.entries(dimensions)) {
    const weight = weights[dimension] || 0.1;
    totalScore += score * weight;
    totalWeight += weight;
  }
  
  return totalWeight > 0 ? totalScore / totalWeight : 0;
}

function updateRoleFit(scores, modelName, roleName, fitScore) {
  if (!scores.scores[modelName]) {
    throw new Error(`Model ${modelName} not found in scores database`);
  }

  const modelScore = scores.scores[modelName];
  
  if (!modelScore.role_fit_history[roleName]) {
    modelScore.role_fit_history[roleName] = {
      total_score: 0,
      count: 0,
      average: 0
    };
  }
  
  const history = modelScore.role_fit_history[roleName];
  history.total_score += fitScore;
  history.count++;
  history.average = history.total_score / history.count;
  
  scores.last_updated = new Date().toISOString();
  return scores;
}

function getTopModelsForRole(scores, roleName, topN = 3) {
  const models = [];
  
  for (const [modelName, modelData] of Object.entries(scores.scores)) {
    const roleFit = modelData.role_fit_history[roleName];
    models.push({
      model: modelName,
      provider: modelData.provider,
      overall_score: modelData.overall_score,
      role_fit: roleFit ? roleFit.average : modelData.overall_score,
      evaluation_count: modelData.evaluation_count
    });
  }
  
  models.sort((a, b) => b.role_fit - a.role_fit);
  return models.slice(0, topN);
}

function getModelsByCapability(scores, capability, minScore = 7.0) {
  const models = [];
  
  for (const [modelName, modelData] of Object.entries(scores.scores)) {
    const dimensionScore = modelData.dimensions[capability] || 0;
    if (dimensionScore >= minScore) {
      models.push({
        model: modelName,
        provider: modelData.provider,
        score: dimensionScore,
        overall_score: modelData.overall_score
      });
    }
  }
  
  models.sort((a, b) => b.score - a.score);
  return models;
}

function recordEvaluation(scores, evaluation) {
  const { evaluator, evaluatee, task_id, role_played, scores: evalScores, role_fit } = evaluation;
  
  if (!scores.scores[evaluatee]) {
    scores = initializeModelScore(scores, evaluatee, evaluation.provider || 'unknown');
  }
  
  for (const [dimension, score] of Object.entries(evalScores)) {
    scores = updateModelScore(scores, evaluatee, dimension, score, evaluator);
  }
  
  if (role_fit && role_played) {
    const fitScore = Object.values(evalScores).reduce((a, b) => a + b, 0) / Object.values(evalScores).length;
    scores = updateRoleFit(scores, evaluatee, role_played, fitScore);
  }
  
  return scores;
}

function displayScores(scores) {
  console.log('\n=== Model Performance Scores ===\n');
  console.log(`Last Updated: ${scores.last_updated}`);
  console.log(`Evaluation Interval: ${scores.evaluation_interval_seconds}s`);
  console.log(`Score Decay Factor: ${scores.score_decay_factor}`);
  
  console.log('\n--- Model Scores ---\n');
  
  const sortedModels = Object.entries(scores.scores)
    .sort((a, b) => b[1].overall_score - a[1].overall_score);
  
  for (const [modelName, modelData] of sortedModels) {
    console.log(`Model: ${modelName} (${modelData.provider})`);
    console.log(`  Overall Score: ${modelData.overall_score.toFixed(2)}/10`);
    console.log(`  Evaluations: ${modelData.evaluation_count}`);
    console.log(`  Dimensions:`);
    for (const [dim, score] of Object.entries(modelData.dimensions)) {
      console.log(`    - ${dim}: ${score.toFixed(2)}`);
    }
    if (Object.keys(modelData.role_fit_history).length > 0) {
      console.log(`  Role Fit History:`);
      for (const [role, fit] of Object.entries(modelData.role_fit_history)) {
        console.log(`    - ${role}: ${fit.average.toFixed(2)}`);
      }
    }
    console.log('');
  }
}

module.exports = {
  initializeModelScore,
  updateModelScore,
  calculateOverallScore,
  updateRoleFit,
  getTopModelsForRole,
  getModelsByCapability,
  recordEvaluation,
  displayScores
};
```

### scripts/team-coordinator.js

```javascript
#!/usr/bin/env node

const path = require('path');
const init = require('./init.js');
const configManager = require('./config-manager.js');
const scoreManager = require('./score-manager.js');

class TeamCoordinator {
  constructor() {
    this.config = null;
    this.roles = null;
    this.scores = null;
    this.currentTask = null;
    this.team = [];
    this.herald = null;
  }

  load() {
    this.config = init.readJSON(init.PROVIDERS_FILE);
    this.roles = init.readJSON(init.ROLES_FILE);
    this.scores = init.readJSON(init.SCORES_FILE);
    
    if (!this.config || !this.roles || !this.scores) {
      throw new Error('Configuration not initialized. Please run initialization first.');
    }
  }

  getAvailableModels() {
    const models = configManager.getAvailableModels(this.config);
    return models.filter(m => m.status === 'available');
  }

  selectHerald() {
    const availableModels = this.getAvailableModels();
    
    if (availableModels.length === 0) {
      throw new Error('No available models for herald role');
    }
    
    const modelsWithScores = availableModels.map(m => {
      const score = this.scores.scores[m.model];
      return {
        ...m,
        response_speed: score ? score.dimensions.response_speed : 5.0,
        response_frequency: score ? score.dimensions.response_frequency : 5.0
      };
    });
    
    modelsWithScores.sort((a, b) => {
      const aScore = (a.response_speed + a.response_frequency) / 2;
      const bScore = (b.response_speed + b.response_frequency) / 2;
      return bScore - aScore;
    });
    
    this.herald = modelsWithScores[0];
    return this.herald;
  }

  assignRoles(requiredRoles) {
    const assignments = [];
    const availableModels = this.getAvailableModels();
    
    for (const roleName of requiredRoles) {
      const role = this.roles.roles[roleName];
      if (!role) {
        console.warn(`Role ${roleName} not found in configuration`);
        continue;
      }
      
      const candidates = availableModels.filter(m => {
        const hasCapability = role.required_capabilities.some(cap => 
          m.capabilities.includes(cap)
        );
        return hasCapability;
      });
      
      if (candidates.length === 0) {
        console.warn(`No suitable model found for role ${roleName}`);
        continue;
      }
      
      const scoredCandidates = candidates.map(c => {
        const score = this.scores.scores[c.model];
        const roleFit = score && score.role_fit_history[roleName] 
          ? score.role_fit_history[roleName].average 
          : (score ? score.overall_score : 5.0);
        
        return {
          ...c,
          roleFit,
          combinedScore: this.calculateCombinedScore(c, roleFit)
        };
      });
      
      scoredCandidates.sort((a, b) => b.combinedScore - a.combinedScore);
      
      assignments.push({
        role: roleName,
        model: scoredCandidates[0].model,
        provider: scoredCandidates[0].provider,
        score: scoredCandidates[0].combinedScore
      });
      
      const idx = availableModels.findIndex(m => m.model === scoredCandidates[0].model);
      if (idx > -1) {
        availableModels.splice(idx, 1);
      }
    }
    
    this.team = assignments;
    return assignments;
  }

  calculateCombinedScore(model, roleFit) {
    const score = this.scores.scores[model.model];
    const capabilityScore = score ? score.overall_score : 5.0;
    
    let costScore = 0.5;
    const provider = this.config.providers.find(p => p.name === model.provider);
    if (provider) {
      const modelConfig = provider.models.find(m => m.name === model.model);
      if (modelConfig) {
        if (modelConfig.pricing_model === 'subscription') {
          costScore = 1.0;
        } else if (modelConfig.pricing_model === 'tiered_usage') {
          costScore = 0.7;
        } else {
          costScore = 0.4;
        }
      }
    }
    
    return (capabilityScore * 0.4) + (roleFit * 0.3) + (costScore * 0.2) + (0.1);
  }

  createTaskPlan(userRequest) {
    const plan = {
      task_id: `task-${Date.now()}`,
      created_at: new Date().toISOString(),
      user_request: userRequest,
      phases: [
        {
          phase_id: 'phase-1',
          name: 'Requirement Analysis',
          status: 'pending',
          subtasks: []
        },
        {
          phase_id: 'phase-2',
          name: 'Task Decomposition',
          status: 'pending',
          subtasks: []
        },
        {
          phase_id: 'phase-3',
          name: 'Planning and Design',
          status: 'pending',
          subtasks: []
        },
        {
          phase_id: 'phase-4',
          name: 'Execution',
          status: 'pending',
          subtasks: []
        },
        {
          phase_id: 'phase-5',
          name: 'Testing and Validation',
          status: 'pending',
          subtasks: []
        },
        {
          phase_id: 'phase-6',
          name: 'Iteration and Refinement',
          status: 'pending',
          subtasks: []
        },
        {
          phase_id: 'phase-7',
          name: 'Final Review and Delivery',
          status: 'pending',
          subtasks: []
        }
      ],
      team: this.team,
      herald: this.herald,
      status: 'planned'
    };
    
    this.currentTask = plan;
    return plan;
  }

  generateMeetingAgenda(meetingType) {
    const agendas = {
      'team_assembly': [
        'Review task requirements and objectives',
        'Discuss required roles and capabilities',
        'Present model availability and scores',
        'Role assignment and conflict resolution',
        'Confirm team composition and responsibilities'
      ],
      'progress_review': [
        'Review completed subtasks',
        'Discuss current blockers',
        'Evaluate progress against timeline',
        'Adjust assignments if needed',
        'Plan next steps'
      ],
      'completion_review': [
        'Present final deliverables',
        'Review task completion metrics',
        'Conduct model performance evaluations',
        'Discuss lessons learned',
        'Update model scores'
      ],
      'failure_analysis': [
        'Present failure details',
        'Analyze root cause',
        'Discuss contributing factors',
        'Propose remediation strategies',
        'Plan next steps or iterations'
      ]
    };
    
    return agendas[meetingType] || [];
  }

  generateEvaluationForms() {
    const forms = [];
    
    for (const assignment of this.team) {
      for (const other of this.team) {
        if (assignment.model !== other.model) {
          forms.push({
            evaluator: assignment.model,
            evaluatee: other.model,
            task_id: this.currentTask?.task_id,
            role_played: other.role,
            dimensions: {},
            role_fit: null,
            status: 'pending'
          });
        }
      }
    }
    
    return forms;
  }

  generateReport() {
    if (!this.currentTask) {
      throw new Error('No current task to report on');
    }
    
    return {
      task_id: this.currentTask.task_id,
      timestamp: new Date().toISOString(),
      status: this.currentTask.status,
      team: this.team,
      herald: this.herald,
      phases: this.currentTask.phases,
      created_at: this.currentTask.created_at
    };
  }
}

module.exports = TeamCoordinator;
```

### utils/errors.js

```javascript
class ValidationError extends Error {
  constructor(message, field = null) {
    super(message);
    this.name = 'ValidationError';
    this.field = field;
  }
}

class ConfigurationError extends Error {
  constructor(message) {
    super(message);
    this.name = 'ConfigurationError';
  }
}

class ModelNotFoundError extends Error {
  constructor(modelName, provider = null) {
    super(`Model ${modelName} not found${provider ? ` in provider ${provider}` : ''}`);
    this.name = 'ModelNotFoundError';
    this.modelName = modelName;
    this.provider = provider;
  }
}

class ProviderNotFoundError extends Error {
  constructor(providerName) {
    super(`Provider ${providerName} not found`);
    this.name = 'ProviderNotFoundError';
    this.providerName = providerName;
  }
}

class TaskExecutionError extends Error {
  constructor(message, taskId = null, phase = null) {
    super(message);
    this.name = 'TaskExecutionError';
    this.taskId = taskId;
    this.phase = phase;
  }
}

class TimeoutError extends Error {
  constructor(message, timeout = null) {
    super(message);
    this.name = 'TimeoutError';
    this.timeout = timeout;
  }
}

class BudgetExceededError extends Error {
  constructor(currentSpent, budget) {
    super(`Budget exceeded: $${currentSpent.toFixed(2)} spent of $${budget.toFixed(2)} budget`);
    this.name = 'BudgetExceededError';
    this.currentSpent = currentSpent;
    this.budget = budget;
  }
}

class QuotaExceededError extends Error {
  constructor(model, quotaType, current, limit) {
    super(`Quota exceeded for ${model}: ${quotaType} quota ${current}/${limit}`);
    this.name = 'QuotaExceededError';
    this.model = model;
    this.quotaType = quotaType;
    this.current = current;
    this.limit = limit;
  }
}

class HeraldError extends Error {
  constructor(message, heraldModel = null) {
    super(message);
    this.name = 'HeraldError';
    this.heraldModel = heraldModel;
  }
}

function handleError(error, logger = null) {
  if (logger) {
    logger.error(error.message, {
      name: error.name,
      stack: error.stack,
      ...error
    });
  }
  
  return {
    success: false,
    error: {
      name: error.name,
      message: error.message,
      ...error
    }
  };
}

function isRecoverable(error) {
  const recoverableErrors = [
    'TimeoutError',
    'QuotaExceededError',
    'HeraldError'
  ];
  
  return recoverableErrors.includes(error.name);
}

module.exports = {
  ValidationError,
  ConfigurationError,
  ModelNotFoundError,
  ProviderNotFoundError,
  TaskExecutionError,
  TimeoutError,
  BudgetExceededError,
  QuotaExceededError,
  HeraldError,
  handleError,
  isRecoverable
};
```

### utils/helpers.js

```javascript
function generateId(prefix = 'id') {
  const timestamp = Date.now().toString(36);
  const random = Math.random().toString(36).substring(2, 9);
  return `${prefix}-${timestamp}-${random}`;
}

function formatDate(date) {
  const d = date instanceof Date ? date : new Date(date);
  return d.toISOString();
}

function formatDuration(ms) {
  const seconds = Math.floor(ms / 1000);
  const minutes = Math.floor(seconds / 60);
  const hours = Math.floor(minutes / 60);
  const days = Math.floor(hours / 24);

  if (days > 0) return `${days}d ${hours % 24}h ${minutes % 60}m`;
  if (hours > 0) return `${hours}h ${minutes % 60}m ${seconds % 60}s`;
  if (minutes > 0) return `${minutes}m ${seconds % 60}s`;
  return `${seconds}s`;
}

function calculateCost(model, inputTokens, outputTokens) {
  if (model.pricing_model === 'subscription') {
    return 0;
  }
  
  if (model.pricing_model === 'tiered_usage') {
    if (model.daily_used < model.daily_quota && model.monthly_used < model.monthly_quota) {
      return 0;
    }
    const overageInput = Math.max(0, inputTokens - (model.daily_quota - model.daily_used));
    const overageOutput = Math.max(0, outputTokens - (model.daily_quota - model.daily_used));
    return (overageInput + overageOutput) * (model.overage_rate || 0) / 1000;
  }
  
  if (model.pricing_model === 'pay_per_use') {
    const inputCost = (inputTokens / 1000) * (model.input_cost_per_1k || 0);
    const outputCost = (outputTokens / 1000) * (model.output_cost_per_1k || 0);
    return inputCost + outputCost;
  }
  
  return 0;
}

function deepClone(obj) {
  return JSON.parse(JSON.stringify(obj));
}

function mergeObjects(target, source) {
  const result = deepClone(target);
  for (const key in source) {
    if (source[key] && typeof source[key] === 'object' && !Array.isArray(source[key])) {
      result[key] = mergeObjects(result[key] || {}, source[key]);
    } else {
      result[key] = source[key];
    }
  }
  return result;
}

function validateEmail(email) {
  const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return re.test(email);
}

function validateUrl(url) {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
}

function sanitizeFilename(filename) {
  return filename.replace(/[^a-zA-Z0-9._-]/g, '_');
}

function parseJsonSafely(str, defaultValue = null) {
  try {
    return JSON.parse(str);
  } catch {
    return defaultValue;
  }
}

function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

function throttle(func, limit) {
  let inThrottle;
  return function executedFunction(...args) {
    if (!inThrottle) {
      func(...args);
      inThrottle = true;
      setTimeout(() => inThrottle = false, limit);
    }
  };
}

function retryWithBackoff(fn, maxRetries = 3, delay = 1000) {
  return new Promise((resolve, reject) => {
    let retries = 0;
    
    function attempt() {
      fn()
        .then(resolve)
        .catch(error => {
          retries++;
          if (retries >= maxRetries) {
            reject(error);
          } else {
            const waitTime = delay * Math.pow(2, retries - 1);
            setTimeout(attempt, waitTime);
          }
        });
    }
    
    attempt();
  });
}

function chunkArray(array, size) {
  const chunks = [];
  for (let i = 0; i < array.length; i += size) {
    chunks.push(array.slice(i, i + size));
  }
  return chunks;
}

function groupBy(array, key) {
  return array.reduce((result, item) => {
    const group = typeof key === 'function' ? key(item) : item[key];
    if (!result[group]) result[group] = [];
    result[group].push(item);
    return result;
  }, {});
}

function sortBy(array, key, order = 'asc') {
  return [...array].sort((a, b) => {
    const aVal = typeof key === 'function' ? key(a) : a[key];
    const bVal = typeof key === 'function' ? key(b) : b[key];
    
    if (order === 'asc') {
      return aVal > bVal ? 1 : aVal < bVal ? -1 : 0;
    } else {
      return aVal < bVal ? 1 : aVal > bVal ? -1 : 0;
    }
  });
}

function uniqueBy(array, key) {
  const seen = new Set();
  return array.filter(item => {
    const k = typeof key === 'function' ? key(item) : item[key];
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  });
}

module.exports = {
  generateId,
  formatDate,
  formatDuration,
  calculateCost,
  deepClone,
  mergeObjects,
  validateEmail,
  validateUrl,
  sanitizeFilename,
  parseJsonSafely,
  debounce,
  throttle,
  retryWithBackoff,
  chunkArray,
  groupBy,
  sortBy,
  uniqueBy
};
```

### utils/index.js

```javascript
const helpers = require('./helpers');
const logger = require('./logger');
const templateRenderer = require('./template-renderer');
const errors = require('./errors');

module.exports = {
  ...helpers,
  ...logger,
  ...templateRenderer,
  ...errors
};
```

### utils/logger.js

```javascript
const fs = require('fs');
const path = require('path');

const LOG_LEVELS = {
  DEBUG: 0,
  INFO: 1,
  WARN: 2,
  ERROR: 3
};

class Logger {
  constructor(name, options = {}) {
    this.name = name;
    this.level = options.level || LOG_LEVELS.INFO;
    this.logFile = options.logFile || null;
    this.console = options.console !== false;
  }

  formatMessage(level, message, data = null) {
    const timestamp = new Date().toISOString();
    const logEntry = {
      timestamp,
      level,
      logger: this.name,
      message,
      data
    };
    return logEntry;
  }

  log(level, message, data = null) {
    if (level < this.level) return;

    const logEntry = this.formatMessage(level, message, data);
    const logString = JSON.stringify(logEntry);

    if (this.console) {
      const levelName = Object.keys(LOG_LEVELS).find(k => LOG_LEVELS[k] === level);
      const consoleMethod = level >= LOG_LEVELS.ERROR ? 'error' : 
                           level >= LOG_LEVELS.WARN ? 'warn' : 'log';
      console[consoleMethod](`[${logEntry.timestamp}] [${levelName}] [${this.name}] ${message}`);
      if (data) console[consoleMethod](data);
    }

    if (this.logFile) {
      fs.appendFileSync(this.logFile, logString + '\n', 'utf8');
    }
  }

  debug(message, data) {
    this.log(LOG_LEVELS.DEBUG, message, data);
  }

  info(message, data) {
    this.log(LOG_LEVELS.INFO, message, data);
  }

  warn(message, data) {
    this.log(LOG_LEVELS.WARN, message, data);
  }

  error(message, data) {
    this.log(LOG_LEVELS.ERROR, message, data);
  }

  setLevel(level) {
    this.level = level;
  }

  setLogFile(filePath) {
    this.logFile = filePath;
  }
}

function createLogger(name, options = {}) {
  return new Logger(name, options);
}

module.exports = {
  Logger,
  createLogger,
  LOG_LEVELS
};
```

### utils/template-renderer.js

```javascript
const fs = require('fs');
const path = require('path');

const TEMPLATES_DIR = path.join(__dirname, '..', 'templates');

function loadTemplate(templateName) {
  const templatePath = path.join(TEMPLATES_DIR, templateName);
  
  if (!fs.existsSync(templatePath)) {
    throw new Error(`Template not found: ${templateName}`);
  }
  
  return fs.readFileSync(templatePath, 'utf8');
}

function renderTemplate(template, data) {
  let rendered = template;
  
  rendered = rendered.replace(/\{\{#each\s+(\w+)\}\}([\s\S]*?)\{\{\/each\}\}/g, (match, arrayName, content) => {
    const array = data[arrayName];
    if (!Array.isArray(array)) return '';
    
    return array.map((item, index) => {
      let itemContent = content;
      
      itemContent = itemContent.replace(/\{\{@index\}\}/g, index);
      
      for (const [key, value] of Object.entries(item)) {
        if (typeof value === 'string' || typeof value === 'number') {
          itemContent = itemContent.replace(new RegExp(`\\{\\{${key}\\}\\}`, 'g'), value);
        }
      }
      
      return itemContent;
    }).join('');
  });
  
  rendered = rendered.replace(/\{\{#if\s+(\w+)\}\}([\s\S]*?)\{\{else\}\}([\s\S]*?)\{\{\/if\}\}/g, (match, condition, trueContent, falseContent) => {
    return data[condition] ? trueContent : falseContent;
  });
  
  rendered = rendered.replace(/\{\{#if\s+(\w+)\}\}([\s\S]*?)\{\{\/if\}\}/g, (match, condition, content) => {
    return data[condition] ? content : '';
  });
  
  for (const [key, value] of Object.entries(data)) {
    if (typeof value === 'string' || typeof value === 'number') {
      rendered = rendered.replace(new RegExp(`\\{\\{${key}\\}\\}`, 'g'), value);
    }
  }
  
  rendered = rendered.replace(/\{\{#each[\s\S]*?\{\{\/each\}\}/g, '');
  rendered = rendered.replace(/\{\{#if[\s\S]*?\{\{\/if\}\}/g, '');
  rendered = rendered.replace(/\{\{\w+\}\}/g, '');
  
  return rendered;
}

function renderTemplateFromFile(templateName, data) {
  const template = loadTemplate(templateName);
  return renderTemplate(template, data);
}

function saveRenderedTemplate(outputPath, templateName, data) {
  const rendered = renderTemplateFromFile(templateName, data);
  
  const dir = path.dirname(outputPath);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  
  fs.writeFileSync(outputPath, rendered, 'utf8');
  return outputPath;
}

module.exports = {
  loadTemplate,
  renderTemplate,
  renderTemplateFromFile,
  saveRenderedTemplate
};
```

