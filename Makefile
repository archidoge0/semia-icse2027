.PHONY: help \
       ensure-submodule fetch-clawhub-htmls parse-clawhub-virustotal fetch-clawhub-scan-results fetch-github-issues-content \
       build-all-skills-scope build-github-issues-scope build-dev-dataset-scope build-dev-mini-dataset-scope build-vt-dataset-scope build-vt-stratified-scope \
       verify-paper taxonomy-patterns \
       ext-markets-collect ext-markets-check ext-markets-run ext-markets-score \
       label-virustotal label-github-issues \
       audit-stage1 audit-stage2 audit-stage3 audit-witness audit-all audit-all-skills \
       mcp-serve \
       clean-stage1 clean-stage2 clean-stage3 clean-all \
       agg-benchmark-root \
       agg-corpus-stats agg-iaa agg-per-category-recall agg-stage2-convergence agg-stage3-runtime agg-eval-report \
       agg-dev-mini-comparison agg-dev-comparison \
       ablation-pipeline-run ablation-pipeline-comparison ablation-pipeline-dev-comparison ablation-pipeline-clean \
       ablation-gpt53-init ablation-gpt53-stage2 ablation-gpt53-stage3 ablation-gpt53-run ablation-gpt53-comparison ablation-gpt53-clean \
       ablation-kimi-init ablation-kimi-stage2 ablation-kimi-stage3 ablation-kimi-run ablation-kimi-comparison ablation-kimi-clean \
       ablation-sonnet-init ablation-sonnet-stage2 ablation-sonnet-stage3 ablation-sonnet-run ablation-sonnet-comparison ablation-sonnet-clean \
       ablation-gpt54-init ablation-gpt54-stage2 ablation-gpt54-stage3 ablation-gpt54-run ablation-gpt54-comparison ablation-gpt54-clean \
       ablation-deepseekv4-init ablation-deepseekv4-stage2 ablation-deepseekv4-stage3 ablation-deepseekv4-run ablation-deepseekv4-comparison ablation-deepseekv4-clean \
       ablation-iteration-stage2 ablation-iteration-stage3 ablation-iteration-run ablation-iteration-comparison ablation-iteration-clean \
       ablation-full-comparison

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

fetch-clawhub-scan-results: ## Fetch ClawHub /scan JSON snapshots for a scope (default: all_skills, skip existing, workers=16)
	uv run python scripts/resources/fetch_clawhub_scan_results.py \
		--scope $(or $(SCOPE),scope/all_skills.scope) \
		--workers $(or $(WORKERS),16) \
		$(if $(LIMIT),--limit $(LIMIT)) \
		$(if $(filter 0,$(or $(SKIP_EXISTING),1)),--no-skip-existing,--skip-existing)

build-github-issues-scope: ## Build scope file from GitHub issues
	uv run python scripts/scope/build_github_issues_scope.py

build-dev-dataset-scope: ## Build scope file for dev dataset
	uv run python scripts/scope/build_dev_dataset_scope.py

build-dev-mini-dataset-scope: ## Build scope file for dev mini dataset
	uv run python scripts/scope/build_dev_mini_dataset_scope.py

build-vt-dataset-scope: ## Build scope file from VirusTotal CSV
	uv run python scripts/scope/build_vt_dataset_scope.py

taxonomy-patterns: ## Recompute Table I from the 1,010 operation annotations
	python3 -B scripts/paper/score_taxonomy.py

verify-paper: ## Check the saved paper studies offline
	python3 -B scripts/paper/verify_saved.py

build-vt-stratified-scope: ## Build stratified sample scope from VirusTotal CSV
	uv run python scripts/scope/build_vt_stratified_scope.py

ext-markets-collect: ## Re-fetch the 100 external-market skills at pinned commits (no execution)
	uv run python scripts/ext_markets/collect.py

ext-markets-check: ## Verify local external-market skills against recorded hashes
	uv run python scripts/ext_markets/collect.py --check

ext-markets-run: ## Run SEMIA (Opus 4.6) on the 100 external-market skills
	$(call LLM_ENV,anthropic,claude-opus-4-6) uv run semia-audit run --stage all --scope scope/ext_markets.scope --output-root output/current_external --workers 6 --retry-rounds 2

ext-markets-score: ## Annotator agreement and SEMIA P/R/F1 on the 100 external-market skills
	python3 -B scripts/paper/score_external.py

build-scope: ## Build all scope files
	make build-github-issues-scope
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

# Default: verbose CLI (-v). Disable with `make VERBOSE=` or `VERBOSE=0`.
VERBOSE ?= 1
VERBOSE_FLAG = $(if $(filter-out 0,$(VERBOSE)),-v)

# LLM provider/model selection lives in Makefile; .env only holds credentials/endpoints.
LLM_ENV = SEMIA_AUDIT_LLM_PROVIDER=$(1) $(if $(filter anthropic,$(1)),SEMIA_AUDIT_ANTHROPIC_MODEL=$(2),$(if $(filter kimi,$(1)),SEMIA_AUDIT_KIMI_MODEL=$(2),SEMIA_AUDIT_OPENAI_MODEL=$(2)))

# Audit targets accept either:
# - SKILL=owner/slug
# - SCOPE=scope/dev_146.scope
AUDIT_LLM_PROVIDER ?= anthropic
AUDIT_LLM_MODEL ?= claude-opus-4-6
AUDIT_LLM_ENV = $(call LLM_ENV,$(AUDIT_LLM_PROVIDER),$(AUDIT_LLM_MODEL))
FORCE_FLAG = $(if $(and $(filter command line,$(origin FORCE)),$(filter 1 true yes,$(FORCE))),--force)
AUDIT_RUN_ARGS = $(FORCE_FLAG) $(if $(SCOPE),--scope $(SCOPE)) $(if $(SKILL),--skill $(SKILL)) $(if $(WORKERS),--workers $(WORKERS)) $(if $(RETRY_ROUNDS),--retry-rounds $(RETRY_ROUNDS)) $(VERBOSE_FLAG)
AUDIT_ALL_SKILLS_SCOPE ?= scope/all_skills.scope
AUDIT_ALL_SKILLS_PROVIDER ?= openai-responses
AUDIT_ALL_SKILLS_MODEL ?= gpt-5.3-codex
AUDIT_ALL_SKILLS_WORKERS ?= 10
AUDIT_ALL_SKILLS_RETRY_ROUNDS ?= 1
AUDIT_ALL_SKILLS_ENV = $(call LLM_ENV,$(AUDIT_ALL_SKILLS_PROVIDER),$(AUDIT_ALL_SKILLS_MODEL))

# Resolve SCOPE/SKILL to the output/stages subdirectory name
STAGES_DIR = output/stages/$(if $(SCOPE),$(basename $(notdir $(SCOPE))),$(if $(SKILL),$(subst /,__,$(SKILL)),dev_146))

audit-stage1: ## Run Stage 1 (inline markdown + source files + semantic units)
	uv run semia-audit run --stage 1 $(AUDIT_RUN_ARGS)

audit-stage2: ## Run Stage 2 (SDL fact synthesis via LLM)
	$(AUDIT_LLM_ENV) uv run semia-audit run --stage 2 $(AUDIT_RUN_ARGS)

audit-stage3: ## Run Stage 3 (Souffle static analysis + label CSV)
	uv run semia-audit run --stage 3 $(AUDIT_RUN_ARGS)

audit-witness: ## Export derivation trees for existing Stage 3 findings (no model calls)
	uv run semia-audit witness $(if $(SCOPE),--scope $(SCOPE)) $(if $(SKILL),--skill $(SKILL)) $(if $(OUTPUT_ROOT),--output-root $(OUTPUT_ROOT))

audit-all: ## Run all stages (1-3)
	$(AUDIT_LLM_ENV) uv run semia-audit run --stage all $(AUDIT_RUN_ARGS)

audit-all-skills: ## Run all skills with the cheap GPT-5.3 Codex path
	$(AUDIT_ALL_SKILLS_ENV) uv run semia-audit run --stage all --scope $(AUDIT_ALL_SKILLS_SCOPE) $(FORCE_FLAG) --workers $(or $(WORKERS),$(AUDIT_ALL_SKILLS_WORKERS)) --retry-rounds $(or $(RETRY_ROUNDS),$(AUDIT_ALL_SKILLS_RETRY_ROUNDS)) $(VERBOSE_FLAG)

mcp-serve: ## Start the stdio MCP wrapper around the existing semia-audit CLI
	$(AUDIT_LLM_ENV) PYTHONPATH=src .venv/bin/python -m semia_audit.mcp_server

# Clean targets accept either:
# - SKILL=owner/slug  (clean a single skill)
# - SCOPE=scope/dev_146.scope  (clean all skills in the scope)
AUDIT_CLEAN_ARGS = $(if $(SCOPE),--scope $(SCOPE)) $(if $(SKILL),--skill $(SKILL)) $(VERBOSE_FLAG)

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

agg-corpus-stats: ## Compute corpus-level dataset stats (14k/10k/541/...) -> output/corpus_stats.json
	uv run python scripts/aggregate/agg_corpus_stats.py

agg-iaa: ## Compute inter-annotator agreement (raw, kappa, Jaccard) -> output/iaa_stats.json
	uv run python scripts/aggregate/agg_iaa.py

agg-per-category-recall: ## Per-category detection recall (11 risk categories) -> output/per_category_recall.csv
	uv run python scripts/aggregate/agg_per_category_recall.py

agg-stage2-convergence: ## Aggregate Stage 2 CGRS convergence stats -> output/stage2_convergence.{json,csv}
	uv run python scripts/aggregate/agg_stage2_convergence.py $(if $(SCOPE),--scope $(SCOPE))

agg-stage3-runtime: ## Aggregate Stage 3 per-skill runtime metadata -> output/stage3_runtime.json
	uv run python scripts/aggregate/agg_stage3_runtime.py $(if $(SCOPE),--scope $(SCOPE))

agg-eval-report: ## Summarize fresh runs -> output/eval_report.md
	make agg-vt-stratified-comparison
	make ablation-full-comparison
	make agg-corpus-stats
	make agg-iaa
	make agg-per-category-recall
	make agg-stage2-convergence
	uv run python scripts/aggregate/agg_eval_report.py

agg-dev-mini-comparison: ## Compare VT vs Semia on dev_mini_dataset (skill-match metrics)
	uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_mini_dataset.scope

agg-dev-comparison: ## Compare VT vs Semia on the independently labeled development set
	uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_146.scope

agg-vt-stratified-comparison: ## Compare VT vs ClawHub vs Semia on vt_stratified_sample (skill-match metrics)
	uv run python scripts/aggregate/agg_comparison.py --scope scope/vt_stratified_sample.scope --clawhub-scan-dir resources/clawhub_scan_results

# ── Ablation Study ────────────────────────────────────────────────────

# ── Ablation-Pipeline: bypass pipeline, direct LLM judgment ───────────
# Ablation run accepts either:
# - SKILL=owner/slug
# - SCOPE=scope/dev_146.scope
ABLATION_PIPELINE_OUTPUT ?= output/ablation_pipeline
ABLATION_PIPELINE_PROVIDER ?= anthropic
ABLATION_PIPELINE_MODEL ?= claude-opus-4-6
ABLATION_PIPELINE_MAX_WORKERS ?= 10
ABLATION_SCOPE_ARGS = $(if $(SCOPE),--scope $(SCOPE)) $(if $(SKILL),--skill $(SKILL))
ABLATION_MAKE_ARGS  = $(if $(SCOPE),SCOPE=$(SCOPE)) $(if $(SKILL),SKILL=$(SKILL))
ABLATION_CLEAN_ARGS = $(ABLATION_SCOPE_ARGS) $(VERBOSE_FLAG)
ABLATION_SCOPE_GUARD = @test -n "$(strip $(SCOPE)$(SKILL))" || (echo "ablation clean requires SCOPE=scope/... or SKILL=owner/slug" >&2; exit 1)

ABLATION_PIPELINE_DIR = $(ABLATION_PIPELINE_OUTPUT)/$(notdir $(STAGES_DIR))

ablation-pipeline-run: ## Direct LLM judgment on skills (bypass pipeline)
	uv run python -m ablation_study.run \
		--benchmark-dir $(STAGES_DIR) \
		--output-dir $(ABLATION_PIPELINE_DIR) \
		--provider $(ABLATION_PIPELINE_PROVIDER) \
		--model $(ABLATION_PIPELINE_MODEL) \
		--max-workers $(ABLATION_PIPELINE_MAX_WORKERS) \
		$(VERBOSE_FLAG)

ablation-pipeline-comparison: ## Evaluate direct LLM judgment against ground truth
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--pipeline-dir $(ABLATION_PIPELINE_DIR) \
		--semia-dir $(or $(SEMIA_DIR),$(STAGES_DIR)) \
		$(if $(GROUND_TRUTH),--ground-truth $(GROUND_TRUTH)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-pipeline-dev-comparison: ## Compare direct LLM judgment vs Semia on dev_dataset
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--pipeline-dir $(ABLATION_PIPELINE_DIR) \
		--semia-dir $(STAGES_DIR) \
		$(if $(GPT53_DIR),--gpt53-dir $(GPT53_DIR)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-pipeline-clean: ## Remove pipeline ablation outputs for selected scope/skill
	$(ABLATION_SCOPE_GUARD)
	uv run python scripts/ablation/clean_pipeline.py \
		$(ABLATION_CLEAN_ARGS) \
		--output-root $(ABLATION_PIPELINE_OUTPUT)

# ── Ablation-GPT53: swap LLM in pipeline to GPT-5.3 Codex ───────────

ABLATION_GPT53_ROOT ?= output/ablation_gpt53
ABLATION_GPT53_PROVIDER ?= openai-responses
ABLATION_GPT53_MODEL ?= gpt-5.3-codex
ABLATION_GPT53_ENV = $(call LLM_ENV,$(ABLATION_GPT53_PROVIDER),$(ABLATION_GPT53_MODEL))

ablation-gpt53-init: ## Copy stage1 artifacts into GPT-5.3 ablation output
	uv run python scripts/ablation/copy_stage1.py $(ABLATION_SCOPE_ARGS) --dst-root $(ABLATION_GPT53_ROOT)

ablation-gpt53-stage2: ## Run Stage 2 with GPT-5.3 Codex
	$(ABLATION_GPT53_ENV) uv run semia-audit run --stage 2 --output-root $(ABLATION_GPT53_ROOT) $(AUDIT_RUN_ARGS)

ablation-gpt53-stage3: ## Run Stage 3 on GPT-5.3 ablation output
	uv run semia-audit run --stage 3 --output-root $(ABLATION_GPT53_ROOT) $(AUDIT_RUN_ARGS)

ablation-gpt53-run: ## Run full GPT-5.3 ablation (init + stage2 + stage3)
	make ablation-gpt53-init $(ABLATION_MAKE_ARGS)
	make ablation-gpt53-stage2 $(ABLATION_MAKE_ARGS)
	make ablation-gpt53-stage3 $(ABLATION_MAKE_ARGS)

ablation-gpt53-comparison: ## Evaluate GPT-5.3 ablation against ground truth / Semia
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--gpt53-dir $(ABLATION_GPT53_ROOT)/$(notdir $(STAGES_DIR)) \
		--semia-dir $(or $(SEMIA_DIR),$(STAGES_DIR)) \
		$(if $(GROUND_TRUTH),--ground-truth $(GROUND_TRUTH)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-gpt53-clean: ## Remove GPT-5.3 ablation outputs for selected scope/skill
	$(ABLATION_SCOPE_GUARD)
	uv run semia-audit clean --stage all \
		$(ABLATION_CLEAN_ARGS) \
		--output-root $(ABLATION_GPT53_ROOT)

# ── Ablation-Kimi: swap LLM to Kimi K2 ───────────────────────────────
#
# Configure via env or .env:
#   SEMIA_AUDIT_KIMI_API_KEY=<moonshot-api-key>
#   SEMIA_AUDIT_KIMI_ENDPOINT=https://api.moonshot.cn/v1    (default)
#   SEMIA_AUDIT_KIMI_MODEL=kimi-k2-0711                     (default)

ABLATION_KIMI_ROOT ?= output/ablation_kimi
ABLATION_KIMI_MODEL ?= kimi-k2.5
ABLATION_KIMI_ENV = SEMIA_AUDIT_LLM_PROVIDER=kimi SEMIA_AUDIT_KIMI_MODEL=$(ABLATION_KIMI_MODEL)

ablation-kimi-init: ## Copy stage1 artifacts into ablation Kimi output
	uv run python scripts/ablation/copy_stage1.py $(ABLATION_SCOPE_ARGS) --dst-root $(ABLATION_KIMI_ROOT)

ablation-kimi-stage2: ## Run Stage 2 with Kimi K2
	$(ABLATION_KIMI_ENV) uv run semia-audit run --stage 2 --output-root $(ABLATION_KIMI_ROOT) $(AUDIT_RUN_ARGS)

ablation-kimi-stage3: ## Run Stage 3 on Kimi K2 output
	uv run semia-audit run --stage 3 --output-root $(ABLATION_KIMI_ROOT) $(AUDIT_RUN_ARGS)

ablation-kimi-run: ## Run full Kimi ablation (init + stage2 + stage3)
	make ablation-kimi-init $(ABLATION_MAKE_ARGS)
	make ablation-kimi-stage2 $(ABLATION_MAKE_ARGS)
	make ablation-kimi-stage3 $(ABLATION_MAKE_ARGS)

ablation-kimi-comparison: ## Evaluate Kimi ablation against ground truth / Semia
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--kimi-dir $(ABLATION_KIMI_ROOT)/$(notdir $(STAGES_DIR)) \
		--semia-dir $(or $(SEMIA_DIR),$(STAGES_DIR)) \
		$(if $(GROUND_TRUTH),--ground-truth $(GROUND_TRUTH)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-kimi-clean: ## Remove Kimi ablation outputs for selected scope/skill
	$(ABLATION_SCOPE_GUARD)
	uv run semia-audit clean --stage all \
		$(ABLATION_CLEAN_ARGS) \
		--output-root $(ABLATION_KIMI_ROOT)

# ── Ablation-Sonnet: swap LLM to Claude Sonnet 4.6 ──────────────────

ABLATION_SONNET_ROOT ?= output/ablation_sonnet
ABLATION_SONNET_MODEL ?= claude-sonnet-4-6
ABLATION_SONNET_ENV = $(call LLM_ENV,anthropic,$(ABLATION_SONNET_MODEL))

ablation-sonnet-init: ## Copy stage1 artifacts into ablation Sonnet output
	uv run python scripts/ablation/copy_stage1.py $(ABLATION_SCOPE_ARGS) --dst-root $(ABLATION_SONNET_ROOT)

ablation-sonnet-stage2: ## Run Stage 2 with Claude Sonnet
	$(ABLATION_SONNET_ENV) uv run semia-audit run --stage 2 --output-root $(ABLATION_SONNET_ROOT) $(AUDIT_RUN_ARGS)

ablation-sonnet-stage3: ## Run Stage 3 on Sonnet output
	uv run semia-audit run --stage 3 --output-root $(ABLATION_SONNET_ROOT) $(AUDIT_RUN_ARGS)

ablation-sonnet-run: ## Run full Sonnet ablation (init + stage2 + stage3)
	make ablation-sonnet-init $(ABLATION_MAKE_ARGS)
	make ablation-sonnet-stage2 $(ABLATION_MAKE_ARGS)
	make ablation-sonnet-stage3 $(ABLATION_MAKE_ARGS)

ablation-sonnet-comparison: ## Evaluate Sonnet ablation against ground truth / Semia
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--sonnet-dir $(ABLATION_SONNET_ROOT)/$(notdir $(STAGES_DIR)) \
		--semia-dir $(or $(SEMIA_DIR),$(STAGES_DIR)) \
		$(if $(GROUND_TRUTH),--ground-truth $(GROUND_TRUTH)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-sonnet-clean: ## Remove Sonnet ablation outputs for selected scope/skill
	$(ABLATION_SCOPE_GUARD)
	uv run semia-audit clean --stage all \
		$(ABLATION_CLEAN_ARGS) \
		--output-root $(ABLATION_SONNET_ROOT)

# ── Ablation-GPT54: swap LLM to GPT-5.4 ─────────────────────────────

ABLATION_GPT54_ROOT ?= output/ablation_gpt54
ABLATION_GPT54_PROVIDER ?= openai-responses
ABLATION_GPT54_MODEL ?= gpt-5.4
ABLATION_GPT54_ENV = $(call LLM_ENV,$(ABLATION_GPT54_PROVIDER),$(ABLATION_GPT54_MODEL))

ablation-gpt54-init: ## Copy stage1 artifacts into ablation GPT-5.4 output
	uv run python scripts/ablation/copy_stage1.py $(ABLATION_SCOPE_ARGS) --dst-root $(ABLATION_GPT54_ROOT)

ablation-gpt54-stage2: ## Run Stage 2 with GPT-5.4
	$(ABLATION_GPT54_ENV) uv run semia-audit run --stage 2 --output-root $(ABLATION_GPT54_ROOT) $(AUDIT_RUN_ARGS)

ablation-gpt54-stage3: ## Run Stage 3 on GPT-5.4 output
	uv run semia-audit run --stage 3 --output-root $(ABLATION_GPT54_ROOT) $(AUDIT_RUN_ARGS)

ablation-gpt54-run: ## Run full GPT-5.4 ablation (init + stage2 + stage3)
	make ablation-gpt54-init $(ABLATION_MAKE_ARGS)
	make ablation-gpt54-stage2 $(ABLATION_MAKE_ARGS)
	make ablation-gpt54-stage3 $(ABLATION_MAKE_ARGS)

ablation-gpt54-comparison: ## Evaluate GPT-5.4 ablation against ground truth / Semia
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--gpt54-dir $(ABLATION_GPT54_ROOT)/$(notdir $(STAGES_DIR)) \
		--semia-dir $(or $(SEMIA_DIR),$(STAGES_DIR)) \
		$(if $(GROUND_TRUTH),--ground-truth $(GROUND_TRUTH)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-gpt54-clean: ## Remove GPT-5.4 ablation outputs for selected scope/skill
	$(ABLATION_SCOPE_GUARD)
	uv run semia-audit clean --stage all \
		$(ABLATION_CLEAN_ARGS) \
		--output-root $(ABLATION_GPT54_ROOT)

# ── Ablation-DeepSeekV4: swap LLM to DeepSeek V4 Pro ─────────────────
#
# Configure via env or .env:
#   SEMIA_AUDIT_DEEPSEEKV4_API_KEY=<api-key>
#   SEMIA_AUDIT_DEEPSEEKV4_ENDPOINT=<anthropic-compatible endpoint>

ABLATION_DEEPSEEKV4_ROOT ?= output/ablation_deepseekv4
ABLATION_DEEPSEEKV4_PROVIDER ?= anthropic
ABLATION_DEEPSEEKV4_MODEL ?= deepseek-v4-pro
ABLATION_DEEPSEEKV4_ENV = $(call LLM_ENV,$(ABLATION_DEEPSEEKV4_PROVIDER),$(ABLATION_DEEPSEEKV4_MODEL))

ablation-deepseekv4-init: ## Copy stage1 artifacts into ablation DeepSeekV4 output
	uv run python scripts/ablation/copy_stage1.py $(ABLATION_SCOPE_ARGS) --dst-root $(ABLATION_DEEPSEEKV4_ROOT)

ablation-deepseekv4-stage2: ## Run Stage 2 with DeepSeek V4 Pro
	$(ABLATION_DEEPSEEKV4_ENV) uv run semia-audit run --stage 2 --output-root $(ABLATION_DEEPSEEKV4_ROOT) $(AUDIT_RUN_ARGS)

ablation-deepseekv4-stage3: ## Run Stage 3 on DeepSeekV4 output
	uv run semia-audit run --stage 3 --output-root $(ABLATION_DEEPSEEKV4_ROOT) $(AUDIT_RUN_ARGS)

ablation-deepseekv4-run: ## Run full DeepSeekV4 ablation (init + stage2 + stage3)
	make ablation-deepseekv4-init $(ABLATION_MAKE_ARGS)
	make ablation-deepseekv4-stage2 $(ABLATION_MAKE_ARGS)
	make ablation-deepseekv4-stage3 $(ABLATION_MAKE_ARGS)

ablation-deepseekv4-comparison: ## Evaluate DeepSeekV4 ablation against ground truth / Semia
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--deepseekv4-dir $(ABLATION_DEEPSEEKV4_ROOT)/$(notdir $(STAGES_DIR)) \
		--semia-dir $(or $(SEMIA_DIR),$(STAGES_DIR)) \
		$(if $(GROUND_TRUTH),--ground-truth $(GROUND_TRUTH)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-deepseekv4-clean: ## Remove DeepSeekV4 ablation outputs for selected scope/skill
	$(ABLATION_SCOPE_GUARD)
	uv run semia-audit clean --stage all \
		$(ABLATION_CLEAN_ARGS) \
		--output-root $(ABLATION_DEEPSEEKV4_ROOT)

# ── Ablation-Iteration: detector on first Stage 2 candidate ─────────

ABLATION_ITERATION_ROOT ?= output/ablation_iteration
ABLATION_FULL_SCOPE ?= scope/vt_stratified_sample.scope
ABLATION_FULL_DATASET ?= $(basename $(notdir $(ABLATION_FULL_SCOPE)))
ABLATION_FULL_GROUND_TRUTH_CSV ?= resources/sample_data/$(ABLATION_FULL_DATASET)_labels_adjudicated.csv
ABLATION_FULL_GROUND_TRUTH_COLUMN ?= final_labels
ABLATION_FULL_OUTPUT ?= output/$(ABLATION_FULL_DATASET)_ablation_full_comparison_summary.csv
ABLATION_FULL_MATRIX_OUTPUT ?= output/$(ABLATION_FULL_DATASET)_ablation_full_comparison.csv

ablation-iteration-stage2: ## Copy iteration zero and metadata only
	uv run python scripts/ablation/copy_stage2.py \
		$(ABLATION_SCOPE_ARGS) \
		--src-root output/stages \
		--dst-root $(ABLATION_ITERATION_ROOT)

ablation-iteration-stage3: ## Run Stage 3 only on valid first attempts
	uv run python scripts/ablation/prepare_iteration_detector_input.py \
		$(ABLATION_SCOPE_ARGS) \
		--output-root $(ABLATION_ITERATION_ROOT) \
		--run-stage3 $(VERBOSE_FLAG)

ablation-iteration-run: ## Run full iteration ablation (copy stage2 + stage3)
	make ablation-iteration-stage2 $(ABLATION_MAKE_ARGS)
	make ablation-iteration-stage3 $(ABLATION_MAKE_ARGS)

ablation-iteration-comparison: ## Evaluate iteration ablation against ground truth / Semia
	uv run python -m ablation_study.evaluate \
		$(ABLATION_SCOPE_ARGS) \
		--iteration-dir $(ABLATION_ITERATION_ROOT)/$(notdir $(STAGES_DIR)) \
		--semia-dir $(or $(SEMIA_DIR),$(STAGES_DIR)) \
		$(if $(GROUND_TRUTH),--ground-truth $(GROUND_TRUTH)) \
		$(if $(OUTPUT),--output $(OUTPUT))

ablation-iteration-clean: ## Remove iteration ablation outputs for selected scope/skill
	$(ABLATION_SCOPE_GUARD)
	uv run semia-audit clean --stage all \
		$(ABLATION_CLEAN_ARGS) \
		--output-root $(ABLATION_ITERATION_ROOT)

ablation-full-comparison: ## 7-way skill-level comparison on vt_stratified_sample using final_labels GT
	uv run python -m ablation_study.evaluate \
		--scope $(ABLATION_FULL_SCOPE) \
		--ground-truth-csv $(ABLATION_FULL_GROUND_TRUTH_CSV) \
		--ground-truth-column $(ABLATION_FULL_GROUND_TRUTH_COLUMN) \
		--metric-level skill \
		--pipeline-dir $(ABLATION_PIPELINE_OUTPUT)/$(ABLATION_FULL_DATASET) \
		--iteration-dir $(ABLATION_ITERATION_ROOT)/$(ABLATION_FULL_DATASET) \
		--semia-dir output/stages/$(ABLATION_FULL_DATASET) \
		--gpt53-dir $(ABLATION_GPT53_ROOT)/$(ABLATION_FULL_DATASET) \
		--sonnet-dir $(ABLATION_SONNET_ROOT)/$(ABLATION_FULL_DATASET) \
		--gpt54-dir $(ABLATION_GPT54_ROOT)/$(ABLATION_FULL_DATASET) \
		--deepseekv4-dir $(ABLATION_DEEPSEEKV4_ROOT)/$(ABLATION_FULL_DATASET) \
		--output $(or $(OUTPUT),$(ABLATION_FULL_OUTPUT)) \
		--matrix-output $(ABLATION_FULL_MATRIX_OUTPUT)
