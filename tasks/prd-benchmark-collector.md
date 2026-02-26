# PRD: Benchmark Collector Agent

## Introduction

The **Benchmark Collector** is the first agent in the Semia-Audit benchmark pipeline. It is responsible for enumerating all skills from the OpenClaw SkillHub (ClawHub) and producing a canonical CSV that lists each skill with enough metadata for downstream labeling and testing. This CSV is the single source of truth for "which skills are in the benchmark" and must record provenance (e.g., source URL, snapshot date) so that labels and paper write-ups can cite where each skill came from.

**Context:** Semia-Audit is a static-analysis research project that detects Semantic–Code Mismatches (SCM) in AI agent skills. The benchmark will support a security-status report and a taxonomy of SCM vulnerabilities; every skill in the benchmark must be traceable to SkillHub and to the collection run.

## Goals

- Enumerate **all** skills available from OpenClaw SkillHub (https://github.com/openclaw/clawhub; live registry https://clawhub.ai).
- Produce a **single standard CSV** with one row per skill, including identifiers, metadata, and source links.
- Record **provenance** for each row (e.g., registry source, collection date, optional commit/snapshot ID) so labels and the paper can cite sources.
- Keep the implementation **pure Python** and CLI-friendly (no UI); output is CSV only.
- Design the CSV schema so that downstream agents (Labeler, Tester, Checker) can consume it without modification.

## Repository layout and pipeline file locations

- **Implementation:** All Collector code lives under **`src/semia_benchmark`** (e.g. `semia_benchmark/collector.py` or submodules).
- **Default output path:** **`output/benchmark.csv`** (project root; configurable via CLI). Downstream agents (Labeler, Tester, Checker) MUST use and verify this path when consuming the Collector’s output.
- **Documentation:** The canonical output path and schema MUST be documented so that downstream agents know where to read from and how to validate that the file exists before running.

## User Stories

### US-001: Define and document the benchmark CSV schema
**Description:** As a maintainer, I need a fixed CSV schema so that all tools and the paper use the same columns and semantics.

**Acceptance Criteria:**
- [ ] Schema document (e.g., `docs/benchmark-schema.md` or inline in this repo) lists every column name, type, and meaning.
- [ ] At minimum, columns include: skill_id, name, description, source_url, source_type (e.g., clawhub), collected_at (ISO date), and any fields needed for provenance (e.g., registry_version or snapshot_ref).
- [ ] Schema allows optional columns for downstream use (e.g., placeholder columns for binary_label, multi_label, label_source_url) without requiring the Collector to fill them.
- [ ] README or doc explains how to interpret the CSV and where it is produced (e.g., `output/benchmark.csv`).

### US-002: Implement SkillHub enumeration (list all skills)
**Description:** As a developer, I need a Python script that discovers every skill available from OpenClaw SkillHub so we can build the benchmark list.

**Acceptance Criteria:**
- [ ] Script uses the ClawHub registry (e.g., public API, `clawhub` CLI, or documented scraping of clawhub.ai / GitHub) to obtain the full list of skills.
- [ ] Each skill has a stable identifier (e.g., slug or name+owner) usable as a primary key in the CSV.
- [ ] Script runs non-interactively (no prompts) and prints or writes the list in a machine-readable form (e.g., JSON or CSV).
- [ ] Documentation states the exact data source (e.g., "ClawHub public API", "clawhub list", or "GitHub repo index") and any rate limits or auth requirements.

### US-003: Enrich each skill with metadata required for the CSV
**Description:** As a downstream agent, I need each row in the benchmark CSV to include name, description, and source URLs so that Labeler and Tester can resolve skills and cite sources.

**Acceptance Criteria:**
- [ ] For each enumerated skill, the Collector fetches or derives: name, description (or summary), and at least one source_url (e.g., SkillHub skill page or GitHub repo).
- [ ] Metadata is written into the CSV according to the defined schema; no required column is left empty for enumerated skills (use empty string or N/A only when the registry does not provide the field).
- [ ] Collection run records collected_at (and optionally snapshot/version) so that provenance is clear for the paper.

### US-004: Produce the canonical benchmark CSV and validate it
**Description:** As a user, I need a single CSV file that conforms to the schema and passes a quick validation so that bugs are caught before passing to Labeler/Tester.

**Acceptance Criteria:**
- [ ] Script outputs the benchmark CSV to the default path `output/benchmark.csv` (or a path set via `--output`); this path is the **contract** for downstream agents.
- [ ] CSV is valid (parseable by Python csv module or pandas), UTF-8, and uses a consistent delimiter (e.g., comma); headers match the schema.
- [ ] A validation step (e.g., `--validate` or separate script) checks that required columns exist and that key fields (e.g., skill_id, source_url) are non-empty for each row; validation failures are reported with row index or skill_id.
- [ ] Typecheck/lint passes for the collector codebase.

### US-005: Document how to run the Collector and interpret output
**Description:** As a researcher or operator, I need clear instructions to run the Collector and to confirm the output before sending it to the Labeler.

**Acceptance Criteria:**
- [ ] README or `docs/benchmark-collector.md` describes: prerequisites (Python version, optional `clawhub` CLI or API keys), how to run the collector, and where the CSV is written.
- [ ] Document states the expected row count order of magnitude (e.g., "all skills in SkillHub" so reviewers can sanity-check).
- [ ] Optional: one-line example command (e.g., `uv run python -m semia_benchmark.collector --output output/benchmark.csv`) and how to run validation.

## Functional Requirements

- FR-1: The Collector MUST enumerate every skill available from the OpenClaw SkillHub (ClawHub) at run time.
- FR-2: The Collector MUST output a single CSV file whose schema is documented and includes at least: skill_id, name, description, source_url, source_type, collected_at, and provenance-related fields.
- FR-3: The Collector MUST record provenance (source URL and collection time) for each skill so that labels and the paper can cite sources.
- FR-4: The implementation MUST live under **`src/semia_benchmark`** and be pure Python; invocation via CLI or `python -m semia_benchmark.collector`.
- FR-5: A validation step MUST exist to verify CSV schema and required fields before the file is used by downstream agents.

## Non-Goals

- The Collector does NOT assign any security labels (binary or multi-label); that is the responsibility of the Labeler and Tester agents.
- The Collector does NOT call or execute skills; it only enumerates and records metadata.
- The Collector does NOT modify the ClawHub registry or any remote API beyond read-only discovery.
- No interactive prompts or manual curation in the default run; the scope is "all SkillHub skills" as defined by the chosen data source.

## Technical Considerations

- ClawHub offers a web app (clawhub.ai), CLI (`clawhub search`, `clawhub list`, `clawhub inspect`), and likely an API (see `packages/schema`); the Collector should use the most stable, documented interface (CLI or public API) and document which one is used.
- If the registry is large, consider pagination or streaming to avoid memory issues; the final CSV can still be one file.
- CSV should use a standard format (e.g., RFC 4180) so that Excel and pandas both handle it; optional: quote fields that may contain commas or newlines.

## Success Metrics

- All skills listed on OpenClaw SkillHub at collection time appear in the output CSV exactly once.
- Downstream agents (Labeler, Tester, Checker) can read the CSV without schema changes.
- Provenance is sufficient to cite "Skill X from SkillHub, collected at date Y" in the paper and in label source links.

## Open Questions

- Preferred primary key for skills: slug from registry vs. name+owner vs. URL? (Recommend documenting the choice in the schema.)
- Should the Collector support incremental update (e.g., only new/changed skills) in a later iteration, or is full refresh per run sufficient for the first version?

---

*This PRD is for the Semia-Audit Benchmark Collector agent. Output is intended to be reviewed before use; after one trial run, the CSV schema and column set can be confirmed with the stakeholder.*
