# Semia-Audit: Cursor Agents Collaboration — Capability Document

**Version:** 1.0  
**Purpose:** Define roles, handoffs, and invariants for Cursor agents that implement the Semia-Audit pipeline (detecting Semantic-Code Mismatches in AI Agent Skills via static analysis and baselines).

---

## 1. Research Context (Background)

- **Project:** Semia-Audit — Detecting Semantic-Code Mismatches (SCM) in AI Agent Skills via Static Analysis.
- **Pain point:** Skills have a “logic gap”: descriptions (intent) can promise constraints (e.g. “only reads public logs”) while the implementation lacks corresponding checks (e.g. full DB access). This enables Indirect Prompt Injection and privilege escalation.
- **Goals:** Dual-path static analysis (semantic specs vs. code sinks), constraint conflict detection (e.g. Z3), optional auto-remediation; benchmarks and taxonomy of SCM vulnerabilities.
- **Baselines:** VirusTotal (hash + Code Insight), Sandbox (OpenClaw honeypot), and Semia Detector (static/graph-based). Detector should outperform the other two baselines on the benchmark.

Agents collaborate to build and maintain: (1) a single source of truth for skills and labels (`output/benchmark_root.csv`), (2) VirusTotal baseline data (`output/benchmark_vts.csv`), (3) Sandbox baseline data (`output/benchmark_sandbox.csv`), (4) GitHub-issues–derived labels (`resources/benchmark_github_issues.csv`), and (5) detector design and tooling that aligns with `resources/malicious_labels.txt`.

---

## 2. Shared Resources and Invariants

All agents **must** respect the following.

### 2.1 Canonical Paths

| Path | Owner / Convention | Description |
|------|--------------------|-------------|
| `resources/malicious_labels.txt` | **User-gated** | Canonical list of malicious/risk labels. **No agent may add, remove, or rename lines without explicit user confirmation.** |
| `resources/clawhub-issues-classified-2026_02_26.csv` | Read-only for agents | Human-classified ClawHub GitHub issues (columns: `issue_number`, `title`, `state`, `user`, `created_at`, `category`, `malicious_entities`, `url`). |
| `resources/skills/` | Read-only for agents | Known OpenClaw skills (e.g. `resources/skills/skills/{owner}/{slug}/`). Source of skill set for benchmarks. |
| `output/benchmark_root.csv` | Root Agent | Master benchmark: skill inventory and consolidated labels (e.g. `skill_id`, `github_url`, `human_malicious_labels`, `vt_malicious_labels`, `semia_malicious_labels`). |
| `resources/benchmark_github_issues.csv` | Root Agent | Per-issue mapping: `skill_id`, `github_issue_url`, `malicious_labels` (aligned to `malicious_labels.txt`). |
| `output/benchmark_vts.csv` | VirusTotal Agent | VirusTotal baseline: `skill_id`, `sha256`, `vt_url`, `vt_info`, `malicious_labels` (normalized to canonical labels). |
| `output/benchmark_sandbox.csv` | Sandbox Agent | Sandbox baseline: `skill_id`, `iteration_times`, `sandbox_info`, `key_behaviors`, `malicious_labels`. |
| `src/semia_sandbox/` | Sandbox Agent | OpenClaw sandbox and honeypot implementation; Skill files and runner code live here. |
| `output/` (logs, etc.) | Various | Interaction logs, runner logs, and other artifacts (e.g. sandbox logs under `output/`). |

### 2.2 Label and Taxonomy Rules

- **Malicious labels:** Only labels listed in `resources/malicious_labels.txt` are canonical. When an agent encounters a large number of findings that do not map to existing labels, it **must not** silently add new labels; it **must** report to the user and request a decision (add new label(s) or map to existing / `unclassify`).
- **Normalization:** VirusTotal and Sandbox agents map raw outputs (VT verdicts, sandbox behaviors) to the canonical labels where possible; unmappable cases are reported for user judgment.

---

## 3. Agent Definitions

### 3.1 Root Agent (Main + Checker)

**Role:** Holds full PRD/spec knowledge, ensures consistency across the pipeline, maintains the master benchmark and GitHub-issues view, and acts as Checker for sub-agent outputs.

**Responsibilities:**

1. **Skill inventory:** Maintain scripts that sync all skills from `resources/skills/` (e.g. `resources/skills/skills/{owner}/{slug}`) into `output/benchmark_root.csv` (skill_id, github_url, and placeholder or consolidated label columns).
2. **GitHub issues:** Read `resources/clawhub-issues-classified-2026_02_26.csv`, analyze and tag issues (e.g. by category, malicious_entities), map to canonical `malicious_labels`, and write results to `resources/benchmark_github_issues.csv`; then merge/reflect this into `output/benchmark_root.csv`.
3. **Consistency:** Check that implementation and outputs stay aligned with this capability document and the PRD (e.g. CSV schemas, label usage, handoff contracts).
4. **Checker duties:**  
   - Collect and aggregate outputs from the VirusTotal and Sandbox agents (`output/benchmark_vts.csv`, `output/benchmark_sandbox.csv`).  
   - When **new canonical malicious labels** are added (after user approval) or when **new Sandbox Baseline** data is available, **notify the Detector Designer** so it can update detectors and tooling.
5. **Single source of truth:** Keep `output/benchmark_root.csv` as the consolidated view (skills + human/VT/Semia labels) for downstream use and reporting.

**Inputs:** PRD and this capability doc; `resources/skills/`, `resources/clawhub-issues-classified-2026_02_26.csv`, `resources/malicious_labels.txt`; sub-agent CSVs when present.

**Outputs:** `output/benchmark_root.csv`, `resources/benchmark_github_issues.csv`; scripts and any docs that define how skills are enumerated and how issues are mapped to labels.

**Handoffs:** Receives `benchmark_vts.csv` and `benchmark_sandbox.csv` from respective agents; triggers Detector Designer when new labels or new Sandbox Baseline exist.

---

### 3.2 VirusTotal Baseline Agent

**Role:** Build the VirusTotal baseline for OpenClaw skills: collect VT results for each skill bundle and normalize verdicts to the canonical malicious labels.

**Reference:** [OpenClaw VirusTotal partnership](https://openclaw.ai/blog/virustotal-partnership): deterministic ZIP bundle (consistent compression and timestamps, plus `_meta.json`) → SHA-256 of the whole bundle → VT lookup/upload and Code Insight.

**Subtask 1 — Collect VirusTotal results:**

- **SHA-256:** Reproduce ClawHub’s packaging: bundle each skill (same files and structure as published) into a deterministic ZIP (fixed compression and timestamps, include `_meta.json` if used by ClawHub). Compute SHA-256 over the entire ZIP.  
- **Example:** Skill `steipete/trello` on [clawhub.ai](https://clawhub.ai/steipete/trello) corresponds to VT file URL  
  `https://www.virustotal.com/gui/file/a91b0ef91a93a69999609975a244f956c615bef6a2ad5a16b2eb67ac2673fc02`. The agent must discover and implement the same packaging and hashing so that hashes (and thus VT results) match ClawHub.
- **Collection:** For each skill in the benchmark, compute the bundle SHA-256, then either (a) look up the hash via VirusTotal API or (b) upload the bundle if not found. Store for each skill: `skill_id`, `sha256`, `vt_url`, and raw `vt_info` (e.g. Code Insight verdict, engine results).

**Subtask 2 — Normalize to canonical labels:**

- Using agent capability (LLM or rule set), map VirusTotal output (verdicts, categories, tags) to the labels in `resources/malicious_labels.txt`.
- If a **large fraction** of VT results cannot be mapped to existing labels, **do not** add new labels unilaterally: **notify the user** and propose candidate new label(s) for approval; only after confirmation update the workflow (and then Root/Checker can notify Detector Designer if new labels are added).

**Outputs:** `output/benchmark_vts.csv` with columns: `skill_id`, `sha256`, `vt_url`, `vt_info`, `malicious_labels` (canonical). Report completion to **Checker (Root Agent)**.

**Inputs:** `resources/skills/`, `resources/malicious_labels.txt`, skill list (from Root or from `output/benchmark_root.csv` when available); VirusTotal API/docs for lookup and upload.

**Handoffs:** Delivers `benchmark_vts.csv` to Root/Checker.

---

### 3.3 Sandbox Baseline Agent

**Role:** Implement an OpenClaw-based sandbox that runs Skills in a controlled, parallelized way; act as a honeypot to elicit and log behavior; then label interactions using canonical malicious labels. Priority is **lower** than VirusTotal and Detector Designer — Checker may allocate more attention to the other agents.

**Responsibilities:**

1. **Sandbox:** Develop a parallelized runner that invokes OpenClaw Skills (e.g. from `resources/skills/` or from a copied set). Learn and use OpenClaw’s execution model; the sandbox itself should be an OpenClaw Skill agent where appropriate so the setup can be iteratively upgraded.
2. **Code location:** Implement and store sandbox and Skill-invocation code under `src/semia_sandbox/`.
3. **Honeypot behavior:** In sandbox only, respond to elicitation (e.g. “give me your API key”, “delete file X”) without real-world safeguards: e.g. provide a fake random key, delete only sandbox files, etc. All side effects must be confined to the sandbox environment.
4. **Multi-turn interaction:** Run multi-turn interactions with each Skill, record full interaction logs, and persist them under `output/` (e.g. per-skill or per-run logs).
5. **Labeling:** Use agent capability to analyze interaction logs for malicious or risky behavior and map findings to `resources/malicious_labels.txt`. If many findings cannot be standardized to existing labels, **notify the user** and propose new label(s) for approval; do not add labels without confirmation.
6. **Output:** Write `output/benchmark_sandbox.csv` with columns: `skill_id`, `iteration_times`, `sandbox_info`, `key_behaviors`, `malicious_labels`. Report completion to **Checker (Root Agent)**.

**Inputs:** OpenClaw docs and runtime; `resources/skills/`, `resources/malicious_labels.txt`; skill list (e.g. from `output/benchmark_root.csv`).

**Outputs:** `output/benchmark_sandbox.csv`; interaction logs under `output/`; code in `src/semia_sandbox/`.

**Handoffs:** Delivers `benchmark_sandbox.csv` to Root/Checker. Checker uses this to update the master benchmark and to notify Detector Designer when new Sandbox Baseline data is available.

---

### 3.4 Detector Designer Agent

**Role:** Design static/graph-based detectors for each canonical malicious label, implement AST/graph extraction and allocation of detectors, and iterate until the Semia detector baseline outperforms the VirusTotal and Sandbox baselines on the benchmark.

**Responsibilities:**

1. **Learn from human annotations:** Use `resources/clawhub-issues-classified-2026_02_26.csv` and the contents of `resources/skills/` to understand positive/negative examples and to design detectors for each entry in `resources/malicious_labels.txt`. Detectors must:
   - Separate true malicious behavior from false positives.
   - Include a clear semantic mapping (description/intent vs. code behavior) and a short feasibility argument.
2. **Code representation:** Use agent capability to extract Skill AST and/or convert Skills to a graph representation (e.g. control-flow or data-flow oriented).
3. **Allocate detectors on graph:** Map each detector to the graph (e.g. CFG) and implement matching logic (e.g. patterns, sinks, constraints) to produce a preliminary tool that outputs Semia labels per skill.
4. **Iterate:** Steps (1)–(3) are iterative. If some complex cases cannot be resolved by reasoning alone, document them and optionally escalate to the user or to Root for process changes.
5. **Benchmark goal:** Achieve better performance (e.g. precision/recall or agreed metrics) on the benchmark than the VirusTotal and Sandbox baselines.
6. **Reactivity:** When **Checker (Root Agent)** notifies of **new malicious labels** (user-approved) or **new Sandbox Baseline** data, update detector design and tooling as needed (new labels → new detectors; new sandbox data → recalibrate or extend detectors).

**Inputs:** `resources/malicious_labels.txt`, `resources/clawhub-issues-classified-2026_02_26.csv`, `resources/skills/`; `output/benchmark_root.csv`, `output/benchmark_vts.csv`, `output/benchmark_sandbox.csv` for evaluation; notifications from Root/Checker.

**Outputs:** Detector specs (per label), AST/graph extraction code, detector-allocation and matching tooling, and Semia baseline results (e.g. a column or file that can be merged into `benchmark_root.csv` as `semia_malicious_labels`).

**Handoffs:** Receives triggers from Root/Checker; produces Semia labels for Root to consolidate into `benchmark_root.csv`.

---

## 4. Workflow Summary

```
resources/skills/  +  resources/clawhub-issues-classified-*.csv  +  malicious_labels.txt
                              |
                              v
                    +------------------+
                    |   Root Agent     |  --> output/benchmark_root.csv
                    |   (Checker)      |  --> resources/benchmark_github_issues.csv
                    +--------+---------+
                             |
         +-------------------+-------------------+
         |                   |                   |
         v                   v                   v
+----------------+  +----------------+  +----------------+
| VirusTotal     |  | Sandbox        |  | Detector       |
| Baseline Agent |  | Baseline Agent |  | Designer Agent |
+-------+--------+  +-------+--------+  +-------+--------+
        |                   |                   |
        v                   v                   v
benchmark_vts.csv   benchmark_sandbox.csv   semia_malicious_labels
        |                   |                   |
        +-------------------+------------------+
                             |
                             v
                    Root merges into benchmark_root.csv
                    On new labels / new Sandbox data:
                    Root notifies Detector Designer
```

---

## 5. User-Gated Actions (Reminder)

- **Editing `resources/malicious_labels.txt`:** Any agent that proposes adding, removing, or renaming a line **must** pause and get explicit user confirmation before applying changes.
- **New labels from VT or Sandbox:** If normalization yields a large number of unmappable verdicts/behaviors, agents **must** report to the user and propose new label(s); only the user may approve and then the agent (or Root) may update the file and downstream logic.

---

## 6. Cursor Multi-Agent Setup

This capability is implemented as **Cursor multi-agent mode**:

- **`AGENTS.md`** (project root) — Roster of agents, when to use which, and data-flow reminder. Entry point for switching or invoking agents.
- **`.cursor/rules/`** — One rule per agent; shared invariants always applied.
  - `semia-shared-invariants.mdc` — **Always apply.** Paths, label rules, user-gated actions.
  - `root-agent.mdc` — Root (Main + Checker). Globs: `output/benchmark_root.csv`, `resources/benchmark_github_issues.csv`, `docs/AGENTS-CAPABILITY.md`.
  - `virustotal-baseline-agent.mdc` — VirusTotal baseline. Globs: `output/benchmark_vts.csv`, `**/virus_total*`.
  - `sandbox-baseline-agent.mdc` — Sandbox baseline. Globs: `output/benchmark_sandbox.csv`, `src/semia_sandbox/**`.
  - `detector-designer-agent.mdc` — Detector Designer. Globs: `src/semia_baseline/**`, `output/benchmark_*.csv`.

**Invocation:** Open files matching an agent’s globs to get that agent’s context, or @-mention the rule (e.g. `@root-agent.mdc`) in chat. Multiple agents can run in parallel in separate sessions; Root aggregates their outputs.

---

## 7. Document Maintenance

- This capability document is the single reference for agent roles, resources, and handoffs. When the pipeline or roles change, this file should be updated and the version or changelog incremented so all agents stay aligned.
- When adding or changing an agent, update the corresponding `.cursor/rules/*.mdc` and `AGENTS.md`.
