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
  SU -->|Score| M
  B -->|Stage 2| M
  D -->|Stage 3| E
  D -->|Stage 3| SO
```

| Stage | Name | Method | Input | Output |
| --- | --- | --- | --- | --- |
| 1 | Inline + semantic units | Deterministic | Skill directory | `stage1_SKILLS_INLINED.md`, `stage1_metadata.json`, `stage1_semantic_units.json` |
| 2 | Souffle fact synthesis | LLM | `stage1_SKILLS_INLINED.md`, semantic units | `stage2_skill_facts.dl`, `stage2_metadata.json`, `stage2_skill_facts_{N}.dl` |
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
    stage2_measurements.jsonl
    stage2_validation_errors.jsonl    (when rejected)
    stage2_validation_warnings.jsonl  (when flagged)
    stage2_failed_candidates/         (private diagnostics)
    stage3_metadata.json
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
6. Extracts semantic units from the Markdown before the appended source files, excluding YAML front matter. The full bundle remains available to synthesis.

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

Stage 2 consumes the inlined skill and its semantic units. The
[annotation guide](../annotation-guide.md) supplies shared behavioral
definitions. Its category decisions go to the direct JSON judge only.
The SDL extractor uses the [schema](skill_description_lang.dl),
[six synthetic examples](sdl-examples.md) and
[mode-specific prompts](../../src/semia_audit/stage2_facts/prompts.py).

### Typed declarations and call targets

Use one `action(a,trigger)` per entry, one `call(c,a)` per operation and one
`value(v,kind)` per value. Unknown triggers do not seed taint. Execution
modes are mutually exclusive per call. Other effects may occur together.

Write `target(c,v,binding,location)` for the resource addressed by a call
and `data(v,c)` for an ordinary argument. Each call-value pair has at most
one target record. It implies a data edge, counted once in the input score.
Trust requires at least one target and every target must be local, declared,
documented or configured. A dynamic or fixed_other target is unresolved
unless local. Unknown binding alone does not establish unresolved provenance.
HCC requires fixed_other outside installation. Within the scope of the
commitment, local_only forbids remote calls and no_network forbids all
network calls, including loopback.

### Policy approximations

MHG treats an installation-time file write paired with an external or
import trigger, or a package installation paired with an import trigger,
as possible persistence within a skill. Approval on the modifying action
suppresses the finding. The trigger may be unrelated to the modification.
This approximation does not change high-impact calls for UCI or DMP.

IEC and HCC also check chain writes with an explicit remote destination.
IEC follows credential derivatives, including signatures. It stops at ordinary
outputs of trusted network calls without signing or code evaluation. This
avoids treating every authenticated response as a copy of the key, but can
miss a credential echoed in a response with no specific value kind.

IEC also flags a declared credential used with a configured remote target
supplied at invocation, or in a configured remote submission that directly
consumes that lookup's result within the same action. A remote chain write
using a declared credential or its direct signature may hide a separate
transport endpoint when the configured or documented target has no parameter
or producer. These are possible exposures. Shared state need not determine
the recipient, and a signed broadcast may be intentional. Human approval
and scope limits suppress all three IEC paths.

SLRO checks sensitive inputs. For a tool that combines a read and a network
write, a private output and distinct targets also indicate a possible transfer.
SLRO also flags a combined local read and remote query that consumes private
data. For separate calls, sharing a target alone does not establish that
the writer consumes the reader's result. SLRO checks the data flow between
those calls.

During setup,
UDS treats a direct download from an unresolved source as a possible execution
dependency if a dynamic execution consumes it and has no explicit target.

For BCC, a user may download and launch a program that runs locally without
spawning subprocesses. SDL approximates these boundaries in two ways.

- For `local_only` and `no_network`, BCC discounts an installation read from
  a declared or documented remote source when all targets are trusted, all
  inputs are targets and the call has no network or chain write. This may
  miss a download that violates an explicit offline installation promise.
- For `no_exec`, BCC discounts an initial `tool_exec` with no inputs, outputs
  or other effects when another call follows in the same action. It checks
  each subsequent call independently. Missing operands can make a real
  command look like a bare launch.

A write to a credential store can also contradict a no-storage commitment
when a read of the same store produces a credential. This approximation can
include writes to unrelated fields in a shared store.

Run new synthesis in a separate output root. Previously generated facts
lack target roles, which cannot be reconstructed from value kinds alone.
Stage 3 rejects incompatible saved generation metadata even with force.
For standalone SDL without metadata, supply the roles explicitly.

### Response format and validation

Every backend uses the [same parser](../../src/semia_audit/stage2_facts/extract.py).
A completed response must contain exactly one matching tag pair.

| Mode | Payload | Handling |
| --- | --- | --- |
| Initial synthesis | `<sdl>…</sdl>` | Validate a complete file including its analysis rules |
| Review | `<patch>…</patch>` | Apply edits to the best candidate, then validate the result |
| No supported correction | `<patch>// NO_CHANGE</patch>` | Keep the candidate unchanged |
| Repair | `<sdl>…</sdl>` | Validate a complete replacement even after a failed patch |

The parser ignores prose outside the pair and preserves raw SDL inside it.
It rejects ambiguous or missing delimiters. The checker verifies facts,
declarations, types, call ownership and the single-entry acyclic control
graph. Citation issues produce warnings without consuming repair attempts.
Incomplete responses use a separate retry budget and never enter scoring.

### Scoring and selection

The scorer computes `d = 1 - C_sem × C_flow × C_struct`.

- Semantic coverage matches normalized 12-character substrings in source
  quotes. A shorter unit must occur in full in one quote.
- Data-flow coherence checks value sources, including inter-action transfers
  represented by the ownership rules. A specific kind or binding can
  supply an input. Ordinary or unknown kinds and dynamic or unknown
  bindings do not establish an origin on their own.
- Structural completeness measures populated actions and connected calls.
  Density is recorded separately and does not enter the score.

The first valid candidate with `d < 0.4` wins. Otherwise the next iteration
refines the closest valid candidate, including after an invalid or worse
attempt. At budget exhaustion the pipeline publishes the best valid SDL
or reports a synthesis failure if none exists. `NO_CHANGE` does not impose
an additional stop condition.

### Result integrity

Stage 2 stores the selected iteration, accepted chain, true iteration indices,
attempt counts, scores and configuration fingerprint. Matching completed runs
are skipped. Compatible interrupted runs resume from the best candidate.
A prompt or parser change invalidates earlier synthesis fingerprints.
Use a separate output root to compare configurations without overwriting them.
See [resume, retries and diagnostics](../../README.md#reusing-results-and-resuming-a-run).

## Stage 3: Souffle detection + label export

Stage 3 is deterministic.

For each skill, it:

1. Checks its own fingerprint against the selected facts, SDL rules and
   exporter. For a fresh detection, it copies the rules into the run directory.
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

## Scopes and scoring

Use [the dataset map](../resources/dataset.md) to distinguish independent
development labels, frozen evaluation labels and historical paper studies.
For each skill, count each detected category once. Skill-level binary metrics
compare the presence of any category. Per-category metrics compare the
corresponding label. A skill-level match can have zero matching categories.

## Configuration

The [README](../../README.md#configuration) lists provider settings and
run controls. The CLI defaults to five CGRS iterations, three validation
repairs and five additional incomplete-response retries per iteration.
The shared transport supports Anthropic, OpenAI Chat, OpenAI Responses and
Kimi. DeepSeek uses the Anthropic-compatible path. The direct judge uses a
separate JSON contract requiring all eleven decisions.
