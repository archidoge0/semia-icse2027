# Semia-Audit

Semia-Audit is a static analysis pipeline for AI agent skills. It reads a
skill directory, inlines the skill documents and adjacent source files,
synthesizes Souffle facts, and emits security labels without executing the
skill.

The repository is built around the local corpus at
`resources/skills/skills/{owner}/{slug}/` and the CLI in `src/semia_audit/`.

## What the pipeline does

Semia-Audit currently runs in three stages:

| Stage | Name                             | Method        | Main outputs                                                                     |
| ----- | -------------------------------- | ------------- | -------------------------------------------------------------------------------- |
| 1     | Inline + semantic units          | Deterministic | `stage1_SKILLS_INLINED.md`, `stage1_metadata.json`, `stage1_semantic_units.json` |
| 2     | Souffle fact synthesis           | LLM           | `stage2_skill_facts.dl`, `stage2_metadata.json`                                  |
| 3     | Souffle detection + label export | Deterministic | `stage3_labels.csv`, raw `label_*.csv` in `stage3_souffle_output/`               |

At a high level:

```text
skill directory
  -> Stage 1: inline markdown + source files
  -> Stage 2: synthesize Souffle facts from the inlined document
  -> Stage 3: run Souffle rules and export security labels
```

Stage 3 maps findings into the canonical taxonomy loaded from
`resources/malicious_labels.txt` and `resources/vulnerable_labels.txt`,
including labels such as `ungated_irreversible_operation`,
`dangerous_execution_primitives`, `unsanitized_context_ingestion`, and
`implicit_egress_channels`.

## Requirements

- Python 3.11+
- [`uv`](https://docs.astral.sh/uv/)
- `souffle` available on `PATH` for Stage 3
- The skills corpus submodule initialized if you want to run against the local
  dataset
- LLM credentials for Stage 2
  - default provider: Anthropic
  - optional alternative: OpenAI-compatible endpoint

## AEC reviewer: quick reproduction

This section is the shortest path for an Artifact Evaluation Committee (AEC)
reviewer to reproduce the numbers reported in the paper. The detailed
[Quick start](#quick-start) below covers each step in more depth.

### A. One-time setup (~5 min)

```bash
git clone https://github.com/anthropics/semia-audit.git
cd semia-audit
uv sync                              # Python deps
make ensure-submodule                # fetch resources/skills corpus
cp .env.example .env                 # then fill in API keys (see below)
```

You will also need:

- `souffle` on `PATH` (Stage 3 detector). See the
  [official install guide](https://souffle-lang.github.io/install).
- LLM credentials in `.env`. The minimum to reproduce the main table is one
  Anthropic-compatible key (`SEMIA_AUDIT_ANTHROPIC_API_KEY`) plus one
  OpenAI-compatible key (`SEMIA_AUDIT_OPENAI_API_KEY`). The full
  ablation table additionally needs `SEMIA_AUDIT_DEEPSEEKV4_*`. All variables
  are documented in `.env.example`.

### B. Smoke test on a single skill (~1 min, ~$0.05)

Verifies the toolchain end-to-end before any expensive run:

```bash
make audit-all SKILL=4ormund/clawnads VERBOSE=1
```

Expected output: `output/stages/4ormund__clawnads/stage3_labels.csv` with one
row per detected label. If this fails, fix the environment before continuing.

### C. Main table — `vt_stratified_sample` (541 skills)

This is the dataset behind the paper's headline numbers (precision/recall vs.
VirusTotal and ClawHub, the 7-way ablation, per-category recall).

```bash
# 1. Run Semia (Stage 1+2+3) on the 541-skill stratified sample
make audit-all SCOPE=scope/vt_stratified_sample.scope VERBOSE=1

# 2. Run all ablations on the same scope
make ablation-pipeline-run     SCOPE=scope/vt_stratified_sample.scope
make ablation-iteration-run    SCOPE=scope/vt_stratified_sample.scope
make ablation-gpt53-run        SCOPE=scope/vt_stratified_sample.scope
make ablation-gpt54-run        SCOPE=scope/vt_stratified_sample.scope
make ablation-sonnet-run       SCOPE=scope/vt_stratified_sample.scope
make ablation-deepseekv4-run   SCOPE=scope/vt_stratified_sample.scope

# 3. Reconcile every number in eval.tex against the regenerated outputs
make agg-eval-report
```

Reviewer-facing artifacts after step 3:

| Paper artifact                    | File                                                    |
| --------------------------------- | ------------------------------------------------------- |
| End-to-end reconciliation report  | `output/eval_report.md`                                 |
| Corpus-level dataset stats        | `output/corpus_stats.json`                              |
| Inter-annotator agreement (IAA)   | `output/iaa_stats.json`                                 |
| Per-category recall table         | `output/per_category_recall.csv`                        |
| Stage 2 convergence stats         | `output/stage2_convergence.{json,csv}`                  |
| 7-way ablation comparison         | `output/vt_stratified_sample_ablation_full_comparison{,_summary}.csv` |
| Semia vs. VirusTotal vs. ClawHub  | `output/vt_stratified_sample_comparison{,_summary}.csv` |
| Zero-day candidate pool           | `output/zeroday/`                                       |

### D. Smaller dev datasets (sanity / debugging)

```bash
make audit-all SCOPE=scope/dev_mini_dataset.scope     # 10 skills
make audit-all SCOPE=scope/dev_dataset.scope          # 50 skills
make agg-dev-mini-comparison
make agg-dev-comparison
```

### Cost / time guidance

LLM cost dominates wall time. Approximate budget for the main table (step C
above), at provider list prices and `WORKERS=10`:

- Semia main run on 541 skills: ~1-2h, low tens of USD on Claude Opus 4.6.
- Each ablation on 541 skills: similar order of magnitude, varies by model.
- Aggregation (`make agg-eval-report`) is local-only and finishes in seconds.

Stage 2 is the only LLM-heavy stage; Stage 1 and Stage 3 are deterministic and
free. If a run is interrupted, rerun the same `make` target — completed
skills are cached under `output/stages/{run_id}/` and skipped.

### Determinism note

Stage 1 and Stage 3 are byte-deterministic given a fixed corpus snapshot.
Stage 2 calls a non-deterministic LLM, so per-skill facts will not be
bit-identical between runs, but the aggregate metrics in
`output/eval_report.md` should match the paper within the tolerances reported
there. The Stage 2 reviewer-chain converges via the plateau criteria
controlled by `SEMIA_AUDIT_STAGE2_*` env vars (see
[Configuration](#configuration)).

## Quick start

### 1. Install dependencies

```bash
git clone https://github.com/anthropics/semia-audit.git
cd semia-audit
uv sync
```

### 2. Configure the LLM

```bash
cp .env.example .env
```

Then set the credentials/endpoints you want to use.

Anthropic-compatible credentials:

```dotenv
SEMIA_AUDIT_ANTHROPIC_API_KEY=...
SEMIA_AUDIT_ANTHROPIC_ENDPOINT=
```

OpenAI-compatible endpoints are also supported:

```dotenv
SEMIA_AUDIT_OPENAI_API_KEY=...
SEMIA_AUDIT_OPENAI_ENDPOINT=
```

Provider/model selection lives in `Makefile`, not `.env`. The main knobs are:

- `AUDIT_LLM_PROVIDER` / `AUDIT_LLM_MODEL`
- `ABLATION_PIPELINE_PROVIDER` / `ABLATION_PIPELINE_MODEL`
- `ABLATION_GPT53_PROVIDER` / `ABLATION_GPT53_MODEL`
- `ABLATION_GPT54_PROVIDER` / `ABLATION_GPT54_MODEL`
- `ABLATION_DEEPSEEKV4_PROVIDER` / `ABLATION_DEEPSEEKV4_MODEL`

Override them per run, for example:

```bash
make audit-all SKILL=4ormund/clawnads AUDIT_LLM_PROVIDER=openai-responses AUDIT_LLM_MODEL=gpt-5.3-codex
```

For GPT-5 family models on OpenAI-compatible gateways, prefer
`openai-responses` over `openai`. In this repo, `make ablation-gpt54-run`
defaults to `openai-responses` for that reason.

`make ablation-deepseekv4-run` still uses the `anthropic` provider path, but
it can read `SEMIA_AUDIT_DEEPSEEKV4_API_KEY` and
`SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT` from `.env` for a dedicated DeepSeekV4
gateway.

`.env.example` is the source of truth for credentials/endpoints. `Makefile` is
the source of truth for provider/model defaults.

### 3. Initialize the skills corpus

```bash
make ensure-submodule
```

### 4. Install Souffle

Stage 3 shells out to the local `souffle` binary. If it is missing, the run
fails with an install hint that points to the official Souffle installation
guide.

### 5. Run a single skill

CLI:

```bash
uv run semia-audit run --stage all --skill 4ormund/clawnads -v
```

Makefile wrapper:

```bash
make audit-all SKILL=4ormund/clawnads VERBOSE=1
```

### 6. Run a scope file

A scope file contains one `owner/slug` per line.

CLI:

```bash
uv run semia-audit run --stage all --scope scope/dev_mini_dataset.scope -v
```

Makefile wrapper:

```bash
make audit-all SCOPE=scope/dev_mini_dataset.scope VERBOSE=1
```

For the full corpus, use the cheaper GPT-5.3 Codex shortcut:

```bash
make audit-all-skills VERBOSE=1
```

This is equivalent to running `scope/all_skills.scope` with
`AUDIT_LLM_PROVIDER=openai-responses` and `AUDIT_LLM_MODEL=gpt-5.3-codex`.
By default it also uses `--workers 4 --retry-rounds 1` to keep memory bounded
and retry transient failures later. When running `--stage all`, the pipeline
now advances batch-by-batch rather than finishing Stage 1 for the entire scope
first. Override with, for example:

```bash
make audit-all-skills WORKERS=2 RETRY_ROUNDS=2 VERBOSE=1
```

## CLI usage

The package exposes two subcommands:

```bash
uv run semia-audit --help
uv run semia-audit run --help
uv run semia-audit clean --help
```

Common examples:

```bash
# Run one stage
uv run semia-audit run --stage 1 --skill owner/slug
uv run semia-audit run --stage 2 --skill owner/slug
uv run semia-audit run --stage 3 --skill owner/slug

# Run the full pipeline
uv run semia-audit run --stage all --skill owner/slug

# Clean generated artifacts
uv run semia-audit clean --stage 2 --skill owner/slug
uv run semia-audit clean --stage all --scope scope/dev_mini_dataset.scope
```

Important behavior:

- `--stage` accepts `1`, `2`, `3`, or `all`
- `--skill` targets one skill in `owner/slug` format
- `--scope` targets a file with one skill id per line
- if you omit both `--skill` and `--scope`, the CLI defaults to
  `scope/dev_dataset.scope`

The `Makefile` wraps the same CLI and also exposes dataset-prep, labeling,
aggregation, and ablation helpers. Run `make help` to see the current target
list.

## Output layout

Runs write into `output/stages/{run_id}/`.

- Single-skill run id: `{owner}__{slug}`
- Scope run id: the scope filename stem, for example `dev_mini_dataset`

Example layout:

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

`stage3_labels.csv` currently has these columns:

```text
skill_id,label,finding,severity,details
```

Run-level manifests record how many skills were processed, succeeded, and
failed for each stage.

## Configuration

Credentials and endpoints from `.env`:

| Variable                                     | Purpose                                 |
| -------------------------------------------- | --------------------------------------- |
| `SEMIA_AUDIT_ANTHROPIC_API_KEY`              | Anthropic API key                       |
| `SEMIA_AUDIT_ANTHROPIC_ENDPOINT`             | Optional Anthropic-compatible endpoint  |
| `SEMIA_AUDIT_DEEPSEEKV4_API_KEY`             | DeepSeekV4 API key for Anthropic-compatible ablation runs |
| `SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT`            | DeepSeekV4 endpoint for Anthropic-compatible ablation runs |
| `SEMIA_AUDIT_OPENAI_API_KEY`                 | OpenAI-compatible API key               |
| `SEMIA_AUDIT_OPENAI_ENDPOINT`                | Optional OpenAI-compatible endpoint     |

Optional runtime env overrides:

| Variable                                     | Purpose                                 |
| -------------------------------------------- | --------------------------------------- |
| `SEMIA_AUDIT_LLM_TIMEOUT`                    | Shared LLM request timeout              |
| `SEMIA_AUDIT_LLM_MAX_RETRIES`                | Shared LLM retry budget                 |
| `SEMIA_AUDIT_LLM_THINKING_BUDGET`            | Anthropic extended-thinking budget      |
| `SEMIA_AUDIT_LLM_THINKING_ENABLED`           | Override thinking on or off             |
| `SEMIA_AUDIT_STAGE2_N_ITERATIONS`            | Stage 2 reviewer-chain iteration budget |
| `SEMIA_AUDIT_STAGE2_MAX_RETRIES`             | Stage 2 retries per iteration           |
| `SEMIA_AUDIT_STAGE2_PLATEAU_MIN_IMPROVEMENT` | Stage 2 plateau threshold               |
| `SEMIA_AUDIT_STAGE2_PLATEAU_PATIENCE`        | Stage 2 plateau patience                |
| `SEMIA_AUDIT_STAGE2_RESUME_FROM`             | Resume Stage 2 from a saved candidate   |
| `SEMIA_AUDIT_STAGE2_MAX_CONCURRENCY`         | Parallelism for Stage 2 over scopes     |
| `SEMIA_AUDIT_STAGE3_MAX_CONCURRENCY`         | Parallelism for Stage 3 over scopes     |

Provider/model defaults from `Makefile`:

| Variable                           | Purpose                                  |
| ---------------------------------- | ---------------------------------------- |
| `AUDIT_LLM_PROVIDER`               | Provider for `make audit-stage2/all`     |
| `AUDIT_LLM_MODEL`                  | Model for `make audit-stage2/all`        |
| `ABLATION_PIPELINE_PROVIDER`       | Provider for `make ablation-pipeline-run` |
| `ABLATION_PIPELINE_MODEL`          | Model for `make ablation-pipeline-run`   |
| `ABLATION_PIPELINE_MAX_WORKERS`    | Max workers for `make ablation-pipeline-run` |
| `ABLATION_GPT53_PROVIDER`          | Provider for `make ablation-gpt53-stage2` |
| `ABLATION_GPT53_MODEL`             | Model for `make ablation-gpt53-stage2`    |
| `ABLATION_GPT54_PROVIDER`          | Provider for `make ablation-gpt54-stage2` |
| `ABLATION_GPT54_MODEL`             | Model for `make ablation-gpt54-stage2`    |
| `ABLATION_DEEPSEEKV4_PROVIDER`     | Provider for `make ablation-deepseekv4-stage2` |
| `ABLATION_DEEPSEEKV4_MODEL`        | Model for `make ablation-deepseekv4-stage2` |

For exact defaults, use `.env.example`, `Makefile`, and the Stage 2 source in
`src/semia_audit/stage2_facts/__init__.py`.

## MCP server

This repo ships a thin stdio MCP wrapper around the existing CLI:

- server module: `semia_audit.mcp_server`
- tool name: `run_skill_stages`
- scope: one skill at a time
- behavior: optionally clean existing outputs, run stages 1-3, return artifacts,
  manifests, and execution logs

Run it locally:

```bash
make mcp-serve
```

Or through the installed entry point:

```bash
uv run semia-audit-mcp
```

To register it in local Codex:

```bash
codex mcp add semia-audit \
  --env PYTHONPATH=$PWD/src \
  -- $PWD/.venv/bin/python -m semia_audit.mcp_server
```

Example usage from a client:

```text
Use the semia-audit MCP tool `run_skill_stages` for skill `4ormund/clawnads`.
```

## Repository layout

| Path                  | Purpose                                                       |
| --------------------- | ------------------------------------------------------------- |
| `src/semia_audit/`    | Main CLI, pipeline, LLM client, and stages 1-3                |
| `src/ablation_study/` | LLM-as-judge ablation workflow                                |
| `docs/semia_audit/`   | Architecture notes, SDL schema, Souffle rules                 |
| `docs/resources/`     | Dataset notes                                                 |
| `scripts/`            | Dataset prep, labeling, aggregation, and analysis utilities   |
| `resources/skills/`   | Local skills corpus submodule                                 |
| `scope/`              | Scope files listing `owner/slug` ids                          |
| `output/`             | Generated manifests, artifacts, labels, and benchmark outputs |

## Related docs

- [Architecture overview](docs/semia_audit/overall.md)
- [Dataset snapshot](docs/resources/dataset.md)
- [Worked example](EXAMPLE.md)

## Notes on drift

This README is intentionally centered on the current CLI and file layout rather
than historical experiments. If behavior changes, prefer updating:

- `README.md` for user entry points
- `.env.example` for configuration defaults
- `docs/semia_audit/overall.md` for architecture details
