---
name: hierarchical-memory
description: Manage and navigate a multi-layered, branch-based memory system. This skill helps organize complex agent context into Root, Domain, and Project layers to prevent context bloat. It includes a helper script `add_branch.py` which creates local markdown files and directories to structure your memory.
---

# Hierarchical Memory (Neural Branching)

This skill provides a structured method for managing long-term memory in a multi-layered, branched format to prevent context bloat and ensure high-fidelity recall.

## 🛡️ Security & Transparency
This skill includes a Python script `scripts/add_branch.py`. This script is used solely to:
1. Create directories in your `memory/` folder.
2. Create boilerplate markdown files for new memory branches.
3. Append links to these new files in your existing memory maps.
**It does not perform any network activity, access sensitive system files, or execute external code.**

## Memory Architecture

The memory system is organized into three primary layers:

1.  **Layer 1: Root Memory (`MEMORY.md`)**
    - The central nervous system.
    - Contains high-level context about the partnership, core missions, and global goals.
    - Acts as a map to all other memory layers.

2.  **Layer 2: Domain Memories (`memory/domains/*.md`)**
    - Specialized knowledge silos.
    - Examples: `coding.md`, `trading.md`, `social.md`, `research.md`.
    - Contains domain-specific philosophies, tech stacks, and project indices.

3.  **Layer 3: Project Memories (`memory/projects/*.md`)**
    - Deep-dive details for specific initiatives.
    - Examples: `hesapgaraj.md`, `clawguard.md`, `baa.md`.
    - Contains project status, to-dos, technical specs, and history.

## How to Use This Skill

### 1. Recalling Information
- Always start by searching `MEMORY.md`.
- Follow the "Map" links to the relevant Domain or Project file.
- Use `read` to load only the specific branch needed for the current task.

### 2. Adding New Information
- **New Fact about the Partnership:** Update `MEMORY.md`.
- **New Domain:** Create a new file in `memory/domains/` and link it from `MEMORY.md`.
- **New Project:** Create a new file in `memory/projects/` and link it from its primary Domain file.

### 3. Cross-Referencing
- If a project belongs to multiple domains (e.g., a trading bot that requires coding), link the Project file from both Domain files.

## Automation Tools

Use the provided scripts to maintain the hierarchy:
- `scripts/add_branch.py`: Automatically create a new domain or project file with the correct template and linking.

## Best Practices
- **Atomic Writes:** Keep project files focused only on that project.
- **Backlinks:** Every branch should have a "Back to Root" or "Back to Domain" link.
- **Pruning:** During heartbeats, review branches and remove obsolete information.
- **Why This Matters:** Every branch and major entry must include a "Significance" line (Why is this important?) to prevent "Zombie Memory" (useless data accumulation).
- **Recent Delta:** Maintain a `recent_delta.md` in each domain/project folder containing changes from the last 3-7 days for rapid context synchronization.

## [Additional Markdown]

### README.md

# Hierarchical Memory (Neural Branching) 🧠🏗️

A modular, multi-layered memory system designed for long-term AI agents to prevent context bloat and ensure high-fidelity recall.

## 🌟 Key Features
- **Neural Branching:** Organize memory into Root, Domain, and Project layers.
- **Recent Delta:** Quick-load mechanism for the last 3-7 days of context.
- **Zombie Prevention:** Mandatory significance markers for every memory branch.
- **Low Latency:** Only load the specific context needed for the current task.

## 🛠️ Structure
```
workspace/
├── MEMORY.md (Root Map)
└── memory/
    ├── domains/ (Coding, Trading, Social, etc.)
    └── projects/ (Project-specific deep dives)
```

## 🚀 How to Use
1. **Initialize:** The skill sets up your base directories.
2. **Add Branch:** Use `scripts/add_branch.py` to create new domains or projects.
3. **Recall:** Start at `MEMORY.md`, follow the link, and `read` the specific branch.

## 📦 Installation
If published on ClawHub:
```bash
clawhub install hierarchical-memory
```
Or manually add the `SKILL.md` to your skills directory.

---
*Built with ❤️ by maymun & Balkan.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "balkanblbn",
  "slug": "hierarchical-memory",
  "displayName": "Hierarchical Memory",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771793591686,
    "commit": "https://github.com/openclaw/skills/commit/2f031b4b4385d056d92831cfbbbfc73fa3c810db"
  },
  "history": []
}
```

### scripts/add_branch.py

```python
import os
import sys
import argparse

# This script is part of the 'hierarchical-memory' skill.
# Its purpose is to automate the creation of markdown files and directories
# within the local 'memory/' folder to maintain a structured context hierarchy.

def add_branch(type, name, parent_file=None):
    # Set the base path for memory files
    base_path = "/root/.openclaw/workspace/memory"
    
    if type == "domain":
        # Create a new domain file
        file_path = f"{base_path}/domains/{name.lower()}.md"
        content = f"# 🌐 DOMAIN: {name.capitalize()}\n\nDetails about {name}.\n\n---\n*Back to Root:* `MEMORY.md`"
        link_line = f"\n- **[{name.capitalize()}]** -> `memory/domains/{name.lower()}.md`"
        root_file = "/root/.openclaw/workspace/MEMORY.md"
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        # Write the new markdown file
        with open(file_path, "w") as f:
            f.write(content)
            
        # Append a link to the root memory map
        with open(root_file, "a") as f:
            f.write(link_line)
            
    elif type == "project":
        # Create a new project file
        file_path = f"{base_path}/projects/{name.lower()}.md"
        content = f"# 🏗️ PROJECT: {name.capitalize()}\n\nStatus and details for {name}.\n\n---\n*Back to Domain:* `{parent_file}`"
        link_line = f"\n1. **[{name.capitalize()}]** -> `memory/projects/{name.lower()}.md`"
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        # Write the new markdown file
        with open(file_path, "w") as f:
            f.write(content)
            
        # If a parent domain file is specified, append a link to it
        if parent_file:
            full_parent_path = f"/root/.openclaw/workspace/{parent_file}"
            if os.path.exists(full_parent_path):
                with open(full_parent_path, "a") as f:
                    f.write(link_line)

    print(f"✅ Created {type} branch: {name}")

if __name__ == "__main__":
    # Use argparse for a clean CLI interface
    parser = argparse.ArgumentParser(description="Add a new branch to the hierarchical memory system.")
    parser.add_argument("type", choices=["domain", "project"], help="The type of branch to create.")
    parser.add_argument("name", help="The name of the branch.")
    parser.add_argument("--parent", help="Path to parent domain file (required for projects).")
    args = parser.parse_args()
    add_branch(args.type, args.name, args.parent)
```

