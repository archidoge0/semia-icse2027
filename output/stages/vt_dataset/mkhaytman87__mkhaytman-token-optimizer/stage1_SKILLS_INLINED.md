---
name: token-optimizer
description: Automatically analyze and reduce OpenClaw token waste through context compression, tool-call deduplication insights, model selection guidance, and session hygiene checks. Use when sessions are nearing context limits, costs are climbing, or you want proactive token optimization before expensive tasks.
---

# Token Optimizer

## Overview

Use this skill to optimize OpenClaw token usage with a local CLI that performs analysis, compression snapshots, health checks, cleanup planning, and preflight token budgeting.

## Quick Start

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --analyze --period 7d
```

## Core Commands

1) Enable local optimizer config:

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --enable
```

2) Optimization analysis:

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --analyze --period 7d
```

3) Force context compression snapshot:

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --compress --threshold 0.7 --session agent:main:main
```

4) Session health check:

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --health-check --active-minutes 120
```

5) Auto-cleanup planning and apply:

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --cleanup
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --cleanup --apply
```

## Preflight Optimization

Use preflight planning before expensive task batches:

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize \
  --preflight /path/to/actions.json \
  --session-limit 180000
```

`actions.json` should be a JSON array of planned operations, for example:

```json
[
  {"type": "web_search", "query": "..."},
  {"type": "web_fetch", "url": "..."},
  {"type": "summarize", "target": "youtube"}
]
```

## Output Artifacts

- Compression snapshots: `$OPENCLAW_WORKSPACE/token-usage/compressed/`
- Optional JSON output: `--format json --output /path/file.json`
- Baseline config (from `--enable`): `$OPENCLAW_WORKSPACE/token-usage/token-optimizer.config.json`

## Defaults

Default behavior is configured in:

- `config/defaults.json`

Override with:

```bash
$OPENCLAW_SKILLS_DIR/token-optimizer/scripts/token-optimize --config /path/custom.json --analyze
```

## Resources

- `scripts/token_optimize.py`: main CLI
- `src/optimizer.py`: core optimization engine
- `src/models.py`: model selection logic
- `src/compression.py`: context compression helpers
- `src/cleanup.py`: session hygiene evaluation
- `references/operating-notes.md`: implementation details and safe-operating guidance

## Validation

```bash
python3 $OPENCLAW_SKILLS_DIR/.system/skill-creator/scripts/quick_validate.py \
  $OPENCLAW_SKILLS_DIR/token-optimizer
```

## [Additional Markdown]

### examples/usage.md

# Usage Examples

```bash
# Enable local baseline config
token-optimize --enable

# Analyze last 7 days
token-optimize --analyze --period 7d

# Export analysis JSON
token-optimize --analyze --period 30d --format json --output /tmp/token-opt-report.json

# Generate compressed session context
token-optimize --compress --session agent:main:main --threshold 0.8

# Health check and cleanup planning
token-optimize --health-check --active-minutes 120
token-optimize --cleanup

# Apply cleanup (gateway restart when stuck sessions detected)
token-optimize --cleanup --apply
```

### references/operating-notes.md

# Token Optimizer Operating Notes

## What It Optimizes

- Context pressure: detects sessions approaching context limits.
- Tool-call redundancy: estimates duplicate tool calls from transcript history.
- Verbose outputs: flags oversized `toolResult` payloads.
- Model fit: identifies simple tasks running on expensive models.
- Session hygiene: finds stuck/urgent sessions and proposes safe cleanup actions.

## Safety Model

- `--cleanup` is plan-only by default.
- `--cleanup --apply` currently performs only one automated action:
  - `openclaw gateway restart` if stuck sessions are detected.
- It does not delete files, reset state, or remove sessions.

## Compression Behavior

`--compress` does not mutate the live session transcript.
It creates an external compressed context file that can be reused in new sessions.

## Limits and Heuristics

- Tool token attribution is estimated from assistant `usage.totalTokens` split across tool calls in the same assistant message.
- Preflight estimates are coarse-grained and intended for planning, not billing.
- Model optimization recommendations are heuristic (keyword complexity + model choice).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mkhaytman87",
  "slug": "mkhaytman-token-optimizer",
  "displayName": "Token Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770917533203,
    "commit": "https://github.com/openclaw/skills/commit/7abfc1da890275df6972172173136c221b02fbf1"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Token Optimizer"
  short_description: "Optimize OpenClaw token usage and session hygiene"
  default_prompt: "Use $token-optimizer to analyze and reduce token waste across sessions."
```

### config/defaults.json

```json
{
  "compression": {
    "enabled": true,
    "threshold": 0.85,
    "preserveRecentMessages": 20,
    "offloadToFiles": true
  },
  "models": {
    "autoSelect": true,
    "preferences": {
      "simple": "anthropic/claude-3-5-sonnet-latest",
      "balanced": "anthropic/claude-sonnet-4-20250514",
      "complex": "anthropic/claude-opus-4-6"
    }
  },
  "toolOptimization": {
    "caching": true,
    "deduplication": true,
    "truncation": true,
    "batchOperations": true,
    "largeOutputChars": 4000
  },
  "sessionManagement": {
    "autoCleanup": true,
    "resetThreshold": 0.95,
    "maxIdleMinutes": 30
  },
  "alerts": {
    "warnAt": 0.8,
    "urgentAt": 0.9,
    "notifyUser": true
  }
}
```

### package.json

```json
{
  "name": "token-optimizer",
  "version": "1.0.0",
  "description": "OpenClaw token optimization skill with analysis, compression, and session hygiene tooling.",
  "private": true,
  "bin": {
    "token-optimize": "scripts/token-optimize"
  },
  "engines": {
    "node": ">=18"
  }
}
```

### scripts/install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd -- "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
chmod +x "$SCRIPT_DIR/token-optimize" "$SCRIPT_DIR/token_optimize.py"
echo "Installed token-optimizer scripts."
```

### scripts/token_optimize.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
SRC_DIR = SKILL_DIR / "src"
CONFIG_DIR = SKILL_DIR / "config"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from optimizer import TokenOptimizer  # noqa: E402


def merge_dict(base: dict, override: dict) -> dict:
    out = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge_dict(out[k], v)
        else:
            out[k] = v
    return out


def load_config(config_path: Path | None) -> dict:
    defaults = json.loads((CONFIG_DIR / "defaults.json").read_text(encoding="utf-8"))
    if config_path is None:
        return defaults
    override = json.loads(config_path.read_text(encoding="utf-8"))
    return merge_dict(defaults, override)


def print_text_analyze(report: dict) -> None:
    print(f"TOKEN OPTIMIZATION ANALYSIS ({report['period']})")
    print("=" * 44)
    print(f"Sessions analyzed: {report['sessionsAnalyzed']}")
    print(f"Total tokens: {report['totalTokens']:,}")
    print(f"Near-limit sessions: {report['nearLimitSessions']}")
    print("")

    print("Top Sessions:")
    for s in report["topSessions"][:8]:
        util = (s["totalTokens"] / max(1, s["contextTokens"]))
        print(f"- {s['sessionKey']} :: {s['totalTokens']:,} ({util:.0%}) [{s['model']}]")
    print("")

    print("Tool Hotspots:")
    tool_calls = report["toolStats"].get("toolCalls", {})
    top_tools = sorted(tool_calls.items(), key=lambda kv: kv[1], reverse=True)[:10]
    for name, count in top_tools:
        dups = report["toolStats"].get("duplicateCalls", {}).get(name, 0)
        big = report["toolStats"].get("largeToolOutputs", {}).get(name, 0)
        print(f"- {name}: calls={count} duplicate={dups} large_outputs={big}")
    print("")

    model_opt = report["modelOptimization"]
    print("Model Optimization:")
    print(f"- candidate_sessions: {model_opt['count']}")
    print(f"- estimated_savings: {model_opt['estimatedSavings']:,} tokens")
    print("")

    savings = report["estimatedSavings"]
    print("Estimated Savings:")
    print(f"- model_selection: {savings['modelSelection']:,}")
    print(f"- deduplication: {savings['deduplication']:,}")
    print(f"- truncation: {savings['truncation']:,}")
    print(f"- total: {savings['total']:,}")

    usage = report.get("usageCost")
    if usage:
        print("")
        print("Cost Context (gateway usage-cost):")
        totals = usage.get("totals") if isinstance(usage.get("totals"), dict) else {}
        total_cost = usage.get("totalCostUsd", totals.get("totalCost"))
        total_tokens = usage.get("totalTokens", totals.get("totalTokens"))
        if total_cost is not None:
            print(f"- total_cost_usd: ${total_cost}")
        if total_tokens is not None:
            print(f"- total_tokens: {total_tokens}")


def print_text_health(report: dict) -> None:
    print("SESSION HEALTH CHECK")
    print("=" * 24)
    print(f"Sessions checked: {report['count']}")
    print("Status summary:")
    for status, count in sorted(report["statusSummary"].items()):
        print(f"- {status}: {count}")

    important = [s for s in report["sessions"] if s["status"] in ("stuck", "urgent", "warning")]
    important = sorted(important, key=lambda s: (s["status"], s["utilization"]), reverse=True)[:20]
    if important:
        print("")
        print("Flagged sessions:")
        for s in important:
            print(
                f"- [{s['status']}] {s['key']} :: {s['total_tokens']:,}/{s['context_tokens']:,} "
                f"({s['utilization']:.0%}) age={s['age_minutes']:.0f}m reason={s['reason']}"
            )


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Optimize OpenClaw token usage and session hygiene.")
    p.add_argument("--config", type=Path, default=None, help="Override config JSON")
    p.add_argument("--format", choices=["text", "json"], default="text", help="Output format")
    p.add_argument("--output", type=Path, default=None, help="Write output to path")

    p.add_argument("--enable", action="store_true", help="Write local token optimizer config to workspace")
    p.add_argument("--analyze", action="store_true", help="Analyze token usage and optimization opportunities")
    p.add_argument("--period", default="7d", help="Period for analyze (e.g. 1d, 7d, 30d)")

    p.add_argument("--compress", action="store_true", help="Generate compressed context file for a session")
    p.add_argument("--session", default=None, help="Session key (or substring) for compression")
    p.add_argument("--threshold", type=float, default=0.8, help="Compression threshold (0-1)")
    p.add_argument("--keep-recent", type=int, default=20, help="Recent messages to preserve in compressed summary")

    p.add_argument("--health-check", action="store_true", help="Check session health and token pressure")
    p.add_argument("--active-minutes", type=int, default=None, help="Only include sessions active within this window")

    p.add_argument("--cleanup", action="store_true", help="Build cleanup plan for stuck sessions")
    p.add_argument("--apply", action="store_true", help="Apply cleanup actions (currently gateway restart only)")

    p.add_argument("--preflight", type=Path, default=None, help="JSON file with planned actions to preflight optimize")
    p.add_argument("--session-limit", type=int, default=180000, help="Session token limit for preflight planner")

    return p.parse_args()


def write_result(result: dict, fmt: str, output: Path | None) -> None:
    if fmt == "json":
        payload = json.dumps(result, indent=2, sort_keys=False) + "\n"
    else:
        payload = ""
    if output:
        output.parent.mkdir(parents=True, exist_ok=True)
        if fmt == "json":
            output.write_text(payload, encoding="utf-8")
        else:
            # text output already printed to stdout in command branches
            output.write_text(json.dumps(result, indent=2, sort_keys=False) + "\n", encoding="utf-8")
        print(f"Wrote output to {output}", file=sys.stderr)
    elif fmt == "json":
        print(payload, end="")


def main() -> int:
    args = parse_args()
    config = load_config(args.config)
    optimizer = TokenOptimizer(config=config)

    actions = [args.enable, args.analyze, args.compress, args.health_check, args.cleanup, args.preflight is not None]
    if sum(bool(x) for x in actions) != 1:
        print(
            "Choose exactly one primary action: --enable | --analyze | --compress | --health-check | --cleanup | --preflight",
            file=sys.stderr,
        )
        return 2

    if args.enable:
        cfg_path = Path.home() / ".openclaw/workspace/token-usage/token-optimizer.config.json"
        cfg_path.parent.mkdir(parents=True, exist_ok=True)
        cfg_path.write_text(json.dumps(config, indent=2, sort_keys=False) + "\n", encoding="utf-8")
        result = {
            "enabled": True,
            "configPath": str(cfg_path),
            "message": "Token optimizer config written. Use this with --config or as your baseline profile.",
        }
        if args.format == "text":
            print("Token optimizer enabled.")
            print(f"Config: {cfg_path}")
        write_result(result, args.format, args.output)
        return 0

    if args.analyze:
        report = optimizer.analyze(period=args.period)
        if args.format == "text":
            print_text_analyze(report)
        write_result(report, args.format, args.output)
        return 0

    if args.compress:
        result = optimizer.compress_session(session_key=args.session, threshold=args.threshold, keep_recent=args.keep_recent)
        if args.format == "text":
            print("Compression complete:")
            print(f"- session: {result['sessionKey']}")
            print(f"- output: {result['output']}")
            print(f"- utilization: {result['utilization']:.0%}")
            print(f"- threshold: {result['threshold']:.0%}")
        write_result(result, args.format, args.output)
        return 0

    if args.health_check:
        report = optimizer.health_check(active_minutes=args.active_minutes)
        if args.format == "text":
            print_text_health(report)
        write_result(report, args.format, args.output)
        return 0

    if args.cleanup:
        result = optimizer.apply_cleanup() if args.apply else optimizer.cleanup_plan()
        if args.format == "text":
            if args.apply:
                print(result.get("message", "Cleanup applied."))
            else:
                print("Cleanup plan")
                print("=" * 12)
                print(f"stuck: {result['stuckCount']}  urgent: {result['urgentCount']}")
                for action in result.get("actions", [])[:30]:
                    print(f"- {action['action']} :: {action['sessionKey']} ({action['reason']})")
        write_result(result, args.format, args.output)
        return 0

    if args.preflight is not None:
        actions = json.loads(args.preflight.read_text(encoding="utf-8"))
        if not isinstance(actions, list):
            raise RuntimeError("--preflight file must contain a JSON array of actions")
        result = optimizer.preflight_optimize(actions, session_limit=args.session_limit)
        if args.format == "text":
            print("PREFLIGHT TOKEN PLAN")
            print("=" * 20)
            print(f"session_limit: {result['sessionLimit']:,}")
            print(f"estimated_total: {result['estimatedTotal']:,}")
            print(f"sessions_needed: {result['sessionsNeeded']}")
            for row in result["plan"][:50]:
                print(f"- session {row['session']}: +{row['estimatedTokens']:,} :: {row['action']}")
        write_result(result, args.format, args.output)
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### src/cleanup.py

```python
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SessionHealth:
    key: str
    session_id: str
    model: str
    total_tokens: int
    context_tokens: int
    utilization: float
    age_minutes: float
    aborted_last_run: bool
    status: str
    reason: str


def session_utilization(total_tokens: int, context_tokens: int) -> float:
    if context_tokens <= 0:
        return 0.0
    return float(total_tokens) / float(context_tokens)


def evaluate_session(session: dict, warn_at: float, urgent_at: float, max_idle_minutes: int) -> SessionHealth:
    total = int(session.get("totalTokens") or 0)
    ctx = int(session.get("contextTokens") or 0)
    util = session_utilization(total, ctx)
    age_ms = int(session.get("ageMs") or 0)
    age_min = age_ms / 60000.0
    aborted = bool(session.get("abortedLastRun"))

    status = "healthy"
    reason = "within thresholds"

    if util >= urgent_at:
        status = "urgent"
        reason = f"context utilization {util:.0%}"
    elif util >= warn_at:
        status = "warning"
        reason = f"context utilization {util:.0%}"

    if aborted and util >= 0.9:
        status = "stuck"
        reason = "aborted run near context limit"
    elif age_min > max_idle_minutes and util >= warn_at:
        if status == "healthy":
            status = "warning"
        reason = f"idle {age_min:.0f}m with high token usage"

    return SessionHealth(
        key=str(session.get("key") or ""),
        session_id=str(session.get("sessionId") or ""),
        model=str(session.get("model") or "unknown"),
        total_tokens=total,
        context_tokens=ctx,
        utilization=util,
        age_minutes=age_min,
        aborted_last_run=aborted,
        status=status,
        reason=reason,
    )
```

### src/compression.py

```python
from __future__ import annotations

from collections import Counter


def text_blocks(content: object, max_chars: int = 500) -> str:
    if isinstance(content, str):
        return content[:max_chars]
    if not isinstance(content, list):
        return ""
    out: list[str] = []
    size = 0
    for block in content:
        if not isinstance(block, dict):
            continue
        if block.get("type") != "text":
            continue
        text = block.get("text")
        if not isinstance(text, str) or not text:
            continue
        if size >= max_chars:
            break
        chunk = text[: max_chars - size]
        out.append(chunk)
        size += len(chunk)
    return "\n".join(out)


def summarize_transcript_events(events: list[dict], keep_recent: int = 20) -> dict:
    first_user = ""
    recent: list[dict] = []
    tool_calls = Counter()

    for event in events:
        if event.get("type") != "message":
            continue
        msg = event.get("message")
        if not isinstance(msg, dict):
            continue

        role = msg.get("role")
        if role == "user" and not first_user:
            first_user = text_blocks(msg.get("content"), max_chars=2000)

        if role == "assistant":
            for part in msg.get("content", []):
                if isinstance(part, dict) and part.get("type") == "toolCall":
                    name = part.get("name")
                    if isinstance(name, str):
                        tool_calls[name] += 1

        # Keep compact recent timeline of user/assistant text only.
        if role in ("user", "assistant"):
            text = text_blocks(msg.get("content"), max_chars=280)
            if text:
                recent.append({"role": role, "text": text})

    if len(recent) > keep_recent:
        recent = recent[-keep_recent:]

    return {
        "firstUser": first_user,
        "recent": recent,
        "toolCalls": dict(tool_calls),
    }
```

### src/models.py

```python
from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class TaskComplexity:
    simple: bool
    creative: bool
    long_form: bool
    technical: bool


def analyze_task(text: str) -> TaskComplexity:
    t = (text or "").lower()
    simple = bool(re.search(r"\b(summarize|list|check|search|status|heartbeat)\b", t))
    creative = bool(re.search(r"\b(write|create|generate|design|draft|publish)\b", t))
    long_form = "article" in t or "2000+" in t or "long form" in t
    technical = bool(re.search(r"\b(code|debug|analyze|parse|script|automation|json)\b", t))
    return TaskComplexity(simple=simple, creative=creative, long_form=long_form, technical=technical)


def select_optimal_model(task_text: str, context_tokens: int, prefs: dict[str, str]) -> str:
    c = analyze_task(task_text)
    if c.simple and context_tokens < 50_000:
        return prefs.get("simple", "anthropic/claude-3-5-sonnet-latest")
    if c.creative or c.long_form:
        return prefs.get("complex", "anthropic/claude-opus-4-6")
    return prefs.get("balanced", "anthropic/claude-sonnet-4-20250514")
```

### src/optimizer.py

```python
from __future__ import annotations

import json
import re
import subprocess
from collections import Counter, defaultdict
from dataclasses import asdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from cleanup import evaluate_session
from compression import summarize_transcript_events
from models import analyze_task, select_optimal_model


class TokenOptimizer:
    def __init__(self, config: dict, openclaw_home: Path | None = None):
        self.config = config
        self.openclaw_home = openclaw_home or Path.home() / ".openclaw"
        self.sessions_dir = self.openclaw_home / "agents/main/sessions"
        self.workspace_dir = self.openclaw_home / "workspace"
        self.output_dir = self.workspace_dir / "token-usage"
        self.compressed_dir = self.output_dir / "compressed"

    def _run_json(self, args: list[str]) -> dict:
        proc = subprocess.run(args, capture_output=True, text=True, check=True)
        return json.loads(proc.stdout)

    def get_sessions(self) -> list[dict]:
        data = self._run_json(["openclaw", "sessions", "--json"])
        sessions = data.get("sessions", []) if isinstance(data, dict) else []
        return self.normalize_sessions(sessions)

    @staticmethod
    def normalize_sessions(sessions: list[dict]) -> list[dict]:
        # openclaw sessions can include both base keys and run keys that point to the same
        # session snapshot; collapse obvious duplicates to avoid double counting.
        best: dict[tuple[str, int, int], dict] = {}
        for s in sessions:
            sid = str(s.get("sessionId") or "")
            updated = int(s.get("updatedAt") or 0)
            total = int(s.get("totalTokens") or 0)
            sig = (sid, updated, total)
            current = best.get(sig)
            if current is None:
                best[sig] = s
                continue

            key_new = str(s.get("key") or "")
            key_cur = str(current.get("key") or "")
            # Prefer canonical key over run key when both exist.
            if ":run:" in key_cur and ":run:" not in key_new:
                best[sig] = s

        return list(best.values())

    def get_usage_cost(self, days: int = 30) -> dict | None:
        try:
            data = self._run_json(["openclaw", "gateway", "usage-cost", "--days", str(days), "--json"])
            return data if isinstance(data, dict) else None
        except Exception:
            return None

    @staticmethod
    def parse_period(period: str) -> timedelta:
        m = re.match(r"^(\d+)([dhwm])$", period.strip().lower())
        if not m:
            raise ValueError("Invalid period. Use 1d, 7d, 30d, 12h, 2w.")
        val = int(m.group(1))
        unit = m.group(2)
        if unit == "h":
            return timedelta(hours=val)
        if unit == "d":
            return timedelta(days=val)
        if unit == "w":
            return timedelta(weeks=val)
        if unit == "m":
            return timedelta(days=30 * val)
        raise ValueError("Unsupported period unit")

    def filter_sessions_by_period(self, sessions: list[dict], period: str) -> list[dict]:
        delta = self.parse_period(period)
        cutoff_ms = int((datetime.now(timezone.utc) - delta).timestamp() * 1000)
        return [s for s in sessions if int(s.get("updatedAt") or 0) >= cutoff_ms]

    def transcript_events(self, session_id: str) -> list[dict]:
        path = self.sessions_dir / f"{session_id}.jsonl"
        if not path.exists():
            return []
        out: list[dict] = []
        with path.open("r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    out.append(json.loads(line))
                except Exception:
                    continue
        return out

    def collect_tool_stats(self, sessions: list[dict]) -> dict:
        tool_calls = Counter()
        tool_token_est = Counter()
        duplicate_calls = Counter()
        large_tool_outputs = Counter()

        large_cutoff = int(self.config["toolOptimization"].get("largeOutputChars", 4000))

        for s in sessions:
            sid = s.get("sessionId")
            if not sid:
                continue

            seen = set()
            events = self.transcript_events(str(sid))
            for event in events:
                if event.get("type") != "message":
                    continue
                msg = event.get("message")
                if not isinstance(msg, dict):
                    continue

                role = msg.get("role")
                if role == "assistant":
                    usage = msg.get("usage") if isinstance(msg.get("usage"), dict) else {}
                    total_t = int(usage.get("totalTokens") or 0)
                    names = []
                    for part in msg.get("content", []):
                        if isinstance(part, dict) and part.get("type") == "toolCall":
                            name = part.get("name")
                            args = part.get("arguments")
                            if isinstance(name, str):
                                names.append((name, args))
                    if names:
                        share = total_t / max(1, len(names))
                        for name, args in names:
                            tool_calls[name] += 1
                            tool_token_est[name] += int(share)
                            key = f"{name}:{json.dumps(args, sort_keys=True, ensure_ascii=True)}"
                            if key in seen:
                                duplicate_calls[name] += 1
                            seen.add(key)

                elif role == "toolResult":
                    text_len = 0
                    content = msg.get("content")
                    if isinstance(content, list):
                        for part in content:
                            if isinstance(part, dict) and part.get("type") == "text":
                                text = part.get("text")
                                if isinstance(text, str):
                                    text_len += len(text)
                    if text_len >= large_cutoff:
                        name = str(msg.get("toolName") or "unknown")
                        large_tool_outputs[name] += 1

        return {
            "toolCalls": dict(tool_calls),
            "toolTokenEstimate": dict(tool_token_est),
            "duplicateCalls": dict(duplicate_calls),
            "largeToolOutputs": dict(large_tool_outputs),
        }

    def model_optimization_opportunities(self, sessions: list[dict]) -> dict:
        opportunities = []
        potential_savings = 0

        prefs = self.config.get("models", {}).get("preferences", {})
        simple_target = prefs.get("simple", "anthropic/claude-3-5-sonnet-latest")

        for s in sessions:
            key = str(s.get("key") or "")
            text = key.lower()
            model = str(s.get("model") or "")
            tokens = int(s.get("totalTokens") or 0)
            context_tokens = int(s.get("contextTokens") or 200000)

            complexity = analyze_task(text)
            recommended = select_optimal_model(text, context_tokens, prefs)
            if "opus" in model.lower() and complexity.simple:
                save = int(tokens * 0.30)
                potential_savings += save
                opportunities.append(
                    {
                        "sessionKey": key,
                        "currentModel": model,
                        "recommendedModel": recommended or simple_target,
                        "estimatedTokenSavings": save,
                        "reason": "Simple task running on Opus model",
                    }
                )

        opportunities.sort(key=lambda x: x["estimatedTokenSavings"], reverse=True)
        return {
            "count": len(opportunities),
            "estimatedSavings": potential_savings,
            "items": opportunities[:20],
        }

    def analyze(self, period: str = "7d") -> dict:
        sessions = self.get_sessions()
        recent = self.filter_sessions_by_period(sessions, period)

        total_tokens = sum(int(s.get("totalTokens") or 0) for s in recent)
        by_model = Counter(str(s.get("model") or "unknown") for s in recent)
        near_limit = [
            s
            for s in recent
            if (int(s.get("contextTokens") or 0) > 0)
            and (int(s.get("totalTokens") or 0) / int(s.get("contextTokens") or 1) >= self.config["alerts"]["warnAt"])
        ]

        tool_stats = self.collect_tool_stats(recent)
        model_opt = self.model_optimization_opportunities(recent)

        duplicate_total = sum(tool_stats["duplicateCalls"].values())
        duplicate_token_savings = int(sum(tool_stats["toolTokenEstimate"].values()) * 0.15) if duplicate_total else 0
        large_output_count = sum(tool_stats["largeToolOutputs"].values())
        truncation_savings = large_output_count * 1200

        estimated_total_savings = model_opt["estimatedSavings"] + duplicate_token_savings + truncation_savings

        top_sessions = sorted(
            recent,
            key=lambda s: int(s.get("totalTokens") or 0),
            reverse=True,
        )[:10]

        usage_cost = self.get_usage_cost(days=max(1, int(self.parse_period(period).days or 1)))

        return {
            "generatedAt": datetime.now(timezone.utc).isoformat(),
            "period": period,
            "sessionsAnalyzed": len(recent),
            "totalTokens": total_tokens,
            "nearLimitSessions": len(near_limit),
            "topSessions": [
                {
                    "sessionKey": s.get("key"),
                    "model": s.get("model"),
                    "totalTokens": int(s.get("totalTokens") or 0),
                    "contextTokens": int(s.get("contextTokens") or 0),
                }
                for s in top_sessions
            ],
            "byModel": dict(by_model),
            "toolStats": tool_stats,
            "modelOptimization": model_opt,
            "estimatedSavings": {
                "modelSelection": model_opt["estimatedSavings"],
                "deduplication": duplicate_token_savings,
                "truncation": truncation_savings,
                "total": estimated_total_savings,
            },
            "usageCost": usage_cost,
        }

    def health_check(self, active_minutes: int | None = None) -> dict:
        sessions = self.get_sessions()
        if active_minutes is not None:
            threshold_ms = active_minutes * 60000
            sessions = [s for s in sessions if int(s.get("ageMs") or 0) <= threshold_ms]

        warn_at = float(self.config["alerts"]["warnAt"])
        urgent_at = float(self.config["alerts"]["urgentAt"])
        max_idle = int(self.config["sessionManagement"]["maxIdleMinutes"])

        health = [evaluate_session(s, warn_at=warn_at, urgent_at=urgent_at, max_idle_minutes=max_idle) for s in sessions]
        by_status = Counter(h.status for h in health)

        return {
            "generatedAt": datetime.now(timezone.utc).isoformat(),
            "count": len(health),
            "statusSummary": dict(by_status),
            "sessions": [asdict(h) for h in health],
        }

    def cleanup_plan(self) -> dict:
        report = self.health_check()
        sessions = report["sessions"]
        stuck = [s for s in sessions if s["status"] == "stuck"]
        urgent = [s for s in sessions if s["status"] == "urgent"]

        actions: list[dict] = []
        for s in stuck[:20]:
            actions.append(
                {
                    "action": "restart_gateway",
                    "sessionKey": s["key"],
                    "reason": s["reason"],
                }
            )

        for s in urgent[:20]:
            actions.append(
                {
                    "action": "recommend_reset",
                    "sessionKey": s["key"],
                    "reason": s["reason"],
                }
            )

        return {
            "generatedAt": datetime.now(timezone.utc).isoformat(),
            "stuckCount": len(stuck),
            "urgentCount": len(urgent),
            "actions": actions,
        }

    def apply_cleanup(self) -> dict:
        plan = self.cleanup_plan()
        if plan["stuckCount"] <= 0:
            return {
                "applied": False,
                "message": "No stuck sessions detected; no restart applied.",
                "plan": plan,
            }

        subprocess.run(["openclaw", "gateway", "restart"], check=False)
        return {
            "applied": True,
            "message": "Gateway restart requested due to stuck sessions near context limit.",
            "plan": plan,
        }

    def compress_session(self, session_key: str | None = None, threshold: float = 0.8, keep_recent: int = 20) -> dict:
        sessions = self.get_sessions()
        target = None

        if session_key:
            q = session_key.lower()
            for s in sessions:
                k = str(s.get("key") or "").lower()
                if k == q or q in k:
                    target = s
                    break
        else:
            target = next((s for s in sessions if s.get("key") == "agent:main:main"), None)
            if target is None and sessions:
                target = sorted(sessions, key=lambda x: int(x.get("updatedAt") or 0), reverse=True)[0]

        if target is None:
            raise RuntimeError("No matching session found")

        total = int(target.get("totalTokens") or 0)
        context = int(target.get("contextTokens") or 0)
        utilization = (float(total) / float(context)) if context > 0 else 0.0

        sid = str(target.get("sessionId") or "")
        events = self.transcript_events(sid)
        summary = summarize_transcript_events(events, keep_recent=keep_recent)

        self.compressed_dir.mkdir(parents=True, exist_ok=True)
        out_path = self.compressed_dir / f"{sid}-compressed.md"

        lines = [
            f"# Compressed Context: {target.get('key')}",
            "",
            f"- Session ID: `{sid}`",
            f"- Model: `{target.get('model')}`",
            f"- Tokens: `{total}/{context}` ({utilization:.0%})",
            "",
            "## Original Task",
            summary.get("firstUser", "(no user prompt found)"),
            "",
            "## Tool Call Summary",
        ]

        tool_calls = summary.get("toolCalls", {})
        if tool_calls:
            for name, count in sorted(tool_calls.items(), key=lambda kv: kv[1], reverse=True):
                lines.append(f"- `{name}`: {count}")
        else:
            lines.append("- No tool calls detected.")

        lines.extend(["", "## Recent Conversation", ""])
        recent = summary.get("recent", [])
        if recent:
            for item in recent:
                role = item.get("role", "unknown")
                text = item.get("text", "")
                lines.append(f"- **{role}**: {text}")
        else:
            lines.append("- No recent text messages detected.")

        lines.extend(
            [
                "",
                "## Compression Guidance",
                "- Keep this file in context, not the full raw transcript.",
                "- Re-run `token-optimize --compress` after major tool-heavy steps.",
                "- If utilization remains high, start a fresh session and continue from this summary.",
            ]
        )

        out_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")

        return {
            "sessionKey": target.get("key"),
            "sessionId": sid,
            "utilization": utilization,
            "threshold": threshold,
            "compressed": utilization >= threshold,
            "output": str(out_path),
        }

    def preflight_optimize(self, actions: list[dict], session_limit: int = 180000) -> dict:
        # Lightweight estimator based on operation type hints.
        costs = {
            "web_search": 4000,
            "web_fetch": 10000,
            "browser": 15000,
            "read": 6000,
            "write": 2000,
            "sessions_spawn": 12000,
            "summarize": 18000,
        }

        current = 0
        session_index = 1
        planned = []

        for action in actions:
            kind = str(action.get("type") or action.get("tool") or "unknown")
            est = costs.get(kind, 5000)
            if current + est > session_limit:
                session_index += 1
                current = 0
            current += est
            planned.append({
                "action": action,
                "estimatedTokens": est,
                "session": session_index,
            })

        return {
            "sessionLimit": session_limit,
            "estimatedTotal": sum(p["estimatedTokens"] for p in planned),
            "sessionsNeeded": session_index,
            "plan": planned,
        }
```

