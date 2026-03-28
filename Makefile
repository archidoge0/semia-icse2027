.PHONY: help \
       ensure-submodule fetch-clawhub-htmls parse-clawhub-virustotal fetch-github-issues-content \
       build-all-skills-scope build-github-issues-scope build-dev-dataset-scope build-dev-mini-dataset-scope \
       label-virustotal label-github-issues \
       audit-stage1 audit-stage2 audit-stage3 audit-stage4 audit-all audit-clawnads \
       clean-stage1 clean-stage2 clean-stage3 clean-stage4 clean-all \
       agg-benchmark-root agg-benchmark-github-issues-comp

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

audit-stage1: ## Run Stage 1 (inline markdown + semantic units)
	uv run semia-audit run --stage 1 $(AUDIT_RUN_ARGS)

audit-stage2: ## Run Stage 2 (rough contract synthesis)
	uv run semia-audit run --stage 2 $(AUDIT_RUN_ARGS)

audit-stage3: ## Run Stage 3 (canonical contract synthesis)
	uv run semia-audit run --stage 3 $(AUDIT_RUN_ARGS)

audit-stage4: ## Run Stage 4 (detector engine)
	uv run semia-audit run --stage 4 $(AUDIT_RUN_ARGS)

audit-all: ## Run all stages (1-4)
	uv run semia-audit run --stage all $(AUDIT_RUN_ARGS)

audit-clawnads: ## Run all stages on 4ormund/clawnads (quick test)
	uv run semia-audit run --stage all --skill 4ormund/clawnads -v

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

clean-stage4: ## Remove Stage 4 outputs
	uv run semia-audit clean --stage 4 $(AUDIT_CLEAN_ARGS)

clean-all: ## Remove all stage outputs
	uv run semia-audit clean --stage all $(AUDIT_CLEAN_ARGS)

# ── Benchmark Aggregation ────────────────────────────────────────────

agg-benchmark-root: ## Aggregate root benchmark results
	uv run python scripts/aggregate/agg_benchmark_root.py

agg-benchmark-github-issues-comp: ## Aggregate GitHub issues comparison
	uv run python scripts/aggregate/agg_benchmark_github_issues_comp.py $(if $(SCOPE),--scope $(SCOPE)) $(if $(LIMIT),--limit $(LIMIT)) $(if $(WORKERS),--workers $(WORKERS))
