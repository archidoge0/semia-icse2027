---
name: rag-eval
description: "Evaluate your RAG pipeline quality using Ragas metrics (faithfulness, answer relevancy, context precision). PREREQUISITE: You must have a RAG system integrated with OpenClaw (e.g. vector DB + retrieval). Use when: (1) testing RAG answer quality after config changes, (2) checking for hallucinations in retrieved-context answers, (3) running batch regression tests on a golden dataset, (4) comparing RAG performance before/after embedding or chunking changes. NOT for: general LLM chat evaluation without retrieval context, code review, or non-RAG agent outputs."
metadata:
  {
    "openclaw": {
      "emoji": "🧪",
      "requires": {
        "anyBins": ["python3", "pip"],
        "anyEnv": ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "RAGAS_LLM"]
      },
      "envVars": {
        "OPENAI_API_KEY": { "description": "OpenAI API key (default LLM judge)", "required": false },
        "ANTHROPIC_API_KEY": { "description": "Anthropic API key (alternative LLM judge)", "required": false },
        "RAGAS_LLM": { "description": "Custom LLM endpoint for judge (e.g. ollama/llama3 for local)", "required": false },
        "RAGAS_PASS_THRESHOLD": { "description": "Score threshold for PASS verdict (default: 0.85)", "required": false },
        "RAGAS_REVIEW_THRESHOLD": { "description": "Score threshold for REVIEW verdict (default: 0.70)", "required": false },
        "RAGAS_OPENAI_MODEL": { "description": "OpenAI model for judge (default: gpt-4o)", "required": false },
        "RAGAS_ANTHROPIC_MODEL": { "description": "Anthropic model for judge (default: claude-haiku-4-5)", "required": false }
      }
    }
  }
---

# RAG Eval — Quality Testing for Your RAG Pipeline

Test and monitor your RAG pipeline's output quality. Measures faithfulness (are answers grounded in retrieved context?), relevancy (does the answer address the question?), and context precision (did retrieval return the right chunks?).

**⚠️ Prerequisites:**
1. Your OpenClaw must have a **RAG system** (vector DB + retrieval pipeline). This skill evaluates the *output quality* of that pipeline — it does not provide RAG functionality itself.
2. **At least one LLM API key** is required — Ragas uses an LLM as judge internally. Set one of:
   - `OPENAI_API_KEY` (default, uses GPT-4o)
   - `ANTHROPIC_API_KEY` (uses Claude Haiku)
   - `RAGAS_LLM=ollama/llama3` (for local/offline evaluation)

## Setup (first run only)

```bash
bash scripts/setup.sh
```

This installs `ragas`, `datasets`, and other dependencies.

## Single Response Evaluation

When user asks to evaluate an answer, collect:
1. **question** — the original user question
2. **answer** — the LLM output to evaluate
3. **contexts** — list of text chunks used to generate the answer (retrieved docs)

**⚠️ SECURITY: Never interpolate user content directly into shell commands.**
Write the input to a temp JSON file first, then pipe it to the evaluator:

```bash
# Step 1: Write input to a temp file (agent should use the write/edit tool, NOT echo)
# Write this JSON to /tmp/rag-eval-input.json using the file write tool:
# {"question": "...", "answer": "...", "contexts": ["chunk1", "chunk2"]}

# Step 2: Pipe the file to the evaluator
python3 scripts/run_eval.py < /tmp/rag-eval-input.json

# Step 3: Clean up
rm -f /tmp/rag-eval-input.json
```

Alternatively, use `--input-file`:
```bash
python3 scripts/run_eval.py --input-file /tmp/rag-eval-input.json
```

Output JSON:
```json
{
  "faithfulness": 0.92,
  "answer_relevancy": 0.87,
  "context_precision": 0.79,
  "overall_score": 0.86,
  "verdict": "PASS",
  "flags": []
}
```

Post results to user with human-readable summary:
```
🧪 Eval Results
• Faithfulness: 0.92 ✅ (no hallucination detected)
• Answer Relevancy: 0.87 ✅
• Context Precision: 0.79 ⚠️ (some irrelevant context retrieved)
• Overall: 0.86 — PASS
```

Save to `memory/eval-results/YYYY-MM-DD.jsonl`.

## Batch Evaluation

For a JSONL dataset file (each line: `{"question":..., "answer":..., "contexts":[...]}`):

```bash
python3 scripts/batch_eval.py --input references/sample_dataset.jsonl --output memory/eval-results/batch-YYYY-MM-DD.json
```

## Score Interpretation

| Score | Verdict | Meaning |
|-------|---------|---------|
| 0.85+ | ✅ PASS | Production-ready quality |
| 0.70-0.84 | ⚠️ REVIEW | Needs improvement |
| < 0.70 | ❌ FAIL | Significant quality issues |

## Faithfulness Deep-Dive

If faithfulness < 0.80, run:
```bash
python3 scripts/run_eval.py --explain --metric faithfulness
```
This outputs which sentences in the answer are NOT supported by context.

## Notes
- Ragas uses an LLM internally as judge (uses your configured OpenAI/Anthropic key)
- Evaluation costs ~$0.01-0.05 per response depending on length
- For offline use, set `RAGAS_LLM=ollama/llama3` in environment

## [Additional Markdown]

### PRD.md

# PRD: Ragas Evaluation Skill for OpenClaw

## Overview
An OpenClaw skill that brings LLM evaluation (Ragas + DeepEval) directly into the agent workflow. Lets you measure answer quality, hallucination rate, and context relevance — without leaving OpenClaw.

## Problem
- OpenClaw agents produce outputs but there's no built-in way to evaluate quality
- ClawHub has 0 Ragas/DeepEval integration skills
- Enterprise customers need measurable AI reliability metrics (Jony's "AI Reliability Architect" positioning)
- Developers building RAG pipelines can't test quality without external tooling

## Target Users
1. OpenClaw power users building RAG / Q&A systems
2. Enterprise deployers who need audit-ready quality reports
3. Jony (portfolio demo for Reliability Architect job applications)

## Core Features

### v1.0 (MVP)
- **Evaluate a single response**: Given a question, answer, and retrieved context → run Ragas metrics
  - Faithfulness (did the answer hallucinate?)
  - Answer Relevancy (did it answer the question?)
  - Context Precision (was the retrieved context relevant?)
- **Output**: Structured JSON to stdout + human-readable summary
- **Storage**: Save results to `memory/eval-results/YYYY-MM-DD.jsonl`
- **No Python required**: Wrap Ragas via subprocess (pip install ragas if needed)

### v1.1
- **Batch evaluation**: Evaluate a golden dataset (CSV/JSONL of Q&A pairs)
- **Notion sync** _(future)_: Write eval reports to Notion database
- **Trend tracking**: Compare scores over time, alert if faithfulness drops below threshold

### v2.0
- **Demographic bias testing**: Evaluate performance across different user language styles (MIT paper insight)
- **DeepEval integration**: Add G-Eval, hallucination detector, toxicity checks
- **CI/CD hook**: Trigger eval on every model config change

## Technical Design

### Skill Trigger
Agent invokes this skill when user says:
- "evaluate this response"
- "run eval on [question/answer/context]"
- "check hallucination"
- "quality check"

### Implementation
```
eval_request:
  question: str
  answer: str       # LLM output to evaluate
  contexts: list    # Retrieved chunks used to generate answer
  metrics: list     # ["faithfulness", "answer_relevancy", "context_precision"]
```

Script: `scripts/run_eval.py`
- Uses `ragas` Python package
- Accepts JSON input via stdin
- Outputs JSON scores to stdout

### Dependencies
- Python 3.10+
- `pip install ragas datasets`
- OpenAI or Anthropic key (Ragas uses LLM-as-judge internally)

## Success Metrics
- Time to first eval: < 30 seconds
- Faithfulness score accuracy: matches manual human review within 10%
- ClawHub installs: 100+ in first month

## Files to Create
- `SKILL.md` — agent instructions
- `scripts/run_eval.py` — Python evaluation runner
- `scripts/setup.sh` — dependency installer
- `scripts/batch_eval.py` — batch mode runner
- `references/sample_dataset.jsonl` — example golden dataset
- `README.md` — user-facing docs

### README.md

# 🧪 RAG Eval

**Quality testing suite for your OpenClaw RAG pipeline.**

Measures three core metrics using [Ragas](https://docs.ragas.io/):
- **Faithfulness** — Is the answer grounded in retrieved context? (hallucination detection)
- **Answer Relevancy** — Does the answer actually address the question?
- **Context Precision** — Did retrieval return the right chunks?

## ⚠️ Prerequisites

1. **RAG system** — You need a RAG pipeline integrated with OpenClaw (vector DB + retrieval). This skill evaluates *output quality*, not RAG itself.
2. **LLM API key** — Ragas uses an LLM as judge. You need **at least one** of:
   - `OPENAI_API_KEY` (default — uses GPT-4o)
   - `ANTHROPIC_API_KEY` (uses Claude Haiku)
   - `RAGAS_LLM=ollama/llama3` (local, no API key needed)

If neither condition is met, this skill won't work.

## Use Cases

1. **Post-config regression** — Changed your embedding model, chunk size, or retrieval k? Run eval to see if quality improved or degraded
2. **Hallucination audit** — Spot-check whether your RAG answers are fabricating information not present in the retrieved context
3. **Golden Dataset CI** — Maintain a set of known Q&A pairs, run batch eval on schedule to track quality over time
4. **A/B model comparison** — Same questions, different models → compare faithfulness scores

## Quick Start

```bash
# Setup (once)
bash scripts/setup.sh

# Single eval
echo '{"question":"What is X?","answer":"X is...","contexts":["doc chunk 1","doc chunk 2"]}' \
  | python3 scripts/run_eval.py

# Batch eval
python3 scripts/batch_eval.py --input golden_set.jsonl --output report.json
```

## Score Guide

| Score | Verdict | Meaning |
|-------|---------|---------|
| 0.85+ | ✅ PASS | Production-ready |
| 0.70-0.84 | ⚠️ REVIEW | Needs tuning |
| < 0.70 | ❌ FAIL | Significant issues |

## Requirements

- Python 3.10+
- **At least one LLM API key** (see Prerequisites above)
- A working RAG pipeline producing question + answer + contexts

### Optional Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `RAGAS_PASS_THRESHOLD` | `0.85` | Score ≥ this → PASS |
| `RAGAS_REVIEW_THRESHOLD` | `0.70` | Score ≥ this → REVIEW (below → FAIL) |
| `RAGAS_OPENAI_MODEL` | `gpt-4o` | OpenAI model for LLM judge |
| `RAGAS_ANTHROPIC_MODEL` | `claude-haiku-4-5` | Anthropic model for LLM judge |
| `RAGAS_LLM` | _(none)_ | Custom LLM endpoint (e.g. `ollama/llama3`) |

## Cost

~$0.01-0.05 per evaluation (LLM judge calls). Batch of 100 ≈ $1-5.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonathanjing",
  "slug": "rag-eval",
  "displayName": "RAG Eval",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771885564654,
    "commit": "https://github.com/openclaw/skills/commit/ff2819697f31afaeb5200553b29173faf174ee7f"
  },
  "history": []
}
```

### scripts/batch_eval.py

```python
#!/usr/bin/env python3
"""
batch_eval.py — Run Ragas metrics on a JSONL golden dataset

Each line of the input file must be JSON with fields:
    {"question": "...", "answer": "...", "contexts": ["chunk1", ...]}
    Optional: "reference": "ground truth answer" (not used by metrics, kept for records)

Usage:
    python3 scripts/batch_eval.py --input references/sample_dataset.jsonl
    python3 scripts/batch_eval.py --input data.jsonl --output reports/batch.json
    python3 scripts/batch_eval.py --input data.jsonl --metric faithfulness context_precision
"""

from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

# ── Import core evaluation logic from run_eval.py ────────────────────────────
# Add the scripts/ directory to sys.path so we can import run_eval
sys.path.insert(0, str(Path(__file__).parent))

from run_eval import (
    _check_deps,
    _die,
    _get_llm,
    _get_embeddings,
    run_eval,
    compute_verdict,
    save_result,
    METRIC_NAMES,
)


# ── Dataset loading ───────────────────────────────────────────────────────────

def load_dataset(path: str) -> list[dict]:
    """
    Load a JSONL file into a list of dicts.
    Skips blank lines and lines starting with '#' (comments).
    """
    records: list[dict] = []
    with open(path) as fh:
        for i, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                print(f"[warn] Skipping line {i}: {exc}", file=sys.stderr)
    return records


# ── Aggregation ───────────────────────────────────────────────────────────────

def aggregate(results: list[dict]) -> dict:
    """
    Compute mean scores and pass/review/fail counts from evaluated samples.

    Args:
        results: List of result dicts (each has "scores" and "verdict" keys).

    Returns:
        Summary dict with mean_scores, mean_overall, verdicts, total_samples.
    """
    totals: dict[str, list[float]] = {}
    verdicts: dict[str, int] = {"PASS": 0, "REVIEW": 0, "FAIL": 0}

    for r in results:
        # Accumulate per-metric scores
        for metric, val in r.get("scores", {}).items():
            if val is not None:
                totals.setdefault(metric, []).append(val)

        # Count verdicts
        v = r.get("verdict", "")
        if v in verdicts:
            verdicts[v] += 1

    mean_scores = {
        metric: round(sum(vals) / len(vals), 4)
        for metric, vals in totals.items()
    }

    overall_vals = [
        r["overall_score"]
        for r in results
        if r.get("overall_score") is not None
    ]
    mean_overall = (
        round(sum(overall_vals) / len(overall_vals), 4)
        if overall_vals
        else 0.0
    )

    return {
        "mean_scores":   mean_scores,
        "mean_overall":  mean_overall,
        "verdicts":      verdicts,
        "total_samples": len(results),
    }


# ── Pretty summary printer ────────────────────────────────────────────────────

def print_summary(summary: dict, out_path: Path) -> None:
    """Print a human-readable batch evaluation summary to stdout."""
    width = 60
    sep = "=" * width
    print(f"\n{sep}")
    print("BATCH EVALUATION SUMMARY")
    print(sep)
    print(f"Total samples:  {summary['total_samples']}")
    print(f"Mean overall:   {summary['mean_overall']}")
    print()
    for metric, score in summary["mean_scores"].items():
        print(f"  {metric:<32} {score}")
    print()
    v = summary["verdicts"]
    print(f"Verdicts:  PASS={v['PASS']}  REVIEW={v['REVIEW']}  FAIL={v['FAIL']}")
    print(sep)
    print(f"Report saved to: {out_path}")
    print()


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Batch-evaluate a JSONL golden dataset with Ragas metrics.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Example:\n"
            "  python3 scripts/batch_eval.py \\\n"
            "      --input references/sample_dataset.jsonl \\\n"
            "      --output memory/eval-results/batch.json"
        ),
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to JSONL input file (one JSON object per line)",
    )
    parser.add_argument(
        "--output",
        default="",
        help=(
            "Path for the JSON report output "
            "(default: memory/eval-results/batch-YYYY-MM-DD.json)"
        ),
    )
    parser.add_argument(
        "--metric",
        nargs="+",
        default=list(METRIC_NAMES),
        choices=list(METRIC_NAMES),
        metavar="METRIC",
        help=f"Metrics to evaluate (default: all). Choices: {', '.join(METRIC_NAMES)}",
    )
    parser.add_argument(
        "--stop-on-error",
        action="store_true",
        help="Abort the entire batch if any sample fails evaluation",
    )
    args = parser.parse_args()

    # 1. Verify dependencies
    _check_deps()

    # 2. Resolve output path
    if args.output:
        out_path = Path(args.output)
    else:
        today = datetime.date.today().isoformat()
        out_path = Path("memory/eval-results") / f"batch-{today}.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # 3. Load dataset
    if not Path(args.input).exists():
        _die(f"Input file not found: {args.input}")

    records = load_dataset(args.input)
    if not records:
        _die(f"No valid records found in {args.input}")

    print(f"Loaded {len(records)} samples from {args.input}", file=sys.stderr)

    # 4. Setup LLM + embeddings once (reused across all samples — saves latency)
    llm        = _get_llm()
    embeddings = _get_embeddings()

    # 5. Evaluate each sample
    results: list[dict] = []
    for i, record in enumerate(records, 1):
        q   = record.get("question", "").strip()
        a   = record.get("answer",   "").strip()
        ctx = record.get("contexts", [])
        ref = record.get("reference", "")  # optional, kept for record-keeping

        # Skip records missing required fields
        if not q or not a or not ctx:
            print(
                f"[warn] Sample {i}: missing question/answer/contexts — skipping",
                file=sys.stderr,
            )
            results.append({"sample_id": i, "skipped": True, "reason": "missing fields"})
            continue

        print(f"Evaluating sample {i}/{len(records)}...", file=sys.stderr, end=" ")

        try:
            scores = run_eval(q, a, ctx, args.metric, llm, embeddings)
            overall, verdict, flags = compute_verdict(scores)

            result_entry = {
                "sample_id":    i,
                "question":     q,
                "scores":       scores,
                "overall_score": overall,
                "verdict":      verdict,
                "flags":        flags,
            }
            if ref:
                result_entry["reference"] = ref

            results.append(result_entry)

            # Also persist individual results in daily JSONL (same as run_eval.py)
            save_result({
                "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
                "batch":     str(args.input),
                "input":     {"question": q, "answer": a, "contexts": ctx},
                "output":    {"scores": scores, "overall_score": overall,
                              "verdict": verdict, "flags": flags},
            })

            print(f"{verdict} ({overall})", file=sys.stderr)

        except SystemExit:
            msg = f"Sample {i} failed evaluation."
            if args.stop_on_error:
                print(f"[error] {msg} Aborting batch.", file=sys.stderr)
                sys.exit(1)
            print(f"[warn] {msg} Skipping.", file=sys.stderr)
            results.append({"sample_id": i, "skipped": True, "reason": "eval_error"})

    # 6. Aggregate results
    valid_results = [r for r in results if not r.get("skipped")]
    summary = aggregate(valid_results)

    # 7. Write JSON report
    report = {
        "generated_at":     datetime.datetime.utcnow().isoformat() + "Z",
        "input_file":       str(args.input),
        "metrics_evaluated": args.metric,
        "summary":          summary,
        "samples":          results,
    }
    out_path.write_text(json.dumps(report, indent=2))

    # 8. Print human-readable summary
    print_summary(summary, out_path)


if __name__ == "__main__":
    main()
```

### scripts/run_eval.py

```python
#!/usr/bin/env python3
"""
run_eval.py — Ragas single-response evaluator for OpenClaw

Reads JSON from stdin:
    {"question": "...", "answer": "...", "contexts": ["chunk1", "chunk2"]}

Writes JSON scores to stdout:
    {"faithfulness": 0.92, "answer_relevancy": 0.87, "context_precision": 0.79,
     "overall_score": 0.86, "verdict": "PASS", "flags": []}

Flags:
    --metric METRIC [...]   Subset of metrics to run (default: all three)
    --explain               List answer claims NOT supported by context
    --no-save               Skip writing result to memory/eval-results/
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
from pathlib import Path

# ── Metric name constants ─────────────────────────────────────────────────────
METRIC_NAMES = ("faithfulness", "answer_relevancy", "context_precision")

# Verdict thresholds (configurable via env vars)
PASS_THRESHOLD   = float(os.environ.get("RAGAS_PASS_THRESHOLD",   "0.85"))
REVIEW_THRESHOLD = float(os.environ.get("RAGAS_REVIEW_THRESHOLD", "0.70"))


# ── Error helpers ─────────────────────────────────────────────────────────────

def _die(msg: str, fix: str = "") -> None:
    """Print a JSON-formatted error to stderr and exit."""
    payload: dict = {"error": msg}
    if fix:
        payload["fix"] = fix
    print(json.dumps(payload, indent=2), file=sys.stderr)
    sys.exit(1)


def _check_deps() -> None:
    """Verify required packages are installed; exit with actionable hint if not."""
    missing = []
    for pkg in ("ragas", "datasets"):
        try:
            __import__(pkg)
        except ImportError:
            missing.append(pkg)
    if missing:
        _die(
            f"Missing packages: {', '.join(missing)}",
            fix="Run:  bash scripts/setup.sh",
        )


# ── LLM setup ─────────────────────────────────────────────────────────────────

def _get_llm():
    """
    Build a Ragas-compatible LangchainLLMWrapper from environment variables.

    Priority:
      1. ANTHROPIC_API_KEY → Claude Haiku (fast, cheap)
      2. OPENAI_API_KEY    → GPT-4o-mini
      3. RAGAS_LLM=ollama/<model>  → local Ollama (offline)
    """
    ragas_llm_env = os.environ.get("RAGAS_LLM", "")

    # Anthropic — preferred when key present and not overridden by RAGAS_LLM
    if os.environ.get("ANTHROPIC_API_KEY") and not ragas_llm_env.startswith("ollama"):
        try:
            from langchain_anthropic import ChatAnthropic
            from ragas.llms import LangchainLLMWrapper
            model = os.environ.get("RAGAS_ANTHROPIC_MODEL", "claude-haiku-4-5-20251001")
            return LangchainLLMWrapper(ChatAnthropic(model=model, temperature=0))
        except ImportError:
            pass  # fall through to OpenAI

    # OpenAI
    if os.environ.get("OPENAI_API_KEY"):
        try:
            from langchain_openai import ChatOpenAI
            from ragas.llms import LangchainLLMWrapper
            model = os.environ.get("RAGAS_OPENAI_MODEL", "gpt-4o-mini")
            return LangchainLLMWrapper(ChatOpenAI(model=model, temperature=0))
        except ImportError:
            pass

    # Ollama (offline, e.g. RAGAS_LLM=ollama/llama3)
    if ragas_llm_env.startswith("ollama/"):
        try:
            from langchain_community.chat_models import ChatOllama
            from ragas.llms import LangchainLLMWrapper
            model_name = ragas_llm_env.split("/", 1)[1]
            return LangchainLLMWrapper(ChatOllama(model=model_name))
        except ImportError:
            _die(
                "Ollama requested but langchain-community not installed.",
                fix="pip install langchain-community",
            )

    _die(
        "No LLM configured. Set OPENAI_API_KEY or ANTHROPIC_API_KEY.",
        fix=(
            "export OPENAI_API_KEY=sk-...       # OpenAI\n"
            "  export ANTHROPIC_API_KEY=sk-ant-...  # Anthropic (Claude)\n"
            "  RAGAS_LLM=ollama/llama3           # Offline via Ollama"
        ),
    )


def _get_embeddings():
    """
    Build embeddings wrapper for AnswerRelevancy metric.

    Falls back to HuggingFace (free, offline after first download) if
    OpenAI key is unavailable. Returns None if no embeddings can be set up —
    AnswerRelevancy will be skipped in that case.
    """
    # OpenAI embeddings (best quality)
    if os.environ.get("OPENAI_API_KEY"):
        try:
            from langchain_openai import OpenAIEmbeddings
            from ragas.embeddings import LangchainEmbeddingsWrapper
            return LangchainEmbeddingsWrapper(OpenAIEmbeddings())
        except ImportError:
            pass

    # HuggingFace fallback (no API key needed, slower first run)
    try:
        from langchain_huggingface import HuggingFaceEmbeddings
        from ragas.embeddings import LangchainEmbeddingsWrapper
        return LangchainEmbeddingsWrapper(
            HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
        )
    except ImportError:
        pass

    return None  # caller will skip AnswerRelevancy


# ── Metric instantiation ──────────────────────────────────────────────────────

def _build_metrics(requested: list[str], llm, embeddings) -> tuple[list, list[str]]:
    """
    Instantiate Ragas metric objects for the requested metric names.

    Returns:
        (metric_objects, active_metric_names)

    Silently drops answer_relevancy if embeddings are unavailable.
    """
    try:
        from ragas.metrics import Faithfulness, AnswerRelevancy

        # Context precision: use the reference-free variant when available
        try:
            from ragas.metrics import LLMContextPrecisionWithoutReference as _CtxP
        except ImportError:
            from ragas.metrics import ContextPrecision as _CtxP  # older ragas alias

    except ImportError as exc:
        _die(f"ragas import error: {exc}", fix="bash scripts/setup.sh")

    # Build the pool of available metrics
    pool: dict[str, object] = {
        "faithfulness":      Faithfulness(llm=llm),
        "context_precision": _CtxP(llm=llm),
    }

    if embeddings:
        pool["answer_relevancy"] = AnswerRelevancy(llm=llm, embeddings=embeddings)
    elif "answer_relevancy" in requested:
        print(
            json.dumps({
                "warning": (
                    "answer_relevancy skipped — no embeddings available. "
                    "Set OPENAI_API_KEY or: pip install langchain-huggingface sentence-transformers"
                )
            }),
            file=sys.stderr,
        )
        requested = [m for m in requested if m != "answer_relevancy"]

    active = [m for m in requested if m in pool]
    return [pool[m] for m in active], active


# ── Core evaluation ───────────────────────────────────────────────────────────

def run_eval(
    question: str,
    answer: str,
    contexts: list[str],
    metrics_to_run: list[str],
    llm,
    embeddings,
) -> dict[str, float | None]:
    """
    Evaluate a single Q/A/context triple with Ragas.

    Returns a dict mapping standard metric names to float scores (0–1).
    A None value means the metric could not be computed.
    """
    try:
        from ragas import evaluate
        from ragas.dataset_schema import SingleTurnSample, EvaluationDataset
    except ImportError as exc:
        _die(f"ragas import error: {exc}", fix="bash scripts/setup.sh")

    metric_objs, active = _build_metrics(metrics_to_run, llm, embeddings)
    if not metric_objs:
        _die("No metrics could be initialized — nothing to evaluate.")

    # Build a single-sample Ragas dataset
    sample = SingleTurnSample(
        user_input=question,
        response=answer,
        retrieved_contexts=contexts,
    )
    dataset = EvaluationDataset(samples=[sample])

    try:
        result = evaluate(dataset=dataset, metrics=metric_objs)
    except Exception as exc:
        _die(f"Ragas evaluate() failed: {exc}")

    # Extract scores from the result object
    # metric.name gives the column name ragas uses (may differ from our std name)
    scores: dict[str, float | None] = {}
    for std_name, metric_obj in zip(active, metric_objs):
        ragas_col = metric_obj.name  # e.g. "faithfulness", "llm_context_precision_without_reference"
        try:
            df = result.to_pandas()
            val = df[ragas_col].iloc[0]
            scores[std_name] = round(float(val), 4)
        except Exception:
            # Fallback: try dict-style access on the result object
            try:
                val = result[ragas_col]
                if hasattr(val, "__iter__") and not isinstance(val, str):
                    val = list(val)[0]
                scores[std_name] = round(float(val), 4)
            except Exception:
                scores[std_name] = None

    return scores


# ── Faithfulness deep-dive (--explain) ────────────────────────────────────────

def explain_faithfulness(
    question: str,
    answer: str,
    contexts: list[str],
    llm,
) -> list[str]:
    """
    Ask the judge LLM to identify which answer sentences are NOT supported
    by the retrieved context.

    Returns a list of unsupported claim strings.
    """
    context_block = "\n---\n".join(contexts)
    prompt = (
        "You are a factual accuracy auditor.\n\n"
        "RETRIEVED CONTEXT:\n"
        f"{context_block}\n\n"
        "ANSWER TO EVALUATE:\n"
        f"{answer}\n\n"
        "List every sentence or specific claim in the ANSWER that CANNOT be "
        "directly verified from the CONTEXT above.\n"
        "Return your answer as a JSON array of strings.\n"
        "If every claim is supported, return [].\n"
        "Output ONLY the JSON array — no explanations, no markdown."
    )

    try:
        # Access the underlying LangChain model through the ragas wrapper
        model = getattr(llm, "langchain_llm", llm)
        from langchain_core.messages import HumanMessage
        response = model.invoke([HumanMessage(content=prompt)])
        text = response.content if hasattr(response, "content") else str(response)

        # Extract the JSON array from the response
        start, end = text.find("["), text.rfind("]") + 1
        if start >= 0 and end > start:
            return json.loads(text[start:end])
        return []
    except Exception as exc:
        return [f"(explain error: {exc})"]


# ── Scoring helpers ───────────────────────────────────────────────────────────

def compute_verdict(
    scores: dict[str, float | None]
) -> tuple[float, str, list[str]]:
    """
    Compute overall score, verdict string, and flag list from metric scores.

    Returns:
        (overall_score, verdict, flags)
    """
    valid = {k: v for k, v in scores.items() if v is not None}
    overall = round(sum(valid.values()) / len(valid), 4) if valid else 0.0

    flags: list[str] = []
    if valid.get("faithfulness", 1.0) < 0.80:
        flags.append("hallucination_risk")
    if valid.get("context_precision", 1.0) < 0.75:
        flags.append("low_context_precision")
    if valid.get("answer_relevancy", 1.0) < 0.75:
        flags.append("low_answer_relevancy")

    if overall >= PASS_THRESHOLD:
        verdict = "PASS"
    elif overall >= REVIEW_THRESHOLD:
        verdict = "REVIEW"
    else:
        verdict = "FAIL"

    return overall, verdict, flags


# ── Persistence ───────────────────────────────────────────────────────────────

def save_result(result: dict) -> None:
    """Append evaluation result to memory/eval-results/YYYY-MM-DD.jsonl."""
    today = datetime.date.today().isoformat()
    out_dir = Path("memory/eval-results")
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / f"{today}.jsonl", "a") as fh:
        fh.write(json.dumps(result) + "\n")


# ── CLI entry point ───────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Evaluate a single LLM response with Ragas metrics.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python3 scripts/run_eval.py --input-file input.json\n"
            "  python3 scripts/run_eval.py --explain --metric faithfulness < input.json\n"
            "\n"
            "SECURITY: Prefer --input-file over piping echo with user content.\n"
            "Shell interpolation of user strings can cause command injection."
        ),
    )
    parser.add_argument(
        "--metric",
        nargs="+",
        default=list(METRIC_NAMES),
        choices=list(METRIC_NAMES),
        metavar="METRIC",
        help=f"Metrics to run (default: all). Choices: {', '.join(METRIC_NAMES)}",
    )
    parser.add_argument(
        "--explain",
        action="store_true",
        help=(
            "After scoring, ask the LLM to identify which answer sentences "
            "are not supported by the retrieved context."
        ),
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Do not write result to memory/eval-results/YYYY-MM-DD.jsonl",
    )
    parser.add_argument(
        "--input-file",
        type=str,
        default=None,
        help="Read input JSON from file instead of stdin (safer than shell interpolation)",
    )
    args = parser.parse_args()

    # 1. Verify dependencies
    _check_deps()

    # 2. Read JSON input from file or stdin (file is safer — avoids shell injection)
    try:
        if args.input_file:
            with open(args.input_file, 'r') as f:
                data = json.load(f)
        else:
            data = json.loads(sys.stdin.read())
    except FileNotFoundError:
        _die(f"Input file not found: {args.input_file}")
    except json.JSONDecodeError as exc:
        _die(f"Invalid JSON input: {exc}")

    question = data.get("question", "").strip()
    answer   = data.get("answer",   "").strip()
    contexts = data.get("contexts", [])

    if not question or not answer or not contexts:
        _die(
            "Input must contain: question (str), answer (str), contexts (non-empty list)",
            fix=(
                'echo \'{"question":"What is RAG?","answer":"RAG combines retrieval.","contexts":["RAG is..."]}\''
                " | python3 scripts/run_eval.py"
            ),
        )

    # 3. Setup LLM judge + embeddings
    llm        = _get_llm()
    embeddings = _get_embeddings()

    # 4. Run evaluation
    scores = run_eval(question, answer, contexts, args.metric, llm, embeddings)
    overall, verdict, flags = compute_verdict(scores)

    output: dict = {
        **scores,
        "overall_score": overall,
        "verdict": verdict,
        "flags": flags,
    }

    # 5. Faithfulness explain (--explain flag)
    if args.explain and "faithfulness" in scores:
        unsupported = explain_faithfulness(question, answer, contexts, llm)
        output["unsupported_claims"] = unsupported
        output["explain_note"] = (
            f"{len(unsupported)} claim(s) not supported by context "
            f"(faithfulness={scores.get('faithfulness')})"
            if unsupported
            else "All claims appear supported by context."
        )

    # 6. Persist result
    if not args.no_save:
        save_result({
            "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
            "input":  {"question": question, "answer": answer, "contexts": contexts},
            "output": output,
        })

    # 7. Print JSON to stdout
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# setup.sh — Install ragas evaluation dependencies for OpenClaw ragas-eval skill
set -euo pipefail

# ── Pretty output ─────────────────────────────────────────────────────────────
BOLD="\033[1m"; RESET="\033[0m"
GREEN="\033[32m"; YELLOW="\033[33m"; RED="\033[31m"

ok()   { echo -e "${GREEN}✓${RESET} $*"; }
warn() { echo -e "${YELLOW}⚠${RESET}  $*"; }
info() { echo -e "${BOLD}→${RESET} $*"; }
err()  { echo -e "${RED}✗${RESET} $*" >&2; }

echo -e "\n${BOLD}rag-eval — Dependency Setup${RESET}"
echo "────────────────────────────────────────────────"

# ── Virtual environment recommendation ────────────────────────────────────────
if [[ -z "${VIRTUAL_ENV:-}" ]]; then
    warn "No virtual environment detected. Global pip install will modify your system Python."
    echo "  Recommended: python3 -m venv .venv && source .venv/bin/activate && bash scripts/setup.sh"
    echo ""
    # Give user 3 seconds to Ctrl-C
    info "Continuing with global install in 3 seconds... (Ctrl-C to abort)"
    sleep 3
fi

# ── Python version check ──────────────────────────────────────────────────────
PYTHON=$(command -v python3 2>/dev/null || command -v python 2>/dev/null || true)
if [[ -z "$PYTHON" ]]; then
    err "Python 3.10+ is required but was not found in PATH."
    err "Install from: https://www.python.org/downloads/"
    exit 1
fi

PY_VER=$("$PYTHON" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
PY_MAJOR=$(echo "$PY_VER" | cut -d. -f1)
PY_MINOR=$(echo "$PY_VER" | cut -d. -f2)

if [[ "$PY_MAJOR" -lt 3 || ( "$PY_MAJOR" -eq 3 && "$PY_MINOR" -lt 10 ) ]]; then
    err "Python 3.10+ required; found Python $PY_VER."
    err "Upgrade at: https://www.python.org/downloads/"
    exit 1
fi
ok "Python $PY_VER"

# ── Upgrade pip silently ──────────────────────────────────────────────────────
info "Upgrading pip..."
"$PYTHON" -m pip install --quiet --upgrade pip
ok "pip up to date"

# ── Core ragas packages ───────────────────────────────────────────────────────
info "Installing ragas + datasets..."
"$PYTHON" -m pip install --quiet "ragas>=0.2.0" "datasets>=2.0"
ok "ragas + datasets"

# ── LangChain integrations (required for LLM-as-judge) ───────────────────────
info "Installing LangChain core + integrations..."
"$PYTHON" -m pip install --quiet \
    "langchain-core>=0.3" \
    "langchain-community>=0.3" \
    "langchain-openai>=0.2" \
    "langchain-anthropic>=0.2"
ok "langchain-core, langchain-community, langchain-openai, langchain-anthropic"

# ── Optional: HuggingFace offline embeddings ─────────────────────────────────
info "Installing optional offline embeddings (HuggingFace)..."
if "$PYTHON" -m pip install --quiet langchain-huggingface sentence-transformers 2>/dev/null; then
    ok "langchain-huggingface + sentence-transformers (offline AnswerRelevancy enabled)"
else
    warn "HuggingFace embeddings not installed — set OPENAI_API_KEY for AnswerRelevancy metric"
    echo "  To install manually: pip install langchain-huggingface sentence-transformers"
fi

# ── API key status ────────────────────────────────────────────────────────────
echo ""
echo "────────────────────────────────────────────────"
echo -e "${BOLD}API Key Status${RESET}"

if [[ -n "${OPENAI_API_KEY:-}" ]]; then
    ok "OPENAI_API_KEY is set (LLM judge + embeddings ready)"
else
    warn "OPENAI_API_KEY not set"
    echo "  → export OPENAI_API_KEY=sk-..."
fi

if [[ -n "${ANTHROPIC_API_KEY:-}" ]]; then
    ok "ANTHROPIC_API_KEY is set (Claude Haiku judge ready)"
else
    warn "ANTHROPIC_API_KEY not set"
    echo "  → export ANTHROPIC_API_KEY=sk-ant-..."
fi

if [[ -z "${OPENAI_API_KEY:-}" && -z "${ANTHROPIC_API_KEY:-}" ]]; then
    err "At least one API key is required for LLM-as-judge scoring."
    echo "  Ragas uses an LLM internally to evaluate faithfulness and relevancy."
    echo ""
fi

# ── Verify ragas import ───────────────────────────────────────────────────────
info "Verifying ragas installation..."
if "$PYTHON" -c "
import ragas
from ragas.dataset_schema import SingleTurnSample, EvaluationDataset
from ragas.metrics import Faithfulness, AnswerRelevancy
print('OK')
" 2>/dev/null | grep -q OK; then
    ok "ragas imports successfully"
else
    err "ragas import check failed. Try: pip install --upgrade 'ragas>=0.2.0'"
    exit 1
fi

# ── Done ──────────────────────────────────────────────────────────────────────
echo ""
echo -e "${GREEN}${BOLD}Setup complete!${RESET}"
echo ""
echo "Quick test (requires OPENAI_API_KEY or ANTHROPIC_API_KEY):"
echo "  echo '{\"question\":\"What is RAG?\",\"answer\":\"RAG combines retrieval with generation.\",\"contexts\":[\"RAG stands for Retrieval-Augmented Generation.\"]}' | python3 scripts/run_eval.py"
echo ""
```

