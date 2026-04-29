# Semia-Audit Architecture

`semia-audit` is a three-stage static analysis pipeline for AI agent skills.
It analyzes a local skill directory, synthesizes Souffle facts from the skill
documents, and exports security labels without executing the skill.

The current implementation lives in `src/semia_audit/`:

- `cli.py` exposes `semia-audit run` and `semia-audit clean`
- `pipeline.py` orchestrates stages 1-3 over a skill or scope
- `stage1_inline/` builds the inlined skill bundle
- `stage2_facts/` synthesizes Souffle facts with an LLM reviewer chain
- `stage3_detect/` runs Souffle and exports labels

## Pipeline

```mermaid
flowchart LR
  A["skill directory\nresources/skills/skills/{owner}/{slug}/"]
  B["stage1_SKILLS_INLINED.md\ninlined markdown + source files"]
  C["stage1_metadata.json\nsource map, inventory, hash"]
  SU["stage1_semantic_units.json\nsemantic units"]
  D["stage2_skill_facts.dl\nSouffle facts"]
  M["stage2_metadata.json\niteration metadata"]
  E["stage3_labels.csv\nlabel rows"]
  SO["stage3_souffle_output/\nraw label CSVs"]

  A -->|Stage 1| B
  A -->|Stage 1| C
  A -->|Stage 1| SU
  B -->|Stage 2| D
  B -->|Stage 2| M
  D -->|Stage 3| E
  D -->|Stage 3| SO
```

| Stage | Name | Method | Input | Output |
| --- | --- | --- | --- | --- |
| 1 | Inline + semantic units | Deterministic | Skill directory | `stage1_SKILLS_INLINED.md`, `stage1_metadata.json`, `stage1_semantic_units.json` |
| 2 | Souffle fact synthesis | LLM | `stage1_SKILLS_INLINED.md` | `stage2_skill_facts.dl`, `stage2_metadata.json`, `stage2_skill_facts_{N}.dl` |
| 3 | Souffle detection + label export | Deterministic | `stage2_skill_facts.dl` | `stage3_labels.csv`, raw `label_*.csv` in `stage3_souffle_output/` |

## Output layout

Each run writes to `output/stages/{run_id}/`.

- Single-skill run: `run_id = {owner}__{slug}`
- Scope run: `run_id = <scope filename stem>`

Example:

```text
output/stages/{run_id}/
  stage1_manifest.json
  stage2_manifest.json
  stage3_manifest.json
  {owner}__{slug}/
    stage1_SKILLS_INLINED.md
    stage1_metadata.json
    stage1_semantic_units.json
    stage2_skill_facts.dl
    stage2_skill_facts_0.dl
    stage2_skill_facts_1.dl
    stage2_metadata.json
    stage3_labels.csv
    stage3_souffle_output/
```

The run-level manifests record:

- timestamp
- stage number
- skills processed
- skills succeeded
- skills failed

## Stage 1: Inline + semantic units

Stage 1 is fully deterministic.

For each skill, it:

1. Builds a file inventory for the skill directory.
2. Resolves the primary skill document from:
   - `SKILL.md`
   - `skill.md`
   - `SKILLS.md`
   - `skills.md`
3. Seeds the inlined document from that primary skill document.
4. Appends the remaining markdown files.
5. Inlines source files and emits provenance metadata.
6. Extracts semantic units from the final inlined markdown.

Main outputs:

- `stage1_SKILLS_INLINED.md`
- `stage1_metadata.json`
- `stage1_semantic_units.json`

The metadata includes:

- source-map ranges back to original files
- file inventory
- source hash
- output path for the inlined bundle

Stage 1 intentionally excludes common generated or low-signal files such as:

- `node_modules/`
- `dist/`
- `build/`
- `__pycache__/`
- `.next/`
- minified bundles
- lockfiles
- binary assets

## Stage 2: Souffle fact synthesis

Stage 2 is an LLM-driven reviewer-chain synthesis step.

Input:

- `stage1_SKILLS_INLINED.md`
- semantic units from `stage1_semantic_units.json`
- SDL schema and prompt templates from `docs/semia_audit/`

Output:

- `stage2_skill_facts.dl`
- `stage2_metadata.json`
- candidate files such as `stage2_skill_facts_0.dl`

### Synthesis loop

The current loop in `src/semia_audit/stage2_facts/__init__.py` works like this:

1. Start from the Stage 1 inlined document.
2. Ask the configured LLM to emit Souffle facts.
3. Extract the `.dl` payload.
4. Validate the facts structurally.
5. Score the candidate.
6. Accept or reject it into the reviewer chain.
7. Stop on plateau or iteration budget exhaustion.

Stage 2 metadata records:

- iteration count and retry budget
- plateau configuration
- selected iteration
- accepted chain
- per-iteration scores
- completion state and stop reason

### Validation

The Stage 2 checker validates things such as:

- Souffle syntax shape
- referential integrity between actions, calls, vars, and skills
- allowed enum values
- duplicate facts
- basic call-chain consistency

### Scoring

The scorer tracks:

- `semantic_coverage`
- `dataflow_coherence`
- `completeness`
- `density`

The selected candidate is written to `stage2_skill_facts.dl`.

## Stage 3: Souffle detection + label export

Stage 3 is deterministic.

For each skill, it:

1. Copies `skill_description_lang.dl` and `skill_dl_static_analysis.dl` into
   the run directory if they are not already there.
2. Runs the local `souffle` binary against `stage2_skill_facts.dl`.
3. Collects raw `label_*` CSV outputs in `stage3_souffle_output/`.
4. Maps `label_*` relations into `stage3_labels.csv`.

`stage3_labels.csv` currently uses this schema:

```text
skill_id,label,finding,severity,details
```

The current label exporter maps these relations:

- `label_ungated_irreversible_operation`
- `label_shadow_credentials`
- `label_sensitive_local_resource_overreach`
- `label_dangerous_execution_primitives`
- `label_unverifiable_dependency_source`
- `label_unsanitized_context_ingestion`
- `label_implicit_egress_channels`
- `label_behavior_claim_contradiction`
- `label_obfuscation`
- `label_hardcoded_c2_communication`
- `label_dormant_malicious_payload`

Important distinction:

- `stage3_labels.csv` is the Semia-Audit output surface
- `unclassify` exists in `resources/malicious_labels.txt` for benchmark
  normalization, but it is not emitted by Stage 3

## LLM configuration

The shared LLM client lives in `src/semia_audit/llm.py`.

Credentials and endpoints:

| Env var | Default |
| --- | --- |
| `SEMIA_AUDIT_ANTHROPIC_API_KEY` | empty |
| `SEMIA_AUDIT_ANTHROPIC_ENDPOINT` | empty |
| `SEMIA_AUDIT_DEEPSEEKV4_API_KEY` | empty |
| `SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT` | empty |
| `SEMIA_AUDIT_OPENAI_API_KEY` | empty |
| `SEMIA_AUDIT_OPENAI_ENDPOINT` | empty |

Provider/model selection lives in `Makefile`:

| Make var | Default | Meaning |
| --- | --- | --- |
| `AUDIT_LLM_PROVIDER` | `anthropic` | Provider for `make audit-stage2/all` and `make mcp-serve` |
| `AUDIT_LLM_MODEL` | `claude-opus-4-6` | Model for `make audit-stage2/all` and `make mcp-serve` |
| `ABLATION_PIPELINE_PROVIDER` | `anthropic` | Provider for `make ablation-pipeline-run` |
| `ABLATION_PIPELINE_MODEL` | `claude-opus-4-6` | Model for `make ablation-pipeline-run` |
| `ABLATION_PIPELINE_MAX_WORKERS` | `10` | Max parallel workers for `make ablation-pipeline-run` |
| `ABLATION_GPT53_PROVIDER` | `openai-responses` | Provider for `make ablation-gpt53-stage2` |
| `ABLATION_GPT53_MODEL` | `gpt-5.3-codex` | Model for `make ablation-gpt53-stage2` |
| `ABLATION_GPT54_PROVIDER` | `openai-responses` | Provider for `make ablation-gpt54-stage2` |
| `ABLATION_GPT54_MODEL` | `gpt-5.4` | Model for `make ablation-gpt54-stage2` |
| `ABLATION_DEEPSEEKV4_PROVIDER` | `anthropic` | Provider for `make ablation-deepseekv4-stage2` |
| `ABLATION_DEEPSEEKV4_MODEL` | `deepseek-v4-pro` | Model for `make ablation-deepseekv4-stage2` |

`make ablation-deepseekv4-*` still routes through the Anthropic-compatible
client path, but when enabled it prefers `SEMIA_AUDIT_DEEPSEEKV4_API_KEY` and
`SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT` from `.env`.

Shared settings:

| Env var | Default | Notes |
| --- | --- | --- |
| `SEMIA_AUDIT_LLM_TIMEOUT` | `600` | Request timeout in seconds |
| `SEMIA_AUDIT_LLM_MAX_RETRIES` | `5` | Retry budget |
| `SEMIA_AUDIT_LLM_THINKING_BUDGET` | `16000` | Anthropic thinking budget |
| `SEMIA_AUDIT_LLM_THINKING_ENABLED` | provider-dependent | Defaults to enabled for direct Anthropic, disabled for custom Anthropic endpoints |

## Stage 2 runtime controls

Stage 2 also exposes reviewer-chain controls:

| Env var | Default | Meaning |
| --- | --- | --- |
| `SEMIA_AUDIT_STAGE2_N_ITERATIONS` | `10` | Max synthesis iterations |
| `SEMIA_AUDIT_STAGE2_MAX_RETRIES` | `5` | Retries per iteration |
| `SEMIA_AUDIT_STAGE2_PLATEAU_MIN_IMPROVEMENT` | `0.01` | Plateau threshold |
| `SEMIA_AUDIT_STAGE2_PLATEAU_PATIENCE` | `3` | Plateau patience |
| `SEMIA_AUDIT_STAGE2_RESUME_FROM` | unset | Resume from a saved candidate index |
| `SEMIA_AUDIT_STAGE2_MAX_CONCURRENCY` | `8` | Parallel skills for scope runs |
| `SEMIA_AUDIT_STAGE3_MAX_CONCURRENCY` | `8` | Parallel skills for Stage 3 scope runs |

## Source of truth

When docs and code drift, prefer these files in this order:

1. `src/semia_audit/cli.py`
2. `src/semia_audit/pipeline.py`
3. `src/semia_audit/llm.py`
4. `src/semia_audit/stage2_facts/__init__.py`
5. `src/semia_audit/stage3_detect/labels.py`
6. `.env.example`

`README.md` should stay focused on user entry points.
This page should stay focused on implementation structure and runtime behavior.
