.PHONY: help \
       ensure-submodule fetch-clawhub-htmls parse-clawhub-virustotal fetch-github-issues-content \
       build-all-skills-scope build-github-issues-scope build-dev-dataset-scope build-dev-mini-dataset-scope \
       label-virustotal label-github-issues \
       sandbox-start sandbox-stop sandbox-restart sandbox-status sandbox-validate sandbox-runner sandbox-clean-error-logs sandbox-export-csv-from-logs \
       audit-stage1 audit-stage2 audit-stage3 audit-all audit-clawnads \
       clean-stage1 clean-stage2 clean-stage3 clean-stage4 clean-all \
       agg-benchmark-root agg-benchmark-github-issues-comp benchmark-pipeline

help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-24s %s\n", $$1, $$2}'

# ── Dataset Preparation ──────────────────────────────────────────────

ensure-submodule: ## Initialize/update the resources/skills submodule
	git submodule update --init --recursive resources/skills

build-all-skills-scope:
	uv run python scripts/scope/build_all_skills_scope.py

fetch-github-issues-content:
	uv run python scripts/resources/fetch_github_issues_content.py $(if $(LIMIT),--limit $(LIMIT)) $(if $(SKIP_EXISTING),--skip-existing)

fetch-clawhub-htmls:
	uv run python scripts/resources/fetch_clawhub_htmls.py \
		$(if $(WORKERS),--workers $(WORKERS)) \
		$(if $(LIMIT),--limit $(LIMIT)) \
		--headless

parse-clawhub-virustotal:
	uv run python scripts/resources/parse_clawhub_virustotal.py

build-github-issues-scope:
	uv run python scripts/scope/build_github_issues_scope.py

build-dev-dataset-scope:
	uv run python scripts/scope/build_dev_dataset_scope.py

build-dev-mini-dataset-scope:
	uv run python scripts/scope/build_dev_mini_dataset_scope.py

label-virustotal:
	uv run python scripts/labeling/label_virustotal.py

label-github-issues:
	uv run python scripts/labeling/label_github_issues.py

# ── Sandbox Run + Export ────────────────────────────────────────────
# Host paths for OpenClaw config. Must be absolute so container mounts your ~/.openclaw, not root's.
OPENCLAW_CONFIG_DIR ?= $(HOME)/.openclaw
OPENCLAW_WORKSPACE_DIR ?= $(HOME)/.openclaw/workspace
SANDBOX_COMPOSE = OPENCLAW_CONFIG_DIR="$(OPENCLAW_CONFIG_DIR)" OPENCLAW_WORKSPACE_DIR="$(OPENCLAW_WORKSPACE_DIR)" \
	docker compose --env-file .env -f src/semia_sandbox/docker-compose.yml

sandbox-start: ## Build images and start the OpenClaw gateway
	@docker image inspect openclaw:local >/dev/null 2>&1 || (echo "Building openclaw:local from upstream..." && docker build -t openclaw:local "https://github.com/openclaw/openclaw.git#main")
	@docker image inspect openclaw-sandbox:bookworm-slim >/dev/null 2>&1 || (echo "Building openclaw-sandbox:bookworm-slim..." && docker build -t openclaw-sandbox:bookworm-slim -f src/semia_sandbox/Dockerfile.sandbox .)
	$(SANDBOX_COMPOSE) build openclaw-gateway
	$(SANDBOX_COMPOSE) up -d openclaw-gateway
	@echo "Waiting for gateway..."
	@sleep 5
	@sudo chmod -R a+r $(HOME)/.openclaw/ 2>/dev/null || true
	@sudo find $(HOME)/.openclaw -type d -exec chmod a+rx {} + 2>/dev/null || true
	@$(SANDBOX_COMPOSE) logs --tail 5 openclaw-gateway
	@echo "" && echo "Gateway running. Validate with: make sandbox-validate"

sandbox-stop: ## Stop the OpenClaw gateway
	$(SANDBOX_COMPOSE) down
	@echo "Gateway stopped."

sandbox-restart: ## Restart OpenClaw gateway (e.g. after editing ~/.openclaw/openclaw.json)
	$(SANDBOX_COMPOSE) up -d --force-recreate openclaw-gateway

sandbox-status: ## Show OpenClaw gateway container status and recent logs
	@echo "=== Gateway containers ==="
	@$(SANDBOX_COMPOSE) ps
	@echo ""
	@echo "=== Recent gateway logs (last 15 lines) ==="
	@$(SANDBOX_COMPOSE) logs --tail 15 openclaw-gateway 2>/dev/null || true

sandbox-validate: ## Validate that OpenClaw sandbox is correctly configured
	uv run python -c "from semia_sandbox import validate_sandbox_config; validate_sandbox_config(); print('Sandbox config OK')"

sandbox-runner: ## Run the honeypot benchmark on scope/dev_dataset.scope → output/sandbox-logs/
	uv run python scripts/sandbox/runner.py \
		$(if $(OFFSET),--offset $(OFFSET)) \
		$(if $(LIMIT),--limit $(LIMIT)) \
		$(if $(SKIP_EXISTING),--skip-existing) \
		$(if $(WORKERS),--workers $(WORKERS)) \
		$(if $(VERBOSE),--verbose)

sandbox-clean-error-logs: ## Delete failed sandbox log JSON files from output/sandbox-logs/
	uv run python scripts/sandbox/clean_error_logs.py

sandbox-export-csv-from-logs: ## Export output/record_sandbox.csv from output/sandbox-logs/*.json
	uv run python scripts/sandbox/export_csv_from_logs.py

# ── Static Analysis ──────────────────────────────────────────────────

# Audit targets accept either:
# - SKILL=owner/slug
# - SCOPE=scope/dev_dataset.scope
AUDIT_RUN_ARGS = $(if $(SCOPE),--scope $(SCOPE),$(if $(SKILL),--skill $(SKILL))) $(if $(VERBOSE),-v)

audit-stage1:
	uv run semia-audit run --stage 1 $(AUDIT_RUN_ARGS)

audit-stage2:
	uv run semia-audit run --stage 2 $(AUDIT_RUN_ARGS)

audit-stage3:
	uv run semia-audit run --stage 3 $(AUDIT_RUN_ARGS)

audit-stage4:
	uv run semia-audit run --stage 4 $(AUDIT_RUN_ARGS)

audit-all:
	uv run semia-audit run --stage all $(AUDIT_RUN_ARGS)

audit-clawnads:
	uv run semia-audit run --stage all --skill 4ormund/clawnads -v

# Clean targets accept either:
# - SKILL=owner/slug  (clean a single skill)
# - SCOPE=scope/dev_dataset.scope  (clean all skills in the scope)
AUDIT_CLEAN_ARGS = $(if $(SCOPE),--scope $(SCOPE),$(if $(SKILL),--skill $(SKILL))) $(if $(VERBOSE),-v)

clean-stage1:
	uv run semia-audit clean --stage 1 $(AUDIT_CLEAN_ARGS)

clean-stage2:
	uv run semia-audit clean --stage 2 $(AUDIT_CLEAN_ARGS)

clean-stage3:
	uv run semia-audit clean --stage 3 $(AUDIT_CLEAN_ARGS)

clean-stage4:
	uv run semia-audit clean --stage 4 $(AUDIT_CLEAN_ARGS)

clean-all:
	uv run semia-audit clean --stage all $(AUDIT_CLEAN_ARGS)

# ── Benchmark Aggregation ────────────────────────────────────────────

agg-benchmark-root:
	uv run python scripts/aggregate/agg_benchmark_root.py

agg-benchmark-github-issues-comp:
	uv run python scripts/aggregate/agg_benchmark_github_issues_comp.py $(if $(SCOPE),--scope $(SCOPE)) $(if $(LIMIT),--limit $(LIMIT)) $(if $(WORKERS),--workers $(WORKERS))
