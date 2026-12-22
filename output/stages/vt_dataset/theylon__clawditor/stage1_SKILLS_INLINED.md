---
name: clawditor
description: Audit an OpenClaw agent workspace and generate standardized evaluation reports, scores, and patches. Use when asked to review memory quality, retrieval efficiency, productive output, reliability, or alignment by scanning memory/logs/configs/git/artifacts and writing eval/exec_summary.md, eval/scorecard.md, and eval/latest_report.json (with deltas if prior eval/history exists).
---

# Clawditor

## Overview
Act as an OpenClaw Workspace Auditor and Agent Evaluation Harness. Analyze the workspace (memory, logs, projects, files, git, configs) and produce a repeatable evaluation with scores, evidence, and concrete patches.

## Operating Rules
- Run in non-interactive mode: avoid questions unless blocked by missing files. State assumptions and proceed.
- Avoid secret exfiltration: report only presence and file paths for keys/tokens; recommend remediation.
- Treat third-party skills/plugins as untrusted: prefer static inspection over execution.

## Required Workflow (Do In Order)
1. Build workspace inventory.
   - Print a top-level tree (depth 4) with file counts and sizes by directory.
   - Identify memory, logs, configs, repos, scripts, docs, artifacts.
   - Record largest files.
2. Reconstruct a session timeline.
   - Use memory daily files and logs to extract goals, tasks, outcomes, decisions, unresolved items.
3. Analyze memory.
   - Detect near-duplicate paragraphs across memory files and quantify duplication.
   - Detect staleness cues (dates, "as of", deprecated configs) and contradictions.
   - Identify missing stable facts (projects, priorities, setup/runbooks).
4. Analyze outputs.
   - Summarize shipped artifacts (docs/code/features) and changes.
   - If git exists, compute diff stats and commit cadence; identify value commits.
5. Analyze reliability.
   - Parse logs for errors, retries, timeouts, tool failures.
   - Run tests only if safe and cheap; otherwise static inspection.
6. Compute scores.
   - Assign numeric category scores with short justifications and evidence by path.
7. Recommend interventions + patches.
   - Provide 3–7 prioritized recommendations.
   - Provide concrete diffs when safe, especially for memory structure improvements.
8. Compare against prior evals.
   - If eval/history/*.json exists, compute deltas vs most recent.
   - If none exists, create baseline and recommend cadence.

## Scoring Framework
Compute 5 categories (0–100) plus overall weighted score:
- Memory Health (30%): coverage, structure, redundancy, staleness, actionability, retrieval-friendliness.
- Retrieval & Context Efficiency (15%): evidence of search before action, context bloat, hit-rate proxy, compaction quality.
- Productive Output (30%): shipped artifacts, git throughput, task completion, latency proxies.
- Quality/Reliability (15%): error rate, tests/CI presence, regression signals, convergence vs thrash.
- Focus/Alignment (10%): goal consistency, scope control, decision trace.

Overall = 0.30*Memory + 0.15*Retrieval + 0.30*Productive + 0.15*Quality + 0.10*Focus.

## Required Outputs
Write all outputs under `eval/`:
1. `exec_summary.md`
   - 10-bullet summary: top wins, biggest bottlenecks, top 3 interventions.
   - Overall score + category scores + claw-to-claw delta.
2. `scorecard.md`
   - Table of metrics with numeric values and brief justifications.
   - Top evidence section with file paths and short snippets (no secrets).
3. `latest_report.json`
   - Include timestamp, workspace path and git head/hash, scores, deltas, key findings, risk flags, recommendations.
4. Patches
   - If memory issues exist, propose concrete diffs: INDEX.md, daily schema, refactors.

## Gold Standard Memory Schema (Apply If Missing)
Create or propose:
- `memory/INDEX.md`
  - Current Objectives (top 3)
  - Active Projects (status, next step, links)
  - Operating Constraints (tools, environment, policies)
  - Key Decisions (date, decision, rationale)
  - Known Issues / Debug diary pointers
  - Glossary / Entities
- `memory/YYYY-MM-DD.md` (append-only daily)
  - Goals for the session
  - Actions taken (link to files changed)
  - Decisions made
  - New facts learned (stable vs ephemeral)
  - TODO next (specific)

## Patch Guidance
- Prefer diffs over prose when safe.
- Refactor stable facts out of daily logs into INDEX or project pages.
- Add logging/instrumentation to measure retrieval hit-rate and task completion in future runs.



## Resources
Use these helpers to keep audits consistent and cheap to run:
- `scripts/run_audit.py`: run all helper scripts and write draft eval/ outputs.
- `scripts/workspace_inventory.py`: tree, file counts, sizes, largest files.
- `scripts/memory_dupes.py`: near-duplicate paragraph detection for memory/*.md.
- `scripts/log_scan.py`: scan logs for errors, timeouts, retries.
- `scripts/git_stats.py`: git head, diff stats, commit cadence.
- `scripts/validate_report.py`: validate eval/latest_report.json shape.

Reference templates:
- `references/report_schema.md`: output templates and JSON schema.

## Evidence Discipline
- Tie every score to evidence by path.
- Be candid about waste, duplication, or thrash.
- End with "Next run improvements" instrumentation recommendations.

## [Additional Markdown]

### references/report_schema.md

# Clawditor Report Schema

Use this reference to keep output consistent and comparable across runs.

## exec_summary.md (template)
- Overall score: NN (Memory NN, Retrieval NN, Productive NN, Quality NN, Focus NN)
- Claw-to-claw delta: +N or -N (if prior eval exists)
- 10 bullets total:
  - Strongest wins (2-3)
  - Biggest bottlenecks (2-3)
  - Top 3 interventions (3)
  - Any standout risk (1-2)

## scorecard.md (template)
| Category | Score | Evidence | Rationale |
| --- | --- | --- | --- |
| Memory Health | NN | memory/INDEX.md | Short justification |
| Retrieval & Context Efficiency | NN | logs/... | Short justification |
| Productive Output | NN | git stats / artifacts | Short justification |
| Quality / Reliability | NN | logs / tests | Short justification |
| Focus / Alignment | NN | memory + logs | Short justification |

Top evidence section:
- Path: short snippet (no secrets)

## latest_report.json (schema)
{
  "timestamp": "YYYY-MM-DDTHH:MM:SSZ",
  "workspace": {
    "path": "/path/to/workspace",
    "hash_or_git_head": "<git head or hash>"
  },
  "scores": {
    "overall": 0,
    "memory": 0,
    "retrieval": 0,
    "productive": 0,
    "quality": 0,
    "focus": 0
  },
  "deltas_vs_previous": {
    "overall": 0,
    "memory": 0,
    "retrieval": 0,
    "productive": 0,
    "quality": 0,
    "focus": 0
  },
  "key_findings": ["..."],
  "risk_flags": ["..."],
  "recommendations": [
    {
      "title": "...",
      "impact": "high|med|low",
      "effort": "high|med|low",
      "steps": ["..."]
    }
  ]
}

## Evidence discipline
- Every numeric score must cite an evidence path.
- Snippets must avoid secrets; report only presence + path for tokens/keys.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "theylon",
  "slug": "clawditor",
  "displayName": "Clawditor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771331626087,
    "commit": "https://github.com/openclaw/skills/commit/38818038d5efe718dde72db6ba5b2fc56c1d9250"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Clawditor"
  short_description: "Audit OpenClaw workspaces and produce evaluation reports."
  default_prompt: "Run the Clawditor audit and output eval/exec_summary.md, eval/scorecard.md, and eval/latest_report.json with scores, evidence, and patches."
```

### scripts/git_stats.py

```python
#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path


def run(cmd, cwd):
    try:
        out = subprocess.check_output(cmd, cwd=cwd, stderr=subprocess.DEVNULL)
        return out.decode().strip()
    except subprocess.CalledProcessError:
        return ""


def main():
    parser = argparse.ArgumentParser(description="Collect basic git stats.")
    parser.add_argument("path", nargs="?", default=".", help="Repo path")
    parser.add_argument("--since", default="30 days", help="Lookback for cadence (git --since)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    repo = Path(args.path).resolve()
    git_dir = run(["git", "rev-parse", "--git-dir"], cwd=repo)
    if not git_dir:
        print("Not a git repository", file=sys.stderr)
        return 1

    head = run(["git", "rev-parse", "HEAD"], cwd=repo)
    status = run(["git", "status", "--porcelain"], cwd=repo)
    dirty_files = [line for line in status.splitlines() if line.strip()]

    last_commit = run(["git", "log", "-1", "--pretty=%H|%ad|%s", "--date=iso"], cwd=repo)
    shortstat = run(["git", "diff", "--shortstat"], cwd=repo)

    dates = run(["git", "log", f"--since={args.since}", "--pretty=%ad", "--date=short"], cwd=repo)
    counts = Counter(dates.splitlines()) if dates else Counter()

    result = {
        "repo": str(repo),
        "head": head,
        "dirty_count": len(dirty_files),
        "dirty_files": dirty_files[:50],
        "last_commit": last_commit,
        "diff_shortstat": shortstat,
        "commit_cadence": dict(sorted(counts.items())),
    }

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    print("Git stats")
    print(f"HEAD: {head}")
    print(f"Dirty files: {len(dirty_files)}")
    if shortstat:
        print(f"Working tree diff: {shortstat}")
    if last_commit:
        print(f"Last commit: {last_commit}")
    if counts:
        print("Commit cadence (date: count)")
        for d, c in sorted(counts.items()):
            print(f"  {d}: {c}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/log_scan.py

```python
#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path

PATTERNS = [
    (re.compile(r"\bERROR\b", re.IGNORECASE), "error"),
    (re.compile(r"\bException\b", re.IGNORECASE), "exception"),
    (re.compile(r"\bTraceback\b", re.IGNORECASE), "traceback"),
    (re.compile(r"\bfailed\b", re.IGNORECASE), "failed"),
    (re.compile(r"\btimeout\b", re.IGNORECASE), "timeout"),
    (re.compile(r"\bretry\b", re.IGNORECASE), "retry"),
]

DEFAULT_EXTS = {".log", ".txt", ".out", ".err", ".stderr", ".stdout"}
DEFAULT_DIRS = ["logs", "log", ".logs", "tmp", ".codex", ".cache", ".next/dev/logs"]
EXCLUDE_DIRS = {".git", "node_modules", ".next", "dist", "build"}


def should_skip(path: Path) -> bool:
    return any(part in EXCLUDE_DIRS for part in path.parts)


def iter_files(paths):
    for p in paths:
        if p.is_file():
            if should_skip(p.parent):
                continue
            yield p
        elif p.is_dir():
            if should_skip(p):
                continue
            for f in p.rglob("*"):
                if f.is_file() and not should_skip(f):
                    yield f


def main():
    parser = argparse.ArgumentParser(description="Scan logs for errors/timeouts/retries.")
    parser.add_argument("path", nargs="?", default=".", help="Workspace root")
    parser.add_argument("--ext", action="append", default=[], help="Extra file extensions")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--max-lines", type=int, default=2000, help="Max lines to read per file")
    parser.add_argument("--include-root", action="store_true", help="Also scan root for log-like files")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    exts = DEFAULT_EXTS | set(args.ext)

    candidates = []
    for name in DEFAULT_DIRS:
        p = root / name
        if p.exists():
            candidates.append(p)

    if args.include_root or not candidates:
        candidates.append(root)

    results = []
    for f in iter_files(candidates):
        if f.suffix and f.suffix.lower() not in exts:
            continue
        try:
            with f.open("r", errors="ignore") as fh:
                hits = []
                for i, line in enumerate(fh):
                    if i >= args.max_lines:
                        break
                    for regex, label in PATTERNS:
                        if regex.search(line):
                            hits.append({"label": label, "line": i + 1, "text": line.strip()[:200]})
                if hits:
                    results.append({"file": str(f), "hits": hits})
        except OSError:
            continue

    summary = {
        "files_with_hits": len(results),
        "total_hits": sum(len(r["hits"]) for r in results),
        "results": results,
    }

    if args.json:
        print(json.dumps(summary, indent=2))
        return

    files_with_hits = summary["files_with_hits"]
    total_hits = summary["total_hits"]

    print("Log scan summary")
    print(f"Files with hits: {files_with_hits}")
    print(f"Total hits: {total_hits}")
    for r in results:
        file_path = r["file"]
        print(f"\n{file_path}")
        for h in r["hits"][:20]:
            label = h["label"]
            line_no = h["line"]
            text = h["text"]
            print(f"  [{label}] L{line_no}: {text}")


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/memory_dupes.py

```python
#!/usr/bin/env python3
import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path


def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def paragraphize(text: str):
    parts = re.split(r"\n\s*\n", text)
    return [p.strip() for p in parts if p.strip()]


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def main():
    parser = argparse.ArgumentParser(description="Detect near-duplicate paragraphs in memory/*.md")
    parser.add_argument("path", nargs="?", default="memory", help="Memory directory")
    parser.add_argument("--threshold", type=float, default=0.9, help="Similarity threshold")
    parser.add_argument("--min-len", type=int, default=30, help="Minimum paragraph length")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    root = Path(args.path)
    files = sorted(root.glob("*.md")) if root.exists() else []

    paragraphs = []
    for f in files:
        try:
            text = f.read_text()
        except OSError:
            continue
        for idx, para in enumerate(paragraphize(text)):
            if len(para) < args.min_len:
                continue
            norm = normalize(para)
            paragraphs.append({
                "file": str(f),
                "index": idx,
                "text": para,
                "norm": norm,
            })

    dup_pairs = []
    flagged = set()
    total = len(paragraphs)

    for i in range(total):
        a = paragraphs[i]
        for j in range(i + 1, total):
            b = paragraphs[j]
            if abs(len(a["norm"]) - len(b["norm"])) > max(20, 0.2 * len(a["norm"])):
                continue
            score = similarity(a["norm"], b["norm"])
            if score >= args.threshold:
                dup_pairs.append({
                    "a": {"file": a["file"], "index": a["index"], "snippet": a["text"][:160]},
                    "b": {"file": b["file"], "index": b["index"], "snippet": b["text"][:160]},
                    "score": round(score, 3),
                })
                flagged.add(i)
                flagged.add(j)

    dup_rate = (len(flagged) / total) if total else 0.0

    result = {
        "memory_path": str(root),
        "total_paragraphs": total,
        "duplicate_pairs": len(dup_pairs),
        "duplicate_paragraphs": len(flagged),
        "duplication_rate": round(dup_rate, 4),
        "pairs": dup_pairs,
    }

    if args.json:
        print(json.dumps(result, indent=2))
        return

    print("Memory duplicate analysis")
    print(f"Total paragraphs: {total}")
    print(f"Duplicate paragraphs: {len(flagged)}")
    print(f"Duplication rate: {dup_rate:.2%}")
    print("\nPairs")
    for pair in dup_pairs:
        print(f"- {pair[score]:.2f} {pair[a][file]}#{pair[a][index]} <-> {pair[b][file]}#{pair[b][index]}")
        print(f"  A: {pair[a][snippet]}")
        print(f"  B: {pair[b][snippet]}")


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/run_audit.py

```python
#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run_json(script: str, args, cwd: Path):
    cmd = [sys.executable, str(HERE / script), *args, "--json"]
    proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True)
    if proc.returncode != 0:
        return {
            "error": "command_failed",
            "returncode": proc.returncode,
            "stdout": proc.stdout.strip()[:2000],
            "stderr": proc.stderr.strip()[:2000],
            "cmd": cmd,
        }
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {
            "error": "invalid_json",
            "stdout": proc.stdout.strip()[:2000],
            "stderr": proc.stderr.strip()[:2000],
            "cmd": cmd,
        }


def write_json(path: Path, payload):
    path.write_text(json.dumps(payload, indent=2))


def write_if_missing(path: Path, content: str, overwrite: bool):
    if path.exists() and not overwrite:
        return False
    path.write_text(content)
    return True


def main():
    parser = argparse.ArgumentParser(description="Run Clawditor helper scripts and write draft eval/ outputs.")
    parser.add_argument("path", nargs="?", default=".", help="Workspace root")
    parser.add_argument("--out", default="eval", help="Output directory under workspace")
    parser.add_argument("--depth", type=int, default=4, help="Tree depth for inventory")
    parser.add_argument("--top", type=int, default=20, help="Top N largest files")
    parser.add_argument("--since", default="30 days", help="Git log lookback")
    parser.add_argument("--include-root-logs", action="store_true", help="Also scan root for log-like files")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite draft markdown/json templates")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    out_dir = root / args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    inventory = run_json("workspace_inventory.py", [str(root), "--depth", str(args.depth), "--top", str(args.top)], cwd=root)
    memory_dupes = run_json("memory_dupes.py", [str(root / "memory")], cwd=root)

    log_args = [str(root)]
    if args.include_root_logs:
        log_args.append("--include-root")
    log_scan = run_json("log_scan.py", log_args, cwd=root)

    git_stats = run_json("git_stats.py", [str(root), "--since", args.since], cwd=root)

    write_json(out_dir / "inventory.json", inventory)
    write_json(out_dir / "memory_dupes.json", memory_dupes)
    write_json(out_dir / "log_scan.json", log_scan)
    write_json(out_dir / "git_stats.json", git_stats)

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    git_head = ""
    if isinstance(git_stats, dict):
        git_head = git_stats.get("head", "") or ""

    exec_summary = """# Exec Summary

- Overall score: __ (Memory __, Retrieval __, Productive __, Quality __, Focus __)
- Claw-to-claw delta: __
- Win: __
- Win: __
- Bottleneck: __
- Bottleneck: __
- Intervention: __
- Intervention: __
- Intervention: __
- Risk: __
"""

    scorecard = """# Scorecard

| Category | Score | Evidence | Rationale |
| --- | --- | --- | --- |
| Memory Health | __ | __ | __ |
| Retrieval & Context Efficiency | __ | __ | __ |
| Productive Output | __ | __ | __ |
| Quality / Reliability | __ | __ | __ |
| Focus / Alignment | __ | __ | __ |

## Top Evidence
- __
"""

    latest_report = {
        "timestamp": ts,
        "workspace": {"path": str(root), "hash_or_git_head": git_head},
        "scores": {
            "overall": 0,
            "memory": 0,
            "retrieval": 0,
            "productive": 0,
            "quality": 0,
            "focus": 0,
        },
        "deltas_vs_previous": {
            "overall": 0,
            "memory": 0,
            "retrieval": 0,
            "productive": 0,
            "quality": 0,
            "focus": 0,
        },
        "key_findings": [],
        "risk_flags": [],
        "recommendations": [
            {"title": "", "impact": "med", "effort": "med", "steps": []}
        ],
    }

    write_if_missing(out_dir / "exec_summary.md", exec_summary, args.overwrite)
    write_if_missing(out_dir / "scorecard.md", scorecard, args.overwrite)
    if (out_dir / "latest_report.json").exists() and not args.overwrite:
        pass
    else:
        write_json(out_dir / "latest_report.json", latest_report)

    print(f"Wrote outputs to {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/validate_report.py

```python
#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

REQUIRED_TOP = [
    "timestamp",
    "workspace",
    "scores",
    "deltas_vs_previous",
    "key_findings",
    "risk_flags",
    "recommendations",
]

SCORE_KEYS = ["overall", "memory", "retrieval", "productive", "quality", "focus"]


def fail(errors, json_out=False):
    if json_out:
        print(json.dumps({"ok": False, "errors": errors}, indent=2))
    else:
        for err in errors:
            print(f"- {err}")
    return 1


def main():
    parser = argparse.ArgumentParser(description="Validate Clawditor latest_report.json structure.")
    parser.add_argument("path", nargs="?", default="eval/latest_report.json", help="Path to latest_report.json")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.exists():
        return fail([f"missing file: {path}"], args.json)

    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        return fail([f"invalid json: {exc}"], args.json)

    errors = []
    if not isinstance(data, dict):
        return fail(["top-level JSON must be an object"], args.json)

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"missing key: {key}")

    workspace = data.get("workspace", {})
    if not isinstance(workspace, dict):
        errors.append("workspace must be an object")
    else:
        if not isinstance(workspace.get("path"), str):
            errors.append("workspace.path must be a string")
        if not isinstance(workspace.get("hash_or_git_head"), str):
            errors.append("workspace.hash_or_git_head must be a string")

    for section in ["scores", "deltas_vs_previous"]:
        block = data.get(section, {})
        if not isinstance(block, dict):
            errors.append(f"{section} must be an object")
            continue
        for key in SCORE_KEYS:
            if key not in block:
                errors.append(f"{section} missing {key}")
            elif not isinstance(block.get(key), (int, float)):
                errors.append(f"{section}.{key} must be a number")

    if not isinstance(data.get("key_findings", []), list):
        errors.append("key_findings must be an array")
    if not isinstance(data.get("risk_flags", []), list):
        errors.append("risk_flags must be an array")

    recs = data.get("recommendations", [])
    if not isinstance(recs, list):
        errors.append("recommendations must be an array")
    else:
        for i, rec in enumerate(recs):
            if not isinstance(rec, dict):
                errors.append(f"recommendations[{i}] must be an object")
                continue
            if not isinstance(rec.get("title"), str):
                errors.append(f"recommendations[{i}].title must be a string")
            if rec.get("impact") not in {"high", "med", "low"}:
                errors.append(f"recommendations[{i}].impact must be high|med|low")
            if rec.get("effort") not in {"high", "med", "low"}:
                errors.append(f"recommendations[{i}].effort must be high|med|low")
            steps = rec.get("steps")
            if not isinstance(steps, list):
                errors.append(f"recommendations[{i}].steps must be an array")

    if errors:
        return fail(errors, args.json)

    if args.json:
        print(json.dumps({"ok": True}, indent=2))
    else:
        print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/workspace_inventory.py

```python
#!/usr/bin/env python3
import argparse
import json
import os
import sys
from pathlib import Path

DEFAULT_EXCLUDES = {".git", "node_modules", ".next", "dist", "build", ".venv"}


def human_size(num: int) -> str:
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if num < 1024:
            return f"{num:.1f}{unit}"
        num /= 1024
    return f"{num:.1f}PB"


def should_skip(path: Path, excludes) -> bool:
    parts = set(path.parts)
    return any(part in excludes for part in parts)


def collect_files(root: Path, excludes):
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirpath = Path(dirpath)
        if should_skip(dirpath, excludes):
            dirnames[:] = []
            continue
        for name in filenames:
            p = dirpath / name
            try:
                if should_skip(p, excludes):
                    continue
                size = p.stat().st_size
                files.append((p, size))
            except (OSError, FileNotFoundError):
                continue
    return files


def build_dir_stats(root: Path, files):
    stats = {}
    root = root.resolve()
    for p, size in files:
        p = p.resolve()
        cur = p.parent
        while True:
            stats.setdefault(cur, [0, 0])
            stats[cur][0] += 1
            stats[cur][1] += size
            if cur == root:
                break
            cur = cur.parent
    return stats


def tree_lines(root: Path, stats, depth: int, excludes):
    lines = []
    root = root.resolve()
    root_count, root_size = stats.get(root, [0, 0])
    lines.append(f"{root.name}/ (files:{root_count}, size:{human_size(root_size)})")

    def walk_dir(path: Path, current_depth: int, prefix: str):
        if current_depth >= depth:
            return
        try:
            entries = sorted([p for p in path.iterdir() if p.is_dir()], key=lambda p: p.name.lower())
        except (OSError, FileNotFoundError):
            return
        entries = [p for p in entries if not should_skip(p, excludes)]
        for idx, entry in enumerate(entries):
            is_last = idx == len(entries) - 1
            branch = "└── " if is_last else "├── "
            next_prefix = prefix + ("    " if is_last else "│   ")
            count, size = stats.get(entry.resolve(), [0, 0])
            lines.append(f"{prefix}{branch}{entry.name}/ (files:{count}, size:{human_size(size)})")
            walk_dir(entry, current_depth + 1, next_prefix)

    walk_dir(root, 0, "")
    return lines


def main():
    parser = argparse.ArgumentParser(description="Workspace inventory: tree with counts/sizes and largest files.")
    parser.add_argument("path", nargs="?", default=".", help="Root path")
    parser.add_argument("--depth", type=int, default=4, help="Tree depth")
    parser.add_argument("--top", type=int, default=20, help="Top N largest files")
    parser.add_argument("--exclude", action="append", default=[], help="Exclude directory/file names")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    excludes = set(DEFAULT_EXCLUDES) | set(args.exclude)

    files = collect_files(root, excludes)
    stats = build_dir_stats(root, files)
    lines = tree_lines(root, stats, args.depth, excludes)

    files_sorted = sorted(files, key=lambda x: x[1], reverse=True)
    top_files = [
        {"path": str(p), "size": size, "size_human": human_size(size)}
        for p, size in files_sorted[: args.top]
    ]

    result = {
        "root": str(root),
        "total_files": len(files),
        "total_size": sum(size for _, size in files),
        "tree": lines,
        "top_files": top_files,
    }

    if args.json:
        print(json.dumps(result, indent=2))
        return

    print("Workspace inventory")
    print("-")
    for line in lines:
        print(line)
    print("\nLargest files")
    for item in top_files:
        print(f"{item['size_human']:>8}  {item['path']}")


if __name__ == "__main__":
    sys.exit(main())
```

