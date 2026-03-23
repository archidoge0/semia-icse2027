# Semia-Audit Architecture

`semia-audit` is a multi-stage pipeline:

- `Stage 1` reads a raw skill directory, emits an inlined skill bundle, and
  extracts semantic units for coverage measurement.
- `Stage 2` reads the inlined markdown and emits a document-grounded Python
  rough contract.
- `Stage 3` reads the rough contract and emits a Python-hosted canonical
  contract designed for static analysis over Python AST.
- `Stage 4` lowers the canonical contract into Datalog-style graph facts and
  evaluates the eight security detectors (MHG, DAT, HPSC, SLRO, DEP, UMA,
  UCI, IEC).

## Pipeline

```mermaid
flowchart LR
  A["skill directory\nresources/skills/skills/{owner}/{slug}/"]
  B["stage1_SKILLS_INLINED.md\nsingle inlined markdown view"]
  C["stage1_metadata.json\nprovenance, source map, file inventory"]
  D["copied source files\noriginal files at original relative paths"]
  SU["stage1_semantic_units.json\nflat list of semantic units"]
  E["stage2_rough_contract.py\nPython rough contract"]
  F["stage3_canonical_contract.py\nPython-hosted canonical DSL program"]
  G["stage4_detect_report.json\nsecurity detector findings"]

  A -->|Stage 1| B
  A -->|Stage 1| C
  A -->|Stage 1| D
  A -->|Stage 1| SU
  B -->|Stage 2| E
  E -->|Stage 3| F
  F -->|Stage 4| G
```

| Stage | Name | Method | Input | Output |
|-------|------|--------|-------|--------|
| 0 | Input | - | - | skill directory |
| 1 | Inline Markdown + Semantic Units | Deterministic | skill directory | `stage1_SKILLS_INLINED.md`, `stage1_metadata.json`, `stage1_semantic_units.json`, copied source files |
| 2 | Rough Contract Synthesis | LLM | `stage1_SKILLS_INLINED.md` + `docs/semia_audit/stage2/rough_contract_template.py` | `stage2_rough_contract.py` |
| 3 | Canonical Contract Synthesis | LLM | `stage2_rough_contract.py` + `docs/semia_audit/stage3/canonical_contract_template.py` | `stage3_canonical_contract.py` |
| 4 | Detector Engine | Deterministic | `stage3_canonical_contract.py` | `stage4_detect_report.json` |

## Artifact Bundle

Each run writes to `output/stages/{run_id}/` where `run_id` is the scope file
stem (e.g. `dev_mini_dataset`) or `owner__slug` for a single-skill invocation:

```text
output/
└── stages/
    └── {run_id}/
        ├── stage1_manifest.json
        ├── stage2_manifest.json
        ├── stage3_manifest.json
        ├── stage4_manifest.json
        └── owner__slug/
            ├── stage1_SKILLS_INLINED.md
            ├── stage1_metadata.json
            ├── stage1_semantic_units.json
            ├── stage2_rough_contract.py
            ├── stage3_canonical_contract.py
            ├── stage4_detect_report.json
            ├── index.js              ← copied source file
            ├── package.json          ← copied source file
            └── src/                  ← copied source tree
                └── ...
```

- Generated artifacts use `stage1_`, `stage2_`, `stage3_`, or `stage4_`
  prefixes.
- Non-markdown source files are copied to the output bundle preserving their
  original relative paths (disposition `copied` in `file_inventory`).
- The primary skill markdown is inlined into `stage1_SKILLS_INLINED.md` and is
  not copied again as a separate file.

## Stage Docs

- `docs/semia_audit/stage1/overview.md`
- `docs/semia_audit/stage2/overview.md`
- `docs/semia_audit/stage3/overview.md`
- `docs/semia_audit/stage4/overview.md`

## Contract Boundary

`Stage 2` and `Stage 3` serve different abstraction roles:

- `stage2_rough_contract.py` is a declarative, document-grounded skeleton.
- `stage3_canonical_contract.py` is a normalized Python contract for static
  analysis.

The rough contract preserves document evidence and unresolved items close to the
surface declarations. The canonical contract lowers that rough surface into a
stable vocabulary for:

- typed message and target shapes
- typed data wrappers and function returns
- canonical effect intrinsics
- skill-derived policy decorators
- explicit action methods with concrete Python code where possible

When a behavior cannot be stably lowered into explicit Python control flow,
`Stage 3` isolates only that unresolved step behind
`canonical_intrinsic_llm_infer` rather than making the entire action opaque.

## Static Analysis Goal

The canonical contract is designed to support Stage 4 static analysis over
Python AST. Stage 4 lowers the canonical contract into Datalog-style graph
facts and evaluates eight security detectors:

- **Missing barriers**: MHG (missing human gate), UCI (unsanitized context
  ingestion), IEC (implicit egress channels)
- **Degenerate barriers**: DAT (deterministic approval trap)
- **Source-to-sink flows**: HPSC (shadow credentials), SLRO (local resource
  overreach), DEP (dangerous execution primitives), UMA (unverifiable
  artifacts)

The canonical vocabulary intentionally distinguishes:

- direct sends vs contract calls vs HTTP requests vs exec
- named known targets vs arbitrary targets
- ordinary reads vs sensitive reads
- ordinary writes vs sensitive writes
- skill-derived policy barriers vs unresolved policy placeholders

## Coverage

- Stage 1 semantic unit extraction always succeeds (deterministic).
- `Stage 2` uses reviewer-chain synthesis: iteration 0 is a cold-start seed,
  subsequent iterations review and refine the current-best contract. Each
  candidate is scored by the product of semantic coverage and element
  utilization. If the new score is lower, the iteration is rejected and the
  next one branches from the current best (rollback). Structural diffs
  (added/removed/renamed elements) are recorded per iteration. See
  `docs/semia_audit/stage2/scorer.md` for details.
- `Stage 3` is covered when `stage3_canonical_contract.py` compiles and passes
  the DSL checker on Python AST.

## Implementation Boundary

Stages 1–4 are implemented. Stage 4 uses Soufflé as its primary Datalog
backend and falls back to a pure-Python/networkx implementation when
`souffle` is not installed.
