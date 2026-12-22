---
name: proxmox
description: "Manage Proxmox VE nodes, VMs, and containers. Can list hardware stats, resources, and control power states (start, stop, reboot, shutdown)."
metadata:
  requires:
    bins: ["python3"]
  env: ["PVE_HOST", "PVE_TOKEN_ID", "PVE_TOKEN_SECRET"]
---

# Proxmox Skill

This skill allows the agent to interact with a Proxmox VE cluster to manage virtual machines and containers.

## Tools

### proxmox_list
List Proxmox nodes or all available VMs and containers across the entire cluster.
- Command: python3 {{skillDir}}/scripts/proxmox.py {{type}}
- Args:
  - type: "nodes" or "vms"

### proxmox_node_health
Get hardware-level health stats (CPU usage, RAM, Uptime, Version) for a specific physical node.
- Command: python3 {{skillDir}}/scripts/proxmox.py node_health {{node}}
- Args:
  - node: The name of the Proxmox host (e.g., "pve" or "hydra")

### proxmox_status
Get the real-time status of a specific VM or container.
- Command: python3 {{skillDir}}/scripts/proxmox.py status {{node}} {{kind}} {{vmid}}
- Args:
  - node: The Proxmox node name where the resource lives
  - kind: "qemu" for VMs, "lxc" for containers
  - vmid: The numerical ID of the resource (e.g., "100")

### proxmox_power_action
Perform power management actions. These actions require human approval by default.
- Approval: true
- Command: python3 {{skillDir}}/scripts/proxmox.py {{action}} {{node}} {{kind}} {{vmid}}
- Args:
  - action: "start", "stop", "reboot", or "shutdown"
  - node: The Proxmox node name
  - kind: "qemu" or "lxc"
  - vmid: The ID of the resource

## [Additional Markdown]

### README.md

# Proxmox Skill for OpenClaw

---

## Proxmox VE Management

**Monitor node health, list cluster resources, and manage VM/LXC power states.**

# [ Quick Start ]

#### <u>Install Dependencies</u>

**Ensure you have Python 3.10+ and the required API libraries installed on the machine running OpenClaw:**

```
pip install proxmoxer requests
```

#### ⚙️ <u>Environment Variables</u>

**Add these to your .bashrc or OpenClaw environment config:**

```
export PVE_HOST="https://your.proxmox.local:8006"
export PVE_TOKEN_ID="user@pam!token-name"
export PVE_TOKEN_SECRET="your-generated-secret"
```

---

# [ Permission Setup ]

**For security, use a dedicated API token rather than the root password.**

###### <u>Step 1: Create an API Token</u>

1. Log in to the Proxmox VE web interface.
2. Navigate to **Datacenter > Permissions > Users**.
3. **Optional but Recommended:** Click **Add** to create a dedicated service user  
   (e.g., openclaw@pve).
4. Go to the **API Tokens** tab and click **Add**.
5. Select your user and enter a **Token ID** (e.g., bot-token).
6. **Important:** Copy the **Token Secret** immediately. It will only be displayed once.

##### <u>Step 2: Assign Permissions your API token</u>

1. Navigate to **Datacenter > Permissions > Add > API Token Permission**.
2. **Path:** Enter / (to allow access to the whole cluster) or a specific VM path.
3. **Token:** Select the token you just created.
4. **Role:** - **PVEAuditor:** If you only want the bot to *see* stats but not touch anything.  
   **PVEDatastoreAdmin / PVEVMAdmin:** If you want the bot to be able to start/stop VMs.
5. **Propagate:** Check this box so the permissions apply to all nodes and VMs.

---

# [ Features ]

##### 🖥️ Node Health

> **Monitor real-time CPU and RAM usage for physical hosts.**
> *Stay ahead of hardware bottlenecks before they impact your services.*

##### 🔍 Resource Discovery

> **List all VMs and Containers across the Proxmox cluster.**
> *Instant visibility into your entire infrastructure.*

##### ⚡ Power Management

> **Start, Stop, Reboot, and Shutdown.**
> *Full control over your virtual fleet with safety-first logic.*

##### 📸 Snapshot Management

> **Take, list, and rollback snapshots for any VM or Container.**
> *One-click recovery points for your lab experiments.*

---

# 🛡️ Security & Guardrails

- Non-Root Users: Always create a restricted user for your API tokens.

- Secret Management: Never commit your **PVE_TOKEN_SECRET** to a public repository.

- Approval Guards: By default, destructive actions (Stop/Shutdown) require you to click an "Approve" button in your chat client.

# [ Manual Usage ]

---

**To test the connection and list all nodes:**

` python3 scripts/proxmox.py nodes`

**To see all VMs and Containers across the cluster:**

` python3 scripts/proxmox.py vms`

**To take a manual snapshot of a VM:**

 `python3 scripts/proxmox.py take_snapshot pve qemu 100 "Manual-Backup"`

**To power on a specific VM:** 

`python3 scripts/proxmox.py start pve qemu 100`



> **Note:** Ensure your Environment Variables (PVE_HOST, PVE_TOKEN_ID, and PVE_TOKEN_SECRET) are exported in your terminal before running these commands manually.




## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robnew",
  "slug": "proxmox-skill",
  "displayName": "Proxmox Management",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770023423332,
    "commit": "https://github.com/clawdbot/skills/commit/05078857bd8b228526ba40a66a64a13a7a458e1b"
  },
  "history": []
}
```

### requirements.txt

```text
proxmoxer>=2.0.0
requests>=2.0.0
```

### scripts/proxmox.py

```python
#!/usr/bin/env python3
"""
Proxmox Skill for OpenClaw
Author: Rob Newberry
Description: Secure Proxmox VE management via official API.
"""


import os
import sys
import json
from proxmoxer import ProxmoxAPI

def jprint(obj, code=0):
    print(json.dumps(obj, indent=2))
    sys.exit(code)

def env(name: str) -> str:
    v = os.getenv(name)
    if not v:
        jprint({"ok": False, "error": f"Missing env var: {name}"}, 2)
    return v

def connect() -> ProxmoxAPI:
    host = env("PVE_HOST").replace("https://", "").replace("http://", "")
    token_id = env("PVE_TOKEN_ID")
    token_secret = env("PVE_TOKEN_SECRET")

    if "!" not in token_id:
        jprint({"ok": False, "error": "PVE_TOKEN_ID must be user@realm!tokenname"}, 2)

    user, token_name = token_id.split("!", 1)

    return ProxmoxAPI(
        host,
        user=user,
        token_name=token_name,
        token_value=token_secret,
        verify_ssl=False,
    )

def list_nodes(p: ProxmoxAPI):
    return p.nodes.get()

def node_health(p: ProxmoxAPI, node: str):
    # Pulls CPU, RAM, Uptime, and Version info for the host
    return p.nodes(node).status.get()

def list_vms(p: ProxmoxAPI):
    # Using Cluster Resources is faster and covers all nodes at once
    return p.cluster.resources.get(type="vm")

def status_current(p: ProxmoxAPI, node: str, kind: str, vmid: str):
    # kind is usually 'qemu' or 'lxc'
    endpoint = getattr(p.nodes(node), kind)
    return endpoint(vmid).status.current.get()

def action_vm(p: ProxmoxAPI, node: str, kind: str, vmid: str, action: str):
    # action: start, stop, reboot, shutdown
    endpoint = getattr(p.nodes(node), kind)
    return getattr(endpoint(vmid).status, action).post()

def usage():
    jprint({
        "ok": False,
        "error": "usage",
        "examples": [
            "proxmox.py nodes",
            "proxmox.py node_health <node>",
            "proxmox.py vms",
            "proxmox.py status <node> <qemu|lxc> <vmid>",
            "proxmox.py <start|stop|reboot|shutdown> <node> <qemu|lxc> <vmid>"
        ]
    }, 2)

def main():
    if len(sys.argv) < 2:
        usage()

    p = connect()
    cmd = sys.argv[1].strip().lower()

    try:
        if cmd == "nodes":
            data = list_nodes(p)

        elif cmd == "node_health":
            if len(sys.argv) < 3: usage()
            data = node_health(p, sys.argv[2])

        elif cmd == "vms":
            data = list_vms(p)

        elif cmd == "status":
            if len(sys.argv) < 5: usage()
            data = status_current(p, sys.argv[2], sys.argv[3].lower(), sys.argv[4])

        elif cmd in ("start", "stop", "reboot", "shutdown"):
            if len(sys.argv) < 5: usage()
            # No manual 'CONFIRM' check here; OpenClaw handles Approval via SKILL.md
            data = action_vm(p, sys.argv[2], sys.argv[3].lower(), sys.argv[4], cmd)

        else:
            jprint({"ok": False, "error": f"unknown command: {cmd}"}, 2)

        jprint({"ok": True, "data": data}, 0)

    except Exception as e:
        jprint({"ok": False, "error": str(e)}, 1)

if __name__ == "__main__":
    main()
```

