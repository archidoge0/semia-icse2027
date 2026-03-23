# Semia-Audit Architecture

`semia-audit` is a three-stage pipeline:

- `Stage 1` reads a raw skill directory and emits an inlined skill bundle.
- `Stage 2` reads the inlined markdown and emits a document-grounded Python
  rough contract.
- `Stage 3` reads the rough contract and emits a Python-hosted canonical
  contract designed for static analysis over Python AST.

## Pipeline

```mermaid
flowchart LR
  A["skill directory\nresources/skills/skills/{owner}/{slug}/"]
  B["stage1_SKILLS_INLINED.md\nsingle inlined markdown view"]
  C["stage1_metadata.json\nprovenance, source map, file inventory"]
  D["copied source files\noriginal files preserved at original relative paths"]
  E["stage2_rough_contract.py\nPython rough contract"]
  F["stage3_canonical_contract.py\nPython-hosted canonical DSL program"]

  A -->|Stage 1| B
  A -->|Stage 1| C
  A -->|Stage 1| D
  B -->|Stage 2| E
  E -->|Stage 3| F
```

| Stage | Name | Method | Input | Output |
|-------|------|--------|-------|--------|
| 0 | Input | - | - | skill directory |
| 1 | Inline Markdown | Deterministic | skill directory | `stage1_SKILLS_INLINED.md`, `stage1_metadata.json`, copied source files |
| 2 | Rough Contract Synthesis | LLM | `stage1_SKILLS_INLINED.md` + `docs/semia_audit/stage2/rough_contract_template.py` | `stage2_rough_contract.py` |
| 3 | Canonical Contract Synthesis | LLM | `stage2_rough_contract.py` + `docs/semia_audit/stage3/canonical_contract_template.py` | `stage3_canonical_contract.py` |

## Artifact Bundle

Each skill writes to `output/{owner}__{slug}/`:

```text
output/
├── _manifest.json
└── owner__slug/
    ├── stage1_SKILLS_INLINED.md
    ├── stage1_metadata.json
    ├── stage2_rough_contract.py
    ├── stage3_canonical_contract.py
    ├── README.md
    ├── _meta.json
    └── docs/
        └── notes.md
```

- Generated artifacts use `stage1_`, `stage2_`, or `stage3_` prefixes.
- Copied source files keep their original relative paths and filenames.
- The primary skill markdown is inlined into `stage1_SKILLS_INLINED.md` and is
  not copied again as a separate file.

## Stage Docs

- `docs/semia_audit/stage1/overview.md`
- `docs/semia_audit/stage2/overview.md`
- `docs/semia_audit/stage3/overview.md`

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

The canonical contract is designed to support downstream static analysis over
Python AST, especially:

- policy-over-effect checks such as missing human gates
- tainted-data flow into execution or context-building sinks
- sensitive-data flow into outbound sinks
- documented barrier checks such as sanitization, redaction, and artifact
  resolution

The canonical vocabulary intentionally distinguishes:

- direct sends vs contract calls vs HTTP requests vs exec
- named known targets vs arbitrary targets
- ordinary reads vs sensitive reads
- skill-derived policy barriers vs unresolved policy placeholders

## Coverage

- `Stage 2` is covered when `stage2_rough_contract.py` compiles successfully.
- `Stage 3` is covered when `stage3_canonical_contract.py` compiles and passes
  the DSL checker on Python AST.

## Implementation Boundary

The only implemented stage currently relied on as landed repository surface is
`Stage 1`; `Stage 2` and `Stage 3` are architecture contracts in this revision.
