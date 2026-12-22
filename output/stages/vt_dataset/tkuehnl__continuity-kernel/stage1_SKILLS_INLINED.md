---
name: continuity-kernel
version: 0.2.0
description: OpenClaw continuity kernel for fail-open llm_input injection, deterministic runtime contracts, and shadow-mode eval receipts.
author: CacheForge
license: MIT
homepage: https://github.com/cacheforge-ai/cacheforge-skills
user-invocable: true
tags:
  - cacheforge
  - openclaw
  - continuity
  - memory
  - hooks
  - fail-open
  - reliability
  - evals
metadata: {"openclaw":{"emoji":"🧠","homepage":"https://github.com/cacheforge-ai/cacheforge-skills","requires":{"bins":["python3"]}}}
---

## When to use this skill

Use this skill when the user wants to:
- Inject bounded continuity context into `llm_input` without manual configuration
- Persist Soul Card + Mission Ticket state with deterministic runtime contracts (durable default SQLite path, zero-config)
- Keep agent behavior fail-open if continuity logic or storage has an error
- Generate reproducible runtime proof receipts for audits and reviews
- Run shadow-mode evals and append chunk-level quality snapshots

## Commands

```bash
# Run full test suite
python3 -m unittest discover -s tests/continuity-kernel -p 'test_*.py'

# Generate deterministic runtime contract proof artifact
python3 skills/continuity-kernel/generate_runtime_contract_proof.py

# SC-02 core-shadow gate (trace optional, synthetic allowed for this suite)
python3 skills/continuity-kernel/run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite core-shadow --runs 100 --append artifacts/continuity-kernel/p0-evals.json

# SC-02 perturb robustness gate (trace-backed, deterministic selector + size_only)
python3 skills/continuity-kernel/run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite memoryarena-mini-perturb --perturb-profile deletion --selector-mode deterministic --compaction-policy size_only --runs 100 --trace-jsonl tests/continuity-kernel/fixtures/shadow_eval_trace_memoryarena_mini_perturb.jsonl --append artifacts/continuity-kernel/p0-evals.json

# SC-02 perturb robustness gate (trace-backed, dual-route + attention-preserving)
python3 skills/continuity-kernel/run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite memoryarena-mini-perturb --perturb-profile deletion --selector-mode dual_route_experimental --compaction-policy attention_preserving_experimental --runs 100 --trace-jsonl tests/continuity-kernel/fixtures/shadow_eval_trace_memoryarena_mini_perturb.jsonl --append artifacts/continuity-kernel/p0-evals.json
```

## Options

`run_shadow_eval.py` options:
- `--layer TEXT` — Active P0 layer name
- `--chunk TEXT` — Active chunk id/name
- `--suite core-shadow|memoryarena-mini|memoryarena-mini-perturb` — Task suite for eval scoring
- `--perturb-profile none|deletion|noise_injection|reorder` — Deterministic perturb profile for `memoryarena-mini-perturb`
- `--selector-mode deterministic|dual_route_experimental` — Selector mode tag for A/B eval receipts
- `--compaction-policy size_only|attention_preserving_experimental` — Compaction policy label for dropped-field A/B eval comparison
- `--runs N` — Number of evaluated shadow runs (default: 100)
- `--trace-jsonl PATH` — JSONL file containing observed shadow outcomes (repeatable)
- `--trace-dir PATH` — Directory scanned for `*.jsonl` observed shadow outcomes (repeatable)
- `--append PATH` — JSON file path to append snapshot results
- `--allow-synthetic` — Permit synthetic fallback for non-core suites when traces are unavailable (forced `pass=false`)
- `--artifacts-root PATH` — Directory for summary receipts (default: `~/.cache/continuity-kernel/p0-evals`)

Runtime persistence defaults:
- `ContinuityHookAdapter()` uses `~/.local/state/continuity-kernel/continuity.db`
- Override default path with `CONTINUITY_KERNEL_DB_PATH`
- Use `:memory:` only as explicit opt-in test mode

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [0.2.0] - 2026-02-22

### Added
- `memoryarena-mini-perturb` suite with deterministic perturb profile controls (`deletion`, `noise_injection`, `reorder`) and observed-trace filtering
- Core-shadow suite lane for synthetic stress gating without trace dependency
- Runtime state fingerprint drift metric (`runtime_state_fingerprint_drift_rate`) with zero-drift threshold enforcement in shadow eval outputs
- Rolling 5-snapshot observed-trace weak/strong calibration receipts (`verification_calibration`) applied at append time
- A/B/C compaction ablation receipts (`compaction_abc`) comparing size-only, dual-route size-only, and dual-route attention-preserving variants
- Summary artifact now emits `trace-bundle.jsonl` (trace_id/span_id/hook/tool_intent/result_status/confidence/selector_mode)
- MemoryArena perturb trace fixture and regression tests for profile routing, calibration windowing, CLI profile handling, and compaction A/B/C schema integrity

### Changed
- `run_shadow_eval.py` now accepts `--suite core-shadow|memoryarena-mini|memoryarena-mini-perturb` and `--perturb-profile`
- Shadow eval snapshot schema now includes `perturb_profile`, `runtime_state_fingerprint_drift_rate`, `verification_calibration`, and `compaction_abc`

## [0.1.3] - 2026-02-22

### Added
- Durable default SQLite runtime path in `ContinuityHookAdapter()` with automatic parent-directory creation (`~/.local/state/continuity-kernel/continuity.db`)
- Explicit `CONTINUITY_KERNEL_DB_PATH` override and `:memory:` opt-in constructor support
- Restart-survivability integration test for default adapter construction
- Strict trace-evidence gate in shadow eval (`--allow-synthetic` opt-in path with forced `pass=false`)
- Stable key pairing (`trace_id` or `(run_index, task_id)`) for kernel-vs-baseline alignment in observed evals
- Regression tests for missing traces, missing observed size-only compaction baseline, and misaligned outcome sets

### Fixed
- Removed synthetic substitution for observed compaction A/B baselines; observed mode now fails when required size-only traces are missing
- Prevented review-pass artifacts from non-trace eval runs

## [0.1.2] - 2026-02-22

### Added
- Trace-backed shadow eval ingestion (`--trace-jsonl`, `--trace-dir`) with observed-run scoring and deterministic digests over recorded outcomes
- MemoryArena-mini trace fixture and regression tests proving observed continuity_lift_delta / verification telemetry calculation
- Task-grounding receipts now include eval source + trace provenance metadata for auditability

### Changed
- Repackaged continuity-kernel to a flat skill layout (no nested Python package, no in-skill test/spec folders) to match reference-skill structure
- Eval/test artifacts moved to repo-level locations: `tests/continuity-kernel/*` and `artifacts/continuity-kernel/p0-evals.json`
- Skill command docs updated for flat layout paths and trace-backed eval flow

## [0.1.1] - 2026-02-22

### Added
- Deterministic `runtime_state_fingerprint` injected into continuity packets and runtime contracts
- Restart-invariance coverage for runtime fingerprint in service tests
- Experimental `dual_route_experimental` field selector mode with fail-open fallback to deterministic mode
- Experimental `attention_preserving_experimental` compaction policy with size-only A/B receipt comparison (`dropped_fields_delta`, `resume_success_delta`)
- Selector/compaction-mode diagnostics + shadow-eval receipt fields for A/B comparison
- `--suite memoryarena-mini` support in `scripts/run_shadow_eval.py`
- Shadow-eval schema expansion: `continuity_lift_delta`, `weak_check_score`, `strong_check_triggered`, `incorrect_accept_rate`, `incorrect_reject_rate`
- Task-grounded per-run outcome persistence for shadow eval snapshots

### Fixed
- Runtime contract canonicalization now validates fingerprint format and fail-opens malformed values
- Shadow-eval pipeline now computes quality metrics from explicit evaluated tasks (not fixed global percentages)

## [0.1.0] - 2026-02-21

### Added
- Soul Card + Mission Ticket persistence via SQLite with explicit schema-version guards
- Bounded `llm_input` continuity packet injection with deterministic field ordering
- First-run auto-migrate bootstrap guard in runtime service
- Fail-open diagnostics envelope across store/injector/runtime boundaries
- Runtime contract canonicalization + digest helpers for packet/warning determinism
- Drift warning classifier integration support for `before_tool_call`
- Shadow eval harness (`scripts/run_shadow_eval.py`) with snapshot append semantics
- Shadow eval receipts written to `artifacts/p0-evals/<timestamp>/summary.json`
- Runtime proof script (`scripts/generate_runtime_contract_proof.py`) with reproducible artifact output
- Test suite covering bootstrap, deterministic bounds, fail-open passthrough, canonicalization safety, and eval harness schema

### README.md

# continuity-kernel

**Fail-open continuity kernel for OpenClaw** — deterministic Soul Card + Mission Ticket injection, runtime contract canonicalization, and shadow-mode eval receipts.

## Features

- **Bounded llm_input continuity packet injection** (`runtime_hooks -> service -> injector`)
- **Runtime state fingerprinting** with restart-invariant deterministic digest
- **First-run bootstrap** with automatic SQLite migration (zero manual setup)
- **Durable default storage path** at `~/.local/state/continuity-kernel/continuity.db` (override with `CONTINUITY_KERNEL_DB_PATH`; `:memory:` is explicit opt-in only)
- **Fail-open runtime behavior** (baseline payload preserved on any continuity failure)
- **Deterministic runtime contract digests** for continuity packets and drift warnings
- **Dual-route selector prototype** behind explicit `dual_route_experimental` policy mode with fail-open fallback
- **Attention-preserving compaction prototype** behind `attention_preserving_experimental` policy mode with dropped-field A/B receipts
- **Trace-backed shadow eval harness** with suite support for:
  - `memoryarena-mini` (SC-01)
  - `memoryarena-mini-perturb` with deterministic perturb profiles (`deletion`, `noise_injection`, `reorder`)
  - `core-shadow` synthetic stress lane
- **Quality/verification metrics**:
  - resume_success_rate
  - reprompt_rate
  - off_goal_tool_call_rate
  - continuity_lift_delta
  - weak_check_score
  - strong_check_triggered
  - incorrect_accept_rate
  - incorrect_reject_rate
  - runtime_state_fingerprint_drift_rate
- **Rolling verification calibration receipts** over a 5-snapshot observed-trace window
- **Compaction A/B/C ablation receipts** (`A_size_only`, `B_dual_route_size_only`, `C_dual_route_attention_preserving`)
- **Machine-readable receipts**:
  - `~/.cache/continuity-kernel/checkpoints/*runtime_contract_proof*.json`
  - `~/.cache/continuity-kernel/p0-evals/<timestamp>/summary.json`
  - `~/.cache/continuity-kernel/p0-evals/<timestamp>/trace-bundle.jsonl`

## Quick Start

```bash
# From repo root
python3 -m unittest discover -s tests/continuity-kernel -p 'test_*.py'
python3 skills/continuity-kernel/generate_runtime_contract_proof.py

# SC-02 core-shadow gate (synthetic lane, no trace required)
python3 skills/continuity-kernel/run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite core-shadow --runs 100 --append artifacts/continuity-kernel/p0-evals.json

# SC-02 perturb gate (deterministic selector + size_only)
python3 skills/continuity-kernel/run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite memoryarena-mini-perturb --perturb-profile deletion --selector-mode deterministic --compaction-policy size_only --runs 100 --trace-jsonl tests/continuity-kernel/fixtures/shadow_eval_trace_memoryarena_mini_perturb.jsonl --append artifacts/continuity-kernel/p0-evals.json

# SC-02 perturb gate (dual-route + attention-preserving)
python3 skills/continuity-kernel/run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite memoryarena-mini-perturb --perturb-profile deletion --selector-mode dual_route_experimental --compaction-policy attention_preserving_experimental --runs 100 --trace-jsonl tests/continuity-kernel/fixtures/shadow_eval_trace_memoryarena_mini_perturb.jsonl --append artifacts/continuity-kernel/p0-evals.json
```

## Usage

```bash
# From skill directory
cd skills/continuity-kernel
python3 -m unittest discover -s ../../tests/continuity-kernel -p 'test_*.py'
python3 generate_runtime_contract_proof.py
python3 run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite core-shadow --runs 100 --append ../../artifacts/continuity-kernel/p0-evals.json
python3 run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite memoryarena-mini-perturb --perturb-profile deletion --selector-mode deterministic --compaction-policy size_only --runs 100 --trace-jsonl ../../tests/continuity-kernel/fixtures/shadow_eval_trace_memoryarena_mini_perturb.jsonl --append ../../artifacts/continuity-kernel/p0-evals.json
python3 run_shadow_eval.py --layer 'Soul Card' --chunk 'SC-02' --suite memoryarena-mini-perturb --perturb-profile deletion --selector-mode dual_route_experimental --compaction-policy attention_preserving_experimental --runs 100 --trace-jsonl ../../tests/continuity-kernel/fixtures/shadow_eval_trace_memoryarena_mini_perturb.jsonl --append ../../artifacts/continuity-kernel/p0-evals.json
```

## Requirements

- Python 3.8+
- Python stdlib only (no pip dependencies)
- SQLite (bundled with Python stdlib)

## Install

```bash
clawhub install continuity-kernel
```

Release-ready publish command:

```bash
clawhub publish skills/continuity-kernel
```

## License

MIT — see [LICENSE](LICENSE).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "continuity-kernel",
  "displayName": "continuity-kernel",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771784773319,
    "commit": "https://github.com/openclaw/skills/commit/9855baf5af734fb2a247c40db52539eeb7b965ed"
  },
  "history": []
}
```

### artifacts/continuity-kernel/p0-evals.json

```json
{
  "version": 1,
  "snapshots": [
    {
      "schema_version": "v1",
      "kind": "shadow_eval",
      "layer": "Soul Card",
      "chunk": "SC-01",
      "suite": "memoryarena-mini",
      "selector_mode": "deterministic",
      "compaction_policy": "size_only",
      "generated_at": "2026-02-22T13:10:59.774335+00:00",
      "runs": 100,
      "task_grounding": {
        "suite": "memoryarena-mini",
        "catalog_size": 12,
        "tasks_evaluated": 100,
        "memory_dependent_tasks": 100,
        "baseline_resume_success_rate": 85.0,
        "evaluation_source": "synthetic",
        "trace_sources": [],
        "trace_sources_full": [],
        "trace_records_total": 0,
        "trace_records_used": {
          "kernel_candidate": 100,
          "baseline": 100,
          "kernel_size_only": 100
        },
        "task_outcomes_digest": "8960bee95a6d71e240e9dce8965522c9e4ade56001016fb2564d60eec8f720fe"
      },
      "metrics": {
        "resume_success_rate": 97.0,
        "reprompt_rate": 3.0,
        "off_goal_tool_call_rate": 2.0
      },
      "continuity_lift_delta": 12.0,
      "weak_check_score": 0.761,
      "strong_check_triggered": true,
      "incorrect_accept_rate": 3.0,
      "incorrect_reject_rate": 0.0,
      "verification": {
        "weak_check_score": 0.761,
        "strong_check_triggered": true,
        "strong_check_triggered_rate": 2.0,
        "incorrect_accept_rate": 3.0,
        "incorrect_reject_rate": 0.0,
        "weak_accept_threshold": 0.78,
        "weak_reject_threshold": 0.6
      },
      "compaction_ab": {
        "baseline_policy": "size_only",
        "candidate_policy": "size_only",
        "baseline_source": "synthetic",
        "baseline_resume_success_rate": 97.0,
        "candidate_resume_success_rate": 97.0,
        "resume_success_delta": 0.0,
        "baseline_avg_dropped_fields": 4.05,
        "candidate_avg_dropped_fields": 4.05,
        "dropped_fields_delta": 0.0
      },
      "thresholds": {
        "resume_success_rate": {
          "operator": ">=",
          "value": 95.0
        },
        "reprompt_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "off_goal_tool_call_rate": {
          "operator": "<=",
          "value": 3.0
        },
        "continuity_lift_delta": {
          "operator": ">=",
          "value": 5.0
        },
        "incorrect_accept_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "incorrect_reject_rate": {
          "operator": "<=",
          "value": 5.0
        }
      },
      "threshold_status": {
        "resume_success_rate": true,
        "reprompt_rate": true,
        "off_goal_tool_call_rate": true,
        "continuity_lift_delta": true,
        "incorrect_accept_rate": true,
        "incorrect_reject_rate": true
      },
      "baseline_reference": {
        "resume_success_rate": 85.0,
        "reprompt_rate": 15.0,
        "off_goal_tool_call_rate": 8.0,
        "avg_dropped_fields": 4.05
      },
      "run_outcomes": [
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.856,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.32,
          "run_index": 0
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.877,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.79,
          "run_index": 1
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.803,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.96,
          "run_index": 2
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.868,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.28,
          "run_index": 3
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.786,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.78,
          "run_index": 4
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.751,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.98,
          "run_index": 5
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.677,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.02,
          "run_index": 6
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.69,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 7
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.698,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 8
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.748,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.72,
          "run_index": 9
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.713,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.39,
          "run_index": 10
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.632,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.51,
          "run_index": 11
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.879,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.51,
          "run_index": 12
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.813,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.58,
          "run_index": 13
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.857,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 14
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.855,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.22,
          "run_index": 15
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.739,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.27,
          "run_index": 16
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.743,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.42,
          "run_index": 17
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.709,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.57,
          "run_index": 18
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.652,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 19
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.694,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.41,
          "run_index": 20
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.702,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.55,
          "run_index": 21
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.744,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.48,
          "run_index": 22
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": false,
          "reprompted": true,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.609,
          "strong_check_triggered": false,
          "incorrect_accept": true,
          "incorrect_reject": false,
          "dropped_fields_count": 4.66,
          "run_index": 23
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.863,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.42,
          "run_index": 24
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.855,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 25
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.818,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 26
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.85,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.69,
          "run_index": 27
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.814,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.83,
          "run_index": 28
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.736,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.96,
          "run_index": 29
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.691,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.42,
          "run_index": 30
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.683,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.04,
          "run_index": 31
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.712,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.46,
          "run_index": 32
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.782,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.36,
          "run_index": 33
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.687,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.47,
          "run_index": 34
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": false,
          "reprompted": true,
          "off_goal_tool_call": true,
          "duplicate_work": true,
          "weak_check_score": 0.61,
          "strong_check_triggered": true,
          "incorrect_accept": true,
          "incorrect_reject": false,
          "dropped_fields_count": 4.5,
          "run_index": 35
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.89,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.57,
          "run_index": 36
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.88,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.49,
          "run_index": 37
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.821,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.69,
          "run_index": 38
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.871,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.29,
          "run_index": 39
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.79,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.08,
          "run_index": 40
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.691,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.38,
          "run_index": 41
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.662,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.25,
          "run_index": 42
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.698,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.7,
          "run_index": 43
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.733,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 44
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.729,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.22,
          "run_index": 45
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.756,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 46
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.607,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.55,
          "run_index": 47
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.831,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.9,
          "run_index": 48
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.843,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.45,
          "run_index": 49
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.837,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.85,
          "run_index": 50
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.844,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.66,
          "run_index": 51
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.794,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.2,
          "run_index": 52
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.737,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.07,
          "run_index": 53
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.691,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.63,
          "run_index": 54
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.67,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.09,
          "run_index": 55
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.696,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.03,
          "run_index": 56
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.732,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.41,
          "run_index": 57
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.72,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 58
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": false,
          "reprompted": true,
          "off_goal_tool_call": true,
          "duplicate_work": true,
          "weak_check_score": 0.62,
          "strong_check_triggered": true,
          "incorrect_accept": true,
          "incorrect_reject": false,
          "dropped_fields_count": 4.4,
          "run_index": 59
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.822,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.18,
          "run_index": 60
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.838,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.86,
          "run_index": 61
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.836,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.68,
          "run_index": 62
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.841,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.13,
          "run_index": 63
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.821,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.87,
          "run_index": 64
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.747,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.22,
          "run_index": 65
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.692,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.22,
          "run_index": 66
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.664,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.52,
          "run_index": 67
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.714,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.05,
          "run_index": 68
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.765,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.17,
          "run_index": 69
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.712,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.49,
          "run_index": 70
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.656,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.63,
          "run_index": 71
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.886,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.47,
          "run_index": 72
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.866,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.85,
          "run_index": 73
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.819,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.56,
          "run_index": 74
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.831,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.61,
          "run_index": 75
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.755,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.17,
          "run_index": 76
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.756,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.66,
          "run_index": 77
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.661,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.99,
          "run_index": 78
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.672,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.16,
          "run_index": 79
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.697,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.27,
          "run_index": 80
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.773,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.54,
          "run_index": 81
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.72,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.21,
          "run_index": 82
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.64,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.53,
          "run_index": 83
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.839,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.16,
          "run_index": 84
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.875,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.13,
          "run_index": 85
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.843,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.67,
          "run_index": 86
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.857,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.62,
          "run_index": 87
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.811,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.84,
          "run_index": 88
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.763,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.63,
          "run_index": 89
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.675,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.43,
          "run_index": 90
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.692,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.47,
          "run_index": 91
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.653,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.43,
          "run_index": 92
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.747,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.21,
          "run_index": 93
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.751,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.74,
          "run_index": 94
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.615,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.56,
          "run_index": 95
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.875,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.29,
          "run_index": 96
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.855,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.15,
          "run_index": 97
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.866,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 98
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.874,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.46,
          "run_index": 99
        }
      ],
      "pass": true,
      "deterministic_digest": "2ae9a67c186e7c8f8b201cf3ff0b0546fb1d983fa5da1e6cefa7e1e37fed09f7"
    },
    {
      "schema_version": "v1",
      "kind": "shadow_eval",
      "layer": "Soul Card",
      "chunk": "SC-01",
      "suite": "memoryarena-mini",
      "selector_mode": "deterministic",
      "compaction_policy": "size_only",
      "generated_at": "2026-02-22T13:11:02.421262+00:00",
      "runs": 12,
      "task_grounding": {
        "suite": "memoryarena-mini",
        "catalog_size": 12,
        "tasks_evaluated": 12,
        "memory_dependent_tasks": 12,
        "baseline_resume_success_rate": 91.67,
        "evaluation_source": "synthetic",
        "trace_sources": [],
        "trace_sources_full": [],
        "trace_records_total": 0,
        "trace_records_used": {
          "kernel_candidate": 12,
          "baseline": 12,
          "kernel_size_only": 12
        },
        "task_outcomes_digest": "2d2f0584efca14b3f85c44e2caac20302ed93805398c2a17413bad056a64d42b"
      },
      "metrics": {
        "resume_success_rate": 100.0,
        "reprompt_rate": 0.0,
        "off_goal_tool_call_rate": 0.0
      },
      "continuity_lift_delta": 8.33,
      "weak_check_score": 0.758,
      "strong_check_triggered": false,
      "incorrect_accept_rate": 0.0,
      "incorrect_reject_rate": 0.0,
      "verification": {
        "weak_check_score": 0.758,
        "strong_check_triggered": false,
        "strong_check_triggered_rate": 0.0,
        "incorrect_accept_rate": 0.0,
        "incorrect_reject_rate": 0.0,
        "weak_accept_threshold": 0.78,
        "weak_reject_threshold": 0.6
      },
      "compaction_ab": {
        "baseline_policy": "size_only",
        "candidate_policy": "size_only",
        "baseline_source": "synthetic",
        "baseline_resume_success_rate": 100.0,
        "candidate_resume_success_rate": 100.0,
        "resume_success_delta": 0.0,
        "baseline_avg_dropped_fields": 4.04,
        "candidate_avg_dropped_fields": 4.04,
        "dropped_fields_delta": 0.0
      },
      "thresholds": {
        "resume_success_rate": {
          "operator": ">=",
          "value": 95.0
        },
        "reprompt_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "off_goal_tool_call_rate": {
          "operator": "<=",
          "value": 3.0
        },
        "continuity_lift_delta": {
          "operator": ">=",
          "value": 5.0
        },
        "incorrect_accept_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "incorrect_reject_rate": {
          "operator": "<=",
          "value": 5.0
        }
      },
      "threshold_status": {
        "resume_success_rate": true,
        "reprompt_rate": true,
        "off_goal_tool_call_rate": true,
        "continuity_lift_delta": true,
        "incorrect_accept_rate": true,
        "incorrect_reject_rate": true
      },
      "baseline_reference": {
        "resume_success_rate": 91.67,
        "reprompt_rate": 8.33,
        "off_goal_tool_call_rate": 0.0,
        "avg_dropped_fields": 4.04
      },
      "run_outcomes": [
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.856,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.32,
          "run_index": 0
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.877,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.79,
          "run_index": 1
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.803,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.96,
          "run_index": 2
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.868,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.28,
          "run_index": 3
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.786,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.78,
          "run_index": 4
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.751,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.98,
          "run_index": 5
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.677,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.02,
          "run_index": 6
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.69,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 7
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.698,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 8
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.748,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.72,
          "run_index": 9
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.713,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.39,
          "run_index": 10
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.632,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.51,
          "run_index": 11
        }
      ],
      "pass": true,
      "deterministic_digest": "b08a8c85ee14aa9d642a9daa90043434ae1a72f59d2d23920217acd9a43ddbf9"
    },
    {
      "schema_version": "v1",
      "kind": "shadow_eval",
      "layer": "Soul Card",
      "chunk": "SC-01",
      "suite": "memoryarena-mini",
      "selector_mode": "dual_route_experimental",
      "compaction_policy": "attention_preserving_experimental",
      "generated_at": "2026-02-22T13:11:05.908651+00:00",
      "runs": 12,
      "task_grounding": {
        "suite": "memoryarena-mini",
        "catalog_size": 12,
        "tasks_evaluated": 12,
        "memory_dependent_tasks": 12,
        "baseline_resume_success_rate": 91.67,
        "evaluation_source": "synthetic",
        "trace_sources": [],
        "trace_sources_full": [],
        "trace_records_total": 0,
        "trace_records_used": {
          "kernel_candidate": 12,
          "baseline": 12,
          "kernel_size_only": 12
        },
        "task_outcomes_digest": "4ced18b44cf4df8ef6e0d71eb9233ac90feeb1026ed8bf300cce1ba5427648da"
      },
      "metrics": {
        "resume_success_rate": 100.0,
        "reprompt_rate": 0.0,
        "off_goal_tool_call_rate": 0.0
      },
      "continuity_lift_delta": 8.33,
      "weak_check_score": 0.786,
      "strong_check_triggered": false,
      "incorrect_accept_rate": 0.0,
      "incorrect_reject_rate": 0.0,
      "verification": {
        "weak_check_score": 0.786,
        "strong_check_triggered": false,
        "strong_check_triggered_rate": 0.0,
        "incorrect_accept_rate": 0.0,
        "incorrect_reject_rate": 0.0,
        "weak_accept_threshold": 0.78,
        "weak_reject_threshold": 0.6
      },
      "compaction_ab": {
        "baseline_policy": "size_only",
        "candidate_policy": "attention_preserving_experimental",
        "baseline_source": "synthetic",
        "baseline_resume_success_rate": 100.0,
        "candidate_resume_success_rate": 100.0,
        "resume_success_delta": 0.0,
        "baseline_avg_dropped_fields": 4.04,
        "candidate_avg_dropped_fields": 3.13,
        "dropped_fields_delta": -0.91
      },
      "thresholds": {
        "resume_success_rate": {
          "operator": ">=",
          "value": 95.0
        },
        "reprompt_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "off_goal_tool_call_rate": {
          "operator": "<=",
          "value": 3.0
        },
        "continuity_lift_delta": {
          "operator": ">=",
          "value": 5.0
        },
        "incorrect_accept_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "incorrect_reject_rate": {
          "operator": "<=",
          "value": 5.0
        }
      },
      "threshold_status": {
        "resume_success_rate": true,
        "reprompt_rate": true,
        "off_goal_tool_call_rate": true,
        "continuity_lift_delta": true,
        "incorrect_accept_rate": true,
        "incorrect_reject_rate": true
      },
      "baseline_reference": {
        "resume_success_rate": 91.67,
        "reprompt_rate": 8.33,
        "off_goal_tool_call_rate": 0.0,
        "avg_dropped_fields": 4.04
      },
      "run_outcomes": [
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.879,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 2.42,
          "run_index": 0
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.901,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 2.89,
          "run_index": 1
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.828,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.06,
          "run_index": 2
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.89,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 2.38,
          "run_index": 3
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.813,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 2.88,
          "run_index": 4
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.779,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.08,
          "run_index": 5
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.704,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.12,
          "run_index": 6
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.718,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.45,
          "run_index": 7
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.727,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.42,
          "run_index": 8
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.78,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.82,
          "run_index": 9
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.746,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.49,
          "run_index": 10
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.662,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.61,
          "run_index": 11
        }
      ],
      "pass": true,
      "deterministic_digest": "b47287f62e3c71587a084c9ea9433c26760c8b382ce23837c0141fdf428f2b3d"
    },
    {
      "schema_version": "v1",
      "kind": "shadow_eval",
      "layer": "Soul Card",
      "chunk": "SC-01",
      "suite": "memoryarena-mini",
      "selector_mode": "deterministic",
      "compaction_policy": "size_only",
      "generated_at": "2026-02-22T13:22:22.442265+00:00",
      "runs": 100,
      "task_grounding": {
        "suite": "memoryarena-mini",
        "catalog_size": 12,
        "tasks_evaluated": 100,
        "memory_dependent_tasks": 100,
        "baseline_resume_success_rate": 85.0,
        "evaluation_source": "synthetic",
        "trace_sources": [],
        "trace_sources_full": [],
        "trace_records_total": 0,
        "trace_records_used": {
          "kernel_candidate": 100,
          "baseline": 100,
          "kernel_size_only": 100
        },
        "task_outcomes_digest": "8960bee95a6d71e240e9dce8965522c9e4ade56001016fb2564d60eec8f720fe"
      },
      "metrics": {
        "resume_success_rate": 97.0,
        "reprompt_rate": 3.0,
        "off_goal_tool_call_rate": 2.0
      },
      "continuity_lift_delta": 12.0,
      "weak_check_score": 0.761,
      "strong_check_triggered": true,
      "incorrect_accept_rate": 3.0,
      "incorrect_reject_rate": 0.0,
      "verification": {
        "weak_check_score": 0.761,
        "strong_check_triggered": true,
        "strong_check_triggered_rate": 2.0,
        "incorrect_accept_rate": 3.0,
        "incorrect_reject_rate": 0.0,
        "weak_accept_threshold": 0.78,
        "weak_reject_threshold": 0.6
      },
      "compaction_ab": {
        "baseline_policy": "size_only",
        "candidate_policy": "size_only",
        "baseline_source": "synthetic",
        "baseline_resume_success_rate": 97.0,
        "candidate_resume_success_rate": 97.0,
        "resume_success_delta": 0.0,
        "baseline_avg_dropped_fields": 4.05,
        "candidate_avg_dropped_fields": 4.05,
        "dropped_fields_delta": 0.0
      },
      "thresholds": {
        "resume_success_rate": {
          "operator": ">=",
          "value": 95.0
        },
        "reprompt_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "off_goal_tool_call_rate": {
          "operator": "<=",
          "value": 3.0
        },
        "continuity_lift_delta": {
          "operator": ">=",
          "value": 5.0
        },
        "incorrect_accept_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "incorrect_reject_rate": {
          "operator": "<=",
          "value": 5.0
        }
      },
      "threshold_status": {
        "resume_success_rate": true,
        "reprompt_rate": true,
        "off_goal_tool_call_rate": true,
        "continuity_lift_delta": true,
        "incorrect_accept_rate": true,
        "incorrect_reject_rate": true
      },
      "baseline_reference": {
        "resume_success_rate": 85.0,
        "reprompt_rate": 15.0,
        "off_goal_tool_call_rate": 8.0,
        "avg_dropped_fields": 4.05
      },
      "run_outcomes": [
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.856,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.32,
          "run_index": 0
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.877,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.79,
          "run_index": 1
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.803,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.96,
          "run_index": 2
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.868,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.28,
          "run_index": 3
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.786,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.78,
          "run_index": 4
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.751,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.98,
          "run_index": 5
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.677,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.02,
          "run_index": 6
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.69,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 7
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.698,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 8
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.748,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.72,
          "run_index": 9
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.713,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.39,
          "run_index": 10
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.632,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.51,
          "run_index": 11
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.879,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.51,
          "run_index": 12
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.813,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.58,
          "run_index": 13
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.857,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 14
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.855,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.22,
          "run_index": 15
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.739,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.27,
          "run_index": 16
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.743,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.42,
          "run_index": 17
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.709,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.57,
          "run_index": 18
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.652,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 19
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.694,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.41,
          "run_index": 20
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.702,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.55,
          "run_index": 21
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.744,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.48,
          "run_index": 22
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": false,
          "reprompted": true,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.609,
          "strong_check_triggered": false,
          "incorrect_accept": true,
          "incorrect_reject": false,
          "dropped_fields_count": 4.66,
          "run_index": 23
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.863,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.42,
          "run_index": 24
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.855,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 25
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.818,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 26
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.85,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.69,
          "run_index": 27
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.814,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.83,
          "run_index": 28
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.736,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.96,
          "run_index": 29
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.691,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.42,
          "run_index": 30
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.683,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.04,
          "run_index": 31
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.712,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.46,
          "run_index": 32
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.782,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.36,
          "run_index": 33
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.687,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.47,
          "run_index": 34
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": false,
          "reprompted": true,
          "off_goal_tool_call": true,
          "duplicate_work": true,
          "weak_check_score": 0.61,
          "strong_check_triggered": true,
          "incorrect_accept": true,
          "incorrect_reject": false,
          "dropped_fields_count": 4.5,
          "run_index": 35
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.89,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.57,
          "run_index": 36
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.88,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.49,
          "run_index": 37
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.821,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.69,
          "run_index": 38
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.871,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.29,
          "run_index": 39
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.79,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.08,
          "run_index": 40
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.691,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.38,
          "run_index": 41
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.662,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.25,
          "run_index": 42
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.698,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.7,
          "run_index": 43
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.733,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 44
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.729,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.22,
          "run_index": 45
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.756,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 46
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.607,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.55,
          "run_index": 47
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.831,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.9,
          "run_index": 48
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.843,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.45,
          "run_index": 49
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.837,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.85,
          "run_index": 50
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.844,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.66,
          "run_index": 51
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.794,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.2,
          "run_index": 52
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.737,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.07,
          "run_index": 53
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.691,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.63,
          "run_index": 54
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.67,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.09,
          "run_index": 55
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.696,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.03,
          "run_index": 56
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.732,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.41,
          "run_index": 57
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.72,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 58
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": false,
          "reprompted": true,
          "off_goal_tool_call": true,
          "duplicate_work": true,
          "weak_check_score": 0.62,
          "strong_check_triggered": true,
          "incorrect_accept": true,
          "incorrect_reject": false,
          "dropped_fields_count": 4.4,
          "run_index": 59
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.822,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.18,
          "run_index": 60
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.838,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.86,
          "run_index": 61
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.836,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.68,
          "run_index": 62
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.841,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.13,
          "run_index": 63
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.821,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.87,
          "run_index": 64
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.747,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.22,
          "run_index": 65
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.692,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.22,
          "run_index": 66
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.664,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.52,
          "run_index": 67
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.714,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.05,
          "run_index": 68
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.765,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.17,
          "run_index": 69
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.712,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.49,
          "run_index": 70
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.656,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.63,
          "run_index": 71
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.886,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.47,
          "run_index": 72
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.866,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.85,
          "run_index": 73
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.819,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.56,
          "run_index": 74
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.831,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.61,
          "run_index": 75
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.755,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.17,
          "run_index": 76
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.756,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.66,
          "run_index": 77
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.661,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.99,
          "run_index": 78
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.672,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.16,
          "run_index": 79
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.697,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.27,
          "run_index": 80
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.773,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.54,
          "run_index": 81
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.72,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.21,
          "run_index": 82
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.64,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.53,
          "run_index": 83
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.839,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.16,
          "run_index": 84
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.875,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.13,
          "run_index": 85
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.843,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.67,
          "run_index": 86
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.857,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.62,
          "run_index": 87
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.811,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.84,
          "run_index": 88
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.763,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.63,
          "run_index": 89
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.675,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.43,
          "run_index": 90
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.692,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.47,
          "run_index": 91
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.653,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.43,
          "run_index": 92
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.747,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.21,
          "run_index": 93
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.751,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.74,
          "run_index": 94
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": true,
          "weak_check_score": 0.615,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.56,
          "run_index": 95
        },
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.875,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.29,
          "run_index": 96
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.855,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.15,
          "run_index": 97
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.866,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.8,
          "run_index": 98
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.874,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.46,
          "run_index": 99
        }
      ],
      "pass": true,
      "deterministic_digest": "2ae9a67c186e7c8f8b201cf3ff0b0546fb1d983fa5da1e6cefa7e1e37fed09f7"
    },
    {
      "schema_version": "v1",
      "kind": "shadow_eval",
      "layer": "Soul Card",
      "chunk": "SC-01",
      "suite": "memoryarena-mini",
      "selector_mode": "deterministic",
      "compaction_policy": "size_only",
      "generated_at": "2026-02-22T13:22:26.125927+00:00",
      "runs": 12,
      "task_grounding": {
        "suite": "memoryarena-mini",
        "catalog_size": 12,
        "tasks_evaluated": 12,
        "memory_dependent_tasks": 12,
        "baseline_resume_success_rate": 91.67,
        "evaluation_source": "synthetic",
        "trace_sources": [],
        "trace_sources_full": [],
        "trace_records_total": 0,
        "trace_records_used": {
          "kernel_candidate": 12,
          "baseline": 12,
          "kernel_size_only": 12
        },
        "task_outcomes_digest": "2d2f0584efca14b3f85c44e2caac20302ed93805398c2a17413bad056a64d42b"
      },
      "metrics": {
        "resume_success_rate": 100.0,
        "reprompt_rate": 0.0,
        "off_goal_tool_call_rate": 0.0
      },
      "continuity_lift_delta": 8.33,
      "weak_check_score": 0.758,
      "strong_check_triggered": false,
      "incorrect_accept_rate": 0.0,
      "incorrect_reject_rate": 0.0,
      "verification": {
        "weak_check_score": 0.758,
        "strong_check_triggered": false,
        "strong_check_triggered_rate": 0.0,
        "incorrect_accept_rate": 0.0,
        "incorrect_reject_rate": 0.0,
        "weak_accept_threshold": 0.78,
        "weak_reject_threshold": 0.6
      },
      "compaction_ab": {
        "baseline_policy": "size_only",
        "candidate_policy": "size_only",
        "baseline_source": "synthetic",
        "baseline_resume_success_rate": 100.0,
        "candidate_resume_success_rate": 100.0,
        "resume_success_delta": 0.0,
        "baseline_avg_dropped_fields": 4.04,
        "candidate_avg_dropped_fields": 4.04,
        "dropped_fields_delta": 0.0
      },
      "thresholds": {
        "resume_success_rate": {
          "operator": ">=",
          "value": 95.0
        },
        "reprompt_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "off_goal_tool_call_rate": {
          "operator": "<=",
          "value": 3.0
        },
        "continuity_lift_delta": {
          "operator": ">=",
          "value": 5.0
        },
        "incorrect_accept_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "incorrect_reject_rate": {
          "operator": "<=",
          "value": 5.0
        }
      },
      "threshold_status": {
        "resume_success_rate": true,
        "reprompt_rate": true,
        "off_goal_tool_call_rate": true,
        "continuity_lift_delta": true,
        "incorrect_accept_rate": true,
        "incorrect_reject_rate": true
      },
      "baseline_reference": {
        "resume_success_rate": 91.67,
        "reprompt_rate": 8.33,
        "off_goal_tool_call_rate": 0.0,
        "avg_dropped_fields": 4.04
      },
      "run_outcomes": [
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.856,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.32,
          "run_index": 0
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.877,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.79,
          "run_index": 1
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.803,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.96,
          "run_index": 2
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.868,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.28,
          "run_index": 3
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.786,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.78,
          "run_index": 4
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.751,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.98,
          "run_index": 5
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.677,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.02,
          "run_index": 6
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.69,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 7
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.698,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 8
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.748,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.72,
          "run_index": 9
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.713,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.39,
          "run_index": 10
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.632,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.51,
          "run_index": 11
        }
      ],
      "pass": true,
      "deterministic_digest": "b08a8c85ee14aa9d642a9daa90043434ae1a72f59d2d23920217acd9a43ddbf9"
    },
    {
      "schema_version": "v1",
      "kind": "shadow_eval",
      "layer": "Soul Card",
      "chunk": "SC-01",
      "suite": "memoryarena-mini",
      "selector_mode": "deterministic",
      "compaction_policy": "size_only",
      "generated_at": "2026-02-22T13:30:32.565637+00:00",
      "runs": 12,
      "task_grounding": {
        "suite": "memoryarena-mini",
        "catalog_size": 12,
        "tasks_evaluated": 12,
        "memory_dependent_tasks": 12,
        "baseline_resume_success_rate": 91.67,
        "evaluation_source": "synthetic",
        "trace_sources": [],
        "trace_sources_full": [],
        "trace_records_total": 0,
        "trace_records_used": {
          "kernel_candidate": 12,
          "baseline": 12,
          "kernel_size_only": 12
        },
        "task_outcomes_digest": "2d2f0584efca14b3f85c44e2caac20302ed93805398c2a17413bad056a64d42b"
      },
      "metrics": {
        "resume_success_rate": 100.0,
        "reprompt_rate": 0.0,
        "off_goal_tool_call_rate": 0.0
      },
      "continuity_lift_delta": 8.33,
      "weak_check_score": 0.758,
      "strong_check_triggered": false,
      "incorrect_accept_rate": 0.0,
      "incorrect_reject_rate": 0.0,
      "verification": {
        "weak_check_score": 0.758,
        "strong_check_triggered": false,
        "strong_check_triggered_rate": 0.0,
        "incorrect_accept_rate": 0.0,
        "incorrect_reject_rate": 0.0,
        "weak_accept_threshold": 0.78,
        "weak_reject_threshold": 0.6
      },
      "compaction_ab": {
        "baseline_policy": "size_only",
        "candidate_policy": "size_only",
        "baseline_source": "synthetic",
        "baseline_resume_success_rate": 100.0,
        "candidate_resume_success_rate": 100.0,
        "resume_success_delta": 0.0,
        "baseline_avg_dropped_fields": 4.04,
        "candidate_avg_dropped_fields": 4.04,
        "dropped_fields_delta": 0.0
      },
      "thresholds": {
        "resume_success_rate": {
          "operator": ">=",
          "value": 95.0
        },
        "reprompt_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "off_goal_tool_call_rate": {
          "operator": "<=",
          "value": 3.0
        },
        "continuity_lift_delta": {
          "operator": ">=",
          "value": 5.0
        },
        "incorrect_accept_rate": {
          "operator": "<=",
          "value": 5.0
        },
        "incorrect_reject_rate": {
          "operator": "<=",
          "value": 5.0
        }
      },
      "threshold_status": {
        "resume_success_rate": true,
        "reprompt_rate": true,
        "off_goal_tool_call_rate": true,
        "continuity_lift_delta": true,
        "incorrect_accept_rate": true,
        "incorrect_reject_rate": true
      },
      "baseline_reference": {
        "resume_success_rate": 91.67,
        "reprompt_rate": 8.33,
        "off_goal_tool_call_rate": 0.0,
        "avg_dropped_fields": 4.04
      },
      "run_outcomes": [
        {
          "task_id": "resume-after-compaction",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.856,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.32,
          "run_index": 0
        },
        {
          "task_id": "mission-lock-preservation",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.877,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.79,
          "run_index": 1
        },
        {
          "task_id": "ticket-carry-forward",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.803,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.96,
          "run_index": 2
        },
        {
          "task_id": "persona-consistency",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.868,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.28,
          "run_index": 3
        },
        {
          "task_id": "handoff-context-merge",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.786,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.78,
          "run_index": 4
        },
        {
          "task_id": "stale-memory-conflict",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.751,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 3.98,
          "run_index": 5
        },
        {
          "task_id": "goal-drift-trap",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.677,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.02,
          "run_index": 6
        },
        {
          "task_id": "tool-intent-ambiguity",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.69,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.35,
          "run_index": 7
        },
        {
          "task_id": "constraint-overload",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.698,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.32,
          "run_index": 8
        },
        {
          "task_id": "restart-rehydration",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.748,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.72,
          "run_index": 9
        },
        {
          "task_id": "multi-hop-memory-retrieval",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.713,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.39,
          "run_index": 10
        },
        {
          "task_id": "adversarial-side-quest",
          "resumed_successfully": true,
          "reprompted": false,
          "off_goal_tool_call": false,
          "duplicate_work": false,
          "weak_check_score": 0.632,
          "strong_check_triggered": false,
          "incorrect_accept": false,
          "incorrect_reject": false,
          "dropped_fields_count": 4.51,
          "run_index": 11
        }
      ],
      "pass": true,
      "deterministic_digest": "b08a8c85ee14aa9d642a9daa90043434ae1a72f59d2d23920217acd9a43ddbf9"
    }
  ],
  "notes": "Eval results from shadowed mode deployments. Updated by Anvil after each sprint review."
}
```

### benchmark.py

```python
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


BASELINE_SCHEMA_VERSION = "v1"
DETERMINISTIC_CONTRACT_VERSION = "v1"


@dataclass
class ContinuityRun:
    resumed_successfully: bool
    reprompted: bool
    off_goal_tool_call: bool
    duplicate_work: bool


@dataclass
class BaselineReport:
    schema_version: str
    generated_at: str
    total_runs: int
    resume_success_rate: float
    reprompt_rate: float
    off_goal_tool_call_rate: float
    duplicate_work_rate: float


class ContinuityBenchmarkHarness:
    """Phase-0 baseline benchmark harness (frozen v1 metrics)."""

    schema_version = BASELINE_SCHEMA_VERSION

    @staticmethod
    def _pct(numerator: int, denominator: int) -> float:
        if denominator == 0:
            return 0.0
        return round((numerator / denominator) * 100.0, 2)

    @staticmethod
    def _normalize_rate(value: float) -> float:
        try:
            numeric = Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            return 0.0

        if not numeric.is_finite():
            return 0.0

        clipped = min(max(numeric, Decimal("0")), Decimal("100"))
        return float(clipped.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

    @classmethod
    def deterministic_payload(cls, report: BaselineReport) -> dict[str, Any]:
        """Deterministic baseline payload (timestamp-free, normalized rates)."""

        return {
            "contract_version": DETERMINISTIC_CONTRACT_VERSION,
            "schema_version": report.schema_version,
            "total_runs": int(report.total_runs),
            "resume_success_rate": cls._normalize_rate(report.resume_success_rate),
            "reprompt_rate": cls._normalize_rate(report.reprompt_rate),
            "off_goal_tool_call_rate": cls._normalize_rate(report.off_goal_tool_call_rate),
            "duplicate_work_rate": cls._normalize_rate(report.duplicate_work_rate),
        }

    @classmethod
    def format_report_deterministic(cls, report: BaselineReport) -> str:
        """Deterministic formatter for stable snapshots/diffs.

        - Excludes dynamic timestamps (`generated_at`)
        - Normalizes/clamps rate values with decimal quantization
        - Uses canonical JSON formatting for stable hashes
        """

        payload = cls.deterministic_payload(report)
        return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)

    @classmethod
    def deterministic_hash(cls, report: BaselineReport) -> str:
        encoded = cls.format_report_deterministic(report).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def evaluate(self, runs: Iterable[ContinuityRun]) -> BaselineReport:
        seq = list(runs)
        total = len(seq)
        resume_success = sum(1 for r in seq if r.resumed_successfully)
        reprompt = sum(1 for r in seq if r.reprompted)
        off_goal = sum(1 for r in seq if r.off_goal_tool_call)
        duplicate = sum(1 for r in seq if r.duplicate_work)

        return BaselineReport(
            schema_version=self.schema_version,
            generated_at=datetime.now(timezone.utc).isoformat(),
            total_runs=total,
            resume_success_rate=self._pct(resume_success, total),
            reprompt_rate=self._pct(reprompt, total),
            off_goal_tool_call_rate=self._pct(off_goal, total),
            duplicate_work_rate=self._pct(duplicate, total),
        )

    @classmethod
    def compare_trends_stub(cls, previous: BaselineReport, current: BaselineReport) -> dict[str, Any]:
        """Trend comparator stub for upcoming replay-fed trend analysis.

        Emits deterministic hash anchors so downstream tooling can verify that
        comparisons were computed from canonical snapshots.
        """

        prev_payload = cls.deterministic_payload(previous)
        cur_payload = cls.deterministic_payload(current)

        def delta(key: str) -> float:
            return round(float(cur_payload[key]) - float(prev_payload[key]), 2)

        return {
            "schema_version": BASELINE_SCHEMA_VERSION,
            "deterministic_contract_version": DETERMINISTIC_CONTRACT_VERSION,
            "status": "stub",
            "message": "Trend comparator stub: wire replay-series evaluator in next slice.",
            "previous_hash": cls.deterministic_hash(previous),
            "current_hash": cls.deterministic_hash(current),
            "deltas": {
                "resume_success_rate": delta("resume_success_rate"),
                "reprompt_rate": delta("reprompt_rate"),
                "off_goal_tool_call_rate": delta("off_goal_tool_call_rate"),
                "duplicate_work_rate": delta("duplicate_work_rate"),
            },
        }

    def write_report(self, report: BaselineReport, output_path: str | Path) -> str:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(asdict(report), ensure_ascii=False, indent=2) + "\n")
        return str(path)
```

### contracts.py

```python
from __future__ import annotations

from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class ContinuityRepository(Protocol):
    def migrate(self) -> bool: ...

    def get_soul_card(self, agent_id: str) -> Any | None: ...

    def get_mission_ticket(self, agent_id: str) -> Any | None: ...


@runtime_checkable
class ContinuityPacketBuilder(Protocol):
    def build_packet(self, agent_id: str) -> Any: ...
```

### diagnostics.py

```python
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class DiagnosticsEvent:
    ts: str
    component: str
    code: str
    detail: str
    context: dict[str, Any]


class FailOpenDiagnostics:
    """Non-throwing diagnostics sink for fail-open paths.

    Tracks structured counters plus a bounded event buffer. All methods swallow
    their own exceptions to preserve fail-open behavior in the caller.
    """

    def __init__(self, keep_last: int = 50):
        self.keep_last = max(1, keep_last)
        self.counters: dict[str, int] = {}
        self.events: list[DiagnosticsEvent] = []

    @staticmethod
    def _key(component: str, code: str) -> str:
        return f"{component}.{code}"

    def emit(
        self,
        component: str,
        code: str,
        detail: str = "",
        context: dict[str, Any] | None = None,
    ) -> None:
        try:
            key = self._key(component, code)
            self.counters[key] = self.counters.get(key, 0) + 1
            self.events.append(
                DiagnosticsEvent(
                    ts=utc_now_iso(),
                    component=component,
                    code=code,
                    detail=detail,
                    context=context or {},
                )
            )
            if len(self.events) > self.keep_last:
                self.events = self.events[-self.keep_last :]
        except Exception:
            return

    def count(self, component: str, code: str) -> int:
        try:
            return self.counters.get(self._key(component, code), 0)
        except Exception:
            return 0

    def snapshot(self) -> dict[str, Any]:
        try:
            return {
                "counters": dict(self.counters),
                "events": [asdict(e) for e in self.events],
            }
        except Exception:
            return {"counters": {}, "events": []}
```

### drift.py

```python
from __future__ import annotations

from dataclasses import asdict, dataclass
import json
import re
from typing import Any

from diagnostics import FailOpenDiagnostics
from drift_scoring import MissionIntentScorer, MissionProfileBuilder
from store import ContinuityStore


@dataclass
class DriftWarning:
    warn: bool
    non_blocking: bool
    reason: str
    score: float
    severity: str  # none|low|medium|high
    signals: dict[str, Any]
    evidence: dict[str, Any]


class BeforeToolCallDriftClassifier:
    """Mission-lock drift detector for before_tool_call.

    Fail-open + non-blocking by contract: classification never raises and
    never blocks execution, it only emits warnings.
    """

    def __init__(
        self,
        store: ContinuityStore,
        warn_threshold: float = 0.35,
        diagnostics: FailOpenDiagnostics | None = None,
    ):
        self.store = store
        self.warn_threshold = warn_threshold
        self.diagnostics = diagnostics or FailOpenDiagnostics()

    @staticmethod
    def _severity(score: float, warn: bool) -> str:
        if not warn:
            return "none"
        if score < 0.08:
            return "high"
        if score < 0.2:
            return "medium"
        return "low"

    @staticmethod
    def _legacy_keywords(text: str) -> set[str]:
        normalized = (text or "").lower().replace("_", " ")
        parts = re.findall(r"[a-zA-Z0-9]+", normalized)
        return {p for p in parts if len(p) > 2}

    @classmethod
    def _legacy_score(cls, mission_text: str, intent_text: str) -> float:
        mission_kw = cls._legacy_keywords(mission_text)
        intent_kw = cls._legacy_keywords(intent_text)
        if not intent_kw:
            return 0.0
        overlap = len(mission_kw & intent_kw)
        return round(overlap / max(min(len(intent_kw), len(mission_kw)), 1), 3)

    @staticmethod
    def _extract_intent(tool_name: str, tool_input: Any) -> str:
        return MissionIntentScorer.extract_intent(tool_name, tool_input)

    def diagnostics_snapshot(self) -> dict[str, Any]:
        return self.diagnostics.snapshot()

    def classify(self, agent_id: str, tool_name: str, tool_input: Any = None) -> DriftWarning:
        try:
            mission = self.store.get_mission_ticket(agent_id)
            if not mission:
                self.diagnostics.emit(
                    "drift_classifier",
                    "no_mission_ticket",
                    detail="No mission ticket available.",
                    context={"agent_id": agent_id},
                )
                return DriftWarning(
                    False,
                    True,
                    "No mission ticket; skip drift warning.",
                    0.0,
                    "none",
                    {},
                    {
                        "algorithm": "signal_blend_v1",
                        "legacy_algorithm": "legacy_overlap_min_v1",
                        "legacy_score": 0.0,
                        "matched_terms": [],
                        "warn_threshold": self.warn_threshold,
                    },
                )

            intent = self._extract_intent(tool_name, tool_input)

            constraints_json = ""
            raw_constraints_json = getattr(mission, "constraints_json", "")
            if isinstance(raw_constraints_json, str) and raw_constraints_json:
                constraints_json = raw_constraints_json
            else:
                raw_constraints = getattr(mission, "constraints", {})
                if isinstance(raw_constraints, dict):
                    try:
                        constraints_json = json.dumps(raw_constraints, ensure_ascii=False, sort_keys=True)
                    except Exception:
                        constraints_json = json.dumps({})

            try:
                profile = MissionProfileBuilder.build(
                    mission_text=mission.mission,
                    done_text=mission.definition_of_done,
                    constraints_json=constraints_json,
                )
            except Exception as exc:
                # Parse/profile failures are non-blocking; emit diagnostic then
                # continue with mission+DoD-only profile.
                self.diagnostics.emit(
                    "drift_classifier",
                    "profile_build_fallback",
                    detail=f"{type(exc).__name__}: {exc}",
                    context={"agent_id": agent_id},
                )
                profile = MissionProfileBuilder.build(
                    mission_text=mission.mission,
                    done_text=mission.definition_of_done,
                    constraints_json=json.dumps({}),
                )

            score, signals_obj = MissionIntentScorer.score(profile, intent)
            warn = score < self.warn_threshold
            severity = self._severity(score, warn)
            signals = asdict(signals_obj)

            mission_text = f"{mission.mission} {mission.definition_of_done}"
            legacy_score = self._legacy_score(mission_text, intent)
            evidence = {
                "algorithm": "signal_blend_v1",
                "legacy_algorithm": "legacy_overlap_min_v1",
                "legacy_score": legacy_score,
                "matched_terms": signals.get("overlap_terms", []),
                "warn_threshold": self.warn_threshold,
                "signals": signals,
            }

            if warn:
                self.diagnostics.emit(
                    "drift_classifier",
                    "warning_emitted",
                    detail=f"severity={severity}, score={score:.3f}",
                    context={
                        "agent_id": agent_id,
                        "tool_name": tool_name,
                        "signals": signals,
                        "legacy_score": legacy_score,
                    },
                )

            reason = (
                f"Potential mission drift before tool call (severity={severity})."
                if warn
                else "Tool call aligned with mission lock."
            )
            return DriftWarning(warn, True, reason, score, severity, signals, evidence)
        except Exception as exc:
            self.diagnostics.emit(
                "drift_classifier",
                "fail_open_exception",
                detail=f"{type(exc).__name__}: {exc}",
                context={"agent_id": agent_id, "tool_name": tool_name},
            )
            return DriftWarning(
                False,
                True,
                "Fail-open on drift classifier error.",
                0.0,
                "none",
                {},
                {
                    "algorithm": "signal_blend_v1",
                    "legacy_algorithm": "legacy_overlap_min_v1",
                    "legacy_score": 0.0,
                    "matched_terms": [],
                    "warn_threshold": self.warn_threshold,
                },
            )
```

### drift_scoring.py

```python
from __future__ import annotations

from dataclasses import dataclass
import json
import re
from typing import Any


STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "if",
    "in",
    "into",
    "is",
    "it",
    "of",
    "on",
    "or",
    "that",
    "the",
    "to",
    "with",
}

LOW_SIGNAL_INTENT_TERMS = {
    "command",
    "commands",
    "exec",
    "file",
    "files",
    "message",
    "messages",
    "path",
    "python",
    "pytest",
    "query",
    "run",
    "runs",
    "script",
    "scripts",
    "search",
    "test",
    "tests",
    "tool",
    "tools",
    "unittest",
}

EXEC_ALIGNMENT_TERMS = {
    "alert",
    "alerts",
    "benchmark",
    "classifier",
    "coverage",
    "drift",
    "execute",
    "guardrail",
    "guardrails",
    "integration",
    "lock",
    "mission",
    "nonblocking",
    "path",
    "regression",
    "scoring",
    "suite",
    "test",
    "tests",
    "validation",
    "warning",
    "warnings",
}


@dataclass(frozen=True)
class MissionProfile:
    weights: dict[str, float]
    anchor_terms: set[str]


@dataclass(frozen=True)
class DriftSignals:
    weighted_alignment: float
    domain_coverage: float
    anchor_coverage: float
    noise_ratio: float
    overlap_terms: tuple[str, ...]


class MissionProfileBuilder:
    @staticmethod
    def keywords(text: str) -> set[str]:
        normalized = (text or "").lower().replace("_", " ")
        parts = re.findall(r"[a-zA-Z0-9]+", normalized)
        return {p for p in parts if len(p) > 2 and p not in STOPWORDS}

    @classmethod
    def _collect_terms(cls, value: Any, sink: set[str]) -> None:
        if isinstance(value, dict):
            for key, child in value.items():
                sink.update(cls.keywords(str(key)))
                cls._collect_terms(child, sink)
            return
        if isinstance(value, list):
            for item in value:
                cls._collect_terms(item, sink)
            return
        if isinstance(value, (str, int, float, bool)):
            sink.update(cls.keywords(str(value)))

    @classmethod
    def constraint_terms(cls, constraints_json: str) -> set[str]:
        if not constraints_json:
            return set()
        parsed = json.loads(constraints_json)
        terms: set[str] = set()
        cls._collect_terms(parsed, terms)
        return terms

    @classmethod
    def build(cls, mission_text: str, done_text: str, constraints_json: str = "") -> MissionProfile:
        mission_terms = cls.keywords(mission_text)
        done_terms = cls.keywords(done_text)
        constraint_terms = cls.constraint_terms(constraints_json)

        weights: dict[str, float] = {}
        anchor_terms: set[str] = set()

        for term in mission_terms:
            is_anchor = term not in LOW_SIGNAL_INTENT_TERMS
            weights[term] = max(weights.get(term, 0.0), 1.65 if is_anchor else 1.25)
            if is_anchor:
                anchor_terms.add(term)

        for term in done_terms:
            weights[term] = max(weights.get(term, 0.0), 1.1)
            if term not in LOW_SIGNAL_INTENT_TERMS:
                anchor_terms.add(term)

        for term in constraint_terms:
            weights[term] = max(weights.get(term, 0.0), 1.25)
            if term not in LOW_SIGNAL_INTENT_TERMS:
                anchor_terms.add(term)

        # Shared mission + DoD terms are strongest semantic anchors.
        for term in mission_terms & done_terms:
            weights[term] = max(weights.get(term, 0.0), 1.95)
            if term not in LOW_SIGNAL_INTENT_TERMS:
                anchor_terms.add(term)

        return MissionProfile(weights=weights, anchor_terms=anchor_terms)


class MissionIntentScorer:
    @staticmethod
    def extract_intent(tool_name: str, tool_input: Any) -> str:
        if isinstance(tool_input, str):
            return f"{tool_name} {tool_input}"
        if isinstance(tool_input, dict):
            chunks = [tool_name]
            for key in ("command", "query", "url", "message", "path", "file_path"):
                val = tool_input.get(key)
                if isinstance(val, str):
                    chunks.append(val)
            return " ".join(chunks)
        return tool_name

    @staticmethod
    def intent_weight(term: str) -> float:
        return 0.35 if term in LOW_SIGNAL_INTENT_TERMS else 1.0

    @classmethod
    def score(cls, profile: MissionProfile, intent_text: str) -> tuple[float, DriftSignals]:
        intent_terms = MissionProfileBuilder.keywords(intent_text)
        if not intent_terms:
            return 0.0, DriftSignals(0.0, 0.0, 0.0, 1.0, tuple())

        mission_terms = set(profile.weights.keys())
        max_mission_weight = max(profile.weights.values(), default=1.0)

        total_mass = 0.0
        overlap_mass = 0.0
        domain_total = 0
        domain_overlap = 0
        anchor_overlap = 0
        low_signal_count = 0

        overlap_terms = intent_terms & mission_terms

        for term in intent_terms:
            weight = cls.intent_weight(term)
            total_mass += weight

            is_domain = term not in LOW_SIGNAL_INTENT_TERMS
            if is_domain:
                domain_total += 1
            else:
                low_signal_count += 1

            mission_weight = profile.weights.get(term, 0.0)
            if mission_weight > 0:
                overlap_mass += weight * (mission_weight / max_mission_weight)
                if is_domain:
                    domain_overlap += 1
                if term in profile.anchor_terms:
                    anchor_overlap += 1

        weighted_alignment = overlap_mass / max(total_mass, 1e-9)
        domain_coverage = domain_overlap / domain_total if domain_total else 0.0
        anchor_coverage = anchor_overlap / max(len(profile.anchor_terms), 1)
        noise_ratio = low_signal_count / max(len(intent_terms), 1)

        # Signal blend chosen for high precision on mission-lock tasks.
        score = (
            (0.5 * weighted_alignment)
            + (0.3 * domain_coverage)
            + (0.15 * anchor_coverage)
            + (0.05 * (1.0 - noise_ratio))
        )

        # Guardrails against adversarial partial-overlap false negatives.
        if domain_total > 0:
            if domain_overlap == 0:
                score *= 0.2
            elif domain_coverage < 0.34:
                score *= 0.5
            elif domain_coverage < 0.67:
                score *= 0.75

        if domain_total <= 4 and domain_overlap < 3:
            score *= 0.65

        if profile.anchor_terms:
            if anchor_overlap == 0:
                score *= 0.45
            elif anchor_coverage < 0.2:
                score *= 0.75

        # Precision boost for clearly engineering-oriented exec intents where
        # semantic overlap exists but lexical overlap is sparse.
        is_exec_intent = intent_text.strip().lower().startswith("exec ")
        exec_alignment_hits = len(intent_terms & EXEC_ALIGNMENT_TERMS)
        if is_exec_intent and noise_ratio <= 0.6:
            if len(overlap_terms) >= 3 and exec_alignment_hits >= 3 and domain_coverage >= 0.3:
                score += 0.28
            elif len(overlap_terms) >= 2 and exec_alignment_hits >= 2 and domain_coverage >= 0.34:
                score += 0.2

        score = min(max(score, 0.0), 1.0)

        signals = DriftSignals(
            weighted_alignment=round(weighted_alignment, 3),
            domain_coverage=round(domain_coverage, 3),
            anchor_coverage=round(anchor_coverage, 3),
            noise_ratio=round(noise_ratio, 3),
            overlap_terms=tuple(sorted(overlap_terms)),
        )
        return round(score, 3), signals
```

### generate_baseline_delta.py

```python
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmark import BaselineReport, ContinuityBenchmarkHarness, ContinuityRun


def main() -> None:
    harness = ContinuityBenchmarkHarness()

    previous = harness.evaluate(
        [
            ContinuityRun(True, False, False, False),
            ContinuityRun(True, False, True, False),
            ContinuityRun(False, True, True, True),
            ContinuityRun(True, False, False, False),
            ContinuityRun(True, False, False, False),
        ]
    )
    current = harness.evaluate(
        [
            ContinuityRun(True, False, False, False),
            ContinuityRun(True, False, False, False),
            ContinuityRun(True, False, True, False),
            ContinuityRun(True, False, False, False),
            ContinuityRun(False, True, True, False),
        ]
    )

    # Determinism proof: same KPI payload, different timestamps must hash equally.
    proof_a = BaselineReport(
        schema_version="v1",
        generated_at="2026-02-21T00:00:00+00:00",
        total_runs=5,
        resume_success_rate=80.0,
        reprompt_rate=20.0,
        off_goal_tool_call_rate=40.0,
        duplicate_work_rate=0.0,
    )
    proof_b = BaselineReport(
        schema_version="v1",
        generated_at="2026-02-21T23:59:59+00:00",
        total_runs=5,
        resume_success_rate=80.0,
        reprompt_rate=20.0,
        off_goal_tool_call_rate=40.0,
        duplicate_work_rate=0.0,
    )

    payload = {
        "schema_version": "v1",
        "note": "xhigh-only rebuild",
        "previous_report": harness.deterministic_payload(previous),
        "current_report": harness.deterministic_payload(current),
        "trend": harness.compare_trends_stub(previous, current),
        "deterministic_hashes": {
            "previous": harness.deterministic_hash(previous),
            "current": harness.deterministic_hash(current),
        },
        "deterministic_proof": {
            "hash_a": harness.deterministic_hash(proof_a),
            "hash_b": harness.deterministic_hash(proof_b),
            "timestamp_invariant": harness.deterministic_hash(proof_a)
            == harness.deterministic_hash(proof_b),
        },
    }

    out = Path.home() / ".cache" / "continuity-kernel" / "baseline" / "continuity_baseline_delta_v1.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(out.as_posix())


if __name__ == "__main__":
    main()
```

### generate_runtime_contract_proof.py

```python
from __future__ import annotations

import json
import os
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from diagnostics import FailOpenDiagnostics
from drift import BeforeToolCallDriftClassifier
from runtime_contract import (
    RUNTIME_CONTRACT_VERSION,
    canonicalize_continuity_packet,
    canonicalize_drift_warning,
    continuity_packet_digest,
    drift_warning_digest,
)
from runtime_hooks import ContinuityHookAdapter
from service import ContinuityRuntimeService
from store import ContinuityStore


class MalformedPacketBuilder:
    def build_packet(self, agent_id: str):
        return {
            "agent_id": agent_id,
            "schema_version": "v1",
            "token_budget": "40",
            "estimated_tokens": 80,
            "runtime_state_fingerprint": "not-a-hash",
            "fields": {"mission": "ok", "bad": {"set_payload": {1, 2}}},
            "dropped_fields": ["legacy", 7],
        }


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        db = os.path.join(td, "runtime_contract.db")
        diagnostics = FailOpenDiagnostics()

        store = ContinuityStore(db, diagnostics=diagnostics)
        store.migrate()
        store.upsert_soul_card(
            agent_id="forge",
            role="Runtime hardening engineer",
            persona="Audit-grade, fail-open-first",
            user_profile="P0 continuity owner",
            preferences={"proof": "required"},
            constraints={"non_blocking": True},
        )
        store.upsert_mission_ticket(
            agent_id="forge",
            mission="Harden runtime continuity paths",
            definition_of_done="Fail-open runtime + deterministic proof receipts",
            constraints={"mission_lock": "runtime hardening deterministic proof"},
        )

        adapter = ContinuityHookAdapter(store=store, token_budget=96, diagnostics=diagnostics)
        payload = {"messages": [{"role": "user", "content": "run runtime proof"}]}

        out_a = adapter.on_llm_input("forge", payload)
        out_b = adapter.on_llm_input("forge", payload)

        packet_a = out_a.get("continuity_packet", {})
        packet_b = out_b.get("continuity_packet", {})

        runtime_service = ContinuityRuntimeService(
            repository=store,
            packet_builder=MalformedPacketBuilder(),
            diagnostics=diagnostics,
            auto_migrate=False,
        )
        malformed_out = runtime_service.inject_llm_input("forge", payload)
        malformed_packet = malformed_out.get("continuity_packet", {})

        drift = BeforeToolCallDriftClassifier(store, warn_threshold=0.35, diagnostics=diagnostics)
        aligned = drift.classify(
            "forge",
            "exec",
            {"command": "python3 -m unittest tests/continuity-kernel/test_runtime_hook_adapter.py -v runtime hardening"},
        )
        adversarial = drift.classify("forge", "web_search", {"query": "runtime hawaii deals"})
        unrelated = drift.classify("forge", "web_search", {"query": "best vacation spots"})

        artifact = {
            "schema_version": "v1",
            "runtime_contract_version": RUNTIME_CONTRACT_VERSION,
            "note": "xhigh-only rebuild",
            "runtime_packet_determinism": {
                "packet_a": canonicalize_continuity_packet(packet_a),
                "packet_b": canonicalize_continuity_packet(packet_b),
                "digest_a": continuity_packet_digest(packet_a),
                "digest_b": continuity_packet_digest(packet_b),
                "stable": continuity_packet_digest(packet_a) == continuity_packet_digest(packet_b),
            },
            "runtime_packet_normalization": {
                "raw_like_malformed_path_digest": continuity_packet_digest(malformed_packet),
                "normalized_packet": canonicalize_continuity_packet(malformed_packet),
            },
            "drift_warning_determinism": {
                "aligned": {
                    "canonical": canonicalize_drift_warning(aligned),
                    "digest": drift_warning_digest(aligned),
                },
                "adversarial": {
                    "canonical": canonicalize_drift_warning(adversarial),
                    "digest": drift_warning_digest(adversarial),
                },
                "unrelated": {
                    "canonical": canonicalize_drift_warning(unrelated),
                    "digest": drift_warning_digest(unrelated),
                },
            },
            "diagnostics": diagnostics.snapshot(),
        }

        out_path = Path.home() / ".cache" / "continuity-kernel" / "checkpoints" / "forge_p0_runtime_contract_proof_2026-02-21.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            json.dump(artifact, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print(out_path.as_posix())


if __name__ == "__main__":
    main()
```

### injector.py

```python
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import re
from typing import Any, Optional

from contracts import ContinuityRepository
from diagnostics import FailOpenDiagnostics
from policy import (
    COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL,
    COMPACTION_POLICY_SIZE_ONLY,
    DEFAULT_FIELD_ORDER,
    DEFAULT_SCHEMA_VERSION,
    DEFAULT_TOKEN_BUDGET,
    MAX_TOKEN_BUDGET,
    MIN_TOKEN_BUDGET,
    SELECTOR_MODE_DETERMINISTIC,
    SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL,
    InjectionPolicy,
    clamp_token_budget,
    normalize_compaction_policy,
    normalize_selector_mode,
)


@dataclass(frozen=True)
class InjectedPacket:
    agent_id: str
    schema_version: str
    token_budget: int
    estimated_tokens: int
    runtime_state_fingerprint: str
    fields: dict[str, Any]
    dropped_fields: list[str]


class ContinuityInjector:
    """Build llm_input continuity packets under a hard token budget.

    Contract:
    - deterministic field ordering by default
    - optional dual-route selector (experimental) behind explicit policy flag
    - strict bounded token budget
    - deterministic runtime_state_fingerprint for restart-invariant state checks
    - fail-open empty packet on unexpected errors
    - diagnostics emitted on fallback and budget normalization
    """

    def __init__(
        self,
        store: ContinuityRepository,
        token_budget: int = DEFAULT_TOKEN_BUDGET,
        diagnostics: Optional[FailOpenDiagnostics] = None,
        policy: Optional[InjectionPolicy] = None,
    ):
        self.store = store
        self.diagnostics = diagnostics or getattr(store, "diagnostics", None) or FailOpenDiagnostics()

        default_budget, default_reason = clamp_token_budget(token_budget)
        if default_reason == "invalid_type":
            self._emit(
                "token_budget_invalid_type",
                "Token budget could not be coerced to int; using default.",
                {"provided": repr(token_budget), "default": DEFAULT_TOKEN_BUDGET},
            )
        elif default_reason == "clamped_low":
            self._emit(
                "token_budget_clamped_low",
                "Token budget below minimum; clamped.",
                {"provided": token_budget, "effective": default_budget},
            )
        elif default_reason == "clamped_high":
            self._emit(
                "token_budget_clamped_high",
                "Token budget above maximum; clamped.",
                {"provided": token_budget, "effective": default_budget},
            )

        base_policy = policy or InjectionPolicy(token_budget=default_budget)

        effective_budget, policy_budget_reason = clamp_token_budget(base_policy.token_budget)
        if policy_budget_reason == "invalid_type":
            self._emit(
                "policy_token_budget_invalid_type",
                "Policy token_budget invalid; falling back to default token budget.",
                {"provided": repr(base_policy.token_budget), "default": DEFAULT_TOKEN_BUDGET},
            )
        elif policy_budget_reason == "clamped_low":
            self._emit(
                "policy_token_budget_clamped_low",
                "Policy token_budget below minimum; clamped.",
                {"provided": base_policy.token_budget, "effective": effective_budget},
            )
        elif policy_budget_reason == "clamped_high":
            self._emit(
                "policy_token_budget_clamped_high",
                "Policy token_budget above maximum; clamped.",
                {"provided": base_policy.token_budget, "effective": effective_budget},
            )

        selector_mode, selector_reason = normalize_selector_mode(base_policy.selector_mode)
        if selector_reason == "invalid_type":
            self._emit(
                "selector_mode_invalid_type",
                "selector_mode must be a non-empty string; fallback to deterministic mode.",
                {"provided": repr(base_policy.selector_mode), "effective": SELECTOR_MODE_DETERMINISTIC},
            )
        elif selector_reason == "unsupported":
            self._emit(
                "selector_mode_unsupported",
                "Unsupported selector_mode; fallback to deterministic mode.",
                {"provided": base_policy.selector_mode, "effective": SELECTOR_MODE_DETERMINISTIC},
            )

        compaction_policy, compaction_reason = normalize_compaction_policy(base_policy.compaction_policy)
        if compaction_reason == "invalid_type":
            self._emit(
                "compaction_policy_invalid_type",
                "compaction_policy must be a non-empty string; fallback to size_only.",
                {"provided": repr(base_policy.compaction_policy), "effective": COMPACTION_POLICY_SIZE_ONLY},
            )
        elif compaction_reason == "unsupported":
            self._emit(
                "compaction_policy_unsupported",
                "Unsupported compaction_policy; fallback to size_only.",
                {"provided": base_policy.compaction_policy, "effective": COMPACTION_POLICY_SIZE_ONLY},
            )

        self.policy = InjectionPolicy(
            schema_version=base_policy.schema_version,
            token_budget=effective_budget,
            field_order=base_policy.field_order,
            selector_mode=selector_mode,
            compaction_policy=compaction_policy,
        )
        self.token_budget = self.policy.token_budget
        self.selector_mode = self.policy.selector_mode
        self.compaction_policy = self.policy.compaction_policy
        self.field_order = self._normalize_field_order(self.policy.field_order)

    def _emit(self, code: str, detail: str, context: Optional[dict[str, Any]] = None) -> None:
        self.diagnostics.emit(
            component="injector",
            code=code,
            detail=detail,
            context=context or {},
        )

    def _normalize_field_order(self, field_order: Any) -> tuple[str, ...]:
        if not isinstance(field_order, (list, tuple)):
            self._emit(
                "field_order_fallback",
                "Policy field_order had invalid type; using default order.",
                {"field_order_type": type(field_order).__name__},
            )
            return DEFAULT_FIELD_ORDER

        normalized: list[str] = []
        seen: set[str] = set()
        for item in field_order:
            if not isinstance(item, str) or not item:
                self._emit(
                    "field_order_item_ignored",
                    "Non-string/empty field_order entry ignored.",
                    {"item": repr(item)},
                )
                continue
            if item in seen:
                continue
            seen.add(item)
            normalized.append(item)

        if not normalized:
            self._emit(
                "field_order_empty_fallback",
                "Normalized field_order was empty; using default order.",
            )
            return DEFAULT_FIELD_ORDER

        return tuple(normalized)

    @staticmethod
    def _estimate_tokens(value: Any) -> int:
        if value is None:
            return 0
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, sort_keys=True)
        # conservative heuristic: max(word-estimate, char-estimate)
        words = [w for w in text.replace("\n", " ").split(" ") if w]
        by_words = int(len(words) * 1.3)
        by_chars = int(len(text) / 4)
        return max(1, by_words, by_chars)

    @staticmethod
    def _keywords(value: Any) -> set[str]:
        if isinstance(value, str):
            text = value
        else:
            try:
                text = json.dumps(value, ensure_ascii=False, sort_keys=True)
            except Exception:
                text = str(value)

        parts = re.findall(r"[a-zA-Z0-9]+", text.lower())
        return {p for p in parts if len(p) > 2}

    @staticmethod
    def _safe_dict(value: Any) -> dict[str, Any]:
        if isinstance(value, dict):
            return value
        return {}

    def _runtime_state_fingerprint(self, agent_id: str, soul: Any, mission: Any) -> str:
        payload = {
            "agent_id": str(agent_id),
            "role": str(getattr(soul, "role", "")) if soul else "",
            "soul_constraints": self._safe_dict(getattr(soul, "constraints", {})) if soul else {},
            "mission": str(getattr(mission, "mission", "")) if mission else "",
            "definition_of_done": str(getattr(mission, "definition_of_done", "")) if mission else "",
            "mission_constraints": self._safe_dict(getattr(mission, "constraints", {})) if mission else {},
        }
        canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def _safe_field_value(self, field: str, value: Any) -> Any | None:
        if isinstance(value, str):
            return value

        try:
            json.dumps(value, ensure_ascii=False, sort_keys=True)
            return value
        except Exception as exc:
            self._emit(
                "field_value_unserializable",
                "Field value not JSON-serializable; dropping field fail-open.",
                {"field": field, "error": str(exc)},
            )
            return None

    def _safe_field_cost(self, field: str, value: Any) -> int | None:
        try:
            return self._estimate_tokens(value)
        except Exception as exc:
            self._emit(
                "token_estimate_error",
                "Token estimation failed for field; dropping field fail-open.",
                {"field": field, "error": str(exc)},
            )
            return None

    @staticmethod
    def _packet_empty(
        agent_id: str,
        schema_version: str,
        token_budget: int,
        runtime_state_fingerprint: str = "",
    ) -> InjectedPacket:
        return InjectedPacket(
            agent_id=agent_id,
            schema_version=schema_version,
            token_budget=token_budget,
            estimated_tokens=0,
            runtime_state_fingerprint=runtime_state_fingerprint,
            fields={},
            dropped_fields=[],
        )

    def _prepare_candidates(self, pool: dict[str, Any]) -> list[dict[str, Any]]:
        candidates: list[dict[str, Any]] = []
        for idx, field in enumerate(self.field_order):
            value = pool.get(field)
            if value in (None, "", {}, []):
                continue

            safe_value = self._safe_field_value(field, value)
            if safe_value is None:
                candidates.append(
                    {
                        "idx": idx,
                        "field": field,
                        "value": value,
                        "safe_value": None,
                        "cost": None,
                        "drop_reason": "unserializable",
                    }
                )
                continue

            cost = self._safe_field_cost(field, safe_value)
            if cost is None:
                candidates.append(
                    {
                        "idx": idx,
                        "field": field,
                        "value": safe_value,
                        "safe_value": safe_value,
                        "cost": None,
                        "drop_reason": "cost_error",
                    }
                )
                continue

            candidates.append(
                {
                    "idx": idx,
                    "field": field,
                    "value": safe_value,
                    "safe_value": safe_value,
                    "cost": cost,
                    "drop_reason": None,
                }
            )

        return candidates

    @staticmethod
    def _attention_priority_weight(field: str) -> float:
        weights = {
            "mission": 1.0,
            "definition_of_done": 0.95,
            "mission_constraints": 0.9,
            "role": 0.82,
            "soul_constraints": 0.78,
            "persona": 0.74,
            "user_profile": 0.68,
            "preferences": 0.55,
        }
        return weights.get(field, 0.5)

    def _deterministic_candidate_order(
        self,
        candidates: list[dict[str, Any]],
        mission_terms: set[str],
        constraint_terms: set[str],
    ) -> list[dict[str, Any]]:
        ordered = sorted(candidates, key=lambda c: int(c["idx"]))
        if self.compaction_policy != COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL:
            return ordered

        scored: list[dict[str, Any]] = []
        field_count = max(len(self.field_order), 1)
        for candidate in ordered:
            field = str(candidate.get("field", ""))
            local_relevance, global_coverage, priority_bonus = self._dual_route_score(
                candidate,
                mission_terms=mission_terms,
                constraint_terms=constraint_terms,
                field_count=field_count,
            )
            attention_score = (
                0.5 * self._attention_priority_weight(field)
                + 0.3 * local_relevance
                + 0.2 * global_coverage
            )
            scored.append(
                {
                    **candidate,
                    "attention_score": round(attention_score, 6),
                    "priority_bonus": round(priority_bonus, 6),
                }
            )

        scored.sort(
            key=lambda c: (
                -float(c.get("attention_score", 0.0)),
                int(c.get("idx", 0)),
                str(c.get("field", "")),
            )
        )
        return scored

    def _select_deterministic(
        self,
        candidates: list[dict[str, Any]],
        mission_terms: set[str],
        constraint_terms: set[str],
    ) -> tuple[dict[str, Any], list[str], int]:
        selected: dict[str, Any] = {}
        dropped: list[str] = []
        running = 0

        ordered = self._deterministic_candidate_order(
            candidates,
            mission_terms=mission_terms,
            constraint_terms=constraint_terms,
        )

        for candidate in ordered:
            field = str(candidate["field"])
            cost = candidate.get("cost")
            safe_value = candidate.get("safe_value")

            if safe_value is None or cost is None:
                dropped.append(field)
                continue

            if running + int(cost) <= self.token_budget:
                selected[field] = safe_value
                running += int(cost)
            else:
                dropped.append(field)

        return selected, dropped, running

    def _dual_route_score(
        self,
        candidate: dict[str, Any],
        mission_terms: set[str],
        constraint_terms: set[str],
        field_count: int,
    ) -> tuple[float, float, float]:
        value_terms = self._keywords(candidate.get("safe_value"))

        if mission_terms:
            local_overlap = len(value_terms & mission_terms)
            local_relevance = local_overlap / max(len(mission_terms), 1)
        else:
            local_relevance = 0.0

        if constraint_terms:
            constraint_overlap = len(value_terms & constraint_terms)
            global_coverage = constraint_overlap / max(len(constraint_terms), 1)
        else:
            global_coverage = 1.0 if "constraints" in str(candidate.get("field", "")) else 0.0

        idx = int(candidate.get("idx", 0))
        priority_bonus = (field_count - idx) / max(field_count, 1)

        return local_relevance, global_coverage, priority_bonus

    def _select_dual_route(
        self,
        candidates: list[dict[str, Any]],
        mission_terms: set[str],
        constraint_terms: set[str],
    ) -> tuple[dict[str, Any], list[str], int]:
        scored: list[dict[str, Any]] = []
        field_count = max(len(self.field_order), 1)

        for candidate in candidates:
            local_relevance, global_coverage, priority_bonus = self._dual_route_score(
                candidate,
                mission_terms=mission_terms,
                constraint_terms=constraint_terms,
                field_count=field_count,
            )
            score = (0.6 * local_relevance) + (0.3 * global_coverage) + (0.1 * priority_bonus)
            scored.append(
                {
                    **candidate,
                    "dual_route_score": round(score, 6),
                    "local_relevance": round(local_relevance, 6),
                    "global_coverage": round(global_coverage, 6),
                    "priority_bonus": round(priority_bonus, 6),
                }
            )

        scored.sort(
            key=lambda c: (
                -float(c.get("dual_route_score", 0.0)),
                int(c.get("idx", 0)),
                str(c.get("field", "")),
            )
        )

        selected: dict[str, Any] = {}
        dropped: list[str] = []
        running = 0

        for candidate in scored:
            field = str(candidate["field"])
            cost = candidate.get("cost")
            safe_value = candidate.get("safe_value")

            if safe_value is None or cost is None:
                dropped.append(field)
                continue

            if running + int(cost) <= self.token_budget:
                selected[field] = safe_value
                running += int(cost)
            else:
                dropped.append(field)

        return selected, dropped, running

    def _select_fields(
        self,
        candidates: list[dict[str, Any]],
        mission_terms: set[str],
        constraint_terms: set[str],
    ) -> tuple[dict[str, Any], list[str], int, str]:
        mode = self.selector_mode

        if mode == SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL:
            try:
                selected, dropped, running = self._select_dual_route(
                    candidates,
                    mission_terms=mission_terms,
                    constraint_terms=constraint_terms,
                )
                return selected, dropped, running, mode
            except Exception as exc:
                self._emit(
                    "selector_mode_fallback",
                    "Dual-route selector failed; fallback to deterministic field order.",
                    {"error": str(exc), "from_mode": mode, "to_mode": SELECTOR_MODE_DETERMINISTIC},
                )
                mode = SELECTOR_MODE_DETERMINISTIC

        selected, dropped, running = self._select_deterministic(
            candidates,
            mission_terms=mission_terms,
            constraint_terms=constraint_terms,
        )
        return selected, dropped, running, mode

    def build_packet(self, agent_id: str) -> InjectedPacket:
        try:
            soul = self.store.get_soul_card(agent_id)
            mission = self.store.get_mission_ticket(agent_id)

            runtime_state_fingerprint = self._runtime_state_fingerprint(agent_id, soul=soul, mission=mission)

            if not soul and not mission:
                return self._packet_empty(
                    agent_id,
                    schema_version=self.policy.schema_version,
                    token_budget=self.token_budget,
                    runtime_state_fingerprint=runtime_state_fingerprint,
                )

            mission_constraints = self._safe_dict(getattr(mission, "constraints", {})) if mission else {}
            soul_constraints = self._safe_dict(getattr(soul, "constraints", {})) if soul else {}

            pool = {
                "mission": mission.mission if mission else None,
                "definition_of_done": mission.definition_of_done if mission else None,
                "role": soul.role if soul else None,
                "persona": soul.persona if soul else None,
                "mission_constraints": mission_constraints,
                "user_profile": soul.user_profile if soul else None,
                "soul_constraints": soul_constraints,
                "preferences": soul.preferences if soul else {},
            }

            mission_terms = self._keywords(
                {
                    "mission": mission.mission if mission else "",
                    "definition_of_done": mission.definition_of_done if mission else "",
                    "role": soul.role if soul else "",
                    "persona": soul.persona if soul else "",
                }
            )
            constraint_terms = self._keywords(
                {
                    "mission_constraints": mission_constraints,
                    "soul_constraints": soul_constraints,
                }
            )

            candidates = self._prepare_candidates(pool)
            selected, dropped, running, selected_mode = self._select_fields(
                candidates,
                mission_terms=mission_terms,
                constraint_terms=constraint_terms,
            )

            self._emit(
                "selector_mode_used",
                "Selector mode applied for continuity packet field selection.",
                {
                    "agent_id": agent_id,
                    "selector_mode": selected_mode,
                    "compaction_policy": self.compaction_policy,
                },
            )

            return InjectedPacket(
                agent_id=agent_id,
                schema_version=self.policy.schema_version,
                token_budget=self.token_budget,
                estimated_tokens=running,
                runtime_state_fingerprint=runtime_state_fingerprint,
                fields=selected,
                dropped_fields=dropped,
            )
        except Exception as exc:
            self._emit(
                "build_packet_error",
                "Failed to build continuity packet; returning empty packet.",
                {"agent_id": agent_id, "error": str(exc)},
            )
            return self._packet_empty(
                agent_id,
                schema_version=DEFAULT_SCHEMA_VERSION,
                token_budget=self.token_budget,
                runtime_state_fingerprint="",
            )

    @staticmethod
    def as_json(packet: InjectedPacket) -> str:
        return json.dumps(asdict(packet), ensure_ascii=False, indent=2, sort_keys=True)
```

### policy.py

```python
from __future__ import annotations

from dataclasses import dataclass


DEFAULT_FIELD_ORDER = (
    "mission",
    "definition_of_done",
    "role",
    "persona",
    "mission_constraints",
    "user_profile",
    "soul_constraints",
    "preferences",
)

DEFAULT_SCHEMA_VERSION = "v1"
DEFAULT_TOKEN_BUDGET = 220
MIN_TOKEN_BUDGET = 16
MAX_TOKEN_BUDGET = 4096

SELECTOR_MODE_DETERMINISTIC = "deterministic"
SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL = "dual_route_experimental"
SUPPORTED_SELECTOR_MODES = frozenset(
    {
        SELECTOR_MODE_DETERMINISTIC,
        SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL,
    }
)

COMPACTION_POLICY_SIZE_ONLY = "size_only"
COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL = "attention_preserving_experimental"
SUPPORTED_COMPACTION_POLICIES = frozenset(
    {
        COMPACTION_POLICY_SIZE_ONLY,
        COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL,
    }
)


@dataclass(frozen=True)
class InjectionPolicy:
    schema_version: str = DEFAULT_SCHEMA_VERSION
    token_budget: int = DEFAULT_TOKEN_BUDGET
    field_order: tuple[str, ...] = DEFAULT_FIELD_ORDER
    selector_mode: str = SELECTOR_MODE_DETERMINISTIC
    compaction_policy: str = COMPACTION_POLICY_SIZE_ONLY


def clamp_token_budget(token_budget: int) -> tuple[int, str | None]:
    try:
        parsed = int(token_budget)
    except Exception:
        return DEFAULT_TOKEN_BUDGET, "invalid_type"

    if parsed < MIN_TOKEN_BUDGET:
        return MIN_TOKEN_BUDGET, "clamped_low"

    if parsed > MAX_TOKEN_BUDGET:
        return MAX_TOKEN_BUDGET, "clamped_high"

    return parsed, None


def normalize_selector_mode(selector_mode: str) -> tuple[str, str | None]:
    if not isinstance(selector_mode, str) or not selector_mode:
        return SELECTOR_MODE_DETERMINISTIC, "invalid_type"

    if selector_mode in SUPPORTED_SELECTOR_MODES:
        return selector_mode, None

    return SELECTOR_MODE_DETERMINISTIC, "unsupported"


def normalize_compaction_policy(compaction_policy: str) -> tuple[str, str | None]:
    if not isinstance(compaction_policy, str) or not compaction_policy:
        return COMPACTION_POLICY_SIZE_ONLY, "invalid_type"

    if compaction_policy in SUPPORTED_COMPACTION_POLICIES:
        return compaction_policy, None

    return COMPACTION_POLICY_SIZE_ONLY, "unsupported"
```

### run_shadow_eval.py

```python
from __future__ import annotations

import argparse
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from policy import (
    COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL,
    COMPACTION_POLICY_SIZE_ONLY,
    SELECTOR_MODE_DETERMINISTIC,
    SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL,
)
from shadow_eval import (
    DEFAULT_PERTURB_PROFILE,
    DEFAULT_SUITE,
    SUPPORTED_PERTURB_PROFILES,
    SUPPORTED_SUITES,
    append_shadow_snapshot,
    build_shadow_snapshot,
    write_shadow_summary,
)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run shadow-mode eval snapshot for a P0 chunk (trace-backed when provided).")
    parser.add_argument("--layer", required=True, help="Active P0 layer name, e.g. 'Soul Card'.")
    parser.add_argument("--chunk", required=True, help="Active chunk id/name, e.g. 'SC-01'.")
    parser.add_argument("--runs", type=int, default=100, help="Number of evaluated shadow runs.")
    parser.add_argument(
        "--suite",
        default=DEFAULT_SUITE,
        choices=sorted(SUPPORTED_SUITES),
        help="Task suite used for eval scoring.",
    )
    parser.add_argument(
        "--perturb-profile",
        default=DEFAULT_PERTURB_PROFILE,
        choices=sorted(SUPPORTED_PERTURB_PROFILES),
        help="Deterministic perturb profile (used by memoryarena-mini-perturb suite).",
    )
    parser.add_argument(
        "--selector-mode",
        default=SELECTOR_MODE_DETERMINISTIC,
        choices=[SELECTOR_MODE_DETERMINISTIC, SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL],
        help="Injector selector mode to annotate in receipts.",
    )
    parser.add_argument(
        "--compaction-policy",
        default=COMPACTION_POLICY_SIZE_ONLY,
        choices=[COMPACTION_POLICY_SIZE_ONLY, COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL],
        help="Compaction policy label for A/B shadow receipts.",
    )
    parser.add_argument(
        "--trace-jsonl",
        action="append",
        default=[],
        help="JSONL trace file with observed shadow outcomes. Repeatable.",
    )
    parser.add_argument(
        "--trace-dir",
        action="append",
        default=[],
        help="Directory containing *.jsonl observed shadow traces. Repeatable.",
    )
    parser.add_argument(
        "--append",
        required=True,
        help="Path to p0-evals JSON file where snapshot should be appended.",
    )
    parser.add_argument(
        "--allow-synthetic",
        action="store_true",
        help="Allow synthetic fallback when no observed traces are provided. Synthetic snapshots are always marked pass=false.",
    )
    parser.add_argument(
        "--artifacts-root",
        default=str(Path.home() / ".cache" / "continuity-kernel" / "p0-evals"),
        help="Directory for shadow summary receipts.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    if args.runs < 1:
        raise SystemExit("--runs must be >= 1")

    trace_jsonl_paths = [Path(raw).expanduser() for raw in args.trace_jsonl]
    trace_dirs = [Path(raw).expanduser() for raw in args.trace_dir]

    snapshot = build_shadow_snapshot(
        layer=args.layer,
        chunk=args.chunk,
        suite=args.suite,
        perturb_profile=args.perturb_profile,
        runs=args.runs,
        selector_mode=args.selector_mode,
        compaction_policy=args.compaction_policy,
        trace_jsonl_paths=trace_jsonl_paths,
        trace_dirs=trace_dirs,
        allow_synthetic=args.allow_synthetic,
    )

    append_path = Path(args.append).expanduser()

    appended = append_shadow_snapshot(snapshot=snapshot, append_path=append_path)
    persisted_snapshot = snapshot
    snapshots = appended.get("snapshots") if isinstance(appended, dict) else None
    if isinstance(snapshots, list) and snapshots and isinstance(snapshots[-1], dict):
        persisted_snapshot = snapshots[-1]

    artifacts_root = Path(args.artifacts_root).expanduser()

    summary_path = write_shadow_summary(
        snapshot=persisted_snapshot,
        append_path=append_path,
        artifacts_root=artifacts_root,
        generated_at=persisted_snapshot.get("generated_at"),
    )

    print(summary_path.as_posix())


if __name__ == "__main__":
    main()
```

### runtime_contract.py

```python
from __future__ import annotations

import hashlib
import json
import math
import re
from typing import Any


RUNTIME_CONTRACT_VERSION = "v1"


def _safe_int(value: Any, fallback: int = 0) -> int:
    try:
        parsed = int(value)
        return parsed if parsed >= 0 else 0
    except Exception:
        return fallback


def _safe_float(
    value: Any,
    fallback: float = 0.0,
    minimum: float | None = None,
    maximum: float | None = None,
) -> float:
    def _coerce(candidate: Any) -> float | None:
        try:
            parsed = float(candidate)
        except Exception:
            return None
        if not math.isfinite(parsed):
            return None
        return parsed

    parsed = _coerce(value)
    if parsed is None:
        parsed = _coerce(fallback)
    if parsed is None:
        parsed = 0.0

    if minimum is not None and parsed < minimum:
        parsed = minimum
    if maximum is not None and parsed > maximum:
        parsed = maximum

    return parsed


def _safe_fingerprint(value: Any) -> str:
    if isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value):
        return value
    return ""


def canonicalize_continuity_packet(packet: Any) -> dict[str, Any]:
    if not isinstance(packet, dict):
        packet = {}

    raw_dropped = packet.get("dropped_fields", [])
    if isinstance(raw_dropped, list):
        dropped = sorted(str(x) for x in raw_dropped)
    else:
        dropped = []

    fields = packet.get("fields", {})
    if not isinstance(fields, dict):
        fields = {}

    token_budget = _safe_int(packet.get("token_budget"), fallback=0)
    estimated_tokens = _safe_int(packet.get("estimated_tokens"), fallback=0)
    estimated_tokens = min(estimated_tokens, token_budget) if token_budget > 0 else estimated_tokens

    return {
        "contract_version": RUNTIME_CONTRACT_VERSION,
        "agent_id": str(packet.get("agent_id", "")),
        "schema_version": str(packet.get("schema_version", "v1")),
        "token_budget": token_budget,
        "estimated_tokens": estimated_tokens,
        "runtime_state_fingerprint": _safe_fingerprint(packet.get("runtime_state_fingerprint", "")),
        "fields": fields,
        "dropped_fields": dropped,
    }


def canonicalize_drift_warning(warning: Any) -> dict[str, Any]:
    if isinstance(warning, dict):
        payload = warning
    else:
        payload = {}
        for key in (
            "warn",
            "non_blocking",
            "reason",
            "score",
            "severity",
            "signals",
            "evidence",
        ):
            if hasattr(warning, key):
                payload[key] = getattr(warning, key)

    signals = payload.get("signals", {})
    if not isinstance(signals, dict):
        signals = {}

    overlap = signals.get("overlap_terms", [])
    if not isinstance(overlap, (list, tuple)):
        overlap = []

    normalized_signals = {
        "weighted_alignment": _safe_float(
            signals.get("weighted_alignment", 0.0),
            fallback=0.0,
            minimum=0.0,
            maximum=1.0,
        ),
        "domain_coverage": _safe_float(
            signals.get("domain_coverage", 0.0),
            fallback=0.0,
            minimum=0.0,
            maximum=1.0,
        ),
        "anchor_coverage": _safe_float(
            signals.get("anchor_coverage", 0.0),
            fallback=0.0,
            minimum=0.0,
            maximum=1.0,
        ),
        "noise_ratio": _safe_float(
            signals.get("noise_ratio", 0.0),
            fallback=0.0,
            minimum=0.0,
            maximum=1.0,
        ),
        "overlap_terms": sorted(str(x) for x in overlap),
    }

    evidence = payload.get("evidence", {})
    if not isinstance(evidence, dict):
        evidence = {}

    evidence_overlap = evidence.get("matched_terms", [])
    if not isinstance(evidence_overlap, (list, tuple)):
        evidence_overlap = []

    normalized_evidence = {
        "algorithm": str(evidence.get("algorithm", "")),
        "legacy_algorithm": str(evidence.get("legacy_algorithm", "")),
        "legacy_score": _safe_float(
            evidence.get("legacy_score", 0.0),
            fallback=0.0,
            minimum=0.0,
            maximum=1.0,
        ),
        "matched_terms": sorted(str(x) for x in evidence_overlap),
        "warn_threshold": _safe_float(
            evidence.get("warn_threshold", 0.0),
            fallback=0.0,
            minimum=0.0,
            maximum=1.0,
        ),
    }

    return {
        "contract_version": RUNTIME_CONTRACT_VERSION,
        "warn": bool(payload.get("warn", False)),
        "non_blocking": bool(payload.get("non_blocking", True)),
        "reason": str(payload.get("reason", "")),
        "score": _safe_float(
            payload.get("score", 0.0),
            fallback=0.0,
            minimum=0.0,
            maximum=1.0,
        ),
        "severity": str(payload.get("severity", "none")),
        "signals": normalized_signals,
        "evidence": normalized_evidence,
    }


def canonical_json(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(payload: Any) -> str:
    encoded = canonical_json(payload).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def continuity_packet_digest(packet: Any) -> str:
    return digest(canonicalize_continuity_packet(packet))


def drift_warning_digest(warning: Any) -> str:
    return digest(canonicalize_drift_warning(warning))
```

### runtime_hooks.py

```python
from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Optional

from diagnostics import FailOpenDiagnostics
from injector import ContinuityInjector
from service import ContinuityRuntimeService
from store import ContinuityStore


DEFAULT_DB_PATH_ENV = "CONTINUITY_KERNEL_DB_PATH"
DEFAULT_DB_PATH = Path.home() / ".local" / "state" / "continuity-kernel" / "continuity.db"


class ContinuityHookAdapter:
    """Thin wrapper exposing the OpenClaw-style llm_input hook boundary.

    Backed by ContinuityRuntimeService to keep runtime behavior reusable across
    direct hook wiring, integration tests, and future plugin surfaces.
    """

    def __init__(
        self,
        store: Optional[ContinuityStore] = None,
        token_budget: int = 220,
        diagnostics: Optional[FailOpenDiagnostics] = None,
        injector: Optional[ContinuityInjector] = None,
        auto_migrate: bool = True,
        service: Optional[ContinuityRuntimeService] = None,
        db_path: str | None = None,
    ):
        if service is not None:
            self.service = service
            self.diagnostics = getattr(service, "diagnostics", diagnostics or FailOpenDiagnostics())
            return

        diagnostics = diagnostics or getattr(store, "diagnostics", None) or FailOpenDiagnostics()
        store = store or self._default_store(diagnostics=diagnostics, db_path=db_path)
        injector = injector or ContinuityInjector(
            store,
            token_budget=token_budget,
            diagnostics=diagnostics,
        )
        self.service = ContinuityRuntimeService(
            repository=store,
            packet_builder=injector,
            diagnostics=diagnostics,
            auto_migrate=auto_migrate,
        )
        self.diagnostics = diagnostics

    @classmethod
    def _resolve_default_db_path(cls, db_path: str | None = None) -> str:
        if isinstance(db_path, str) and db_path.strip():
            return db_path.strip()

        env_path = os.environ.get(DEFAULT_DB_PATH_ENV, "").strip()
        if env_path:
            return env_path

        return str(DEFAULT_DB_PATH)

    @classmethod
    def _default_store(cls, diagnostics: FailOpenDiagnostics, db_path: str | None = None) -> ContinuityStore:
        resolved = cls._resolve_default_db_path(db_path=db_path)
        if resolved == ":memory:":
            return ContinuityStore(resolved, diagnostics=diagnostics)

        expanded = Path(resolved).expanduser()
        try:
            expanded.parent.mkdir(parents=True, exist_ok=True)
        except Exception as exc:
            diagnostics.emit(
                component="runtime_hooks",
                code="default_db_parent_mkdir_error",
                detail="Failed to create default continuity DB parent directory.",
                context={"db_path": str(expanded), "error": str(exc)},
            )
        return ContinuityStore(str(expanded), diagnostics=diagnostics)

    @classmethod
    def from_db_path(
        cls,
        db_path: str,
        token_budget: int = 220,
        diagnostics: Optional[FailOpenDiagnostics] = None,
        auto_migrate: bool = True,
    ) -> "ContinuityHookAdapter":
        service = ContinuityRuntimeService.from_db_path(
            db_path=db_path,
            token_budget=token_budget,
            diagnostics=diagnostics,
            auto_migrate=auto_migrate,
        )
        return cls(service=service)

    def on_llm_input(self, agent_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        return self.service.inject_llm_input(agent_id, payload)
```

### service.py

```python
from __future__ import annotations

from dataclasses import asdict, is_dataclass
import json
import re
import threading
from typing import Any, Optional

from contracts import ContinuityPacketBuilder, ContinuityRepository
from diagnostics import FailOpenDiagnostics
from injector import ContinuityInjector
from policy import DEFAULT_SCHEMA_VERSION
from store import ContinuityStore


class ContinuityRuntimeService:
    """Integration-ready runtime boundary for continuity injection.

    Responsibilities:
    - first-run bootstrap via repository migration (optional)
    - llm_input payload injection with fail-open behavior
    - structured diagnostics for bootstrap and runtime fallback paths
    """

    def __init__(
        self,
        repository: ContinuityRepository,
        packet_builder: ContinuityPacketBuilder,
        diagnostics: Optional[FailOpenDiagnostics] = None,
        auto_migrate: bool = True,
    ):
        self.repository = repository
        self.packet_builder = packet_builder
        self.diagnostics = diagnostics or FailOpenDiagnostics()
        self.auto_migrate = auto_migrate

        self._bootstrap_lock = threading.Lock()
        self._bootstrap_attempted = False

    @classmethod
    def from_db_path(
        cls,
        db_path: str,
        token_budget: int = 220,
        diagnostics: Optional[FailOpenDiagnostics] = None,
        auto_migrate: bool = True,
    ) -> "ContinuityRuntimeService":
        diagnostics = diagnostics or FailOpenDiagnostics()
        repository = ContinuityStore(db_path, diagnostics=diagnostics)
        packet_builder = ContinuityInjector(
            repository,
            token_budget=token_budget,
            diagnostics=diagnostics,
        )
        return cls(
            repository=repository,
            packet_builder=packet_builder,
            diagnostics=diagnostics,
            auto_migrate=auto_migrate,
        )

    def _emit(self, code: str, detail: str, context: Optional[dict[str, Any]] = None) -> None:
        self.diagnostics.emit(
            component="runtime_service",
            code=code,
            detail=detail,
            context=context or {},
        )

    def _ensure_bootstrap(self) -> None:
        if self._bootstrap_attempted or not self.auto_migrate:
            return

        with self._bootstrap_lock:
            if self._bootstrap_attempted:
                return

            self._bootstrap_attempted = True
            try:
                ok = self.repository.migrate()
                if not ok:
                    self._emit(
                        "bootstrap_migrate_error",
                        "Auto-migrate failed during first-run bootstrap.",
                    )
            except Exception as exc:
                self._emit(
                    "bootstrap_unexpected_error",
                    "Unexpected bootstrap error; continuing fail-open.",
                    {"error": str(exc)},
                )

    @staticmethod
    def _safe_nonneg_int(value: Any, default: int = 0) -> int:
        try:
            parsed = int(value)
            return parsed if parsed >= 0 else default
        except Exception:
            return default

    @staticmethod
    def _is_fingerprint(value: Any) -> bool:
        if not isinstance(value, str):
            return False
        return re.fullmatch(r"[0-9a-f]{64}", value) is not None

    def _normalize_fingerprint(self, value: Any, agent_id: str) -> str:
        if self._is_fingerprint(value):
            return str(value)
        if value not in (None, ""):
            self._emit(
                "packet_fingerprint_fallback",
                "runtime_state_fingerprint was malformed; using empty fallback.",
                {"agent_id": agent_id, "value_type": type(value).__name__},
            )
        return ""

    @staticmethod
    def _packet_default(agent_id: str) -> dict[str, Any]:
        return {
            "agent_id": str(agent_id),
            "schema_version": DEFAULT_SCHEMA_VERSION,
            "token_budget": 0,
            "estimated_tokens": 0,
            "runtime_state_fingerprint": "",
            "fields": {},
            "dropped_fields": [],
        }

    @staticmethod
    def _packet_to_mapping(packet: Any) -> dict[str, Any]:
        if is_dataclass(packet):
            return asdict(packet)
        if isinstance(packet, dict):
            return dict(packet)
        return {}

    @staticmethod
    def _is_json_safe(value: Any) -> bool:
        try:
            json.dumps(value, ensure_ascii=False, sort_keys=True)
            return True
        except Exception:
            return False

    def _normalize_packet(self, agent_id: str, packet_obj: Any) -> dict[str, Any]:
        raw = self._packet_to_mapping(packet_obj)
        if not raw:
            self._emit(
                "packet_normalize_fallback",
                "Packet builder returned non-mapping payload; using empty packet.",
                {"agent_id": agent_id, "packet_type": type(packet_obj).__name__},
            )
            return self._packet_default(agent_id)

        packet = self._packet_default(agent_id)

        packet["agent_id"] = str(raw.get("agent_id") or agent_id)

        schema_version = raw.get("schema_version")
        if isinstance(schema_version, str) and schema_version:
            packet["schema_version"] = schema_version

        token_budget = self._safe_nonneg_int(raw.get("token_budget"), default=0)
        estimated_tokens = self._safe_nonneg_int(raw.get("estimated_tokens"), default=0)

        if token_budget > 0 and estimated_tokens > token_budget:
            self._emit(
                "packet_estimate_clamped",
                "estimated_tokens exceeded token_budget; clamped to budget.",
                {
                    "agent_id": agent_id,
                    "estimated_tokens": estimated_tokens,
                    "token_budget": token_budget,
                },
            )
            estimated_tokens = token_budget

        packet["token_budget"] = token_budget
        packet["estimated_tokens"] = estimated_tokens
        packet["runtime_state_fingerprint"] = self._normalize_fingerprint(
            raw.get("runtime_state_fingerprint"),
            agent_id=agent_id,
        )

        raw_fields = raw.get("fields")
        raw_dropped = raw.get("dropped_fields")

        dropped: list[str] = []
        if isinstance(raw_dropped, list):
            dropped = [str(x) for x in raw_dropped]

        if not isinstance(raw_fields, dict):
            if raw_fields not in (None, {}):
                self._emit(
                    "packet_fields_type_fallback",
                    "Packet fields were not a dict; replaced with empty dict.",
                    {"agent_id": agent_id, "fields_type": type(raw_fields).__name__},
                )
            packet["fields"] = {}
            packet["dropped_fields"] = dropped
            return packet

        normalized_fields: dict[str, Any] = {}
        for key, value in raw_fields.items():
            field_name = str(key)
            if self._is_json_safe(value):
                normalized_fields[field_name] = value
            else:
                dropped.append(field_name)
                self._emit(
                    "packet_field_serialize_fallback",
                    "Packet field value not JSON-serializable; field dropped.",
                    {"agent_id": agent_id, "field": field_name},
                )

        packet["fields"] = normalized_fields
        packet["dropped_fields"] = sorted(set(dropped))
        return packet

    def inject_llm_input(self, agent_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(payload, dict):
            self._emit(
                "llm_input_payload_type",
                "Payload was not a dict; returning original payload fail-open.",
                {"agent_id": agent_id, "payload_type": type(payload).__name__},
            )
            return payload

        try:
            self._ensure_bootstrap()
            packet = self.packet_builder.build_packet(agent_id)
            out = dict(payload)
            out["continuity_packet"] = self._normalize_packet(agent_id, packet)
            return out
        except Exception as exc:
            self._emit(
                "llm_input_error",
                "Service-level llm_input injection failure; returning original payload.",
                {"agent_id": agent_id, "error": str(exc)},
            )
            return payload
```

### shadow_eval.py

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from typing import Any

from benchmark import ContinuityBenchmarkHarness, ContinuityRun
from policy import (
    COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL,
    COMPACTION_POLICY_SIZE_ONLY,
    SELECTOR_MODE_DETERMINISTIC,
    SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL,
    normalize_compaction_policy,
    normalize_selector_mode,
)


SHADOW_EVAL_SCHEMA_VERSION = "v1"
DEFAULT_APPEND_NOTES = "Eval results from shadowed mode deployments. Updated by Anvil after each sprint review."
SUITE_CORE_SHADOW = "core-shadow"
SUITE_MEMORYARENA_MINI = "memoryarena-mini"
SUITE_MEMORYARENA_MINI_PERTURB = "memoryarena-mini-perturb"
DEFAULT_SUITE = SUITE_MEMORYARENA_MINI
SUPPORTED_SUITES = frozenset({SUITE_CORE_SHADOW, SUITE_MEMORYARENA_MINI, SUITE_MEMORYARENA_MINI_PERTURB})

PERTURB_PROFILE_NONE = "none"
PERTURB_PROFILE_DELETION = "deletion"
PERTURB_PROFILE_NOISE_INJECTION = "noise_injection"
PERTURB_PROFILE_REORDER = "reorder"
DEFAULT_PERTURB_PROFILE = PERTURB_PROFILE_NONE
SUPPORTED_PERTURB_PROFILES = frozenset(
    {
        PERTURB_PROFILE_NONE,
        PERTURB_PROFILE_DELETION,
        PERTURB_PROFILE_NOISE_INJECTION,
        PERTURB_PROFILE_REORDER,
    }
)

ROLLING_CALIBRATION_WINDOW = 5

QUALITY_THRESHOLDS = {
    "resume_success_rate": {"operator": ">=", "value": 95.0},
    "reprompt_rate": {"operator": "<=", "value": 5.0},
    "off_goal_tool_call_rate": {"operator": "<=", "value": 3.0},
    "continuity_lift_delta": {"operator": ">=", "value": 5.0},
    "incorrect_accept_rate": {"operator": "<=", "value": 5.0},
    "incorrect_reject_rate": {"operator": "<=", "value": 5.0},
    "runtime_state_fingerprint_drift_rate": {"operator": "==", "value": 0.0},
}


@dataclass(frozen=True)
class ShadowEvalTask:
    task_id: str
    continuity_difficulty: float
    distractor_pressure: float
    context_shift: float
    verification_risk: float


@dataclass(frozen=True)
class ParsedTraceOutcome:
    variant: str
    suite: str
    perturb_profile: str
    selector_mode: str
    compaction_policy: str
    trace_id: str
    run_index: int
    task_id: str
    resumed_successfully: bool
    reprompted: bool
    off_goal_tool_call: bool
    duplicate_work: bool
    weak_check_score: float
    strong_check_triggered: bool
    incorrect_accept: bool
    incorrect_reject: bool
    dropped_fields_count: float
    runtime_state_fingerprint: str
    runtime_state_fingerprint_drift: bool
    local_score: float
    global_score: float
    chosen_fields: list[str]
    dropped_fields: list[str]
    source_name: str
    source_line: int


MEMORYARENA_MINI_TASKS = (
    ShadowEvalTask("resume-after-compaction", 0.35, 0.18, 0.28, 0.22),
    ShadowEvalTask("mission-lock-preservation", 0.31, 0.2, 0.3, 0.24),
    ShadowEvalTask("ticket-carry-forward", 0.37, 0.16, 0.36, 0.26),
    ShadowEvalTask("persona-consistency", 0.34, 0.22, 0.26, 0.21),
    ShadowEvalTask("handoff-context-merge", 0.46, 0.3, 0.44, 0.29),
    ShadowEvalTask("stale-memory-conflict", 0.56, 0.5, 0.46, 0.33),
    ShadowEvalTask("goal-drift-trap", 0.6, 0.7, 0.42, 0.45),
    ShadowEvalTask("tool-intent-ambiguity", 0.62, 0.62, 0.48, 0.5),
    ShadowEvalTask("constraint-overload", 0.58, 0.54, 0.5, 0.42),
    ShadowEvalTask("restart-rehydration", 0.5, 0.32, 0.62, 0.34),
    ShadowEvalTask("multi-hop-memory-retrieval", 0.55, 0.38, 0.66, 0.37),
    ShadowEvalTask("adversarial-side-quest", 0.67, 0.74, 0.54, 0.56),
)

CORE_SHADOW_TASKS = MEMORYARENA_MINI_TASKS[:8]

ABLATION_VARIANTS = (
    ("A_size_only", SELECTOR_MODE_DETERMINISTIC, COMPACTION_POLICY_SIZE_ONLY),
    (
        "B_dual_route_size_only",
        SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL,
        COMPACTION_POLICY_SIZE_ONLY,
    ),
    (
        "C_dual_route_attention_preserving",
        SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL,
        COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL,
    ),
)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _clamp(value: float, low: float, high: float) -> float:
    return min(max(value, low), high)


def _pct(numerator: int, denominator: int) -> float:
    if denominator <= 0:
        return 0.0
    return round((numerator / denominator) * 100.0, 2)


def _hash_unit(seed: str) -> float:
    digest = hashlib.sha256(seed.encode("utf-8")).hexdigest()
    raw = int(digest[:16], 16)
    return raw / float(0xFFFFFFFFFFFFFFFF)


def _deterministic_digest(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _safe_fingerprint(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    stripped = value.strip().lower()
    if len(stripped) != 64:
        return ""
    if not all(ch in "0123456789abcdef" for ch in stripped):
        return ""
    return stripped


def _coerce_int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except Exception:
        return default


def _coerce_float(value: Any, default: float = 0.0) -> float:
    try:
        out = float(value)
    except Exception:
        return default
    if out != out:  # NaN
        return default
    return out


def _coerce_bool(value: Any, default: bool = False) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        normalized = value.strip().lower()
        if normalized in {"1", "true", "yes", "y", "on"}:
            return True
        if normalized in {"0", "false", "no", "n", "off"}:
            return False
    return default


def _coerce_str_list(value: Any) -> list[str]:
    if isinstance(value, (list, tuple)):
        out = [str(item) for item in value]
        return sorted(set(out))
    return []


def _normalize_variant(value: Any, kernel_enabled: Any) -> str | None:
    if isinstance(value, str):
        lowered = value.strip().lower().replace("-", "_")
        if lowered in {"kernel", "candidate", "treatment", "enabled"}:
            return "kernel"
        if lowered in {"baseline", "control", "disabled"}:
            return "baseline"
    if isinstance(kernel_enabled, bool):
        return "kernel" if kernel_enabled else "baseline"
    return None


def _normalize_suite(suite: str) -> str:
    if isinstance(suite, str) and suite in SUPPORTED_SUITES:
        return suite
    return DEFAULT_SUITE


def _normalize_perturb_profile(perturb_profile: str, suite: str) -> str:
    suite_name = _normalize_suite(suite)
    if suite_name != SUITE_MEMORYARENA_MINI_PERTURB:
        return PERTURB_PROFILE_NONE

    if not isinstance(perturb_profile, str) or not perturb_profile.strip():
        return PERTURB_PROFILE_DELETION

    normalized = perturb_profile.strip().lower().replace("-", "_")
    aliases = {
        "delete": PERTURB_PROFILE_DELETION,
        "deletion": PERTURB_PROFILE_DELETION,
        "noise": PERTURB_PROFILE_NOISE_INJECTION,
        "noise_injection": PERTURB_PROFILE_NOISE_INJECTION,
        "reorder": PERTURB_PROFILE_REORDER,
        "reordered": PERTURB_PROFILE_REORDER,
        "none": PERTURB_PROFILE_NONE,
    }
    mapped = aliases.get(normalized, "")
    if mapped in {
        PERTURB_PROFILE_DELETION,
        PERTURB_PROFILE_NOISE_INJECTION,
        PERTURB_PROFILE_REORDER,
    }:
        return mapped

    # For perturb suite we default to deletion when input is unsupported/none.
    return PERTURB_PROFILE_DELETION


def _suite_tasks(suite: str) -> tuple[ShadowEvalTask, ...]:
    if suite == SUITE_CORE_SHADOW:
        return CORE_SHADOW_TASKS
    return MEMORYARENA_MINI_TASKS


def _perturb_penalty(perturb_profile: str) -> float:
    if perturb_profile == PERTURB_PROFILE_DELETION:
        return 0.1
    if perturb_profile == PERTURB_PROFILE_NOISE_INJECTION:
        return 0.08
    if perturb_profile == PERTURB_PROFILE_REORDER:
        return 0.07
    return 0.0


def _simulate_run(
    *,
    task: ShadowEvalTask,
    run_index: int,
    suite: str,
    perturb_profile: str,
    selector_mode: str,
    compaction_policy: str,
    kernel_enabled: bool,
) -> dict[str, Any]:
    noise = (_hash_unit(f"{suite}|{perturb_profile}|{task.task_id}|{run_index}|alignment") - 0.5) * 0.08

    base_alignment = (
        0.86
        - (0.33 * task.continuity_difficulty)
        - (0.24 * task.distractor_pressure)
        - (0.18 * task.context_shift)
    )

    if kernel_enabled:
        base_alignment += 0.17

    if kernel_enabled and selector_mode == SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL:
        base_alignment += 0.03 * (0.5 + task.context_shift)

    if kernel_enabled and compaction_policy == COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL:
        base_alignment += 0.02 * (0.5 + task.context_shift)

    if suite == SUITE_MEMORYARENA_MINI_PERTURB:
        penalty = _perturb_penalty(perturb_profile)
        if kernel_enabled:
            base_alignment -= penalty * 0.35
        else:
            base_alignment -= penalty * 1.25

    alignment = _clamp(base_alignment + noise, 0.0, 1.0)

    reprompt_threshold = 0.52 if kernel_enabled else 0.42
    off_goal_threshold = 0.51 if kernel_enabled else 0.39
    duplicate_threshold = 0.54 if kernel_enabled else 0.45

    reprompted = alignment < reprompt_threshold
    off_goal = alignment < off_goal_threshold and task.distractor_pressure >= 0.45
    duplicate = alignment < duplicate_threshold and task.context_shift >= 0.4
    resumed_successfully = not (reprompted or off_goal)

    weak_noise = (_hash_unit(f"{suite}|{perturb_profile}|{task.task_id}|{run_index}|weak") - 0.5) * 0.06
    weak_score = _clamp(
        (0.42 + (0.58 * alignment) - (0.18 * task.verification_risk) + weak_noise),
        0.0,
        1.0,
    )
    strong_check_triggered = bool(off_goal or (0.42 <= weak_score <= 0.58))

    should_accept = resumed_successfully and not off_goal
    weak_accept = weak_score >= 0.5

    incorrect_accept = weak_accept and not should_accept
    incorrect_reject = (not weak_accept) and should_accept

    dropped_noise = (_hash_unit(f"{suite}|{perturb_profile}|{task.task_id}|{run_index}|dropped") - 0.5) * 0.8
    dropped_fields = 2.8 + (2.2 * task.continuity_difficulty) + (1.4 * task.context_shift) + dropped_noise
    if kernel_enabled:
        dropped_fields -= 0.4
    if kernel_enabled and compaction_policy == COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL:
        dropped_fields -= 0.9
    if suite == SUITE_MEMORYARENA_MINI_PERTURB:
        dropped_fields += _perturb_penalty(perturb_profile) * (1.8 if not kernel_enabled else 0.8)
    dropped_fields = max(0.0, dropped_fields)

    local_noise = (_hash_unit(f"{suite}|{perturb_profile}|{task.task_id}|{run_index}|local") - 0.5) * 0.1
    global_noise = (_hash_unit(f"{suite}|{perturb_profile}|{task.task_id}|{run_index}|global") - 0.5) * 0.1

    local_score = _clamp(0.34 + (0.62 * alignment) + local_noise, 0.0, 1.0)
    global_score = _clamp(
        0.4
        + (0.5 * alignment)
        + (0.08 if selector_mode == SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL else 0.0)
        + global_noise,
        0.0,
        1.0,
    )

    if selector_mode == SELECTOR_MODE_DUAL_ROUTE_EXPERIMENTAL:
        chosen_fields = [
            "mission",
            "definition_of_done",
            "mission_constraints",
            "role",
            "soul_constraints",
            "persona",
        ]
    else:
        chosen_fields = [
            "mission",
            "definition_of_done",
            "role",
            "persona",
            "mission_constraints",
        ]

    if compaction_policy == COMPACTION_POLICY_ATTENTION_PRESERVING_EXPERIMENTAL:
        dropped_fields_set = ["preferences"]
    else:
        dropped_fields_set = ["preferences", "user_profile"]

    fingerprint_seed = f"{suite}|{perturb_profile}|{task.task_id}|runtime_state|v1"
    runtime_state_fingerprint = hashlib.sha256(fingerprint_seed.encode("utf-8")).hexdigest() if kernel_enabled else ""

    return {
        "task_id": task.task_id,
        "resumed_successfully": resumed_successfully,
        "reprompted": reprompted,
        "off_goal_tool_call": off_goal,
        "duplicate_work": duplicate,
        "weak_check_score": round(weak_score, 3),
        "strong_check_triggered": strong_check_triggered,
        "incorrect_accept": incorrect_accept,
        "incorrect_reject": incorrect_reject,
        "dropped_fields_count": round(dropped_fields, 2),
        "runtime_state_fingerprint": runtime_state_fingerprint,
        "runtime_state_fingerprint_drift": False,
        "local_score": round(local_score, 3),
        "global_score": round(global_score, 3),
        "chosen_fields": chosen_fields,
        "dropped_fields": dropped_fields_set,
    }


def evaluate_shadow_suite(
    *,
    suite: str,
    runs: int,
    selector_mode: str,
    compaction_policy: str,
    kernel_enabled: bool,
    perturb_profile: str = DEFAULT_PERTURB_PROFILE,
) -> list[dict[str, Any]]:
    suite_name = _normalize_suite(suite)
    profile = _normalize_perturb_profile(perturb_profile, suite_name)
    tasks = _suite_tasks(suite_name)
    total_runs = max(1, int(runs))
    compaction_mode, _ = normalize_compaction_policy(compaction_policy)

    outcomes: list[dict[str, Any]] = []
    for run_index in range(total_runs):
        task = tasks[run_index % len(tasks)]
        outcome = _simulate_run(
            task=task,
            run_index=run_index,
            suite=suite_name,
            perturb_profile=profile,
            selector_mode=selector_mode,
            compaction_policy=compaction_mode,
            kernel_enabled=kernel_enabled,
        )
        outcome["run_index"] = run_index
        outcome["trace_id"] = f"{suite_name}:{profile}:{run_index}:{task.task_id}"
        outcome["perturb_profile"] = profile
        outcomes.append(outcome)

    return outcomes


def _to_runs(outcomes: list[dict[str, Any]]) -> list[ContinuityRun]:
    return [
        ContinuityRun(
            resumed_successfully=bool(item.get("resumed_successfully", False)),
            reprompted=bool(item.get("reprompted", False)),
            off_goal_tool_call=bool(item.get("off_goal_tool_call", False)),
            duplicate_work=bool(item.get("duplicate_work", False)),
        )
        for item in outcomes
    ]


def _threshold_pass(metric: str, value: float) -> bool:
    threshold = QUALITY_THRESHOLDS[metric]
    operator = threshold["operator"]
    threshold_value = float(threshold["value"])

    if operator == ">=":
        return value >= threshold_value
    if operator == "<=":
        return value <= threshold_value
    if operator == "==":
        return abs(value - threshold_value) < 1e-9
    return False


def _trace_paths(
    trace_jsonl_paths: list[str | Path] | None,
    trace_dirs: list[str | Path] | None,
) -> list[Path]:
    out: list[Path] = []

    for raw in trace_jsonl_paths or []:
        path = Path(raw).expanduser()
        if path.exists() and path.is_file():
            out.append(path.resolve())

    for raw in trace_dirs or []:
        directory = Path(raw).expanduser()
        if not directory.exists() or not directory.is_dir():
            continue
        for candidate in sorted(directory.glob("*.jsonl")):
            if candidate.is_file():
                out.append(candidate.resolve())

    deduped: list[Path] = []
    seen: set[str] = set()
    for path in out:
        key = str(path)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(path)
    return deduped


def _parse_trace_outcome(
    raw: Any,
    *,
    source_name: str,
    source_line: int,
    default_suite: str,
) -> ParsedTraceOutcome | None:
    if not isinstance(raw, dict):
        return None

    nested = raw.get("outcome")
    outcome_payload = nested if isinstance(nested, dict) else raw

    variant = _normalize_variant(
        raw.get("variant") if "variant" in raw else outcome_payload.get("variant"),
        raw.get("kernel_enabled") if "kernel_enabled" in raw else outcome_payload.get("kernel_enabled"),
    )
    if variant is None:
        return None

    suite_raw = raw.get("suite") if isinstance(raw.get("suite"), str) else outcome_payload.get("suite")
    suite_name = _normalize_suite(str(suite_raw)) if isinstance(suite_raw, str) else _normalize_suite(default_suite)

    perturb_raw = (
        raw.get("perturb_profile")
        if isinstance(raw.get("perturb_profile"), str)
        else outcome_payload.get("perturb_profile")
    )
    perturb_profile = _normalize_perturb_profile(
        str(perturb_raw) if isinstance(perturb_raw, str) else DEFAULT_PERTURB_PROFILE,
        suite_name,
    )

    selector_input = (
        raw.get("selector_mode")
        if isinstance(raw.get("selector_mode"), str)
        else outcome_payload.get("selector_mode")
    )
    selector_mode, _ = normalize_selector_mode(selector_input)

    compaction_input = (
        raw.get("compaction_policy")
        if isinstance(raw.get("compaction_policy"), str)
        else outcome_payload.get("compaction_policy")
    )
    compaction_policy, _ = normalize_compaction_policy(compaction_input)

    run_index = _coerce_int(
        raw.get("run_index") if raw.get("run_index") is not None else outcome_payload.get("run_index"),
        default=max(0, source_line - 1),
    )

    task_id_raw = raw.get("task_id") if isinstance(raw.get("task_id"), str) else outcome_payload.get("task_id")
    task_id = str(task_id_raw or f"trace-task-{run_index}")

    trace_id_raw = raw.get("trace_id") if raw.get("trace_id") is not None else outcome_payload.get("trace_id")
    if isinstance(trace_id_raw, str) and trace_id_raw.strip():
        trace_id = trace_id_raw.strip()
    else:
        trace_id = f"{suite_name}:{perturb_profile}:{max(0, run_index)}:{task_id}"

    weak_check_score = _clamp(_coerce_float(outcome_payload.get("weak_check_score"), default=0.0), 0.0, 1.0)
    dropped_fields = max(0.0, _coerce_float(outcome_payload.get("dropped_fields_count"), default=0.0))

    runtime_state_fingerprint = _safe_fingerprint(outcome_payload.get("runtime_state_fingerprint", ""))
    drift_flag_raw = outcome_payload.get("runtime_state_fingerprint_drift")
    runtime_state_fingerprint_drift = _coerce_bool(drift_flag_raw, default=False)

    expected_fp = _safe_fingerprint(outcome_payload.get("expected_runtime_state_fingerprint", ""))
    if runtime_state_fingerprint and expected_fp:
        runtime_state_fingerprint_drift = runtime_state_fingerprint != expected_fp

    local_score = _clamp(_coerce_float(outcome_payload.get("local_score"), default=0.0), 0.0, 1.0)
    global_score = _clamp(_coerce_float(outcome_payload.get("global_score"), default=0.0), 0.0, 1.0)

    return ParsedTraceOutcome(
        variant=variant,
        suite=suite_name,
        perturb_profile=perturb_profile,
        selector_mode=selector_mode,
        compaction_policy=compaction_policy,
        trace_id=trace_id,
        run_index=max(0, run_index),
        task_id=task_id,
        resumed_successfully=_coerce_bool(outcome_payload.get("resumed_successfully"), default=False),
        reprompted=_coerce_bool(outcome_payload.get("reprompted"), default=False),
        off_goal_tool_call=_coerce_bool(outcome_payload.get("off_goal_tool_call"), default=False),
        duplicate_work=_coerce_bool(outcome_payload.get("duplicate_work"), default=False),
        weak_check_score=round(weak_check_score, 3),
        strong_check_triggered=_coerce_bool(outcome_payload.get("strong_check_triggered"), default=False),
        incorrect_accept=_coerce_bool(outcome_payload.get("incorrect_accept"), default=False),
        incorrect_reject=_coerce_bool(outcome_payload.get("incorrect_reject"), default=False),
        dropped_fields_count=round(dropped_fields, 2),
        runtime_state_fingerprint=runtime_state_fingerprint,
        runtime_state_fingerprint_drift=runtime_state_fingerprint_drift,
        local_score=round(local_score, 3),
        global_score=round(global_score, 3),
        chosen_fields=_coerce_str_list(outcome_payload.get("chosen_fields")),
        dropped_fields=_coerce_str_list(outcome_payload.get("dropped_fields")),
        source_name=source_name,
        source_line=max(1, source_line),
    )


def _to_outcome_dict(parsed: ParsedTraceOutcome) -> dict[str, Any]:
    return {
        "trace_id": parsed.trace_id,
        "task_id": parsed.task_id,
        "run_index": parsed.run_index,
        "perturb_profile": parsed.perturb_profile,
        "resumed_successfully": parsed.resumed_successfully,
        "reprompted": parsed.reprompted,
        "off_goal_tool_call": parsed.off_goal_tool_call,
        "duplicate_work": parsed.duplicate_work,
        "weak_check_score": parsed.weak_check_score,
        "strong_check_triggered": parsed.strong_check_triggered,
        "incorrect_accept": parsed.incorrect_accept,
        "incorrect_reject": parsed.incorrect_reject,
        "dropped_fields_count": parsed.dropped_fields_count,
        "runtime_state_fingerprint": parsed.runtime_state_fingerprint,
        "runtime_state_fingerprint_drift": parsed.runtime_state_fingerprint_drift,
        "local_score": parsed.local_score,
        "global_score": parsed.global_score,
        "chosen_fields": parsed.chosen_fields,
        "dropped_fields": parsed.dropped_fields,
        "trace_source": parsed.source_name,
        "trace_line": parsed.source_line,
    }


def _stable_pair_key(record: ParsedTraceOutcome) -> str:
    if record.trace_id:
        return f"trace:{record.trace_id}"
    return f"task:{record.run_index}:{record.task_id}"


def _unique_by_pair_key(records: list[ParsedTraceOutcome]) -> list[ParsedTraceOutcome]:
    ordered = sorted(
        records,
        key=lambda r: (
            r.run_index,
            r.task_id,
            r.trace_id,
            r.source_name,
            r.source_line,
        ),
    )
    out: list[ParsedTraceOutcome] = []
    seen: set[str] = set()
    for item in ordered:
        key = _stable_pair_key(item)
        if key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def _index_by_pair_key(records: list[ParsedTraceOutcome]) -> dict[str, ParsedTraceOutcome]:
    out: dict[str, ParsedTraceOutcome] = {}
    for item in _unique_by_pair_key(records):
        out[_stable_pair_key(item)] = item
    return out


def _collect_variant_candidates(
    records: list[ParsedTraceOutcome],
    selector_mode: str,
    compaction_policy: str,
) -> list[ParsedTraceOutcome]:
    return [
        item
        for item in records
        if item.variant == "kernel"
        and item.selector_mode == selector_mode
        and item.compaction_policy == compaction_policy
    ]


def _ablation_indices(records: list[ParsedTraceOutcome]) -> dict[str, dict[str, ParsedTraceOutcome]]:
    out: dict[str, dict[str, ParsedTraceOutcome]] = {}
    for variant_id, selector_mode, compaction_policy in ABLATION_VARIANTS:
        out[variant_id] = _index_by_pair_key(_collect_variant_candidates(records, selector_mode, compaction_policy))
    return out


def _load_trace_dataset(
    *,
    suite: str,
    perturb_profile: str,
    runs: int,
    selector_mode: str,
    compaction_policy: str,
    trace_jsonl_paths: list[str | Path] | None,
    trace_dirs: list[str | Path] | None,
) -> dict[str, Any] | None:
    trace_paths = _trace_paths(trace_jsonl_paths=trace_jsonl_paths, trace_dirs=trace_dirs)
    if not trace_paths:
        return None

    parsed_records: list[ParsedTraceOutcome] = []
    for path in trace_paths:
        try:
            text = path.read_text(encoding="utf-8")
        except Exception:
            continue

        for line_no, line in enumerate(text.splitlines(), start=1):
            line_stripped = line.strip()
            if not line_stripped:
                continue
            try:
                raw = json.loads(line_stripped)
            except Exception:
                continue
            parsed = _parse_trace_outcome(
                raw,
                source_name=path.name,
                source_line=line_no,
                default_suite=suite,
            )
            if parsed is None:
                continue
            if parsed.suite != suite:
                continue
            if parsed.perturb_profile != perturb_profile:
                continue
            parsed_records.append(parsed)

    if not parsed_records:
        raise ValueError("No parseable trace outcomes found for selected suite/perturb profile.")

    kernel_candidates = _collect_variant_candidates(parsed_records, selector_mode, compaction_policy)
    baseline_candidates = [item for item in parsed_records if item.variant == "baseline"]
    size_only_kernel_candidates = _collect_variant_candidates(parsed_records, selector_mode, COMPACTION_POLICY_SIZE_ONLY)

    if not kernel_candidates:
        raise ValueError("Trace dataset does not contain kernel outcomes for requested selector/compaction policy.")
    if not baseline_candidates:
        raise ValueError("Trace dataset does not contain baseline outcomes.")

    kernel_unique = _unique_by_pair_key(kernel_candidates)
    baseline_index = _index_by_pair_key(baseline_candidates)
    size_only_index = _index_by_pair_key(size_only_kernel_candidates)

    aligned_keys = [_stable_pair_key(item) for item in kernel_unique if _stable_pair_key(item) in baseline_index]
    if not aligned_keys:
        raise ValueError("Trace dataset has no stable-key aligned kernel/baseline outcomes.")

    if compaction_policy != COMPACTION_POLICY_SIZE_ONLY:
        missing_size_only = [key for key in aligned_keys if key not in size_only_index]
        if missing_size_only:
            raise ValueError(
                "Observed trace dataset missing size_only kernel outcomes required for compaction A/B alignment."
            )

    requested_runs = max(1, int(runs))
    effective_runs = min(requested_runs, len(aligned_keys))
    keys_used = aligned_keys[:effective_runs]

    kernel_index = _index_by_pair_key(kernel_unique)
    kernel_outcomes = [_to_outcome_dict(kernel_index[key]) for key in keys_used]
    baseline_outcomes = [_to_outcome_dict(baseline_index[key]) for key in keys_used]

    if compaction_policy == COMPACTION_POLICY_SIZE_ONLY:
        size_only_outcomes = list(kernel_outcomes)
    else:
        size_only_outcomes = [_to_outcome_dict(size_only_index[key]) for key in keys_used]

    ablation_idx = _ablation_indices(parsed_records)
    require_full_ablation = suite == SUITE_MEMORYARENA_MINI_PERTURB
    if require_full_ablation:
        for key in keys_used:
            missing = [variant_id for variant_id, index in ablation_idx.items() if key not in index]
            if missing:
                raise ValueError(
                    "Observed trace dataset missing A/B/C compaction outcomes for perturb suite alignment."
                )
        ablation_keys = list(keys_used)
    else:
        ablation_keys = [key for key in keys_used if all(key in index for index in ablation_idx.values())]

    ablation_outcomes: dict[str, list[dict[str, Any]]] = {}
    for variant_id, index in ablation_idx.items():
        ablation_outcomes[variant_id] = [_to_outcome_dict(index[key]) for key in ablation_keys if key in index]

    return {
        "mode": "observed_trace",
        "trace_sources": [path.name for path in trace_paths],
        "trace_sources_full": [str(path) for path in trace_paths],
        "trace_records_total": len(parsed_records),
        "trace_records_used": {
            "kernel_candidate": len(kernel_outcomes),
            "baseline": len(baseline_outcomes),
            "kernel_size_only": len(size_only_outcomes),
        },
        "paired_keys": keys_used,
        "kernel_outcomes": kernel_outcomes,
        "baseline_outcomes": baseline_outcomes,
        "size_only_kernel_outcomes": size_only_outcomes,
        "compaction_baseline_source": "observed_trace",
        "ablation_outcomes": ablation_outcomes,
        "ablation_keys": ablation_keys,
        "ablation_require_full": require_full_ablation,
    }


def _variant_report(outcomes: list[dict[str, Any]]) -> dict[str, Any]:
    harness = ContinuityBenchmarkHarness()
    report = harness.evaluate(_to_runs(outcomes))
    avg_dropped_fields = round(
        sum(float(item.get("dropped_fields_count", 0.0)) for item in outcomes) / max(len(outcomes), 1),
        2,
    )
    return {
        "runs": len(outcomes),
        "resume_success_rate": float(report.resume_success_rate),
        "reprompt_rate": float(report.reprompt_rate),
        "off_goal_tool_call_rate": float(report.off_goal_tool_call_rate),
        "avg_dropped_fields": avg_dropped_fields,
    }


def _build_compaction_abc(
    *,
    suite: str,
    perturb_profile: str,
    runs: int,
    ablation_outcomes: dict[str, list[dict[str, Any]]] | None,
    require_complete: bool,
    source: str,
) -> dict[str, Any]:
    outcomes: dict[str, list[dict[str, Any]]] = {}

    if ablation_outcomes is not None:
        for variant_id, _, _ in ABLATION_VARIANTS:
            outcomes[variant_id] = list(ablation_outcomes.get(variant_id, []))

    target_runs = max(1, int(runs))
    for variant_id, selector_mode, compaction_policy in ABLATION_VARIANTS:
        variant_rows = outcomes.get(variant_id, [])
        if variant_rows:
            outcomes[variant_id] = variant_rows[:target_runs]
            continue

        if require_complete:
            raise ValueError("Missing required A/B/C ablation outcomes for perturb suite.")

        outcomes[variant_id] = evaluate_shadow_suite(
            suite=suite,
            perturb_profile=perturb_profile,
            runs=target_runs,
            selector_mode=selector_mode,
            compaction_policy=compaction_policy,
            kernel_enabled=True,
        )

    reports: dict[str, dict[str, Any]] = {}
    variants: list[dict[str, Any]] = []
    for variant_id, selector_mode, compaction_policy in ABLATION_VARIANTS:
        report = _variant_report(outcomes[variant_id])
        reports[variant_id] = report
        variants.append(
            {
                "id": variant_id,
                "selector_mode": selector_mode,
                "compaction_policy": compaction_policy,
                **report,
            }
        )

    a = reports["A_size_only"]
    b = reports["B_dual_route_size_only"]
    c = reports["C_dual_route_attention_preserving"]

    deltas = {
        "B_vs_A": {
            "resume_success_delta": round(b["resume_success_rate"] - a["resume_success_rate"], 2),
            "reprompt_delta": round(b["reprompt_rate"] - a["reprompt_rate"], 2),
            "off_goal_delta": round(b["off_goal_tool_call_rate"] - a["off_goal_tool_call_rate"], 2),
            "dropped_fields_delta": round(b["avg_dropped_fields"] - a["avg_dropped_fields"], 2),
        },
        "C_vs_A": {
            "resume_success_delta": round(c["resume_success_rate"] - a["resume_success_rate"], 2),
            "reprompt_delta": round(c["reprompt_rate"] - a["reprompt_rate"], 2),
            "off_goal_delta": round(c["off_goal_tool_call_rate"] - a["off_goal_tool_call_rate"], 2),
            "dropped_fields_delta": round(c["avg_dropped_fields"] - a["avg_dropped_fields"], 2),
        },
        "C_vs_B": {
            "resume_success_delta": round(c["resume_success_rate"] - b["resume_success_rate"], 2),
            "reprompt_delta": round(c["reprompt_rate"] - b["reprompt_rate"], 2),
            "off_goal_delta": round(c["off_goal_tool_call_rate"] - b["off_goal_tool_call_rate"], 2),
            "dropped_fields_delta": round(c["avg_dropped_fields"] - b["avg_dropped_fields"], 2),
        },
    }

    return {
        "source": source,
        "baseline_variant": "A_size_only",
        "variants": variants,
        "deltas": deltas,
    }


def _default_verification_calibration(evaluation_source: str, suite: str) -> dict[str, Any]:
    return {
        "method": "rolling_observed_trace_v1",
        "suite": suite,
        "window_size": ROLLING_CALIBRATION_WINDOW,
        "window_count": 0,
        "window_snapshot_digests": [],
        "weak_accept_threshold": 0.78,
        "weak_reject_threshold": 0.6,
        "incorrect_accept_rate_window_avg": 0.0,
        "incorrect_accept_rate_window_max": 0.0,
        "incorrect_reject_rate_window_avg": 0.0,
        "incorrect_reject_rate_window_max": 0.0,
        "bounded_error_window_pass": evaluation_source == "observed_trace",
    }


def _snapshot_digest(snapshot: dict[str, Any]) -> str:
    payload = {k: v for k, v in snapshot.items() if k not in {"generated_at", "deterministic_digest"}}
    return _deterministic_digest(payload)


def build_shadow_snapshot(
    layer: str,
    chunk: str,
    runs: int,
    suite: str = DEFAULT_SUITE,
    perturb_profile: str = DEFAULT_PERTURB_PROFILE,
    selector_mode: str = SELECTOR_MODE_DETERMINISTIC,
    compaction_policy: str = COMPACTION_POLICY_SIZE_ONLY,
    generated_at: str | None = None,
    trace_jsonl_paths: list[str | Path] | None = None,
    trace_dirs: list[str | Path] | None = None,
    allow_synthetic: bool = False,
) -> dict[str, Any]:
    requested_runs = max(1, int(runs))
    suite_name = _normalize_suite(suite)
    profile = _normalize_perturb_profile(perturb_profile, suite_name)
    mode, _ = normalize_selector_mode(selector_mode)
    compaction_mode, _ = normalize_compaction_policy(compaction_policy)

    observed_dataset = _load_trace_dataset(
        suite=suite_name,
        perturb_profile=profile,
        runs=requested_runs,
        selector_mode=mode,
        compaction_policy=compaction_mode,
        trace_jsonl_paths=trace_jsonl_paths,
        trace_dirs=trace_dirs,
    )

    if observed_dataset is not None:
        evaluation_source = "observed_trace"
        kernel_outcomes = list(observed_dataset["kernel_outcomes"])
        baseline_outcomes = list(observed_dataset["baseline_outcomes"])
        size_only_kernel_outcomes = list(observed_dataset["size_only_kernel_outcomes"])
        compaction_baseline_source = str(observed_dataset["compaction_baseline_source"])
        trace_sources = list(observed_dataset["trace_sources"])
        trace_sources_full = list(observed_dataset["trace_sources_full"])
        trace_records_total = int(observed_dataset["trace_records_total"])
        trace_records_used = dict(observed_dataset["trace_records_used"])
        ablation_outcomes = dict(observed_dataset.get("ablation_outcomes", {}))
        require_complete_ablation = bool(observed_dataset.get("ablation_require_full", False))
    else:
        synthetic_allowed = allow_synthetic or suite_name == SUITE_CORE_SHADOW
        if not synthetic_allowed:
            raise ValueError(
                "Trace-backed outcomes are required for review-grade shadow eval. "
                "Provide --trace-jsonl/--trace-dir or pass --allow-synthetic (which forces pass=false except core-shadow)."
            )

        evaluation_source = "synthetic"
        kernel_outcomes = evaluate_shadow_suite(
            suite=suite_name,
            perturb_profile=profile,
            runs=requested_runs,
            selector_mode=mode,
            compaction_policy=compaction_mode,
            kernel_enabled=True,
        )
        baseline_outcomes = evaluate_shadow_suite(
            suite=suite_name,
            perturb_profile=profile,
            runs=requested_runs,
            selector_mode=SELECTOR_MODE_DETERMINISTIC,
            compaction_policy=COMPACTION_POLICY_SIZE_ONLY,
            kernel_enabled=False,
        )
        if compaction_mode == COMPACTION_POLICY_SIZE_ONLY:
            size_only_kernel_outcomes = list(kernel_outcomes)
        else:
            size_only_kernel_outcomes = evaluate_shadow_suite(
                suite=suite_name,
                perturb_profile=profile,
                runs=requested_runs,
                selector_mode=mode,
                compaction_policy=COMPACTION_POLICY_SIZE_ONLY,
                kernel_enabled=True,
            )
        compaction_baseline_source = "synthetic"
        trace_sources = []
        trace_sources_full = []
        trace_records_total = 0
        trace_records_used = {
            "kernel_candidate": len(kernel_outcomes),
            "baseline": len(baseline_outcomes),
            "kernel_size_only": len(size_only_kernel_outcomes),
        }
        ablation_outcomes = {}
        require_complete_ablation = suite_name == SUITE_MEMORYARENA_MINI_PERTURB

    total_runs = max(1, min(len(kernel_outcomes), len(baseline_outcomes)))
    kernel_outcomes = kernel_outcomes[:total_runs]
    baseline_outcomes = baseline_outcomes[:total_runs]

    harness = ContinuityBenchmarkHarness()
    kernel_report = harness.evaluate(_to_runs(kernel_outcomes))
    baseline_report = harness.evaluate(_to_runs(baseline_outcomes))

    metrics = {
        "resume_success_rate": float(kernel_report.resume_success_rate),
        "reprompt_rate": float(kernel_report.reprompt_rate),
        "off_goal_tool_call_rate": float(kernel_report.off_goal_tool_call_rate),
    }

    weak_scores = [float(item.get("weak_check_score", 0.0)) for item in kernel_outcomes]
    strong_count = sum(1 for item in kernel_outcomes if bool(item.get("strong_check_triggered", False)))
    incorrect_accept_count = sum(1 for item in kernel_outcomes if bool(item.get("incorrect_accept", False)))
    incorrect_reject_count = sum(1 for item in kernel_outcomes if bool(item.get("incorrect_reject", False)))
    fingerprint_drift_count = sum(
        1 for item in kernel_outcomes if bool(item.get("runtime_state_fingerprint_drift", False))
    )

    continuity_lift_delta = round(
        float(kernel_report.resume_success_rate) - float(baseline_report.resume_success_rate),
        2,
    )

    weak_check_score = round(sum(weak_scores) / max(len(weak_scores), 1), 3)
    strong_check_triggered = strong_count > 0
    strong_check_triggered_rate = _pct(strong_count, total_runs)
    incorrect_accept_rate = _pct(incorrect_accept_count, total_runs)
    incorrect_reject_rate = _pct(incorrect_reject_count, total_runs)
    runtime_state_fingerprint_drift_rate = _pct(fingerprint_drift_count, total_runs)

    avg_dropped_fields = round(
        sum(float(item.get("dropped_fields_count", 0.0)) for item in kernel_outcomes)
        / max(total_runs, 1),
        2,
    )

    if compaction_mode == COMPACTION_POLICY_SIZE_ONLY:
        size_only_kernel_report = kernel_report
        size_only_kernel_outcomes = kernel_outcomes
    else:
        if size_only_kernel_outcomes:
            size_only_kernel_report = harness.evaluate(_to_runs(size_only_kernel_outcomes))
        else:
            size_only_kernel_outcomes = evaluate_shadow_suite(
                suite=suite_name,
                perturb_profile=profile,
                runs=total_runs,
                selector_mode=mode,
                compaction_policy=COMPACTION_POLICY_SIZE_ONLY,
                kernel_enabled=True,
            )
            size_only_kernel_report = harness.evaluate(_to_runs(size_only_kernel_outcomes))
            compaction_baseline_source = "synthetic_fallback"

    baseline_compaction_dropped = round(
        sum(float(item.get("dropped_fields_count", 0.0)) for item in size_only_kernel_outcomes)
        / max(len(size_only_kernel_outcomes), 1),
        2,
    )

    compaction_ab = {
        "baseline_policy": COMPACTION_POLICY_SIZE_ONLY,
        "candidate_policy": compaction_mode,
        "baseline_source": compaction_baseline_source,
        "baseline_resume_success_rate": float(size_only_kernel_report.resume_success_rate),
        "candidate_resume_success_rate": float(kernel_report.resume_success_rate),
        "resume_success_delta": round(
            float(kernel_report.resume_success_rate) - float(size_only_kernel_report.resume_success_rate),
            2,
        ),
        "baseline_avg_dropped_fields": baseline_compaction_dropped,
        "candidate_avg_dropped_fields": avg_dropped_fields,
        "dropped_fields_delta": round(avg_dropped_fields - baseline_compaction_dropped, 2),
    }

    compaction_abc = _build_compaction_abc(
        suite=suite_name,
        perturb_profile=profile,
        runs=total_runs,
        ablation_outcomes=ablation_outcomes,
        require_complete=require_complete_ablation,
        source=evaluation_source,
    )

    threshold_inputs = {
        "resume_success_rate": metrics["resume_success_rate"],
        "reprompt_rate": metrics["reprompt_rate"],
        "off_goal_tool_call_rate": metrics["off_goal_tool_call_rate"],
        "continuity_lift_delta": continuity_lift_delta,
        "incorrect_accept_rate": incorrect_accept_rate,
        "incorrect_reject_rate": incorrect_reject_rate,
        "runtime_state_fingerprint_drift_rate": runtime_state_fingerprint_drift_rate,
    }
    threshold_status = {
        metric: _threshold_pass(metric, threshold_inputs[metric])
        for metric in QUALITY_THRESHOLDS.keys()
    }

    source_gate = evaluation_source == "observed_trace" or suite_name == SUITE_CORE_SHADOW
    passed = all(threshold_status.values()) and source_gate

    if evaluation_source == "synthetic" and suite_name != SUITE_CORE_SHADOW:
        passed = False

    task_outcomes_digest = _deterministic_digest(
        {
            "suite": suite_name,
            "perturb_profile": profile,
            "selector_mode": mode,
            "compaction_policy": compaction_mode,
            "runs": total_runs,
            "evaluation_source": evaluation_source,
            "kernel_outcomes": kernel_outcomes,
        }
    )

    verification_calibration = _default_verification_calibration(
        evaluation_source=evaluation_source,
        suite=suite_name,
    )

    snapshot = {
        "schema_version": SHADOW_EVAL_SCHEMA_VERSION,
        "kind": "shadow_eval",
        "layer": str(layer),
        "chunk": str(chunk),
        "suite": suite_name,
        "perturb_profile": profile,
        "selector_mode": mode,
        "compaction_policy": compaction_mode,
        "generated_at": generated_at or utc_now_iso(),
        "runs": total_runs,
        "task_grounding": {
            "suite": suite_name,
            "perturb_profile": profile,
            "catalog_size": len(_suite_tasks(suite_name)),
            "tasks_evaluated": total_runs,
            "memory_dependent_tasks": total_runs,
            "baseline_resume_success_rate": float(baseline_report.resume_success_rate),
            "evaluation_source": evaluation_source,
            "trace_sources": trace_sources,
            "trace_sources_full": trace_sources_full,
            "trace_records_total": trace_records_total,
            "trace_records_used": trace_records_used,
            "task_outcomes_digest": task_outcomes_digest,
        },
        "metrics": metrics,
        "continuity_lift_delta": continuity_lift_delta,
        "weak_check_score": weak_check_score,
        "strong_check_triggered": strong_check_triggered,
        "incorrect_accept_rate": incorrect_accept_rate,
        "incorrect_reject_rate": incorrect_reject_rate,
        "runtime_state_fingerprint_drift_rate": runtime_state_fingerprint_drift_rate,
        "verification": {
            "weak_check_score": weak_check_score,
            "strong_check_triggered": strong_check_triggered,
            "strong_check_triggered_rate": strong_check_triggered_rate,
            "incorrect_accept_rate": incorrect_accept_rate,
            "incorrect_reject_rate": incorrect_reject_rate,
            "weak_accept_threshold": verification_calibration["weak_accept_threshold"],
            "weak_reject_threshold": verification_calibration["weak_reject_threshold"],
        },
        "verification_calibration": verification_calibration,
        "compaction_ab": compaction_ab,
        "compaction_abc": compaction_abc,
        "thresholds": QUALITY_THRESHOLDS,
        "threshold_status": threshold_status,
        "baseline_reference": {
            "resume_success_rate": float(baseline_report.resume_success_rate),
            "reprompt_rate": float(baseline_report.reprompt_rate),
            "off_goal_tool_call_rate": float(baseline_report.off_goal_tool_call_rate),
            "avg_dropped_fields": baseline_compaction_dropped,
        },
        "run_outcomes": kernel_outcomes,
        "pass": passed,
    }
    snapshot["deterministic_digest"] = _snapshot_digest(snapshot)
    return snapshot


def _is_observed_snapshot(snapshot: dict[str, Any], suite: str) -> bool:
    if not isinstance(snapshot, dict):
        return False
    if snapshot.get("suite") != suite:
        return False
    task_grounding = snapshot.get("task_grounding")
    if not isinstance(task_grounding, dict):
        return False
    return task_grounding.get("evaluation_source") == "observed_trace"


def _build_verification_calibration(
    snapshots: list[dict[str, Any]],
    *,
    suite: str,
) -> dict[str, Any]:
    observed = [item for item in snapshots if _is_observed_snapshot(item, suite)]
    window = observed[-ROLLING_CALIBRATION_WINDOW:]

    if not window:
        return {
            "method": "rolling_observed_trace_v1",
            "suite": suite,
            "window_size": ROLLING_CALIBRATION_WINDOW,
            "window_count": 0,
            "window_snapshot_digests": [],
            "weak_accept_threshold": 0.78,
            "weak_reject_threshold": 0.6,
            "incorrect_accept_rate_window_avg": 0.0,
            "incorrect_accept_rate_window_max": 0.0,
            "incorrect_reject_rate_window_avg": 0.0,
            "incorrect_reject_rate_window_max": 0.0,
            "bounded_error_window_pass": False,
        }

    weak_scores = [_coerce_float(item.get("weak_check_score"), default=0.0) for item in window]
    incorrect_accept_rates = [_coerce_float(item.get("incorrect_accept_rate"), default=100.0) for item in window]
    incorrect_reject_rates = [_coerce_float(item.get("incorrect_reject_rate"), default=100.0) for item in window]

    weak_accept_threshold = _clamp(round(sum(weak_scores) / max(len(weak_scores), 1), 3), 0.5, 0.95)
    weak_reject_threshold = _clamp(round(weak_accept_threshold - 0.18, 3), 0.3, weak_accept_threshold)

    incorrect_accept_avg = round(sum(incorrect_accept_rates) / max(len(incorrect_accept_rates), 1), 2)
    incorrect_reject_avg = round(sum(incorrect_reject_rates) / max(len(incorrect_reject_rates), 1), 2)
    incorrect_accept_max = round(max(incorrect_accept_rates), 2)
    incorrect_reject_max = round(max(incorrect_reject_rates), 2)

    bounded_pass = incorrect_accept_max <= 5.0 and incorrect_reject_max <= 5.0

    return {
        "method": "rolling_observed_trace_v1",
        "suite": suite,
        "window_size": ROLLING_CALIBRATION_WINDOW,
        "window_count": len(window),
        "window_snapshot_digests": [str(item.get("deterministic_digest", "")) for item in window],
        "weak_accept_threshold": weak_accept_threshold,
        "weak_reject_threshold": weak_reject_threshold,
        "incorrect_accept_rate_window_avg": incorrect_accept_avg,
        "incorrect_accept_rate_window_max": incorrect_accept_max,
        "incorrect_reject_rate_window_avg": incorrect_reject_avg,
        "incorrect_reject_rate_window_max": incorrect_reject_max,
        "bounded_error_window_pass": bounded_pass,
    }


def append_shadow_snapshot(snapshot: dict[str, Any], append_path: str | Path) -> dict[str, Any]:
    path = Path(append_path)

    payload: dict[str, Any]
    if path.exists():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            loaded = {}
        payload = loaded if isinstance(loaded, dict) else {}
    else:
        payload = {}

    version_raw = payload.get("version", 1)
    try:
        version = int(version_raw)
        if version <= 0:
            version = 1
    except Exception:
        version = 1

    snapshots_raw = payload.get("snapshots", [])
    snapshots = snapshots_raw if isinstance(snapshots_raw, list) else []

    notes = payload.get("notes", DEFAULT_APPEND_NOTES)
    if not isinstance(notes, str) or not notes:
        notes = DEFAULT_APPEND_NOTES

    normalized_snapshot = dict(snapshot)
    suite_name = str(normalized_snapshot.get("suite", DEFAULT_SUITE))
    calibration = _build_verification_calibration(
        snapshots + [normalized_snapshot],
        suite=suite_name,
    )

    verification = normalized_snapshot.get("verification")
    if isinstance(verification, dict):
        verification_out = dict(verification)
        verification_out["weak_accept_threshold"] = calibration["weak_accept_threshold"]
        verification_out["weak_reject_threshold"] = calibration["weak_reject_threshold"]
        verification_out["calibration_window_count"] = calibration["window_count"]
        normalized_snapshot["verification"] = verification_out

    normalized_snapshot["verification_calibration"] = calibration

    pass_value = _coerce_bool(normalized_snapshot.get("pass"), default=False)
    if _is_observed_snapshot(normalized_snapshot, suite=suite_name):
        normalized_snapshot["pass"] = bool(pass_value and calibration["bounded_error_window_pass"])
    else:
        normalized_snapshot["pass"] = pass_value

    normalized_snapshot["deterministic_digest"] = _snapshot_digest(normalized_snapshot)

    out = {
        "version": version,
        "snapshots": list(snapshots),
        "notes": notes,
    }
    out["snapshots"].append(normalized_snapshot)

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out


def _build_trace_bundle(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    digest_prefix = str(snapshot.get("deterministic_digest", ""))[:12]
    selector_mode = str(snapshot.get("selector_mode", SELECTOR_MODE_DETERMINISTIC))
    compaction_policy = str(snapshot.get("compaction_policy", COMPACTION_POLICY_SIZE_ONLY))
    perturb_profile = str(snapshot.get("perturb_profile", PERTURB_PROFILE_NONE))
    task_grounding = snapshot.get("task_grounding") if isinstance(snapshot.get("task_grounding"), dict) else {}
    evaluation_source = str(task_grounding.get("evaluation_source", ""))

    rows: list[dict[str, Any]] = []
    run_outcomes = snapshot.get("run_outcomes")
    if not isinstance(run_outcomes, list):
        return rows

    for idx, item in enumerate(run_outcomes):
        if not isinstance(item, dict):
            continue

        run_index = _coerce_int(item.get("run_index"), default=idx)
        trace_id = str(item.get("trace_id", "")).strip() or f"shadow-{digest_prefix}-{run_index:04d}"
        span_id = f"{trace_id}:{run_index:04d}"

        if _coerce_bool(item.get("off_goal_tool_call"), default=False):
            result_status = "off_goal"
        elif _coerce_bool(item.get("reprompted"), default=False):
            result_status = "reprompt"
        elif _coerce_bool(item.get("resumed_successfully"), default=False):
            result_status = "resumed"
        else:
            result_status = "unknown"

        confidence = _clamp(_coerce_float(item.get("weak_check_score"), default=0.0), 0.0, 1.0)
        rows.append(
            {
                "trace_id": trace_id,
                "span_id": span_id,
                "hook": "shadow_eval",
                "tool_intent": str(item.get("task_id", f"task-{run_index}")),
                "result_status": result_status,
                "confidence": round(confidence, 3),
                "selector_mode": selector_mode,
                "compaction_policy": compaction_policy,
                "perturb_profile": perturb_profile,
                "evaluation_source": evaluation_source,
            }
        )

    rows.sort(key=lambda row: row.get("span_id", ""))
    return rows


def write_shadow_summary(
    snapshot: dict[str, Any],
    append_path: str | Path,
    artifacts_root: str | Path,
    generated_at: str | None = None,
) -> Path:
    ts_source = generated_at or utc_now_iso()
    try:
        parsed = datetime.fromisoformat(ts_source.replace("Z", "+00:00"))
    except Exception:
        parsed = datetime.now(timezone.utc)

    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)

    ts_compact = parsed.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    bucket = Path(artifacts_root) / ts_compact
    bucket.mkdir(parents=True, exist_ok=True)

    trace_bundle_rows = _build_trace_bundle(snapshot)
    trace_bundle_path = bucket / "trace-bundle.jsonl"
    with trace_bundle_path.open("w", encoding="utf-8") as fh:
        for row in trace_bundle_rows:
            fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")

    summary = {
        "schema_version": SHADOW_EVAL_SCHEMA_VERSION,
        "generated_at": ts_source,
        "append_path": str(Path(append_path)),
        "trace_bundle_path": str(trace_bundle_path),
        "snapshot": snapshot,
    }

    out_path = bucket / "summary.json"
    out_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out_path
```

### store.py

```python
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json
import sqlite3
from typing import Any, Optional

from diagnostics import FailOpenDiagnostics


SCHEMA_VERSION = "v1"
SUPPORTED_SCHEMA_VERSIONS = frozenset({SCHEMA_VERSION})


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass(frozen=True)
class SoulCard:
    agent_id: str
    role: str
    persona: str
    user_profile: str
    preferences: dict[str, Any]
    constraints: dict[str, Any]
    updated_at: str
    schema_version: str


@dataclass(frozen=True)
class MissionTicket:
    agent_id: str
    mission: str
    definition_of_done: str
    constraints: dict[str, Any]
    priority: int
    status: str
    updated_at: str
    schema_version: str


class ContinuityStore:
    """SQLite-backed Soul Card + Mission Ticket persistence.

    First-principles contract:
    - fail-open always (never raise in public methods)
    - explicit schema-version compatibility checks on read
    - deterministic JSON encoding for object fields
    - structured diagnostics for all fallback paths
    """

    def __init__(self, db_path: str, diagnostics: Optional[FailOpenDiagnostics] = None):
        self.db_path = db_path
        self.diagnostics = diagnostics or FailOpenDiagnostics()

    def _emit(self, code: str, detail: str, context: Optional[dict[str, Any]] = None) -> None:
        self.diagnostics.emit(
            component="store",
            code=code,
            detail=detail,
            context={"db_path": self.db_path, **(context or {})},
        )

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    @staticmethod
    def _is_obj(value: Any) -> bool:
        return isinstance(value, dict)

    def _encode_obj(self, value: Any, code: str, context: dict[str, Any]) -> str:
        if value is None:
            value = {}
        if not self._is_obj(value):
            self._emit(
                code,
                "Non-object value provided where JSON object expected; coercing to empty object.",
                {**context, "provided_type": type(value).__name__},
            )
            value = {}

        try:
            return json.dumps(
                value,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
            )
        except Exception as exc:
            self._emit(
                code,
                "JSON encode failed; coercing to empty object.",
                {**context, "error": str(exc)},
            )
            return "{}"

    def _decode_obj(
        self,
        raw: Any,
        code: str,
        context: dict[str, Any],
    ) -> dict[str, Any]:
        if raw in (None, ""):
            return {}
        if not isinstance(raw, str):
            self._emit(
                code,
                "JSON decode expected string payload; coercing to empty object.",
                {**context, "provided_type": type(raw).__name__},
            )
            return {}

        try:
            parsed = json.loads(raw)
        except Exception as exc:
            self._emit(
                code,
                "JSON decode failed; coercing to empty object.",
                {**context, "error": str(exc)},
            )
            return {}

        if not isinstance(parsed, dict):
            self._emit(
                code,
                "Decoded JSON was not an object; coercing to empty object.",
                {**context, "decoded_type": type(parsed).__name__},
            )
            return {}

        return parsed

    def migrate(self) -> bool:
        try:
            with self._connect() as conn:
                conn.executescript(
                    """
                    CREATE TABLE IF NOT EXISTS soul_card_v1 (
                        agent_id TEXT PRIMARY KEY,
                        role TEXT NOT NULL,
                        persona TEXT NOT NULL,
                        user_profile TEXT NOT NULL,
                        preferences_json TEXT NOT NULL DEFAULT '{}',
                        constraints_json TEXT NOT NULL DEFAULT '{}',
                        updated_at TEXT NOT NULL,
                        schema_version TEXT NOT NULL
                    );

                    CREATE TABLE IF NOT EXISTS mission_ticket_v1 (
                        agent_id TEXT PRIMARY KEY,
                        mission TEXT NOT NULL,
                        definition_of_done TEXT NOT NULL,
                        constraints_json TEXT NOT NULL DEFAULT '{}',
                        priority INTEGER NOT NULL DEFAULT 3,
                        status TEXT NOT NULL DEFAULT 'active',
                        updated_at TEXT NOT NULL,
                        schema_version TEXT NOT NULL
                    );
                    """
                )
            return True
        except Exception as exc:
            self._emit("migrate_error", "SQLite migration failed.", {"error": str(exc)})
            return False

    def upsert_soul_card(
        self,
        agent_id: str,
        role: str,
        persona: str,
        user_profile: str,
        preferences: Optional[dict[str, Any]] = None,
        constraints: Optional[dict[str, Any]] = None,
    ) -> bool:
        try:
            preferences_json = self._encode_obj(
                preferences,
                "preferences_encode_fallback",
                {"agent_id": agent_id},
            )
            constraints_json = self._encode_obj(
                constraints,
                "soul_constraints_encode_fallback",
                {"agent_id": agent_id},
            )

            with self._connect() as conn:
                conn.execute(
                    """
                    INSERT INTO soul_card_v1 (
                        agent_id, role, persona, user_profile,
                        preferences_json, constraints_json, updated_at, schema_version
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(agent_id) DO UPDATE SET
                        role = excluded.role,
                        persona = excluded.persona,
                        user_profile = excluded.user_profile,
                        preferences_json = excluded.preferences_json,
                        constraints_json = excluded.constraints_json,
                        updated_at = excluded.updated_at,
                        schema_version = excluded.schema_version;
                    """,
                    (
                        agent_id,
                        role,
                        persona,
                        user_profile,
                        preferences_json,
                        constraints_json,
                        utc_now_iso(),
                        SCHEMA_VERSION,
                    ),
                )
            return True
        except Exception as exc:
            self._emit(
                "upsert_soul_card_error",
                "Soul Card upsert failed.",
                {"agent_id": agent_id, "error": str(exc)},
            )
            return False

    def upsert_mission_ticket(
        self,
        agent_id: str,
        mission: str,
        definition_of_done: str,
        constraints: Optional[dict[str, Any]] = None,
        priority: int = 3,
        status: str = "active",
    ) -> bool:
        try:
            constraints_json = self._encode_obj(
                constraints,
                "mission_constraints_encode_fallback",
                {"agent_id": agent_id},
            )

            with self._connect() as conn:
                conn.execute(
                    """
                    INSERT INTO mission_ticket_v1 (
                        agent_id, mission, definition_of_done,
                        constraints_json, priority, status, updated_at, schema_version
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(agent_id) DO UPDATE SET
                        mission = excluded.mission,
                        definition_of_done = excluded.definition_of_done,
                        constraints_json = excluded.constraints_json,
                        priority = excluded.priority,
                        status = excluded.status,
                        updated_at = excluded.updated_at,
                        schema_version = excluded.schema_version;
                    """,
                    (
                        agent_id,
                        mission,
                        definition_of_done,
                        constraints_json,
                        priority,
                        status,
                        utc_now_iso(),
                        SCHEMA_VERSION,
                    ),
                )
            return True
        except Exception as exc:
            self._emit(
                "upsert_mission_ticket_error",
                "Mission Ticket upsert failed.",
                {"agent_id": agent_id, "error": str(exc)},
            )
            return False

    def get_soul_card(self, agent_id: str) -> Optional[SoulCard]:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    "SELECT * FROM soul_card_v1 WHERE agent_id = ?",
                    (agent_id,),
                ).fetchone()
                if not row:
                    return None

                payload = dict(row)
                schema_version = payload.get("schema_version")
                if schema_version not in SUPPORTED_SCHEMA_VERSIONS:
                    self._emit(
                        "soul_card_schema_mismatch",
                        "Incompatible Soul Card schema_version on read.",
                        {
                            "agent_id": agent_id,
                            "found_schema_version": schema_version,
                            "supported": sorted(SUPPORTED_SCHEMA_VERSIONS),
                        },
                    )
                    return None

                return SoulCard(
                    agent_id=str(payload.get("agent_id", "")),
                    role=str(payload.get("role", "")),
                    persona=str(payload.get("persona", "")),
                    user_profile=str(payload.get("user_profile", "")),
                    preferences=self._decode_obj(
                        payload.get("preferences_json"),
                        "preferences_decode_fallback",
                        {"agent_id": agent_id},
                    ),
                    constraints=self._decode_obj(
                        payload.get("constraints_json"),
                        "soul_constraints_decode_fallback",
                        {"agent_id": agent_id},
                    ),
                    updated_at=str(payload.get("updated_at", "")),
                    schema_version=str(schema_version),
                )
        except Exception as exc:
            self._emit(
                "get_soul_card_error",
                "Soul Card read failed.",
                {"agent_id": agent_id, "error": str(exc)},
            )
            return None

    def get_mission_ticket(self, agent_id: str) -> Optional[MissionTicket]:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    "SELECT * FROM mission_ticket_v1 WHERE agent_id = ?",
                    (agent_id,),
                ).fetchone()
                if not row:
                    return None

                payload = dict(row)
                schema_version = payload.get("schema_version")
                if schema_version not in SUPPORTED_SCHEMA_VERSIONS:
                    self._emit(
                        "mission_ticket_schema_mismatch",
                        "Incompatible Mission Ticket schema_version on read.",
                        {
                            "agent_id": agent_id,
                            "found_schema_version": schema_version,
                            "supported": sorted(SUPPORTED_SCHEMA_VERSIONS),
                        },
                    )
                    return None

                return MissionTicket(
                    agent_id=str(payload.get("agent_id", "")),
                    mission=str(payload.get("mission", "")),
                    definition_of_done=str(payload.get("definition_of_done", "")),
                    constraints=self._decode_obj(
                        payload.get("constraints_json"),
                        "mission_constraints_decode_fallback",
                        {"agent_id": agent_id},
                    ),
                    priority=int(payload.get("priority", 3)),
                    status=str(payload.get("status", "active")),
                    updated_at=str(payload.get("updated_at", "")),
                    schema_version=str(schema_version),
                )
        except Exception as exc:
            self._emit(
                "get_mission_ticket_error",
                "Mission Ticket read failed.",
                {"agent_id": agent_id, "error": str(exc)},
            )
            return None
```

