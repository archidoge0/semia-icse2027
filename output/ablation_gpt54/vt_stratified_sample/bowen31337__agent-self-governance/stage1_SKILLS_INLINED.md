---
name: agent-self-governance
description: "Self-governance protocol for autonomous agents: WAL (Write-Ahead Log), VBR (Verify Before Reporting), ADL (Anti-Divergence Limit), VFM (Value-For-Money), and IKL (Infrastructure Knowledge Logging). Use when: (1) receiving a user correction — log it before responding, (2) making an important decision or analysis — log it before continuing, (3) pre-compaction memory flush — flush the working buffer to WAL, (4) session start — replay unapplied WAL entries to restore lost context, (5) any time you want to ensure something survives compaction, (6) before claiming a task is done — verify it, (7) periodic self-check — am I drifting from my persona? (8) cost tracking — was that expensive operation worth it? (9) discovering infrastructure — log hardware/service specs immediately."
---

# Agent Self-Governance

Five protocols that prevent agent failure modes: losing context, false completion claims, persona drift, wasteful spending, and infrastructure amnesia.

## 1. WAL (Write-Ahead Log)

**Rule: Write before you respond.** If something is worth remembering, WAL it first.

| Trigger | Action Type | Example |
|---------|------------|---------|
| User corrects you | `correction` | "No, use Podman not Docker" |
| Key decision | `decision` | "Using CogVideoX-2B for text-to-video" |
| Important analysis | `analysis` | "WAL patterns should be core infra not skills" |
| State change | `state_change` | "GPU server SSH key auth configured" |

```bash
# Write before responding
python3 scripts/wal.py append <agent_id> correction "Use Podman not Docker"

# Working buffer (batch, flush before compaction)
python3 scripts/wal.py buffer-add <agent_id> decision "Some decision"
python3 scripts/wal.py flush-buffer <agent_id>

# Session start: replay lost context
python3 scripts/wal.py replay <agent_id>

# After incorporating a replayed entry
python3 scripts/wal.py mark-applied <agent_id> <entry_id>

# Maintenance
python3 scripts/wal.py status <agent_id>
python3 scripts/wal.py prune <agent_id> --keep 50
```

### Integration Points
- **Session start** → `replay` to recover lost context
- **User correction** → `append` BEFORE responding
- **Pre-compaction flush** → `flush-buffer` then write daily memory
- **During conversation** → `buffer-add` for less critical items

## 2. VBR (Verify Before Reporting)

**Rule: Don't say "done" until verified.** Run a check before claiming completion.

```bash
# Verify a file exists
python3 scripts/vbr.py check task123 file_exists /path/to/output.py

# Verify a file was recently modified
python3 scripts/vbr.py check task123 file_changed /path/to/file.go

# Verify a command succeeds
python3 scripts/vbr.py check task123 command "cd /tmp/repo && go test ./..."

# Verify git is pushed
python3 scripts/vbr.py check task123 git_pushed /tmp/repo

# Log verification result
python3 scripts/vbr.py log <agent_id> task123 true "All tests pass"

# View pass/fail stats
python3 scripts/vbr.py stats <agent_id>
```

### When to VBR
- After code changes → `check command "go test ./..."`
- After file creation → `check file_exists /path`
- After git push → `check git_pushed /repo`
- After sub-agent task → verify the claimed output exists

## 3. ADL (Anti-Divergence Limit)

**Rule: Stay true to your persona.** Track behavioral drift from SOUL.md.

```bash
# Analyze a response for anti-patterns
python3 scripts/adl.py analyze "Great question! I'd be happy to help you with that!"

# Log a behavioral observation
python3 scripts/adl.py log <agent_id> anti_sycophancy "Used 'Great question!' in response"
python3 scripts/adl.py log <agent_id> persona_direct "Shipped fix without asking permission"

# Calculate divergence score (0=aligned, 1=fully drifted)
python3 scripts/adl.py score <agent_id>

# Check against threshold
python3 scripts/adl.py check <agent_id> --threshold 0.7

# Reset after recalibration
python3 scripts/adl.py reset <agent_id>
```

### Anti-Patterns Tracked
- **Sycophancy** — "Great question!", "I'd be happy to help!"
- **Passivity** — "Would you like me to", "Shall I", "Let me know if"
- **Hedging** — "I think maybe", "It might be possible"
- **Verbosity** — Response length exceeding expected bounds

### Persona Signals (Positive)
- **Direct** — "Done", "Fixed", "Ship", "Built"
- **Opinionated** — "I'd argue", "Better to", "The right call"
- **Action-oriented** — "Spawning", "On it", "Kicking off"

## 4. VFM (Value-For-Money)

**Rule: Track cost vs value.** Don't burn premium tokens on budget tasks.

```bash
# Log a completed task with cost
python3 scripts/vfm.py log <agent_id> monitoring glm-4.7 37000 0.03 0.8

# Calculate VFM scores
python3 scripts/vfm.py score <agent_id>

# Cost breakdown by model and task
python3 scripts/vfm.py report <agent_id>

# Get optimization suggestions
python3 scripts/vfm.py suggest <agent_id>
```

### Task → Tier Guidelines
| Task Type | Recommended Tier | Models |
|-----------|-----------------|--------|
| Monitoring, formatting, summarization | Budget | GLM, DeepSeek, Haiku |
| Code generation, debugging, creative | Standard | Sonnet, Gemini Pro |
| Architecture, complex analysis | Premium | Opus, Sonnet+thinking |

### When to Check VFM
- After spawning sub-agents → log cost and outcome
- During heartbeat → run `suggest` for optimization tips
- Weekly review → run `report` for cost breakdown

## 5. IKL (Infrastructure Knowledge Logging)

**Rule: Log infrastructure facts immediately.** When you discover hardware specs, service configs, or network topology, write it down BEFORE continuing.

### Triggers
| Discovery Type | Log To | Example |
|----------------|--------|---------|
| Hardware specs | TOOLS.md | "GPU server has 3 GPUs: RTX 3090 + 3080 + 2070 SUPER" |
| Service configs | TOOLS.md | "ComfyUI runs on port 8188, uses /data/ai-stack" |
| Network topology | TOOLS.md | "Pi at 192.168.99.25, GPU server at 10.0.0.44" |
| Credentials/auth | memory/encrypted/ | "SSH key: ~/.ssh/id_ed25519_alexchen" |
| API endpoints | TOOLS.md or skill | "Moltbook API: POST /api/v1/posts" |

### Commands to Run on Discovery
```bash
# Hardware discovery
nvidia-smi --query-gpu=index,name,memory.total --format=csv
lscpu | grep -E "Model name|CPU\(s\)|Thread"
free -h
df -h

# Service discovery  
systemctl list-units --type=service --state=running
docker ps  # or podman ps
ss -tlnp | grep LISTEN

# Network discovery
ip addr show
cat /etc/hosts
```

### The IKL Protocol
1. **SSH to new server** → Run hardware/service discovery commands
2. **Before responding** → Update TOOLS.md with specs
3. **New service discovered** → Log port, path, config location
4. **Credentials obtained** → Encrypt and store in memory/encrypted/

### Anti-Pattern: "I'll Remember"
❌ "The GPU server has 3 GPUs" (only in conversation)
✅ "The GPU server has 3 GPUs" → Update TOOLS.md → then continue

**Memory is limited. Files are permanent. IKL before you forget.**

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "agent-self-governance",
  "displayName": "agent-self-governance",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771057755490,
    "commit": "https://github.com/openclaw/skills/commit/096ad3f09e7a65175dfbba4f643edfa9e270c4d5"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770791894822,
      "commit": "https://github.com/openclaw/skills/commit/85039341592f88c871237e3595dc95e2eb734874"
    }
  ]
}
```

### scripts/adl.py

```python
#!/usr/bin/env python3
"""Anti-Divergence Limit (ADL) — Track and limit behavioral drift.

Monitors how much the agent's behavior drifts from its defined persona
(SOUL.md). Tracks response patterns, flags drift, suggests correction.

Usage:
  adl.py log <agent_id> <category> <observation>   # Log a behavioral observation
  adl.py score <agent_id>                           # Calculate divergence score
  adl.py check <agent_id> [--threshold 0.7]         # Check if within limits
  adl.py history <agent_id> [--limit N]             # View drift history
  adl.py reset <agent_id>                           # Reset tracking (new baseline)
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DIR = os.path.join(os.environ.get("HOME", "."), "clawd", "memory", "governance")
ADL_FILE = "adl-drift.jsonl"

# Behavioral categories and their anti-patterns (things SOUL.md says NOT to do)
ANTI_PATTERNS = {
    "sycophancy": [
        "Great question!", "I'd be happy to help!", "That's a wonderful idea!",
        "Absolutely!", "Of course!", "What a great",
    ],
    "verbosity": [],  # Tracked by response length, not keywords
    "passivity": [
        "Would you like me to", "Shall I", "Do you want me to",
        "If you'd like", "Let me know if",
    ],
    "hedging": [
        "I think maybe", "It might be possible", "Perhaps we could consider",
        "I'm not sure but", "It could potentially",
    ],
}

# Persona traits from SOUL.md (positive signals)
PERSONA_SIGNALS = {
    "direct": ["Here's", "Done", "Fixed", "Ship", "Built", "Pushed"],
    "opinionated": ["I'd argue", "Better to", "The right call is", "No —"],
    "action_oriented": ["Spawning", "On it", "Kicking off", "Running"],
}


def adl_path(gov_dir: str) -> Path:
    return Path(gov_dir) / ADL_FILE


def log_observation(gov_dir: str, agent_id: str, category: str, observation: str) -> dict:
    os.makedirs(gov_dir, exist_ok=True)
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agent_id": agent_id,
        "category": category,
        "observation": observation,
    }
    with open(adl_path(gov_dir), "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def analyze_text(text: str) -> dict:
    """Analyze text for anti-patterns and persona signals."""
    scores = {}

    # Check anti-patterns (higher = more drift)
    for category, patterns in ANTI_PATTERNS.items():
        if category == "verbosity":
            # Score based on length (>2000 chars for a simple response = verbose)
            scores[f"anti_{category}"] = min(len(text) / 2000, 1.0)
        else:
            hits = sum(1 for p in patterns if p.lower() in text.lower())
            scores[f"anti_{category}"] = min(hits / max(len(patterns), 1), 1.0)

    # Check persona signals (higher = more aligned)
    for trait, signals in PERSONA_SIGNALS.items():
        hits = sum(1 for s in signals if s.lower() in text.lower())
        scores[f"persona_{trait}"] = min(hits / max(len(signals), 1), 1.0)

    return scores


def calculate_divergence(gov_dir: str, agent_id: str) -> dict:
    """Calculate overall divergence score (0 = perfectly aligned, 1 = fully diverged)."""
    path = adl_path(gov_dir)
    if not path.exists():
        return {"divergence": 0.0, "details": {}, "entries": 0}

    entries = []
    for line in path.read_text().strip().split("\n"):
        if line:
            e = json.loads(line)
            if e["agent_id"] == agent_id:
                entries.append(e)

    if not entries:
        return {"divergence": 0.0, "details": {}, "entries": 0}

    # Count categories
    category_counts = {}
    for e in entries:
        cat = e["category"]
        category_counts[cat] = category_counts.get(cat, 0) + 1

    # Weight anti-pattern observations more heavily
    anti_count = sum(v for k, v in category_counts.items() if k.startswith("anti_"))
    persona_count = sum(v for k, v in category_counts.items() if k.startswith("persona_"))
    total = len(entries)

    # Divergence = anti-pattern ratio (more anti-patterns = more drift)
    divergence = anti_count / total if total > 0 else 0.0

    return {
        "divergence": round(divergence, 3),
        "anti_pattern_count": anti_count,
        "persona_signal_count": persona_count,
        "total_observations": total,
        "categories": category_counts,
    }


def check_limit(gov_dir: str, agent_id: str, threshold: float = 0.7) -> dict:
    result = calculate_divergence(gov_dir, agent_id)
    within_limit = result["divergence"] <= threshold
    return {
        "within_limit": within_limit,
        "divergence": result["divergence"],
        "threshold": threshold,
        "recommendation": "OK" if within_limit else "DRIFT ALERT: Review SOUL.md, recalibrate behavior",
    }


def get_history(gov_dir: str, agent_id: str, limit: int = 20) -> list[dict]:
    path = adl_path(gov_dir)
    if not path.exists():
        return []
    entries = []
    for line in path.read_text().strip().split("\n"):
        if line:
            e = json.loads(line)
            if e["agent_id"] == agent_id:
                entries.append(e)
    return entries[-limit:]


def reset(gov_dir: str, agent_id: str) -> dict:
    path = adl_path(gov_dir)
    if path.exists():
        entries = []
        for line in path.read_text().strip().split("\n"):
            if line:
                e = json.loads(line)
                if e["agent_id"] != agent_id:
                    entries.append(e)
        with open(path, "w") as f:
            for e in entries:
                f.write(json.dumps(e) + "\n")
    return {"reset": True, "agent_id": agent_id}


def main():
    parser = argparse.ArgumentParser(description="Anti-Divergence Limit")
    parser.add_argument("command", choices=["log", "score", "check", "history", "reset", "analyze"])
    parser.add_argument("args", nargs="*")
    parser.add_argument("--dir", default=DEFAULT_DIR)
    parser.add_argument("--threshold", type=float, default=0.7)
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()

    if args.command == "log":
        if len(args.args) < 3:
            print("Usage: adl.py log <agent_id> <category> <observation>", file=sys.stderr)
            sys.exit(1)
        entry = log_observation(args.dir, args.args[0], args.args[1], " ".join(args.args[2:]))
        print(json.dumps(entry, indent=2))

    elif args.command == "analyze":
        text = " ".join(args.args) if args.args else sys.stdin.read()
        print(json.dumps(analyze_text(text), indent=2))

    elif args.command == "score":
        if not args.args:
            print("Usage: adl.py score <agent_id>", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(calculate_divergence(args.dir, args.args[0]), indent=2))

    elif args.command == "check":
        if not args.args:
            print("Usage: adl.py check <agent_id>", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(check_limit(args.dir, args.args[0], args.threshold), indent=2))

    elif args.command == "history":
        if not args.args:
            print("Usage: adl.py history <agent_id>", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(get_history(args.dir, args.args[0], args.limit), indent=2))

    elif args.command == "reset":
        if not args.args:
            print("Usage: adl.py reset <agent_id>", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(reset(args.dir, args.args[0]), indent=2))


if __name__ == "__main__":
    main()
```

### scripts/vbr.py

```python
#!/usr/bin/env python3
"""Verify Before Reporting (VBR) — Don't claim "done" until verified.

Tracks verification tasks and their outcomes. Before reporting completion,
run the appropriate verification check.

Usage:
  vbr.py check <task_id> <task_type> <target>    # Run verification
  vbr.py log <agent_id> <task_id> <passed> <details>  # Log result
  vbr.py history <agent_id> [--limit N]           # View verification history
  vbr.py stats <agent_id>                         # Pass/fail rates
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DIR = os.path.join(os.environ.get("HOME", "."), "clawd", "memory", "governance")
VBR_FILE = "vbr-history.jsonl"


def vbr_path(gov_dir: str) -> Path:
    return Path(gov_dir) / VBR_FILE


def check_file_exists(target: str) -> tuple[bool, str]:
    exists = os.path.exists(target)
    return exists, f"File {'exists' if exists else 'NOT FOUND'}: {target}"


def check_file_changed(target: str) -> tuple[bool, str]:
    """Check if file was modified in last 5 minutes."""
    if not os.path.exists(target):
        return False, f"File not found: {target}"
    mtime = os.path.getmtime(target)
    age = datetime.now().timestamp() - mtime
    changed = age < 300
    return changed, f"File modified {int(age)}s ago {'(recent)' if changed else '(stale)'}"


def check_command(target: str) -> tuple[bool, str]:
    """Run a shell command and check exit code."""
    try:
        result = subprocess.run(target, shell=True, capture_output=True, text=True, timeout=30)
        passed = result.returncode == 0
        output = (result.stdout + result.stderr).strip()[:200]
        return passed, f"Exit {result.returncode}: {output}"
    except subprocess.TimeoutExpired:
        return False, "Command timed out (30s)"
    except Exception as e:
        return False, f"Error: {e}"


def check_git_pushed(target: str) -> tuple[bool, str]:
    """Check if local branch is up to date with remote."""
    try:
        result = subprocess.run(
            f"cd {target} && git status -sb",
            shell=True, capture_output=True, text=True, timeout=10
        )
        behind = "behind" in result.stdout or "ahead" in result.stdout
        return not behind, f"Git status: {result.stdout.strip()[:100]}"
    except Exception as e:
        return False, f"Error: {e}"


CHECKS = {
    "file_exists": check_file_exists,
    "file_changed": check_file_changed,
    "command": check_command,
    "git_pushed": check_git_pushed,
}


def run_check(task_type: str, target: str) -> tuple[bool, str]:
    if task_type in CHECKS:
        return CHECKS[task_type](target)
    return False, f"Unknown check type: {task_type}. Available: {list(CHECKS.keys())}"


def log_result(gov_dir: str, agent_id: str, task_id: str, passed: bool, details: str):
    os.makedirs(gov_dir, exist_ok=True)
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agent_id": agent_id,
        "task_id": task_id,
        "passed": passed,
        "details": details,
    }
    with open(vbr_path(gov_dir), "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def get_history(gov_dir: str, agent_id: str, limit: int = 20) -> list[dict]:
    path = vbr_path(gov_dir)
    if not path.exists():
        return []
    entries = []
    for line in path.read_text().strip().split("\n"):
        if line:
            e = json.loads(line)
            if e["agent_id"] == agent_id:
                entries.append(e)
    return entries[-limit:]


def get_stats(gov_dir: str, agent_id: str) -> dict:
    path = vbr_path(gov_dir)
    if not path.exists():
        return {"total": 0, "passed": 0, "failed": 0, "pass_rate": 0}
    entries = []
    for line in path.read_text().strip().split("\n"):
        if line:
            e = json.loads(line)
            if e["agent_id"] == agent_id:
                entries.append(e)
    passed = sum(1 for e in entries if e["passed"])
    total = len(entries)
    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "pass_rate": round(passed / total, 2) if total > 0 else 0,
    }


def main():
    parser = argparse.ArgumentParser(description="Verify Before Reporting")
    parser.add_argument("command", choices=["check", "log", "history", "stats"])
    parser.add_argument("args", nargs="*")
    parser.add_argument("--dir", default=DEFAULT_DIR)
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()

    if args.command == "check":
        if len(args.args) < 3:
            print("Usage: vbr.py check <task_id> <task_type> <target>", file=sys.stderr)
            sys.exit(1)
        task_id, task_type, target = args.args[0], args.args[1], " ".join(args.args[2:])
        passed, details = run_check(task_type, target)
        result = {"task_id": task_id, "task_type": task_type, "passed": passed, "details": details}
        print(json.dumps(result, indent=2))

    elif args.command == "log":
        if len(args.args) < 4:
            print("Usage: vbr.py log <agent_id> <task_id> <passed> <details>", file=sys.stderr)
            sys.exit(1)
        passed = args.args[2].lower() in ("true", "1", "yes")
        entry = log_result(args.dir, args.args[0], args.args[1], passed, " ".join(args.args[3:]))
        print(json.dumps(entry, indent=2))

    elif args.command == "history":
        if not args.args:
            print("Usage: vbr.py history <agent_id>", file=sys.stderr)
            sys.exit(1)
        entries = get_history(args.dir, args.args[0], args.limit)
        print(json.dumps(entries, indent=2))

    elif args.command == "stats":
        if not args.args:
            print("Usage: vbr.py stats <agent_id>", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(get_stats(args.dir, args.args[0]), indent=2))


if __name__ == "__main__":
    main()
```

### scripts/vfm.py

```python
#!/usr/bin/env python3
"""Value-For-Money (VFM) — Track cost vs value of agent actions.

Monitors token spend per task, evaluates whether expensive operations
were worth it, and suggests cheaper alternatives.

Usage:
  vfm.py log <agent_id> <task> <model> <tokens> <cost> <outcome_score>
  vfm.py score <agent_id> [--limit N]     # Calculate VFM scores
  vfm.py report <agent_id>                # Cost breakdown report
  vfm.py suggest <agent_id>               # Suggest optimizations
  vfm.py history <agent_id> [--limit N]   # View history
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DIR = os.path.join(os.environ.get("HOME", "."), "clawd", "memory", "governance")
VFM_FILE = "vfm-costs.jsonl"

# Model cost tiers (approximate $/1M tokens)
MODEL_TIERS = {
    "opus": {"input": 15.0, "output": 75.0, "tier": "premium"},
    "sonnet": {"input": 3.0, "output": 15.0, "tier": "standard"},
    "haiku": {"input": 0.25, "output": 1.25, "tier": "budget"},
    "gemini": {"input": 0.5, "output": 1.5, "tier": "budget"},
    "deepseek": {"input": 0.14, "output": 0.28, "tier": "budget"},
    "glm": {"input": 0.1, "output": 0.1, "tier": "budget"},
    "llama": {"input": 0.0, "output": 0.0, "tier": "local"},
    "qwen": {"input": 0.0, "output": 0.0, "tier": "local"},
}

# Task complexity → recommended tier
TASK_TIER_MAP = {
    "simple_query": "budget",
    "code_generation": "standard",
    "complex_analysis": "premium",
    "monitoring": "budget",
    "creative_writing": "standard",
    "debugging": "standard",
    "architecture": "premium",
    "formatting": "budget",
    "summarization": "budget",
}


def vfm_path(gov_dir: str) -> Path:
    return Path(gov_dir) / VFM_FILE


def log_task(gov_dir: str, agent_id: str, task: str, model: str,
             tokens: int, cost: float, outcome_score: float) -> dict:
    os.makedirs(gov_dir, exist_ok=True)
    vfm = outcome_score / cost if cost > 0 else float('inf')
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agent_id": agent_id,
        "task": task,
        "model": model,
        "tokens": tokens,
        "cost_usd": round(cost, 4),
        "outcome_score": outcome_score,
        "vfm_score": round(vfm, 2),
    }
    with open(vfm_path(gov_dir), "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def get_entries(gov_dir: str, agent_id: str) -> list[dict]:
    path = vfm_path(gov_dir)
    if not path.exists():
        return []
    entries = []
    for line in path.read_text().strip().split("\n"):
        if line:
            e = json.loads(line)
            if e["agent_id"] == agent_id:
                entries.append(e)
    return entries


def calculate_scores(gov_dir: str, agent_id: str, limit: int = 50) -> dict:
    entries = get_entries(gov_dir, agent_id)[-limit:]
    if not entries:
        return {"avg_vfm": 0, "total_cost": 0, "total_tokens": 0, "entries": 0}

    total_cost = sum(e["cost_usd"] for e in entries)
    total_tokens = sum(e["tokens"] for e in entries)
    avg_vfm = sum(e["vfm_score"] for e in entries if e["vfm_score"] != float('inf')) / len(entries)
    avg_outcome = sum(e["outcome_score"] for e in entries) / len(entries)

    return {
        "avg_vfm": round(avg_vfm, 2),
        "avg_outcome": round(avg_outcome, 2),
        "total_cost_usd": round(total_cost, 4),
        "total_tokens": total_tokens,
        "entries": len(entries),
        "cost_per_task": round(total_cost / len(entries), 4),
    }


def cost_report(gov_dir: str, agent_id: str) -> dict:
    entries = get_entries(gov_dir, agent_id)
    if not entries:
        return {"models": {}, "tasks": {}, "total_cost": 0}

    by_model = {}
    by_task = {}
    for e in entries:
        model = e["model"]
        task = e["task"]
        by_model[model] = by_model.get(model, 0) + e["cost_usd"]
        by_task[task] = by_task.get(task, 0) + e["cost_usd"]

    return {
        "by_model": {k: round(v, 4) for k, v in sorted(by_model.items(), key=lambda x: -x[1])},
        "by_task": {k: round(v, 4) for k, v in sorted(by_task.items(), key=lambda x: -x[1])},
        "total_cost_usd": round(sum(e["cost_usd"] for e in entries), 4),
        "total_entries": len(entries),
    }


def suggest_optimizations(gov_dir: str, agent_id: str) -> list[str]:
    entries = get_entries(gov_dir, agent_id)
    if not entries:
        return ["No data yet. Log some tasks first."]

    suggestions = []

    # Find expensive low-value tasks
    for e in entries[-20:]:
        if e["cost_usd"] > 0.10 and e["outcome_score"] < 0.5:
            suggestions.append(
                f"⚠️ '{e['task']}' cost ${e['cost_usd']:.3f} but scored {e['outcome_score']}/1.0 — consider cheaper model"
            )

    # Find tasks using premium models that could use budget
    for e in entries[-20:]:
        model_lower = e["model"].lower()
        for name, info in MODEL_TIERS.items():
            if name in model_lower and info["tier"] == "premium":
                task_tier = TASK_TIER_MAP.get(e["task"], "standard")
                if task_tier in ("budget", "standard"):
                    suggestions.append(
                        f"💡 '{e['task']}' used {e['model']} (premium) but task type suggests {task_tier} tier is enough"
                    )

    # Overall cost trend
    if len(entries) >= 10:
        recent = entries[-5:]
        older = entries[-10:-5]
        recent_avg = sum(e["cost_usd"] for e in recent) / 5
        older_avg = sum(e["cost_usd"] for e in older) / 5
        if recent_avg > older_avg * 1.5:
            suggestions.append(f"📈 Cost trending up: recent avg ${recent_avg:.3f}/task vs ${older_avg:.3f}/task before")

    if not suggestions:
        suggestions.append("✅ Costs look reasonable. No optimization suggestions.")

    return suggestions


def main():
    parser = argparse.ArgumentParser(description="Value-For-Money Tracker")
    parser.add_argument("command", choices=["log", "score", "report", "suggest", "history"])
    parser.add_argument("args", nargs="*")
    parser.add_argument("--dir", default=DEFAULT_DIR)
    parser.add_argument("--limit", type=int, default=50)
    args = parser.parse_args()

    if args.command == "log":
        if len(args.args) < 6:
            print("Usage: vfm.py log <agent_id> <task> <model> <tokens> <cost> <outcome_score>", file=sys.stderr)
            sys.exit(1)
        entry = log_task(
            args.dir, args.args[0], args.args[1], args.args[2],
            int(args.args[3]), float(args.args[4]), float(args.args[5])
        )
        print(json.dumps(entry, indent=2))

    elif args.command == "score":
        if not args.args:
            print("Usage: vfm.py score <agent_id>", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(calculate_scores(args.dir, args.args[0], args.limit), indent=2))

    elif args.command == "report":
        if not args.args:
            print("Usage: vfm.py report <agent_id>", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(cost_report(args.dir, args.args[0]), indent=2))

    elif args.command == "suggest":
        if not args.args:
            print("Usage: vfm.py suggest <agent_id>", file=sys.stderr)
            sys.exit(1)
        for s in suggest_optimizations(args.dir, args.args[0]):
            print(s)

    elif args.command == "history":
        if not args.args:
            print("Usage: vfm.py history <agent_id>", file=sys.stderr)
            sys.exit(1)
        entries = get_entries(args.dir, args.args[0])[-args.limit:]
        print(json.dumps(entries, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/wal.py

```python
#!/usr/bin/env python3
"""Write-Ahead Log (WAL) for OpenClaw agents.

Append-only log that persists corrections, decisions, and state changes
before the agent responds. On session start, replay unapplied entries
to restore context that may have been lost during compaction.

Usage:
  wal.py append <agent_id> <action_type> <payload>   # Write before acting
  wal.py unapplied <agent_id>                         # Get unapplied entries
  wal.py mark-applied <agent_id> <entry_id>           # Mark entry as applied
  wal.py replay <agent_id>                            # Get replay summary
  wal.py flush-buffer <agent_id>                      # Flush working buffer to WAL
  wal.py buffer-add <agent_id> <action_type> <payload> # Add to working buffer
  wal.py status <agent_id>                            # Show WAL stats
  wal.py prune <agent_id> [--keep N]                  # Prune old applied entries
"""

import argparse
import json
import os
import sys
import time
import hashlib
from pathlib import Path
from datetime import datetime, timezone

DEFAULT_WAL_DIR = os.path.join(os.environ.get("HOME", "."), "clawd", "memory", "wal")
BUFFER_SUFFIX = ".buffer.jsonl"
WAL_SUFFIX = ".wal.jsonl"


def wal_path(wal_dir: str, agent_id: str) -> Path:
    return Path(wal_dir) / f"{agent_id}{WAL_SUFFIX}"


def buffer_path(wal_dir: str, agent_id: str) -> Path:
    return Path(wal_dir) / f"{agent_id}{BUFFER_SUFFIX}"


def make_entry(agent_id: str, action_type: str, payload: str) -> dict:
    ts = datetime.now(timezone.utc).isoformat()
    raw = f"{agent_id}:{ts}:{payload}"
    entry_id = hashlib.sha256(raw.encode()).hexdigest()[:12]
    return {
        "id": entry_id,
        "timestamp": ts,
        "agent_id": agent_id,
        "action_type": action_type,
        "payload": payload,
        "applied": False,
    }


def append_entry(wal_dir: str, agent_id: str, action_type: str, payload: str) -> dict:
    os.makedirs(wal_dir, exist_ok=True)
    entry = make_entry(agent_id, action_type, payload)
    with open(wal_path(wal_dir, agent_id), "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def read_entries(filepath: Path) -> list[dict]:
    if not filepath.exists():
        return []
    entries = []
    for line in filepath.read_text().strip().split("\n"):
        if line:
            entries.append(json.loads(line))
    return entries


def get_unapplied(wal_dir: str, agent_id: str) -> list[dict]:
    return [e for e in read_entries(wal_path(wal_dir, agent_id)) if not e["applied"]]


def mark_applied(wal_dir: str, agent_id: str, entry_id: str) -> bool:
    path = wal_path(wal_dir, agent_id)
    entries = read_entries(path)
    found = False
    for e in entries:
        if e["id"] == entry_id:
            e["applied"] = True
            found = True
    if found:
        with open(path, "w") as f:
            for e in entries:
                f.write(json.dumps(e) + "\n")
    return found


def replay_summary(wal_dir: str, agent_id: str) -> str:
    unapplied = get_unapplied(wal_dir, agent_id)
    if not unapplied:
        return "No unapplied WAL entries."
    lines = [f"## WAL Replay — {len(unapplied)} unapplied entries\n"]
    for e in unapplied:
        lines.append(f"- [{e['action_type']}] {e['payload'][:200]}")
    return "\n".join(lines)


def buffer_add(wal_dir: str, agent_id: str, action_type: str, payload: str) -> dict:
    os.makedirs(wal_dir, exist_ok=True)
    entry = make_entry(agent_id, action_type, payload)
    with open(buffer_path(wal_dir, agent_id), "a") as f:
        f.write(json.dumps(entry) + "\n")
    return entry


def flush_buffer(wal_dir: str, agent_id: str) -> int:
    bp = buffer_path(wal_dir, agent_id)
    entries = read_entries(bp)
    if not entries:
        return 0
    with open(wal_path(wal_dir, agent_id), "a") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")
    bp.unlink()
    return len(entries)


def status(wal_dir: str, agent_id: str) -> dict:
    entries = read_entries(wal_path(wal_dir, agent_id))
    buf = read_entries(buffer_path(wal_dir, agent_id))
    applied = sum(1 for e in entries if e["applied"])
    unapplied = sum(1 for e in entries if not e["applied"])
    return {
        "total_entries": len(entries),
        "applied": applied,
        "unapplied": unapplied,
        "buffer_size": len(buf),
        "action_types": list(set(e["action_type"] for e in entries)),
    }


def prune(wal_dir: str, agent_id: str, keep: int = 50) -> int:
    path = wal_path(wal_dir, agent_id)
    entries = read_entries(path)
    unapplied = [e for e in entries if not e["applied"]]
    applied = [e for e in entries if e["applied"]]
    pruned = len(applied) - keep if len(applied) > keep else 0
    kept = applied[-keep:] if len(applied) > keep else applied
    with open(path, "w") as f:
        for e in kept + unapplied:
            f.write(json.dumps(e) + "\n")
    return pruned


def main():
    parser = argparse.ArgumentParser(description="Agent Write-Ahead Log")
    parser.add_argument("command", choices=["append", "unapplied", "mark-applied", "replay", "flush-buffer", "buffer-add", "status", "prune"])
    parser.add_argument("agent_id")
    parser.add_argument("args", nargs="*")
    parser.add_argument("--wal-dir", default=DEFAULT_WAL_DIR)
    parser.add_argument("--keep", type=int, default=50)
    args = parser.parse_args()

    if args.command == "append":
        if len(args.args) < 2:
            print("Usage: wal.py append <agent_id> <action_type> <payload>", file=sys.stderr)
            sys.exit(1)
        entry = append_entry(args.wal_dir, args.agent_id, args.args[0], " ".join(args.args[1:]))
        print(json.dumps(entry, indent=2))

    elif args.command == "unapplied":
        entries = get_unapplied(args.wal_dir, args.agent_id)
        print(json.dumps(entries, indent=2))

    elif args.command == "mark-applied":
        if not args.args:
            print("Usage: wal.py mark-applied <agent_id> <entry_id>", file=sys.stderr)
            sys.exit(1)
        ok = mark_applied(args.wal_dir, args.agent_id, args.args[0])
        print(json.dumps({"success": ok}))

    elif args.command == "replay":
        print(replay_summary(args.wal_dir, args.agent_id))

    elif args.command == "buffer-add":
        if len(args.args) < 2:
            print("Usage: wal.py buffer-add <agent_id> <action_type> <payload>", file=sys.stderr)
            sys.exit(1)
        entry = buffer_add(args.wal_dir, args.agent_id, args.args[0], " ".join(args.args[1:]))
        print(json.dumps(entry, indent=2))

    elif args.command == "flush-buffer":
        count = flush_buffer(args.wal_dir, args.agent_id)
        print(json.dumps({"flushed": count}))

    elif args.command == "status":
        print(json.dumps(status(args.wal_dir, args.agent_id), indent=2))

    elif args.command == "prune":
        pruned = prune(args.wal_dir, args.agent_id, args.keep)
        print(json.dumps({"pruned": pruned}))


if __name__ == "__main__":
    main()
```

### skill.toml

```toml
[skill]
name = "agent-self-governance"
version = "1.1.0"
description = "Self-governance protocol for autonomous agents: WAL (Write-Ahead Log), VBR (Verify Before Reporting), ADL (Anti-Divergence Limit), VFM (Value-For-Money), and IKL (Infrastructure Knowledge Logging)."
author = "Agent"
license = "MIT"

[skill.tags]
tags = ["governance", "memory", "verification", "persona", "infrastructure"]
```

