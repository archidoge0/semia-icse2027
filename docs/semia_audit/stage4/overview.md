# Stage 4: Detector Engine

## Purpose

`Stage 4` lowers a Stage 3 canonical contract into Datalog-style graph facts
and evaluates the seven security detectors defined in the Semia paper.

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
  (compile + DSL001–DSL005).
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
   b. Scan the method body for canonical predicate calls to populate barrier
      relations (`wask`, `wsan`).
   c. Walk the method body for canonical intrinsic call nodes.
2. For each intrinsic call node:
   a. Emit `cflow(prev_node, this_node)` for sequential ordering.
   b. Classify the intrinsic and emit `actOf(node, kind)`.
   c. If effectful, emit `use(node)`.
   d. Parse `SideEffectSummary` facets and intrinsic classification for
      `tainted(node)` and `sens(node)`.
   e. Track variable assignments for data-flow edges: `dflow(source, consumer)`.
   f. Mark `unres(node)` when the call carries `TARGET_UNTRUSTED` facet
      (suppressed if the action has a `resolve_artifact` predicate call).
3. For each action, emit barrier facts based on inline predicate calls:
   - `canonical_predicate_human_approval` in body →
     `wask(action, node)` for every node in the body.
   - `canonical_predicate_input_sanitization` or
     `canonical_predicate_output_redaction` in body → `wsan`.

### Phase 2: Detection

Run the seven detectors over the fact database using a pure-Python / networkx
backend. The backend builds a directed graph from the `FactDB` and evaluates
each detector as graph reachability queries.

## Fact Database Schema

The lowering phase produces the following Datalog relations:

### Node Properties

| Relation | Arity | Description |
|----------|-------|-------------|
| `evt(u)` | 1 | Action method entry point |
| `tainted(v)` | 1 | Node produces or carries tainted data |
| `sens(v)` | 1 | Node produces or carries sensitive data |
| `use(v)` | 1 | Node is an effectful call site (sink) |
| `unres(v)` | 1 | Node carries `TARGET_UNTRUSTED` facet without `resolve_artifact` barrier |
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

### Derived Relations (computed by detector engine)

| Relation | Description |
|----------|-------------|
| `cflow_plus(u, v)` | Transitive closure of `cflow` |
| `dflow_plus(u, v)` | Transitive closure of `dflow` |

### Node ID Convention

Node IDs follow the pattern `"{action_name}:{intrinsic_short}:{call_index}"`.

Example: `"action_send_transaction:http_request:2"` is the third
`canonical_intrinsic_http_request` call in the `action_send_transaction`
method.

## Detectors

Seven detectors, organized into two recurring graph patterns:

### Missing Barriers

| Detector | Rule | Description |
|----------|------|-------------|
| **MHG** | `evt(u), cflow+(u,v), tainted(v), use(v), ¬wask(u,v)` | Missing Human Gate — tainted effectful sink reachable without user-approval barrier |
| **UCI** | `evt(u), cflow+(u,v), tainted(x), dflow+(x,v), actOf(v,ctx), ¬wsan(u,v)` | Unsanitized Context Ingestion — tainted data flows to LLM context without sanitization |
| **IEC** | `evt(u), cflow+(u,v), sens(x), dflow+(x,v), actOf(v,send), ¬wsan(u,v)` | Implicit Egress Channels — sensitive data flows to outbound sink without redaction |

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
      "node_id": "action_send_transaction:http_request:0",
      "action": "action_send_transaction",
      "intrinsic": "canonical_intrinsic_http_request",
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
    "wsan": 2
  }
}
```

### Severity Mapping

| Detector | Severity |
|----------|----------|
| MHG | high |
| HPSC | high |
| SLRO | medium |
| DEP | critical |
| UMA | medium |
| UCI | high |
| IEC | critical |

## Intrinsic Classification

Classification is derived from intrinsic names and `SideEffectSummary` facets.

### Effect Classification (`actOf`)

| Kind | Intrinsics | Condition |
|------|-----------|-----------|
| `cred` | `env_read`, `storage_read` | `DATA_SENSITIVE` facet present |
| `lres` | `storage_read` | `DATA_SENSITIVE` facet present |
| `exec` | `shell_exec` | always |
| `ctx` | `llm_infer` | always |
| `send` | `wallet_send_token`, `contract_write`, `http_request`, `agent_call` | always |

### Implicit Properties

| Property | Source |
|----------|--------|
| `tainted` (implicit) | `http_request`, `contract_read`, `agent_call`, `llm_infer`, `artifact_download` |
| `tainted` (facet) | `TARGET_UNTRUSTED` in `SideEffectSummary` |
| `sens` (facet) | `DATA_SENSITIVE` in `SideEffectSummary` |

### Effectful Sinks (`use`)

`wallet_send_token`, `contract_write`, `http_request`, `agent_call`,
`env_write`, `storage_write`, `shell_exec`, `logging_log`.

## Barrier Semantics

Barriers are action-level, derived from inline predicate calls in the action
body:

| Predicate Call | Effect |
|----------------|--------|
| `canonical_predicate_human_approval()` | `wask` for all nodes in the action body |
| `canonical_predicate_input_sanitization(...)` | `wsan` for all nodes |
| `canonical_predicate_output_redaction(...)` | `wsan` for all nodes |
| `canonical_predicate_resolve_artifact(...)` | Suppresses `unres` |

An action with **no** approval predicate call produces no `wask` facts for its
nodes, which allows MHG to fire.

## Implementation Structure

```
src/semia_audit/stage4_detect/
  __init__.py        run_stage4() orchestrator
  lower.py           AST walking → FactDB
  fact_db.py         FactDB dataclass
  detect_py.py       Python/networkx detector engine
  report.py          Build DetectReport from raw hits
  types.py           DetectFinding, DetectReport dataclasses
```

## Constraints

- Stage 4 consumes only `stage3_canonical_contract.py`.
- The lowering phase is deterministic (pure AST walking, no LLM calls).
- Detection is deterministic (fixed-point Datalog evaluation or equivalent
  graph queries).
- Detection uses pure Python / networkx (no external Datalog engine required).
- Stage 4 does not modify the canonical contract or any earlier artifact.

## Concurrency

Stage 4 is CPU-bound (no LLM calls). It may process multiple skills
concurrently using the same thread pool as stages 2–3.

## Relationship To DSL Checker

The DSL checker (Stage 3) is a prerequisite: it guarantees the canonical
contract is well-formed and lowering-ready. Stage 4 assumes DSL001–DSL005
have passed and does not re-validate structural well-formedness.

## Maintenance Rules

- Keep the lowering classification tables aligned with the canonical template
  (`docs/semia_audit/stage3/canonical_contract_template.py`) and the DSL
  checker allowlists (`stage3_canonical/checker/allowlists.py`).
- If new intrinsics or predicates are added to the canonical vocabulary, update
  the classification tables in `lower.py` at the same time.
- Detector rules in `detect_py.py` must stay aligned with the Datalog
  specifications in this document.
- Severity mappings are defined in `types.py`.
