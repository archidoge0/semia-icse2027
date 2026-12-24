# SEMIA (ICSE 2027 Research Artifact)

This repository contains the **research prototype, benchmark datasets, and experimental evaluation artifacts** for our ICSE 2027 paper, *"Interpretable Security Analysis of Agent Skills"*.

> **Looking for a ready-to-use tool?** This repository is structured for paper reproduction and benchmark evaluation. For a cleaner, more user-friendly software package to audit agent skills in practice, please use **[berabuddies/Semia](https://github.com/berabuddies/Semia)**.

## Citation

If you use SEMIA, our risk taxonomy, or the benchmark datasets in your research, please cite:

```bibtex
@inproceedings{wen2027semia,
  author    = {Wen, Hongbo and Li, Ying and Liu, Hanzhi and Shou, Chaofan and Chen, Yanju and Tian, Yuan and Feng, Yu},
  title     = {Interpretable Security Analysis of Agent Skills},
  booktitle = {Proceedings of the IEEE/ACM 49th International Conference on Software Engineering (ICSE)},
  year      = {2027}
}
```

## Overview

SEMIA statically analyzes hybrid AI agent skills (natural-language policies paired with scripts and manifests) in three stages without executing untrusted skill code:

| Stage | Component | Method | Key Outputs |
| :---: | :--- | :--- | :--- |
| **1** | Skill inlining & segmentation | Deterministic | `stage1_SKILLS_INLINED.md`, `stage1_semantic_units.json` |
| **2** | CGRS fact synthesis (SDL) | LLM + deterministic validator | `stage2_skill_facts.dl`, `stage2_metadata.json` |
| **3** | Security policy checking | Soufflé Datalog + provenance | `stage3_labels.csv`, `stage3_witnesses.json` |

## Reproducing Paper Results (Offline)

All saved paper tables and figures can be verified offline in seconds using only the Python 3.11+ standard library (no API keys or model calls required):

```bash
make verify-paper
```

- **Main 541-skill evaluation, baselines & backend sensitivity (Table II, Figures 8–10):** see [`output/backend_eval/README.md`](output/backend_eval/README.md).
- **Taxonomy derivation, 54-skill fact audit, 92-witness ratings & 100-skill cross-ecosystem validation (Table I, RQ3–RQ4):** see [`output/README.md`](output/README.md) and [`docs/resources/dataset.md`](docs/resources/dataset.md).
- **Optional Soufflé detector replay (no LLM calls):** with [`souffle`](https://souffle-lang.github.io/install) installed, run `python3 -B output/backend_eval/replay.py`.

## Running Fresh Audits

### 1. Setup

Requires Python 3.11+, [`uv`](https://docs.astral.sh/uv/), [`souffle`](https://souffle-lang.github.io/install) on `PATH`, and an LLM API key (Anthropic by default, or OpenAI-compatible):

```bash
uv sync
make ensure-submodule          # fetch pinned resources/skills corpus
cp .env.example .env           # configure SEMIA_AUDIT_ANTHROPIC_API_KEY (or OPENAI_*)
```

### 2. Audit a Single Skill & Export Witnesses

```bash
make audit-all SKILL=4ormund/clawnads
make audit-witness SKILL=4ormund/clawnads
```

Outputs are written to `output/stages/4ormund__clawnads/` (`stage3_labels.csv` and derivation trees in `stage3_witnesses.json`).

### 3. Run Benchmarks & Ablations

```bash
# Main 541-skill stratified evaluation (default backend: claude-opus-4-6)
make audit-all SCOPE=scope/vt_stratified_sample.scope

# Component & LLM backend ablations on the same scope
make ablation-pipeline-run     SCOPE=scope/vt_stratified_sample.scope
make ablation-iteration-run    SCOPE=scope/vt_stratified_sample.scope
make ablation-sonnet-run       SCOPE=scope/vt_stratified_sample.scope
make ablation-gpt53-run        SCOPE=scope/vt_stratified_sample.scope
make ablation-gpt54-run        SCOPE=scope/vt_stratified_sample.scope
make ablation-deepseekv4-run   SCOPE=scope/vt_stratified_sample.scope

# Aggregate fresh run metrics
make agg-eval-report
```

Provider and model defaults can be overridden per invocation (e.g., `AUDIT_LLM_PROVIDER=openai-responses AUDIT_LLM_MODEL=gpt-5.3-codex`). Run `make help` or `uv run semia-audit --help` for all CLI and Makefile targets.

## Repository Layout

| Path | Description |
| :--- | :--- |
| `src/semia_audit/` | Core CLI, Stage 1 inliner, Stage 2 CGRS synthesizer, Stage 3 Soufflé runner & witness exporter |
| `src/ablation_study/` | Direct LLM-as-judge baseline (`SEMIA*`) and ablation evaluators |
| `docs/semia_audit/` | SDL schema (`skill_description_lang.dl`) and Datalog security policies (`skill_dl_static_analysis.dl`) |
| `docs/annotation-guide.md` | Shared behavioral definitions and 11-category risk annotation guide |
| `scope/` | Skill ID lists (`dev_146`, `vt_stratified_sample`, `fact_fidelity_54`, `ext_markets`, etc.) |
| `resources/` | Taxonomy label lists, adjudicated benchmark annotations (`sample_data/`), and skills submodule |
| `scripts/` | Offline paper verification (`scripts/paper/`), dataset sampling, and aggregation scripts |
| `output/` | Frozen camera-ready evaluation archives (`taxonomy/`, `backend_eval/`, `fact_fidelity/`, `witness_eval/`, `ext_markets/`) |

## Safety Notice & License

- **Safety notice:** The benchmark datasets and inlined skill snapshots include real-world skills containing vulnerable or risky behavior collected for research evaluation. SEMIA performs static analysis over source text without executing skill code; **do not execute** untrusted benchmark scripts directly on an unisolated host.
- **License:** Released under the [Apache License 2.0](LICENSE).
