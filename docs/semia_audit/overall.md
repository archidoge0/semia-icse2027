# Semia-Audit Architecture

`semia-audit` is a 3-stage pipeline for security analysis of AI agent skills:

- `Stage 1` reads a raw skill directory, inlines all files (markdown + source
  code) into a single document, and extracts semantic units for coverage
  measurement.
- `Stage 2` reads the inlined document and synthesizes Souffle SDL (Skill
  Description Language) facts via LLM reviewer-chain synthesis.
- `Stage 3` runs the Souffle static analysis engine on the generated facts and
  outputs a CSV report mapping findings to malicious labels.

## Pipeline

```mermaid
flowchart LR
  A["skill directory\nresources/skills/skills/{owner}/{slug}/"]
  B["stage1_SKILLS_INLINED.md\nall markdown + source files inlined"]
  C["stage1_metadata.json\nprovenance, source map, file inventory"]
  SU["stage1_semantic_units.json\nflat list of semantic units"]
  D["stage2_skill_facts.dl\nSouffle SDL ground facts"]
  E["stage3_labels.csv\nsecurity labels with findings"]

  A -->|Stage 1| B
  A -->|Stage 1| C
  A -->|Stage 1| SU
  B -->|Stage 2| D
  D -->|Stage 3| E
```

| Stage | Name                    | Method          | Input                                                  | Output                                                                           |
| ----- | ----------------------- | --------------- | ------------------------------------------------------ | -------------------------------------------------------------------------------- |
| 0     | Input                   | -               | -                                                      | skill directory                                                                  |
| 1     | Inline + Semantic Units | Deterministic   | skill directory                                        | `stage1_SKILLS_INLINED.md`, `stage1_metadata.json`, `stage1_semantic_units.json` |
| 2     | SDL Fact Synthesis      | LLM (Anthropic) | `stage1_SKILLS_INLINED.md` + `skill_facts_template.dl` | `stage2_skill_facts.dl`, `stage2_metadata.json`                                  |
| 3     | Souffle Detection       | Deterministic   | `stage2_skill_facts.dl`                                | `stage3_labels.csv`, `stage3_souffle_output/`                                    |

## Artifact Bundle

Each run writes to `output/stages/{run_id}/`:

```text
output/
└── stages/
    └── {run_id}/
        ├── stage1_manifest.json
        ├── stage2_manifest.json
        ├── stage3_manifest.json
        └── owner__slug/
            ├── stage1_SKILLS_INLINED.md
            ├── stage1_metadata.json
            ├── stage1_semantic_units.json
            ├── stage2_skill_facts.dl
            ├── stage2_skill_facts_N.dl   ← iteration candidates
            ├── stage2_metadata.json
            ├── stage3_labels.csv
            └── stage3_souffle_output/
                ├── v_indirect_injection.csv
                ├── m_dropper.csv
                └── ...
```

## Stage 1: Inline + Semantic Units

Deterministic. Reads a skill directory and produces:

1. **`stage1_SKILLS_INLINED.md`** — A single markdown document containing:
   - The primary skill markdown (SKILL.md)
   - Additional markdown files under `## [Additional Markdown]`
   - All source files under `## [Inlined Source Files]` with fenced code blocks
2. **`stage1_metadata.json`** — Source map, file inventory, provenance hash
3. **`stage1_semantic_units.json`** — Leaf-level content blocks for coverage

File exclusions: `node_modules/`, `dist/`, `build/`, `__pycache__/`, `.next/`,
`*.min.js`, `*.min.css`, `*.bundle.js`, `*.map`, `*.lock`, `package-lock.json`,
`yarn.lock`, `pnpm-lock.yaml`, binary files (images, fonts, archives, etc.).

## Stage 2: SDL Fact Synthesis

LLM-driven (Anthropic Claude Opus 4.6 with extended thinking). Reads the
inlined document and synthesizes Souffle Datalog facts using the SDL schema
defined in `skill_description_lang.dl`.

**Synthesis loop** (reviewer-chain pattern):

- Iteration 0: cold-start synthesis from skill document
- Iterations 1+: review and refine current-best facts
- Each iteration: LLM call → extract → check → score → accept/reject
- Plateau detection: stops after N consecutive improvements < threshold

**Checker** validates against SDL schema:

- Souffle syntax correctness
- Referential integrity (actions → skills, calls → actions, etc.)
- Enum value validation (effects, triggers, gates, patterns, claims)
- Call chain connectivity within actions
- No duplicate facts

**Scorer** evaluates four dimensions:

- `semantic_coverage`: string literal matching against semantic units
- `dataflow_coherence`: validity of SSA data flow chains
- `completeness`: actions with proper call chains
- `density`: annotation-to-structural fact ratio

Composite = `semantic_coverage × dataflow_coherence × completeness`

## Stage 3: Souffle Detection

Deterministic. Runs `souffle` on the generated `.dl` facts file, which
includes `skill_dl_static_analysis.dl` via `#include`. Souffle evaluates:

**Vulnerability findings** (benign skill, exploitable flaw):

- `v_indirect_injection` — untrusted data → high-priv sink
- `v_secret_leak` — secret → untrusted target
- `v_confused_deputy` — external trigger → LLM context → high-priv
- `v_secret_taint_mix` — secret + tainted data co-enter same Call
- `v_secret_scope` — secret scope violation
- `v_unguarded` — unguarded high-priv call

**Malicious findings** (skill author is attacker):

- `m_dropper` — reachable dangerous execution pattern
- `m_install_dropper` — install-phase dropper
- `m_hardcoded_c2` — hardcoded C2 endpoint
- `m_claim_violation` — doc claims vs actual behavior
- `m_credential_harvest` — credential harvesting
- `m_obfuscation` — obfuscation/encoding
- `m_dead_payload` — dangerous pattern but unreachable

Findings are mapped to labels from `resources/malicious_labels.txt` and
output as `stage3_labels.csv`.

## SDL Schema

The Skill Description Language schema is defined in two files:

- **`skill_description_lang.dl`** — Relation declarations (types, facts)
- **`skill_dl_static_analysis.dl`** — Analysis rules (data flow, trust,
  vulnerability/malicious finding definitions)

Hierarchy: `Skill ──1:N── Action ──1:N── Call ──I/O── Var`

## LLM Configuration

Uses the Anthropic API (Claude Opus 4.6 with extended thinking):

| Env Var                           | Default                    | Description                     |
| --------------------------------- | -------------------------- | ------------------------------- |
| `SEMIA_AUDIT_LLM_MODEL`           | `claude-opus-4-6`          | Model name                      |
| `SEMIA_AUDIT_LLM_API_KEY`         | (from `ANTHROPIC_API_KEY`) | API key                         |
| `SEMIA_AUDIT_LLM_THINKING_BUDGET` | `16000`                    | Extended thinking budget tokens |
| `SEMIA_AUDIT_LLM_TIMEOUT`         | `600`                      | Request timeout (seconds)       |
| `SEMIA_AUDIT_LLM_MAX_RETRIES`     | `5`                        | Max retries on failure          |

## Stage 2 Configuration

| Env Var                                      | Default | Description                                 |
| -------------------------------------------- | ------- | ------------------------------------------- |
| `SEMIA_AUDIT_STAGE2_N_ITERATIONS`            | `10`    | Max synthesis iterations                    |
| `SEMIA_AUDIT_STAGE2_MAX_RETRIES`             | `5`     | Retries per iteration on validation failure |
| `SEMIA_AUDIT_STAGE2_PLATEAU_MIN_IMPROVEMENT` | `0.01`  | Minimum score improvement                   |
| `SEMIA_AUDIT_STAGE2_PLATEAU_PATIENCE`        | `3`     | Consecutive plateau iterations before stop  |
| `SEMIA_AUDIT_STAGE2_RESUME_FROM`             | (none)  | Resume from specific iteration              |
| `SEMIA_AUDIT_STAGE2_MAX_CONCURRENCY`         | `8`     | Max parallel skills                         |
| `SEMIA_AUDIT_STAGE3_MAX_CONCURRENCY`         | `8`     | Max parallel skills (Stage 3)               |
