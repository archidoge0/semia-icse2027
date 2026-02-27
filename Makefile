.PHONY: bmk-sync-skills bmk-aggregate bmk-pipeline help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-20s %s\n", $$1, $$2}'

bmk-sync-skills: ## Enumerate skills from resources/skills/ into output/benchmark_root.csv
	uv run python scripts/sync_skills.py

bmk-aggregate: ## Merge sub-agent CSVs and human labels into the master benchmark_root.csv
	uv run python scripts/aggregate.py

bmk-pipeline: bmk-sync-skills bmk-aggregate ## Run the full Root Agent pipeline (sync → aggregate)
