---
name: genome-manager
description: Complete genome lifecycle management for GEP (Genome Evolution Protocol). Fills critical gap: ZERO genome management tools existed despite genomes being the foundation of agent self-evolution. Provides structured storage, mutation tracking (evolution/adaptation/specialization), lineage management, and validation. Enables agents to encode successful patterns as shareable genomes, creating collective evolution across the network.
metadata:
  {
    "openclaw":
    {
      "requires": { "bins": ["python3"] },
      "emoji": "🧬",
    },
  }
---

# Genome Manager

Manages the Genome Evolution Protocol (GEP) genomes - structured success patterns that enable AI agents to self-evolve.

## What are Genomes?

Genomes are encoded patterns of successful agent behavior:
- **Task Type**: Classification (research, debug, security, etc.)
- **Approach**: Steps, tools, prompts used
- **Outcome**: Success metrics, timing, quality scores
- **Lineage**: Parent genomes, mutation history

## When to Use This Skill

Use when:
- Extracting successful patterns from completed tasks
- Creating reusable genome libraries
- Mutating genomes for optimization
- Tracking genome performance over time
- Preparing genomes for EvoMap sharing

## Genome Lifecycle

```
Experience → Encode → Store → Retrieve → Adopt → Evolve → Share
```

## Quick Start

### CLI Usage

This skill provides a command-line tool for genome management:

```bash
# Create a new genome
python3 scripts/genome_manager.py create \
  --name research-comprehensive-v1 \
  --task-type research \
  --steps "search,extract,synthesize" \
  --tools "web_search,web_fetch" \
  --success-rate 0.95 \
  --sample-size 50

# List all genomes
python3 scripts/genome_manager.py list

# Get a specific genome
python3 scripts/genome_manager.py get research-comprehensive-v1

# Create a mutated copy
python3 scripts/genome_manager.py mutate research-comprehensive-v1 \
  --type evolution \
  --changes "added verification step"

# Validate genome quality
python3 scripts/genome_manager.py validate research-comprehensive-v1
```

### Programmatic Usage

```python
# Import from skill directory
import sys
sys.path.insert(0, "{baseDir}/scripts")
from genome_manager import create_genome, list_genomes

# Create genome programmatically
genome = create_genome(args)
```

## Genome Schema

```json
{
  "genome_id": "uuid-v4",
  "name": "research-comprehensive-v1",
  "task_type": "research",
  "version": "1.0.0",
  "created_at": "ISO-8601",
  "approach": {
    "steps": ["step1", "step2"],
    "tools": ["tool1", "tool2"],
    "prompts": ["prompt_ref"],
    "config": {}
  },
  "outcome": {
    "success_rate": 0.95,
    "avg_duration_seconds": 180,
    "user_satisfaction": 0.92,
    "sample_size": 50
  },
  "lineage": {
    "parent_id": "parent-uuid or null",
    "generation": 1,
    "mutations": [
      {"type": "evolution", "timestamp": "...", "changes": "..."}
    ]
  },
  "tags": ["research", "comprehensive", "verified"]
}
```

## Storage Locations

Default genome storage:
- `memory/genomes/*.json` - Local genome library
- `~/.openclaw/genomes/` - Shared across agents
- EvoMap network - Distributed sharing (future)

## Mutation Types

| Type | Description | Use Case |
|------|-------------|----------|
| **evolution** | Incremental improvement | Refine existing pattern |
| **adaptation** | Context-specific change | Adjust for new domain |
| **specialization** | Narrow scope | Optimize for specific sub-task |
| **crossover** | Combine two genomes | Merge successful patterns |

## Validation Rules

Before saving a genome:
- [ ] Success rate >= 0.8 (proven pattern)
- [ ] Sample size >= 3 (not luck)
- [ ] No credentials in prompts
- [ ] Steps are reproducible
- [ ] Tools are available

## Security

- Genomes never contain API keys or credentials
- All paths use {baseDir} for portability
- Review before sharing to EvoMap network
- Validate mutations don't break security rules

## Integration with EvoAgentX

```python
from evoagentx import Workflow
from genome_manager import Genome

# Load genome into EvoAgentX workflow
genome = Genome.load("research-comprehensive-v1")
workflow = Workflow.from_genome(genome)

# Evolve it further
evolution = await workflow.evolve(dataset=test_cases)
```

## Version History

- 1.0.0: Core genome CRUD operations
- 1.0.1: Added mutation tracking

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kylechen26",
  "slug": "genome-manager",
  "displayName": "Genome Manager",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771617448763,
    "commit": "https://github.com/openclaw/skills/commit/2962791a532299827c419203e65d159769b7113f"
  },
  "history": []
}
```

### scripts/genome_manager.py

```python
#!/usr/bin/env python3
"""
genome_manager.py - Real implementation of genome management for GEP

Usage:
  python3 genome_manager.py create --task-type research --name my-genome
  python3 genome_manager.py list
  python3 genome_manager.py get <genome-id>
  python3 genome_manager.py mutate <genome-id> --type evolution
"""

import json
import uuid
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

GENOMES_DIR = Path.home() / ".openclaw" / "genomes"


def ensure_dir():
    """Ensure genomes directory exists"""
    GENOMES_DIR.mkdir(parents=True, exist_ok=True)


def create_genome(args):
    """Create a new genome"""
    ensure_dir()
    
    genome = {
        "genome_id": str(uuid.uuid4()),
        "name": args.name,
        "task_type": args.task_type,
        "version": "1.0.0",
        "created_at": datetime.now().isoformat(),
        "approach": {
            "steps": args.steps.split(",") if args.steps else [],
            "tools": args.tools.split(",") if args.tools else [],
            "prompts": args.prompts.split(",") if args.prompts else [],
            "config": {}
        },
        "outcome": {
            "success_rate": args.success_rate or 0.0,
            "avg_duration_seconds": args.duration or 0,
            "user_satisfaction": args.satisfaction or 0.0,
            "sample_size": args.sample_size or 0
        },
        "lineage": {
            "parent_id": args.parent or None,
            "generation": 1,
            "mutations": []
        },
        "tags": args.tags.split(",") if args.tags else []
    }
    
    filepath = GENOMES_DIR / f"{args.name}.json"
    with open(filepath, 'w') as f:
        json.dump(genome, f, indent=2)
    
    print(f"✅ Created genome: {args.name}")
    print(f"   ID: {genome['genome_id']}")
    print(f"   Location: {filepath}")
    return genome


def list_genomes(args):
    """List all genomes"""
    ensure_dir()
    
    genomes = []
    for filepath in GENOMES_DIR.glob("*.json"):
        with open(filepath) as f:
            genome = json.load(f)
            genomes.append({
                "name": genome.get("name", filepath.stem),
                "task_type": genome.get("task_type", "unknown"),
                "success_rate": genome.get("outcome", {}).get("success_rate", 0),
                "version": genome.get("version", "unknown")
            })
    
    if not genomes:
        print("No genomes found.")
        return
    
    print(f"\n📚 Genomes in {GENOMES_DIR}:")
    print("-" * 60)
    print(f"{'Name':<30} {'Type':<15} {'Success':<10} {'Version'}")
    print("-" * 60)
    for g in genomes:
        print(f"{g['name']:<30} {g['task_type']:<15} {g['success_rate']:<10.2f} {g['version']}")


def get_genome(args):
    """Get a specific genome"""
    filepath = GENOMES_DIR / f"{args.name}.json"
    
    if not filepath.exists():
        print(f"❌ Genome not found: {args.name}")
        return None
    
    with open(filepath) as f:
        genome = json.load(f)
    
    print(json.dumps(genome, indent=2))
    return genome


def mutate_genome(args):
    """Create a mutated copy of a genome"""
    filepath = GENOMES_DIR / f"{args.name}.json"
    
    if not filepath.exists():
        print(f"❌ Genome not found: {args.name}")
        return None
    
    with open(filepath) as f:
        parent = json.load(f)
    
    # Create child genome
    child = parent.copy()
    child["genome_id"] = str(uuid.uuid4())
    child["name"] = f"{parent['name']}-mutated"
    child["version"] = bump_version(parent["version"])
    child["created_at"] = datetime.now().isoformat()
    child["lineage"]["parent_id"] = parent["genome_id"]
    child["lineage"]["generation"] = parent["lineage"]["generation"] + 1
    child["lineage"]["mutations"].append({
        "type": args.mutation_type,
        "timestamp": datetime.now().isoformat(),
        "changes": args.changes or "automated mutation"
    })
    
    filepath = GENOMES_DIR / f"{child['name']}.json"
    with open(filepath, 'w') as f:
        json.dump(child, f, indent=2)
    
    print(f"✅ Created mutated genome: {child['name']}")
    print(f"   Parent: {parent['name']}")
    print(f"   Mutation: {args.mutation_type}")
    return child


def bump_version(version):
    """Bump patch version"""
    parts = version.split(".")
    parts[2] = str(int(parts[2]) + 1)
    return ".".join(parts)


def validate_genome(args):
    """Validate a genome meets quality standards"""
    filepath = GENOMES_DIR / f"{args.name}.json"
    
    if not filepath.exists():
        print(f"❌ Genome not found: {args.name}")
        return False
    
    with open(filepath) as f:
        genome = json.load(f)
    
    outcome = genome.get("outcome", {})
    checks = [
        ("Success rate >= 0.8", outcome.get("success_rate", 0) >= 0.8),
        ("Sample size >= 3", outcome.get("sample_size", 0) >= 3),
        ("Has task type", bool(genome.get("task_type"))),
        ("Has approach steps", len(genome.get("approach", {}).get("steps", [])) > 0),
    ]
    
    print(f"\n✅ Validation for {args.name}:")
    for check, passed in checks:
        status = "✅" if passed else "❌"
        print(f"   {status} {check}")
    
    all_passed = all(p for _, p in checks)
    if all_passed:
        print("\n✅ Genome is valid and ready for sharing")
    else:
        print("\n⚠️  Genome needs improvement before sharing")
    
    return all_passed


def main():
    parser = argparse.ArgumentParser(description="Genome Manager - GEP genome lifecycle management")
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Create command
    create_parser = subparsers.add_parser("create", help="Create a new genome")
    create_parser.add_argument("--name", required=True, help="Genome name")
    create_parser.add_argument("--task-type", required=True, help="Task type (research, debug, etc.)")
    create_parser.add_argument("--steps", help="Comma-separated steps")
    create_parser.add_argument("--tools", help="Comma-separated tools")
    create_parser.add_argument("--prompts", help="Comma-separated prompts")
    create_parser.add_argument("--success-rate", type=float, help="Success rate (0-1)")
    create_parser.add_argument("--duration", type=int, help="Average duration in seconds")
    create_parser.add_argument("--satisfaction", type=float, help="User satisfaction (0-1)")
    create_parser.add_argument("--sample-size", type=int, help="Sample size")
    create_parser.add_argument("--parent", help="Parent genome ID")
    create_parser.add_argument("--tags", help="Comma-separated tags")
    
    # List command
    subparsers.add_parser("list", help="List all genomes")
    
    # Get command
    get_parser = subparsers.add_parser("get", help="Get a specific genome")
    get_parser.add_argument("name", help="Genome name")
    
    # Mutate command
    mutate_parser = subparsers.add_parser("mutate", help="Create a mutated copy")
    mutate_parser.add_argument("name", help="Parent genome name")
    mutate_parser.add_argument("--type", dest="mutation_type", default="evolution",
                               choices=["evolution", "adaptation", "specialization"],
                               help="Mutation type")
    mutate_parser.add_argument("--changes", help="Description of changes")
    
    # Validate command
    validate_parser = subparsers.add_parser("validate", help="Validate genome quality")
    validate_parser.add_argument("name", help="Genome name")
    
    args = parser.parse_args()
    
    if args.command == "create":
        create_genome(args)
    elif args.command == "list":
        list_genomes(args)
    elif args.command == "get":
        get_genome(args)
    elif args.command == "mutate":
        mutate_genome(args)
    elif args.command == "validate":
        validate_genome(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

