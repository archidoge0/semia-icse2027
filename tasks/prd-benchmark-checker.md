# PRD: Benchmark Checker Agent

## Introduction

The **Benchmark Checker** is the fourth and final agent in the Semia-Audit benchmark pipeline. It consumes the **merged outputs** of the Collector, Labeler, and Tester and (1) **normalizes multi-labels** into a taxonomy of **no more than 10 risk categories** (including one “Other” for rare or uncategorized types), and (2) **validates the benchmark** for obvious bugs and anomalies (e.g., >50% of skills marked as risky, only one or two multi-label categories present, or total skill count below 100). The Checker produces a **sanitized, taxonomy-aligned benchmark** and an **anomaly report** suitable for the paper and for downstream analysis.

**Context:** Semia-Audit researches Semantic–Code Mismatches (SCM) in AI agent skills. The Labeler and Tester produce diverse free-form multi-labels; the Checker maps them to a fixed taxonomy so that the paper can report “N skills in category X”. It also acts as a quality gate so that collection or labeling bugs (e.g., everything marked risky, or too few skills) are flagged before publication.

## Goals

- **Ingest** the Collector CSV plus Labeler and Tester label outputs (binary and multi-labels, with source info).
- **Normalize multi-labels** into a **taxonomy of at most 10 categories**, including one category named “Other” for infrequent or uncategorized risk types; document the taxonomy and the mapping rules (e.g., keyword or similarity-based).
- **Detect anomalies** such as: (a) more than 50% of skills with “has_risk”, (b) multi-labels collapsing to only one or two categories, (c) benchmark size below 100 skills, (d) missing or invalid columns, (e) duplicate or inconsistent skill_ids. Produce an **anomaly report** (e.g., JSON or Markdown) listing each issue and affected skills or counts.
- **Output** a **final benchmark artifact** (e.g., CSV or JSON) with taxonomy-normalized multi-labels and optional reconciled binary labels, plus the anomaly report, so that the dataset is ready for the paper and for reproducibility.

## Repository layout and pipeline file locations

- **Implementation:** All Checker code lives under **`src/semia_benchmark`** (e.g. `semia_benchmark/checker.py` or submodules).
- **Upstream inputs (required):** The Checker MUST **check that the following files exist** at their default paths before running; if any is missing, exit with a clear error and do not proceed:
  - **`output/benchmark.csv`** (Collector output)
  - **`output/benchmark-labeled.csv`** (Labeler output)
  - **`output/benchmark-tester.csv`** (Tester output)
  Optionally, **`output/tester-logs/`** may be referenced for evidence; document whether the Checker requires it or only the CSV.
- **Default output paths:** **`output/benchmark-final.csv`** (final benchmark), **`output/anomaly-report.json`** (or `.md`). Document these so operators know where to find results.

## User Stories

### US-001: Define the taxonomy of risk categories (≤10, including Other)
**Description:** As a maintainer, I need a fixed list of at most 10 risk categories (e.g., “Privilege escalation”, “Data leak”, “Arbitrary file write”, “Other”) so that all multi-labels can be mapped consistently for the paper.

**Acceptance Criteria:**
- [ ] A config or schema file (e.g., `config/taxonomy.json` or `docs/benchmark-taxonomy.md`) defines the exact category names and, optionally, keywords or rules used to map free-form labels to each category.
- [ ] One category MUST be named “Other” (or equivalent) for risks that do not fit the named categories.
- [ ] Taxonomy is documented so that Labeler/Tester multi-label strings can be mapped by the Checker (e.g., “env_read” → “Data leak”, “delete_file” → “Arbitrary file write”).
- [ ] No implementation of mapping logic required in this story; definition and documentation only.

### US-002: Ingest Collector, Labeler, and Tester outputs and merge by skill_id
**Description:** As the Checker, I need to load the Collector CSV and the Labeler and Tester label outputs, then merge them by skill_id so that each skill has one row with binary labels (human and/or AI) and raw multi-labels from both sources.

**Acceptance Criteria:**
- [ ] Script **verifies that all upstream outputs exist** at their default paths before running: `output/benchmark.csv`, `output/benchmark-labeled.csv`, `output/benchmark-tester.csv`; if any is missing, exit with a clear error listing the missing path(s).
- [ ] Script accepts configurable paths for: Collector CSV, Labeler output (CSV or JSON), Tester output (CSV or JSON); defaults are the paths above.
- [ ] Merge is keyed by skill_id (or the primary key used by Collector); skills present in Collector but missing in Labeler/Tester are retained with null or “unknown” labels where appropriate.
- [ ] Merged dataset is available in memory or as an intermediate artifact (e.g., merged CSV) with columns for: skill_id, binary_label_human, binary_label_ai, multi_labels_human (raw), multi_labels_ai (raw), and source URLs or log paths as needed.
- [ ] Typecheck/lint passes for ingestion and merge code (under `src/semia_benchmark`).

### US-003: Map raw multi-labels to the taxonomy (≤10 categories)
**Description:** As a downstream consumer, I need each skill’s multi-labels (from Labeler and Tester) to be replaced or supplemented by taxonomy-normalized categories so that the final benchmark has at most 10 category values.

**Acceptance Criteria:**
- [ ] For each skill, raw multi-labels (human and AI) are mapped to the defined taxonomy using configurable rules (e.g., keyword matching, synonym list, or simple similarity); unmapped or ambiguous labels go to “Other”.
- [ ] Output includes a column (or columns) such as taxonomy_category or taxonomy_categories (if a skill can have multiple taxonomy categories) with values only from the defined list of ≤10 categories.
- [ ] Mapping logic is documented (e.g., “labels containing ‘privilege’ or ‘escalation’ → Privilege escalation”); optional: emit a mapping report (raw_label → taxonomy_category) for auditing.
- [ ] Typecheck/lint passes.

### US-004: Implement anomaly checks and generate anomaly report
**Description:** As a researcher, I need the Checker to flag likely bugs or data issues so that we do not publish a benchmark with obvious errors.

**Acceptance Criteria:**
- [ ] The following checks are implemented and reported:
  - **Risk rate:** If the fraction of skills with binary_label “has_risk” (from either human or AI) exceeds 50%, add an anomaly “High risk rate: X% of skills marked as having risk (threshold 50%)”.
  - **Category diversity:** If the normalized taxonomy has only 1 or 2 distinct categories (excluding “Other”), add an anomaly “Low category diversity: only N taxonomy categories present”.
  - **Benchmark size:** If total number of skills is below 100, add an anomaly “Benchmark size below 100: N skills (minimum 100 expected)”.
  - **Data quality (optional):** Missing required columns, duplicate skill_ids, or inconsistent binary labels between human and AI (e.g., both present but conflicting) are reported as anomalies.
- [ ] Anomaly report is written to a configurable path (e.g., `output/anomaly-report.json` or `.md`) with at least: list of anomaly names, description, and affected counts or skill_ids; severity or “warning” vs “error” is optional.
- [ ] Script exits with non-zero status if any “error”-level anomaly is present (e.g., benchmark size < 100), or document that anomalies are advisory only; behavior is documented.
- [ ] Typecheck/lint passes.

### US-005: Produce final benchmark artifact and documentation
**Description:** As a consumer of the benchmark, I need a single final artifact (CSV or JSON) with taxonomy-normalized multi-labels and optional reconciled binary labels, plus clear documentation of the taxonomy and anomaly semantics.

**Acceptance Criteria:**
- [ ] Checker writes the final benchmark to the default path **`output/benchmark-final.csv`** (or configurable); schema includes skill_id, all provenance columns from Collector, binary_label (reconciled or separate human/AI), taxonomy_categories, and source URLs or log paths as needed.
- [ ] README or `docs/benchmark-checker.md` describes: **upstream paths that must exist** (`output/benchmark.csv`, `output/benchmark-labeled.csv`, `output/benchmark-tester.csv`), output paths (`output/benchmark-final.csv`, `output/anomaly-report.json`), taxonomy file, and how to interpret anomalies and taxonomy categories for the paper.
- [ ] Final artifact is valid (parseable, no duplicate skill_ids if intended) and ready for use in the paper and in follow-up analysis.
- [ ] Typecheck/lint passes.

## Functional Requirements

- FR-1: The Checker MUST ingest the Collector CSV and the Labeler and Tester label outputs and merge them by skill_id.
- FR-2: The Checker MUST normalize multi-labels into a taxonomy of **no more than 10 categories**, including one named “Other”.
- FR-3: The Checker MUST run at least the following anomaly checks: risk rate >50%, taxonomy diversity ≤2 categories, benchmark size <100; results MUST be written to an anomaly report.
- FR-4: The Checker MUST produce a final benchmark artifact (CSV or JSON) with taxonomy-normalized categories and optional reconciled binary labels.
- FR-5: The taxonomy and mapping rules MUST be configurable (e.g., via config file) so that categories can be updated without code changes.
- FR-6: The Checker MUST **check that all upstream outputs exist** at their configured paths (default: `output/benchmark.csv`, `output/benchmark-labeled.csv`, `output/benchmark-tester.csv`) before running; if any is missing, exit with an error and do not proceed. Implementation MUST live under **`src/semia_benchmark`**.

## Non-Goals

- The Checker does NOT re-run the Collector, Labeler, or Tester; it only consumes their outputs.
- The Checker does NOT assign new labels from scratch; it only normalizes and merges existing labels.
- The Checker does NOT fix anomalies automatically (e.g., it does not delete skills to meet the 100 minimum); it only reports them. Remediation is left to the operator.
- No requirement to resolve conflicts between human and AI binary labels automatically; the final artifact can retain both and let the paper define reconciliation.

## Technical Considerations

- Taxonomy: start with a small list (e.g., 5–7 named categories + “Other”) based on common SCM types (privilege escalation, data leak, arbitrary file write, code execution, prompt injection, etc.); expand later if needed while staying ≤10.
- Mapping: first version can be keyword/synonym-based; optional later: use embeddings or an LLM to suggest “Other” vs named category for ambiguous labels.
- Anomaly thresholds (50%, 2 categories, 100 skills) are configurable so that the paper can adjust without code change.

## Success Metrics

- Every skill from the Collector appears in the final benchmark with taxonomy-normalized multi-labels (and “Other” when appropriate).
- Anomaly report clearly lists any benchmark size, risk rate, or diversity issues so the team can fix collection or labeling before publication.
- The final CSV/JSON is usable for the paper’s “security status of open-source Skill libraries” and “taxonomy of SCM vulnerabilities” sections.

## Open Questions

- Whether to reconcile binary_label (human vs AI) into a single field (e.g., “has_risk if either source says so”) or keep two columns in the final artifact.
- Exact severity of each anomaly (e.g., “size <100” = error vs “risk rate >50%” = warning) and whether to block script exit on warnings.
- Whether the taxonomy should be shared with the Labeler/Tester so they can optionally emit taxonomy-ready categories in a later iteration.

---

*This PRD is for the Semia-Audit Benchmark Checker agent. It normalizes multi-labels to a ≤10-category taxonomy and validates the benchmark for anomalies before publication.*
