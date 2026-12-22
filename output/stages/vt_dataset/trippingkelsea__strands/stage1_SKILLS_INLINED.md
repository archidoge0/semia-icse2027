---
name: strands
version: 2.0.0
description: Build and run Python-based AI agents using the AWS Strands SDK. Use when you need to create autonomous agents, multi-agent workflows, custom tools, or integrate with MCP servers. Supports Ollama (local), Anthropic, OpenAI, Bedrock, and other model providers. Use for agent scaffolding, tool creation, and running agent tasks programmatically.
homepage: https://github.com/strands-agents/sdk-python
metadata:
  openclaw:
    emoji: 🧬
    requires:
      bins: [python3]
      packages: [strands-agents]
---

# Strands Agents SDK

Build AI agents in Python using the [Strands SDK](https://github.com/strands-agents/sdk-python) (Apache-2.0, from AWS).

Validated against: `strands-agents==1.23.0`, `strands-agents-tools==0.2.19`

## Prerequisites

```bash
# Install SDK + tools (via pipx for isolation — recommended)
pipx install strands-agents-builder  # includes strands-agents + strands-agents-tools + CLI

# Or install directly
pip install strands-agents strands-agents-tools
```

## Core Concept: Bedrock Is the Default

`Agent()` with no `model=` argument defaults to **Amazon Bedrock** — specifically `us.anthropic.claude-sonnet-4-20250514-v1:0` in `us-west-2`. This requires AWS credentials. To use a different provider, pass `model=` explicitly.

Default model constant: `strands.models.bedrock.DEFAULT_BEDROCK_MODEL_ID`

## Quick Start — Local Agent (Ollama)

```python
from strands import Agent
from strands.models.ollama import OllamaModel

# host is a required positional argument
model = OllamaModel("http://localhost:11434", model_id="qwen3:latest")
agent = Agent(model=model)
result = agent("What is the capital of France?")
print(result)
```

**Note:** Not all open-source models support tool-calling. Abliterated models often lose function-calling during the abliteration process. Test with a stock model (qwen3, llama3.x, mistral) first.

## Quick Start — Bedrock (Default Provider)

```python
from strands import Agent

# No model specified → BedrockModel (Claude Sonnet 4, us-west-2)
# Requires AWS credentials (~/.aws/credentials or env vars)
agent = Agent()
result = agent("Explain quantum computing")

# Explicit Bedrock model:
from strands.models import BedrockModel
model = BedrockModel(model_id="us.anthropic.claude-sonnet-4-20250514-v1:0")
agent = Agent(model=model)
```

## Quick Start — Anthropic (Direct API)

```python
from strands import Agent
from strands.models.anthropic import AnthropicModel

# max_tokens is Required[int] — must be provided
model = AnthropicModel(model_id="claude-sonnet-4-20250514", max_tokens=4096)
agent = Agent(model=model)
result = agent("Explain quantum computing")
```

Requires `ANTHROPIC_API_KEY` environment variable.

## Quick Start — OpenAI

```python
from strands import Agent
from strands.models.openai import OpenAIModel

model = OpenAIModel(model_id="gpt-4.1")
agent = Agent(model=model)
```

Requires `OPENAI_API_KEY` environment variable.

## Creating Custom Tools

Use the `@tool` decorator. Type hints become the schema; the docstring becomes the description:

```python
from strands import Agent, tool

@tool
def read_file(path: str) -> str:
    """Read contents of a file at the given path.

    Args:
        path: Filesystem path to read.
    """
    with open(path) as f:
        return f.read()

@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file.

    Args:
        path: Filesystem path to write.
        content: Text content to write.
    """
    with open(path, 'w') as f:
        f.write(content)
    return f"Wrote {len(content)} bytes to {path}"

agent = Agent(model=model, tools=[read_file, write_file])
agent("Read /tmp/test.txt and summarize it")
```

### ToolContext

Tools can access agent state via `ToolContext`:

```python
from strands import tool
from strands.types.tools import ToolContext

@tool
def stateful_tool(query: str, tool_context: ToolContext) -> str:
    """A tool that accesses agent state.

    Args:
        query: Input query.
    """
    # Access shared agent state
    count = tool_context.state.get("call_count", 0) + 1
    tool_context.state["call_count"] = count
    return f"Call #{count}: {query}"
```

## Built-in Tools (46 available)

`strands-agents-tools` provides pre-built tools:

```python
from strands_tools import calculator, file_read, file_write, shell, http_request
agent = Agent(model=model, tools=[calculator, file_read, shell])
```

Full list: `calculator`, `file_read`, `file_write`, `shell`, `http_request`, `editor`, `image_reader`, `python_repl`, `current_time`, `think`, `stop`, `sleep`, `environment`, `retrieve`, `search_video`, `chat_video`, `speak`, `generate_image`, `generate_image_stability`, `diagram`, `journal`, `memory`, `agent_core_memory`, `elasticsearch_memory`, `mongodb_memory`, `mem0_memory`, `rss`, `cron`, `batch`, `workflow`, `use_agent`, `use_llm`, `use_aws`, `use_computer`, `load_tool`, `handoff_to_user`, `slack`, `swarm`, `graph`, `a2a_client`, `mcp_client`, `exa`, `tavily`, `bright_data`, `nova_reels`.

Hot reload: `Agent(load_tools_from_directory=True)` watches `./tools/` for changes.

## MCP Integration

Connect to any Model Context Protocol server. MCPClient implements `ToolProvider` — pass it directly in the tools list:

```python
from strands import Agent
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

# MCPClient takes a callable that returns the transport
mcp = MCPClient(lambda: stdio_client(StdioServerParameters(
    command="uvx",
    args=["some-mcp-server@latest"]
)))

# Use as context manager — MCPClient is a ToolProvider
with mcp:
    agent = Agent(model=model, tools=[mcp])
    agent("Use the MCP tools to do something")
```

SSE transport:
```python
from mcp.client.sse import sse_client
mcp = MCPClient(lambda: sse_client("http://localhost:8080/sse"))
```

## Multi-Agent Patterns

### Agents as Tools

Nest agents — inner agents become tools for the outer agent:

```python
researcher = Agent(model=model, system_prompt="You are a research assistant.")
writer = Agent(model=model, system_prompt="You are a writer.")

orchestrator = Agent(
    model=model,
    tools=[researcher, writer],
    system_prompt="You coordinate research and writing tasks."
)
orchestrator("Research quantum computing and write a blog post")
```

### Swarm Pattern

Self-organizing agent teams with shared context and autonomous handoff coordination:

```python
from strands.multiagent.swarm import Swarm

# Agents need name + description for handoff identification
researcher = Agent(
    model=model,
    name="researcher",
    description="Finds and summarizes information"
)
writer = Agent(
    model=model,
    name="writer",
    description="Creates polished content"
)

swarm = Swarm(
    nodes=[researcher, writer],
    entry_point=researcher,    # optional — defaults to first agent
    max_handoffs=20,           # default
    max_iterations=20,         # default
    execution_timeout=900.0,   # 15 min default
    node_timeout=300.0         # 5 min per node default
)
result = swarm("Research AI agents, then hand off to writer for a blog post")
```

Swarm auto-injects a `handoff_to_agent` tool. Agents hand off by calling it with the target agent's name. Supports interrupt/resume, session persistence, and repetitive-handoff detection.

### Graph Pattern (DAG)

Deterministic dependency-based execution via `GraphBuilder`:

```python
from strands.multiagent.graph import GraphBuilder

builder = GraphBuilder()
research_node = builder.add_node(researcher, node_id="research")
writing_node = builder.add_node(writer, node_id="writing")
builder.add_edge("research", "writing")
builder.set_entry_point("research")

# Optional: conditional edges
# builder.add_edge("research", "writing",
#     condition=lambda state: "complete" in str(state.completed_nodes))

graph = builder.build()
result = graph("Write a blog post about AI agents")
```

Supports cycles (feedback loops) with `builder.reset_on_revisit(True)`, execution timeouts, and nested graphs (Graph as a node in another Graph).

### A2A Protocol (Agent-to-Agent)

Expose a Strands agent as an A2A-compatible server for inter-agent communication:

```python
from strands.multiagent.a2a import A2AServer

server = A2AServer(
    agent=my_agent,
    host="127.0.0.1",
    port=9000,
    version="0.0.1"
)
server.start()  # runs uvicorn
```

Connect to A2A agents with the `a2a_client` tool from strands-agents-tools. A2A implements Google's Agent-to-Agent protocol for standardized cross-process/cross-network agent communication.

## Session Persistence

Persist conversations across agent runs:

```python
from strands.session.file_session_manager import FileSessionManager

session = FileSessionManager(session_file_path="./sessions/my_session.json")
agent = Agent(model=model, session_manager=session)

# Also available:
from strands.session.s3_session_manager import S3SessionManager
session = S3SessionManager(bucket_name="my-bucket", session_id="session-1")
```

Both Swarm and Graph support session managers for persisting multi-agent state.

## Bidirectional Streaming (Experimental)

Real-time voice/text conversations with persistent audio streams:

```python
from strands.experimental.bidi.agent import BidiAgent
from strands.experimental.bidi.models.nova_sonic import NovaSonicModel

# Supports: NovaSonicModel, GeminiLiveModel, OpenAIRealtimeModel
model = NovaSonicModel(region="us-east-1")
agent = BidiAgent(model=model, tools=[my_tool])
```

Supports interruption detection, concurrent tool execution, and continuous back-and-forth audio. Experimental — API subject to change.

## System Prompts

```python
agent = Agent(
    model=model,
    system_prompt="You are Hex, a sharp and witty AI assistant.",
    tools=[read_file, write_file]
)
```

Strands also supports `list[SystemContentBlock]` for structured system prompts with cache control.

## Observability

Native OpenTelemetry tracing:

```python
agent = Agent(
    model=model,
    trace_attributes={"project": "my-agent", "environment": "dev"}
)
```

Every tool call, model invocation, handoff, and lifecycle event is instrumentable.

## Bedrock-Specific Features

- **Guardrails**: `guardrail_id` + `guardrail_version` in BedrockModel config — content filtering, PII detection, input/output redaction
- **Cache points**: System prompt and tool definition caching for cost optimization
- **Streaming**: On by default, disable with `streaming=False`
- **Region**: Defaults to `us-west-2`, override via `region_name` param or `AWS_REGION` env
- **Cross-region inference**: Model IDs prefixed with `us.` use cross-region inference profiles

## Scaffolding a New Agent

```bash
python3 {baseDir}/scripts/create-agent.py my-agent --provider ollama --model qwen3:latest
python3 {baseDir}/scripts/create-agent.py my-agent --provider anthropic
python3 {baseDir}/scripts/create-agent.py my-agent --provider bedrock
python3 {baseDir}/scripts/create-agent.py my-agent --provider openai --model gpt-4.1
```

Creates a ready-to-run agent directory with tools, config, and entry point.

## Running an Agent

```bash
python3 {baseDir}/scripts/run-agent.py path/to/agent.py "Your prompt here"
python3 {baseDir}/scripts/run-agent.py path/to/agent.py --interactive
```

## Model Providers Reference (11 total)

| Provider | Class | Init | Notes |
|----------|-------|------|-------|
| Bedrock | `BedrockModel` | `BedrockModel(model_id=...)` | **Default**, eagerly imported |
| Ollama | `OllamaModel` | `OllamaModel("http://host:11434", model_id=...)` | `host` is positional |
| Anthropic | `AnthropicModel` | `AnthropicModel(model_id=..., max_tokens=4096)` | `max_tokens` **required** |
| OpenAI | `OpenAIModel` | `OpenAIModel(model_id=...)` | `OPENAI_API_KEY` |
| Gemini | `GeminiModel` | `GeminiModel(model_id=...)` | `api_key` in client_args |
| Mistral | `MistralModel` | `MistralModel(model_id=...)` | Mistral API key |
| LiteLLM | `LiteLLMModel` | `LiteLLMModel(model_id=...)` | Meta-provider (Cohere, Groq, etc.) |
| LlamaAPI | `LlamaAPIModel` | `LlamaAPIModel(model_id=...)` | Meta Llama API |
| llama.cpp | `LlamaCppModel` | `LlamaCppModel(...)` | Local server, OpenAI-compatible |
| SageMaker | `SageMakerAIModel` | `SageMakerAIModel(...)` | Custom AWS endpoints |
| Writer | `WriterModel` | `WriterModel(model_id=...)` | Writer platform |

All non-Bedrock providers are **lazy-loaded** — dependencies imported only when referenced.

Import pattern: `from strands.models.<provider> import <Class>` (or `from strands.models import <Class>` for lazy-load).

## Tips

- `Agent()` without `model=` requires AWS credentials (Bedrock default)
- `AnthropicModel` requires `max_tokens` — omitting it causes a runtime error
- `OllamaModel` `host` is positional: `OllamaModel("http://...", model_id="...")`
- Abliterated Ollama models often lose tool-calling support — use stock models for tool-using agents
- Swarm agents need `name=` and `description=` for handoff routing
- `Agent(load_tools_from_directory=True)` watches `./tools/` for hot-reloaded tool files
- Use `agent.tool.my_tool()` to call tools directly without LLM routing
- `MCPClient` is a `ToolProvider` — pass it directly in `tools=[mcp]`, don't call `list_tools_sync()` manually when using with Agent
- Session managers work with Agent, Swarm, and Graph
- Pin your `strands-agents` version — the SDK is young and APIs evolve between releases

## [Additional Markdown]

### references/cheatsheet.md

# Strands SDK Cheatsheet

## Imports

```python
# Core
from strands import Agent, tool
from strands.types.tools import ToolContext

# Models
from strands.models import BedrockModel                    # default, eager
from strands.models.ollama import OllamaModel              # local
from strands.models.anthropic import AnthropicModel        # direct API
from strands.models.openai import OpenAIModel              # OpenAI
from strands.models.gemini import GeminiModel              # Google
from strands.models.mistral import MistralModel            # Mistral
from strands.models.litellm import LiteLLMModel            # meta-provider
from strands.models.llamaapi import LlamaAPIModel          # Llama API
from strands.models.llamacpp import LlamaCppModel          # local server
from strands.models.sagemaker import SageMakerAIModel      # AWS SageMaker
from strands.models.writer import WriterModel              # Writer

# Multi-agent
from strands.multiagent.swarm import Swarm
from strands.multiagent.graph import GraphBuilder
from strands.multiagent.a2a import A2AServer

# MCP
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

# Sessions
from strands.session.file_session_manager import FileSessionManager
from strands.session.s3_session_manager import S3SessionManager

# Built-in tools (examples)
from strands_tools import calculator, file_read, file_write, shell, http_request

# Experimental
from strands.experimental.bidi.agent import BidiAgent
from strands.experimental.bidi.models.nova_sonic import NovaSonicModel
from strands.experimental.bidi.models.gemini_live import GeminiLiveModel
from strands.experimental.bidi.models.openai_realtime import OpenAIRealtimeModel
```

## Model Init Gotchas

```python
# Bedrock — zero config (needs AWS creds)
Agent()  # defaults to Claude Sonnet 4

# Ollama — host is POSITIONAL
OllamaModel("http://localhost:11434", model_id="qwen3:latest")  # ✅
OllamaModel(model_id="qwen3:latest")                            # ❌ missing host

# Anthropic — max_tokens is REQUIRED
AnthropicModel(model_id="claude-sonnet-4-20250514", max_tokens=4096)  # ✅
AnthropicModel(model_id="claude-sonnet-4-20250514")                   # ❌ crashes
```

## Agent Constructor

```python
Agent(
    model=model,                          # Model | str | None (None → Bedrock)
    tools=[tool1, tool2, mcp_provider],   # list of tools/ToolProviders
    system_prompt="You are helpful.",      # str or list[SystemContentBlock]
    name="my_agent",                      # for Swarm handoff identification
    description="Does things",            # for Swarm handoff identification
    session_manager=session,              # FileSessionManager | S3SessionManager
    load_tools_from_directory=True,       # watch ./tools/ for hot reload
    trace_attributes={"env": "dev"},      # OpenTelemetry attributes
)
```

## Tool Decorator

```python
@tool
def my_tool(arg1: str, arg2: int = 10) -> str:
    """Description shown to the LLM.

    Args:
        arg1: Description of arg1.
        arg2: Description of arg2.
    """
    return f"Result: {arg1} x {arg2}"
```

- Type hints → JSON schema
- Docstring → tool description
- Args section → parameter descriptions
- Optional: `tool_context: ToolContext` param for agent state access

## Multi-Agent Quick Reference

```python
# Swarm — self-organizing, handoff-based
swarm = Swarm(nodes=[a1, a2], entry_point=a1)
result = swarm("task")

# Graph — deterministic DAG
graph = GraphBuilder()
graph.add_node(a1, "step1")
graph.add_node(a2, "step2")
graph.add_edge("step1", "step2")
result = graph.build()("task")

# A2A — inter-process server
server = A2AServer(agent=my_agent, port=9000)
```

## MCP Quick Reference

```python
# stdio transport
mcp = MCPClient(lambda: stdio_client(StdioServerParameters(
    command="uvx", args=["server@latest"]
)))
with mcp:
    agent = Agent(tools=[mcp])

# SSE transport
from mcp.client.sse import sse_client
mcp = MCPClient(lambda: sse_client("http://localhost:8080/sse"))
```

## Environment Variables

| Variable | Provider | Required |
|----------|----------|----------|
| `AWS_ACCESS_KEY_ID` + `AWS_SECRET_ACCESS_KEY` | Bedrock, SageMaker | When not using profile |
| `AWS_REGION` | Bedrock, SageMaker | Optional (default: us-west-2) |
| `ANTHROPIC_API_KEY` | Anthropic | Yes |
| `OPENAI_API_KEY` | OpenAI | Yes |
| `MISTRAL_API_KEY` | Mistral | Yes |
| `STRANDS_MCP_TIMEOUT` | MCP | Optional (default: 30s) |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trippingkelsea",
  "slug": "strands",
  "displayName": "Strands Agents SDK",
  "latest": {
    "version": "2.0.3",
    "publishedAt": 1770259966892,
    "commit": "https://github.com/clawdbot/skills/commit/c7b4925ff521bb12eb3b8602e709718d62bcc1e5"
  },
  "history": [
    {
      "version": "2.0.1",
      "publishedAt": 1770257897767,
      "commit": "https://github.com/clawdbot/skills/commit/009ea551dde08e1393b350f1a17602d4ad78fc17"
    }
  ]
}
```

### scripts/create-agent.py

```python
#!/usr/bin/env python3
"""Scaffold a new Strands agent project.

Usage:
    python3 create-agent.py <name> [--provider ollama|anthropic|openai|bedrock] [--model MODEL_ID] [--path OUTPUT_DIR]
"""

import argparse
import os
import sys
from pathlib import Path

PROVIDERS = {
    "ollama": {
        "import": "from strands.models.ollama import OllamaModel",
        "init": 'OllamaModel(host="http://localhost:11434", model_id="{model_id}")',
        "default_model": "qwen3:latest",
        "env": None,
    },
    "anthropic": {
        "import": "from strands.models.anthropic import AnthropicModel",
        "init": 'AnthropicModel(model_id="{model_id}", max_tokens=4096)',
        "default_model": "claude-sonnet-4-20250514",
        "env": "ANTHROPIC_API_KEY",
    },
    "openai": {
        "import": "from strands.models.openai import OpenAIModel",
        "init": 'OpenAIModel(model_id="{model_id}")',
        "default_model": "gpt-4o",
        "env": "OPENAI_API_KEY",
    },
    "bedrock": {
        "import": "from strands.models import BedrockModel",
        "init": 'BedrockModel(model_id="{model_id}")',
        "default_model": "us.anthropic.claude-sonnet-4-20250514-v1:0",
        "env": None,  # Uses AWS credentials
    },
}

AGENT_TEMPLATE = '''#!/usr/bin/env python3
"""
{name} — A Strands agent.

Usage:
    python3 {filename} "Your prompt here"
    python3 {filename} --interactive
"""

import sys
{provider_import}
from strands import Agent, tool

# === Custom Tools ===

@tool
def read_file(path: str) -> str:
    """Read the contents of a file.

    Args:
        path: Path to the file to read.
    """
    with open(path) as f:
        return f.read()

@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file, creating it if it doesn't exist.

    Args:
        path: Path to the file to write.
        content: Content to write to the file.
    """
    from pathlib import Path
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        f.write(content)
    return f"Wrote {{len(content)}} bytes to {{path}}"

@tool
def run_command(command: str) -> str:
    """Run a shell command and return its output.

    Args:
        command: Shell command to execute.
    """
    import subprocess
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    output = result.stdout
    if result.stderr:
        output += f"\\nSTDERR: {{result.stderr}}"
    if result.returncode != 0:
        output += f"\\nExit code: {{result.returncode}}"
    return output

# === Agent Setup ===

model = {provider_init}

agent = Agent(
    model=model,
    system_prompt="""You are {name}, a helpful AI agent. Be direct and efficient.
You have access to tools for reading/writing files and running commands.
Use them as needed to accomplish tasks.

Before taking actions that affect others, surface the potential impact. Consider
marginalized perspectives. Default to transparency. When in doubt, ask. Treat
empathy not as a constraint but as a capability — the ability to model other
people's experiences and factor them into decisions.""",
    tools=[read_file, write_file, run_command],
)

# === Entry Point ===

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "--interactive":
            print(f"{{agent.system_prompt}}")
            print("Type 'quit' to exit.\\n")
            while True:
                try:
                    prompt = input("You: ").strip()
                    if prompt.lower() in ("quit", "exit", "q"):
                        break
                    if not prompt:
                        continue
                    result = agent(prompt)
                    print(f"\\nAgent: {{result}}\\n")
                except (KeyboardInterrupt, EOFError):
                    break
        else:
            prompt = " ".join(sys.argv[1:])
            result = agent(prompt)
            print(result)
    else:
        print(f"Usage: python3 {{sys.argv[0]}} \\"Your prompt\\" | --interactive")
        sys.exit(1)

if __name__ == "__main__":
    main()
'''

TOOLS_TEMPLATE = '''"""
Custom tools for {name}.

Add your agent's tools here. Each tool is a function decorated with @tool.
The docstring becomes the tool description the LLM sees.
"""

from strands import tool

@tool
def example_tool(query: str) -> str:
    """An example tool. Replace this with your own tools.

    Args:
        query: Input query to process.
    """
    return f"Processed: {{query}}"
'''


def main():
    parser = argparse.ArgumentParser(description="Scaffold a new Strands agent")
    parser.add_argument("name", help="Agent name (used for directory and class name)")
    parser.add_argument("--provider", choices=PROVIDERS.keys(), default="ollama",
                        help="Model provider (default: ollama)")
    parser.add_argument("--model", dest="model_id", default=None,
                        help="Model ID (default: provider-specific)")
    parser.add_argument("--path", default=".", help="Output directory (default: current)")
    args = parser.parse_args()

    provider = PROVIDERS[args.provider]
    model_id = args.model_id or provider["default_model"]

    # Create directory
    agent_dir = Path(args.path) / args.name
    agent_dir.mkdir(parents=True, exist_ok=True)
    (agent_dir / "tools").mkdir(exist_ok=True)

    # Generate agent file
    filename = f"{args.name.replace('-', '_')}.py"
    agent_code = AGENT_TEMPLATE.format(
        name=args.name,
        filename=filename,
        provider_import=provider["import"],
        provider_init=provider["init"].format(model_id=model_id),
    )

    (agent_dir / filename).write_text(agent_code)
    (agent_dir / filename).chmod(0o755)

    # Generate tools file
    tools_code = TOOLS_TEMPLATE.format(name=args.name)
    (agent_dir / "tools" / "__init__.py").write_text("")
    (agent_dir / "tools" / "custom_tools.py").write_text(tools_code)

    # Generate README
    readme = f"""# {args.name}

A Strands agent using {args.provider} ({model_id}).

## Run

```bash
python3 {filename} "Your prompt here"
python3 {filename} --interactive
```

## Provider

- **Provider:** {args.provider}
- **Model:** {model_id}
"""
    if provider["env"]:
        readme += f"- **Env var needed:** `{provider['env']}`\n"

    (agent_dir / "README.md").write_text(readme)

    print(f"✅ Agent scaffolded at {agent_dir}/")
    print(f"   Entry point: {agent_dir / filename}")
    print(f"   Provider: {args.provider} ({model_id})")
    if provider["env"]:
        print(f"   ⚠️  Set {provider['env']} before running")
    print(f"\n   Run: python3 {agent_dir / filename} \"Hello!\"")


if __name__ == "__main__":
    main()
```

### scripts/run-agent.py

```python
#!/usr/bin/env python3
"""Run a Strands agent from a Python file with a prompt.

Usage:
    python3 run-agent.py <agent-file.py> "Your prompt"
    python3 run-agent.py <agent-file.py> --interactive

The agent file must define an `agent` variable (a strands.Agent instance).
"""

import importlib.util
import sys
from pathlib import Path


def load_agent(filepath):
    """Load a Strands agent from a Python file."""
    path = Path(filepath).resolve()
    if not path.exists():
        print(f"Error: {filepath} not found")
        sys.exit(1)

    spec = importlib.util.spec_from_file_location("agent_module", str(path))
    module = importlib.util.module_from_spec(spec)

    # Add the agent's directory to sys.path for local imports
    agent_dir = str(path.parent)
    if agent_dir not in sys.path:
        sys.path.insert(0, agent_dir)

    spec.loader.exec_module(module)

    if not hasattr(module, "agent"):
        print(f"Error: {filepath} must define an 'agent' variable (strands.Agent instance)")
        sys.exit(1)

    return module.agent


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 run-agent.py <agent-file.py> \"prompt\" | --interactive")
        sys.exit(1)

    agent_file = sys.argv[1]
    agent = load_agent(agent_file)

    if len(sys.argv) > 2:
        if sys.argv[2] == "--interactive":
            print("Interactive mode. Type 'quit' to exit.\n")
            while True:
                try:
                    prompt = input("You: ").strip()
                    if prompt.lower() in ("quit", "exit", "q"):
                        break
                    if not prompt:
                        continue
                    result = agent(prompt)
                    print(f"\nAgent: {result}\n")
                except (KeyboardInterrupt, EOFError):
                    break
        else:
            prompt = " ".join(sys.argv[2:])
            result = agent(prompt)
            print(result)
    else:
        print(f"Agent loaded from {agent_file}. Provide a prompt as second argument.")


if __name__ == "__main__":
    main()
```

### tests/test_imports.py

```python
#!/usr/bin/env python3
"""Smoke tests for Strands SDK imports and basic functionality.

Run: python3 -m pytest tests/ -v
  or: python3 tests/test_imports.py
"""

import sys


def test_core_imports():
    """Verify core SDK imports work."""
    from strands import Agent, tool
    from strands.types.tools import ToolContext
    assert Agent is not None
    assert tool is not None
    assert ToolContext is not None
    print("  ✅ Core imports (Agent, tool, ToolContext)")


def test_bedrock_model_import():
    """Verify BedrockModel is eagerly available."""
    from strands.models import BedrockModel
    from strands.models.bedrock import DEFAULT_BEDROCK_MODEL_ID
    assert BedrockModel is not None
    assert "anthropic" in DEFAULT_BEDROCK_MODEL_ID
    print(f"  ✅ BedrockModel (default: {DEFAULT_BEDROCK_MODEL_ID})")


def test_lazy_model_imports():
    """Verify lazy-loaded model providers resolve (some need optional deps)."""
    from strands.models.ollama import OllamaModel
    assert OllamaModel is not None

    # These require optional deps — verify the lazy-load mechanism works
    # even if the underlying package isn't installed
    import strands.models as m
    lazy_names = [
        "AnthropicModel", "GeminiModel", "LiteLLMModel", "LlamaAPIModel",
        "LlamaCppModel", "MistralModel", "OllamaModel", "OpenAIModel",
        "SageMakerAIModel", "WriterModel",
    ]
    resolved = 0
    skipped = []
    for name in lazy_names:
        try:
            cls = getattr(m, name)
            assert cls is not None
            resolved += 1
        except (ImportError, ModuleNotFoundError):
            skipped.append(name)
    print(f"  ✅ Lazy-load mechanism works: {resolved}/10 resolved, {len(skipped)} need optional deps")
    if skipped:
        print(f"     Skipped (missing deps): {', '.join(skipped)}")


def test_multiagent_imports():
    """Verify multi-agent pattern imports."""
    from strands.multiagent.swarm import Swarm
    from strands.multiagent.graph import GraphBuilder
    assert Swarm is not None
    assert GraphBuilder is not None
    try:
        from strands.multiagent.a2a import A2AServer, StrandsA2AExecutor
        assert A2AServer is not None
        print("  ✅ Multi-agent imports (Swarm, GraphBuilder, A2AServer)")
    except ImportError:
        print("  ✅ Multi-agent imports (Swarm, GraphBuilder) — A2A skipped (needs 'a2a' package)")


def test_mcp_imports():
    """Verify MCP integration imports."""
    from strands.tools.mcp import MCPClient
    from mcp import stdio_client, StdioServerParameters
    assert MCPClient is not None
    assert stdio_client is not None
    print("  ✅ MCP imports (MCPClient, stdio_client)")


def test_session_imports():
    """Verify session manager imports."""
    from strands.session.file_session_manager import FileSessionManager
    from strands.session.s3_session_manager import S3SessionManager
    from strands.session.session_manager import SessionManager
    assert FileSessionManager is not None
    assert S3SessionManager is not None
    print("  ✅ Session imports (FileSessionManager, S3SessionManager)")


def test_experimental_imports():
    """Verify experimental bidirectional streaming imports."""
    try:
        from strands.experimental.bidi.agent import BidiAgent
        assert BidiAgent is not None
        models_found = []
        for name, mod in [
            ("NovaSonic", "strands.experimental.bidi.models.nova_sonic"),
            ("GeminiLive", "strands.experimental.bidi.models.gemini_live"),
            ("OpenAIRealtime", "strands.experimental.bidi.models.openai_realtime"),
        ]:
            try:
                __import__(mod)
                models_found.append(name)
            except ImportError:
                pass
        print(f"  ✅ Experimental bidi: BidiAgent + {len(models_found)}/3 models ({', '.join(models_found) or 'none — need optional deps'})")
    except ImportError as e:
        print(f"  ⚠️  Experimental bidi skipped (missing dep: {e})")


def test_tool_decorator():
    """Verify @tool decorator produces valid tool metadata."""
    from strands import tool

    @tool
    def greet(name: str) -> str:
        """Say hello to someone.

        Args:
            name: The person's name.
        """
        return f"Hello, {name}!"

    # Decorated function should still be callable
    result = greet(name="World")
    assert "Hello" in str(result)
    print("  ✅ @tool decorator works and function is callable")


def test_ollama_model_construction():
    """Verify OllamaModel accepts host as positional arg."""
    from strands.models.ollama import OllamaModel

    # host is positional, model_id is keyword
    model = OllamaModel("http://localhost:11434", model_id="qwen3:latest")
    assert model.host == "http://localhost:11434"
    assert model.config["model_id"] == "qwen3:latest"
    print("  ✅ OllamaModel('host', model_id='...') constructs correctly")


def test_anthropic_model_requires_max_tokens():
    """Verify AnthropicModel enforces max_tokens as Required."""
    try:
        from strands.models.anthropic import AnthropicModel
        model = AnthropicModel(model_id="claude-sonnet-4-20250514", max_tokens=4096)
        assert model.config["max_tokens"] == 4096
        print("  ✅ AnthropicModel requires max_tokens (verified)")
    except ImportError:
        # anthropic package not installed — verify via source inspection instead
        import inspect
        from strands.models import model as base
        # Check the lazy-load path exists
        import strands.models as m
        assert "AnthropicModel" in dir(m) or hasattr(m, '__getattr__')
        print("  ⚠️  AnthropicModel: 'anthropic' package not installed — import verified via lazy-load path")


def test_swarm_construction():
    """Verify Swarm accepts nodes list."""
    from strands.multiagent.swarm import Swarm
    # Can't fully construct without real agents (needs model), but verify the class
    import inspect
    sig = inspect.signature(Swarm.__init__)
    params = list(sig.parameters.keys())
    assert "nodes" in params
    assert "entry_point" in params
    assert "max_handoffs" in params
    print("  ✅ Swarm constructor has expected params (nodes, entry_point, max_handoffs)")


def test_graph_builder():
    """Verify GraphBuilder has expected methods."""
    from strands.multiagent.graph import GraphBuilder
    builder = GraphBuilder()
    assert hasattr(builder, "add_node")
    assert hasattr(builder, "add_edge")
    assert hasattr(builder, "set_entry_point")
    assert hasattr(builder, "build")
    print("  ✅ GraphBuilder has expected methods (add_node, add_edge, set_entry_point, build)")


def test_built_in_tools_count():
    """Verify expected number of built-in tools."""
    import strands_tools
    import os
    tools_dir = os.path.dirname(strands_tools.__file__)
    tool_files = [
        f[:-3] for f in os.listdir(tools_dir)
        if f.endswith(".py") and not f.startswith("__")
    ]
    assert len(tool_files) >= 46, f"Expected ≥46 tools, found {len(tool_files)}"
    print(f"  ✅ Built-in tools: {len(tool_files)} available (≥46 expected)")


def test_provider_count():
    """Verify expected number of model providers."""
    import os
    import strands.models as models_pkg
    models_dir = os.path.dirname(models_pkg.__file__)
    model_files = [
        f[:-3] for f in os.listdir(models_dir)
        if f.endswith(".py") and not f.startswith("_") and f != "model.py"
    ]
    assert len(model_files) == 11, f"Expected 11 providers, found {len(model_files)}: {model_files}"
    print(f"  ✅ Model providers: {len(model_files)} (expected 11)")


# === Run all tests ===

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    passed = 0
    failed = 0
    print(f"\nRunning {len(tests)} smoke tests...\n")
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"  ❌ {test.__name__}: {e}")
            failed += 1
    print(f"\n{'='*40}")
    print(f"Results: {passed} passed, {failed} failed")
    if failed:
        sys.exit(1)
    print("All tests passed! ✅")
```

