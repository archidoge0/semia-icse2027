# PRD: Benchmark Labeler Agent

## Introduction

The **Benchmark Labeler** is the second agent in the Semia-Audit benchmark pipeline. It consumes the CSV produced by the Benchmark Collector and assigns **binary labels** (has security risk / no known risk) and **multi-labels** (types of security risk) using **human-sourced evidence** only. Evidence comes from GitHub Issues (openclaw/clawhub and skill repos), OpenClaw official communications, and public reports. Every label must be tied to a recorded source (e.g., issue URL, announcement link) so that the paper can cite where each judgment came from.

**Context:** Semia-Audit researches Semantic–Code Mismatches (SCM) in AI agent skills. The Labeler focuses on **human-annotated** risk signals; the Benchmark Tester agent will later add **AI-agent-annotated** labels via sandboxed execution. The Labeler’s output (binary + multi-label + source links) is critical for building the Skill-Consistency-Benchmark (SCB) and the vulnerability taxonomy.

## Goals

- Read the Collector’s benchmark CSV and, for each skill, search for **human-sourced** evidence of security risk (GitHub Issues, OpenClaw official messages, public reports).
- Assign a **binary label**: has_risk (true/false) based on whether such evidence exists; record **source URLs** for every label (e.g., issue link, report link).
- Assign **multi-labels** (risk categories) when evidence describes the kind of risk; derive categories from natural language in issues/reports (e.g., “privilege escalation”, “data leak”). All multi-labels in this agent come from human-written text, not from AI execution.
- Output labeled artifacts under **`output/skill_labels/<skill_id>/`** (one folder per skill, mirroring `output/skills`): **label.json** (binary_label, multi_labels, annotation_source) and **context.json** (source, github_issue_link, keyword, reason), so that Checker and the paper can consume them.
- Ensure every label has **traceable provenance** (which URL or document supports the label) for citation in the paper.

## Repository layout and pipeline file locations

- **Implementation:** All Labeler code lives under **`src/semia_benchmark`** (e.g. `semia_benchmark/labeler.py` or submodules).
- **Upstream input (required):** **`output/benchmark.csv`** — the Collector’s output. The Labeler MUST **check that this file exists** at the configured path (default `output/benchmark.csv`) before running; if missing, exit with a clear error and do not proceed.
- **Default output directory:** **`output/skill_labels`** — directory layout mirrors **`output/skills`**: one folder per skill, folder name = **skill_id** (e.g. `owner/slug`). Each folder contains:
  - **`label.json`** — binary label, multi-labels, and annotation source (human vs AI).
  - **`context.json`** — Source, Github Issue Link (optional), Keyword, Reason, and other context used to produce the label.
- **Optional:** A merged CSV (e.g. `output/benchmark-labeled.csv`) may still be produced for downstream/Checker; schema and path are documented.

## Output format: output/skill_labels

Layout mirrors **output/skills**: one directory per skill, path = `output/skill_labels/<skill_id>/` (e.g. `output/skill_labels/0x-Professor/cyber-owasp-review/`). Each directory contains exactly two files:

### label.json

- **binary_label** — boolean or string: `true` / `"1"` (has_risk) or `false` / `"0"` (no_known_risk).
- **multi_labels** — array of strings: risk categories (e.g. `["privilege_escalation", "data_leak"]`); empty array when no_known_risk.
- **annotation_source** — string: `"human"` (human-sourced evidence: GitHub Issues, official messages, reports) or `"ai"` (from Benchmark Tester / agent execution). The Labeler agent only writes `"human"`.

### context.json

- **source** — string: where the evidence came from (e.g. `"github_issues"`, `"openclaw_advisory"`, `"public_report"`).
- **github_issue_link** — string or null: URL(s) of the GitHub issue(s) used as evidence; optional, null if not applicable.
- **keyword** — string or array: risk-related keyword(s) that matched (e.g. `"security"`, `["unsafe", "privilege"]`).
- **reason** — string: short free-text rationale for the label (e.g. “Issue #42 reports privilege escalation concern”).

Additional context fields (e.g. issue title snippet, report URL) may be added as needed; the above are the minimum required for citation and verification.

## User Stories

### US-001: Ingest Collector CSV and resolve skill identifiers
**Description:** As the Labeler, I need to load the benchmark CSV and map each row to a skill I can look up (e.g., by name, repo URL, or skill_id) so I can search for evidence per skill.

**Acceptance Criteria:**
- [ ] Script reads the Collector’s CSV from the default path **`output/benchmark.csv`** (or `--input`); **before reading, the Labeler MUST verify the file exists** at that path and exit with a clear error if it is missing.
- [ ] Each skill row is uniquely identified (skill_id or equivalent); script does not duplicate or drop rows.
- [ ] Documentation states the expected CSV schema (column names), the upstream path contract (`output/benchmark.csv`), and how skill_id / source_url are used for lookups.
- [ ] Typecheck/lint passes.

### US-002: Search GitHub Issues (ClawHub and skill repos) for risk mentions
**Description:** As the Labeler, I need to query GitHub Issues (openclaw/clawhub and, where applicable, per-skill repos) for mentions of security, abuse, or unsafe behavior so I can assign human-sourced binary labels.

**Acceptance Criteria:**
- [ ] For each skill, the Labeler uses the skill’s source_url (or derived repo) to search or fetch issues (e.g., via GitHub API or scraping) from (1) https://github.com/openclaw/clawhub/issues and (2) the skill’s own repo if it is a GitHub repo.
- [ ] Search targets keywords/phrases indicative of risk (e.g., “security”, “unsafe”, “malicious”, “privilege”, “data leak”, “delete”, “injection”) and optionally issue labels (e.g., “security”, “bug”).
- [ ] Matching issues (or their URLs) are recorded as candidate evidence; at least one URL per “has_risk” skill must be stored as label_source_url (or equivalent).
- [ ] Rate limiting and authentication (e.g., GitHub token) are documented; script handles API errors without corrupting output.

### US-003: Ingest OpenClaw official messages and public reports
**Description:** As the Labeler, I need to incorporate risk information from OpenClaw official channels and public reports (e.g., blog posts, advisories) so that labels are not limited to GitHub only.

**Acceptance Criteria:**
- [ ] The Labeler has a configurable list of sources (e.g., URLs or paths to local copies) for “official” messages and public reports (e.g., OpenClaw announcements, security advisories, or a curated list of report URLs).
- [ ] For each skill, if any of these sources mention the skill in the context of risk or abuse, that source URL is recorded and the skill is marked with the appropriate binary and multi-label.
- [ ] Format of “official messages” and “reports” is documented (e.g., markdown, HTML, or structured JSON); parsing is robust to missing or malformed data.

### US-004: Assign binary and multi-labels with source URLs
**Description:** As a downstream consumer, I need each skill to have a binary label (has_risk / no_known_risk) and, when has_risk is true, one or more multi-labels (risk categories), each tied to at least one source URL.

**Acceptance Criteria:**
- [ ] For each skill, output is written under **`output/skill_labels/<skill_id>/`** with **label.json** (binary_label, multi_labels, annotation_source) and **context.json** (source, github_issue_link, keyword, reason).
- [ ] binary_label is true only when at least one human source (issue, official message, or report) indicates risk; otherwise false (or no_known_risk).
- [ ] multi_labels are derived from the natural language of those sources (e.g., “privilege escalation”, “arbitrary file write”); categories need not be normalized yet (Checker will later map them to ≤10 taxonomy categories).
- [ ] Every has_risk skill has at least one source URL recorded in context.json (e.g., github_issue_link); reason field provides short rationale.
- [ ] annotation_source is `"human"` for Labeler output; `"ai"` is reserved for the Benchmark Tester.

### US-005: Produce labeled benchmark artifact and document provenance
**Description:** As a researcher, I need labeled artifacts under **`output/skill_labels`** (one folder per skill, with label.json and context.json) and documentation of how to run the Labeler and cite sources.

**Acceptance Criteria:**
- [ ] Script writes per-skill output to **`output/skill_labels/<skill_id>/label.json`** and **`output/skill_labels/<skill_id>/context.json`** (default base path configurable, e.g., `--output-dir output/skill_labels`). Folder naming follows skill_id (same convention as `output/skills`).
- [ ] README or docs describe: upstream input path (`output/benchmark.csv`), output directory (`output/skill_labels`), required env (e.g., GitHub token), and how to interpret context.json (source, github_issue_link, reason) for the paper.
- [ ] Optional: a merged CSV (e.g., `output/benchmark-labeled.csv`) may be produced for backward compatibility; schema is documented.
- [ ] Typecheck/lint passes for Labeler code (under `src/semia_benchmark`).

## Functional Requirements

- FR-1: The Labeler MUST read the Collector’s benchmark CSV and produce per-skill output under **`output/skill_labels/<skill_id>/`** with label.json (binary_label, multi_labels, annotation_source) and context.json (source, github_issue_link, keyword, reason) for every skill.
- FR-2: Binary labels MUST be based only on human-sourced evidence (GitHub Issues, OpenClaw official messages, or public reports); no AI execution in this agent.
- FR-3: Every “has_risk” label MUST have at least one associated source URL stored in context.json (e.g., github_issue_link) for citation.
- FR-4: Multi-labels MUST be derived from the natural language of the same human sources (issues, reports, official messages).
- FR-5: The Labeler MUST support configurable input/output paths and optional config for GitHub API and list of official/report URLs.
- FR-6: The Labeler MUST **check that the upstream Collector output exists** at the configured input path (default `output/benchmark.csv`) before running; if not, exit with an error and do not proceed.

## Non-Goals

- The Labeler does NOT run or execute skills; it does not use an AI agent to call skills. (That is the Tester’s role.)
- The Labeler does NOT normalize multi-labels into a fixed taxonomy (e.g., ≤10 categories); that is the Checker’s role.
- The Labeler does NOT assign labels based on static code analysis or automated scanning; it only uses human-written text and linked sources.

## Technical Considerations

- GitHub API (REST or GraphQL) is the preferred way to query issues; rate limits and token use must be documented. Fallback to scraping or cached data can be documented as an option.
- ClawHub issues: https://github.com/openclaw/clawhub/issues. Skill-specific repos: derive from Collector’s source_url when available.
- Storing evidence: use **context.json** per skill (source, github_issue_link, keyword, reason) so that Checker and the paper can parse and cite them. Multiple issue URLs may be stored as a JSON array or semicolon-separated string in github_issue_link.

## Success Metrics

- Every skill in the Collector CSV appears under **`output/skill_labels/<skill_id>/`** with label.json and context.json; when has_risk, context.json includes at least one github_issue_link (or source URL).
- A human reviewer can trace each has_risk label to a specific issue or report URL via context.json (github_issue_link, reason) for use in the paper.
- Multi-labels are descriptive enough for the Checker to later map them into the taxonomy (≤10 categories).

## Open Questions

- Exact list of “OpenClaw official” sources (URLs or docs) to ingest; whether to include Discord/forum exports or only GitHub and published advisories.
- Whether to additionally output a merged CSV (e.g., benchmark-labeled.csv) for backward compatibility or downstream tools.

---

*This PRD is for the Semia-Audit Benchmark Labeler agent. It produces human-sourced binary and multi-labels with full provenance for citation.*
