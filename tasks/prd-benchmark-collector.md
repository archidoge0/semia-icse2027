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
- Support **checkpoint/resume**: the collector can be interrupted and restarted without losing progress; it picks up from the last successfully persisted batch.
- **Incremental output**: after each batch of skills is fetched and enriched, immediately flush artifacts to disk and update the CSV, so that operators can monitor progress in real time and intervene if needed.

## Repository layout and pipeline file locations

- **Implementation:** All Collector code lives under **`src/semia_benchmark`** (e.g. `semia_benchmark/collector.py` or submodules).
- **Default output path:** **`output/benchmark.csv`** (project root; configurable via CLI). Downstream agents (Labeler, Tester, Checker) MUST use and verify this path when consuming the Collector's output.
- **Default artifact directory:** **`output/skills/`** — SKILL.md files are saved as `output/skills/{owner}/{slug}/SKILL.md`.
- **Checkpoint file:** **`output/.collector-checkpoint.json`** — stores the cursor/offset and the set of already-processed skill slugs so that a resumed run skips completed work.
- **Documentation:** The canonical output path and schema MUST be documented so that downstream agents know where to read from and how to validate that the file exists before running.

## User Stories

### US-001: Define and document the benchmark CSV schema
**Description:** As a maintainer, I need a fixed CSV schema so that all tools and the paper use the same columns and semantics.

**Acceptance Criteria:**
- [ ] Schema document (e.g., `docs/benchmark-schema.md` or inline in this repo) lists every column name, type, and meaning.
- [ ] At minimum, columns include: skill_id, name, description, source_url, source_type, collected_at (ISO date), and any fields needed for provenance (e.g., registry_version or snapshot_ref).
- [ ] Schema allows optional columns for downstream use (e.g., placeholder columns for binary_label, multi_labels, label_source_url) without requiring the Collector to fill them.
- [ ] README or doc explains how to interpret the CSV and where it is produced (e.g., `output/benchmark.csv`).

### US-002: Implement SkillHub enumeration (list all skills)
**Description:** As a developer, I need a Python script that discovers every skill available from OpenClaw SkillHub so we can build the benchmark list.

**Acceptance Criteria:**
- [ ] Script uses the ClawHub registry (e.g., public API, `clawhub` CLI, or documented scraping of clawhub.ai / GitHub) to obtain the full list of skills.
- [ ] Each skill has a stable identifier (e.g., slug or name+owner) usable as a primary key in the CSV.
- [ ] Script runs non-interactively (no prompts) and prints or writes the list in a machine-readable form (e.g., JSON or CSV).
- [ ] Documentation states the exact data source (e.g., "ClawHub public API", "clawhub list", or "GitHub repo index") and any rate limits or auth requirements.
- [ ] **Resilience:** List/pagination requests handle transient API failures (e.g. retry with backoff on 5xx); `docs/benchmark-collector.md` Troubleshooting documents known API quirks (e.g. 500 on cursor, User-Agent requirement) so operators and the agent can debug. (The agent has ongoing debug capability: iterate when failures are reported.)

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

### US-006: Checkpoint/resume — survive interruptions without data loss
**Description:** As an operator, I need the collector to persist its progress after every batch so that if the process crashes, is killed, or hits an unrecoverable API error, I can restart it and it resumes from where it left off instead of starting over.

**Acceptance Criteria:**
- [ ] A checkpoint file (default: `output/.collector-checkpoint.json`) is created or updated after each successfully processed batch.
- [ ] The checkpoint records at minimum: the API pagination cursor (or equivalent offset), the list of skill slugs already processed through enrichment and artifact download, and a timestamp.
- [ ] On startup, if a checkpoint file exists, the collector reads it and skips already-completed work (i.e., resumes from the saved cursor/offset).
- [ ] A `--fresh` or `--no-resume` CLI flag forces the collector to ignore any existing checkpoint and start from scratch.
- [ ] The checkpoint file is deleted (or marked complete) after a successful full run so that the next invocation starts fresh by default.
- [ ] Documentation explains the checkpoint/resume mechanism and how to reset it.

### US-007: Incremental output — flush artifacts and update CSV after each batch
**Description:** As an operator, I need to see progress in real time: after each batch of skills is fetched, the CSV and artifact files should be written to disk immediately, so I can inspect partial results, monitor progress, and intervene (e.g., stop early or adjust parameters) without waiting for the entire run to finish.

**Acceptance Criteria:**
- [ ] The collector processes skills in batches (one batch = one page of API results, typically up to 100 skills).
- [ ] After each batch is enumerated and enriched, the batch's records are **appended** to (or the full CSV is rewritten with all accumulated records at) `output/benchmark.csv`.
- [ ] After each batch, any SKILL.md artifacts for that batch are downloaded and saved to `output/skills/` before proceeding to the next batch.
- [ ] After each batch, the checkpoint file is updated (see US-006).
- [ ] The CSV on disk is always in a valid, parseable state (i.e., has a header row and all previously completed records) — never a partial write that leaves the file corrupted.
- [ ] Progress is printed to stderr after each batch (e.g., "Batch 3/N: 300 skills collected, 285 artifacts saved").
- [ ] The `--no-artifacts` flag still works and skips artifact download per batch.

## Functional Requirements

- FR-1: The Collector MUST enumerate every skill available from the OpenClaw SkillHub (ClawHub) at run time.
- FR-2: The Collector MUST output a single CSV file whose schema is documented and includes at least: skill_id, name, description, source_url, source_type, collected_at, and provenance-related fields.
- FR-3: The Collector MUST record provenance (source URL and collection time) for each skill so that labels and the paper can cite sources.
- FR-4: The implementation MUST live under **`src/semia_benchmark`** and be pure Python; invocation via CLI or `python -m semia_benchmark.collector`.
- FR-5: A validation step MUST exist to verify CSV schema and required fields before the file is used by downstream agents.
- FR-6: The Collector MUST persist progress to a checkpoint file after each batch and support resuming from a checkpoint on restart.
- FR-7: The Collector MUST flush enriched records to the CSV and download artifacts to disk after each batch, so that output is incrementally available during the run.
- FR-8: The CSV on disk MUST always be in a valid state (header + all completed records) even while the collector is still running.

## Dependencies and limitations

- **ClawHub API availability:** The Collector depends on the public ClawHub API (https://clawhub.ai). The API may return 500 or other errors (e.g. on certain cursor values or when overloaded). Acceptance criteria do **not** require "a live run must always succeed," but the Collector **should** improve robustness when such failures are observed (see Resilience below).
- **Manual verification:** When the API is up, operators can run the collector from the repo root and confirm that `output/benchmark.csv` and (if not using `--no-artifacts`) `output/skills/` are produced. That check is manual or CI-only when the API is known to be reachable.
- **Using Ralph:** Keep acceptance criteria to what Ralph can verify without requiring a live API: code, schema docs, validation logic, CLI flags, and typecheck. Do **not** add "run the collector and assert output exists" as a hard criterion. Ralph **does** have ongoing debug responsibility: when 500s or other API failures are reported, Ralph should iterate on robustness (retries, backoff, troubleshooting docs) and document known API quirks.

## Resilience and agent debug capability

- **In scope for the agent:** When the Collector hits API errors (e.g. 500 on list with cursor, while a simple curl without cursor works), the implementing agent (e.g. Ralph) **should** improve client-side behaviour and docs rather than treat "API is down" as out of scope. This includes: retry with backoff on 5xx, documenting known quirks (e.g. "500 on cursor pagination") in `docs/benchmark-collector.md` Troubleshooting, and ensuring headers (e.g. User-Agent) match what works in curl.
- **Acceptance:** Robustness work is part of US-002 (enumeration) and US-004 (pipeline): the Collector should handle transient 5xx (e.g. retry with backoff) and the docs should describe observed API behaviour and workarounds. The agent has ongoing debug capability — it can and should iterate on these improvements when failures are reported.
- **Checkpoint as resilience:** The checkpoint/resume mechanism (US-006) is itself a resilience feature — if an unrecoverable error occurs mid-run, the operator restarts the collector and it picks up from the last successful batch instead of re-fetching everything.

## Non-Goals

- The Collector does NOT assign any security labels (binary or multi-label); that is the responsibility of the Labeler and Tester agents.
- The Collector does NOT call or execute skills; it only enumerates and records metadata.
- The Collector does NOT modify the ClawHub registry or any remote API beyond read-only discovery.
- No interactive prompts or manual curation in the default run; the scope is "all SkillHub skills" as defined by the chosen data source.

## Technical Considerations

- ClawHub offers a web app (clawhub.ai), CLI (`clawhub search`, `clawhub list`, `clawhub inspect`), and likely an API (see `packages/schema`); the Collector should use the most stable, documented interface (CLI or public API) and document which one is used.
- If the registry is large, consider pagination or streaming to avoid memory issues; the final CSV can still be one file.
- CSV should use a standard format (e.g., RFC 4180) so that Excel and pandas both handle it; optional: quote fields that may contain commas or newlines.
- **Batch processing loop:** The natural batch boundary is one API page (up to 100 skills). Within each batch: enumerate → enrich → write/append CSV → download artifacts → update checkpoint. This keeps memory usage bounded and gives the operator timely feedback.
- **CSV append strategy:** Two viable approaches: (a) rewrite the entire CSV from accumulated in-memory records after each batch (simple, correct, fine for <10 K rows); (b) append-only with a header written once (more efficient, but requires care on resume to avoid duplicate headers). Either is acceptable; choose whichever is simpler to implement correctly.
- **Checkpoint file format:** JSON with at minimum `{ "cursor": "...", "processed_slugs": [...], "updated_at": "..." }`. Keep it small and human-readable for debugging.

## Success Metrics

- All skills listed on OpenClaw SkillHub at collection time appear in the output CSV exactly once.
- Downstream agents (Labeler, Tester, Checker) can read the CSV without schema changes.
- Provenance is sufficient to cite "Skill X from SkillHub, collected at date Y" in the paper and in label source links.
- Download the skills and relevant artifacts to `output` folder.
- A collector run that is interrupted at any point can be resumed and will produce the same final output as an uninterrupted run.
- Operators can see partial results on disk (CSV rows + artifact files) growing after each batch during a live run.

## Open Questions

- Preferred primary key for skills: slug from registry vs. name+owner vs. URL? (Recommend documenting the choice in the schema.)
- Should the Collector support incremental update (e.g., only new/changed skills) in a later iteration, or is full refresh per run sufficient for the first version?

---

*This PRD is for the Semia-Audit Benchmark Collector agent. Output is intended to be reviewed before use; after one trial run, the CSV schema and column set can be confirmed with the stakeholder.*
