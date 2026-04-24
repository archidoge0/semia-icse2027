---
name: wandb
description: Monitor and analyze Weights & Biases training runs. Use when checking training status, detecting failures, analyzing loss curves, comparing runs, or monitoring experiments. Triggers on "wandb", "training runs", "how's training", "did my run finish", "any failures", "check experiments", "loss curve", "gradient norm", "compare runs".
---

# Weights & Biases

Monitor, analyze, and compare W&B training runs.

## Setup

```bash
wandb login
# Or set WANDB_API_KEY in environment
```

## Scripts

### Characterize a Run (Full Health Analysis)

```bash
~/clawd/venv/bin/python3 ~/clawd/skills/wandb/scripts/characterize_run.py ENTITY/PROJECT/RUN_ID
```

Analyzes:
- Loss curve trend (start → current, % change, direction)
- Gradient norm health (exploding/vanishing detection)  
- Eval metrics (if present)
- Stall detection (heartbeat age)
- Progress & ETA estimate
- Config highlights
- Overall health verdict

Options: `--json` for machine-readable output.

### Watch All Running Jobs

```bash
~/clawd/venv/bin/python3 ~/clawd/skills/wandb/scripts/watch_runs.py ENTITY [--projects p1,p2]
```

Quick health summary of all running jobs plus recent failures/completions. Ideal for morning briefings.

Options:
- `--projects p1,p2` — Specific projects to check
- `--all-projects` — Check all projects
- `--hours N` — Hours to look back for finished runs (default: 24)
- `--json` — Machine-readable output

### Compare Two Runs

```bash
~/clawd/venv/bin/python3 ~/clawd/skills/wandb/scripts/compare_runs.py ENTITY/PROJECT/RUN_A ENTITY/PROJECT/RUN_B
```

Side-by-side comparison:
- Config differences (highlights important params)
- Loss curves at same steps
- Gradient norm comparison
- Eval metrics
- Performance (tokens/sec, steps/hour)
- Winner verdict

## Python API Quick Reference

```python
import wandb
api = wandb.Api()

# Get runs
runs = api.runs("entity/project", {"state": "running"})

# Run properties
run.state      # running | finished | failed | crashed | canceled
run.name       # display name
run.id         # unique identifier
run.summary    # final/current metrics
run.config     # hyperparameters
run.heartbeat_at # stall detection

# Get history
history = list(run.scan_history(keys=["train/loss", "train/grad_norm"]))
```

## Metric Key Variations

Scripts handle these automatically:
- Loss: `train/loss`, `loss`, `train_loss`, `training_loss`
- Gradients: `train/grad_norm`, `grad_norm`, `gradient_norm`
- Steps: `train/global_step`, `global_step`, `step`, `_step`
- Eval: `eval/loss`, `eval_loss`, `eval/accuracy`, `eval_acc`

## Health Thresholds

- **Gradients > 10**: Exploding (critical)
- **Gradients > 5**: Spiky (warning)
- **Gradients < 0.0001**: Vanishing (warning)
- **Heartbeat > 30min**: Stalled (critical)
- **Heartbeat > 10min**: Slow (warning)

## Integration Notes

For morning briefings, use `watch_runs.py --json` and parse the output.

For detailed analysis of a specific run, use `characterize_run.py`.

For A/B testing or hyperparameter comparisons, use `compare_runs.py`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chrisvoncsefalvay",
  "slug": "wandb-monitor",
  "displayName": "Weights & Biases Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769468234686,
    "commit": "https://github.com/clawdbot/skills/commit/a2a2c1a2beafd29f57863e660911973488fe2f1f"
  },
  "history": []
}
```

### scripts/characterize_run.py

```python
#!/usr/bin/env python3
"""
Characterize a W&B training run.

Usage:
    characterize_run.py ENTITY/PROJECT/RUN_ID
    characterize_run.py PROJECT/RUN_ID          # uses default entity
    characterize_run.py RUN_ID --project PROJECT [--entity ENTITY]

Analyzes:
    - Loss curve trend
    - Gradient norm health
    - Eval metrics (if present)
    - System metrics (GPU temp/util)
    - Stall detection
    - Progress estimation
"""

import argparse
import sys
from datetime import datetime, timezone
from typing import Optional

import wandb


def get_metric(row: dict, *keys: str) -> Optional[float]:
    """Get first available metric from a list of possible key names."""
    for key in keys:
        if key in row and row[key] is not None:
            return row[key]
    return None


def analyze_loss(history: list[dict]) -> dict:
    """Analyze loss curve from training history."""
    losses = []
    for row in history:
        loss = get_metric(row, "train/loss", "loss", "train_loss", "training_loss")
        if loss is not None:
            losses.append(loss)
    
    if not losses:
        return {"status": "no_data"}
    
    result = {
        "status": "ok",
        "count": len(losses),
        "start": losses[0],
        "current": losses[-1],
        "min": min(losses),
        "max": max(losses),
    }
    
    # Trend analysis
    if len(losses) >= 10:
        first_10 = sum(losses[:10]) / 10
        last_10 = sum(losses[-10:]) / 10
        result["avg_first_10"] = first_10
        result["avg_last_10"] = last_10
        result["pct_change"] = ((last_10 - first_10) / first_10) * 100
        result["decreasing"] = last_10 < first_10
    elif len(losses) >= 2:
        result["pct_change"] = ((losses[-1] - losses[0]) / losses[0]) * 100
        result["decreasing"] = losses[-1] < losses[0]
    
    result["recent"] = losses[-10:] if len(losses) >= 10 else losses
    
    return result


def analyze_gradients(history: list[dict]) -> dict:
    """Analyze gradient norms for health issues."""
    grads = []
    for row in history:
        grad = get_metric(row, "train/grad_norm", "grad_norm", "gradient_norm")
        if grad is not None:
            grads.append(grad)
    
    if not grads:
        return {"status": "no_data"}
    
    result = {
        "status": "ok",
        "count": len(grads),
        "mean": sum(grads) / len(grads),
        "min": min(grads),
        "max": max(grads),
        "current": grads[-1],
    }
    
    # Health check
    if max(grads) > 10:
        result["health"] = "exploding"
        result["health_msg"] = f"⚠️ EXPLODING - max grad norm {max(grads):.2f} > 10"
    elif max(grads) > 5:
        result["health"] = "spiky"
        result["health_msg"] = f"⚠️ SPIKY - max grad norm {max(grads):.2f}, possible instability"
    elif result["mean"] < 0.0001:
        result["health"] = "vanishing"
        result["health_msg"] = f"⚠️ VANISHING - mean grad norm {result['mean']:.6f}"
    else:
        result["health"] = "healthy"
        result["health_msg"] = f"✅ Healthy (range {min(grads):.4f} - {max(grads):.4f})"
    
    return result


def analyze_evals(history: list[dict]) -> dict:
    """Extract eval metrics if present."""
    eval_losses = []
    eval_accs = []
    
    for row in history:
        eval_loss = get_metric(row, "eval/loss", "eval_loss", "validation_loss", "val_loss")
        eval_acc = get_metric(row, "eval/accuracy", "eval_accuracy", "eval/acc", "accuracy")
        if eval_loss is not None:
            eval_losses.append(eval_loss)
        if eval_acc is not None:
            eval_accs.append(eval_acc)
    
    if not eval_losses and not eval_accs:
        return {"status": "no_data"}
    
    result = {"status": "ok"}
    
    if eval_losses:
        result["loss"] = {
            "count": len(eval_losses),
            "current": eval_losses[-1],
            "best": min(eval_losses),
            "recent": eval_losses[-5:] if len(eval_losses) >= 5 else eval_losses,
        }
    
    if eval_accs:
        result["accuracy"] = {
            "count": len(eval_accs),
            "current": eval_accs[-1],
            "best": max(eval_accs),
            "recent": eval_accs[-5:] if len(eval_accs) >= 5 else eval_accs,
        }
    
    return result


def check_stall(run) -> dict:
    """Check if run appears stalled."""
    if not run.heartbeat_at:
        return {"status": "unknown", "msg": "No heartbeat recorded"}
    
    hb = datetime.fromisoformat(run.heartbeat_at.replace("Z", "+00:00"))
    now = datetime.now(timezone.utc)
    mins_since = (now - hb).total_seconds() / 60
    
    result = {
        "status": "ok",
        "heartbeat_at": run.heartbeat_at,
        "mins_since": mins_since,
    }
    
    if mins_since > 30:
        result["status"] = "stalled"
        result["msg"] = f"🚨 STALLED - no heartbeat in {mins_since:.0f} minutes"
    elif mins_since > 10:
        result["status"] = "warning"
        result["msg"] = f"⚠️ Slow heartbeat - {mins_since:.1f} minutes ago"
    else:
        result["msg"] = f"✅ Active (heartbeat {mins_since:.1f}m ago)"
    
    return result


def get_progress(run, history: list[dict]) -> dict:
    """Get training progress and estimate completion."""
    result = {}
    
    # Get epoch/step from history or summary
    summary = run.summary._json_dict
    
    epoch = get_metric(summary, "train/epoch", "epoch")
    step = get_metric(summary, "train/global_step", "global_step", "step", "_step")
    
    if epoch is not None:
        result["epoch"] = epoch
    if step is not None:
        result["step"] = int(step)
    
    # Runtime
    runtime = summary.get("_runtime", 0)
    result["runtime_hours"] = runtime / 3600
    
    # Try to estimate completion
    config = run.config
    total_epochs = config.get("num_train_epochs", config.get("num_epochs"))
    max_steps = config.get("max_steps", -1)
    
    if total_epochs and epoch:
        result["total_epochs"] = total_epochs
        result["epoch_progress_pct"] = (epoch / total_epochs) * 100
        if epoch > 0:
            est_total_hours = (runtime / 3600) / (epoch / total_epochs)
            result["est_total_hours"] = est_total_hours
            result["est_remaining_hours"] = est_total_hours - (runtime / 3600)
    
    if max_steps > 0 and step:
        result["max_steps"] = max_steps
        result["step_progress_pct"] = (step / max_steps) * 100
    
    return result


def print_report(run, loss: dict, grads: dict, evals: dict, stall: dict, progress: dict):
    """Print the full characterization report."""
    state_emoji = {"running": "🟢", "finished": "✅", "failed": "🔴", "crashed": "💀", "canceled": "⏹️"}
    
    print(f"\n{'='*70}")
    print(f"{state_emoji.get(run.state, '❓')} {run.project}/{run.name}")
    print(f"{'='*70}")
    print(f"   State: {run.state.upper()}")
    print(f"   ID: {run.id}")
    print(f"   Started: {run.created_at}")
    
    # Stall check
    print(f"\n🔄 HEARTBEAT")
    print(f"   {stall['msg']}")
    
    # Progress
    print(f"\n⏱️ PROGRESS")
    print(f"   Runtime: {progress.get('runtime_hours', 0):.2f}h")
    if "epoch" in progress:
        epoch_str = f"Epoch: {progress['epoch']:.2f}"
        if "total_epochs" in progress:
            epoch_str += f" / {progress['total_epochs']} ({progress['epoch_progress_pct']:.1f}%)"
        print(f"   {epoch_str}")
    if "step" in progress:
        step_str = f"Step: {progress['step']}"
        if "max_steps" in progress:
            step_str += f" / {progress['max_steps']} ({progress['step_progress_pct']:.1f}%)"
        print(f"   {step_str}")
    if "est_remaining_hours" in progress:
        print(f"   Est. remaining: {progress['est_remaining_hours']:.1f}h")
    
    # Loss
    print(f"\n📉 LOSS CURVE")
    if loss["status"] == "no_data":
        print("   No loss data logged")
    else:
        print(f"   Samples: {loss['count']}")
        print(f"   Start: {loss['start']:.4f} → Current: {loss['current']:.4f}")
        print(f"   Min: {loss['min']:.4f} | Max: {loss['max']:.4f}")
        if "pct_change" in loss:
            direction = "📉" if loss.get("decreasing") else "📈"
            status = "✅" if loss.get("decreasing") else "⚠️"
            print(f"   {status} Change: {loss['pct_change']:+.1f}% {direction}")
        if "recent" in loss:
            recent_str = " → ".join([f"{l:.4f}" for l in loss["recent"][-5:]])
            print(f"   Recent: {recent_str}")
    
    # Gradients
    print(f"\n📊 GRADIENT NORM")
    if grads["status"] == "no_data":
        print("   No gradient data logged")
    else:
        print(f"   {grads['health_msg']}")
        print(f"   Mean: {grads['mean']:.4f} | Current: {grads['current']:.4f}")
        print(f"   Range: {grads['min']:.4f} - {grads['max']:.4f}")
    
    # Evals
    print(f"\n🎯 EVAL METRICS")
    if evals["status"] == "no_data":
        print("   No eval metrics logged (yet)")
    else:
        if "loss" in evals:
            el = evals["loss"]
            print(f"   Eval Loss: {el['current']:.4f} (best: {el['best']:.4f}, n={el['count']})")
        if "accuracy" in evals:
            ea = evals["accuracy"]
            print(f"   Eval Acc: {ea['current']:.4f} (best: {ea['best']:.4f}, n={ea['count']})")
    
    # Config highlights
    print(f"\n⚙️ CONFIG")
    config = run.config
    config_keys = [
        "model_name", "model_name_or_path", "base_model",
        "learning_rate", "lr",
        "per_device_train_batch_size", "batch_size", "train_batch_size",
        "num_train_epochs", "num_epochs", "epochs",
        "max_steps",
        "gradient_accumulation_steps",
        "warmup_steps", "warmup_ratio",
    ]
    shown = 0
    for key in config_keys:
        if key in config and shown < 8:
            print(f"   {key}: {config[key]}")
            shown += 1
    
    # Overall assessment
    print(f"\n{'='*70}")
    print("📋 SUMMARY")
    
    issues = []
    if stall["status"] == "stalled":
        issues.append("Run appears stalled")
    if grads["status"] == "ok" and grads["health"] != "healthy":
        issues.append(f"Gradient issues ({grads['health']})")
    if loss["status"] == "ok" and not loss.get("decreasing", True):
        issues.append("Loss not decreasing")
    
    if not issues:
        print("   ✅ Run looks healthy")
    else:
        for issue in issues:
            print(f"   ⚠️ {issue}")
    
    print(f"{'='*70}\n")


def main():
    parser = argparse.ArgumentParser(description="Characterize a W&B training run")
    parser.add_argument("run_path", help="Run path: ENTITY/PROJECT/RUN_ID or PROJECT/RUN_ID or RUN_ID")
    parser.add_argument("--project", "-p", help="Project name (if not in run_path)")
    parser.add_argument("--entity", "-e", help="Entity name (if not in run_path)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    # Parse run path
    parts = args.run_path.split("/")
    if len(parts) == 3:
        entity, project, run_id = parts
    elif len(parts) == 2:
        entity = args.entity
        project, run_id = parts
    elif len(parts) == 1:
        entity = args.entity
        project = args.project
        run_id = parts[0]
    else:
        print(f"Invalid run path: {args.run_path}", file=sys.stderr)
        sys.exit(1)
    
    if not project:
        print("Project required. Use ENTITY/PROJECT/RUN_ID or --project", file=sys.stderr)
        sys.exit(1)
    
    # Build full path
    if entity:
        full_path = f"{entity}/{project}/{run_id}"
    else:
        full_path = f"{project}/{run_id}"
    
    # Fetch run
    api = wandb.Api()
    try:
        run = api.run(full_path)
    except wandb.errors.CommError as e:
        print(f"Error fetching run: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Fetch history
    history = list(run.scan_history())
    
    # Analyze
    loss = analyze_loss(history)
    grads = analyze_gradients(history)
    evals = analyze_evals(history)
    stall = check_stall(run)
    progress = get_progress(run, history)
    
    if args.json:
        import json
        output = {
            "run": {"id": run.id, "name": run.name, "project": run.project, "state": run.state},
            "loss": loss,
            "gradients": grads,
            "evals": evals,
            "stall": stall,
            "progress": progress,
        }
        print(json.dumps(output, indent=2, default=str))
    else:
        print_report(run, loss, grads, evals, stall, progress)


if __name__ == "__main__":
    main()
```

### scripts/check_runs.py

```python
#!/usr/bin/env python3
"""
Check W&B runs status.

Usage:
    python check_runs.py ENTITY/PROJECT [--status STATUS] [--hours HOURS] [--json]

Examples:
    python check_runs.py myteam/training --status failed --hours 24
    python check_runs.py myteam/training --status running
    python check_runs.py myteam/training --hours 48 --json
"""

import argparse
import json
from datetime import datetime, timedelta, timezone

import wandb


def main():
    parser = argparse.ArgumentParser(description="Check W&B runs")
    parser.add_argument("path", help="entity/project path")
    parser.add_argument("--status", choices=["running", "finished", "failed", "crashed", "canceled"],
                        help="Filter by status")
    parser.add_argument("--hours", type=int, default=24, help="Look back N hours (default: 24)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    api = wandb.Api()
    
    # Build filters
    filters = {}
    if args.status:
        filters["state"] = args.status
    
    cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
    
    try:
        runs = api.runs(args.path, filters=filters if filters else None)
    except Exception as e:
        print(f"Error fetching runs: {e}")
        return 1

    results = []
    for run in runs:
        created = datetime.fromisoformat(run.created_at.replace("Z", "+00:00"))
        if created < cutoff:
            continue
            
        results.append({
            "id": run.id,
            "name": run.name,
            "state": run.state,
            "created_at": run.created_at,
            "url": run.url,
        })

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        if not results:
            status_msg = f" with status={args.status}" if args.status else ""
            print(f"No runs found{status_msg} in last {args.hours}h")
        else:
            print(f"Found {len(results)} run(s) in last {args.hours}h:\n")
            for r in results:
                status_icon = {"running": "🔄", "finished": "✅", "failed": "❌", "crashed": "💥", "canceled": "⏹️"}.get(r["state"], "❓")
                print(f"  {status_icon} {r['name']} ({r['state']})")
                print(f"     ID: {r['id']}")
                print(f"     Created: {r['created_at']}")
                print()

    # Exit code: 1 if any failed/crashed runs found
    failed_count = sum(1 for r in results if r["state"] in ("failed", "crashed"))
    return 1 if failed_count > 0 else 0


if __name__ == "__main__":
    exit(main())
```

### scripts/compare_runs.py

```python
#!/usr/bin/env python3
"""
Compare two W&B runs side-by-side.

Usage:
    compare_runs.py ENTITY/PROJECT/RUN_A ENTITY/PROJECT/RUN_B
    compare_runs.py RUN_A RUN_B --project PROJECT [--entity ENTITY]

Compares:
    - Config differences
    - Loss curves at same steps
    - Final metrics
    - Performance (tokens/sec, runtime)
"""

import argparse
import sys
from typing import Optional

import wandb


def get_metric(data: dict, *keys: str) -> Optional[float]:
    """Get first available metric from possible key names."""
    for key in keys:
        if key in data and data[key] is not None:
            return data[key]
    return None


def parse_run_path(path: str, default_project: str = None, default_entity: str = None) -> tuple[str, str, str]:
    """Parse run path into (entity, project, run_id)."""
    parts = path.split("/")
    if len(parts) == 3:
        return parts[0], parts[1], parts[2]
    elif len(parts) == 2:
        return default_entity, parts[0], parts[1]
    elif len(parts) == 1:
        return default_entity, default_project, parts[0]
    else:
        raise ValueError(f"Invalid run path: {path}")


def get_loss_at_steps(history: list[dict], steps: list[int]) -> dict[int, float]:
    """Get loss values at specific steps."""
    result = {}
    step_key = None
    loss_key = None
    
    # Find the right keys
    if history:
        row = history[0]
        for k in ["_step", "step", "global_step", "train/global_step"]:
            if k in row:
                step_key = k
                break
        for k in ["train/loss", "loss", "train_loss"]:
            if k in row:
                loss_key = k
                break
    
    if not step_key or not loss_key:
        return result
    
    # Build step -> loss map
    step_loss = {}
    for row in history:
        s = row.get(step_key)
        l = row.get(loss_key)
        if s is not None and l is not None:
            step_loss[int(s)] = l
    
    # Find closest step for each target
    for target in steps:
        if target in step_loss:
            result[target] = step_loss[target]
        else:
            # Find closest
            closest = min(step_loss.keys(), key=lambda x: abs(x - target), default=None)
            if closest and abs(closest - target) < target * 0.1:  # Within 10%
                result[target] = step_loss[closest]
    
    return result


def compare_configs(config_a: dict, config_b: dict) -> dict:
    """Compare two configs and return differences."""
    all_keys = set(config_a.keys()) | set(config_b.keys())
    
    # Important keys to highlight
    important = {
        "learning_rate", "lr", "num_train_epochs", "num_epochs", "max_steps",
        "per_device_train_batch_size", "batch_size", "gradient_accumulation_steps",
        "warmup_steps", "warmup_ratio", "weight_decay", "adam_epsilon",
        "model_name", "model_name_or_path", "base_model",
        "lora_r", "lora_alpha", "lora_dropout",
        "max_seq_length", "max_length",
    }
    
    same = {}
    different = {}
    only_a = {}
    only_b = {}
    
    for key in all_keys:
        in_a = key in config_a
        in_b = key in config_b
        
        if in_a and in_b:
            if config_a[key] == config_b[key]:
                if key in important:
                    same[key] = config_a[key]
            else:
                different[key] = {"a": config_a[key], "b": config_b[key]}
        elif in_a:
            if key in important:
                only_a[key] = config_a[key]
        else:
            if key in important:
                only_b[key] = config_b[key]
    
    return {
        "same": same,
        "different": different,
        "only_a": only_a,
        "only_b": only_b,
    }


def print_comparison(run_a, run_b, history_a: list, history_b: list, config_diff: dict):
    """Print side-by-side comparison."""
    print(f"\n{'='*70}")
    print("🔬 RUN COMPARISON")
    print(f"{'='*70}")
    
    # Basic info
    print(f"\n{'Run A':<35} {'Run B':<35}")
    print(f"{'-'*35} {'-'*35}")
    print(f"{run_a.project}/{run_a.name:<25} {run_b.project}/{run_b.name:<25}")
    print(f"ID: {run_a.id:<29} ID: {run_b.id:<29}")
    print(f"State: {run_a.state:<27} State: {run_b.state:<27}")
    
    # Runtime
    summary_a = run_a.summary._json_dict
    summary_b = run_b.summary._json_dict
    runtime_a = summary_a.get("_runtime", 0) / 3600
    runtime_b = summary_b.get("_runtime", 0) / 3600
    print(f"Runtime: {runtime_a:<24.2f}h Runtime: {runtime_b:<24.2f}h")
    
    # Config differences
    print(f"\n⚙️ CONFIG DIFFERENCES")
    print("-" * 70)
    if config_diff["different"]:
        for key, vals in config_diff["different"].items():
            print(f"   {key}:")
            print(f"      A: {vals['a']}")
            print(f"      B: {vals['b']}")
    else:
        print("   No differences in key config values")
    
    if config_diff["only_a"]:
        print(f"\n   Only in A: {config_diff['only_a']}")
    if config_diff["only_b"]:
        print(f"\n   Only in B: {config_diff['only_b']}")
    
    # Loss comparison
    print(f"\n📉 LOSS COMPARISON")
    print("-" * 70)
    
    # Get losses at various steps
    loss_a = [get_metric(r, "train/loss", "loss") for r in history_a if get_metric(r, "train/loss", "loss")]
    loss_b = [get_metric(r, "train/loss", "loss") for r in history_b if get_metric(r, "train/loss", "loss")]
    
    if loss_a and loss_b:
        print(f"   {'Metric':<20} {'Run A':<20} {'Run B':<20} {'Winner':<10}")
        print(f"   {'-'*20} {'-'*20} {'-'*20} {'-'*10}")
        
        # Starting loss
        winner = "A" if loss_a[0] < loss_b[0] else "B" if loss_b[0] < loss_a[0] else "Tie"
        print(f"   {'Start loss':<20} {loss_a[0]:<20.4f} {loss_b[0]:<20.4f} {winner:<10}")
        
        # Current/final loss
        winner = "A ✓" if loss_a[-1] < loss_b[-1] else "B ✓" if loss_b[-1] < loss_a[-1] else "Tie"
        print(f"   {'Current loss':<20} {loss_a[-1]:<20.4f} {loss_b[-1]:<20.4f} {winner:<10}")
        
        # Min loss
        min_a, min_b = min(loss_a), min(loss_b)
        winner = "A ✓" if min_a < min_b else "B ✓" if min_b < min_a else "Tie"
        print(f"   {'Min loss':<20} {min_a:<20.4f} {min_b:<20.4f} {winner:<10}")
        
        # Improvement %
        imp_a = (1 - loss_a[-1] / loss_a[0]) * 100 if loss_a[0] > 0 else 0
        imp_b = (1 - loss_b[-1] / loss_b[0]) * 100 if loss_b[0] > 0 else 0
        winner = "A ✓" if imp_a > imp_b else "B ✓" if imp_b > imp_a else "Tie"
        print(f"   {'Improvement %':<20} {imp_a:<20.1f} {imp_b:<20.1f} {winner:<10}")
    else:
        print("   Insufficient loss data for comparison")
    
    # Gradient comparison
    print(f"\n📊 GRADIENT NORM")
    print("-" * 70)
    grads_a = [get_metric(r, "train/grad_norm", "grad_norm") for r in history_a if get_metric(r, "train/grad_norm", "grad_norm")]
    grads_b = [get_metric(r, "train/grad_norm", "grad_norm") for r in history_b if get_metric(r, "train/grad_norm", "grad_norm")]
    
    if grads_a and grads_b:
        mean_a = sum(grads_a) / len(grads_a)
        mean_b = sum(grads_b) / len(grads_b)
        print(f"   Mean: {mean_a:.4f} (A) vs {mean_b:.4f} (B)")
        print(f"   Max:  {max(grads_a):.4f} (A) vs {max(grads_b):.4f} (B)")
    
    # Eval metrics
    print(f"\n🎯 EVAL METRICS")
    print("-" * 70)
    eval_loss_a = get_metric(summary_a, "eval/loss", "eval_loss")
    eval_loss_b = get_metric(summary_b, "eval/loss", "eval_loss")
    eval_acc_a = get_metric(summary_a, "eval/accuracy", "eval_acc", "accuracy")
    eval_acc_b = get_metric(summary_b, "eval/accuracy", "eval_acc", "accuracy")
    
    if eval_loss_a or eval_loss_b:
        print(f"   Eval Loss: {eval_loss_a or 'N/A'} (A) vs {eval_loss_b or 'N/A'} (B)")
    if eval_acc_a or eval_acc_b:
        print(f"   Eval Acc:  {eval_acc_a or 'N/A'} (A) vs {eval_acc_b or 'N/A'} (B)")
    if not eval_loss_a and not eval_loss_b and not eval_acc_a and not eval_acc_b:
        print("   No eval metrics available")
    
    # Performance
    print(f"\n⚡ PERFORMANCE")
    print("-" * 70)
    tps_a = get_metric(summary_a, "train/train_tokens_per_second", "tokens_per_second")
    tps_b = get_metric(summary_b, "train/train_tokens_per_second", "tokens_per_second")
    if tps_a or tps_b:
        print(f"   Tokens/sec: {tps_a or 'N/A'} (A) vs {tps_b or 'N/A'} (B)")
    
    steps_a = get_metric(summary_a, "train/global_step", "global_step", "_step")
    steps_b = get_metric(summary_b, "train/global_step", "global_step", "_step")
    if steps_a and steps_b and runtime_a > 0 and runtime_b > 0:
        sph_a = steps_a / runtime_a
        sph_b = steps_b / runtime_b
        print(f"   Steps/hour: {sph_a:.1f} (A) vs {sph_b:.1f} (B)")
    
    # Verdict
    print(f"\n{'='*70}")
    print("📋 VERDICT")
    print("-" * 70)
    
    if loss_a and loss_b:
        if loss_a[-1] < loss_b[-1]:
            diff = ((loss_b[-1] - loss_a[-1]) / loss_b[-1]) * 100
            print(f"   🏆 Run A has {diff:.1f}% lower loss")
        elif loss_b[-1] < loss_a[-1]:
            diff = ((loss_a[-1] - loss_b[-1]) / loss_a[-1]) * 100
            print(f"   🏆 Run B has {diff:.1f}% lower loss")
        else:
            print("   🤝 Runs are performing similarly")
    
    print(f"{'='*70}\n")


def main():
    parser = argparse.ArgumentParser(description="Compare two W&B runs")
    parser.add_argument("run_a", help="First run path")
    parser.add_argument("run_b", help="Second run path")
    parser.add_argument("--project", "-p", help="Default project")
    parser.add_argument("--entity", "-e", help="Default entity")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    api = wandb.Api()
    
    # Parse run paths
    try:
        entity_a, project_a, run_id_a = parse_run_path(args.run_a, args.project, args.entity)
        entity_b, project_b, run_id_b = parse_run_path(args.run_b, args.project, args.entity)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Build paths
    path_a = f"{entity_a}/{project_a}/{run_id_a}" if entity_a else f"{project_a}/{run_id_a}"
    path_b = f"{entity_b}/{project_b}/{run_id_b}" if entity_b else f"{project_b}/{run_id_b}"
    
    # Fetch runs
    try:
        run_a = api.run(path_a)
        run_b = api.run(path_b)
    except wandb.errors.CommError as e:
        print(f"Error fetching runs: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Fetch histories
    history_a = list(run_a.scan_history())
    history_b = list(run_b.scan_history())
    
    # Compare configs
    config_diff = compare_configs(run_a.config, run_b.config)
    
    if args.json:
        import json
        output = {
            "run_a": {"id": run_a.id, "name": run_a.name, "project": run_a.project, "state": run_a.state},
            "run_b": {"id": run_b.id, "name": run_b.name, "project": run_b.project, "state": run_b.state},
            "config_diff": config_diff,
        }
        print(json.dumps(output, indent=2, default=str))
    else:
        print_comparison(run_a, run_b, history_a, history_b, config_diff)


if __name__ == "__main__":
    main()
```

### scripts/run_details.py

```python
#!/usr/bin/env python3
"""
Get details for a specific W&B run.

Usage:
    python run_details.py ENTITY/PROJECT RUN_ID [--metrics KEY1,KEY2] [--json]

Examples:
    python run_details.py myteam/training abc123
    python run_details.py myteam/training abc123 --metrics loss,accuracy
    python run_details.py myteam/training abc123 --json
"""

import argparse
import json

import wandb


def main():
    parser = argparse.ArgumentParser(description="Get W&B run details")
    parser.add_argument("path", help="entity/project path")
    parser.add_argument("run_id", help="Run ID")
    parser.add_argument("--metrics", help="Comma-separated metric keys to fetch history")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    api = wandb.Api()
    
    try:
        run = api.run(f"{args.path}/{args.run_id}")
    except Exception as e:
        print(f"Error fetching run: {e}")
        return 1

    result = {
        "id": run.id,
        "name": run.name,
        "state": run.state,
        "created_at": run.created_at,
        "updated_at": getattr(run, "updated_at", None),
        "url": run.url,
        "config": dict(run.config),
        "summary": dict(run.summary),
        "tags": run.tags,
    }
    
    # Fetch specific metrics history if requested
    if args.metrics:
        keys = [k.strip() for k in args.metrics.split(",")]
        try:
            history = run.history(keys=keys)
            result["history"] = history.to_dict(orient="records") if not history.empty else []
        except Exception as e:
            result["history_error"] = str(e)

    if args.json:
        print(json.dumps(result, indent=2, default=str))
    else:
        status_icon = {"running": "🔄", "finished": "✅", "failed": "❌", "crashed": "💥", "canceled": "⏹️"}.get(run.state, "❓")
        print(f"{status_icon} {run.name}")
        print(f"   State: {run.state}")
        print(f"   ID: {run.id}")
        print(f"   Created: {run.created_at}")
        print(f"   URL: {run.url}")
        print()
        
        if run.tags:
            print(f"   Tags: {', '.join(run.tags)}")
            print()
        
        if run.config:
            print("   Config:")
            for k, v in list(run.config.items())[:10]:  # Limit to 10
                print(f"      {k}: {v}")
            if len(run.config) > 10:
                print(f"      ... and {len(run.config) - 10} more")
            print()
        
        if run.summary:
            print("   Summary (final metrics):")
            for k, v in list(run.summary.items())[:15]:  # Limit to 15
                if not k.startswith("_"):
                    print(f"      {k}: {v}")
            print()

    return 0


if __name__ == "__main__":
    exit(main())
```

### scripts/watch_runs.py

```python
#!/usr/bin/env python3
"""
Watch all running W&B jobs with quick health summaries.

Usage:
    watch_runs.py ENTITY [--projects PROJECT1,PROJECT2,...]
    watch_runs.py ENTITY --all-projects
    watch_runs.py  # uses default entity from config

Designed for morning briefings and periodic monitoring.
"""

import argparse
import sys
from datetime import datetime, timezone
from typing import Optional

import wandb


def get_metric(row: dict, *keys: str) -> Optional[float]:
    """Get first available metric from possible key names."""
    for key in keys:
        if key in row and row[key] is not None:
            return row[key]
    return None


def quick_health_check(run) -> dict:
    """Quick health assessment without full history scan."""
    result = {
        "run_id": run.id,
        "name": run.name,
        "project": run.project,
        "state": run.state,
        "issues": [],
        "status": "healthy",
    }
    
    # Runtime
    summary = run.summary._json_dict
    runtime = summary.get("_runtime", 0)
    result["runtime_hours"] = runtime / 3600
    
    # Heartbeat check
    if run.heartbeat_at:
        hb = datetime.fromisoformat(run.heartbeat_at.replace("Z", "+00:00"))
        now = datetime.now(timezone.utc)
        mins_since = (now - hb).total_seconds() / 60
        result["heartbeat_mins"] = mins_since
        if mins_since > 30:
            result["issues"].append(f"STALLED ({mins_since:.0f}m no heartbeat)")
            result["status"] = "critical"
        elif mins_since > 10:
            result["issues"].append(f"Slow heartbeat ({mins_since:.1f}m)")
            result["status"] = "warning"
    
    # Loss from summary
    loss = get_metric(summary, "train/loss", "loss", "train_loss")
    if loss is not None:
        result["loss"] = loss
    
    # Gradient norm from summary
    grad = get_metric(summary, "train/grad_norm", "grad_norm")
    if grad is not None:
        result["grad_norm"] = grad
        if grad > 10:
            result["issues"].append(f"Exploding gradients ({grad:.2f})")
            result["status"] = "critical" if result["status"] != "critical" else result["status"]
        elif grad > 5:
            result["issues"].append(f"High gradients ({grad:.2f})")
            if result["status"] == "healthy":
                result["status"] = "warning"
    
    # Progress
    epoch = get_metric(summary, "train/epoch", "epoch")
    step = get_metric(summary, "train/global_step", "global_step", "step")
    if epoch is not None:
        result["epoch"] = epoch
    if step is not None:
        result["step"] = int(step)
    
    # Config for context
    config = run.config
    total_epochs = config.get("num_train_epochs", config.get("num_epochs"))
    if total_epochs and epoch:
        result["progress_pct"] = (epoch / total_epochs) * 100
    
    return result


def get_running_runs(api, entity: str, projects: Optional[list[str]] = None) -> list:
    """Get all running runs across specified projects."""
    running = []
    
    if projects:
        project_list = projects
    else:
        # Get all projects for entity
        try:
            project_list = [p.name for p in api.projects(entity)]
        except Exception:
            project_list = []
    
    for project in project_list:
        try:
            runs = api.runs(f"{entity}/{project}", {"state": "running"}, per_page=20)
            running.extend(list(runs))
        except Exception:
            pass  # Project might not exist or no access
    
    return running


def get_recent_finished(api, entity: str, projects: Optional[list[str]] = None, hours: int = 24) -> list:
    """Get recently finished/failed runs."""
    from datetime import timedelta
    
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    cutoff_str = cutoff.strftime("%Y-%m-%dT%H:%M:%S")
    
    finished = []
    
    if projects:
        project_list = projects
    else:
        try:
            project_list = [p.name for p in api.projects(entity)]
        except Exception:
            project_list = []
    
    for project in project_list:
        try:
            # Get finished runs
            runs = api.runs(f"{entity}/{project}", {
                "$and": [
                    {"state": {"$in": ["finished", "failed", "crashed"]}},
                    {"created_at": {"$gt": cutoff_str}}
                ]
            }, per_page=10)
            finished.extend(list(runs))
        except Exception:
            pass
    
    return finished


def print_report(running: list, recent: list, entity: str):
    """Print the watch report."""
    print(f"\n{'='*70}")
    print(f"🔭 W&B WATCH - {entity}")
    print(f"{'='*70}")
    
    # Running jobs
    print(f"\n🟢 RUNNING ({len(running)})")
    print("-" * 70)
    
    if not running:
        print("   No jobs currently running")
    else:
        for run in running:
            health = quick_health_check(run)
            
            # Status emoji
            status_emoji = {"healthy": "✅", "warning": "⚠️", "critical": "🚨"}
            emoji = status_emoji.get(health["status"], "❓")
            
            # Progress string
            progress = ""
            if "progress_pct" in health:
                progress = f" ({health['progress_pct']:.0f}%)"
            elif "epoch" in health:
                progress = f" (ep {health['epoch']:.2f})"
            elif "step" in health:
                progress = f" (step {health['step']})"
            
            # Loss string
            loss_str = f" loss={health['loss']:.4f}" if "loss" in health else ""
            
            print(f"   {emoji} {health['project']}/{health['name']}{progress}{loss_str}")
            print(f"      Runtime: {health['runtime_hours']:.1f}h | ID: {health['run_id']}")
            
            if health["issues"]:
                for issue in health["issues"]:
                    print(f"      ⚠️ {issue}")
            print()
    
    # Recent finished/failed
    failed = [r for r in recent if r.state in ("failed", "crashed")]
    finished = [r for r in recent if r.state == "finished"]
    
    if failed:
        print(f"\n🔴 FAILED/CRASHED (last 24h): {len(failed)}")
        print("-" * 70)
        for run in failed[:5]:
            print(f"   💀 {run.project}/{run.name} ({run.state})")
            print(f"      ID: {run.id} | Created: {run.created_at}")
    
    if finished:
        print(f"\n✅ FINISHED (last 24h): {len(finished)}")
        print("-" * 70)
        for run in finished[:5]:
            summary = run.summary._json_dict
            loss = get_metric(summary, "train/loss", "loss", "eval/loss")
            loss_str = f" | Final loss: {loss:.4f}" if loss else ""
            print(f"   ✓ {run.project}/{run.name}{loss_str}")
    
    print(f"\n{'='*70}\n")


def main():
    parser = argparse.ArgumentParser(description="Watch W&B training runs")
    parser.add_argument("entity", nargs="?", default="chrisvoncsefalvay", help="W&B entity (username/org)")
    parser.add_argument("--projects", "-p", help="Comma-separated project names")
    parser.add_argument("--all-projects", "-a", action="store_true", help="Check all projects")
    parser.add_argument("--hours", type=int, default=24, help="Hours to look back for finished runs")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    api = wandb.Api()
    
    projects = None
    if args.projects:
        projects = [p.strip() for p in args.projects.split(",")]
    elif not args.all_projects:
        # Default projects to check
        projects = ["med_school_llama", "llamafactory", "grpo-clinical-reasoning", "dx-reasoning-qwen", "usmle-reasoning"]
    
    running = get_running_runs(api, args.entity, projects)
    recent = get_recent_finished(api, args.entity, projects, args.hours)
    
    if args.json:
        import json
        output = {
            "entity": args.entity,
            "running": [quick_health_check(r) for r in running],
            "recent_failed": [{"id": r.id, "name": r.name, "project": r.project, "state": r.state} 
                            for r in recent if r.state in ("failed", "crashed")],
            "recent_finished": [{"id": r.id, "name": r.name, "project": r.project} 
                               for r in recent if r.state == "finished"],
        }
        print(json.dumps(output, indent=2, default=str))
    else:
        print_report(running, recent, args.entity)


if __name__ == "__main__":
    main()
```

