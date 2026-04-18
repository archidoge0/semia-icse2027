.PHONY: help \
       ensure-submodule fetch-clawhub-htmls parse-clawhub-virustotal fetch-github-issues-content \
       build-all-skills-scope build-github-issues-scope build-human-audit-safe-scope build-dev-dataset-scope build-dev-mini-dataset-scope build-vt-dataset-scope build-vt-stratified-scope \
       label-virustotal label-github-issues \
       audit-stage1 audit-stage2 audit-stage3 audit-all audit-clawnads \
       mcp-serve \
       clean-stage1 clean-stage2 clean-stage3 clean-all \
       agg-benchmark-root \
       agg-dev-mini-comparison agg-dev-comparison \
       ablation-run ablation-eval ablation-dev-comparison

help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-24s %s\n", $$1, $$2}'

# ── Dataset Preparation ──────────────────────────────────────────────

ensure-submodule: ## Initialize/update the resources/skills submodule
	git submodule update --init --recursive resources/skills

build-all-skills-scope: ## Build scope file listing all skills
	uv run python scripts/scope/build_all_skills_scope.py

fetch-github-issues-content: ## Fetch GitHub issue content JSON
	uv run python scripts/resources/fetch_github_issues_content.py $(if $(LIMIT),--limit $(LIMIT)) $(if $(SKIP_EXISTING),--skip-existing)

fetch-clawhub-htmls: ## Fetch ClawHub HTML pages
	uv run python scripts/resources/fetch_clawhub_htmls.py \
		$(if $(WORKERS),--workers $(WORKERS)) \
		$(if $(LIMIT),--limit $(LIMIT)) \
		--headless

parse-clawhub-virustotal: ## Parse ClawHub VirusTotal data
	uv run python scripts/resources/parse_clawhub_virustotal.py

build-github-issues-scope: ## Build scope file from GitHub issues
	uv run python scripts/scope/build_github_issues_scope.py

build-dev-dataset-scope: ## Build scope file for dev dataset
	uv run python scripts/scope/build_dev_dataset_scope.py

build-dev-mini-dataset-scope: ## Build scope file for dev mini dataset
	uv run python scripts/scope/build_dev_mini_dataset_scope.py

build-vt-dataset-scope: ## Build scope file from VirusTotal CSV
	uv run python scripts/scope/build_vt_dataset_scope.py

build-vt-stratified-scope: ## Build stratified sample scope from VirusTotal CSV
	uv run python scripts/scope/build_vt_stratified_scope.py

build-scope: ## Build all scope files
	make build-github-issues-scope
	make build-human-audit-safe-scope
	make build-dev-dataset-scope
	make build-dev-mini-dataset-scope
	make build-vt-dataset-scope
	make build-vt-stratified-scope

# ── VirusTotal Scanning ──────────────────────────────────────────────

SCAN_VT_ARGS = --scope $(or $(SCOPE),scope/dev_dataset.scope) \
               --skills-dir resources/skills/skills \
               --output resources/vt_scan_results.csv

scan-virustotal: ## Scan skills via VT API (missing from benchmark)
	uv run python scripts/resources/scan_virustotal.py $(SCAN_VT_ARGS) $(if $(LIMIT),--limit $(LIMIT))

scan-virustotal-dry: ## Dry run: show which skills would be scanned + hashes
	uv run python scripts/resources/scan_virustotal.py $(SCAN_VT_ARGS) --dry-run

# ── Labeling ─────────────────────────────────────────────────────────

label-virustotal: ## Generate labels from VirusTotal data
	uv run python scripts/labeling/label_virustotal.py

label-github-issues: ## Generate labels from GitHub issues
	uv run python scripts/labeling/label_github_issues.py

# ── Static Analysis ──────────────────────────────────────────────────

# Audit targets accept either:
# - SKILL=owner/slug
# - SCOPE=scope/dev_dataset.scope
AUDIT_RUN_ARGS = $(if $(SCOPE),--scope $(SCOPE),$(if $(SKILL),--skill $(SKILL))) $(if $(VERBOSE),-v)

audit-stage1: ## Run Stage 1 (inline markdown + source files + semantic units)
	uv run semia-audit run --stage 1 $(AUDIT_RUN_ARGS)

audit-stage2: ## Run Stage 2 (SDL fact synthesis via LLM)
	uv run semia-audit run --stage 2 $(AUDIT_RUN_ARGS)

audit-stage3: ## Run Stage 3 (Souffle static analysis + label CSV)
	uv run semia-audit run --stage 3 $(AUDIT_RUN_ARGS)

audit-all: ## Run all stages (1-3)
	uv run semia-audit run --stage all $(AUDIT_RUN_ARGS)

mcp-serve: ## Start the stdio MCP wrapper around the existing semia-audit CLI
	PYTHONPATH=src .venv/bin/python -m semia_audit.mcp_server

# Clean targets accept either:
# - SKILL=owner/slug  (clean a single skill)
# - SCOPE=scope/dev_dataset.scope  (clean all skills in the scope)
AUDIT_CLEAN_ARGS = $(if $(SCOPE),--scope $(SCOPE),$(if $(SKILL),--skill $(SKILL))) $(if $(VERBOSE),-v)

clean-stage1: ## Remove Stage 1 outputs
	uv run semia-audit clean --stage 1 $(AUDIT_CLEAN_ARGS)

clean-stage2: ## Remove Stage 2 outputs
	uv run semia-audit clean --stage 2 $(AUDIT_CLEAN_ARGS)

clean-stage3: ## Remove Stage 3 outputs
	uv run semia-audit clean --stage 3 $(AUDIT_CLEAN_ARGS)

clean-all: ## Remove all stage outputs
	uv run semia-audit clean --stage all $(AUDIT_CLEAN_ARGS)

# ── Benchmark Aggregation ────────────────────────────────────────────

agg-benchmark-root: ## Aggregate root benchmark results
	uv run python scripts/aggregate/agg_benchmark_root.py

agg-dev-mini-comparison: ## Compare VT vs Semia on dev_mini_dataset (label-match metrics)
	uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_mini_dataset.scope

agg-dev-comparison: ## Compare VT vs Semia on dev_dataset (label-match metrics)
	uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_dataset.scope

# ── Ablation Study (LLM-as-Judge) ───────────────────────────────────

# Ablation run accepts:
# - SCOPE=scope/dev_dataset.scope (required)
# - OUTPUT=output/ablation_test (default)
# - MODE=full|batch|single (default: full)
ABLATION_OUTPUT ?= output/ablation_test

ablation-run: ## Run ablation study (LLM-as-Judge) on skills
	uv run python -m ablation_study.run \
		--benchmark-dir output/stages/$(basename $(notdir $(SCOPE))) \
		--output-dir $(ABLATION_OUTPUT) \
		$(if $(MODE),--mode $(MODE)) \
		$(if $(VERBOSE),-v)

ablation-eval: ## Evaluate ablation results against ground truth
	uv run python -m ablation_study.evaluate \
		--scope $(SCOPE) \
		--ablation-dir $(ABLATION_OUTPUT) \
		$(if $(SEMIA_DIR),--semia-dir $(SEMIA_DIR)) \
		$(if $(MALICIOUS_SCOPE),--malicious-scope $(MALICIOUS_SCOPE)) \
		$(if $(SAFE_SCOPE),--safe-scope $(SAFE_SCOPE)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-dev-comparison: ## Compare Ablation vs Semia on dev_dataset
	uv run python -m ablation_study.evaluate \
		--scope scope/dev_dataset.scope \
		--ablation-dir $(or $(ABLATION_OUTPUT),output/ablation_test) \
		--semia-dir output/stages/dev_dataset \
		--output $(or $(OUTPUT),output/ablation_dev_comparison.csv)
