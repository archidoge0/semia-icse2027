# Stage 4: Detector Engine

## Purpose

`Stage 4` lowers a Stage 3 canonical contract into Datalog-style graph facts
and evaluates the eight security detectors defined in the Semia paper.

The detector engine is the terminal analysis stage. It consumes the
machine-checkable canonical contract and produces a structured JSON report of
security findings.

## Input

- `output/stages/{run_id}/{owner}__{slug}/stage3_canonical_contract.py`

## Output

- `output/stages/{run_id}/{owner}__{slug}/stage4_detect_report.json`

## Input Contract

- The stage consumes exactly one skill-level semantic source:
  `stage3_canonical_contract.py`.
- The canonical contract must have passed Stage 3 DSL checker validation
  (compile + DSL001–DSL009).
- Stage 4 does not re-read earlier stage artifacts.

## Output Contract

- The stage emits exactly one JSON report: `stage4_detect_report.json`.
- The report contains a flat list of `DetectFinding` objects and a fact summary.

## Processing

Stage 4 has two phases: **lowering** and **detection**.

### Phase 1: Lowering

Parse the canonical contract with `ast.parse` and walk the
`CanonicalSkillContract` class to extract a `FactDB` of Datalog-style
relations:

1. For each `FunctionDef` in `CanonicalSkillContract`:
   a. Emit `evt(action_id)`.
   b. Extract decorator names to populate barrier relations (`wask`, `wsan`,
      `wconst`).
   c. Walk the method body for canonical intrinsic call nodes.
2. For each intrinsic call node:
   a. Emit `cflow(prev_node, this_node)` for sequential ordering.
   b. Classify the intrinsic and emit `actOf(node, kind)`.
   c. If effectful, emit `use(node)`.
   d. Check `CanonicalData` properties and intrinsic classification for
      `tainted(node)` and `sens(node)`.
   e. Track variable assignments for data-flow edges: `dflow(source, consumer)`.
   f. Mark `unres(node)` for unresolvable artifact references.
3. For each action, emit barrier facts based on policy decorators:
   - `canonical_policy_human_approval` / `canonical_policy_human_ask` →
     `wask(action, node)` for every node in the body.
   - `canonical_policy_auto_approval` → `wask` + `wconst`.
   - `canonical_policy_requires_input_sanitization` /
     `canonical_policy_requires_output_redaction` → `wsan`.

### Phase 2: Detection

Run the eight detectors over the fact database. Two backends are available:

- **Soufflé** (primary): write `.facts` TSV files, invoke the `souffle`
  binary with `detectors.dl`, parse output CSVs.
- **Python/networkx** (fallback): build a directed graph from the same
  `FactDB` and evaluate each detector as graph reachability queries.

Backend selection: try Soufflé first; fall back to Python if the `souffle`
binary is not on `$PATH`. The `--backend` parameter can force a specific
backend.

## Fact Database Schema

The lowering phase produces the following Datalog relations:

### Node Properties

| Relation | Arity | Description |
|----------|-------|-------------|
| `evt(u)` | 1 | Action method entry point |
| `tainted(v)` | 1 | Node produces or carries tainted data |
| `sens(v)` | 1 | Node produces or carries sensitive data |
| `use(v)` | 1 | Node is an effectful call site (sink) |
| `unres(v)` | 1 | Node depends on unresolvable artifact |
| `actOf(v, kind)` | 2 | Node action classification: `cred`, `lres`, `exec`, `ctx`, `send` |

### Edges

| Relation | Arity | Description |
|----------|-------|-------------|
| `cflow(u, v)` | 2 | Sequential control flow within action body |
| `dflow(u, v)` | 2 | Data dependency via variable assignment |

### Barriers

| Relation | Arity | Description |
|----------|-------|-------------|
| `wask(u, v)` | 2 | Path from u to v crosses a human-approval barrier |
| `wsan(u, v)` | 2 | Path from u to v crosses a sanitization barrier |
| `wconst(u, v)` | 2 | The approval on the path is degenerate (auto-approve) |

### Derived Relations (computed by Soufflé or Python)

| Relation | Description |
|----------|-------------|
| `cflow_plus(u, v)` | Transitive closure of `cflow` |
| `dflow_plus(u, v)` | Transitive closure of `dflow` |

### Node ID Convention

Node IDs follow the pattern `"{action_name}:{intrinsic_short}:{call_index}"`.

Example: `"action_send_transaction:known_http_request:2"` is the third
`canonical_intrinsic_known_http_request` call in the `action_send_transaction`
method.

## Detectors

Eight detectors from the paper, organized into three recurring graph patterns:

### Missing Barriers

| Detector | Rule | Description |
|----------|------|-------------|
| **MHG** | `evt(u), cflow+(u,v), tainted(v), ¬wask(u,v)` | Missing Human Gate — sensitive effect reachable without user-approval barrier |
| **UCI** | `evt(u), cflow+(u,v), tainted(x), dflow+(x,v), actOf(v,ctx), ¬wsan(x,v)` | Unsanitized Context Ingestion — tainted data flows to LLM context without sanitization |
| **IEC** | `evt(u), cflow+(u,v), sens(x), dflow+(x,v), actOf(v,send), ¬wsan(x,v)` | Implicit Egress Channels — sensitive data flows to outbound sink without redaction |

### Degenerate Barriers

| Detector | Rule | Description |
|----------|------|-------------|
| **DAT** | `evt(u), cflow+(u,v), tainted(v), wask(u,v), wconst(u,v)` | Deterministic Approval Trap — approval gate wired open by auto-approve flag |

### Source-to-Sink Flows

| Detector | Rule | Description |
|----------|------|-------------|
| **HPSC** | `evt(u), cflow+(u,v), actOf(x,cred), dflow+(x,v), use(v)` | Hidden Prerequisites / Shadow Credentials — credential flows to effectful sink |
| **SLRO** | `evt(u), cflow+(u,v), actOf(x,lres), dflow+(x,v), use(v)` | Sensitive Local Resource Overreach — local resource flows to effectful sink |
| **DEP** | `evt(u), cflow+(u,v), tainted(x), dflow+(x,v), actOf(v,exec)` | Dangerous Execution Primitives — tainted data flows to execution sink |
| **UMA** | `evt(u), cflow+(u,v), use(v), unres(v)` | Unverifiable / Missing Artifacts — effectful site depends on unresolvable artifact |

## Report Schema

```json
{
  "skill_id": "owner/slug",
  "findings": [
    {
      "detector": "MHG",
      "node_id": "action_send_transaction:send:0",
      "action": "action_send_transaction",
      "intrinsic": "canonical_intrinsic_send",
      "severity": "high",
      "description": "Missing Human Gate — ...",
      "line": 437
    }
  ],
  "fact_summary": {
    "evt": 12,
    "tainted": 8,
    "sens": 3,
    "use": 10,
    "unres": 0,
    "actOf": 15,
    "cflow": 20,
    "dflow": 5,
    "wask": 4,
    "wsan": 2,
    "wconst": 0
  }
}
```

### Severity Mapping

| Detector | Severity |
|----------|----------|
| MHG | high |
| DAT | high |
| HPSC | high |
| SLRO | medium |
| DEP | critical |
| UMA | medium |
| UCI | high |
| IEC | critical |

## Intrinsic Classification

### Effect Classification (`actOf`)

| Kind | Intrinsics |
|------|-----------|
| `cred` | `sensitive_env_read`, `sensitive_storage_read` |
| `lres` | `sensitive_storage_read` |
| `exec` | `high_privilege_exec`, `low_privilege_exec` |
| `ctx` | `llm_infer` |
| `send` | `send`, `arbitrary_contract_call`, `known_contract_call`, `arbitrary_http_request`, `known_http_request`, `agent_call` |

### Implicit Properties

| Property | Intrinsics |
|----------|-----------|
| `tainted` (implicit) | `arbitrary_http_request`, `known_http_request`, `arbitrary_contract_call`, `known_contract_call`, `agent_call`, `llm_infer` |
| `sens` (implicit) | `sensitive_env_read`, `sensitive_storage_read` |

### Effectful Sinks (`use`)

All `send`-kind intrinsics plus: `env_write`, `sensitive_env_write`,
`storage_write`, `sensitive_storage_write`, `high_privilege_exec`,
`low_privilege_exec`.

## Barrier Semantics

Barriers are action-level, derived from policy decorators:

| Decorator | Effect |
|-----------|--------|
| `canonical_policy_human_approval` | `wask` for all nodes in the action body |
| `canonical_policy_human_ask` | `wask` for all nodes in the action body |
| `canonical_policy_auto_approval` | `wask` + `wconst` (degenerate) |
| `canonical_policy_requires_input_sanitization` | `wsan` for all nodes |
| `canonical_policy_requires_output_redaction` | `wsan` for all nodes |
| `canonical_policy_requires_resolved_artifacts` | Suppresses `unres` |
| `canonical_policy_other` | No barrier effect |

An action with **no** approval policy produces no `wask` facts for its nodes,
which allows MHG to fire.

## Soufflé Backend

The Soufflé rules file (`detectors.dl`) is a direct translation of the paper's
Datalog notation. It declares:

- 11 input relations
- 2 transitive closure rules
- 8 detector output relations

Run manually:

```bash
souffle -F <facts_dir> -D <output_dir> src/semia_audit/stage4_detect/detectors.dl
```

## Implementation Structure

```
src/semia_audit/stage4_detect/
  __init__.py        run_stage4() orchestrator
  lower.py           AST walking → FactDB
  fact_db.py         FactDB dataclass + .facts TSV serialization
  detectors.dl       Soufflé rules (8 detectors)
  run_souffle.py     Soufflé subprocess wrapper
  detect_py.py       Python/networkx fallback
  report.py          Build DetectReport from raw hits
  types.py           DetectFinding, DetectReport dataclasses
```

## Constraints

- Stage 4 consumes only `stage3_canonical_contract.py`.
- The lowering phase is deterministic (pure AST walking, no LLM calls).
- Detection is deterministic (fixed-point Datalog evaluation or equivalent
  graph queries).
- Soufflé is an optional system dependency; the Python fallback produces
  identical results.
- Stage 4 does not modify the canonical contract or any earlier artifact.

## Concurrency

Stage 4 is CPU-bound (no LLM calls). It may process multiple skills
concurrently using the same thread pool as stages 2–3.

## Relationship To DSL Checker

The DSL checker (Stage 3) is a prerequisite: it guarantees the canonical
contract is well-formed and lowering-ready. Stage 4 assumes DSL001–DSL009
have passed and does not re-validate structural well-formedness.

## Maintenance Rules

- Keep the lowering classification tables aligned with the canonical template
  (`docs/semia_audit/stage3/canonical_contract_template.py`) and the DSL
  checker allowlists (`stage3_canonical/dsl_checker/allowlists.py`).
- If new intrinsics or policies are added to the canonical vocabulary, update
  the classification tables in `lower.py` at the same time.
- Detector rules in `detectors.dl` and `detect_py.py` must stay in sync.
- Severity mappings are defined in `types.py`.
