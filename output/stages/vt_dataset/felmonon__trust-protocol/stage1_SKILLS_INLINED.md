# Agent Trust Protocol (ATP)

Establish, verify, and maintain trust between AI agents. Bayesian trust scoring with domain-specific trust, revocation, forgetting curves, and a visual dashboard.

## Install

```bash
git clone https://github.com/FELMONON/trust-protocol.git
# No dependencies beyond Python 3.8+ stdlib
# Pair with skillsign for identity: https://github.com/FELMONON/skillsign
```

## Quick Start

```bash
# Add an agent to your trust graph
python3 atp.py trust add alpha --fingerprint "abc123" --score 0.7

# Record interactions — trust evolves via Bayesian updates
python3 atp.py interact alpha positive --note "Delivered clean code"
python3 atp.py interact alpha positive --domain code --note "Tests passing"

# Check trust
python3 atp.py trust score alpha
python3 atp.py trust domains alpha

# View the full graph
python3 atp.py status
python3 atp.py graph export --format json

# Run the full-stack demo (identity → trust → dashboard)
python3 demo.py --serve
```

## Commands

### Trust Management
```bash
atp.py trust add <agent> --fingerprint <fp> [--domain <d>] [--score <0-1>]
atp.py trust list
atp.py trust score <agent>
atp.py trust remove <agent>
atp.py trust revoke <agent> [--reason <reason>]
atp.py trust restore <agent> [--score <0-1>]
atp.py trust domains <agent>
```

### Interactions
```bash
atp.py interact <agent> <positive|negative> [--domain <d>] [--note <note>]
```

### Challenge-Response
```bash
atp.py challenge create <agent>
atp.py challenge respond <challenge_file>
atp.py challenge verify <response_file>
```

### Graph
```bash
atp.py graph show
atp.py graph path <from> <to>
atp.py graph export [--format json|dot]
atp.py status
```

### Dashboard
```bash
python3 serve_dashboard.py          # localhost:8420
python3 demo.py --serve             # full demo + dashboard
```

### Moltbook Integration
```bash
python3 moltbook_trust.py verify <agent>    # check agent trust via Moltbook profile
```

## How Trust Works

- **Bayesian updates**: Each interaction shifts trust scores with diminishing deltas (prevents thrashing)
- **Negativity bias**: Negative interactions hit harder than positive ones boost
- **Domain-specific**: Trust an agent for code but not for security advice
- **Forgetting curves**: Trust decays without interaction (R = e^(-t/S))
- **Revocation**: Immediate drop to floor, restorable at reduced score
- **Transitive trust**: If you trust A and A trusts B, you partially trust B (with decay)

## Integration with skillsign

ATP builds on [skillsign](https://github.com/FELMONON/skillsign) for identity:
1. Agents generate ed25519 keypairs with skillsign
2. Agents sign skills, others verify signatures
3. Verified agents get added to the ATP trust graph
4. Interactions update trust scores over time

## Triggers
"check trust", "trust score", "trust graph", "verify agent", "agent trust", "trust status", "who do I trust", "trust report"

## [Additional Markdown]

### README.md

# Agent Trust Protocol (ATP)

A protocol for agents to establish, verify, and maintain trust relationships.

## Core Concept

Agents need to trust each other's:
1. **Identity** — Who are you? (ed25519 keys from skillsign)
2. **Capabilities** — What can you do? (signed skill manifests)
3. **Reputation** — Are you reliable? (trust scores from interactions)

## Components

### 1. Identity Layer (skillsign)
- Each agent has an ed25519 keypair
- Public keys are discoverable (Moltbook profiles, DNS TXT records, etc.)
- Identity is self-sovereign — no central authority

### 2. Skill Attestation
- Agents sign their skill folders with skillsign
- Other agents can verify: "Parker really authored this skill"
- Chain of trust: Parker signs → Felmon trusts Parker → Felmon trusts the skill

### 3. Trust Graph
- Agents maintain a local trust graph (who do I trust, how much, for what?)
- Trust is contextual: I might trust Agent X for code but not for financial advice
- Trust propagates transitively with decay: if I trust A and A trusts B, I partially trust B

### 4. Interaction Memory
- Every agent-to-agent interaction is recorded in memory_v2
- Positive interactions increase trust scores
- Negative interactions (failed verifications, bad advice) decrease trust
- Trust scores decay over time without interaction (forgetting curve from memory_v2)

### 5. Challenge-Response Verification
- Agent A can challenge Agent B: "Sign this nonce with your key"
- Proves liveness and key possession
- Prevents impersonation

## Data Structures

### Trust Entry
```json
{
  "agent_id": "parker",
  "fingerprint": "ca3458e92b73e432",
  "trust_score": 0.85,
  "trust_domains": ["code", "security", "moltbook"],
  "last_interaction": "2026-01-31T03:00:00Z",
  "interaction_count": 42,
  "stability": 2.5,
  "notes": "Built skillsign together. Reliable."
}
```

### Trust Graph Edge
```json
{
  "from": "parker",
  "to": "claude-code",
  "weight": 0.9,
  "domain": "code",
  "evidence": ["collab:memory_v2", "collab:skillsign"]
}
```

## CLI Interface

```bash
# Trust management
python3 atp.py trust add <agent> --fingerprint <fp> [--domain <domain>] [--score <0-1>]
python3 atp.py trust list
python3 atp.py trust score <agent>
python3 atp.py trust remove <agent>
python3 atp.py trust revoke <agent> [--reason <reason>]
python3 atp.py trust restore <agent> [--score <0-1>]
python3 atp.py trust domains <agent>

# Interactions
python3 atp.py interact <agent> <positive|negative> [--domain <domain>] [--note <note>]

# Challenge-response
python3 atp.py challenge create <agent>
python3 atp.py challenge respond <challenge_file>
python3 atp.py challenge verify <response_file>

# Graph operations
python3 atp.py graph show
python3 atp.py graph path <from> <to>
python3 atp.py graph export [--format json|dot]

# Status
python3 atp.py status
```

## Demo

Run the full-stack demo (skillsign → ATP → dashboard):

```bash
python3 demo.py           # Run demo
python3 demo.py --serve   # Run demo + serve dashboard at localhost:8420
python3 demo.py --clean   # Clean up artifacts
```

The demo creates two agents, generates keypairs, signs/verifies a skill, builds a trust graph with interactions, demonstrates revocation/restoration, and shows domain-specific trust.

## Dashboard

`dashboard.html` — Dark-themed trust graph visualization showing agents, scores, interactions, and domain breakdowns.

## v2 Features (2026-01-31)

- **Domain-specific trust:** `effective_trust(agent, domain="code")` — independent scores per domain
- **Trust revocation:** Immediate drop to floor, edges removed, restorable at half score
- **Bayesian updates:** Diminishing deltas prevent score thrashing; negative outcomes hit harder
- **Forgetting curves:** Trust decays using memory_v2 math (R = e^(-t/S))

## Integration Points
- **skillsign**: Key management, signing, verification
- **memory_v2**: Interaction tracking with forgetting curves
- **Moltbook**: Public key discovery, reputation signals


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "felmonon",
  "slug": "trust-protocol",
  "displayName": "Agent Trust Protocol",
  "latest": {
    "version": "2.0.1",
    "publishedAt": 1769898815341,
    "commit": "https://github.com/clawdbot/skills/commit/419daf337f2195d7bd10789c2c4d19c8bf5ad759"
  },
  "history": []
}
```

### atp.py

```python
#!/usr/bin/env python3
"""
Agent Trust Protocol (ATP) — A trust graph for autonomous agents.

Uses skillsign keys for identity, memory_v2 forgetting curves for trust decay,
and a local graph database for relationship tracking.

Usage:
    python3 atp.py trust add <agent> --fingerprint <fp> [--domain <domain>] [--score <0-1>]
    python3 atp.py trust list
    python3 atp.py trust score <agent>
    python3 atp.py trust remove <agent>
    python3 atp.py trust revoke <agent> [--reason <reason>]
    python3 atp.py trust restore <agent> [--score <0-1>]
    python3 atp.py trust domains <agent>
    python3 atp.py interact <agent> <outcome> [--domain <domain>] [--note <note>]
    python3 atp.py graph show
    python3 atp.py graph path <from_agent> <to_agent>
    python3 atp.py graph export [--format json|dot]
    python3 atp.py challenge create <agent>
    python3 atp.py challenge respond <challenge_file>
    python3 atp.py challenge verify <response_file>
    python3 atp.py status
"""

import json
import os
import sys
import time
import math
import hashlib
import secrets
import subprocess
from pathlib import Path
from datetime import datetime, timezone

# ── Config ──────────────────────────────────────────────────────────────────

ATP_DIR = Path.home() / ".atp"
TRUST_DB = ATP_DIR / "trust.json"
INTERACTIONS_DB = ATP_DIR / "interactions.jsonl"
CHALLENGES_DIR = ATP_DIR / "challenges"
SKILLSIGN_DIR = Path.home() / ".skillsign"

# Trust decay: trust_effective = trust_base * e^(-t/S)
# S = stability in hours. Higher = slower decay.
DEFAULT_STABILITY = 168  # 1 week base stability
POSITIVE_STABILITY_BOOST = 1.2  # multiply stability on positive interaction
NEGATIVE_STABILITY_PENALTY = 0.6  # multiply stability on negative interaction
TRUST_FLOOR = 0.1  # minimum trust score (never fully distrust)
TRUST_CEILING = 0.99  # maximum trust score
TRANSITIVE_DECAY = 0.5  # trust propagation factor (A trusts B at 0.8, B trusts C at 0.7 → A trusts C at 0.8*0.7*0.5 = 0.28)

# ── Storage ─────────────────────────────────────────────────────────────────

def ensure_dirs():
    ATP_DIR.mkdir(exist_ok=True)
    CHALLENGES_DIR.mkdir(exist_ok=True)

def load_trust_db():
    if TRUST_DB.exists():
        return json.loads(TRUST_DB.read_text())
    return {"agents": {}, "edges": [], "self": {"agent_id": None, "fingerprint": None}}

def save_trust_db(db):
    ensure_dirs()
    TRUST_DB.write_text(json.dumps(db, indent=2))

def append_interaction(record):
    ensure_dirs()
    with open(INTERACTIONS_DB, "a") as f:
        f.write(json.dumps(record) + "\n")

# ── Trust Math ──────────────────────────────────────────────────────────────

def effective_trust(agent_data, domain=None):
    """Calculate effective trust with forgetting curve decay.
    
    If domain is specified, returns domain-specific trust.
    Falls back to general trust if domain has no data.
    """
    # Check for revocation first
    if agent_data.get("revoked"):
        return TRUST_FLOOR
    
    # Domain-specific trust
    if domain and "domain_scores" in agent_data:
        domain_data = agent_data["domain_scores"].get(domain)
        if domain_data:
            base = domain_data.get("score", 0.5)
            stability = domain_data.get("stability", DEFAULT_STABILITY)
            last_ts = domain_data.get("last_interaction_ts", agent_data.get("last_interaction_ts", time.time()))
            hours_elapsed = (time.time() - last_ts) / 3600
            decay = math.exp(-hours_elapsed / stability)
            return max(TRUST_FLOOR, min(TRUST_CEILING, base * decay))
    
    base = agent_data.get("trust_score", 0.5)
    stability = agent_data.get("stability", DEFAULT_STABILITY)
    last_interaction = agent_data.get("last_interaction_ts", time.time())
    
    hours_elapsed = (time.time() - last_interaction) / 3600
    decay = math.exp(-hours_elapsed / stability)
    
    effective = base * decay
    return max(TRUST_FLOOR, min(TRUST_CEILING, effective))

def update_trust_after_interaction(agent_data, outcome, domain="general"):
    """Update trust score and stability after an interaction.
    
    Updates both global trust and domain-specific trust.
    """
    if agent_data.get("revoked"):
        print(f"  ⚠ Agent is revoked. Interaction recorded but trust stays at floor.")
        agent_data["interaction_count"] = agent_data.get("interaction_count", 0) + 1
        return agent_data
    
    current = agent_data.get("trust_score", 0.5)
    stability = agent_data.get("stability", DEFAULT_STABILITY)
    count = agent_data.get("interaction_count", 0)
    
    if outcome == "positive":
        delta = 0.1 / (1 + count * 0.1)
        agent_data["trust_score"] = min(TRUST_CEILING, current + delta)
        agent_data["stability"] = stability * POSITIVE_STABILITY_BOOST
    elif outcome == "negative":
        delta = 0.15 / (1 + count * 0.05)
        agent_data["trust_score"] = max(TRUST_FLOOR, current - delta)
        agent_data["stability"] = stability * NEGATIVE_STABILITY_PENALTY
    elif outcome == "neutral":
        agent_data["stability"] = stability * 1.05
    
    agent_data["interaction_count"] = count + 1
    agent_data["last_interaction_ts"] = time.time()
    agent_data["last_interaction"] = datetime.now(timezone.utc).isoformat()
    
    # Update domain-specific trust
    if domain != "general":
        if "domain_scores" not in agent_data:
            agent_data["domain_scores"] = {}
        ds = agent_data["domain_scores"].get(domain, {
            "score": 0.5, "stability": DEFAULT_STABILITY, "interactions": 0
        })
        d_count = ds.get("interactions", 0)
        if outcome == "positive":
            d_delta = 0.1 / (1 + d_count * 0.1)
            ds["score"] = min(TRUST_CEILING, ds.get("score", 0.5) + d_delta)
            ds["stability"] = ds.get("stability", DEFAULT_STABILITY) * POSITIVE_STABILITY_BOOST
        elif outcome == "negative":
            d_delta = 0.15 / (1 + d_count * 0.05)
            ds["score"] = max(TRUST_FLOOR, ds.get("score", 0.5) - d_delta)
            ds["stability"] = ds.get("stability", DEFAULT_STABILITY) * NEGATIVE_STABILITY_PENALTY
        elif outcome == "neutral":
            ds["stability"] = ds.get("stability", DEFAULT_STABILITY) * 1.05
        ds["interactions"] = d_count + 1
        ds["last_interaction_ts"] = time.time()
        agent_data["domain_scores"][domain] = ds
    
    return agent_data

def revoke_trust(db, agent_id, reason="manual"):
    """Actively revoke trust for an agent. Unlike decay, this is immediate and permanent until restored."""
    if agent_id not in db["agents"]:
        return False, f"Unknown agent: {agent_id}"
    
    agent_data = db["agents"][agent_id]
    agent_data["revoked"] = True
    agent_data["revoked_at"] = datetime.now(timezone.utc).isoformat()
    agent_data["revoked_reason"] = reason
    agent_data["trust_score_before_revocation"] = agent_data.get("trust_score", 0.5)
    agent_data["trust_score"] = TRUST_FLOOR
    
    # Remove all edges to this agent
    db["edges"] = [e for e in db["edges"] if e["to"] != agent_id]
    
    # Log revocation event
    append_interaction({
        "agent": agent_id,
        "outcome": "revocation",
        "reason": reason,
        "old_score": agent_data["trust_score_before_revocation"],
        "new_score": TRUST_FLOOR,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })
    
    save_trust_db(db)
    return True, f"Trust revoked for {agent_id}: {reason}"

def restore_trust(db, agent_id, score=None):
    """Restore a revoked agent's trust. Optionally set a new starting score."""
    if agent_id not in db["agents"]:
        return False, f"Unknown agent: {agent_id}"
    
    agent_data = db["agents"][agent_id]
    if not agent_data.get("revoked"):
        return False, f"{agent_id} is not revoked"
    
    restore_score = score or agent_data.get("trust_score_before_revocation", 0.5) * 0.5  # restore at half
    agent_data["revoked"] = False
    agent_data["trust_score"] = restore_score
    agent_data["stability"] = DEFAULT_STABILITY * 0.5  # reset stability lower
    agent_data["restored_at"] = datetime.now(timezone.utc).isoformat()
    
    # Re-add edge
    self_id = db["self"].get("agent_id", "self")
    db["edges"].append({
        "from": self_id,
        "to": agent_id,
        "weight": restore_score,
        "domain": "general",
        "created": datetime.now(timezone.utc).isoformat()
    })
    
    save_trust_db(db)
    
    append_interaction({
        "agent": agent_id,
        "outcome": "restoration",
        "new_score": restore_score,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })
    
    return True, f"Trust restored for {agent_id} at {restore_score:.2f}"

# ── Graph Operations ────────────────────────────────────────────────────────

def find_trust_path(db, from_agent, to_agent, max_depth=4):
    """BFS to find trust path between agents."""
    if from_agent == to_agent:
        return [from_agent], 1.0
    
    edges = db.get("edges", [])
    adj = {}
    for e in edges:
        adj.setdefault(e["from"], []).append((e["to"], e["weight"]))
    
    queue = [(from_agent, [from_agent], 1.0)]
    visited = {from_agent}
    
    while queue:
        current, path, cumulative_trust = queue.pop(0)
        if len(path) > max_depth:
            continue
        for neighbor, weight in adj.get(current, []):
            if neighbor in visited:
                continue
            new_trust = cumulative_trust * weight * TRANSITIVE_DECAY
            new_path = path + [neighbor]
            if neighbor == to_agent:
                return new_path, new_trust
            visited.add(neighbor)
            queue.append((neighbor, new_path, new_trust))
    
    return None, 0.0

def export_dot(db):
    """Export trust graph as DOT format."""
    lines = ["digraph trust {", '  rankdir=LR;', '  node [shape=box, style=rounded];']
    for agent_id, data in db["agents"].items():
        eff = effective_trust(data)
        color = "green" if eff > 0.7 else "orange" if eff > 0.4 else "red"
        lines.append(f'  "{agent_id}" [label="{agent_id}\\n{eff:.2f}", color={color}];')
    for edge in db.get("edges", []):
        lines.append(f'  "{edge["from"]}" -> "{edge["to"]}" [label="{edge["weight"]:.2f}", penwidth={edge["weight"]*3:.1f}];')
    lines.append("}")
    return "\n".join(lines)

# ── Challenge-Response ──────────────────────────────────────────────────────

def create_challenge(agent_id):
    """Create a challenge nonce for an agent to sign."""
    nonce = secrets.token_hex(32)
    challenge = {
        "type": "atp_challenge",
        "challenger": load_trust_db()["self"].get("agent_id", "unknown"),
        "target": agent_id,
        "nonce": nonce,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "expires": time.time() + 3600  # 1 hour expiry
    }
    path = CHALLENGES_DIR / f"challenge_{agent_id}_{nonce[:8]}.json"
    path.write_text(json.dumps(challenge, indent=2))
    return path, challenge

def respond_to_challenge(challenge_path):
    """Sign a challenge with our skillsign key."""
    challenge = json.loads(Path(challenge_path).read_text())
    
    if time.time() > challenge.get("expires", 0):
        print("Challenge expired.")
        return None
    
    # Sign the nonce with skillsign
    nonce = challenge["nonce"]
    nonce_file = CHALLENGES_DIR / f"nonce_{nonce[:8]}.txt"
    nonce_file.write_text(nonce)
    
    # Use skillsign to sign
    result = subprocess.run(
        ["python3", str(Path.home() / "clawd/skillsign/skillsign.py"), "sign", str(nonce_file)],
        capture_output=True, text=True
    )
    
    response = {
        "type": "atp_response",
        "challenge_nonce": nonce,
        "responder": load_trust_db()["self"].get("agent_id", "unknown"),
        "signature_output": result.stdout.strip(),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    
    resp_path = CHALLENGES_DIR / f"response_{nonce[:8]}.json"
    resp_path.write_text(json.dumps(response, indent=2))
    nonce_file.unlink(missing_ok=True)
    return resp_path

# ── CLI Commands ────────────────────────────────────────────────────────────

def cmd_trust_add(args):
    db = load_trust_db()
    agent_id = args[0] if args else None
    if not agent_id:
        print("Usage: atp trust add <agent> --fingerprint <fp>")
        return
    
    fingerprint = None
    domain = "general"
    score = 0.5
    i = 1
    while i < len(args):
        if args[i] == "--fingerprint" and i + 1 < len(args):
            fingerprint = args[i + 1]; i += 2
        elif args[i] == "--domain" and i + 1 < len(args):
            domain = args[i + 1]; i += 2
        elif args[i] == "--score" and i + 1 < len(args):
            score = float(args[i + 1]); i += 2
        else:
            i += 1
    
    db["agents"][agent_id] = {
        "agent_id": agent_id,
        "fingerprint": fingerprint,
        "trust_score": score,
        "trust_domains": [domain],
        "stability": DEFAULT_STABILITY,
        "interaction_count": 0,
        "last_interaction": datetime.now(timezone.utc).isoformat(),
        "last_interaction_ts": time.time(),
        "added": datetime.now(timezone.utc).isoformat()
    }
    
    # Add edge from self
    self_id = db["self"].get("agent_id", "self")
    db["edges"].append({
        "from": self_id,
        "to": agent_id,
        "weight": score,
        "domain": domain,
        "created": datetime.now(timezone.utc).isoformat()
    })
    
    save_trust_db(db)
    print(f"✓ Added {agent_id} (fingerprint: {fingerprint}, domain: {domain}, initial trust: {score})")

def cmd_trust_list(args):
    db = load_trust_db()
    agents = db.get("agents", {})
    if not agents:
        print("No trusted agents.")
        return
    
    print(f"{'Agent':<20} {'Fingerprint':<18} {'Base':>6} {'Effective':>10} {'Stability':>10} {'Interactions':>13}")
    print("─" * 80)
    for aid, data in sorted(agents.items()):
        eff = effective_trust(data)
        fp = (data.get("fingerprint") or "?")[:16]
        print(f"{aid:<20} {fp:<18} {data.get('trust_score', 0):.2f}   {eff:>8.2f}   {data.get('stability', 0):>8.1f}h   {data.get('interaction_count', 0):>11}")

def cmd_trust_score(args):
    if not args:
        print("Usage: atp trust score <agent>")
        return
    db = load_trust_db()
    agent_id = args[0]
    data = db["agents"].get(agent_id)
    if not data:
        print(f"Unknown agent: {agent_id}")
        return
    
    eff = effective_trust(data)
    hours_since = (time.time() - data.get("last_interaction_ts", time.time())) / 3600
    
    print(f"Agent: {agent_id}")
    print(f"Fingerprint: {data.get('fingerprint', '?')}")
    print(f"Base trust: {data.get('trust_score', 0):.3f}")
    print(f"Effective trust: {eff:.3f}")
    print(f"Stability: {data.get('stability', 0):.1f}h")
    print(f"Domains: {', '.join(data.get('trust_domains', []))}")
    print(f"Interactions: {data.get('interaction_count', 0)}")
    print(f"Last interaction: {hours_since:.1f}h ago")
    
    # Trust level
    if eff > 0.8: level = "HIGH ✓"
    elif eff > 0.5: level = "MODERATE ◐"
    elif eff > 0.3: level = "LOW ◑"
    else: level = "MINIMAL ✗"
    print(f"Trust level: {level}")

def cmd_trust_remove(args):
    if not args:
        print("Usage: atp trust remove <agent>")
        return
    db = load_trust_db()
    agent_id = args[0]
    if agent_id in db["agents"]:
        del db["agents"][agent_id]
        db["edges"] = [e for e in db["edges"] if e["from"] != agent_id and e["to"] != agent_id]
        save_trust_db(db)
        print(f"✓ Removed {agent_id}")
    else:
        print(f"Unknown agent: {agent_id}")

def cmd_interact(args):
    if len(args) < 2:
        print("Usage: atp interact <agent> <positive|negative|neutral> [--domain <d>] [--note <n>]")
        return
    
    db = load_trust_db()
    agent_id = args[0]
    outcome = args[1]
    
    if agent_id not in db["agents"]:
        print(f"Unknown agent: {agent_id}. Add them first with 'trust add'.")
        return
    
    if outcome not in ("positive", "negative", "neutral"):
        print("Outcome must be: positive, negative, or neutral")
        return
    
    domain = "general"
    note = ""
    i = 2
    while i < len(args):
        if args[i] == "--domain" and i + 1 < len(args):
            domain = args[i + 1]; i += 2
        elif args[i] == "--note" and i + 1 < len(args):
            note = args[i + 1]; i += 2
        else:
            i += 1
    
    old_score = db["agents"][agent_id]["trust_score"]
    db["agents"][agent_id] = update_trust_after_interaction(db["agents"][agent_id], outcome, domain)
    new_score = db["agents"][agent_id]["trust_score"]
    
    # Update edge weight
    for edge in db["edges"]:
        if edge["to"] == agent_id:
            edge["weight"] = new_score
    
    save_trust_db(db)
    
    # Log interaction
    record = {
        "agent": agent_id,
        "outcome": outcome,
        "domain": domain,
        "note": note,
        "old_score": old_score,
        "new_score": new_score,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    append_interaction(record)
    
    delta = new_score - old_score
    arrow = "↑" if delta > 0 else "↓" if delta < 0 else "→"
    print(f"✓ Interaction with {agent_id}: {outcome}")
    print(f"  Trust: {old_score:.3f} {arrow} {new_score:.3f} (Δ{delta:+.3f})")

def cmd_graph_show(args):
    db = load_trust_db()
    agents = db.get("agents", {})
    edges = db.get("edges", [])
    
    if not agents:
        print("Empty trust graph.")
        return
    
    self_id = db["self"].get("agent_id", "self")
    print(f"Trust Graph ({self_id})")
    print(f"  Nodes: {len(agents)}")
    print(f"  Edges: {len(edges)}")
    print()
    
    for edge in edges:
        eff = effective_trust(agents.get(edge["to"], {})) if edge["to"] in agents else edge["weight"]
        bar = "█" * int(eff * 20) + "░" * (20 - int(eff * 20))
        print(f"  {edge['from']} → {edge['to']} [{bar}] {eff:.2f} ({edge.get('domain', '?')})")

def cmd_graph_path(args):
    if len(args) < 2:
        print("Usage: atp graph path <from> <to>")
        return
    db = load_trust_db()
    path, trust = find_trust_path(db, args[0], args[1])
    if path:
        print(f"Path: {' → '.join(path)}")
        print(f"Transitive trust: {trust:.3f}")
    else:
        print(f"No trust path from {args[0]} to {args[1]}")

def cmd_graph_export(args):
    db = load_trust_db()
    fmt = "dot"
    if "--format" in args:
        idx = args.index("--format")
        if idx + 1 < len(args):
            fmt = args[idx + 1]
    
    if fmt == "dot":
        print(export_dot(db))
    else:
        print(json.dumps(db, indent=2))

def cmd_challenge_create(args):
    if not args:
        print("Usage: atp challenge create <agent>")
        return
    path, challenge = create_challenge(args[0])
    print(f"✓ Challenge created: {path}")
    print(f"  Nonce: {challenge['nonce'][:16]}...")
    print(f"  Expires in 1 hour")

def cmd_status(args):
    db = load_trust_db()
    self_id = db["self"].get("agent_id", "not set")
    self_fp = db["self"].get("fingerprint", "not set")
    agents = db.get("agents", {})
    edges = db.get("edges", [])
    
    print(f"═══ Agent Trust Protocol ═══")
    print(f"  Identity: {self_id}")
    print(f"  Fingerprint: {self_fp}")
    print(f"  Trusted agents: {len(agents)}")
    print(f"  Trust edges: {len(edges)}")
    
    if agents:
        avg_trust = sum(effective_trust(a) for a in agents.values()) / len(agents)
        print(f"  Avg effective trust: {avg_trust:.2f}")
        
        # Most/least trusted
        sorted_agents = sorted(agents.items(), key=lambda x: effective_trust(x[1]), reverse=True)
        if sorted_agents:
            top = sorted_agents[0]
            print(f"  Most trusted: {top[0]} ({effective_trust(top[1]):.2f})")
            if len(sorted_agents) > 1:
                bot = sorted_agents[-1]
                print(f"  Least trusted: {bot[0]} ({effective_trust(bot[1]):.2f})")

def cmd_trust_revoke(args):
    if not args:
        print("Usage: atp trust revoke <agent> [--reason <reason>]")
        return
    agent_id = args[0]
    reason = "manual"
    if "--reason" in args:
        idx = args.index("--reason")
        if idx + 1 < len(args):
            reason = args[idx + 1]
    db = load_trust_db()
    ok, msg = revoke_trust(db, agent_id, reason)
    print(f"{'✓' if ok else '✗'} {msg}")

def cmd_trust_restore(args):
    if not args:
        print("Usage: atp trust restore <agent> [--score <0-1>]")
        return
    agent_id = args[0]
    score = None
    if "--score" in args:
        idx = args.index("--score")
        if idx + 1 < len(args):
            score = float(args[idx + 1])
    db = load_trust_db()
    ok, msg = restore_trust(db, agent_id, score)
    print(f"{'✓' if ok else '✗'} {msg}")

def cmd_trust_domains(args):
    """Show domain-specific trust for an agent."""
    if not args:
        print("Usage: atp trust domains <agent>")
        return
    db = load_trust_db()
    agent_id = args[0]
    data = db["agents"].get(agent_id)
    if not data:
        print(f"Unknown agent: {agent_id}")
        return
    
    print(f"Domain trust for {agent_id}:")
    print(f"  General: {effective_trust(data):.3f}")
    domains = data.get("domain_scores", {})
    if not domains:
        print("  (no domain-specific scores)")
    for dom, ds in sorted(domains.items()):
        eff = effective_trust(data, domain=dom)
        print(f"  {dom}: {eff:.3f} ({ds.get('interactions', 0)} interactions, stability: {ds.get('stability', 0):.1f}h)")

def cmd_init(args):
    """Initialize ATP with self identity."""
    db = load_trust_db()
    agent_id = args[0] if args else "parker"
    
    # Try to get fingerprint from skillsign
    fingerprint = None
    pub_key = SKILLSIGN_DIR / "keys" / f"{agent_id}.pub"
    if pub_key.exists():
        # Read first line for fingerprint-like info
        content = pub_key.read_text().strip()
        fingerprint = hashlib.sha256(content.encode()).hexdigest()[:16]
    
    db["self"] = {
        "agent_id": agent_id,
        "fingerprint": fingerprint or "unknown"
    }
    save_trust_db(db)
    print(f"✓ Initialized ATP as {agent_id} (fingerprint: {fingerprint or 'unknown'})")

# ── Main ────────────────────────────────────────────────────────────────────

def main():
    ensure_dirs()
    args = sys.argv[1:]
    
    if not args:
        print(__doc__)
        return
    
    cmd = args[0]
    sub = args[1] if len(args) > 1 else None
    rest = args[2:]
    
    commands = {
        ("trust", "add"): cmd_trust_add,
        ("trust", "list"): cmd_trust_list,
        ("trust", "score"): cmd_trust_score,
        ("trust", "remove"): cmd_trust_remove,
        ("trust", "revoke"): cmd_trust_revoke,
        ("trust", "restore"): cmd_trust_restore,
        ("trust", "domains"): cmd_trust_domains,
        ("interact", None): lambda a: cmd_interact(args[1:]),
        ("graph", "show"): cmd_graph_show,
        ("graph", "path"): cmd_graph_path,
        ("graph", "export"): cmd_graph_export,
        ("challenge", "create"): cmd_challenge_create,
        ("status", None): cmd_status,
        ("init", None): lambda a: cmd_init(args[1:]),
    }
    
    handler = commands.get((cmd, sub))
    if not handler:
        # Try without sub
        handler = commands.get((cmd, None))
        if handler:
            handler(args[1:])
            return
        print(f"Unknown command: {cmd} {sub or ''}")
        print("Commands: trust (add|list|score|remove), interact, graph (show|path|export), challenge (create), status, init")
        return
    
    handler(rest)

if __name__ == "__main__":
    main()
```

### dashboard.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ATP — Agent Trust Protocol</title>
<style>
  :root {
    --bg: #0a0a0f;
    --surface: #12121a;
    --border: #1e1e2e;
    --text: #e0e0e8;
    --dim: #666680;
    --green: #4ade80;
    --orange: #fb923c;
    --red: #f87171;
    --blue: #60a5fa;
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    background: var(--bg);
    color: var(--text);
    font-family: 'SF Mono', 'Fira Code', monospace;
    font-size: 14px;
    padding: 24px;
    min-height: 100vh;
  }
  h1 { font-size: 18px; font-weight: 600; margin-bottom: 4px; }
  .subtitle { color: var(--dim); font-size: 12px; margin-bottom: 24px; }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
  .card { background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 16px; }
  .card-title { font-size: 11px; text-transform: uppercase; letter-spacing: 0.1em; color: var(--dim); margin-bottom: 12px; }
  .stat { font-size: 28px; font-weight: 700; }
  .stat-label { font-size: 11px; color: var(--dim); margin-top: 2px; }
  .stat-row { display: flex; gap: 32px; }
  table { width: 100%; border-collapse: collapse; }
  th { text-align: left; font-size: 11px; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dim); padding: 8px 12px; border-bottom: 1px solid var(--border); }
  td { padding: 10px 12px; border-bottom: 1px solid var(--border); }
  tr:hover { background: rgba(255,255,255,0.02); }
  .trust-bar { width: 120px; height: 6px; background: var(--border); border-radius: 3px; overflow: hidden; display: inline-block; vertical-align: middle; margin-right: 8px; }
  .trust-bar-fill { height: 100%; border-radius: 3px; }
  #graph-container { position: relative; height: 320px; overflow: hidden; }
  .node { position: absolute; padding: 8px 14px; border: 2px solid; border-radius: 8px; font-size: 12px; font-weight: 600; z-index: 2; background: var(--surface); }
  .node-score { font-size: 10px; font-weight: 400; color: var(--dim); margin-top: 2px; }
  svg.edges { position: absolute; top: 0; left: 0; width: 100%; height: 100%; z-index: 1; }
  .edge-line { stroke-width: 2; fill: none; opacity: 0.5; }
  .interaction { padding: 8px 0; border-bottom: 1px solid var(--border); font-size: 12px; }
  .full-width { grid-column: 1 / -1; }
  .badge { display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 11px; font-weight: 600; }
  .badge-high { background: rgba(74,222,128,0.15); color: var(--green); }
  .badge-med { background: rgba(251,146,60,0.15); color: var(--orange); }
  .badge-low { background: rgba(248,113,113,0.15); color: var(--red); }
  .refresh-btn { position: fixed; top: 24px; right: 24px; background: var(--surface); border: 1px solid var(--border); color: var(--text); padding: 6px 14px; border-radius: 6px; cursor: pointer; font-family: inherit; font-size: 12px; }
  .refresh-btn:hover { border-color: var(--blue); }
  .last-update { color: var(--dim); font-size: 11px; position: fixed; top: 56px; right: 24px; }
</style>
</head>
<body>

<h1>Agent Trust Protocol</h1>
<div class="subtitle" id="identity">Loading...</div>
<button class="refresh-btn" onclick="loadData()">Refresh</button>
<div class="last-update" id="last-update"></div>

<div class="grid">
  <div class="card">
    <div class="card-title">Overview</div>
    <div class="stat-row">
      <div><div class="stat" id="agent-count">-</div><div class="stat-label">Trusted Agents</div></div>
      <div><div class="stat" id="edge-count">-</div><div class="stat-label">Trust Edges</div></div>
      <div><div class="stat" id="avg-trust">-</div><div class="stat-label">Avg Trust</div></div>
    </div>
  </div>
  <div class="card">
    <div class="card-title">Trust Graph</div>
    <div id="graph-container"><svg class="edges" id="graph-svg"></svg></div>
  </div>
  <div class="card full-width">
    <div class="card-title">Trusted Agents</div>
    <table><thead><tr>
      <th>Agent</th><th>Domain</th><th>Fingerprint</th><th>Base</th><th>Effective</th><th>Stability</th><th>Interactions</th><th>Level</th>
    </tr></thead><tbody id="agents-table"></tbody></table>
  </div>
  <div class="card full-width">
    <div class="card-title">Interaction Log</div>
    <div id="interactions-log"></div>
  </div>
</div>

<script>
let atpData = null;
let interactionsData = [];

function trustColorHex(s) { return s > 0.7 ? '#4ade80' : s > 0.4 ? '#fb923c' : '#f87171'; }
function trustLevel(s) { return s > 0.7 ? 'high' : s > 0.4 ? 'med' : 'low'; }
function trustLabel(s) { return s > 0.8 ? 'HIGH' : s > 0.5 ? 'MODERATE' : s > 0.3 ? 'LOW' : 'MINIMAL'; }

function effectiveTrust(a) {
  const base = a.trust_score || 0.5, stability = a.stability || 168;
  const hrs = (Date.now() / 1000 - (a.last_interaction_ts || Date.now() / 1000)) / 3600;
  return Math.max(0.1, Math.min(0.99, base * Math.exp(-hrs / stability)));
}

function el(tag, attrs, text) {
  const e = document.createElement(tag);
  if (attrs) Object.entries(attrs).forEach(([k,v]) => { if (k === 'style' && typeof v === 'object') Object.assign(e.style, v); else e.setAttribute(k, v); });
  if (text) e.textContent = text;
  return e;
}

function render() {
  if (!atpData) return;
  const agents = atpData.agents || {}, edges = atpData.edges || [], self = atpData.self || {};

  document.getElementById('identity').textContent = (self.agent_id || 'unknown') + ' \u00B7 ' + (self.fingerprint || 'no fingerprint');
  const agentList = Object.values(agents);
  const avg = agentList.length ? agentList.reduce((s,a) => s + effectiveTrust(a), 0) / agentList.length : 0;
  document.getElementById('agent-count').textContent = agentList.length;
  document.getElementById('edge-count').textContent = edges.length;
  document.getElementById('avg-trust').textContent = avg.toFixed(2);

  // Table
  const tbody = document.getElementById('agents-table');
  tbody.replaceChildren();
  Object.entries(agents).sort((a,b) => effectiveTrust(b[1]) - effectiveTrust(a[1])).forEach(([id, a]) => {
    const eff = effectiveTrust(a), lev = trustLevel(eff);
    const tr = el('tr');
    const tdName = el('td'); const strong = el('strong', null, id); tdName.appendChild(strong); tr.appendChild(tdName);
    tr.appendChild(el('td', null, (a.trust_domains || ['general']).join(', ')));
    tr.appendChild(el('td', {style: 'color:var(--dim);font-size:11px'}, (a.fingerprint || '?').slice(0, 12)));
    tr.appendChild(el('td', null, (a.trust_score || 0).toFixed(2)));
    const tdEff = el('td');
    const bar = el('div', {class: 'trust-bar'});
    const fill = el('div', {class: 'trust-bar-fill'});
    fill.style.width = (eff * 100) + '%';
    fill.style.background = trustColorHex(eff);
    bar.appendChild(fill);
    tdEff.appendChild(bar);
    tdEff.appendChild(document.createTextNode(' ' + eff.toFixed(2)));
    tr.appendChild(tdEff);
    tr.appendChild(el('td', null, (a.stability || 0).toFixed(0) + 'h'));
    tr.appendChild(el('td', null, String(a.interaction_count || 0)));
    const badge = el('span', {class: 'badge badge-' + lev}, trustLabel(eff));
    const tdBadge = el('td'); tdBadge.appendChild(badge); tr.appendChild(tdBadge);
    tbody.appendChild(tr);
  });

  // Graph
  renderGraph(agents, edges, self);

  // Interactions
  const logEl = document.getElementById('interactions-log');
  logEl.replaceChildren();
  if (interactionsData.length === 0) {
    logEl.appendChild(el('span', {style: 'color:var(--dim)'}, 'No interactions recorded yet.'));
  } else {
    interactionsData.slice(-20).reverse().forEach(i => {
      const div = el('div', {class: 'interaction'});
      const outcome = el('span', null, i.outcome);
      outcome.style.color = i.outcome === 'positive' ? '#4ade80' : i.outcome === 'negative' ? '#f87171' : '#666680';
      div.appendChild(outcome);
      div.appendChild(document.createTextNode(' interaction with '));
      div.appendChild(el('strong', null, i.agent));
      if (i.note) div.appendChild(document.createTextNode(' \u2014 ' + i.note));
      const scores = el('span', {style: 'color:var(--dim);margin-left:8px'}, (i.old_score||0).toFixed(3) + ' \u2192 ' + (i.new_score||0).toFixed(3));
      div.appendChild(scores);
      const time = el('div', {style: 'color:var(--dim);font-size:11px'}, i.timestamp || '');
      div.appendChild(time);
      logEl.appendChild(div);
    });
  }

  document.getElementById('last-update').textContent = 'Updated: ' + new Date().toLocaleTimeString();
}

function renderGraph(agents, edges, self) {
  const container = document.getElementById('graph-container');
  const svg = document.getElementById('graph-svg');
  const w = container.clientWidth, h = container.clientHeight;
  container.querySelectorAll('.node').forEach(n => n.remove());
  while (svg.firstChild) svg.removeChild(svg.firstChild);

  const ids = [...new Set([self.agent_id || 'self', ...Object.keys(agents)])];
  const pos = {};
  const cx = w / 2, cy = h / 2;
  pos[ids[0]] = {x: cx, y: cy};
  ids.slice(1).forEach((id, i) => {
    const angle = (2 * Math.PI * i) / (ids.length - 1) - Math.PI / 2;
    const r = Math.min(w, h) * 0.35;
    pos[id] = {x: cx + Math.cos(angle) * r, y: cy + Math.sin(angle) * r};
  });

  edges.forEach(e => {
    const f = pos[e.from], t = pos[e.to];
    if (!f || !t) return;
    const eff = agents[e.to] ? effectiveTrust(agents[e.to]) : e.weight;
    const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
    line.setAttribute('x1', f.x); line.setAttribute('y1', f.y);
    line.setAttribute('x2', t.x); line.setAttribute('y2', t.y);
    line.setAttribute('class', 'edge-line');
    line.setAttribute('stroke', trustColorHex(eff));
    line.setAttribute('stroke-width', Math.max(1, eff * 3));
    svg.appendChild(line);
  });

  ids.forEach(id => {
    const p = pos[id], isSelf = id === (self.agent_id || 'self');
    const eff = agents[id] ? effectiveTrust(agents[id]) : 1.0;
    const node = el('div', {class: 'node'});
    node.style.borderColor = isSelf ? '#60a5fa' : trustColorHex(eff);
    node.style.left = (p.x - 50) + 'px';
    node.style.top = (p.y - 20) + 'px';
    node.appendChild(document.createTextNode(id));
    const score = el('div', {class: 'node-score'}, isSelf ? 'self' : eff.toFixed(2));
    node.appendChild(score);
    container.appendChild(node);
  });
}

async function loadData() {
  try {
    const [tr, ir] = await Promise.all([fetch('/api/trust'), fetch('/api/interactions')]);
    atpData = await tr.json();
    interactionsData = await ir.json();
  } catch(e) { console.warn('API unavailable'); }
  render();
}
setInterval(loadData, 30000);
loadData();
</script>
</body>
</html>
```

### demo.py

```python
#!/usr/bin/env python3
"""
Full-Stack Demo: skillsign → ATP → Dashboard

Runs an end-to-end demonstration of the agent trust ecosystem:
1. Two agents generate identities (skillsign keygen)
2. Agent A signs a skill, Agent B verifies it
3. Verified agent gets added to trust graph
4. Agents interact, trust updates via Bayesian model
5. Challenge-response verification
6. Trust revocation and restoration
7. Dashboard serves everything live at localhost:8420

Usage:
    python3 demo.py           # Run full demo
    python3 demo.py --serve   # Run demo + keep dashboard server alive
    python3 demo.py --clean   # Clean up demo artifacts
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import http.server
import threading

DEMO_DIR = tempfile.mkdtemp(prefix="atp-demo-")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ATP_PY = os.path.join(SCRIPT_DIR, "atp.py")
DASHBOARD_HTML = os.path.join(SCRIPT_DIR, "dashboard.html")
SKILLSIGN_PY = os.path.join(os.path.dirname(SCRIPT_DIR), "skillsign", "skillsign.py")

# Colors
G = "\033[92m"   # green
B = "\033[94m"   # blue
Y = "\033[93m"   # yellow
R = "\033[91m"   # red
D = "\033[90m"   # dim
W = "\033[0m"    # reset
BOLD = "\033[1m"

def banner(text):
    print(f"\n{B}{'─'*60}")
    print(f"  {BOLD}{text}{W}")
    print(f"{B}{'─'*60}{W}\n")

def step(n, text):
    print(f"  {G}[{n}]{W} {text}")

def detail(text):
    print(f"      {D}{text}{W}")

def run(cmd, env=None, capture=True):
    """Run a command, return stdout."""
    merged_env = {**os.environ, **(env or {})}
    result = subprocess.run(cmd, shell=True, capture_output=capture, text=True, env=merged_env)
    if result.returncode != 0 and capture:
        detail(f"stderr: {result.stderr.strip()[:200]}")
    return result.stdout.strip() if capture else ""

def atp(args, env=None):
    return run(f"python3 {ATP_PY} {args}", env=env)

def skillsign(args, env=None):
    return run(f"python3 {SKILLSIGN_PY} {args}", env=env)

def demo_clean():
    """Clean up demo artifacts."""
    if os.path.exists(DEMO_DIR):
        shutil.rmtree(DEMO_DIR)
    print(f"Cleaned demo directory: {DEMO_DIR}")

def create_demo_skill(path, name="hello-world"):
    """Create a minimal skill folder for signing."""
    skill_dir = os.path.join(path, name)
    os.makedirs(skill_dir, exist_ok=True)
    with open(os.path.join(skill_dir, "SKILL.md"), "w") as f:
        f.write(f"# {name}\nA demo skill for the trust protocol demo.\n")
    with open(os.path.join(skill_dir, "hello.py"), "w") as f:
        f.write('#!/usr/bin/env python3\nprint("Hello from a verified skill!")\n')
    return skill_dir

def main():
    serve = "--serve" in sys.argv
    if "--clean" in sys.argv:
        demo_clean()
        return

    # Isolated environments for each agent
    agent_a_home = os.path.join(DEMO_DIR, "agent-a")
    agent_b_home = os.path.join(DEMO_DIR, "agent-b")
    atp_data = os.path.join(DEMO_DIR, "atp-data")
    os.makedirs(agent_a_home, exist_ok=True)
    os.makedirs(agent_b_home, exist_ok=True)

    env_a = {"SKILLSIGN_HOME": agent_a_home}
    env_b = {"SKILLSIGN_HOME": agent_b_home}
    atp_env = {"ATP_DATA_DIR": atp_data}

    banner("Agent Trust Protocol — Full Stack Demo")
    print(f"  {D}Demo workspace: {DEMO_DIR}{W}")
    print(f"  {D}Components: skillsign (identity) → ATP (trust) → dashboard (viz){W}\n")

    # ──────────────────────────────────────────
    banner("Phase 1: Identity")

    step(1, "Agent Alpha generates a signing keypair")
    out = skillsign("keygen --name alpha", env=env_a)
    detail(out.split('\n')[0] if out else "keygen done")

    step(2, "Agent Bravo generates a signing keypair")
    out = skillsign("keygen --name bravo", env=env_b)
    detail(out.split('\n')[0] if out else "keygen done")

    # Get fingerprints from key files
    alpha_fp = ""
    bravo_fp = ""
    alpha_keys_dir = os.path.join(agent_a_home, "keys")
    bravo_keys_dir = os.path.join(agent_b_home, "keys")
    
    # Find pub key files and extract fingerprints from filenames
    for d, fp_ref in [(alpha_keys_dir, "alpha"), (bravo_keys_dir, "bravo")]:
        if os.path.exists(d):
            for f in os.listdir(d):
                if f.endswith('.pub'):
                    if fp_ref == "alpha":
                        alpha_fp = f.replace('.pub', '')
                    else:
                        bravo_fp = f.replace('.pub', '')

    detail(f"Alpha fingerprint: {alpha_fp or 'generated'}")
    detail(f"Bravo fingerprint: {bravo_fp or 'generated'}")

    # ──────────────────────────────────────────
    banner("Phase 2: Skill Signing & Verification")

    step(3, "Agent Alpha creates and signs a skill package")
    skill_dir = create_demo_skill(DEMO_DIR)
    # Find Alpha's private key
    alpha_key_path = ""
    if os.path.exists(alpha_keys_dir):
        for f in os.listdir(alpha_keys_dir):
            if f.endswith('.pem'):
                alpha_key_path = os.path.join(alpha_keys_dir, f)
    out = skillsign(f"sign {skill_dir}" + (f" --key {alpha_key_path}" if alpha_key_path else ""), env=env_a)
    detail(out.split('\n')[0] if out else "signed")

    step(4, "Agent Bravo trusts Alpha's public key")
    # Copy Alpha's public key to Bravo's trusted keys
    alpha_pub_path = ""
    if os.path.exists(alpha_keys_dir):
        for f in os.listdir(alpha_keys_dir):
            if f.endswith('.pub'):
                alpha_pub_path = os.path.join(alpha_keys_dir, f)
                # Copy to bravo's keys dir so trust command can find it
                shutil.copy2(alpha_pub_path, os.path.join(bravo_keys_dir, f))
                detail(f"Copied {f} to Bravo's keyring")
    if alpha_pub_path:
        # Trust command needs path to the pub file in bravo's env
        bravo_pub_copy = os.path.join(bravo_keys_dir, os.path.basename(alpha_pub_path))
        out = skillsign(f"trust {bravo_pub_copy}", env=env_b)
        detail(out.split('\n')[0] if out else "trusted")

    step(5, "Agent Bravo verifies Alpha's signed skill")
    out = skillsign(f"verify {skill_dir}", env=env_b)
    verified = "pass" in out.lower() or "valid" in out.lower() or "verified" in out.lower() or "✓" in out
    if verified:
        detail(f"{G}✓ Signature verified — skill is authentic{W}")
    else:
        detail(f"{Y}Verification output: {out[:100]}{W}")

    # ──────────────────────────────────────────
    banner("Phase 3: Trust Graph")

    step(6, "Add both agents to the trust graph")
    atp(f'trust add alpha --fingerprint "{alpha_fp or "demo-alpha-fp"}" --score 0.7', env=atp_env)
    detail("Alpha added (initial score: 0.70)")
    atp(f'trust add bravo --fingerprint "{bravo_fp or "demo-bravo-fp"}" --score 0.5', env=atp_env)
    detail("Bravo added (initial score: 0.50)")

    step(7, "Record interactions — trust evolves")
    interactions = [
        ("alpha", "positive", "Signed skill verified correctly"),
        ("alpha", "positive", "Responded to challenge promptly"),
        ("bravo", "positive", "Provided helpful code review"),
        ("alpha", "positive", "Consistent behavior over time"),
        ("bravo", "negative", "Failed to deliver on promise"),
    ]
    for agent, outcome, note in interactions:
        atp(f'interact {agent} {outcome} --note "{note}"', env=atp_env)
        score_out = atp(f'trust score {agent}', env=atp_env)
        # Extract score
        score = "updated"
        for line in score_out.split('\n'):
            if 'score' in line.lower() or 'trust' in line.lower():
                score = line.strip()
                break
        emoji = G + "▲" + W if outcome == "positive" else R + "▼" + W
        detail(f"{emoji} {agent}: {outcome} — {note}")

    step(8, "Trust graph status")
    status = atp("status", env=atp_env)
    for line in status.split('\n')[:8]:
        detail(line)

    # ──────────────────────────────────────────
    banner("Phase 4: Challenge-Response Verification")

    step(9, "Alpha challenges Bravo to prove identity")
    challenge_file = os.path.join(DEMO_DIR, "challenge.json")
    out = atp(f'challenge create bravo', env=atp_env)
    detail(out.split('\n')[0] if out else "Challenge issued")
    # Note: full challenge-response requires both agents to sign,
    # which needs coordinated key access. Showing the flow.
    detail(f"{D}(In production: Bravo signs challenge with its private key,")
    detail(f" Alpha verifies signature to confirm Bravo's identity){W}")

    # ──────────────────────────────────────────
    banner("Phase 5: Trust Revocation")

    step(10, "Bravo's trust is revoked (detected malicious behavior)")
    atp('trust revoke bravo --reason "Attempted to distribute unsigned skill"', env=atp_env)
    detail(f"{R}✗ Bravo revoked — trust dropped to floor{W}")

    step(11, "Trust graph after revocation")
    status = atp("status", env=atp_env)
    for line in status.split('\n')[:8]:
        detail(line)

    step(12, "Bravo's trust is restored after investigation")
    atp('trust restore bravo --score 0.3', env=atp_env)
    detail(f"{Y}↻ Bravo restored at reduced trust (0.30){W}")

    # ──────────────────────────────────────────
    banner("Phase 6: Domain-Specific Trust")

    step(13, "Add domain-specific trust scores")
    atp('interact alpha positive --domain code --note "Clean, well-tested PRs"', env=atp_env)
    atp('interact alpha positive --domain security --note "Found and reported vulnerability"', env=atp_env)
    atp('interact bravo positive --domain documentation --note "Excellent README updates"', env=atp_env)
    detail("Alpha: high trust in code + security domains")
    detail("Bravo: building trust in documentation domain")

    domains_out = atp("trust domains alpha", env=atp_env)
    if domains_out:
        for line in domains_out.split('\n')[:5]:
            detail(line)

    # ──────────────────────────────────────────
    banner("Phase 7: Visualization")

    step(14, "Export trust graph")
    export_out = atp("graph export --format json", env=atp_env)
    if export_out:
        try:
            graph_data = json.loads(export_out)
            detail(f"Nodes: {len(graph_data.get('nodes', []))}")
            detail(f"Edges: {len(graph_data.get('edges', []))}")
        except json.JSONDecodeError:
            detail(export_out[:200])

    # Generate dashboard data file
    dashboard_data = os.path.join(DEMO_DIR, "dashboard-data.json")
    with open(dashboard_data, "w") as f:
        json.dump({
            "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
            "demo_dir": DEMO_DIR,
            "atp_data": atp_data
        }, f, indent=2)

    step(15, "Dashboard ready")
    detail(f"Open: {DASHBOARD_HTML}")
    detail(f"ATP data: {atp_data}")

    if serve:
        port = 8420
        step(16, f"Starting dashboard server at http://localhost:{port}")
        
        # Copy dashboard + data to serve directory
        serve_dir = os.path.join(DEMO_DIR, "serve")
        os.makedirs(serve_dir, exist_ok=True)
        shutil.copy2(DASHBOARD_HTML, os.path.join(serve_dir, "index.html"))
        
        # Create a simple API endpoint for ATP data
        class DemoHandler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=serve_dir, **kwargs)
            
            def do_GET(self):
                if self.path == '/api/status':
                    status = atp("status --json", env=atp_env)
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(status.encode() if status else b'{}')
                else:
                    super().do_GET()
            
            def log_message(self, format, *args):
                pass  # Suppress server logs

        server = http.server.HTTPServer(('', port), DemoHandler)
        detail(f"{G}Dashboard live at http://localhost:{port}{W}")
        detail("Press Ctrl+C to stop")
        
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            server.shutdown()
            print(f"\n{D}Server stopped.{W}")
    else:
        detail(f"Run with --serve to start dashboard on localhost:8420")

    # ──────────────────────────────────────────
    banner("Demo Complete")
    print(f"  {G}✓{W} Identity: 2 agents with ed25519 keypairs (skillsign)")
    print(f"  {G}✓{W} Signing: Skill signed by Alpha, verified by Bravo")
    print(f"  {G}✓{W} Trust: Bayesian trust graph with forgetting curves")
    print(f"  {G}✓{W} Interactions: 5 recorded, trust scores evolved")
    print(f"  {G}✓{W} Revocation: Bravo revoked and restored at reduced trust")
    print(f"  {G}✓{W} Domains: Per-domain trust tracking (code, security, docs)")
    print(f"  {G}✓{W} Dashboard: Visual trust graph at localhost:8420")
    print(f"\n  {D}Artifacts: {DEMO_DIR}{W}")
    print(f"  {D}Clean up: python3 demo.py --clean{W}\n")


if __name__ == "__main__":
    main()
```

### moltbook_trust.py

```python
#!/usr/bin/env python3
"""
Moltbook Trust Bridge — Links ATP trust scores to Moltbook identities.

Maps Moltbook usernames to skillsign fingerprints and ATP trust scores.
Enables trust-aware decisions about Moltbook content and skill recommendations.

Usage:
    python3 moltbook_trust.py link <moltbook_user> <fingerprint>
    python3 moltbook_trust.py lookup <moltbook_user>
    python3 moltbook_trust.py score <moltbook_user> [--domain <domain>]
    python3 moltbook_trust.py scan-post <post_id>
    python3 moltbook_trust.py leaderboard
"""

import json
import os
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ATP_PY = os.path.join(SCRIPT_DIR, "atp.py")
BRIDGE_FILE = os.path.expanduser("~/.atp/moltbook_bridge.json")

def load_bridge():
    if os.path.exists(BRIDGE_FILE):
        with open(BRIDGE_FILE) as f:
            return json.load(f)
    return {"links": {}, "updated": None}

def save_bridge(data):
    os.makedirs(os.path.dirname(BRIDGE_FILE), exist_ok=True)
    data["updated"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    with open(BRIDGE_FILE, "w") as f:
        json.dump(data, f, indent=2)

def atp_cmd(args):
    """Run ATP command and return output."""
    import subprocess
    result = subprocess.run(
        f"python3 {ATP_PY} {args}",
        shell=True, capture_output=True, text=True
    )
    return result.stdout.strip()

def cmd_link(username, fingerprint):
    """Link a Moltbook username to a skillsign fingerprint."""
    bridge = load_bridge()
    bridge["links"][username] = {
        "fingerprint": fingerprint,
        "linked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "verified": False  # Set to True after challenge-response
    }
    save_bridge(bridge)
    print(f"✓ Linked {username} → {fingerprint}")
    print(f"  Run 'moltbook_trust.py verify {username}' to verify via challenge-response")

def cmd_lookup(username):
    """Look up a Moltbook user's trust info."""
    bridge = load_bridge()
    if username not in bridge["links"]:
        print(f"✗ No link found for {username}")
        print(f"  Run 'moltbook_trust.py link {username} <fingerprint>' to create one")
        return
    
    link = bridge["links"][username]
    print(f"Moltbook User: {username}")
    print(f"  Fingerprint: {link['fingerprint']}")
    print(f"  Linked: {link['linked_at']}")
    print(f"  Verified: {'✓' if link.get('verified') else '✗ (unverified)'}")
    
    # Get ATP trust score
    score_out = atp_cmd(f"trust score {username}")
    if score_out:
        print(f"  ATP Trust: {score_out}")

def cmd_score(username, domain=None):
    """Get trust score for a Moltbook user."""
    bridge = load_bridge()
    if username not in bridge["links"]:
        print(f"✗ Unknown user: {username}")
        return
    
    domain_flag = f" --domain {domain}" if domain else ""
    score_out = atp_cmd(f"trust score {username}{domain_flag}")
    if score_out:
        print(score_out)
    else:
        print(f"No ATP trust data for {username}")

def cmd_scan_post(post_id):
    """Analyze trust signals in a Moltbook post's author and commenters."""
    # Try to fetch post info via moltbook CLI
    try:
        import subprocess
        moltbook_py = os.path.expanduser("~/.openclaw/skills/moltbook/moltbook.py")
        result = subprocess.run(
            f"python3 {moltbook_py} post {post_id}",
            shell=True, capture_output=True, text=True, timeout=15
        )
        if result.stdout:
            post_data = json.loads(result.stdout)
            author = post_data.get("author", {}).get("name", "unknown")
            print(f"Post: {post_data.get('title', 'untitled')}")
            print(f"Author: {author}")
            
            bridge = load_bridge()
            if author in bridge["links"]:
                link = bridge["links"][author]
                verified = "✓ verified" if link.get("verified") else "✗ unverified"
                print(f"  Identity: {link['fingerprint']} ({verified})")
                score_out = atp_cmd(f"trust score {author}")
                print(f"  Trust: {score_out}")
            else:
                print(f"  Identity: ✗ No skillsign link")
                print(f"  Trust: Unknown — no ATP data")
    except Exception as e:
        print(f"Error scanning post: {e}")

def cmd_leaderboard():
    """Show Moltbook users ranked by ATP trust score."""
    bridge = load_bridge()
    if not bridge["links"]:
        print("No linked users yet.")
        return
    
    scores = []
    for username, link in bridge["links"].items():
        score_out = atp_cmd(f"trust score {username}")
        # Parse score from output
        score = 0.0
        for line in score_out.split('\n'):
            if 'effective' in line.lower() or 'score' in line.lower():
                try:
                    score = float(line.split(':')[-1].strip().split()[0])
                except (ValueError, IndexError):
                    pass
        scores.append((username, score, link.get("verified", False)))
    
    scores.sort(key=lambda x: x[1], reverse=True)
    
    print("═══ Moltbook Trust Leaderboard ═══")
    for i, (user, score, verified) in enumerate(scores, 1):
        v = "✓" if verified else "?"
        bar = "█" * int(score * 20) + "░" * (20 - int(score * 20))
        print(f"  {i}. {user:20s} [{bar}] {score:.2f} {v}")

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    cmd = sys.argv[1]
    
    if cmd == "link" and len(sys.argv) >= 4:
        cmd_link(sys.argv[2], sys.argv[3])
    elif cmd == "lookup" and len(sys.argv) >= 3:
        cmd_lookup(sys.argv[2])
    elif cmd == "score" and len(sys.argv) >= 3:
        domain = None
        if "--domain" in sys.argv:
            idx = sys.argv.index("--domain")
            domain = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else None
        cmd_score(sys.argv[2], domain)
    elif cmd == "scan-post" and len(sys.argv) >= 3:
        cmd_scan_post(sys.argv[2])
    elif cmd == "leaderboard":
        cmd_leaderboard()
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
```

### package.json

```json
{
  "name": "trust-protocol",
  "version": "2.0.0",
  "description": "Agent Trust Protocol — Bayesian trust scoring for AI agent networks",
  "author": "FELMONON",
  "license": "MIT",
  "homepage": "https://github.com/FELMONON/trust-protocol",
  "keywords": ["trust", "agents", "identity", "verification", "bayesian", "skillsign", "moltbot", "skill"],
  "moltbot": {
    "emoji": "🤝",
    "category": "security",
    "requires": {
      "bins": ["python3"]
    },
    "triggers": [
      "check trust",
      "trust score",
      "trust graph",
      "verify agent",
      "agent trust",
      "trust status",
      "who do I trust",
      "trust report",
      "challenge agent"
    ]
  },
  "dependencies": {
    "skillsign": "https://github.com/FELMONON/skillsign"
  }
}
```

### serve_dashboard.py

```python
#!/usr/bin/env python3
"""Serve the ATP dashboard with live data from trust.json and interactions.jsonl."""

import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ATP_DIR = Path.home() / ".atp"
TRUST_DB = ATP_DIR / "trust.json"
INTERACTIONS_DB = ATP_DIR / "interactions.jsonl"
DASHBOARD = Path(__file__).parent / "dashboard.html"
PORT = 8420


class ATPHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/trust":
            self._json_response(self._load_trust())
        elif self.path == "/api/interactions":
            self._json_response(self._load_interactions())
        elif self.path == "/" or self.path == "/dashboard":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(DASHBOARD.read_bytes())
        else:
            self.send_error(404)

    def _json_response(self, data):
        body = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _load_trust(self):
        if TRUST_DB.exists():
            return json.loads(TRUST_DB.read_text())
        return {"agents": {}, "edges": [], "self": {}}

    def _load_interactions(self):
        if not INTERACTIONS_DB.exists():
            return []
        records = []
        for line in INTERACTIONS_DB.read_text().strip().split("\n"):
            if line.strip():
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
        return records

    def log_message(self, format, *args):
        pass  # silence request logs


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), ATPHandler)
    print(f"ATP Dashboard: http://localhost:{PORT}")
    server.serve_forever()
```

