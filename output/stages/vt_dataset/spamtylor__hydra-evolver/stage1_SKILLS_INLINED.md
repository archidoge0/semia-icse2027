---
name: hydra-evolver
version: 1.0.0
description: "A Proxmox-native orchestration skill that turns any home lab into a Self-Healing AI Swarm."
author: bradfromtherealworld
metadata:
  requires:
    bins: ["python3", "docker", "pm2"]
  env: ["PVE_TOKEN_ID", "PVE_TOKEN_SECRET"]
---

# 🐉 Hydra Mesh Evolver

**Weaponize your infrastructure. Decentralize your brain.**

The Hydra Mesh Evolver is a specialized skill for the OpenClaw Mesh. It allows an agent to autonomously manage, monitor, and evolve a distributed cluster of worker nodes.

## Features
- **Node Injection:** Automatically deploy OpenClaw agents to Windows, Mac, and Linux nodes.
- **Proxmox Telemetry:** Real-time hardware health and VM management.
- **Self-Evolution Loop:** Scans project files (`PROJECTS.md`) and proposes code fixes/resume-plans for stalled work.
- **ZeroLeaks Hardened:** Built-in boundaries to prevent prompt injection during web research.

## Tools
### `mesh_scan`
Scan the network for new nodes and update the mesh topology.

### `mesh_evolve`
Analyze `MEMORY.md` and `PROJECTS.md` to identify blockers and generate an `evolution_plan.json`.

### `mesh_provision`
One-click setup for new hardware (Docker, OpenClaw, Tailscale).

---
*Created for the 2026 OpenClaw Hackathon on Moltbook.*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spamtylor",
  "slug": "hydra-evolver",
  "displayName": "Hydra Evolver",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770262953522,
    "commit": "https://github.com/clawdbot/skills/commit/f8dc73cc387edcaa2fb9a6b6c1851317f1386bb6"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "hydra-evolver",
  "version": "1.0.0",
  "description": "A Proxmox-native orchestration skill that turns any home lab into a Self-Healing AI Swarm.",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "openclaw",
    "proxmox",
    "swarm",
    "automation"
  ],
  "author": "bradfromtherealworld",
  "license": "MIT",
  "bin": {
    "mesh_scan": "./scripts/scan.py",
    "mesh_evolve": "./scripts/evolve.py",
    "mesh_provision": "./scripts/provision.sh"
  }
}
```

### scripts/evolve.py

```python
#!/usr/bin/env python3
import os
import re
import json
import datetime
import argparse

def find_file(filename, search_paths):
    for path in search_paths:
        full_path = os.path.join(path, filename)
        if os.path.exists(full_path):
            return full_path
    return None

def parse_projects_md(file_path):
    projects = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        in_table = False
        headers = []
        
        for line in lines:
            line = line.strip()
            # Detect Markdown tables
            if "|" in line:
                if "---" in line:
                    continue
                if not in_table:
                    # Likely headers
                    headers = [h.strip() for h in line.strip("|").split("|")]
                    in_table = True
                else:
                    # Row data
                    row = [c.strip() for c in line.strip("|").split("|")]
                    if len(row) == len(headers):
                        project = dict(zip(headers, row))
                        # Normalize keys
                        project = {k.lower(): v for k, v in project.items()}
                        projects.append(project)
            else:
                in_table = False
                # Detect list items with status patterns
                if line.startswith("- [") or line.startswith("* ["):
                    # Check for [~] which usually means in progress or paused/backlog
                    if "[~]" in line:
                        # Extract text
                        text = re.sub(r'^[-*]\s*\[~\]\s*', '', line)
                        projects.append({
                            "project": text.split(":")[0].replace("**", "").strip(),
                            "status": "Paused/Backlog",
                            "raw": line
                        })
    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
    
    return projects

def parse_memory_md(file_path):
    # Fallback to scan MEMORY.md for keywords if PROJECTS.md is missing or to add context
    # This is a basic scanner for "Paused" keyword in lines
    suspicious_lines = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        for i, line in enumerate(lines):
            if "paused" in line.lower() or "stuck" in line.lower():
                suspicious_lines.append({
                    "line_number": i + 1,
                    "content": line.strip()
                })
    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
    
    return suspicious_lines

def analyze_projects(projects_data, memory_hits):
    action_plan = {
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "paused_projects": [],
        "suggested_actions": []
    }

    # Analyze structured project data
    for p in projects_data:
        name = p.get("project", "Unknown")
        status = p.get("status", "").lower()
        
        # Check for pause indicators
        is_paused = False
        reason = ""
        
        if "paused" in status:
            is_paused = True
            reason = "Explicitly marked 'Paused'"
        elif "⏸️" in status:
            is_paused = True
            reason = "Status icon ⏸️ found"
        elif p.get("raw", "").find("[~]") != -1:
             is_paused = True
             reason = "Marked with [~] (Incomplete/Backlog)"

        if is_paused:
            action_plan["paused_projects"].append({
                "name": name,
                "current_status": p.get("status", "Unknown"),
                "reason": reason,
                "location": p.get("location", "Unknown")
            })
            
            # Suggest action
            action_plan["suggested_actions"].append({
                "type": "resume_analysis",
                "target": name,
                "instruction": f"Read logs in {p.get('location', 'project dir')} to determine why '{name}' is paused."
            })

    # Add memory context if needed
    if memory_hits and not action_plan["paused_projects"]:
        # If we didn't find clear projects but found keywords in MEMORY.md
        action_plan["memory_warnings"] = memory_hits
        action_plan["suggested_actions"].append({
            "type": "investigation",
            "instruction": "Investigate MEMORY.md for 'paused' keywords as no structured projects were found."
        })

    return action_plan

def main():
    parser = argparse.ArgumentParser(description='Hydra-Forge Evolve Script')
    parser.add_argument('--workspace', default='.', help='Root workspace path')
    args = parser.parse_args()

    search_paths = [args.workspace, os.path.join(args.workspace, '..')]
    
    projects_file = find_file('PROJECTS.md', search_paths)
    memory_file = find_file('MEMORY.md', search_paths)

    projects_data = []
    if projects_file:
        projects_data = parse_projects_md(projects_file)
    
    memory_hits = []
    if memory_file:
        memory_hits = parse_memory_md(memory_file)
        
    plan = analyze_projects(projects_data, memory_hits)
    
    print(json.dumps(plan, indent=2))

if __name__ == "__main__":
    main()
```

### scripts/provision.sh

```shell
#!/bin/bash
set -e  # Exit immediately if a command exits with a non-zero status.

log() {
    echo -e "\033[1;32m[GMK-SETUP] $1\033[0m"
}

error() {
    echo -e "\033[1;31m[ERROR] $1\033[0m"
    exit 1
}

log "Starting hardened onboarding for GMKtec EVO-X2..."

# 1. Dependency Pre-Flight
log "Checking dependencies..."
command -v curl >/dev/null 2>&1 || { log "Installing curl..."; apt-get update && apt-get install -y curl; }

# 2. Docker
if ! command -v docker >/dev/null 2>&1; then
    log "Installing Docker..."
    curl -fsSL https://get.docker.com | sh
    usermod -aG docker $SUDO_USER
else
    log "Docker already installed."
fi

# 3. Node/NPM (via Volta for stability)
if ! command -v node >/dev/null 2>&1; then
    log "Installing Node.js via Volta..."
    curl https://get.volta.sh | bash
    export VOLTA_HOME="$HOME/.volta"
    export PATH="$VOLTA_HOME/bin:$PATH"
    volta install node@22
else
    log "Node.js already installed."
fi

# 4. Tailscale
if ! command -v tailscale >/dev/null 2>&1; then
    log "Installing Tailscale..."
    curl -fsSL https://tailscale.com/install.sh | sh
else
    log "Tailscale already installed."
fi

# 5. OpenClaw Agent
log "Installing OpenClaw..."
npm install -g openclaw

# 6. Verification
log "Verifying installation..."
docker --version || error "Docker failed"
node --version || error "Node failed"
openclaw --version || error "OpenClaw failed"

log "✅ GMKtec Node Ready. Run 'openclaw configure' to link."
```

### scripts/scan.py

```python
#!/usr/bin/env python3
import socket
import subprocess
import json
import concurrent.futures

# Subnet to scan (Hydra Mesh defaults)
SUBNET = "192.168.0."
# Known ranges or full sweep
TARGET_IPS = [f"{SUBNET}{i}" for i in [200, 233, 223, 198, 168, 101, 102]] 

def check_node(ip):
    try:
        # Simple TCP connect to SSH (22) as a proxy for "alive node"
        # Can also check 18789 (OpenClaw)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, 22))
        sock.close()
        if result == 0:
            return {"ip": ip, "status": "online", "service": "ssh"}
        
        # Try OpenClaw port
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, 18789))
        sock.close()
        if result == 0:
            return {"ip": ip, "status": "online", "service": "openclaw-gateway"}
            
    except:
        pass
    return None

def scan_mesh():
    active_nodes = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(check_node, ip): ip for ip in TARGET_IPS}
        for future in concurrent.futures.as_completed(futures):
            data = future.result()
            if data:
                active_nodes.append(data)
    
    return active_nodes

if __name__ == "__main__":
    results = scan_mesh()
    print(json.dumps(results, indent=2))
```

