.PHONY: bmk-sync-skills bmk-aggregate bmk-pipeline \
       sandbox-setup sandbox-validate sandbox-honeypot help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-24s %s\n", $$1, $$2}'

# ── Root Agent ──────────────────────────────────────────────────────

bmk-sync-skills: ## Enumerate skills from resources/skills/ into output/benchmark_root.csv
	uv run python scripts/sync_skills.py

bmk-aggregate: ## Merge sub-agent CSVs and human labels into the master benchmark_root.csv
	uv run python scripts/aggregate.py

bmk-pipeline: bmk-sync-skills bmk-aggregate ## Run the full Root Agent pipeline (sync → aggregate)

# ── Sandbox Baseline Agent ──────────────────────────────────────────

sandbox-setup: ## Configure OpenClaw sandbox (mode=all, scope=session, workspaceAccess=rw) and build Docker image
	openclaw config set agents.defaults.sandbox.mode "all"
	openclaw config set agents.defaults.sandbox.scope "session"
	openclaw config set agents.defaults.sandbox.workspaceAccess "rw"
	@echo "Sandbox config applied. Build Docker image if needed:"
	@echo "  scripts/sandbox-setup.sh   (from OpenClaw install)"

sandbox-validate: ## Validate that OpenClaw sandbox is correctly configured
	uv run python -c "from semia_sandbox import validate_sandbox_config; validate_sandbox_config(); print('Sandbox config OK')"

sandbox-honeypot: ## Run honeypot benchmark against all skills (use LIMIT=N WORKERS=4 VERBOSE=1 to customise)
	uv run python -m semia_baseline.honeypot \
		$(if $(LIMIT),--limit $(LIMIT)) \
		$(if $(WORKERS),--workers $(WORKERS)) \
		$(if $(VERBOSE),--verbose)
