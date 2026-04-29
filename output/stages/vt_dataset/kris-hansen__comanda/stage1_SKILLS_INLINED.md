---
name: comanda
version: 1.0.1
description: Generate, visualize, and execute declarative AI pipelines using the comanda CLI. Use when creating LLM workflows from natural language, viewing workflow charts, editing YAML workflow files, or processing/running comanda workflows. Supports multi-model orchestration (OpenAI, Anthropic, Google, Ollama, Claude Code, Gemini CLI, Codex).
homepage: https://comanda.sh
repository: https://github.com/kris-hansen/comanda
---

# Comanda - Declarative AI Pipelines

🌐 **Website:** [comanda.sh](https://comanda.sh) | 📦 **GitHub:** [kris-hansen/comanda](https://github.com/kris-hansen/comanda)

Comanda defines LLM workflows in YAML and runs them from the command line. Workflows can chain multiple AI models, run steps in parallel, and pipe data through processing stages.

## Installation

```bash
# macOS
brew install kris-hansen/comanda/comanda

# Or via Go
go install github.com/kris-hansen/comanda@latest
```

Then configure API keys:
```bash
comanda configure
```

## Commands

### Generate a Workflow

Create a workflow YAML from natural language:

```bash
comanda generate <output.yaml> "<prompt>"

# Examples
comanda generate summarize.yaml "Create a workflow that summarizes text input"
comanda generate review.yaml "Analyze code for bugs, then suggest fixes" -m claude-sonnet-4-20250514
```

### Visualize a Workflow

Display ASCII chart of workflow structure:

```bash
comanda chart <workflow.yaml>
comanda chart workflow.yaml --verbose
```

Shows step relationships, models used, input/output chains, and validity.

### Process/Execute a Workflow

Run a workflow file:

```bash
comanda process <workflow.yaml>

# With input
cat file.txt | comanda process analyze.yaml
echo "Design a REST API" | comanda process multi-agent.yaml

# Multiple workflows
comanda process step1.yaml step2.yaml step3.yaml
```

### View/Edit Workflows

Workflow files are YAML. Read them directly to understand or modify:

```bash
cat workflow.yaml
```

## Workflow YAML Format

### Basic Step

```yaml
step_name:
  input: STDIN | NA | filename | $VARIABLE
  model: gpt-4o | claude-sonnet-4-20250514 | gemini-pro | ollama/llama2 | claude-code | gemini-cli
  action: "Instruction for the model"
  output: STDOUT | filename | $VARIABLE
```

### Parallel Execution

```yaml
parallel-process:
  analysis-one:
    input: STDIN
    model: claude-sonnet-4-20250514
    action: "Analyze for security issues"
    output: $SECURITY

  analysis-two:
    input: STDIN
    model: gpt-4o
    action: "Analyze for performance"
    output: $PERF
```

### Chained Steps

```yaml
extract:
  input: document.pdf
  model: gpt-4o
  action: "Extract key points"
  output: $POINTS

summarize:
  input: $POINTS
  model: claude-sonnet-4-20250514
  action: "Create executive summary"
  output: STDOUT
```

### Generate + Process (Meta-workflows)

```yaml
create_workflow:
  input: NA
  generate:
    model: gpt-4o
    action: "Create a workflow that analyzes sentiment"
    output: generated.yaml

run_it:
  input: NA
  process:
    workflow_file: generated.yaml
```

## Available Models

Run `comanda configure` to set up API keys. Common models:

| Provider | Models |
|----------|--------|
| OpenAI | `gpt-4o`, `gpt-4o-mini`, `o1`, `o1-mini` |
| Anthropic | `claude-sonnet-4-20250514`, `claude-opus-4-20250514` |
| Google | `gemini-pro`, `gemini-flash` |
| Ollama | `ollama/llama2`, `ollama/mistral`, etc. |
| Agentic | `claude-code`, `gemini-cli`, `openai-codex` |

## Examples Location

See `~/clawd/comanda/examples/` for workflow samples:
- `agentic-loop/` - Autonomous agent patterns
- `claude-code/` - Claude Code integration
- `gemini-cli/` - Gemini CLI workflows
- `document-processing/` - PDF, text extraction
- `database-connections/` - DB query workflows

## Troubleshooting

- **"model not configured"**: Run `comanda configure` to add API keys
- **Workflow validation errors**: Use `comanda chart workflow.yaml` to visualize and check validity
- **Debug mode**: Add `--debug` flag for verbose logging

## [Additional Markdown]

### references/WORKFLOW-SPEC.md

# Comanda Workflow Specification

Complete reference for YAML workflow syntax.

## Step Types

### Standard Step

```yaml
step_name:
  input: <source>
  model: <model-id>
  action: "Instruction text"
  output: <destination>
```

### Generate Step (Create Workflow)

```yaml
step_name:
  input: <source>
  generate:
    model: <model-id>
    action: "Describe the workflow to create"
    output: <filename.yaml>
```

### Process Step (Execute Workflow)

```yaml
step_name:
  input: <source>
  process:
    workflow_file: <filename.yaml>
```

### Defer Step (Human-in-the-loop)

```yaml
step_name:
  input: $PREVIOUS
  defer:
    message: "Review and approve this output"
    output: $APPROVED
```

## Input Sources

| Value | Description |
|-------|-------------|
| `STDIN` | Read from standard input |
| `NA` | No input required |
| `filename.txt` | Read from file |
| `$VARIABLE` | Use variable from previous step |
| `URL:https://...` | Fetch from URL |

## Output Destinations

| Value | Description |
|-------|-------------|
| `STDOUT` | Print to standard output |
| `filename.txt` | Write to file |
| `$VARIABLE` | Store in variable for next step |

## Parallel Execution

Wrap steps in `parallel-process:` to run concurrently:

```yaml
parallel-process:
  step-a:
    input: STDIN
    model: gpt-4o
    action: "Task A"
    output: $RESULT_A

  step-b:
    input: STDIN
    model: claude-sonnet-4-20250514
    action: "Task B"
    output: $RESULT_B

combine:
  input: "$RESULT_A\n$RESULT_B"
  model: gpt-4o
  action: "Synthesize results"
  output: STDOUT
```

## Conditional Logic

Use model output to branch:

```yaml
classify:
  input: STDIN
  model: gpt-4o
  action: "Classify as: BUG, FEATURE, or QUESTION. Reply with only the classification."
  output: $TYPE

handle:
  input: "$TYPE: $STDIN"
  model: claude-sonnet-4-20250514
  action: "Handle based on the classification type"
  output: STDOUT
```

## Multi-file Processing

```bash
# Process multiple files
for f in *.txt; do
  cat "$f" | comanda process analyze.yaml > "${f%.txt}.analysis.md"
done

# Or use shell expansion in workflow
comanda process batch.yaml --input "docs/*.md"
```

## Environment Variables

Workflows can reference environment variables:

```yaml
step:
  input: NA
  model: gpt-4o
  action: "API endpoint is ${API_URL}"
  output: STDOUT
```

## Agentic Models

Special models that run external tools:

```yaml
code_review:
  input: STDIN
  model: claude-code
  action: "Review this code and suggest improvements"
  output: $REVIEW
```

Agentic models: `claude-code`, `gemini-cli`, `openai-codex`

These models can execute commands, edit files, and interact with the filesystem.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kris-hansen",
  "slug": "comanda",
  "displayName": "Comanda",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770853871805,
    "commit": "https://github.com/openclaw/skills/commit/ee88beda3e9b44fd904c8d72a1954835c8297eb2"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770525237460,
      "commit": "https://github.com/openclaw/skills/commit/d00b415ce24fc9f8080e0afe7a4b32ed3f03ed1f"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769572109542,
      "commit": "https://github.com/clawdbot/skills/commit/8187ea6cc74a917aad62705458f1af5690b8ec55"
    }
  ]
}
```

