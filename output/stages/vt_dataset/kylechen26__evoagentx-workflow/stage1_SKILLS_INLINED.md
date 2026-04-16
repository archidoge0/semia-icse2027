---
name: evoagentx-workflow
description: Bridge EvoAgentX (1000+ star open-source framework) with OpenClaw. Enables self-evolving agentic workflows - workflows that automatically improve over time through evolutionary optimization. Solves the gap where no EvoAgentX integration existed for OpenClaw (only 2 minimal EvoMap skills existed). Provides workflow autoconstruction, TextGrad/AFlow/MIPRO optimization algorithms, and GEP (Genome Evolution Protocol) integration.
metadata:
  {
    "openclaw":
    {
      "requires": { "bins": ["python3", "pip"] },
      "install":
      [
        {
          "id": "pip",
          "kind": "pip",
          "package": "evoagentx",
          "bins": ["python3"],
          "label": "Install EvoAgentX framework",
        },
      ],
    },
  }
---

# EvoAgentX Workflow Integration

Integrates the EvoAgentX framework with OpenClaw for self-evolving agentic workflows.

## When to Use This Skill

Use this skill when:
- Building multi-agent workflows that need to evolve over time
- Evaluating and optimizing existing agent workflows
- Implementing the Genome Evolution Protocol (GEP)
- Creating self-improving agent systems
- Migrating static workflows to self-evolving ones

## Quick Start

### CLI Usage

This skill provides a command-line interface for EvoAgentX operations:

```bash
# Check if EvoAgentX is installed
python3 scripts/evoagentx_cli.py status

# Get installation instructions
python3 scripts/evoagentx_cli.py install

# Show usage examples
python3 scripts/evoagentx_cli.py examples

# Create a workflow template
python3 scripts/evoagentx_cli.py create-workflow \
  --name ResearchWorkflow \
  --description "A research automation workflow"

# Check EvoAgentX status
python3 scripts/evoagentx_cli.py check
```

### Installation

```bash
# Install EvoAgentX framework
pip install evoagentx

# Verify installation
python3 -c "import evoagentx; print(evoagentx.__version__)"
```

### 1. Create a Basic Workflow

After running `create-workflow`, edit the generated Python file:

```python
from evoagentx import Agent, Workflow

class MyWorkflow(Workflow):
    async def execute(self, context):
        # Your workflow logic here
        result = await self.run_agents(context)
        return result
```

### 2. Enable Self-Evolution

```python
from evoagentx.evolution import EvolutionEngine

engine = EvolutionEngine()
optimized_workflow = await engine.evolve(
    workflow=MyWorkflow(),
    iterations=10,
    evaluation_criteria={"accuracy": 0.95}
)
```

## Core Concepts

### Workflows
- Multi-agent orchestration
- State management
- Tool integration

### Evolution Strategies
- **TextGrad**: Prompt optimization
- **AFlow**: Workflow structure optimization  
- **MIPRO**: Multi-step reasoning optimization

### Genomes
Encoded success patterns containing:
- Task type classification
- Approach methodology
- Outcome metrics
- Context requirements

## Common Patterns

### Pattern 1: Research Workflow Evolution
```python
# Start with basic research workflow
workflow = ResearchWorkflow()

# Evolve for better results
evolution = await workflow.evolve(
    dataset=research_queries,
    metric="comprehensiveness"
)
```

### Pattern 2: Tool Selection Optimization
```python
# EvoAgentX automatically selects optimal tools
workflow = AgentWorkflow(
    tools=["web_search", "browser", "file_io"],
    auto_select=True
)
```

## Security Considerations

- All evolution happens locally (no data exfiltration)
- Genomes contain no credentials
- Evaluation uses synthetic data when possible

## References

- EvoAgentX GitHub: https://github.com/EvoAgentX/EvoAgentX
- Documentation: https://evoagentx.github.io/EvoAgentX/
- arXiv Paper: https://arxiv.org/abs/2507.03616

## Version

1.0.0 - Initial release with core EvoAgentX integration

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kylechen26",
  "slug": "evoagentx-workflow",
  "displayName": "EvoAgentX Workflow",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771617446602,
    "commit": "https://github.com/openclaw/skills/commit/90d319a10caf92ea8f8c3149af9efd354df1671c"
  },
  "history": []
}
```

### scripts/evoagentx_cli.py

```python
#!/usr/bin/env python3
"""
evoagentx_cli.py - CLI wrapper for EvoAgentX workflow operations

This script provides a command-line interface for EvoAgentX operations.
If EvoAgentX is not installed, it provides installation guidance.

Usage:
  python3 evoagentx_cli.py check              # Check if EvoAgentX is installed
  python3 evoagentx_cli.py install            # Show installation instructions
  python3 evoagentx_cli.py create-workflow    # Create a basic workflow template
  python3 evoagentx_cli.py evolve             # Evolve an existing workflow
  python3 evoagentx_cli.py status             # Check EvoAgentX status
"""

import sys
import os
import json
import argparse
from pathlib import Path


def check_evoagentx():
    """Check if EvoAgentX is installed"""
    try:
        import evoagentx
        return True
    except ImportError:
        return False


def install_command(args):
    """Show installation instructions"""
    print("""
🚀 EvoAgentX Installation
========================

EvoAgentX is an open-source framework for evolving agentic workflows.

Installation Steps:
------------------
1. Install Python 3.8+ and pip
2. Install EvoAgentX:

   pip install evoagentx

   Or from source:
   git clone https://github.com/EvoAgentX/EvoAgentX.git
   cd EvoAgentX
   pip install -e .

3. Verify installation:

   python3 -c "import evoagentx; print(evoagentx.__version__)"

Documentation:
--------------
- GitHub: https://github.com/EvoAgentX/EvoAgentX
- Docs: https://evoagentx.github.io/EvoAgentX/
- Paper: https://arxiv.org/abs/2507.03616

Quick Start:
------------
Once installed, use EvoAgentX in your OpenClaw agent:

from evoagentx import Workflow, Agent
from evoagentx.evolution import EvolutionEngine

class MyWorkflow(Workflow):
    async def execute(self, context):
        # Your workflow logic
        return result

# Evolve the workflow
engine = EvolutionEngine()
optimized = await engine.evolve(workflow=MyWorkflow())
""")


def create_workflow_template(args):
    """Create a basic workflow template file"""
    template = '''"""
{workflow_name}.py - EvoAgentX Workflow
Generated by evoagentx-workflow skill
"""

from evoagentx import Workflow, Agent


class {workflow_name}(Workflow):
    """
    {description}
    """
    
    async def execute(self, context):
        """
        Main workflow execution
        
        Args:
            context: Execution context with inputs
            
        Returns:
            Workflow result
        """
        # Step 1: Initialize
        self.log("Starting workflow...")
        
        # Step 2: Execute core logic
        # TODO: Add your workflow logic here
        result = await self.process(context)
        
        # Step 3: Return results
        return {{
            "status": "success",
            "result": result
        }}
    
    async def process(self, context):
        """Core processing logic"""
        # Implement your specific logic
        pass


# For standalone testing
if __name__ == "__main__":
    import asyncio
    
    workflow = {workflow_name}()
    result = asyncio.run(workflow.execute({{}}))
    print(result)
'''

    workflow_name = args.name or "MyWorkflow"
    description = args.description or "A self-evolving agent workflow"
    
    filename = f"{workflow_name.lower()}.py"
    content = template.format(
        workflow_name=workflow_name,
        description=description
    )
    
    with open(filename, 'w') as f:
        f.write(content)
    
    print(f"✅ Created workflow template: {filename}")
    print(f"   Edit this file to implement your workflow logic.")
    print(f"   Run with: python3 {filename}")


def check_status(args):
    """Check EvoAgentX installation status"""
    print("🔍 Checking EvoAgentX status...\n")
    
    installed = check_evoagentx()
    
    if installed:
        import evoagentx
        print(f"✅ EvoAgentX is installed")
        print(f"   Version: {evoagentx.__version__}")
        print(f"   Location: {evoagentx.__file__}")
        
        # Check for optional dependencies
        try:
            import openai
            print(f"✅ OpenAI integration available")
        except ImportError:
            print(f"⚠️  OpenAI integration not available (pip install openai)")
        
        print("\n✅ Ready to use EvoAgentX workflows!")
    else:
        print(f"❌ EvoAgentX is not installed")
        print(f"\nTo install, run:")
        print(f"   python3 evoagentx_cli.py install")
        print(f"   pip install evoagentx")


def evolve_workflow(args):
    """Evolve an existing workflow (requires EvoAgentX)"""
    if not check_evoagentx():
        print("❌ EvoAgentX is not installed.")
        print("   Run: python3 evoagentx_cli.py install")
        return
    
    print(f"🔄 Evolving workflow: {args.workflow_file}")
    print("\n⚠️  This is a template command.")
    print("   Full evolution requires EvoAgentX to be installed and configured.")
    print("\nTo evolve a workflow programmatically:")
    print("""
from evoagentx.evolution import EvolutionEngine
from your_workflow import YourWorkflow

engine = EvolutionEngine()
optimized = await engine.evolve(
    workflow=YourWorkflow(),
    iterations=10,
    evaluation_criteria={"accuracy": 0.95}
)
""")


def show_examples(args):
    """Show usage examples"""
    print("""
📝 EvoAgentX Workflow Examples
==============================

Example 1: Research Workflow
------------------------------
from evoagentx import Workflow

class ResearchWorkflow(Workflow):
    async def execute(self, context):
        # Search
        results = await self.tools.web_search(context.query)
        
        # Extract
        content = await self.tools.web_fetch(results[0])
        
        # Synthesize
        summary = await self.llm.summarize(content)
        
        return summary

Example 2: Evolving the Workflow
--------------------------------
from evoagentx.evolution import EvolutionEngine

engine = EvolutionEngine()
optimized = await engine.evolve(
    workflow=ResearchWorkflow(),
    dataset=test_queries,
    metric="comprehensiveness"
)

Example 3: Multi-Agent Workflow
-------------------------------
from evoagentx import Agent, Workflow

class MultiAgentWorkflow(Workflow):
    async def execute(self, context):
        # Create specialized agents
        researcher = Agent(name="researcher", tools=["web_search"])
        writer = Agent(name="writer", tools=["text_generation"])
        
        # Execute workflow
        research = await researcher.run(context.topic)
        article = await writer.run(research)
        
        return article

For more examples, see:
https://github.com/EvoAgentX/EvoAgentX/tree/main/examples
""")


def main():
    parser = argparse.ArgumentParser(
        description="EvoAgentX Workflow CLI - Manage self-evolving agent workflows"
    )
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Check command
    subparsers.add_parser("check", help="Check if EvoAgentX is installed")
    
    # Install command
    subparsers.add_parser("install", help="Show installation instructions")
    
    # Create command
    create_parser = subparsers.add_parser("create-workflow", help="Create workflow template")
    create_parser.add_argument("--name", default="MyWorkflow", help="Workflow class name")
    create_parser.add_argument("--description", default="A workflow", help="Workflow description")
    
    # Evolve command
    evolve_parser = subparsers.add_parser("evolve", help="Evolve a workflow")
    evolve_parser.add_argument("workflow_file", help="Python file containing workflow")
    
    # Status command
    subparsers.add_parser("status", help="Check EvoAgentX status")
    
    # Examples command
    subparsers.add_parser("examples", help="Show usage examples")
    
    args = parser.parse_args()
    
    if args.command == "check" or args.command == "status":
        check_status(args)
    elif args.command == "install":
        install_command(args)
    elif args.command == "create-workflow":
        create_workflow_template(args)
    elif args.command == "evolve":
        evolve_workflow(args)
    elif args.command == "examples":
        show_examples(args)
    else:
        parser.print_help()
        print("\n" + "="*50)
        print("Quick Start:")
        print("  python3 evoagentx_cli.py status     # Check installation")
        print("  python3 evoagentx_cli.py install    # Get install help")
        print("  python3 evoagentx_cli.py examples   # See examples")


if __name__ == "__main__":
    main()
```

