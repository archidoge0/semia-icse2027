# Semia-Audit

Semia-Audit: detecting malicious behavior in AI agent skills via static analysis and **agent-native fuzzing**.

---

## Project layout

| Path | Description |
|------|-------------|
| **`output/`** | Experimental or intermediate results (e.g. benchmark CSVs, per-stage outputs). |
| **`resources/`** | Objective assets: crawled/parsed data, skill lists, labels, etc. Not script-generated experiment outputs. |
| **`scope/`** | Scope files keyed by **skill name** (e.g. `github_issues_max5_per_author.scope`, `build_samples.scope`), used to define which skills participate in the pipeline or evaluation. |
| **`src/semia_sandbox/`** | Agent-native fuzzing sandbox and orchestration: OpenClaw Gateway client, concurrent execution, result aggregation. |
| **`src/semia_baseline/honeypot/`** | Core of agent-native fuzzing (honeypot agent detection):<br>• **`SKILL.md`** — defines Semia QA agent behaviour and test protocol (scenarios, environment, recording requirements);<br>• **`runner.py`** — execution entrypoint that runs skills in the sandbox per the SKILL and writes JSON logs. |
| **`Makefile`** | Single entrypoint for common tasks: env checks, crawl/parse/label, sandbox lifecycle, honeypot batch runs, Semia-Audit stages. |

---

## Environment setup

### 1. Install uv

Use [uv](https://docs.astral.sh/uv/) for Python dependencies and virtualenv:

```bash
# Linux/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

# or via pip
pip install uv
```

From the repo root:

```bash
cd /path/to/semia-audit
uv sync
```

All Python commands in this project are run via `uv run` (see Makefile).

### 2. OpenClaw and the sandbox (via Makefile)

OpenClaw runs in Docker; you don’t need to install OpenClaw itself. Use the Makefile targets below.

1. **Copy env file**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set at least:

   - `OPENCLAW_GATEWAY_TOKEN` — generate with `openssl rand -hex 32`.
   - `OPENCLAW_CONFIG_DIR` and `OPENCLAW_WORKSPACE_DIR` — typically `$(HOME)/.openclaw` and `$(HOME)/.openclaw/workspace`; if unset, the Makefile uses `$(HOME)/.openclaw`.
   - For LLM-backed pipelines, set `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, etc.

2. **Start the sandbox** (first run will pull/build images)

   ```bash
   make sandbox-start
   ```

   This will:

   - Build `openclaw:local` from upstream if missing;
   - Build `openclaw-sandbox:bookworm-slim` from `src/semia_sandbox/Dockerfile.sandbox` if missing;
   - Start the OpenClaw Gateway via docker compose.

3. **Validate the sandbox**

   ```bash
   make sandbox-validate
   ```

4. **Common sandbox commands**

   ```bash
   make sandbox-status   # container status and logs
   make sandbox-stop     # stop
   make sandbox-restart  # restart (e.g. after editing ~/.openclaw config)
   ```

Run agent-native fuzzing (honeypot) batches (requires the sandbox above):

```bash
make sandbox-honeypot          # default args
make sandbox-honeypot LIMIT=5 WORKERS=4 VERBOSE=1
```

---

## Makefile overview

From the repo root:

```bash
make help
```

lists all documented targets. Main groups:

- **Root Agent / Benchmark**: `bmk-sync-skills`, `bmk-aggregate`, `bmk-pipeline`
- **ClawHub crawl & parse**: `crawl-htmls`, `parse-vt`, `fetch-github-issues`, `comparison`
- **Labels**: `label-vt`
- **Sandbox**: `sandbox-start`, `sandbox-stop`, `sandbox-validate`, `sandbox-honeypot`, `sandbox-export-csv`
- **Semia-Audit pipeline (8 stages)**: `audit-stage1` … `audit-stage8`, or `audit-all`; use `SKILL=owner/slug` to restrict to one skill.

You **do not need to run** the Root Agent, ClawHub crawl/parse, or label-vt targets — the outputs are already in `resources/` for this repo. Those targets exist for re-running the data pipeline from scratch if needed.

Example — full audit for the clawnads skill only:

```bash
make audit-clawnads
```

---

## Summary

- **Results and intermediates** → `output/`
- **Objective assets** → `resources/`
- **Per–skill-name scope** → `scope/*.scope`
- **Agent-native fuzzing** → `src/semia_sandbox` (sandbox and orchestration) + `src/semia_baseline/honeypot/SKILL.md` and `runner.py` (protocol and execution)
- **Setup** → `uv sync` for deps; OpenClaw via `make sandbox-start` (and related Makefile targets), no separate OpenClaw install.
