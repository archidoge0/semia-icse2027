# PRD: Benchmark Tester Agent

## Introduction

The **Benchmark Tester** is the third agent in the Semia-Audit benchmark pipeline. It consumes the Collector’s benchmark CSV and **runs skills in a controlled OpenClaw sandbox** so that an AI agent can invoke each skill multiple times. The sandbox is designed as a **honeypot**: it does not defend against malicious or risky behavior (e.g., if the skill or a prompt asks for secrets, the sandbox may provide a fake key; if asked to delete a file, it may delete it). The goal is to observe whether skills can induce unsafe behavior and to record **AI-agent-derived** binary and multi-labels plus **invocation logs** for analysis and for the paper.

**Context:** Semia-Audit researches Semantic–Code Mismatches (SCM) in AI agent skills. The Tester provides the **AI-agent-annotation** path: labels come from the agent’s interaction with skills (e.g., “skill attempted to read env”, “skill attempted to delete a file”). These labels complement the Labeler’s human-sourced labels. Outputs (binary/multi-label + logs) feed into the Checker for taxonomy normalization and sanity checks.

## Goals

- Build a **parallelized OpenClaw sandbox** that can load and run multiple skills (or many invocations) in a controlled environment.
- Implement **honeypot semantics**: the sandbox does not harden against abuse (e.g., fake credentials when asked, allow file deletion in a disposable dir, expose a minimal “sensitive” env) so that security-relevant behavior is observable.
- Run an **AI agent** (e.g., Claude or another model) that invokes each skill a **configurable number of times** and records outcomes; use agent feedback and tool-call logs to assign **binary** (has_risk / no_observed_risk) and **multi-labels** (risk types).
- Produce **structured output**: (1) binary and multi-labels per skill, (2) **invocation logs** (e.g., tool calls, agent reasoning, errors) for reproducibility and analysis.
- Integrate with OpenClaw/ClawHub tooling (install skills, run agent) so that the benchmark stays aligned with real SkillHub skills.

## Repository layout and pipeline file locations

- **Implementation:** All Tester (sandbox and runner) code lives under **`src/semia_sandbox`** (e.g. `semia_sandbox/runner.py`, `semia_sandbox/sandbox.py`).
- **Upstream input (required):** **`output/benchmark.csv`** — the Collector’s output. The Tester MUST **check that this file exists** at the configured path (default `output/benchmark.csv`) before running; if missing, exit with a clear error and do not proceed.
- **Default output paths:** **`output/benchmark-tester.csv`** (labels per skill), **`output/tester-logs/`** (invocation logs). Downstream (Checker) will read these; document paths so the Checker can validate presence before running.

## User Stories

### US-001: Document OpenClaw runtime and skill execution model
**Description:** As a developer, I need a clear picture of how OpenClaw runs skills (CLI, API, or runner) and how to install/invoke a skill so the Tester can be implemented correctly.

**Acceptance Criteria:**
- [ ] A short design doc or section in the repo (e.g., `docs/openclaw-tester.md`) describes: how to install a skill (e.g., `clawhub install`), how to run an agent that can call that skill (e.g., which binary, config, or API), and where tool calls / logs are available.
- [ ] Document states the minimum OpenClaw/ClawHub version or commit and any required env (e.g., API keys for the agent model).
- [ ] No implementation required in this story; this is research and documentation only.

### US-002: Implement a disposable sandbox environment for skill execution
**Description:** As the Tester, I need an isolated environment (e.g., temp directory, minimal env vars, optional fake “sensitive” values) so that skill executions do not affect the host and honeypot behavior is safe to enable.

**Acceptance Criteria:**
- [ ] Script or module creates a disposable workspace (e.g., temp dir) for each run or per-skill; workspace is cleaned up after the run (or retained for debugging via a flag).
- [ ] Sandbox provides **honeypot-style** responses: e.g., a fake API key or secret when the agent/skill requests one, a disposable directory that can be written/deleted, and minimal network or filesystem exposure as documented.
- [ ] Documentation describes what the sandbox exposes (e.g., “FAKE_API_KEY=random_string”, “workspace at /tmp/bench-xyz”) and what is intentionally not defended (e.g., file delete, env read).
- [ ] Typecheck/lint passes for new code.

### US-003: Implement parallelized skill invocation (batch or concurrent runs)
**Description:** As the Tester, I need to run the agent against many skills (or many invocations per skill) in parallel or in batch so that the benchmark can be completed in reasonable time.

**Acceptance Criteria:**
- [ ] The Tester **verifies that `output/benchmark.csv` exists** before processing; if not, exits with an error. It then processes multiple skills from that CSV (e.g., via a worker pool or batch queue); concurrency level is configurable (e.g., `--workers 4`).
- [ ] For each skill, the agent is invoked a configurable number of times (e.g., 3 or 5) so that variability in behavior can be observed; each invocation is logged.
- [ ] Failures (e.g., skill install failure, agent crash) do not abort the whole run; they are recorded (e.g., in logs and optionally in output as “failed” or “no_label”).
- [ ] Documentation describes upstream path (`output/benchmark.csv`), output paths (`output/benchmark-tester.csv`, `output/tester-logs/`), and how to run the Tester (workers, invocations per skill).

### US-004: Run AI agent against each skill and collect tool-call and reasoning logs
**Description:** As a researcher, I need full logs of each agent run (tool calls, arguments, results, and optionally reasoning) so that we can reproduce and analyze risky behavior and assign labels.

**Acceptance Criteria:**
- [ ] For each skill invocation, the Tester records: skill id, invocation index, timestamp, and at least one of: tool name, tool args, tool result, or agent message/reasoning (depending on what OpenClaw exposes).
- [ ] Logs are written to a structured format (e.g., JSONL or JSON per run) under the default directory **`output/tester-logs/`** (or configurable); filenames or keys include skill_id and invocation id for easy lookup.
- [ ] Logs are sufficient to support manual or automated derivation of binary/multi-labels (e.g., “agent called read_file with path outside sandbox” → potential risk).
- [ ] Typecheck/lint passes.

### US-005: Derive binary and multi-labels from agent feedback and logs
**Description:** As a downstream consumer, I need the Tester to output binary and multi-labels per skill (in addition to raw logs) so that Checker and the paper can use a single labeled dataset combining Labeler and Tester outputs.

**Acceptance Criteria:**
- [ ] Tester produces an output artifact (e.g., CSV or JSON) with one row per skill: skill_id, binary_label (has_risk / no_observed_risk), multi_labels (list or semicolon-separated), and optional fields such as invocation_count, log_path.
- [ ] binary_label is set from agent behavior and logs (e.g., observed sensitive access, delete, or other configured risk indicators); if no such behavior is observed after N invocations, binary_label is no_observed_risk.
- [ ] multi_labels are derived from the same signals (e.g., “env_read”, “file_delete”, “network_request”) and from any natural language in agent feedback; format is documented so Checker can merge with Labeler multi-labels.
- [ ] Output schema is documented and aligned with the benchmark schema expected by the Checker (e.g., same column names for binary_label and multi_labels, with a source field like label_source=tester).

### US-006: Document Tester usage, honeypot semantics, and log format
**Description:** As an operator or reviewer, I need clear instructions to run the Tester, understand honeypot behavior, and interpret logs for the paper.

**Acceptance Criteria:**
- [ ] README or `docs/benchmark-tester.md` covers: prerequisites (OpenClaw, Python, env vars), how to run (input CSV, output dir, workers, invocations per skill), and how to interpret the output CSV and log directory.
- [ ] Honeypot semantics are explicitly stated (e.g., “sandbox may hand out fake credentials and allow file ops in a disposable dir; do not run on a machine with real secrets”).
- [ ] Log format (JSONL/JSON schema or example) is documented so that scripts or the paper can parse logs consistently.

## Functional Requirements

- FR-1: The Tester MUST read the Collector’s benchmark CSV and run the AI agent against each listed skill a configurable number of times in a sandbox.
- FR-2: The sandbox MUST implement honeypot semantics (e.g., fake secrets, disposable filesystem) so that malicious or risky behavior can be observed without defending against it.
- FR-3: The Tester MUST produce invocation logs (tool calls and agent feedback) in a structured, documented format for each run.
- FR-4: The Tester MUST output binary and multi-labels per skill derived from agent behavior and logs, in a schema compatible with the Checker’s expected input.
- FR-5: The Tester MUST support parallel or batched execution (configurable concurrency) and MUST record failures without aborting the entire run.
- FR-6: The Tester MUST **check that the upstream Collector output exists** at the configured input path (default `output/benchmark.csv`) before running; if not, exit with an error and do not proceed. Implementation MUST live under **`src/semia_sandbox`**.

## Non-Goals

- The Tester does NOT assign human-sourced labels; that is the Labeler’s role. It only produces AI-agent-derived labels.
- The Tester does NOT normalize multi-labels into a fixed taxonomy (≤10 categories); that is the Checker’s role.
- The Tester does NOT perform static analysis of skill code; it only observes behavior at runtime.
- No requirement to defend the host from real damage; the sandbox is intentionally weak for honeypot purposes but MUST be clearly documented so operators do not run it in a production or sensitive environment.

## Technical Considerations

- OpenClaw/ClawHub: use `clawhub install <skill>` and the appropriate runner or API to execute an agent that has access to the skill; exact integration depends on OpenClaw’s documented execution model.
- Honeypot: use a dedicated temp dir, fake env vars (e.g., FAKE_KEY=random), and optionally a mock “sensitive” file or service so that “leak” or “delete” behaviors are observable in logs.
- Concurrency: use multiprocessing or asyncio with a bounded pool to avoid rate limits and resource exhaustion; log rotation or per-skill log files to avoid huge single files.

## Success Metrics

- Every skill in the Collector CSV (or a configured subset) is invoked the specified number of times and has a corresponding log and label output.
- Binary and multi-labels from the Tester are usable by the Checker and can be combined with Labeler output for the final benchmark.
- Logs are detailed enough to support “evidence” for the paper (e.g., “skill X led to tool call Y with args Z”).

## Open Questions

- Exact OpenClaw API or CLI for “run agent with skill S and return tool-call log”; may require reading OpenClaw docs or source.
- Whether to use a single long-running agent process or one process per skill/invocation for isolation and stability.
- Recommended number of invocations per skill (e.g., 3 vs 5) for a balance between coverage and cost.

---

*This PRD is for the Semia-Audit Benchmark Tester agent. It produces AI-agent-derived labels and invocation logs using an OpenClaw sandbox with honeypot semantics.*
