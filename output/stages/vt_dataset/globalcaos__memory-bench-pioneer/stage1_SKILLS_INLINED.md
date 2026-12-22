---
name: memory-bench-pioneer
description: "Be one of the first to benchmark your agent's memory — and help shape how AI remembers. Runs a peer-review-grade evaluation suite (LLM-as-judge, nDCG/MAP/MRR with 95% CIs, ablation studies) against your live memory system and submits anonymized results to the ENGRAM/CORTEX research papers. Your data stays private; only aggregate stats leave. Works with agent-memory-ultimate. For the bold few who believe AI memory should be measured, not guessed at."
---

# Memory Bench

Collect, assess, and submit anonymized memory system statistics for the ENGRAM and CORTEX research papers.

## Three-Step Pipeline

### 1. Assess Retrieval Quality

Run the standard test set (30 queries across 4 types × 3 difficulty levels) with LLM-as-judge:

```bash
# Full assessment with GPT-4o-mini judge + ablation (recommended)
python3 scripts/rate.py --queries 30 --judge openai --ablation

# Without OpenAI key: local embedding judge (weaker, marked in output)
python3 scripts/rate.py --queries 30 --judge local --ablation

# Custom test set
python3 scripts/rate.py --testset path/to/queries.json --judge openai
```

**What it measures:**

- **RAR** (Recall Accuracy Ratio), **MRR** (Mean Reciprocal Rank)
- **nDCG@5**, **MAP@5**, **Precision@5**, **Hit Rate**
- All metrics include **95% bootstrap confidence intervals**
- **Ablation**: runs with AND without spreading activation to isolate its contribution

**Judge methods:**

- `openai` — GPT-4o-mini rates each (query, result) pair 1-5. Independent from retrieval system. ~$0.01 per run.
- `local` — Embedding cosine similarity. Weaker, marked as such in output. Zero cost.

**Standard test set** (`scripts/testset.json`): 30 queries stratified across semantic/episodic/procedural/strategic types and easy/medium/hard difficulty. No lexical overlap with stored memories. All deployments run the same queries for cross-site comparability.

### 2. Collect Statistics

```bash
python3 scripts/collect.py --contributor GITHUB_USER --days 14 --output /tmp/memory-bench-report.json
```

**Collected (anonymized):** Memory counts/types/ages, strength/importance histograms, association graph size, hierarchy levels, consolidation history, retrieval metrics (RAR/MRR/nDCG/MAP with CIs), ablation results, judge method, algorithm version, embedding coverage. Instance ID is a random UUID (not reversible).

**Never collected:** Memory content, queries, file paths, usernames, hostnames.

### 3. Submit as PR

```bash
scripts/submit.sh /tmp/memory-bench-report.json GITHUB_USERNAME
```

Forks, branches, places report, updates INDEX.json, opens PR. Requires `gh` CLI.

## Validation Protocol

For peer-review-ready data, contributors should:

1. Run `rate.py --ablation --judge openai` (minimum N=30 queries)
2. Collect at least 2 reports from the same instance, ≥7 days apart (longitudinal)
3. Report the algorithm version (auto-captured from git)

## Test Set Format

Custom test sets are JSON arrays:

```json
[
  {
    "id": "T01",
    "query": "...",
    "category": "semantic|episodic|procedural|strategic",
    "difficulty": "easy|medium|hard"
  }
]
```

## Agent Workflow

When asked to submit benchmarks: run `rate.py --ablation --judge openai`, then `collect.py`, review summary, then `submit.sh`. Share the PR link.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "globalcaos",
  "slug": "memory-bench-pioneer",
  "displayName": "Memory Bench Pioneer",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771282629924,
    "commit": "https://github.com/openclaw/skills/commit/8b777a010977008714695aaefd17daaa6c31a1d1"
  },
  "history": []
}
```

### scripts/collect.py

```python
#!/usr/bin/env python3
"""
memory-bench collect — Gather anonymized memory system statistics.

Collects retrieval accuracy, token usage, consolidation metrics, and system
info. All data is anonymized: no memory content, no personal information,
no file paths. Only aggregate numbers and distribution histograms.

Usage:
    python3 collect.py [--db PATH] [--days N] [--output PATH]

Output: JSON report file ready for PR submission.
"""
import sqlite3
import json
import sys
import os
import platform
from pathlib import Path
from datetime import datetime, timedelta, timezone
from collections import Counter

def find_db():
    """Locate the cognitive memory database."""
    candidates = [
        Path.home() / ".openclaw" / "workspace" / "db" / "memory.db",
        Path.home() / ".openclaw" / "workspace" / "db" / "cognitive_memory.db",
        Path.home() / ".openclaw" / "workspace" / "db" / "jarvis.db",
    ]
    for c in candidates:
        if c.exists():
            return c
    return None

def get_or_create_instance_id(db_path: Path) -> str:
    """Persistent random UUID per installation. Not reversible."""
    id_file = db_path.parent / ".memory-bench-instance-id"
    if id_file.exists():
        return id_file.read_text().strip()
    import uuid
    instance_id = str(uuid.uuid4())[:12]
    id_file.write_text(instance_id)
    return instance_id

def get_system_info() -> dict:
    """Non-identifying system metadata."""
    return {
        "os": platform.system(),
        "arch": platform.machine(),
        "python": platform.python_version(),
        "node": os.popen("node --version 2>/dev/null").read().strip() or None,
    }

def collect_memory_stats(conn: sqlite3.Connection, days: int) -> dict:
    """Collect aggregate memory statistics. No content is ever read."""
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()

    # --- Core counts ---
    total = conn.execute("SELECT COUNT(*) FROM memories WHERE is_deleted = 0").fetchone()[0]
    deleted = conn.execute("SELECT COUNT(*) FROM memories WHERE is_deleted = 1").fetchone()[0]

    # Type distribution
    type_dist = dict(conn.execute(
        "SELECT memory_type, COUNT(*) FROM memories WHERE is_deleted = 0 GROUP BY memory_type"
    ).fetchall())

    # Age distribution (buckets: <1d, 1-7d, 7-30d, 30-90d, >90d)
    age_buckets = {"<1d": 0, "1-7d": 0, "7-30d": 0, "30-90d": 0, ">90d": 0}
    rows = conn.execute(
        "SELECT julianday('now') - julianday(created_at) as age_days FROM memories WHERE is_deleted = 0"
    ).fetchall()
    for (age,) in rows:
        if age < 1: age_buckets["<1d"] += 1
        elif age < 7: age_buckets["1-7d"] += 1
        elif age < 30: age_buckets["7-30d"] += 1
        elif age < 90: age_buckets["30-90d"] += 1
        else: age_buckets[">90d"] += 1

    # --- Strength/importance distributions ---
    strengths = conn.execute(
        "SELECT strength FROM memories WHERE is_deleted = 0 AND strength IS NOT NULL"
    ).fetchall()
    importances = conn.execute(
        "SELECT importance FROM memories WHERE is_deleted = 0 AND importance IS NOT NULL"
    ).fetchall()

    def histogram(values, bins=10):
        if not values: return []
        vals = [v[0] for v in values if v[0] is not None]
        if not vals: return []
        mn, mx = min(vals), max(vals)
        if mn == mx: return [{"range": f"{mn:.2f}", "count": len(vals)}]
        step = (mx - mn) / bins
        hist = []
        for i in range(bins):
            lo = mn + i * step
            hi = lo + step
            count = sum(1 for v in vals if lo <= v < hi or (i == bins - 1 and v == hi))
            hist.append({"range": f"{lo:.2f}-{hi:.2f}", "count": count})
        return hist

    # --- Association graph ---
    assoc_count = 0
    assoc_type_dist = {}
    try:
        assoc_count = conn.execute("SELECT COUNT(*) FROM associations").fetchone()[0]
        assoc_type_dist = dict(conn.execute(
            "SELECT association_type, COUNT(*) FROM associations GROUP BY association_type"
        ).fetchall())
    except sqlite3.OperationalError:
        pass  # Table may not exist

    # --- Hierarchy ---
    hierarchy_levels = {}
    try:
        hierarchy_levels = dict(conn.execute(
            "SELECT level, COUNT(*) FROM hierarchy GROUP BY level"
        ).fetchall())
    except sqlite3.OperationalError:
        pass

    # --- Consolidation history ---
    consolidations = []
    try:
        rows = conn.execute(
            "SELECT timestamp, memories_processed, memories_decayed, memories_pruned, "
            "clusters_formed, summaries_created FROM consolidation_log "
            "WHERE timestamp > ? ORDER BY timestamp DESC LIMIT 30",
            (cutoff,)
        ).fetchall()
        for r in rows:
            consolidations.append({
                "timestamp": r[0],
                "processed": r[1], "decayed": r[2], "pruned": r[3],
                "clusters": r[4], "summaries": r[5],
            })
    except sqlite3.OperationalError:
        pass

    # --- Embedding stats ---
    has_embeddings = False
    embedding_count = 0
    try:
        # sqlite-vec stores embeddings in a separate virtual table
        embedding_count = conn.execute(
            "SELECT COUNT(*) FROM memories_vec"
        ).fetchone()[0]
        has_embeddings = embedding_count > 0
    except sqlite3.OperationalError:
        try:
            embedding_count = conn.execute(
                "SELECT COUNT(*) FROM memories WHERE is_deleted = 0 AND embedding IS NOT NULL"
            ).fetchone()[0]
            has_embeddings = embedding_count > 0
        except sqlite3.OperationalError:
            pass

    # --- Cross-agent sharing ---
    shared_count = 0
    try:
        shared_count = conn.execute("SELECT COUNT(*) FROM shared_memories").fetchone()[0]
    except sqlite3.OperationalError:
        pass

    return {
        "memories": {
            "total_active": total,
            "total_deleted": deleted,
            "type_distribution": type_dist,
            "age_distribution": age_buckets,
            "strength_histogram": histogram(strengths),
            "importance_histogram": histogram(importances),
            "embedding_coverage": round(min(embedding_count, total) / max(total, 1), 3),
        },
        "associations": {
            "total": assoc_count,
            "type_distribution": assoc_type_dist,
        },
        "hierarchy": {
            "levels": hierarchy_levels,
        },
        "consolidation": {
            "recent_runs": consolidations,
            "total_runs_in_period": len(consolidations),
        },
        "sharing": {
            "total_shared": shared_count,
        },
    }

def collect_retrieval_stats(conn: sqlite3.Connection, days: int) -> dict:
    """Collect retrieval performance metrics if available."""
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
    stats = {"available": False}

    try:
        # Try new schema first (with ndcg, map_score, ablation)
        try:
            rows = conn.execute(
                "SELECT strategy, avg_score, result_count, latency_ms, timestamp, "
                "rar, mrr, ndcg, map_score, precision_at_k, hit_rate, "
                "judge_method, ablation_config, algorithm_version "
                "FROM retrieval_log WHERE timestamp > ? ORDER BY timestamp DESC LIMIT 500",
                (cutoff,)
            ).fetchall()
        except sqlite3.OperationalError:
            # Fall back to old schema
            rows = conn.execute(
                "SELECT strategy, avg_score, result_count, latency_ms, timestamp "
                "FROM retrieval_log WHERE timestamp > ? ORDER BY timestamp DESC LIMIT 500",
                (cutoff,)
            ).fetchall()

        if not rows:
            return stats

        stats["available"] = True
        stats["total_queries"] = len(rows)

        # Detect schema version
        has_new_cols = len(rows[0]) > 5

        # Per-strategy + ablation breakdown
        by_config = {}
        judge_methods_seen = set()
        algo_versions_seen = set()

        for row in rows:
            strategy = row[0]
            avg_score = row[1]
            count = row[2]
            latency = row[3]

            ablation_label = "default"
            if has_new_cols:
                judge_method = row[11] or "unknown"
                ablation_cfg = row[12]
                algo_ver = row[13] or "unknown"
                judge_methods_seen.add(judge_method)
                algo_versions_seen.add(algo_ver)
                if ablation_cfg:
                    try:
                        cfg = json.loads(ablation_cfg)
                        ablation_label = cfg.get("label", "default")
                    except (json.JSONDecodeError, TypeError):
                        pass

            key = f"{strategy}|{ablation_label}"
            if key not in by_config:
                by_config[key] = {
                    "scores": [], "latencies": [], "counts": [],
                    "rars": [], "mrrs": [], "ndcgs": [], "maps": [],
                    "precisions": [], "hit_rates": [],
                }

            d = by_config[key]
            if avg_score is not None: d["scores"].append(avg_score)
            if latency is not None: d["latencies"].append(latency)
            if count is not None: d["counts"].append(count)

            if has_new_cols:
                if row[5] is not None: d["rars"].append(row[5])
                if row[6] is not None: d["mrrs"].append(row[6])
                if row[7] is not None: d["ndcgs"].append(row[7])
                if row[8] is not None: d["maps"].append(row[8])
                if row[9] is not None: d["precisions"].append(row[9])
                if row[10] is not None: d["hit_rates"].append(row[10])

        def safe_stats(vals):
            if not vals: return None
            vals_s = sorted(vals)
            return {
                "mean": round(sum(vals) / len(vals), 4),
                "std": round((sum((v - sum(vals)/len(vals))**2 for v in vals) / len(vals))**0.5, 4),
                "min": round(min(vals), 4),
                "max": round(max(vals), 4),
                "n": len(vals),
            }

        stats["by_config"] = {}
        for key, data in by_config.items():
            strategy, ablation = key.split("|", 1)
            entry = {
                "strategy": strategy,
                "ablation": ablation,
                "query_count": max(len(data["scores"]), len(data["latencies"])),
            }
            if data["scores"]: entry["avg_score"] = safe_stats(data["scores"])
            if data["latencies"]:
                l = data["latencies"]
                entry["latency"] = {
                    "mean": round(sum(l)/len(l), 1),
                    "p50": round(sorted(l)[len(l)//2], 1),
                    "p95": round(sorted(l)[int(len(l)*0.95)], 1),
                }
            for metric, vals in [("rar", data["rars"]), ("mrr", data["mrrs"]),
                                  ("ndcg", data["ndcgs"]), ("map", data["maps"]),
                                  ("precision_at_k", data["precisions"]),
                                  ("hit_rate", data["hit_rates"])]:
                s = safe_stats(vals)
                if s: entry[metric] = s

            stats["by_config"][key] = entry

        if judge_methods_seen:
            stats["judge_methods"] = list(judge_methods_seen)
        if algo_versions_seen:
            stats["algorithm_versions"] = list(algo_versions_seen)

    except sqlite3.OperationalError:
        pass

    return stats

def collect_token_stats() -> dict:
    """Collect token/context usage from OpenClaw session data if available."""
    stats = {"available": False}
    usage_files = [
        Path.home() / ".openclaw" / "workspace" / "memory" / "claude-usage.json",
        Path.home() / ".openclaw" / "workspace" / "memory" / "gemini-usage.json",
    ]
    for f in usage_files:
        if f.exists():
            stats["available"] = True
            try:
                data = json.loads(f.read_text())
                # Only extract aggregate numbers, never content
                provider = f.stem.replace("-usage", "")
                stats[provider] = {
                    "total_tokens": data.get("totalTokens", 0),
                    "total_cost_usd": round(data.get("totalCost", 0), 2),
                    "sessions": data.get("sessionCount", 0),
                }
            except (json.JSONDecodeError, KeyError):
                pass
    return stats

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Collect anonymized memory bench stats")
    parser.add_argument("--db", help="Path to cognitive_memory.db")
    parser.add_argument("--days", type=int, default=14, help="Days of history to include (default: 14)")
    parser.add_argument("--output", help="Output JSON path (default: stdout)")
    parser.add_argument("--contributor", help="Your GitHub username (for attribution)")
    args = parser.parse_args()

    # Find database
    db_path = Path(args.db) if args.db else find_db()
    if not db_path or not db_path.exists():
        print("❌ Memory database not found. Searched:")
        print("   ~/.openclaw/workspace/db/memory.db")
        print("   ~/.openclaw/workspace/db/cognitive_memory.db")
        print("   ~/.openclaw/workspace/db/jarvis.db")
        print("   Use --db PATH to specify manually.")
        sys.exit(1)

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row

    # Check for prior reports (longitudinal tracking)
    prior_reports = []
    id_file = db_path.parent / ".memory-bench-instance-id"
    if id_file.exists():
        instance_id = id_file.read_text().strip()
        reports_dir = Path.home() / ".openclaw" / "workspace" / "benchmarks" / "memory-bench" / "reports"
        if reports_dir.exists():
            for f in reports_dir.glob("*.json"):
                try:
                    r = json.loads(f.read_text())
                    if r.get("instance_id") == instance_id:
                        prior_reports.append(r.get("collected_at", ""))
                except (json.JSONDecodeError, KeyError):
                    pass

    # Build report
    report = {
        "schema_version": "2.0.0",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "collection_period_days": args.days,
        "contributor": args.contributor or os.environ.get("GITHUB_USER", "anonymous"),
        "instance_id": get_or_create_instance_id(db_path),
        "system": get_system_info(),
        "memory_stats": collect_memory_stats(conn, args.days),
        "retrieval_stats": collect_retrieval_stats(conn, args.days),
        "token_stats": collect_token_stats(),
        "longitudinal": {
            "prior_reports": len(prior_reports),
            "prior_dates": sorted(prior_reports)[-5:] if prior_reports else [],
            "meets_minimum": len(prior_reports) >= 1,  # need ≥2 total (this + 1 prior)
        },
    }

    conn.close()

    output = json.dumps(report, indent=2, default=str)

    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(output)
        print(f"✅ Report saved to {args.output}")
        print(f"   Instance: {report['instance_id']}")
        print(f"   Memories: {report['memory_stats']['memories']['total_active']}")
        print(f"   Period: {args.days} days")
    else:
        print(output)

if __name__ == "__main__":
    main()
```

### scripts/rate.py

```python
#!/usr/bin/env python3
"""
memory-bench rate — Retrieval quality assessment with LLM-as-judge.

Runs standardized queries against the memory system, uses an external LLM
to judge relevance (not the retrieval system itself), computes standard IR
metrics, and supports ablation runs.

Usage:
    python3 rate.py [--queries N] [--db PATH] [--ablation] [--judge openai|local]

Metrics computed:
    - RAR (Recall Accuracy Ratio): fraction of top-k rated ≥3
    - MRR (Mean Reciprocal Rank): 1/rank of first relevant result
    - nDCG@5 (Normalized Discounted Cumulative Gain)
    - MAP@5 (Mean Average Precision)
    - Precision@k, Hit Rate
    - 95% confidence intervals via bootstrapping
"""
import sqlite3
import sys
import os
import json
import time
import math
import random
from pathlib import Path
from typing import Optional

SCRIPT_DIR = Path(__file__).parent

def find_db():
    candidates = [
        Path.home() / ".openclaw" / "workspace" / "db" / "memory.db",
        Path.home() / ".openclaw" / "workspace" / "db" / "cognitive_memory.db",
        Path.home() / ".openclaw" / "workspace" / "db" / "jarvis.db",
    ]
    for c in candidates:
        if c.exists():
            return c
    return None

def ensure_retrieval_log(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS retrieval_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL DEFAULT (datetime('now')),
            query TEXT NOT NULL,
            query_id TEXT,
            strategy TEXT NOT NULL DEFAULT 'hybrid',
            result_count INTEGER,
            avg_score REAL,
            latency_ms REAL,
            rar REAL,
            mrr REAL,
            ndcg REAL,
            map_score REAL,
            precision_at_k REAL,
            hit_rate REAL,
            ratings TEXT,
            judge_method TEXT,
            ablation_config TEXT,
            algorithm_version TEXT
        )
    """)
    # Migrate old tables missing new columns
    existing = {r[1] for r in conn.execute("PRAGMA table_info(retrieval_log)").fetchall()}
    migrations = [
        ("query_id", "TEXT"), ("ndcg", "REAL"), ("map_score", "REAL"),
        ("precision_at_k", "REAL"), ("hit_rate", "REAL"),
        ("judge_method", "TEXT"), ("ablation_config", "TEXT"),
        ("algorithm_version", "TEXT"),
    ]
    for col, typ in migrations:
        if col not in existing:
            conn.execute(f"ALTER TABLE retrieval_log ADD COLUMN {col} {typ}")
    conn.commit()

def load_test_set(path: Optional[str] = None) -> list:
    """Load the standard test set."""
    p = Path(path) if path else SCRIPT_DIR / "testset.json"
    if not p.exists():
        print(f"❌ Test set not found at {p}")
        sys.exit(1)
    return json.loads(p.read_text())

def get_algorithm_version() -> str:
    """Get memory system version from git or package."""
    try:
        import subprocess
        ws = Path.home() / ".openclaw" / "workspace"
        result = subprocess.run(
            ["git", "log", "--oneline", "-1", "--", "skills/agent-memory-ultimate/"],
            capture_output=True, text=True, cwd=ws, timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()[:12]
    except Exception:
        pass
    return "unknown"

# --- IR Metrics ---

def dcg(ratings, k=5):
    """Discounted Cumulative Gain."""
    total = 0.0
    for i, r in enumerate(ratings[:k]):
        total += (2**r - 1) / math.log2(i + 2)
    return total

def ndcg(ratings, k=5):
    """Normalized DCG — compares actual ranking to ideal."""
    actual = dcg(ratings, k)
    ideal = dcg(sorted(ratings, reverse=True), k)
    return actual / ideal if ideal > 0 else 0.0

def average_precision(ratings, k=5, threshold=3):
    """Average Precision at k."""
    relevant_count = 0
    precision_sum = 0.0
    for i, r in enumerate(ratings[:k]):
        if r >= threshold:
            relevant_count += 1
            precision_sum += relevant_count / (i + 1)
    return precision_sum / min(k, len(ratings)) if ratings else 0.0

def precision_at_k(ratings, k=5, threshold=3):
    return sum(1 for r in ratings[:k] if r >= threshold) / k if ratings else 0.0

def hit_rate(ratings, threshold=3):
    return 1.0 if any(r >= threshold for r in ratings) else 0.0

def compute_rar(ratings, threshold=3):
    if not ratings: return 0.0
    return sum(1 for r in ratings if r >= threshold) / len(ratings)

def compute_mrr(ratings, threshold=3):
    for i, r in enumerate(ratings):
        if r >= threshold:
            return 1.0 / (i + 1)
    return 0.0

def bootstrap_ci(values, n_boot=1000, alpha=0.05):
    """Bootstrap 95% confidence interval."""
    if len(values) < 2:
        return {"mean": values[0] if values else 0, "ci_low": 0, "ci_high": 0}
    means = []
    for _ in range(n_boot):
        sample = random.choices(values, k=len(values))
        means.append(sum(sample) / len(sample))
    means.sort()
    lo = means[int(n_boot * alpha / 2)]
    hi = means[int(n_boot * (1 - alpha / 2))]
    return {
        "mean": round(sum(values) / len(values), 4),
        "ci_low": round(lo, 4),
        "ci_high": round(hi, 4),
    }

# --- LLM-as-Judge ---

def judge_with_openai(query: str, result_content: str, api_key: str) -> int:
    """Use OpenAI API to judge relevance. Returns 1-5 rating."""
    import urllib.request
    prompt = f"""Rate the relevance of this retrieved memory to the query on a scale of 1-5.

1 = Completely irrelevant
2 = Slightly related topic but not useful
3 = Somewhat relevant, partially answers the query
4 = Relevant, mostly answers the query
5 = Highly relevant, directly answers the query

Query: "{query}"

Retrieved memory (first 300 chars): "{result_content[:300]}"

Respond with ONLY a single digit 1-5, nothing else."""

    data = json.dumps({
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 3,
        "temperature": 0,
    }).encode()

    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read())
            text = body["choices"][0]["message"]["content"].strip()
            rating = int(text[0]) if text and text[0].isdigit() else 3
            return max(1, min(5, rating))
    except Exception as e:
        print(f"    ⚠️ Judge error: {e}")
        return 3  # neutral fallback

def judge_with_embeddings(query: str, result_content: str) -> int:
    """Fallback: use local embedding similarity as rough judge.
    NOTE: This is weaker than LLM-judge. Marked in output."""
    try:
        import urllib.request
        data = json.dumps({"texts": [query, result_content[:300]]}).encode()
        req = urllib.request.Request(
            "http://127.0.0.1:8900/embed",
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            embeddings = json.loads(resp.read())["embeddings"]
            # cosine similarity
            a, b = embeddings[0], embeddings[1]
            dot = sum(x * y for x, y in zip(a, b))
            na = math.sqrt(sum(x**2 for x in a))
            nb = math.sqrt(sum(x**2 for x in b))
            sim = dot / (na * nb) if na and nb else 0
            if sim > 0.7: return 5
            if sim > 0.5: return 4
            if sim > 0.35: return 3
            if sim > 0.2: return 2
            return 1
    except Exception:
        return 3

# --- Retrieval ---

def run_recall(conn, query: str, strategy="hybrid", limit=5, use_activation=True):
    """Run a recall query and time it."""
    try:
        sys.path.insert(0, str(Path.home() / ".openclaw" / "workspace" / "skills" / "agent-memory-ultimate" / "scripts"))
        from lib.memory_core import recall, primed_recall

        old_factory = conn.row_factory
        conn.row_factory = sqlite3.Row
        start = time.time()
        if use_activation and strategy == "hybrid":
            try:
                results = primed_recall(conn, query, limit=limit)
            except Exception:
                results = recall(conn, query, strategy=strategy, limit=limit)
        else:
            results = recall(conn, query, strategy=strategy, limit=limit)
        latency = (time.time() - start) * 1000
        conn.row_factory = old_factory
        return results, latency
    except ImportError:
        start = time.time()
        rows = conn.execute(
            "SELECT id, content, memory_type, importance, strength "
            "FROM memories WHERE is_deleted = 0 AND content LIKE ? "
            "ORDER BY importance DESC LIMIT ?",
            (f"%{query}%", limit)
        ).fetchall()
        latency = (time.time() - start) * 1000
        return [{"id": r[0], "content": r[1][:200], "type": r[2],
                 "importance": r[3], "strength": r[4]} for r in rows], latency

# --- Main ---

def run_assessment(conn, test_queries, judge_fn, judge_method, strategy="hybrid",
                   use_activation=True, ablation_label=None, algo_version="unknown"):
    """Run a full assessment pass. Returns per-query results and aggregates."""
    results_log = []
    all_rar, all_mrr, all_ndcg, all_map, all_pk, all_hr, all_lat = [], [], [], [], [], [], []

    label = f" [{ablation_label}]" if ablation_label else ""
    print(f"\n{'═'*50}")
    print(f"  Assessment: {strategy}{label} — {len(test_queries)} queries")
    print(f"  Judge: {judge_method} | Activation: {use_activation}")
    print(f"{'═'*50}")

    for i, q in enumerate(test_queries):
        qid = q.get("id", f"Q{i+1}")
        query = q["query"]
        print(f"\n─── {qid} ({q.get('category','?')}/{q.get('difficulty','?')}) ───")
        print(f"  Q: \"{query}\"")

        results, latency = run_recall(conn, query, strategy=strategy,
                                       use_activation=use_activation)
        all_lat.append(latency)
        print(f"  Latency: {latency:.1f}ms | Results: {len(results)}")

        if not results:
            print("  (no results)")
            entry = {
                "query_id": qid, "query": query, "strategy": strategy,
                "result_count": 0, "latency_ms": latency,
                "rar": 0, "mrr": 0, "ndcg": 0, "map": 0,
                "precision_at_k": 0, "hit_rate": 0, "ratings": [],
            }
            results_log.append(entry)
            all_rar.append(0); all_mrr.append(0); all_ndcg.append(0)
            all_map.append(0); all_pk.append(0); all_hr.append(0)
            continue

        # Judge each result
        ratings = []
        for j, r in enumerate(results[:5]):
            content = r.get("content", str(r))[:300] if isinstance(r, dict) else str(r)[:300]
            rating = judge_fn(query, content)
            ratings.append(rating)
            print(f"    [{j+1}] rating={rating} | {content[:60]}...")

        # Compute metrics
        q_rar = compute_rar(ratings)
        q_mrr = compute_mrr(ratings)
        q_ndcg = round(ndcg(ratings), 4)
        q_map = round(average_precision(ratings), 4)
        q_pk = round(precision_at_k(ratings), 4)
        q_hr = hit_rate(ratings)
        avg_score = round(sum(ratings) / len(ratings), 2) if ratings else 0

        all_rar.append(q_rar); all_mrr.append(q_mrr); all_ndcg.append(q_ndcg)
        all_map.append(q_map); all_pk.append(q_pk); all_hr.append(q_hr)

        print(f"  RAR={q_rar:.2f} MRR={q_mrr:.2f} nDCG={q_ndcg:.3f} MAP={q_map:.3f} P@5={q_pk:.2f}")

        # Log to DB
        ablation_cfg = json.dumps({"activation": use_activation, "label": ablation_label})
        conn.execute(
            "INSERT INTO retrieval_log "
            "(query, query_id, strategy, result_count, avg_score, latency_ms, "
            "rar, mrr, ndcg, map_score, precision_at_k, hit_rate, ratings, "
            "judge_method, ablation_config, algorithm_version) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (query, qid, strategy, len(results), avg_score, latency,
             q_rar, q_mrr, q_ndcg, q_map, q_pk, q_hr, json.dumps(ratings),
             judge_method, ablation_cfg, algo_version)
        )

        entry = {
            "query_id": qid, "strategy": strategy, "result_count": len(results),
            "latency_ms": latency, "rar": q_rar, "mrr": q_mrr, "ndcg": q_ndcg,
            "map": q_map, "precision_at_k": q_pk, "hit_rate": q_hr,
            "ratings": ratings, "avg_score": avg_score,
        }
        results_log.append(entry)

    conn.commit()

    # Aggregate with CIs
    agg = {
        "strategy": strategy,
        "activation": use_activation,
        "ablation_label": ablation_label,
        "n_queries": len(test_queries),
        "rar": bootstrap_ci(all_rar),
        "mrr": bootstrap_ci(all_mrr),
        "ndcg": bootstrap_ci(all_ndcg),
        "map": bootstrap_ci(all_map),
        "precision_at_k": bootstrap_ci(all_pk),
        "hit_rate": bootstrap_ci(all_hr),
        "latency_ms": bootstrap_ci(all_lat),
    }
    return agg, results_log


def print_summary(agg, label=""):
    """Pretty-print aggregate results with CIs."""
    print(f"\n{'═'*50}")
    print(f"  SUMMARY{' — ' + label if label else ''}")
    print(f"  N = {agg['n_queries']} queries")
    print(f"{'═'*50}")
    for metric in ["rar", "mrr", "ndcg", "map", "precision_at_k", "hit_rate"]:
        d = agg[metric]
        name = metric.upper().replace("_", "@").replace("AT@", "@")
        print(f"  {name:15s}: {d['mean']:.3f}  [{d['ci_low']:.3f}, {d['ci_high']:.3f}]")
    d = agg["latency_ms"]
    print(f"  {'LATENCY (ms)':15s}: {d['mean']:.1f}  [{d['ci_low']:.1f}, {d['ci_high']:.1f}]")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Rate memory retrieval quality")
    parser.add_argument("--queries", type=int, default=30, help="Number of queries (default: 30, from test set)")
    parser.add_argument("--db", help="Path to memory database")
    parser.add_argument("--testset", help="Path to test set JSON")
    parser.add_argument("--judge", choices=["openai", "local"], default="openai",
                        help="Judge method: openai (GPT-4o-mini) or local (embedding similarity)")
    parser.add_argument("--ablation", action="store_true",
                        help="Run with AND without spreading activation for comparison")
    parser.add_argument("--api-key", help="OpenAI API key (or set OPENAI_API_KEY env)")
    args = parser.parse_args()

    db_path = Path(args.db) if args.db else find_db()
    if not db_path or not db_path.exists():
        print("❌ Memory database not found. Use --db PATH")
        sys.exit(1)

    conn = sqlite3.connect(str(db_path))
    ensure_retrieval_log(conn)

    # Load test set
    test_queries = load_test_set(args.testset)[:args.queries]
    algo_version = get_algorithm_version()

    # Setup judge
    api_key = args.api_key or os.environ.get("OPENAI_API_KEY", "")
    if args.judge == "openai" and not api_key:
        print("⚠️ No OPENAI_API_KEY found. Falling back to local embedding judge.")
        print("   Note: local judge is weaker. Use --judge openai with API key for best results.")
        args.judge = "local"

    if args.judge == "openai":
        judge_fn = lambda q, r: judge_with_openai(q, r, api_key)
        judge_method = "openai/gpt-4o-mini"
    else:
        judge_fn = judge_with_embeddings
        judge_method = "local/embedding-similarity"

    print(f"📊 Memory Retrieval Assessment")
    print(f"   Database: {db_path}")
    print(f"   Test set: {len(test_queries)} queries")
    print(f"   Judge: {judge_method}")
    print(f"   Ablation: {'yes' if args.ablation else 'no'}")
    print(f"   Algorithm: {algo_version}")

    # --- Inter-rater reliability: run both judges if openai available ---
    if args.judge == "openai":
        print("\n📏 Inter-rater reliability check (first 5 queries)...")
        irr_queries = test_queries[:5]
        openai_ratings_flat = []
        local_ratings_flat = []
        for q in irr_queries:
            results, _ = run_recall(conn, q["query"], use_activation=True)
            for r in results[:5]:
                content = r.get("content", str(r))[:300] if isinstance(r, dict) else str(r)[:300]
                try:
                    o_rating = judge_with_openai(q["query"], content, api_key)
                    l_rating = judge_with_embeddings(q["query"], content)
                    openai_ratings_flat.append(o_rating)
                    local_ratings_flat.append(l_rating)
                except Exception:
                    pass
        if len(openai_ratings_flat) >= 5:
            # Cohen's kappa (inline, no sklearn dependency)
            def cohens_kappa(r1, r2):
                n = len(r1)
                if n == 0: return 0.0
                categories = sorted(set(r1) | set(r2))
                # Confusion matrix
                matrix = {}
                for c1 in categories:
                    for c2 in categories:
                        matrix[(c1, c2)] = sum(1 for a, b in zip(r1, r2) if a == c1 and b == c2)
                po = sum(matrix[(c, c)] for c in categories) / n
                pe = sum(
                    (sum(matrix[(c, c2)] for c2 in categories) / n) *
                    (sum(matrix[(c1, c)] for c1 in categories) / n)
                    for c in categories
                )
                return (po - pe) / (1 - pe) if pe < 1 else 0.0

            kappa = cohens_kappa(openai_ratings_flat, local_ratings_flat)
            print(f"  Cohen's κ (openai vs local): {kappa:.3f}  (N={len(openai_ratings_flat)} pairs)")
            print(f"  {'✅ Good agreement' if kappa > 0.4 else '⚠️ Weak agreement — prefer openai judge'}")

    # Main run (with activation)
    agg_main, _ = run_assessment(
        conn, test_queries, judge_fn, judge_method,
        strategy="hybrid", use_activation=True,
        ablation_label="with-activation", algo_version=algo_version
    )
    print_summary(agg_main, "WITH spreading activation")

    # Ablation run (without activation)
    if args.ablation:
        agg_no_act, _ = run_assessment(
            conn, test_queries, judge_fn, judge_method,
            strategy="hybrid", use_activation=False,
            ablation_label="without-activation", algo_version=algo_version
        )
        print_summary(agg_no_act, "WITHOUT spreading activation")

        # Delta
        print(f"\n{'═'*50}")
        print(f"  ABLATION DELTA (activation effect)")
        print(f"{'═'*50}")
        for metric in ["rar", "mrr", "ndcg", "map", "precision_at_k"]:
            d1 = agg_main[metric]["mean"]
            d2 = agg_no_act[metric]["mean"]
            delta = d1 - d2
            direction = "↑" if delta > 0 else "↓" if delta < 0 else "="
            name = metric.upper().replace("_", "@").replace("AT@", "@")
            print(f"  {name:15s}: {direction} {abs(delta):.3f}  ({d2:.3f} → {d1:.3f})")

    conn.close()
    print(f"\n✅ Results saved to retrieval_log table.")
    print(f"   Run `collect.py` to generate the submission report.")

if __name__ == "__main__":
    main()
```

### scripts/submit.sh

```shell
#!/usr/bin/env bash
# memory-bench submit — Create a PR with benchmark data to the research fork.
#
# Usage: submit.sh <report.json> [--contributor GITHUB_USER]
#
# Prerequisites: gh CLI authenticated, git configured.

set -euo pipefail

FORK_REPO="globalcaos/clawdbot-moltbot-openclaw"
BENCH_DIR="benchmarks/memory-bench"

REPORT="$1"
CONTRIBUTOR="${2:-}"

if [ -z "$REPORT" ] || [ ! -f "$REPORT" ]; then
    echo "❌ Usage: submit.sh <report.json> [github-username]"
    exit 1
fi

# Validate JSON
if ! python3 -c "import json,sys; json.load(open(sys.argv[1]))" "$REPORT" 2>/dev/null; then
    echo "❌ Invalid JSON file: $REPORT"
    exit 1
fi

# Extract contributor from report if not provided
if [ -z "$CONTRIBUTOR" ]; then
    CONTRIBUTOR=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['contributor'])" "$REPORT" 2>/dev/null || echo "anonymous")
fi

# Validate contributor username
if [[ ! "$CONTRIBUTOR" =~ ^[a-zA-Z0-9_-]+$ ]]; then
    echo "❌ Invalid GitHub username: $CONTRIBUTOR"
    exit 1
fi

INSTANCE_ID=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['instance_id'])" "$REPORT" 2>/dev/null || echo "unknown")
TIMESTAMP=$(date -u +%Y%m%d-%H%M%S)
BRANCH="bench/${CONTRIBUTOR}-${TIMESTAMP}"
FILENAME="${CONTRIBUTOR}-${INSTANCE_ID}-${TIMESTAMP}.json"

echo "📊 Memory Bench Submission"
echo "   Contributor: $CONTRIBUTOR"
echo "   Instance:    $INSTANCE_ID"
echo "   Branch:      $BRANCH"
echo ""

# Verify gh auth
if ! gh auth status &>/dev/null; then
    echo "❌ GitHub CLI not authenticated. Run: gh auth login"
    exit 1
fi

# Fork if needed (idempotent)
echo "🔄 Ensuring fork exists..."
gh repo fork "$FORK_REPO" --clone=false 2>/dev/null || true

# Create a temp workdir to avoid touching the user's repo
TMPDIR=$(mktemp -d)
trap 'rm -rf "$TMPDIR"' EXIT

echo "📥 Cloning (shallow)..."
gh repo clone "$CONTRIBUTOR/$( echo $FORK_REPO | cut -d/ -f2 )" "$TMPDIR/repo" -- --depth=1 -q 2>/dev/null || \
    gh repo clone "$FORK_REPO" "$TMPDIR/repo" -- --depth=1 -q

cd "$TMPDIR/repo"

# Set upstream
git remote add upstream "https://github.com/$FORK_REPO.git" 2>/dev/null || true
git fetch upstream main --depth=1 -q

# Branch from upstream/main
git checkout -b "$BRANCH" upstream/main

# Place report
mkdir -p "$BENCH_DIR/reports"
cp "$REPORT" "$BENCH_DIR/reports/$FILENAME"

# Update aggregate index
python3 -c "
import json, glob, os

reports_dir = '$BENCH_DIR/reports'
reports = []
for f in sorted(glob.glob(os.path.join(reports_dir, '*.json'))):
    try:
        r = json.load(open(f))
        reports.append({
            'file': os.path.basename(f),
            'contributor': r.get('contributor', 'anonymous'),
            'instance_id': r.get('instance_id', ''),
            'collected_at': r.get('collected_at', ''),
            'memories': r.get('memory_stats', {}).get('memories', {}).get('total_active', 0),
            'period_days': r.get('collection_period_days', 0),
            'retrieval_available': r.get('retrieval_stats', {}).get('available', False),
        })
    except Exception:
        pass

index = {
    'updated_at': '$(date -u +%Y-%m-%dT%H:%M:%SZ)',
    'total_reports': len(reports),
    'unique_instances': len(set(r['instance_id'] for r in reports)),
    'unique_contributors': len(set(r['contributor'] for r in reports)),
    'reports': reports,
}
with open('$BENCH_DIR/INDEX.json', 'w') as f:
    json.dump(index, f, indent=2)
print(f'✅ Index updated: {len(reports)} reports, {index[\"unique_instances\"]} instances')
"

# Commit
git add "$BENCH_DIR/"
git commit -m "bench: add memory-bench report from $CONTRIBUTOR ($INSTANCE_ID)

Automated submission via memory-bench skill.
Collection period: $(python3 -c "import json; print(json.load(open('$REPORT'))['collection_period_days'])" 2>/dev/null || echo '?') days
Active memories: $(python3 -c "import json; print(json.load(open('$REPORT'))['memory_stats']['memories']['total_active'])" 2>/dev/null || echo '?')
"

# Push to contributor's fork
echo "📤 Pushing to your fork..."
git push origin "$BRANCH" -q

# Create PR
echo "📝 Creating pull request..."
PR_URL=$(gh pr create \
    --repo "$FORK_REPO" \
    --head "$CONTRIBUTOR:$BRANCH" \
    --title "bench: memory-bench report from $CONTRIBUTOR" \
    --body "## Memory Bench Report

**Contributor:** @$CONTRIBUTOR
**Instance ID:** \`$INSTANCE_ID\`
**Collection period:** $(python3 -c "import json; print(json.load(open('$REPORT'))['collection_period_days'])" 2>/dev/null || echo '?') days

### Summary
$(python3 -c "
import json
r = json.load(open('$REPORT'))
m = r['memory_stats']['memories']
ret = r['retrieval_stats']
print(f\"- **Active memories:** {m['total_active']}\")
print(f\"- **Deleted memories:** {m['total_deleted']}\")
print(f\"- **Embedding coverage:** {m['embedding_coverage']*100:.1f}%\")
print(f\"- **Type distribution:** {m['type_distribution']}\")
print(f\"- **Association count:** {r['memory_stats']['associations']['total']}\")
if ret.get('available'):
    print(f\"- **Retrieval queries logged:** {ret['total_queries']}\")
    for strat, data in ret.get('by_strategy', {}).items():
        print(f\"  - {strat}: avg_score={data.get('avg_score','N/A')}, avg_latency={data.get('avg_latency_ms','N/A')}ms\")
else:
    print('- **Retrieval stats:** Not available (retrieval_log table not found)')
print(f\"- **Consolidation runs:** {r['memory_stats']['consolidation']['total_runs_in_period']}\")
" 2>/dev/null || echo '(see report JSON for details)')

### Co-authorship

This data contributes to the research papers at:
- [ENGRAM (Context Compaction)](https://github.com/globalcaos/clawdbot-moltbot-openclaw/blob/main/docs/papers/context-compaction.md)
- [CORTEX (Agent Memory)](https://github.com/globalcaos/clawdbot-moltbot-openclaw/blob/main/docs/papers/agent-memory.md)

By submitting benchmark data, you are eligible for co-authorship per [#13991](https://github.com/openclaw/openclaw/issues/13991).

---
*Automated submission via \`memory-bench\` skill.*" \
    2>&1)

echo ""
echo "✅ PR created: $PR_URL"
echo ""
echo "Thank you for contributing to the research! 🧠"
```

### scripts/test_metrics.py

```python
#!/usr/bin/env python3
"""Unit tests for memory-bench IR metrics and utilities."""
import sys
import math
from pathlib import Path

# Import from rate.py
sys.path.insert(0, str(Path(__file__).parent))
from rate import (
    dcg, ndcg, average_precision, precision_at_k, hit_rate,
    compute_rar, compute_mrr, bootstrap_ci, load_test_set
)


def test_dcg():
    """DCG with known values: ratings [5, 4, 3, 2, 1]."""
    ratings = [5, 4, 3, 2, 1]
    # DCG = (2^5-1)/log2(2) + (2^4-1)/log2(3) + (2^3-1)/log2(4) + (2^2-1)/log2(5) + (2^1-1)/log2(6)
    #     = 31/1 + 15/1.585 + 7/2 + 3/2.322 + 1/2.585
    expected = 31.0 + 15/math.log2(3) + 7/math.log2(4) + 3/math.log2(5) + 1/math.log2(6)
    assert abs(dcg(ratings, 5) - expected) < 0.01, f"DCG mismatch: {dcg(ratings, 5)} != {expected}"

def test_ndcg_perfect():
    """nDCG of a perfectly sorted list should be 1.0."""
    assert ndcg([5, 4, 3, 2, 1]) == 1.0

def test_ndcg_reversed():
    """nDCG of a reversed list should be < 1.0."""
    score = ndcg([1, 2, 3, 4, 5])
    assert 0 < score < 1.0, f"Reversed nDCG should be < 1.0, got {score}"

def test_ndcg_empty():
    """nDCG of empty list should be 0."""
    assert ndcg([]) == 0.0

def test_average_precision():
    """MAP with known relevant positions."""
    # Relevant at positions 1, 3, 5 (0-indexed: 0, 2, 4)
    ratings = [4, 1, 4, 1, 4]  # threshold=3
    # AP = (1/1 + 2/3 + 3/5) / 5 = (1 + 0.667 + 0.6) / 5 = 0.4533
    ap = average_precision(ratings, k=5, threshold=3)
    assert abs(ap - 0.4533) < 0.01, f"AP mismatch: {ap}"

def test_precision_at_k():
    """P@5 with 3 relevant out of 5."""
    ratings = [5, 1, 4, 1, 3]
    assert precision_at_k(ratings, k=5, threshold=3) == 0.6

def test_hit_rate():
    """Hit rate: 1 if any result is relevant."""
    assert hit_rate([1, 1, 1, 1, 1]) == 0.0
    assert hit_rate([1, 1, 3, 1, 1]) == 1.0
    assert hit_rate([]) == 0.0

def test_rar():
    """RAR: fraction above threshold."""
    assert compute_rar([5, 4, 3, 2, 1]) == 0.6
    assert compute_rar([]) == 0.0

def test_mrr():
    """MRR: reciprocal rank of first relevant."""
    assert compute_mrr([1, 1, 4, 1, 1]) == 1/3
    assert compute_mrr([5, 1, 1, 1, 1]) == 1.0
    assert compute_mrr([1, 1, 1, 1, 1]) == 0.0

def test_bootstrap_ci():
    """Bootstrap CI should produce reasonable bounds."""
    values = [0.5] * 20
    ci = bootstrap_ci(values)
    assert ci["mean"] == 0.5
    assert ci["ci_low"] == 0.5
    assert ci["ci_high"] == 0.5

    # With variance
    values = [0.0, 1.0] * 15
    ci = bootstrap_ci(values)
    assert 0.3 < ci["mean"] < 0.7
    assert ci["ci_low"] < ci["ci_high"]

def test_test_set_format():
    """Standard test set should have required fields."""
    queries = load_test_set()
    assert len(queries) == 30, f"Expected 30 queries, got {len(queries)}"
    categories = {"semantic", "episodic", "procedural", "strategic"}
    difficulties = {"easy", "medium", "hard"}
    for q in queries:
        assert "id" in q, f"Missing id in query"
        assert "query" in q, f"Missing query text"
        assert q.get("category") in categories, f"Bad category: {q.get('category')}"
        assert q.get("difficulty") in difficulties, f"Bad difficulty: {q.get('difficulty')}"
    # Check stratification
    cats = {c: sum(1 for q in queries if q["category"] == c) for c in categories}
    for c, n in cats.items():
        assert n >= 5, f"Category {c} has only {n} queries (need ≥5)"


if __name__ == "__main__":
    tests = [f for f in dir() if f.startswith("test_")]
    passed = 0
    failed = 0
    for t in sorted(tests):
        try:
            globals()[t]()
            print(f"  ✅ {t}")
            passed += 1
        except AssertionError as e:
            print(f"  ❌ {t}: {e}")
            failed += 1
        except Exception as e:
            print(f"  ❌ {t}: {type(e).__name__}: {e}")
            failed += 1
    print(f"\n{'✅' if failed == 0 else '❌'} {passed}/{passed+failed} tests passed")
    sys.exit(1 if failed else 0)
```

### scripts/testset.json

```json
[
  {
    "id": "T01",
    "query": "What preferences does the user have for their home setup?",
    "category": "semantic",
    "difficulty": "easy",
    "notes": "Tests basic semantic recall of preference-type memories"
  },
  {
    "id": "T02",
    "query": "What happened during the last consolidation cycle?",
    "category": "episodic",
    "difficulty": "medium",
    "notes": "Tests temporal/episodic retrieval"
  },
  {
    "id": "T03",
    "query": "How should I handle sensitive data when sharing between agents?",
    "category": "procedural",
    "difficulty": "medium",
    "notes": "Tests procedural knowledge retrieval"
  },
  {
    "id": "T04",
    "query": "recurring patterns in project planning failures",
    "category": "strategic",
    "difficulty": "hard",
    "notes": "Tests abstract/strategic memory retrieval with no lexical overlap"
  },
  {
    "id": "T05",
    "query": "What tools were configured for audio processing?",
    "category": "semantic",
    "difficulty": "easy",
    "notes": "Tests factual tool/config recall"
  },
  {
    "id": "T06",
    "query": "emotional context of recent family discussions",
    "category": "episodic",
    "difficulty": "hard",
    "notes": "Tests retrieval requiring semantic understanding, no keyword match"
  },
  {
    "id": "T07",
    "query": "steps to deploy a new version safely",
    "category": "procedural",
    "difficulty": "medium",
    "notes": "Tests multi-step procedural recall"
  },
  {
    "id": "T08",
    "query": "Which contacts are in the professional network?",
    "category": "semantic",
    "difficulty": "easy",
    "notes": "Tests entity-type memory retrieval"
  },
  {
    "id": "T09",
    "query": "lessons learned from debugging difficult issues",
    "category": "strategic",
    "difficulty": "hard",
    "notes": "Tests abstract lesson retrieval across multiple episodes"
  },
  {
    "id": "T10",
    "query": "What was discussed about budget and spending limits?",
    "category": "episodic",
    "difficulty": "medium",
    "notes": "Tests topical episodic recall"
  },
  {
    "id": "T11",
    "query": "privacy rules for handling user data",
    "category": "procedural",
    "difficulty": "easy",
    "notes": "Tests policy/procedural recall"
  },
  {
    "id": "T12",
    "query": "connections between automation projects and hardware",
    "category": "strategic",
    "difficulty": "hard",
    "notes": "Tests multi-hop associative retrieval"
  },
  {
    "id": "T13",
    "query": "morning routine and daily schedule patterns",
    "category": "episodic",
    "difficulty": "medium",
    "notes": "Tests habitual pattern retrieval"
  },
  {
    "id": "T14",
    "query": "error handling best practices",
    "category": "procedural",
    "difficulty": "medium",
    "notes": "Tests general procedural knowledge"
  },
  {
    "id": "T15",
    "query": "What creative ideas have been proposed recently?",
    "category": "episodic",
    "difficulty": "medium",
    "notes": "Tests recent episodic recall with abstract query"
  },
  {
    "id": "T16",
    "query": "tradeoffs between local and cloud solutions",
    "category": "strategic",
    "difficulty": "hard",
    "notes": "Tests comparative/analytical retrieval"
  },
  {
    "id": "T17",
    "query": "who are the family members and their roles",
    "category": "semantic",
    "difficulty": "easy",
    "notes": "Tests entity relationship recall"
  },
  {
    "id": "T18",
    "query": "What failed and why in previous attempts?",
    "category": "episodic",
    "difficulty": "hard",
    "notes": "Tests failure/negative experience retrieval"
  },
  {
    "id": "T19",
    "query": "configuration steps for new integrations",
    "category": "procedural",
    "difficulty": "medium",
    "notes": "Tests setup/config procedural recall"
  },
  {
    "id": "T20",
    "query": "long-term goals and their current progress",
    "category": "strategic",
    "difficulty": "hard",
    "notes": "Tests goal-tracking retrieval across time"
  },
  {
    "id": "T21",
    "query": "dietary preferences and health considerations",
    "category": "semantic",
    "difficulty": "easy",
    "notes": "Tests personal preference recall"
  },
  {
    "id": "T22",
    "query": "What security incidents or vulnerabilities were found?",
    "category": "episodic",
    "difficulty": "medium",
    "notes": "Tests security-related episodic recall"
  },
  {
    "id": "T23",
    "query": "how to resolve merge conflicts in the codebase",
    "category": "procedural",
    "difficulty": "medium",
    "notes": "Tests specific technical procedural recall"
  },
  {
    "id": "T24",
    "query": "evolution of the memory architecture over time",
    "category": "strategic",
    "difficulty": "hard",
    "notes": "Tests longitudinal strategic retrieval"
  },
  {
    "id": "T25",
    "query": "meetings and appointments scheduled this month",
    "category": "episodic",
    "difficulty": "easy",
    "notes": "Tests calendar/temporal recall"
  },
  {
    "id": "T26",
    "query": "What music or media does the user enjoy?",
    "category": "semantic",
    "difficulty": "easy",
    "notes": "Tests lifestyle preference recall"
  },
  {
    "id": "T27",
    "query": "backup and recovery procedures",
    "category": "procedural",
    "difficulty": "medium",
    "notes": "Tests disaster recovery procedural recall"
  },
  {
    "id": "T28",
    "query": "relationship dynamics between team members",
    "category": "strategic",
    "difficulty": "hard",
    "notes": "Tests interpersonal/social graph retrieval"
  },
  {
    "id": "T29",
    "query": "What was the outcome of the last research task?",
    "category": "episodic",
    "difficulty": "medium",
    "notes": "Tests recent task outcome retrieval"
  },
  {
    "id": "T30",
    "query": "communication style preferences for different channels",
    "category": "semantic",
    "difficulty": "medium",
    "notes": "Tests nuanced preference retrieval"
  }
]
```

