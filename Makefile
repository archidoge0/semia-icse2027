.PHONY: bmk-sync-skills bmk-aggregate bmk-pipeline \
       crawl-htmls parse-vt fetch-github-issues comparison-vt-sandbox label-vt \
       sandbox-start sandbox-stop sandbox-restart sandbox-status sandbox-validate sandbox-honeypot sandbox-export-csv \
       audit-stage1 audit-stage2 audit-stage3 audit-stage4 \
       audit-stage5 audit-stage6 audit-stage7 audit-stage8 \
       audit-all audit-clawnads help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-24s %s\n", $$1, $$2}'

# ── Root Agent ──────────────────────────────────────────────────────

bmk-sync-skills: ## Enumerate skills from resources/skills/ into output/benchmark_root.csv
	uv run python scripts/sync_skills.py

bmk-aggregate: ## Merge sub-agent CSVs and human labels into the master benchmark_root.csv
	uv run python scripts/aggregate.py

bmk-pipeline: bmk-sync-skills bmk-aggregate ## Run the full Root Agent pipeline (sync → aggregate)

# ── ClawHub Crawl & Parse ──────────────────────────────────────────

crawl-htmls: ## Fetch ClawHub skill pages (resume-safe, use WORKERS=6 LIMIT=N)
	uv run python scripts/crawl_clawhub_htmls.py \
		$(if $(WORKERS),--workers $(WORKERS)) \
		$(if $(LIMIT),--limit $(LIMIT)) \
		--headless

parse-vt: ## Parse ClawHub HTMLs into resources/clawhub-virustotal CSV
	uv run python scripts/parse_clawhub_virustotal.py

fetch-github-issues: ## Fetch GitHub issue body/content from classified CSV → resources/github_issues/
	uv run python scripts/fetch_github_issues_content.py $(if $(LIMIT),--limit $(LIMIT)) $(if $(SKIP_EXISTING),--skip-existing)

comparison: ## Build comparison CSV from scope via LLM (vt_hit, sandbox_hit); WORKERS=4 SCOPE= LIMIT=
	uv run python scripts/build_github_comparison.py $(if $(SCOPE),--scope $(SCOPE)) $(if $(LIMIT),--limit $(LIMIT)) $(if $(WORKERS),--workers $(WORKERS))

# ── Label (VT normalization) ──────────────────────────────────────────

label-vt: ## Normalize VT verdicts to canonical labels → output/benchmark_vts.csv
	uv run python scripts/normalize_vt_to_labels.py

# ── Sandbox Baseline Agent ──────────────────────────────────────────
# Host paths for OpenClaw config (must be absolute so container mounts your ~/.openclaw, not root's)
OPENCLAW_CONFIG_DIR ?= $(HOME)/.openclaw
OPENCLAW_WORKSPACE_DIR ?= $(HOME)/.openclaw/workspace
SANDBOX_COMPOSE = OPENCLAW_CONFIG_DIR="$(OPENCLAW_CONFIG_DIR)" OPENCLAW_WORKSPACE_DIR="$(OPENCLAW_WORKSPACE_DIR)" \
	docker compose --env-file .env -f src/semia_sandbox/docker-compose.yml

sandbox-start: ## Build images and start OpenClaw gateway (docker-compose in src/semia_sandbox/)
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

sandbox-honeypot: ## Run honeypot benchmark (JSON logs only; OFFSET=0 LIMIT=N WORKERS=4 VERBOSE=1 SKIP_EXISTING=1)
	uv run python -m semia_baseline.honeypot \
		$(if $(OFFSET),--offset $(OFFSET)) \
		$(if $(LIMIT),--limit $(LIMIT)) \
		$(if $(SKIP_EXISTING),--skip-existing) \
		$(if $(WORKERS),--workers $(WORKERS)) \
		$(if $(VERBOSE),--verbose)

sandbox-clean-errors: ## Delete sandbox-logs/*.json where error != null (failed/timeout runs)
	uv run python scripts/sandbox-clean-errors.py

sandbox-export-csv: ## Extract resources/record_sandbox.csv from sandbox-logs/*.json
	uv run python scripts/sandbox-export-csv.py

# ── Semia-Audit Detection Pipeline (8 stages) ────────────────────────

audit-stage1: ## Stage 1: Inline skill dirs → output/stage1/
	uv run semia-audit run --stage 1 $(if $(SKILL),--skill $(SKILL))

audit-stage2: ## Stage 2: BlockStream → output/stage2/
	uv run semia-audit run --stage 2 $(if $(SKILL),--skill $(SKILL))

audit-stage3: ## Stage 3: Regions → output/stage3/
	uv run semia-audit run --stage 3 $(if $(SKILL),--skill $(SKILL))

audit-stage4: ## Stage 4: Rough Contract → output/stage4/
	uv run semia-audit run --stage 4 $(if $(SKILL),--skill $(SKILL))

audit-stage5: ## Stage 5: Canonical Contract → output/stage5/
	uv run semia-audit run --stage 5 $(if $(SKILL),--skill $(SKILL))

audit-stage6: ## Stage 6: Policies → output/stage6/
	uv run semia-audit run --stage 6 $(if $(SKILL),--skill $(SKILL))

audit-stage7: ## Stage 7: Gates → output/stage7/
	uv run semia-audit run --stage 7 $(if $(SKILL),--skill $(SKILL))

audit-stage8: ## Stage 8: Emit contract → output/stage8/
	uv run semia-audit run --stage 8 $(if $(SKILL),--skill $(SKILL))

audit-all: ## Run full Semia-Audit pipeline (stages 1-8, SKILL=owner/slug for single)
	uv run semia-audit run --stage all $(if $(SKILL),--skill $(SKILL))

audit-clawnads: ## Validate pipeline on clawnads skill (end-to-end gate check)
	uv run semia-audit run --stage all --skill 4ormund/clawnads -v
