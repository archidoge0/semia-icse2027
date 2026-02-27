# Semia-Audit: Cursor Multi-Agent Roster

This project uses **Cursor multi-agent mode**: each agent is a role with a dedicated rule in `.cursor/rules/`. Invoke an agent by opening files that match its globs, or by @-mentioning the rule (e.g. `@root-agent`). Shared invariants apply to all agents via `semia-shared-invariants.mdc` (always on).

Full roles, handoffs, and paths: **`docs/AGENTS-CAPABILITY.md`**.

---

## Agents

| Agent | Rule file | When to use | Primary outputs |
|-------|-----------|-------------|-----------------|
| **Root (Main + Checker)** | `root-agent.mdc` | Sync skills/issues to benchmark, aggregate sub-agent CSVs, enforce consistency | `output/benchmark_root.csv`, `output/benchmark_github_issues.csv` |
| **VirusTotal Baseline** | `virustotal-baseline-agent.mdc` | Compute skill bundle SHA-256, call VT API, normalize verdicts to labels | `output/benchmark_vts.csv` |
| **Sandbox Baseline** | `sandbox-baseline-agent.mdc` | Run OpenClaw sandbox, honeypot, log interactions, label to canonical | `output/benchmark_sandbox.csv`, `src/semia_sandbox/` |
| **Detector Designer** | `detector-designer-agent.mdc` | Design detectors per label, AST/CFG, matching tool; beat VT & Sandbox baselines | Detector code, `semia_malicious_labels` |

---

## How to run an agent

- **By scope:** Open or focus files that match the agent’s globs (e.g. `output/benchmark_vts.csv` → VirusTotal agent context).
- **By mention:** In chat, reference the rule name (e.g. `@.cursor/rules/root-agent.mdc` or “act as Root Agent”) so the right instructions load.
- **Parallel work:** You can run multiple agents in separate Composer/chat sessions; each gets its rule context. Root aggregates their outputs.

---

## Data flow (reminder)

```
resources/skills/ + issues CSV + malicious_labels.txt
        → Root → benchmark_root.csv, benchmark_github_issues.csv
VT Agent → benchmark_vts.csv ──┐
Sandbox Agent → benchmark_sandbox.csv ──┴→ Root merges; on new labels/Sandbox data → notify Detector Designer
Detector Designer → semia_malicious_labels → Root merges into benchmark_root.csv
```
