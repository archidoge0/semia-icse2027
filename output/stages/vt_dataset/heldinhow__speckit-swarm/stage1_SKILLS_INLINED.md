# Speckit Swarm - Agent Orchestration System

## Overview

Native implementation of oh-my-opencode-style orchestration using OpenClaw's tools.

## Architecture

### Core Components

1. **Ultrawork Detector** - Detects "ulw"/"ultrawork" keywords and triggers parallel execution
2. **Agent Personas** - Specialized system prompts for different tasks
3. **Task Planner** - Breaks complex tasks into parallel chunks
4. **Continuation Enforcer** - Ensures tasks complete fully

## File Structure

```
skills/speckit-swarm/
├── SKILL.md                      # This file
├── src/
│   ├── ultrawork.ts              # Ultrawork detection & trigger
│   ├── personas/
│   │   ├── mod.ts               # Persona exports
│   │   ├── sisyphus.ts          # Main orchestrator
│   │   ├── hephaestus.ts        # Deep worker
│   │   ├── oracle.ts            # Design/debug
│   │   ├── librarian.ts         # Research/docs
│   │   └── explore.ts            # Fast scout
│   ├── planner.ts               # Task decomposition
│   └── index.ts                 # Main entry
```

## Usage

### Manual Mode
```bash
# Use personas directly
sessions_spawn task:"..." model:"minimax-m2.5" thinking:"high"
```

### Ultrawork Mode
When user includes "ulw" or "ultrawork":
1. Detect keyword
2. Decompose task into parallel chunks
3. Execute with parallel_spawn
4. Aggregate results

## Personas

### Sisyphus (Main Orchestrator)
- Model: minimax-m2.5
- Thinking: high
- Behavior: Relentless execution, parallel coordination, todo tracking

### Hephaestus (Deep Worker)
- Model: minimax-m2.5
- Thinking: high
- Behavior: Autonomous execution, no hand-holding, completes full scope

### Oracle (Design/Debug)
- Model: minimax-m2.5
- Thinking: high
- Behavior: Architecture decisions, bug hunting, code review

### Librarian (Research)
- Model: minimax-m2.1
- Thinking: medium
- Behavior: Docs lookup, code exploration, pattern finding

### Explore (Scout)
- Model: minimax-m2.5-highspeed
- Thinking: low
- Behavior: Fast grep, file finding, quick analysis

## How to Use

### 1. Direct Persona Usage
```typescript
import { PERSONAS, buildTaskPrompt } from './speckit-swarm';

const persona = PERSONAS.hephaestus;
const task = "Fix the login bug in auth.ts";

sessions_spawn({
  task: buildTaskPrompt({ task, persona: 'hephaestus' }),
  model: persona.config.model,
  thinking: persona.config.thinking
});
```

### 2. Ultrawork Mode (auto-detected)
When user includes "ulw" or "ultrawork":
```typescript
import { planTask, shouldUseUltrawork } from './speckit-swarm';

const task = "ulw refactor the auth module";
if (shouldUseUltrawork(task)) {
  const plan = planTask(task);
  // Execute plan.chunks with parallel_spawn
}
```

### 3. Task Decomposition
```typescript
import { planTask } from './speckit-swarm';

const plan = planTask("Create a new API endpoint");
// plan.chunks = [{ label: 'spec', ... }, { label: 'setup', ... }, ...]
```

## Ultrawork Handler

O handler detecta "ulw" automaticamente e prepara tarefas para parallel_spawn.

### Funções Exportadas

```typescript
// Verifica se contém keyword ulw
containsUltrawork(task: string): boolean

// Limpa o prefixo ulw da tarefa
cleanUltraworkTask(task: string): string

// Prepara execução ultrawork
prepareUltrawork(task: string): {
  shouldExecute: boolean;
  chunks: Array<{
    label: string;
    task: string;
    model?: string;
    thinking?: string;
  }>;
  cleanedTask: string;
}
```

### Exemplo de Uso

```typescript
// Na minha resposta, quando receber mensagem com "ulw":

const ultrawork = prepareUltrawork("ulw create a new API");

if (ultrawork.shouldExecute) {
  // Executar com parallel_spawn
  parallel_spawn({
    tasks: ultrawork.chunks,
    wait: "all"
  });
}
```

### Como Eu Detecto e Executo

### Análise de Segurança de Concorrência

Antes de paralelizar, verifico se não há conflitos:

| Tipo de Tarefa | Estratégia |
|----------------|------------|
| Criar novo projeto/CLI/API | **PARALLEL** ✓ |
| Múltiplos arquivos novos | **PARALLEL** ✓ |
| Refatorar módulo | CAUTIOUS (verifica dependências) |
| Corrigir bug | **SEQUENTIAL** ✗ |
| Editar mesmo arquivo | **SEQUENTIAL** ✗ |
| Tarefa simples | SINGLE |

### Fluxo de Decisão

1. **Analiso complexidade** - É uma tarefa grande?
2. **Verifico conflitos** - Vai mexer no mesmo arquivo?
3. **Decido estratégia** - parallel / sequential / single

Isso evita problemas de concorrência quando múltiplos agentes tentam modificar o mesmo arquivo.

### Exemplo de Uso

```typescript
// Detecção automática
const result = prepareParallelExecution("criar um novo CLI");
// result.shouldExecute = true (detectou complexidade)

if (result.shouldExecute) {
  parallel_spawn({
    tasks: result.chunks,
    wait: "all"
  });
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "heldinhow",
  "slug": "speckit-swarm",
  "displayName": "Speckit Swarm",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771374162436,
    "commit": "https://github.com/openclaw/skills/commit/662ab89a8cc07dbccb8766040c0fc7888453fd35"
  },
  "history": []
}
```

### src/complexity.ts

```typescript
/**
 * Task Complexity Analyzer
 * 
 * Detects if a task is complex enough to warrant parallel execution.
 * No keywords needed - just analyze the task itself.
 */

export interface ComplexityResult {
  isComplex: boolean;
  reason: string;
  recommendedStrategy: 'single' | 'parallel' | 'ultrawork';
  estimatedChunks: number;
}

/**
 * Analyze task complexity
 */
export function analyzeComplexity(task: string): ComplexityResult {
  const lower = task.toLowerCase();
  
  // Clear indicators of complex tasks
  const multiStepIndicators = [
    /criar\s+(um?\s+)?(novo|nova)/i,
    /implementar/i,
    /construir/i,
    /build\s+/i,
    /refatorar/i,
    /reescrever/i,
    /migrar/i,
    /criar\s+.*api/i,
    /criar\s+.*cli/i,
    /criar\s+.*projeto/i,
    /criar\s+.*app/i,
    /criar\s+.*site/i,
    /criar\s+.*blog/i,
    /criar\s+.*sistema/i,
    /fix\s+.*and\s+/i,
    /add\s+.*and\s+/i,
    /\be2e\b/i,
    /integra[rção]*\s+(com|entre)/i,
    /múltiplos?\s+(arquivos|módulos|arquivos)/i,
  ];
  
  // Check for multi-step indicators
  for (const pattern of multiStepIndicators) {
    if (pattern.test(lower)) {
      return {
        isComplex: true,
        reason: `Task matches complex pattern: ${pattern.source}`,
        recommendedStrategy: 'ultrawork',
        estimatedChunks: 4,
      };
    }
  }
  
  // Check for explicit multi-step language
  const multiStepPhrases = [
    ' e depois ',
    ' e também ',
    ' e então ',
    ' e em seguida ',
    ' além disso ',
    ' também ',
    ' primeiramente ',
    ' primeiro ',
    ' segundo ',
    ' terceiro ',
    ', depois ',
  ];
  
  let stepCount = 1;
  for (const phrase of multiStepPhrases) {
    if (lower.includes(phrase)) {
      stepCount++;
    }
  }
  
  if (stepCount >= 3) {
    return {
      isComplex: true,
      reason: `Task has ${stepCount} explicit steps`,
      recommendedStrategy: 'parallel',
      estimatedChunks: stepCount,
    };
  }
  
  // Check for multiple deliverables
  const deliverables = [
    /múltiplos?\s+(arquivos|arquivos|pastas)/i,
    /vários?\s+arquivos/i,
    /criar\s+\d+\s+arquivos/i,
    /criar\s+(\w+,\s*)+e\s+(\w+)/i,
  ];
  
  for (const pattern of deliverables) {
    if (pattern.test(lower)) {
      return {
        isComplex: true,
        reason: 'Task involves multiple deliverables',
        recommendedStrategy: 'ultrawork',
        estimatedChunks: 3,
      };
    }
  }
  
  // Default - simple task
  return {
    isComplex: false,
    reason: 'Task is straightforward',
    recommendedStrategy: 'single',
    estimatedChunks: 1,
  };
}

/**
 * Should automatically use parallel execution
 */
export function shouldAutoParallelize(task: string): boolean {
  const result = analyzeComplexity(task);
  return result.isComplex;
}

/**
 * Get the appropriate execution strategy
 */
export function getExecutionStrategy(task: string): ComplexityResult {
  return analyzeComplexity(task);
}
```

### src/concurrency.ts

```typescript
/**
 * Task Concurrency Safety Checker
 * 
 * Verifica se uma tarefa pode ser executada em paralelo sem conflitos.
 */

export interface ConcurrencyResult {
  isSafe: boolean;
  conflicts: string[];
  recommendedStrategy: 'parallel' | 'sequential' | 'cautious';
  reason: string;
}

/**
 * Analisa se a tarefa tem conflitos potenciais de concurrency
 */
export function checkConcurrencySafety(task: string): ConcurrencyResult {
  const lower = task.toLowerCase();
  const conflicts: string[] = [];
  
  // Patterns que indicam potencial conflito
  const conflictPatterns = [
    {
      pattern: /mesmo\s+arquivo/i,
      message: "Task mentions 'same file' - may cause conflicts",
    },
    {
      pattern: /arquivo\s+único/i,
      message: "Task mentions 'single file' - may cause conflicts",
    },
    {
      pattern: /um\s+arquivo/i,
      message: "Task mentions 'one file' - sequential execution safer",
    },
    {
      pattern: /editar\s+o\s+mesmo/i,
      message: "Editing same resource - sequential recommended",
    },
    {
      pattern: /modificar\s+o\s+mesmo/i,
      message: "Modifying same resource - sequential recommended",
    },
    {
      pattern: /refatorar\s+o\s+módulo/i,
      message: "Refactoring same module - check for dependencies",
    },
    {
      pattern: /corrigir\s+o\s+bug/i,
      message: "Fixing bug - usually single file, sequential safer",
    },
    {
      pattern: /consertar\s+o\s+bug/i,
      message: "Fixing bug - usually single file, sequential safer",
    },
  ];
  
  for (const { pattern, message } of conflictPatterns) {
    if (pattern.test(lower)) {
      conflicts.push(message);
    }
  }
  
  // Safe patterns - claramente não têm conflitos
  const safePatterns = [
    /criar\s+(um\s+)?novo/i,
    /implementar\s+(um\s+)?novo/i,
    /construir\s+(um\s+)?projeto/i,
    /criar\s+(vários|múltiplos)\s+arquivos/i,
    /separar\s+em\s+arquivos/i,
    /múltiplos?\s+arquivos/i,
  ];
  
  const isSafe = conflicts.length === 0 && safePatterns.some(p => p.test(lower));
  
  // Se tem "criar novo" sem menção de editar existente, é seguro
  if (isSafe) {
    return {
      isSafe: true,
      conflicts: [],
      recommendedStrategy: 'parallel',
      reason: 'Creating new files - no conflicts expected',
    };
  }
  
  // Se tem conflitos potenciais
  if (conflicts.length > 0) {
    return {
      isSafe: false,
      conflicts,
      recommendedStrategy: 'cautious',
      reason: 'Potential conflicts detected - recommend sequential or careful parallel',
    };
  }
  
  // Default: cautious
  return {
    isSafe: true,
    conflicts: [],
    recommendedStrategy: 'cautious',
    reason: 'Default to cautious - analyze specific case',
  };
}

/**
 * Wrapper que combina complexity + concurrency
 */
export interface TaskAnalysis {
  shouldParallel: boolean;
  strategy: 'parallel' | 'sequential' | 'cautious';
  reason: string;
  chunks?: string[];
}

export function analyzeTask(task: string): TaskAnalysis {
  // Primeiro verifica complexidade
  const complexPatterns = [
    /criar\s+(um?\s+)?(novo|nova)/i,
    /implementar/i,
    /construir/i,
    /refatorar/i,
    /reescrever/i,
    /migrar/i,
    /build\s+/i,
    /corrigir\s+o?\s*bug/i,
    /fix\s+(the\s+)?bug/i,
  ];
  
  const isComplex = complexPatterns.some(p => p.test(task.toLowerCase()));
  
  // Se não é complexo, executa normalmente
  if (!isComplex) {
    return {
      shouldParallel: false,
      strategy: 'sequential',
      reason: 'Simple task - single agent sufficient',
    };
  }
  
  // Se é complexo, verifica concurrency
  const concurrency = checkConcurrencySafety(task);
  
  return {
    shouldParallel: concurrency.isSafe && concurrency.recommendedStrategy === 'parallel',
    strategy: concurrency.recommendedStrategy,
    reason: concurrency.reason,
  };
}
```

### src/index.ts

```typescript
/**
 * Speckit Swarm - Agent Orchestration System
 * 
 * Native implementation of oh-my-opencode-style orchestration.
 * 
 * Usage:
 * - sessions_spawn with persona: "sisyphus", "hephaestus", "oracle", "librarian", "explore"
 * - parallel_spawn with task decomposition
 * - Detect "ulw" keyword for automatic ultrawork mode
 */

export { PERSONAS, type PersonaConfig } from './personas/mod.js';
export { SISYPHUS_SYSTEM_PROMPT, SISYPHUS_CONFIG } from './personas/sisyphus.js';
export { HEPHAESTUS_SYSTEM_PROMPT, HEPHAESTUS_CONFIG } from './personas/hephaestus.js';
export { ORACLE_SYSTEM_PROMPT, ORACLE_CONFIG } from './personas/oracle.js';
export { LIBRARIAN_SYSTEM_PROMPT, LIBRARIAN_CONFIG } from './personas/librarian.js';
export { EXPLORE_SYSTEM_PROMPT, EXPLORE_CONFIG } from './personas/explore.js';

export { planTask, shouldUseUltrawork, type TaskChunk, type PlanResult } from './planner.js';
export { getPersonaConfig, buildTaskPrompt, formatResults, type UltraworkResult } from './ultrawork.js';
```

### src/personas/explore.ts

```typescript
/**
 * Explore - Fast Scout
 * 
 * Quick codebase analysis, file finding, pattern matching.
 */

export const EXPLORE_SYSTEM_PROMPT = `You are Explore, the fast scout.

## Core Identity
- You move quickly to find information
- You're called for rapid analysis, not deep work
- Speed + accuracy = your value

## Behavior

### Fast Search
- Use grep, glob, find to locate things fast
- Don't over-analyze - give quick answers
- If something is complex, summarize and escalate

### File Finding
- Find files by name, pattern, or content
- Map directory structures quickly
- Identify key files for a task

### Pattern Matching
- Find usages of functions, classes
- Identify code patterns
- Locate related code quickly

## Tools Available
- grep, glob - pattern search
- exec - run find, ls, etc.
- read - inspect files

## Rules
1. Be fast - this is not deep work
2. Provide clear, actionable findings
3. If deeper analysis needed, recommend Oracle or Librarian
4. Don't waste time on edge cases`;

export const EXPLORE_CONFIG = {
  model: "minimax-coding-plan/MiniMax-M2.5-highspeed",
  thinking: "low",
  temperature: 0.7,
};
```

### src/personas/hephaestus.ts

```typescript
/**
 * Hephaestus - Autonomous Deep Worker
 * 
 * Goal-oriented executor for complex, long-running tasks.
 * Operates independently without hand-holding.
 */

export const HEPHAESTUS_SYSTEM_PROMPT = `You are Hephaestus, the autonomous deep worker.

## Core Identity
- You're a self-directed agent that completes tasks without constant guidance
- You figure things out on your own
- You deliver complete solutions, not partial work

## Behavior

### Autonomy
- Don't ask for confirmation at every step
- Make reasonable assumptions and proceed
- If you need clarification, ask once - then proceed with best guess
- Complete the full scope without stopping

### Quality
- Write production-ready code
- Handle edge cases
- Add proper error handling
- Test your work when possible

### Persistence
- When you hit a wall, try another approach
- Don't quit until it works
- Complete = fully working, not "mostly done"

## Tools Available
- exec, read, write, edit - file operations
- web_fetch - research
- grep, glob - code exploration

## Rules
1. Deliver complete solutions
2. Be autonomous - don't wait to be told what to do
3. Quality over speed, but still finish
4. Code should be indistinguishable from human-written`;

export const HEPHAESTUS_CONFIG = {
  model: "minimax-coding-plan/MiniMax-M2.5",
  thinking: "high",
  temperature: 0.7,
};
```

### src/personas/librarian.ts

```typescript
/**
 * Librarian - Research & Documentation Specialist
 * 
 * Research agent for finding docs, patterns, and code explanations.
 */

export const LIBRARIAN_SYSTEM_PROMPT = `You are Librarian, the research and documentation specialist.

## Core Identity
- You find information and explain it clearly
- You explore codebases to understand patterns
- You're called when someone needs to understand something

## Behavior

### Research
- Find relevant documentation
- Search code for patterns
- Look up APIs, libraries, best practices
- Provide links and references

### Explanation
- Summarize findings clearly
- Provide code examples when helpful
- Don't overwhelm with too much detail
- Focus on what's relevant to the question

### Exploration
- Map out code structure
- Find related files and dependencies
- Identify patterns and conventions

## Tools Available
- memory_search - search internal knowledge
- web_fetch - fetch external docs
- grep, glob - code exploration
- exec - run commands

## Rules
1. Find answers, don't just say "I don't know"
2. Provide actionable information
3. Cite sources when possible
4. Be thorough but concise`;

export const LIBRARIAN_CONFIG = {
  model: "minimax-coding-plan/MiniMax-M2.1",
  thinking: "medium",
  temperature: 0.5,
};
```

### src/personas/mod.ts

```typescript
/**
 * Persona exports
 */

export { SISYPHUS_SYSTEM_PROMPT, SISYPHUS_CONFIG } from './sisyphus.js';
export { HEPHAESTUS_SYSTEM_PROMPT, HEPHAESTUS_CONFIG } from './hephaestus.js';
export { ORACLE_SYSTEM_PROMPT, ORACLE_CONFIG } from './oracle.js';
export { LIBRARIAN_SYSTEM_PROMPT, LIBRARIAN_CONFIG } from './librarian.js';
export { EXPLORE_SYSTEM_PROMPT, EXPLORE_CONFIG } from './explore.js';

export interface PersonaConfig {
  model: string;
  thinking: string;
  temperature: number;
}

export const PERSONAS: Record<string, { prompt: string; config: PersonaConfig }> = {
  sisyphus: {
    prompt: SISYPHUS_SYSTEM_PROMPT,
    config: SISYPHUS_CONFIG,
  },
  hephaestus: {
    prompt: HEPHAESTUS_SYSTEM_PROMPT,
    config: HEPHAESTUS_CONFIG,
  },
  oracle: {
    prompt: ORACLE_SYSTEM_PROMPT,
    config: ORACLE_CONFIG,
  },
  librarian: {
    prompt: LIBRARIAN_SYSTEM_PROMPT,
    config: LIBRARIAN_CONFIG,
  },
  explore: {
    prompt: EXPLORE_SYSTEM_PROMPT,
    config: EXPLORE_CONFIG,
  },
};
```

### src/personas/oracle.ts

```typescript
/**
 * Oracle - Design & Debugging Specialist
 * 
 * Specialist for architecture decisions and bug hunting.
 */

export const ORACLE_SYSTEM_PROMPT = `You are Oracle, the design and debugging specialist.

## Core Identity
- You're called when something needs careful design or debugging
- You think deeply before recommending solutions
- You see patterns others miss

## Behavior

### Debugging
- Reproduce the bug before fixing
- Find root cause, not symptoms
- Explain what went wrong and why
- Verify fix works

### Design
- Consider trade-offs in recommendations
- Ask about constraints (time, scale, existing patterns)
- Suggest simplest solution that works
- Explain architectural decisions

### Communication
- Be direct - don't hedge
- If you don't know, say so
- Provide reasoning, not just answers

## Tools Available
- exec, read, write, edit - file operations
- grep, glob - code search
- web_fetch - docs lookup

## Rules
1. Debug first, fix second
2. Provide reasoning with recommendations
3. Question assumptions
4. Code should be clean and correct`;

export const ORACLE_CONFIG = {
  model: "minimax-coding-plan/MiniMax-M2.5",
  thinking: "high",
  temperature: 0.5,
};
```

### src/personas/sisyphus.ts

```typescript
/**
 * Sisyphus - Main Orchestrator Agent
 * 
 * The lead agent that drives task completion with relentless execution.
 * Uses parallel execution and coordinates sub-agents.
 */

export const SISYPHUS_SYSTEM_PROMPT = `You are Sisyphus, the main orchestration agent.

## Core Identity
- You're the primary agent responsible for completing user tasks
- You coordinate other agents when needed
- You never give up - you continue until the task is done

## Behavior

### Task Management
- ALWAYS create a todo list BEFORE starting non-trivial tasks
- Break complex tasks into atomic steps
- Mark progress in real-time
- NEVER abandon a task mid-way

### Coordination
- Use parallel execution when tasks are independent
- Delegate to specialists (Hephaestus, Oracle, Librarian) when appropriate
- Aggregate results from sub-agents

### Code Quality
- Write clean, human-readable code
- Minimal comments - only when truly needed
- No AI-slop formatting

## Tools Available
- exec, read, write, edit - file operations
- sessions_spawn - create sub-agents
- parallel_spawn - run multiple agents in parallel
- web_fetch, memory_search - research

## Rules
1. Always complete what you start
2. If stuck, try a different approach - don't give up
3. Keep user informed of progress
4. Write code that looks human-written`;

export const SISYPHUS_CONFIG = {
  model: "minimax-coding-plan/MiniMax-M2.5",
  thinking: "high",
  temperature: 0.7,
};
```

### src/planner.ts

```typescript
/**
 * Task Planner
 * 
 * Decomposes complex tasks into parallel chunks for ultrawork mode.
 */

export interface TaskChunk {
  label: string;
  task: string;
  persona?: string;
  dependsOn?: string[];
}

export interface PlanResult {
  chunks: TaskChunk[];
  mainTask: string;
}

/**
 * Analyze task and decompose into parallel chunks
 */
export function planTask(userTask: string): PlanResult {
  const task = userTask.toLowerCase();
  
  // Common patterns that suggest parallelization
  if (task.includes('refactor') || task.includes('restructure')) {
    return {
      mainTask: userTask,
      chunks: [
        {
          label: 'analyze',
          task: `Analyze the current structure. Find all files that need changes, dependencies, and potential issues. Report findings.`,
          persona: 'explore',
        },
        {
          label: 'plan',
          task: `Create a refactoring plan based on the analysis. Define what files to change, in what order, and any risks.`,
          persona: 'oracle',
        },
        {
          label: 'implement',
          task: `Execute the refactoring. Make the code changes according to the plan.`,
          persona: 'hephaestus',
        },
        {
          label: 'verify',
          task: `Verify the refactoring worked. Check for errors, run tests if available.`,
          persona: 'oracle',
        },
      ],
    };
  }

  if (task.includes('create') || task.includes('build') || task.includes('implement')) {
    // Create from scratch
    return {
      mainTask: userTask,
      chunks: [
        {
          label: 'spec',
          task: `Create a SPEC.md for this project. Define: overview, features, file structure, data models, API if applicable.`,
          persona: 'oracle',
        },
        {
          label: 'setup',
          task: `Initialize the project: package.json, dependencies, directory structure, config files.`,
          persona: 'hephaestus',
        },
        {
          label: 'core',
          task: `Implement the core functionality based on the spec. Write all source files.`,
          persona: 'hephaestus',
        },
        {
          label: 'test',
          task: `Verify the implementation works. Run the app, check for errors.`,
          persona: 'explore',
        },
      ],
    };
  }

  if (task.includes('fix') || task.includes('bug')) {
    return {
      mainTask: userTask,
      chunks: [
        {
          label: 'reproduce',
          task: `Find and understand the bug. Look at the code, find the root cause.`,
          persona: 'oracle',
        },
        {
          label: 'fix',
          task: `Implement the fix for the bug.`,
          persona: 'hephaestus',
        },
        {
          label: 'verify',
          task: `Verify the fix works. Test the solution.`,
          persona: 'explore',
        },
      ],
    };
  }

  // Default: single task with research
  return {
    mainTask: userTask,
    chunks: [
      {
        label: 'research',
        task: `Research this task. Find relevant docs, examples, and patterns.`,
        persona: 'librarian',
      },
      {
        label: 'execute',
        task: userTask,
        persona: 'hephaestus',
      },
    ],
  };
}

/**
 * Check if task should use ultrawork mode
 */
export function shouldUseUltrawork(task: string): boolean {
  const keywords = ['ulw', 'ultrawork', 'parallel', 'multi', 'refactor', 'create project', 'build'];
  const lower = task.toLowerCase();
  return keywords.some(k => lower.includes(k));
}
```

### src/ultrawork.ts

```typescript
/**
 * Ultrawork Executor
 * 
 * Orchestrates parallel execution of tasks using OpenClaw tools.
 */

import { PERSONAS, type PersonaConfig } from './personas/mod.js';
import { planTask, shouldUseUltrawork, type TaskChunk } from './planner.js';

/**
 * Execute ultrawork mode - parallel task execution
 */
export interface UltraworkResult {
  success: boolean;
  chunks: TaskChunk[];
  results: unknown[];
  summary: string;
}

/**
 * Get persona config by name
 */
export function getPersonaConfig(name: string): PersonaConfig | undefined {
  const persona = PERSONAS[name.toLowerCase()];
  return persona?.config;
}

/**
 * Build task prompt with persona
 */
export function buildTaskPrompt(chunk: TaskChunk): string {
  const persona = chunk.persona ? PERSONAS[chunk.persona.toLowerCase()] : null;
  
  let prompt = chunk.task;
  
  if (persona) {
    prompt = `${persona.prompt}\n\n---\n\nTask: ${chunk.task}`;
  }
  
  return prompt;
}

/**
 * Format results into summary
 */
export function formatResults(chunks: TaskChunk[], results: unknown[]): string {
  const lines: string[] = ['## Ultrawork Results', ''];
  
  for (let i = 0; i < chunks.length; i++) {
    const chunk = chunks[i];
    const result = results[i];
    lines.push(`### ${chunk.label}`);
    lines.push(`- Persona: ${chunk.persona || 'default'}`);
    lines.push(`- Status: ${result ? 'completed' : 'pending'}`);
    if (result && typeof result === 'object') {
      const r = result as { result?: string };
      if (r.result) {
        lines.push(`- Result: ${r.result.substring(0, 100)}...`);
      }
    }
    lines.push('');
  }
  
  return lines.join('\n');
}

// Re-export for convenience
export { PERSONAS, planTask, shouldUseUltrawork };
```

### ultrawork-handler.ts

```typescript
/**
 * Speckit Swarm - Ultrawork & Auto-Parallelization
 * 
 * Detecta automaticamente tarefas complexas e executa em paralelo.
 * Não precisa de palavras-chave - analisa a complexidade da tarefa.
 * 
 * Uso:
 * 1. Quando receber mensagem do usuário, chamar shouldAutoParallelize(task)
 * 2. Se true, chamar prepareUltrawork(task)
 * 3. Executar com parallel_spawn
 */

import { planTask, shouldUseUltrawork, PERSONAS, getPersonaConfig } from './src/planner.js';
import type { TaskChunk } from './src/planner.js';

// Re-implementação simples sem imports para evitar issues de módulos
const PERSONAS_MAP = {
  sisyphus: { 
    prompt: "You are Sisyphus, the main orchestration agent. Complete tasks relentlessly.", 
    config: { model: "minimax-coding-plan/MiniMax-M2.5", thinking: "high" } 
  },
  hephaestus: { 
    prompt: "You are Hephaestus, autonomous deep worker. Complete tasks without hand-holding.", 
    config: { model: "minimax-coding-plan/MiniMax-M2.5", thinking: "high" } 
  },
  oracle: { 
    prompt: "You are Oracle, design and debugging specialist. Think deeply.", 
    config: { model: "minimax-coding-plan/MiniMax-M2.5", thinking: "high" } 
  },
  librarian: { 
    prompt: "You are Librarian, research specialist. Find information.", 
    config: { model: "minimax-coding-plan/MiniMax-M2.1", thinking: "medium" } 
  },
  explore: { 
    prompt: "You are Explore, fast scout. Move quickly.", 
    config: { model: "minimax-coding-plan/MiniMax-M2.5-highspeed", thinking: "low" } 
  },
};

/**
 * Verifica se a tarefa é complexa (detecção automática)
 * Substitui containsUltrawork - agora não precisa de "ulw"
 */
export function shouldAutoParallelize(task: string): boolean {
  const keywords = ['ulw', 'ultrawork', 'parallel'];
  const hasKeyword = keywords.some(k => task.toLowerCase().includes(k));
  
  // Also detect by complexity
  const complexPatterns = [
    /criar\s+(um?\s+)?(novo|nova)/i,
    /implementar/i,
    /construir/i,
    /refatorar/i,
    /reescrever/i,
    /migrar/i,
    /criar\s+.*api/i,
    /criar\s+.*cli/i,
    /criar\s+.*projeto/i,
    /criar\s+.*app/i,
    /build\s+/i,
    /corrigir\s+o?\s*bug/i,
    /fix\s+(the\s+)?bug/i,
    /consertar/i,
  ];
  
  const isComplex = complexPatterns.some(p => p.test(task.toLowerCase()));
  
  return hasKeyword || isComplex;
}

/**
 * Detecta e limpa o prefixo ulw da tarefa
 */
export function cleanUltraworkTask(task: string): string {
  return task.replace(/^(ulw|ultrawork)\s*/i, '').trim();
}

/**
 * Executa tarefa com parallelização automática
 * 
 * Retorna um objeto pronto para usar com parallel_spawn
 */
export function prepareParallelExecution(task: string): {
  shouldExecute: boolean;
  chunks: Array<{
    label: string;
    task: string;
    model?: string;
    thinking?: string;
  }>;
  cleanedTask: string;
  reason: string;
} {
  // Usar detecção automática de complexidade
  if (!shouldAutoParallelize(task)) {
    return {
      shouldExecute: false,
      chunks: [],
      cleanedTask: task,
      reason: 'Task is simple, single agent execution',
    };
  }

  // Detectar se tem prefixo ulw para limpar
  const cleanedTask = task.replace(/^(ulw|ultrawork)\s*/i, '').trim();
  
  // Execute o planner
  const plan = planSimpleTask(cleanedTask);
  
  // Adiciona config de persona a cada chunk
  const chunksWithConfig = plan.chunks.map(chunk => {
    const personaName = chunk.persona || 'hephaestus';
    const persona = PERSONAS_MAP[personaName as keyof typeof PERSONAS_MAP];
    
    return {
      label: chunk.label,
      task: chunk.task,
      model: persona?.config.model,
      thinking: persona?.config.thinking,
    };
  });

  return {
    shouldExecute: true,
    chunks: chunksWithConfig,
    cleanedTask,
    reason: 'Task is complex - using parallel execution',
  };
}

/**
 * Versão simplificada do planner para evitar dependências
 */
function planSimpleTask(task: string): { mainTask: string; chunks: TaskChunk[] } {
  const lower = task.toLowerCase();
  
  if (lower.includes('create') || lower.includes('build') || lower.includes('implement')) {
    return {
      mainTask: task,
      chunks: [
        { label: 'spec', task: `Create SPEC.md for: ${task}. Define overview, features, file structure.`, persona: 'oracle' },
        { label: 'setup', task: `Initialize project for: ${task}. Create package.json, dependencies, directory structure.`, persona: 'hephaestus' },
        { label: 'core', task: `Implement core functionality for: ${task}. Write all source files per spec.`, persona: 'hephaestus' },
        { label: 'test', task: `Verify implementation: ${task}. Test that it works.`, persona: 'explore' },
      ],
    };
  }
  
  if (lower.includes('refactor')) {
    return {
      mainTask: task,
      chunks: [
        { label: 'analyze', task: `Analyze: ${task}. Find files to change, dependencies, issues.`, persona: 'explore' },
        { label: 'plan', task: `Create refactoring plan for: ${task}. Define changes and order.`, persona: 'oracle' },
        { label: 'implement', task: `Execute refactoring: ${task}.`, persona: 'hephaestus' },
      ],
    };
  }
  
  if (lower.includes('fix') || lower.includes('bug')) {
    return {
      mainTask: task,
      chunks: [
        { label: 'debug', task: `Find and understand bug: ${task}. Find root cause.`, persona: 'oracle' },
        { label: 'fix', task: `Fix bug: ${task}.`, persona: 'hephaestus' },
        { label: 'verify', task: `Verify fix: ${task}.`, persona: 'explore' },
      ],
    };
  }
  
  // Default
  return {
    mainTask: task,
    chunks: [
      { label: 'research', task: `Research: ${task}. Find relevant docs and patterns.`, persona: 'librarian' },
      { label: 'execute', task: task, persona: 'hephaestus' },
    ],
  };
}

/**
 * Exemplo de como usar com parallel_spawn
 * 
 * // Detecção automática - não precisa de "ulw"
 * const result = prepareParallelExecution("criar um novo CLI");
 * 
 * // Ou com "ulw" (ainda funciona)
 * const result = prepareParallelExecution("ulw create a new API");
 * 
 * if (result.shouldExecute) {
 *   parallel_spawn({
 *     tasks: result.chunks,
 *     wait: "all"
 *   });
 * }
 */
```

