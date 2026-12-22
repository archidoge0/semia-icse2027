---
name: lobster-dev
description: |
  Develop, extend, and contribute to Lobster AI — the multi-agent bioinformatics engine.
  Use when working on Lobster codebase, creating agents/services, understanding architecture,
  fixing bugs, adding features, or contributing to the open-source project.
  
  Trigger phrases: "add agent", "create service", "extend lobster", "contribute",
  "understand architecture", "how does X work in lobster", "fix bug", "add feature",
  "write tests", "lobster development", "agent development", "bioinformatics code"
---

# Lobster AI Development Guide

**Lobster AI** is a multi-agent bioinformatics platform using LangGraph for orchestration.
This skill teaches you how to work with, extend, and contribute to the codebase.

## Quick Navigation

| Task | Documentation |
|------|---------------|
| **Architecture overview** | [references/architecture.md](references/architecture.md) |
| **Creating new agents** | [references/creating-agents.md](references/creating-agents.md) |
| **Creating new services** | [references/creating-services.md](references/creating-services.md) |
| **Code layout & finding files** | [references/code-layout.md](references/code-layout.md) |
| **Testing patterns** | [references/testing.md](references/testing.md) |
| **CLI reference** | [references/cli.md](references/cli.md) |

## Critical Rules

1. **ComponentRegistry is truth** — Agents discovered via entry points, NOT hardcoded
2. **AGENT_CONFIG at module top** — Define before heavy imports for <50ms discovery
3. **Services return 3-tuple** — `(AnnData, Dict, AnalysisStep)` always
4. **Always pass `ir`** — `log_tool_usage(..., ir=ir)` for reproducibility
5. **No `lobster/__init__.py`** — PEP 420 namespace package

## Package Structure

```
lobster/
├── packages/                    # Agent packages (PEP 420)
│   ├── lobster-transcriptomics/ # transcriptomics_expert, annotation_expert, de_analysis_expert
│   ├── lobster-research/        # research_agent, data_expert_agent
│   ├── lobster-visualization/   # visualization_expert
│   ├── lobster-metadata/        # metadata_assistant
│   ├── lobster-structural-viz/  # protein_structure_visualization_expert
│   ├── lobster-genomics/        # genomics_expert
│   ├── lobster-proteomics/      # proteomics_expert
│   └── lobster-ml/              # machine_learning_expert
└── lobster/                     # Core SDK
    ├── agents/supervisor.py     # Supervisor (stays in core)
    ├── agents/graph.py          # LangGraph builder
    ├── core/                    # Infrastructure (registry, data_manager, provenance)
    ├── services/                # Analysis services
    └── tools/                   # Agent tools
```

## Quick Commands

```bash
# Setup (development)
make dev-install              # Full dev setup with editable install
make test                     # Run all tests
make format                   # black + isort

# Setup (end-user testing via uv tool)
uv tool install 'lobster-ai[full,anthropic]'   # Install as users see it
uv tool upgrade lobster-ai                      # Upgrade to latest

# Running
lobster chat                  # Interactive mode
lobster query "your request"  # Single-turn

# Testing
pytest tests/unit/            # Fast unit tests
pytest tests/integration/     # Integration tests
```

## Service Pattern (Essential)

All services return a 3-tuple:

```python
def analyze(self, adata, **params) -> Tuple[AnnData, Dict, AnalysisStep]:
    # Your analysis logic
    stats = {"n_cells": adata.n_obs, "status": "complete"}
    ir = AnalysisStep(
        activity_type="analyze",
        inputs={"n_obs": adata.n_obs},
        outputs=stats,
        params=params
    )
    return processed_adata, stats, ir
```

Tools wrap services:

```python
@tool
def analyze_modality(modality_name: str, **params) -> str:
    result, stats, ir = service.analyze(adata, **params)
    data_manager.log_tool_usage("analyze", params, stats, ir=ir)  # IR mandatory!
    return f"Complete: {stats}"
```

## Agent Registration (Entry Points)

Agents register via `pyproject.toml`:

```toml
[project.entry-points."lobster.agents"]
my_agent = "lobster.agents.my_domain.my_agent:AGENT_CONFIG"
```

AGENT_CONFIG must be defined at module top (before imports):

```python
# lobster/agents/mydomain/my_agent.py
from lobster.config.agent_registry import AgentRegistryConfig

AGENT_CONFIG = AgentRegistryConfig(
    name="my_agent",
    display_name="My Expert Agent",
    description="What this agent does",
    factory_function="lobster.agents.mydomain.my_agent.my_agent",
    handoff_tool_name="handoff_to_my_agent",
    handoff_tool_description="Assign tasks for my domain analysis",
    tier_requirement="free",  # All official agents are free
)

# Heavy imports AFTER config
from lobster.core.data_manager_v2 import DataManagerV2
# ... rest of implementation
```

## Key Files

| File | Purpose |
|------|---------|
| `lobster/agents/graph.py` | LangGraph orchestration |
| `lobster/core/component_registry.py` | Agent discovery |
| `lobster/core/data_manager_v2.py` | Data/workspace management |
| `lobster/core/provenance.py` | W3C-PROV tracking |
| `lobster/cli.py` | CLI implementation |

## Online Documentation

Full documentation at **docs.omics-os.com** (or local `docs-site/`):

- **Getting Started**: `docs/getting-started/`
- **Core SDK**: `docs/core/`
- **Agents**: `docs/agents/`
- **Developer Guide**: `docs/developer/`
- **API Reference**: `docs/api-reference/`

## Common Tasks

### Adding a New Agent

1. Create package: `packages/lobster-mydomain/`
2. Define AGENT_CONFIG at top of agent file
3. Register entry point in `pyproject.toml`
4. Implement agent with tools
5. Add tests in `tests/unit/agents/`

See [references/creating-agents.md](references/creating-agents.md) for full guide.

### Adding a New Service

1. Create service class in appropriate package
2. Implement 3-tuple return pattern
3. Wrap in tool with `log_tool_usage`
4. Add unit tests

See [references/creating-services.md](references/creating-services.md) for full guide.

### Understanding Data Flow

```
User Query → CLI → LobsterClientAdapter → AgentClient
                                              ↓
                            LangGraph (supervisor → agents)
                                              ↓
                               Services → DataManagerV2
                                              ↓
                                    Results + Provenance
```

## Testing

```bash
# Unit tests (fast, no external deps)
pytest tests/unit/ -v

# Integration tests (may need env vars)
pytest tests/integration/ -v

# Specific test
pytest tests/unit/test_my_feature.py -v

# With coverage
pytest --cov=lobster tests/
```

## Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/my-feature`
3. Make changes following patterns above
4. Run tests: `make test`
5. Format code: `make format`
6. Submit PR with clear description

## [Additional Markdown]

### references/architecture.md

# Architecture Reference

This document explains Lobster AI's architecture. For implementation details, read the source code directly.

## High-Level Flow

```
User Query
    ↓
CLI (lobster/cli.py)
    ↓
LobsterClientAdapter
    ↓
AgentClient (local) or CloudLobsterClient (cloud)
    ↓
LangGraph Graph (lobster/agents/graph.py)
    ↓
Supervisor → Specialist Agents
    ↓
Tools → Services → DataManagerV2
    ↓
Results + Provenance (W3C-PROV)
```

## Core Components

### ComponentRegistry (`lobster/core/component_registry.py`)

Single source of truth for agent discovery. Uses Python entry points (PEP 420).

```python
from lobster.core.component_registry import ComponentRegistry

registry = ComponentRegistry()
agents = registry.get_available_agents()
agent_config = registry.get_agent("transcriptomics_expert")
```

**Key methods:**
- `get_available_agents()` — Returns all discovered agents
- `get_agent(name)` — Get specific agent config
- `is_agent_available(name, tier)` — Check if agent is available at tier (all official agents are free)

### DataManagerV2 (`lobster/core/data_manager_v2.py`)

Manages data, workspaces, and modalities.

```python
from pathlib import Path
from lobster.core.data_manager_v2 import DataManagerV2

dm = DataManagerV2(
    workspace_path=Path("./workspace"),  # Required
    default_backend="local",              # "local" or "s3"
    enable_provenance=True,               # Enable W3C-PROV tracking
    auto_scan=True,                       # Auto-scan for modalities
    console=None                          # Optional Rich console
)

# Load data
adata = dm.get_modality("transcriptomics")

# Store processed data
dm.store_modality("transcriptomics_processed", processed_adata)

# Log operations for provenance
dm.log_tool_usage("analyze", params, stats, ir=ir)

# List available modalities
modalities = dm.list_modalities()
```

### Provenance (`lobster/core/provenance.py`)

W3C-PROV compliant tracking for reproducibility.

```python
from lobster.core.provenance import AnalysisStep, ProvenanceTracker

# Create analysis step
ir = AnalysisStep(
    activity_type="differential_expression",
    inputs={"n_samples": 100},
    outputs={"n_degs": 500},
    params={"fdr": 0.05}
)

# Track in provenance
tracker = ProvenanceTracker()
tracker.create_activity("de_analysis", ir)
```

### Graph Builder (`lobster/agents/graph.py`)

Creates the LangGraph workflow.

```python
from lobster.agents.graph import create_bioinformatics_graph

graph = create_bioinformatics_graph(
    agent_configs=registry.get_available_agents(),
    data_manager=dm,
    llm=llm
)
```

## Agent Architecture

### Supervisor (`lobster/agents/supervisor.py`)

Routes user intents to specialist agents. Uses lazy delegation tools.

### Specialist Agents

Each domain has specialist agents in separate packages:

| Package | Agents |
|---------|--------|
| `lobster-transcriptomics` | transcriptomics_expert, annotation_expert, de_analysis_expert |
| `lobster-research` | research_agent, data_expert_agent |
| `lobster-visualization` | visualization_expert_agent |
| `lobster-proteomics` | proteomics_expert [alpha] |
| `lobster-genomics` | genomics_expert [alpha] |
| `lobster-ml` | machine_learning_expert [alpha] |

## Service Architecture

Services are stateless analysis functions returning 3-tuples:

```python
class MyService:
    def analyze(self, adata: AnnData, **params) -> Tuple[AnnData, Dict, AnalysisStep]:
        # Analysis logic
        result = process(adata)
        stats = {"status": "complete", "n_results": len(result)}
        ir = AnalysisStep(...)
        return result, stats, ir
```

Services live in:
- `lobster/services/` — Core services (stay in core)
- `packages/lobster-{domain}/lobster/services/{domain}/` — Domain services

## Data Flow

### Download Flow (9-step orchestrator)

1. URL detection and validation
2. Source identification (GEO, SRA, etc.)
3. Metadata extraction
4. Download planning
5. File download
6. Format detection
7. Loading into AnnData
8. Quality validation
9. Workspace registration

See `lobster/tools/download_orchestrator.py`.

### Analysis Flow

1. User query → Supervisor
2. Supervisor routes to specialist agent
3. Agent selects appropriate tool
4. Tool calls service
5. Service processes data, returns 3-tuple
6. Tool logs operation with provenance
7. Result returned to user

## Modality System

Lobster supports multiple data types (modalities):

- `transcriptomics` — scRNA-seq, bulk RNA-seq
- `proteomics` — DDA/DIA mass spec
- `genomics` — VCF, PLINK, GWAS
- `metabolomics` — (planned)

Each modality has:
- Adapters for format conversion
- Services for domain-specific analysis
- Specialized agents

## For More Details

Read the source code:
- Architecture decisions: `.planning/PROJECT.md`
- Implementation: `lobster/core/`, `lobster/agents/`
- Online docs: docs.omics-os.com/docs/architecture

### references/cli.md

# CLI Reference

Lobster AI command-line interface reference.

## Basic Usage

```bash
# Interactive chat mode
lobster chat

# Single query (non-interactive)
lobster query "Your request here"

# With session continuity
lobster query --session-id "my_project" "First request"
lobster query --session-id latest "Continue the previous work"
```

## Commands

### `lobster chat`

Interactive chat session with the multi-agent system.

```bash
lobster chat [OPTIONS]

Options:
  --workspace, -w PATH    Set workspace directory
  --model, -m MODEL       LLM model to use (default: from config)
  --verbose, -v           Enable verbose output
  --debug                 Enable debug mode
```

**In-chat commands:**
- `/help` — Show available commands
- `/data` — Show loaded data
- `/files` — List workspace files
- `/status` — Show session status
- `/pipeline export` — Export as Jupyter notebook
- `/quit`, `/exit` — End session

### `lobster query`

Single-turn query execution.

```bash
lobster query [OPTIONS] "QUERY"

Options:
  --session-id, -s ID     Session ID for continuity
  --workspace, -w PATH    Workspace directory
  --model, -m MODEL       LLM model
  --output, -o FORMAT     Output format (text, json)
  --verbose, -v           Verbose output
```

### `lobster init`

Initialize a new workspace.

```bash
lobster init [OPTIONS] [PATH]

Options:
  --template TEMPLATE     Workspace template
```

### `lobster config`

Manage configuration.

```bash
lobster config show           # Show current config
lobster config set KEY VALUE  # Set config value
lobster config list-models    # List available models
```

### `lobster agents`

List and manage agents.

```bash
lobster agents list           # List all agents
lobster agents info AGENT     # Show agent details
lobster agents enable AGENT   # Enable agent
lobster agents disable AGENT  # Disable agent
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `LOBSTER_WORKSPACE` | Default workspace path | `./workspace` |
| `LOBSTER_MODEL` | Default LLM model | `gpt-4-turbo` |
| `LOBSTER_PROVIDER` | LLM provider | `openai` |
| `OPENAI_API_KEY` | OpenAI API key | — |
| `ANTHROPIC_API_KEY` | Anthropic API key | — |
| `AWS_PROFILE` | AWS profile for Bedrock | — |

## Configuration File

Located at `~/.lobster/config.yaml` or `./lobster.yaml`:

```yaml
model:
  provider: openai
  name: gpt-4-turbo
  
workspace:
  default_path: ./workspace
  
logging:
  level: INFO
  
agents:
  disabled:
    - premium_agent_name
```

## Session Management

Sessions persist conversation history and workspace state.

```bash
# Start named session
lobster query -s "my_analysis" "Load GEO dataset GSE12345"

# Continue latest session
lobster query -s latest "Run QC on the data"

# List sessions
lobster sessions list

# Resume specific session
lobster sessions resume "my_analysis"
```

## Workspace Structure

```
workspace/
├── data/                     # Loaded data files
│   ├── transcriptomics/
│   └── proteomics/
├── results/                  # Analysis outputs
├── notebooks/                # Exported Jupyter notebooks
├── cache/                    # Downloaded file cache
└── .lobster/
    ├── session.json          # Session state
    └── provenance.json       # W3C-PROV records
```

## Common Workflows

### Data Analysis

```bash
# Load and analyze
lobster query "Load GSE12345 and run QC"

# Multi-step with session
lobster query -s analysis "Load the GSE12345 dataset"
lobster query -s latest "Run quality control"
lobster query -s latest "Cluster the cells"
lobster query -s latest "Export as notebook"
```

### Literature Search

```bash
lobster query "Search PubMed for CRISPR cancer papers from 2024"
```

### Data Export

```bash
# Export current analysis as Jupyter notebook
lobster chat
> /pipeline export

# Or via query
lobster query -s latest "Export the analysis pipeline"
```

## Debugging

```bash
# Verbose mode
lobster query -v "Your request"

# Debug mode (full traces)
lobster --debug query "Your request"

# Check agent routing
lobster query -v "Why did you route to agent X?"
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | General error |
| 2 | Invalid arguments |
| 3 | Configuration error |
| 4 | Network error |
| 5 | Agent error |

## Help

```bash
lobster --help              # General help
lobster chat --help         # Chat command help
lobster query --help        # Query command help
```

For full CLI implementation, see `lobster/cli.py`.

### references/code-layout.md

# Code Layout

Quick reference for finding files in the Lobster AI codebase.

## Top-Level Structure

```
lobster/                          # Repository root
├── lobster/                      # Core SDK (lobster-ai package)
│   ├── agents/                   # Supervisor + graph builder
│   ├── core/                     # Infrastructure
│   ├── services/                 # Core services
│   ├── tools/                    # Agent tools
│   └── cli.py                    # CLI implementation (3,900+ lines)
├── packages/                     # Agent packages (PEP 420)
│   ├── lobster-transcriptomics/
│   ├── lobster-research/
│   ├── lobster-visualization/
│   ├── lobster-metadata/
│   ├── lobster-structural-viz/
│   ├── lobster-genomics/        # [alpha]
│   ├── lobster-proteomics/      # [alpha]
│   └── lobster-ml/              # [alpha]
├── tests/
│   ├── unit/
│   └── integration/
├── .claude/                      # Claude Code integration
│   ├── docs/                     # Internal docs
│   └── skills/                   # Skills for Claude Code
├── wiki/                         # User documentation (58 pages)
└── docs/                         # Developer documentation
```

## Core SDK (`lobster/lobster/`)

### Agents (`lobster/agents/`)

| File | Purpose |
|------|---------|
| `supervisor.py` | Main routing agent |
| `graph.py` | LangGraph builder (`create_bioinformatics_graph`) |
| `state.py` | State definitions |

### Core (`lobster/core/`)

| File | Purpose |
|------|---------|
| `component_registry.py` | Agent discovery via entry points |
| `data_manager_v2.py` | Data/workspace management |
| `provenance.py` | W3C-PROV tracking |
| `protocols.py` | Interface definitions |
| `client.py` | AgentClient, APIAgentClient |
| `config.py` | Configuration management |

### Services (`lobster/services/`)

Core services that stay in the base package:
- Database adapters
- Format parsers
- Shared utilities

### Tools (`lobster/tools/`)

| File | Purpose |
|------|---------|
| `download_orchestrator.py` | 9-step download flow |
| `common_tools.py` | Shared agent tools |
| `data_tools.py` | Data manipulation tools |

## Agent Packages (`packages/`)

Each package follows this structure:

```
lobster-{domain}/
├── pyproject.toml              # Package config + entry points
├── README.md
└── lobster/
    ├── agents/
    │   └── {domain}/
    │       ├── __init__.py
    │       └── {agent_name}.py
    └── services/
        └── {domain}/
            ├── __init__.py
            └── {service_name}.py
```

### Package Contents

| Package | Agents | Services |
|---------|--------|----------|
| `lobster-transcriptomics` | transcriptomics_expert, annotation_expert, de_analysis_expert | 8 services |
| `lobster-research` | research_agent, data_expert_agent | 1 service |
| `lobster-visualization` | visualization_expert | 1 service |
| `lobster-metadata` | metadata_assistant | 8 services |
| `lobster-structural-viz` | protein_structure_visualization_expert | 4 services |
| `lobster-proteomics` [alpha] | proteomics_expert | 11 services |
| `lobster-genomics` [alpha] | genomics_expert | 3 services |
| `lobster-ml` [alpha] | machine_learning_expert | 4 services |

## Tests (`tests/`)

```
tests/
├── unit/
│   ├── agents/               # Agent tests
│   ├── services/             # Service tests
│   ├── core/                 # Core component tests
│   └── tools/                # Tool tests
├── integration/
│   ├── test_workflows.py     # End-to-end workflows
│   └── test_downloads.py     # Download tests
└── conftest.py               # Shared fixtures
```

## Configuration Files

| File | Purpose |
|------|---------|
| `pyproject.toml` | Root package config |
| `.env` | Environment variables |
| `.env.example` | Env var template |
| `CLAUDE.md` | Claude Code system prompt |
| `Makefile` | Dev commands |

## Documentation

| Location | Content |
|----------|---------|
| `wiki/` | User guides (58 pages) |
| `docs/` | Developer docs (17 files) |
| `.claude/docs/` | Internal architecture docs |
| `docs-site/` | Online docs (Next.js) |

## Finding Things

### "Where is agent X?"

```bash
# Find agent file
find packages -name "*agent*.py" | grep -i {name}

# Or check entry points
grep -r "lobster.agents" packages/*/pyproject.toml
```

### "Where is service X?"

```bash
# In packages
find packages -path "*/services/*" -name "*.py"

# In core
find lobster/services -name "*.py"
```

### "What tools does agent X have?"

```bash
# Search for @tool decorators
grep -A5 "@tool" packages/lobster-{domain}/lobster/agents/{domain}/*.py
```

### "How is X configured?"

```bash
# Check AGENT_CONFIG
grep -A20 "AGENT_CONFIG" packages/lobster-{domain}/lobster/agents/{domain}/*.py
```

## Key Files Quick Reference

**Start here when...**

| Task | Read This |
|------|-----------|
| Understanding flow | `lobster/agents/graph.py` |
| Agent discovery | `lobster/core/component_registry.py` |
| Data management | `lobster/core/data_manager_v2.py` |
| Provenance | `lobster/core/provenance.py` |
| CLI commands | `lobster/cli.py` |
| Download logic | `lobster/tools/download_orchestrator.py` |
| Agent example | `packages/lobster-transcriptomics/lobster/agents/transcriptomics/transcriptomics_expert.py` |
| Service example | Any file in `packages/*/lobster/services/*/` |

### references/creating-agents.md

# Creating Agents

This guide explains how to create new agents for Lobster AI.

## Overview

Agents are specialist AI systems that handle specific domains (transcriptomics, proteomics, etc.). Each agent:
- Lives in its own package under `packages/`
- Registers via Python entry points
- Has access to domain-specific tools and services

## Step 1: Create Package Structure

```bash
packages/
└── lobster-mydomain/
    ├── pyproject.toml
    └── lobster/
        └── agents/
            └── mydomain/
                ├── __init__.py
                └── my_agent.py
```

**Note:** No `lobster/__init__.py` — this is a PEP 420 namespace package.

## Step 2: Define AGENT_CONFIG

At the **top** of your agent file (before heavy imports):

```python
# packages/lobster-mydomain/lobster/agents/mydomain/my_agent.py

# CRITICAL: Define config FIRST for fast entry point discovery (<50ms)
from lobster.config.agent_registry import AgentRegistryConfig

AGENT_CONFIG = AgentRegistryConfig(
    name="my_expert_agent",
    display_name="My Expert",
    description="Expert agent for my domain analysis including X, Y, and Z",
    factory_function="lobster.agents.mydomain.my_agent.my_expert_agent",
    handoff_tool_name="handoff_to_my_expert_agent",
    handoff_tool_description="Assign tasks for my domain: analysis type A, capability B",
    tier_requirement="free",  # All official agents are free. Use "premium"/"enterprise" for custom packages.
    # Optional: child_agents=["sub_agent_a", "sub_agent_b"],
)

# Heavy imports AFTER config
from pathlib import Path
from typing import Optional, List
from langchain_core.tools import tool
from lobster.core.data_manager_v2 import DataManagerV2
from lobster.core.provenance import AnalysisStep
```

## Step 3: Implement Agent Factory

The factory function must use the **standardized signature** (v1.0.0+):

```python
# Continuing my_agent.py
from langgraph.graph.state import CompiledGraph
from langgraph.prebuilt import create_react_agent
from lobster.config.llm_factory import create_llm
from lobster.config.settings import get_settings

def my_expert_agent(
    data_manager: DataManagerV2,
    callback_handler=None,
    agent_name: str = "my_expert_agent",
    delegation_tools: Optional[List] = None,  # NOT handoff_tools!
    workspace_path: Optional[Path] = None,
    **kwargs
) -> CompiledGraph:
    """Factory function for My Expert agent.

    Args:
        data_manager: DataManagerV2 for data operations
        callback_handler: Optional callback for streaming
        agent_name: Instance name for logging
        delegation_tools: Tools for delegating to child agents
        workspace_path: Optional workspace path override
    """
    # 1. Create LLM
    settings = get_settings()
    model_params = settings.get_agent_llm_params(agent_name)
    llm = create_llm(agent_name, model_params, workspace_path=workspace_path)

    if callback_handler and hasattr(llm, "with_config"):
        callbacks = callback_handler if isinstance(callback_handler, list) else [callback_handler]
        llm = llm.with_config(callbacks=callbacks)

    # 2. Define tools
    @tool
    def analyze_my_data(modality_name: str, param1: str, param2: int = 10) -> str:
        """Analyze data with my method.

        Args:
            modality_name: Name of the modality to analyze
            param1: Description of param1
            param2: Description of param2
        """
        # Import service inside tool (lazy loading)
        from lobster_mydomain.services.mydomain.my_service import MyService
        service = MyService()

        adata = data_manager.get_modality(modality_name)
        result, stats, ir = service.analyze(adata, param1=param1, param2=param2)

        data_manager.store_modality(f"{modality_name}_analyzed", result)
        data_manager.log_tool_usage(
            "analyze_my_data",
            {"modality_name": modality_name, "param1": param1, "param2": param2},
            stats,
            ir=ir  # CRITICAL: Always pass ir for provenance
        )

        return f"Analysis complete: {stats}"

    # 3. Collect tools
    tools = [analyze_my_data]

    # 4. CRITICAL: Add delegation tools for child agents
    if delegation_tools:
        tools = tools + delegation_tools

    # 5. Create system prompt
    system_prompt = """You are a My Domain expert agent.

Your capabilities:
- Analyze data using specialized methods
- Provide domain-specific insights

Always use the available tools for analysis."""

    # 6. Return compiled agent
    return create_react_agent(
        model=llm,
        tools=tools,
        prompt=system_prompt,
        name=agent_name,
    )
```

## Step 4: Register Entry Point

In `packages/lobster-mydomain/pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "lobster-mydomain"
version = "1.0.0"
description = "My Domain agent for Lobster AI"
requires-python = ">=3.12"
dependencies = [
    "lobster-ai~=1.0.0",  # Use ~= for compatible release
]

[project.entry-points."lobster.agents"]
my_expert_agent = "lobster.agents.mydomain.my_agent:AGENT_CONFIG"

# CRITICAL: Enable PEP 420 namespace merging
[tool.setuptools]
packages.find = {where = ["."], include = ["lobster*"], namespaces = true}
```

## Step 5: Add Contract Tests

Use `AgentContractTestMixin` to validate your agent follows the plugin contract:

```python
# tests/test_contract.py
from lobster.testing import AgentContractTestMixin


class TestMyExpertAgent(AgentContractTestMixin):
    """Validate my_expert_agent follows the plugin contract."""

    # Required: module containing AGENT_CONFIG
    agent_module = "lobster.agents.mydomain.my_agent"

    # Required: factory function name
    factory_name = "my_expert_agent"

    # Optional: verify specific tier
    # expected_tier = "free"
```

The mixin automatically tests:
- Factory has standard params: `data_manager`, `callback_handler`, `agent_name`, `delegation_tools`, `workspace_path`
- Factory doesn't use deprecated `handoff_tools` param
- `AGENT_CONFIG` exists and has required fields
- Tier requirement is valid

Run tests:

```bash
pytest tests/test_contract.py -v

# Expected output:
# test_contract.py::TestMyExpertAgent::test_factory_has_standard_params PASSED
# test_contract.py::TestMyExpertAgent::test_no_deprecated_handoff_tools PASSED
# test_contract.py::TestMyExpertAgent::test_agent_config_exists PASSED
# ...
```

## Step 6: Install and Test

```bash
# Install in dev mode
cd packages/lobster-mydomain
pip install -e .

# Verify registration
python -c "from lobster.core.component_registry import ComponentRegistry; print(ComponentRegistry().get_available_agents())"

# Run tests
pytest tests/unit/agents/test_my_agent.py -v
```

## Custom Enterprise Agents

All official Lobster agents are free and open source. For custom enterprise packages that need access control, set `tier_requirement="premium"` or `"enterprise"` in AGENT_CONFIG:

```python
from lobster.config.agent_registry import AgentRegistryConfig

AGENT_CONFIG = AgentRegistryConfig(
    name="my_enterprise_agent",
    display_name="My Enterprise Agent",
    description="Custom enterprise agent with advanced capabilities",
    factory_function="lobster.agents.mydomain.my_enterprise_agent.my_enterprise_agent",
    handoff_tool_name="handoff_to_my_enterprise_agent",
    handoff_tool_description="Assign enterprise analysis tasks",
    tier_requirement="premium",  # Requires license (for custom packages)
)
```

Custom enterprise agents are gated by ComponentRegistry license checks at runtime.

## Best Practices

1. **Config first** — AGENT_CONFIG before imports
2. **Lazy imports** — Import services inside tools, not at module level
3. **Always pass ir** — For provenance tracking
4. **Clear descriptions** — Tool docstrings are shown to LLM
5. **Test thoroughly** — Unit tests for config, creation, and tools

## Common Patterns

### Multi-tool agents

```python
agent_tools = [
    analyze_data,
    visualize_results,
    export_report,
]
```

### Conditional tools

```python
if data_manager.has_modality("proteomics"):
    agent_tools.append(analyze_proteomics)
```

### Shared tools from core

```python
from lobster.tools import common_tools
agent_tools.extend(common_tools.get_data_tools(data_manager))
```

## Documentation

After creating your agent:
1. Add documentation in `docs-site/content/docs/agents/`
2. Follow the existing agent page patterns
3. Include capabilities, use cases, and examples

See docs.omics-os.com/docs/developer/creating-agents for full reference.

### references/creating-services.md

# Creating Services

Services are stateless analysis functions that perform the actual work in Lobster AI.

## Core Pattern: 3-Tuple Return

**CRITICAL**: All services MUST return a 3-tuple:

```python
def analyze(self, adata: AnnData, **params) -> Tuple[AnnData, Dict, AnalysisStep]:
    """
    Returns:
        - AnnData: Processed data (or None if no data output)
        - Dict: Statistics and results summary
        - AnalysisStep: Provenance record (IR - Information Record)
    """
    pass
```

## Basic Service Structure

```python
# packages/lobster-mydomain/lobster/services/mydomain/my_service.py

from typing import Tuple, Dict, Optional
import anndata as ad
from lobster.core.provenance import AnalysisStep

class MyService:
    """Service for my domain analysis."""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    def analyze(
        self,
        adata: ad.AnnData,
        param1: str,
        param2: int = 10,
        **kwargs
    ) -> Tuple[ad.AnnData, Dict, AnalysisStep]:
        """Perform analysis.
        
        Args:
            adata: Input AnnData object
            param1: First parameter
            param2: Second parameter (default: 10)
            
        Returns:
            Tuple of (processed_data, stats, provenance_record)
        """
        # Validate input
        if adata is None:
            raise ValueError("Input data required")
        
        # Perform analysis
        result = self._do_analysis(adata, param1, param2)
        
        # Compute statistics
        stats = {
            "n_cells": result.n_obs,
            "n_genes": result.n_vars,
            "param1": param1,
            "param2": param2,
            "status": "complete"
        }
        
        # Create provenance record
        ir = AnalysisStep(
            activity_type="my_analysis",
            inputs={
                "n_obs": adata.n_obs,
                "n_vars": adata.n_vars
            },
            outputs=stats,
            params={"param1": param1, "param2": param2}
        )
        
        return result, stats, ir
    
    def _do_analysis(self, adata, param1, param2):
        """Internal analysis logic."""
        # Your analysis code here
        import scanpy as sc
        
        processed = adata.copy()
        # ... processing steps
        
        return processed
```

## Service Location

Services go in the appropriate package:

```
packages/lobster-mydomain/
└── lobster/
    └── services/
        └── mydomain/
            ├── __init__.py
            └── my_service.py
```

Or in core for shared services:

```
lobster/
└── services/
    ├── __init__.py
    └── my_core_service.py
```

## Wrapping Services in Tools

Tools wrap services for agent use. Define tools inside the agent factory function where `data_manager` is available:

```python
from langchain_core.tools import tool

# Inside your agent factory function:
def my_expert_agent(data_manager, callback_handler=None, ...):

    @tool
    def analyze_my_data(
        modality_name: str,
        param1: str,
        param2: int = 10
    ) -> str:
        """Analyze data using my method.

        Args:
            modality_name: Name of the modality to analyze
            param1: Description shown to LLM
            param2: Another parameter
        """
        # Import service lazily (keeps agent startup fast)
        from lobster_mydomain.services.mydomain.my_service import MyService
        # Note: Replace 'mydomain' with actual domain (transcriptomics, proteomics, etc.)

        # Get data from data manager
        adata = data_manager.get_modality(modality_name)

        # Call service (returns 3-tuple)
        service = MyService()
        result, stats, ir = service.analyze(adata, param1=param1, param2=param2)

        # Store processed data with descriptive name
        data_manager.store_modality(f"{modality_name}_analyzed", result)

        # Log for provenance - CRITICAL: always pass ir!
        data_manager.log_tool_usage(
            "analyze_my_data",
            {"modality_name": modality_name, "param1": param1, "param2": param2},
            stats,
            ir=ir  # Never skip this! Enables notebook export.
        )

        return f"Analysis complete: {stats['n_cells']} cells processed"
```

## Testing Services

```python
# tests/unit/services/test_my_service.py

import pytest
import anndata as ad
import numpy as np

from lobster_mydomain.services.mydomain.my_service import MyService


@pytest.fixture
def sample_adata():
    """Create sample AnnData for testing."""
    return ad.AnnData(
        X=np.random.rand(100, 50),
        obs={"cell_type": ["A"] * 50 + ["B"] * 50},
        var={"gene_name": [f"gene_{i}" for i in range(50)]}
    )


def test_analyze_returns_tuple(sample_adata):
    """Test that analyze returns proper 3-tuple."""
    service = MyService()
    result = service.analyze(sample_adata, param1="test")
    
    assert len(result) == 3
    assert isinstance(result[0], ad.AnnData)
    assert isinstance(result[1], dict)
    assert hasattr(result[2], "activity_type")


def test_analyze_stats(sample_adata):
    """Test returned statistics."""
    service = MyService()
    _, stats, _ = service.analyze(sample_adata, param1="test")
    
    assert "n_cells" in stats
    assert "status" in stats
    assert stats["status"] == "complete"


def test_analyze_provenance(sample_adata):
    """Test provenance record."""
    service = MyService()
    _, _, ir = service.analyze(sample_adata, param1="test", param2=20)
    
    assert ir.activity_type == "my_analysis"
    assert ir.params["param1"] == "test"
    assert ir.params["param2"] == 20


def test_analyze_with_none_raises():
    """Test that None input raises error."""
    service = MyService()
    
    with pytest.raises(ValueError, match="Input data required"):
        service.analyze(None, param1="test")
```

## Common Patterns

### Optional Output Data

When service doesn't modify data:

```python
def extract_stats(self, adata) -> Tuple[None, Dict, AnalysisStep]:
    stats = {"mean_expression": float(adata.X.mean())}
    ir = AnalysisStep(...)
    return None, stats, ir  # No data output
```

### Multiple Analysis Steps

```python
def full_pipeline(self, adata, **params):
    # Step 1
    adata, stats1, ir1 = self.normalize(adata)
    
    # Step 2
    adata, stats2, ir2 = self.cluster(adata)
    
    # Combine stats
    combined_stats = {**stats1, **stats2}
    combined_ir = AnalysisStep(
        activity_type="full_pipeline",
        inputs=ir1.inputs,
        outputs=combined_stats,
        params=params,
        sub_steps=[ir1, ir2]
    )
    
    return adata, combined_stats, combined_ir
```

### Configurable Services

```python
class ConfigurableService:
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.default_method = self.config.get("method", "default")
    
    def analyze(self, adata, method: str = None, **params):
        method = method or self.default_method
        # ...
```

## Best Practices

1. **Always return 3-tuple** — Even if data unchanged
2. **Include status in stats** — `"status": "complete"` or `"status": "error"`
3. **Meaningful provenance** — IR should be human-readable
4. **Validate inputs** — Raise clear errors early
5. **Lazy imports** — Import heavy dependencies inside methods
6. **Copy before modifying** — `adata = adata.copy()` to avoid side effects

## Documentation

After creating your service:
1. Add docstrings with Args/Returns
2. Update `docs-site/content/docs/api-reference/services.mdx`
3. Include usage examples

See docs.omics-os.com/docs/developer/creating-services for full reference.

### references/testing.md

# Testing Guide

How to test Lobster AI components effectively.

## Quick Commands

```bash
# Run all tests
make test

# Unit tests only (fast)
pytest tests/unit/ -v

# Integration tests
pytest tests/integration/ -v

# Specific test file
pytest tests/unit/test_my_feature.py -v

# Specific test function
pytest tests/unit/test_my_feature.py::test_specific_function -v

# With coverage
pytest --cov=lobster tests/

# Parallel execution
pytest -n auto tests/
```

## Test Structure

```
tests/
├── unit/                     # Fast, isolated tests
│   ├── agents/
│   ├── services/
│   ├── core/
│   └── tools/
├── integration/              # Tests with external deps
│   ├── test_workflows.py
│   └── test_downloads.py
├── conftest.py               # Shared fixtures
└── fixtures/                 # Test data
```

## Fixtures (`conftest.py`)

```python
import pytest
import anndata as ad
import numpy as np

@pytest.fixture
def sample_adata():
    """Standard AnnData for testing."""
    return ad.AnnData(
        X=np.random.rand(100, 50),
        obs={"cell_type": ["A"] * 50 + ["B"] * 50},
        var={"gene_name": [f"gene_{i}" for i in range(50)]}
    )

@pytest.fixture
def mock_data_manager(sample_adata):
    """Mock DataManagerV2 with v1.0.0 methods."""
    from unittest.mock import MagicMock
    dm = MagicMock()
    dm.get_modality.return_value = sample_adata
    dm.list_modalities.return_value = ["test_modality"]
    dm.store_modality.return_value = None
    dm.log_tool_usage.return_value = None
    return dm

@pytest.fixture
def mock_llm():
    """Mock LLM for agent tests."""
    from unittest.mock import MagicMock
    llm = MagicMock()
    llm.invoke.return_value = "Test response"
    return llm
```

## Testing Services

```python
# tests/unit/services/test_my_service.py

import pytest
from lobster_mydomain.services.mydomain.my_service import MyService


class TestMyService:
    """Tests for MyService."""
    
    def test_returns_3_tuple(self, sample_adata):
        """Service must return (AnnData, dict, AnalysisStep)."""
        service = MyService()
        result = service.analyze(sample_adata, param="test")
        
        assert len(result) == 3
        adata, stats, ir = result
        
        assert isinstance(adata, ad.AnnData) or adata is None
        assert isinstance(stats, dict)
        assert hasattr(ir, "activity_type")
    
    def test_stats_contain_required_fields(self, sample_adata):
        """Stats must include status."""
        service = MyService()
        _, stats, _ = service.analyze(sample_adata, param="test")
        
        assert "status" in stats
    
    def test_provenance_captures_params(self, sample_adata):
        """IR must capture all parameters."""
        service = MyService()
        _, _, ir = service.analyze(sample_adata, param="test", extra=42)
        
        assert ir.params["param"] == "test"
        assert ir.params["extra"] == 42
    
    def test_handles_empty_data(self):
        """Service handles edge cases gracefully."""
        service = MyService()
        empty_adata = ad.AnnData(X=np.array([]).reshape(0, 10))
        
        result = service.analyze(empty_adata, param="test")
        assert result[1]["status"] in ("complete", "warning")
```

## Testing Agents

Use the **AgentContractTestMixin** for standard contract validation:

```python
# tests/test_contract.py
from lobster.testing import AgentContractTestMixin


class TestMyExpertAgent(AgentContractTestMixin):
    """Contract tests for my_expert_agent."""

    agent_module = "lobster.agents.mydomain.my_agent"
    factory_name = "my_expert_agent"  # Must match factory function name
```

For custom agent tests:

```python
# tests/unit/agents/test_my_agent.py

import pytest
from unittest.mock import MagicMock, patch


class TestMyAgent:
    """Additional tests for my_expert_agent."""

    def test_agent_config_exists(self):
        """AGENT_CONFIG must be AgentRegistryConfig."""
        from lobster.agents.mydomain.my_agent import AGENT_CONFIG
        from lobster.config.agent_registry import AgentRegistryConfig

        assert isinstance(AGENT_CONFIG, AgentRegistryConfig)
        assert AGENT_CONFIG.name == "my_expert_agent"
        assert AGENT_CONFIG.tier_requirement in ("free", "premium", "enterprise")

    def test_agent_config_loads_fast(self):
        """Config must load in <50ms (entry point discovery)."""
        import time
        start = time.time()

        from lobster.agents.mydomain.my_agent import AGENT_CONFIG

        elapsed = time.time() - start
        assert elapsed < 0.05, f"Config load took {elapsed}s, must be <50ms"

    def test_factory_signature(self):
        """Factory must have standard signature."""
        import inspect
        from lobster.agents.mydomain.my_agent import my_expert_agent

        sig = inspect.signature(my_expert_agent)
        params = list(sig.parameters.keys())

        assert "data_manager" in params
        assert "delegation_tools" in params  # NOT handoff_tools
        assert "workspace_path" in params
        assert "handoff_tools" not in params  # Deprecated
```

## Testing Core Components

```python
# tests/unit/core/test_component_registry.py

import pytest


class TestComponentRegistry:
    """Tests for ComponentRegistry."""
    
    def test_discovers_agents(self):
        """Registry discovers installed agents."""
        from lobster.core.component_registry import ComponentRegistry
        
        registry = ComponentRegistry()
        agents = registry.get_available_agents()
        
        assert len(agents) > 0
        assert "supervisor" in [a["name"] for a in agents]
    
    def test_get_agent_returns_config(self):
        """get_agent returns valid config."""
        from lobster.core.component_registry import ComponentRegistry
        
        registry = ComponentRegistry()
        config = registry.get_agent("supervisor")
        
        assert config is not None
        assert "name" in config
        assert "description" in config
```

## Mocking External Dependencies

```python
# Mocking LLM calls
@patch("langchain_core.language_models.BaseLLM.invoke")
def test_with_mocked_llm(mock_invoke, sample_adata):
    mock_invoke.return_value = "Mocked response"
    # Your test code

# Mocking data loading
@patch.object(DataManagerV2, "get_current_modality_data")
def test_with_mocked_data(mock_get_data, sample_adata):
    mock_get_data.return_value = sample_adata
    # Your test code

# Mocking external APIs
@patch("requests.get")
def test_with_mocked_api(mock_get):
    mock_get.return_value.json.return_value = {"data": "test"}
    # Your test code
```

## Integration Tests

```python
# tests/integration/test_workflow.py

import pytest

@pytest.mark.integration
@pytest.mark.slow
def test_full_analysis_workflow(tmp_path):
    """Test complete analysis from data load to results."""
    from lobster.core.client import AgentClient
    
    client = AgentClient(workspace_dir=str(tmp_path))
    
    # Load data
    result = client.query("Load test_data.h5ad")
    assert "loaded" in result.lower()
    
    # Run analysis
    result = client.query("Run QC and clustering")
    assert "complete" in result.lower()
    
    # Check outputs
    assert (tmp_path / "results").exists()
```

## Test Markers

```python
# In pytest.ini or pyproject.toml
[tool.pytest.ini_options]
markers = [
    "slow: marks tests as slow",
    "integration: integration tests",
    "requires_network: needs internet",
    "premium: tests premium features",
]

# Usage
@pytest.mark.slow
def test_slow_operation():
    pass

@pytest.mark.skip(reason="Not implemented yet")
def test_future_feature():
    pass
```

## CI/CD Considerations

```bash
# Fast CI (unit only)
pytest tests/unit/ -v --timeout=60

# Full CI (all tests)
pytest tests/ -v --timeout=300 --ignore=tests/integration/slow/

# Coverage report
pytest --cov=lobster --cov-report=xml tests/
```

## Best Practices

1. **Test the 3-tuple** — Every service test should verify the return format
2. **Test AGENT_CONFIG early** — Ensure fast loading for entry point discovery
3. **Mock external deps** — Never make real API calls in unit tests
4. **Use fixtures** — Avoid duplicating test data
5. **Test edge cases** — Empty data, None inputs, invalid params
6. **Mark slow tests** — So CI can skip when appropriate


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cewinharhar",
  "slug": "lobster-bio-dev",
  "displayName": "LobsterBio - Dev",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770985966234,
    "commit": "https://github.com/openclaw/skills/commit/db8e8065665732b52f705cfafb4e15e609042167"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770860265364,
      "commit": "https://github.com/openclaw/skills/commit/6043fd23f1821852d93a2016e713348a3549152c"
    }
  ]
}
```

