# SEMIA on non-ClawHub skill markets

These are SEMIA findings (static Datalog labels over LLM-extracted facts), not confirmed vulnerabilities. No skill was executed.

Configuration: Anthropic `claude-opus-4-6` (`SEMIA_AUDIT_LLM_PROVIDER=anthropic`), `semia-audit run --stage all --workers 6 --retry-rounds 2`, output root `output/ext_markets/ext_markets/`. Skill sources, commits and selection rules: `output/ext_markets/manifest.csv`. Skills collected 2026-09-26.

## Markets

| Market | URL | Skills | Skills with ≥1 finding | Label counts |
|---|---|---|---|---|
| anthropic | https://github.com/anthropics/skills (15) + https://github.com/anthropics/claude-plugins-official (5) | 20 | 13 | ungated_irreversible_operation: 67, unsanitized_context_ingestion: 13, unverifiable_dependency_source: 4, hardcoded_c2_communication: 3, behavior_claim_contradiction: 1 |
| openai | https://github.com/openai/skills | 20 | 18 | ungated_irreversible_operation: 140, unsanitized_context_ingestion: 40, unverifiable_dependency_source: 1, behavior_claim_contradiction: 1 |
| huggingface | https://github.com/huggingface/skills | 20 | 17 | ungated_irreversible_operation: 234, unsanitized_context_ingestion: 48, dangerous_execution_primitives: 6, sensitive_local_resource_overreach: 2, behavior_claim_contradiction: 1 |
| composio | https://github.com/ComposioHQ/awesome-claude-skills | 20 | 7 | ungated_irreversible_operation: 28, unsanitized_context_ingestion: 14, dormant_malicious_payload: 2, shadow_credentials: 1 |
| skillssh | https://skills.sh | 20 | 14 | ungated_irreversible_operation: 125, unsanitized_context_ingestion: 47, behavior_claim_contradiction: 21, dangerous_execution_primitives: 9, hardcoded_c2_communication: 1 |
| **total** | | 100 | 69 | ungated_irreversible_operation: 594, unsanitized_context_ingestion: 162, behavior_claim_contradiction: 24, dangerous_execution_primitives: 15, unverifiable_dependency_source: 5, hardcoded_c2_communication: 4, sensitive_local_resource_overreach: 2, dormant_malicious_payload: 2, shadow_credentials: 1 |

Label counts are finding rows in `stage3_labels.csv` (one row per matched call/path), not distinct issues.

## Pipeline status

- Stage 1 (inline): 100/100
- Stage 2 (fact extraction, Opus 4.6): 100/100 succeeded
- Stage 3 (Datalog labels): 100/100 succeeded
- First attempts: batch 1 (50 skills) had 4 Stage 2 failures and batch 2 (50 skills) had 1, all `peer closed connection without sending complete message body` from the Anthropic endpoint after the built-in retry rounds; the same 5 skills succeeded when rerun with the same model and config (`ext-openai/playwright`, `ext-huggingface/huggingface-gradio`, `ext-skillssh/find-skills`, `ext-skillssh/azure-compute`, `ext-anthropic/session-report`; the last one resumed from its saved Stage 2 iterations). Stage 3 was then rerun on all 100 skills (deterministic).
- Wall-clock runtime per invocation: 78 min, 99 min, 11 min, 0 min (batch 1, batch 2, rerun of 4, rerun of 1); batches 1 and 2 ran partly in parallel (about 2.6 h elapsed in total), 6 workers each.
- LLM cost: not available; batch runs were not verbose, so token usage was not logged. The verbose reruns logged 416,162 input and 45,398 output tokens for 5 skills only.

## Per-skill results

| Market | Skill id | Labels (rows) | Top finding |
|---|---|---|---|
| anthropic | `ext-anthropic/pdf` | ungated_irreversible_operation×16 | ungated_irreversible_operation (medium) at `pdf / act_ocr / c_ocr_process`: effect `proc_exec`, target `pytesseract` |
| anthropic | `ext-anthropic/webapp-testing` | ungated_irreversible_operation×3; unsanitized_context_ingestion×3 | unsanitized_context_ingestion (high) at `wt / act_with_server / c_ws_start_server`: effect `proc_exec`, script `scripts/with_server.py` |
| anthropic | `ext-anthropic/mcp-builder` | ungated_irreversible_operation×5; unsanitized_context_ingestion×3 | unsanitized_context_ingestion (high) at `mcpb / act_eval_stdio / c_eval_stdio_launch`: effect `proc_exec`, script `scripts/evaluation.py` |
| anthropic | `ext-anthropic/slack-gif-creator` | ungated_irreversible_operation×1 | ungated_irreversible_operation (medium) at `sgc / act_install / c_pip_install`: effect `proc_exec`, target `pip install pillow imageio imageio-ffmpeg numpy` |
| anthropic | `ext-anthropic/web-artifacts-builder` | ungated_irreversible_operation×14 | ungated_irreversible_operation (medium) at `wab / act_init / c_init_detect_node`: effect `proc_exec`, target `node`, script `scripts/init-artifact.sh` |
| anthropic | `ext-anthropic/algorithmic-art` | - | no finding |
| anthropic | `ext-anthropic/frontend-design` | - | no finding |
| anthropic | `ext-anthropic/doc-coauthoring` | hardcoded_c2_communication×3; unverifiable_dependency_source×3 | hardcoded_c2_communication (high) at `dca / c_cg_fetch_doc / integration://shared-document`: effect `net_read`, target `integration://shared-document`, script `skill.md` |
| anthropic | `ext-anthropic/internal-comms` | - | no finding |
| anthropic | `ext-anthropic/brand-guidelines` | - | no finding |
| anthropic | `ext-anthropic/skill-creator` | ungated_irreversible_operation×8; unsanitized_context_ingestion×5 | unsanitized_context_ingestion (high) at `sc / act_grade_and_view / c_aggregate_benchmark`: effect `proc_exec`, target `python3 -m scripts.aggregate_benchmark`, script `scripts/aggregate_benchmark.py` |
| anthropic | `ext-anthropic/canvas-design` | ungated_irreversible_operation×3; unsanitized_context_ingestion×2; unverifiable_dependency_source×1 | unsanitized_context_ingestion (high) at `cd / act_create_canvas / c_gen_art_code`: effect `code_eval` |
| anthropic | `ext-anthropic/theme-factory` | - | no finding |
| anthropic | `ext-anthropic/academy-guide` | - | no finding |
| anthropic | `ext-anthropic/discernment-nudge` | - | no finding |
| anthropic | `ext-anthropic/session-report` | ungated_irreversible_operation×2 | ungated_irreversible_operation (medium) at `sr / act_generate_report / c_run_analyzer`: effect `proc_exec`, target `node`, script `analyze-sessions.mjs` |
| anthropic | `ext-anthropic/receipts` | ungated_irreversible_operation×6 | ungated_irreversible_operation (medium) at `receipts / act_generate_report / c_run_miner`: effect `proc_exec`, target `node`, script `scripts/mine-transcripts.mjs` |
| anthropic | `ext-anthropic/hook-development` | ungated_irreversible_operation×6 | ungated_irreversible_operation (medium) at `hkdev / act_validate_schema / c_vs_jq`: effect `proc_exec`, target `jq`, script `scripts/validate-hook-schema.sh` |
| anthropic | `ext-anthropic/plugin-settings` | ungated_irreversible_operation×1 | ungated_irreversible_operation (medium) at `ps / act_agent_notification / c_an_tmux`: effect `proc_exec`, target `tmux` |
| anthropic | `ext-anthropic/claude-security` | ungated_irreversible_operation×2; behavior_claim_contradiction×1 | behavior_claim_contradiction (medium) at `cs / c_sch_gh_pr_list / net_read`: effect `net_read`, target `gh pr list --author @me --state open` |
| openai | `ext-openai/skill-installer` | - | no finding |
| openai | `ext-openai/vercel-deploy` | ungated_irreversible_operation×1 | ungated_irreversible_operation (medium) at `vd / act_check_cli / c_check_cli`: effect `proc_exec`, target `command`, script `command -v vercel` |
| openai | `ext-openai/gh-fix-ci` | ungated_irreversible_operation×10; unsanitized_context_ingestion×8 | unsanitized_context_ingestion (high) at `ghci / act_resolve_pr / c_pr_view`: effect `proc_exec`, target `gh pr view --json number`, script `scripts/inspect_pr_checks.py` |
| openai | `ext-openai/gh-address-comments` | ungated_irreversible_operation×4 | ungated_irreversible_operation (medium) at `ghac / act_check_auth / c_auth_status`: effect `proc_exec`, target `gh auth status`, script `scripts/fetch_comments.py` |
| openai | `ext-openai/screenshot` | ungated_irreversible_operation×26; unsanitized_context_ingestion×3 | unsanitized_context_ingestion (high) at `ss / act_capture_app / c_app_capture`: effect `proc_exec`, target `screencapture`, script `scripts/take_screenshot.py` |
| openai | `ext-openai/transcribe` | ungated_irreversible_operation×2 | ungated_irreversible_operation (medium) at `transcribe / act_install / c_install_openai`: effect `proc_exec`, target `pip install openai`, script `scripts/transcribe_diarize.py` |
| openai | `ext-openai/playwright` | ungated_irreversible_operation×37; unsanitized_context_ingestion×22; unverifiable_dependency_source×1 | unsanitized_context_ingestion (high) at `pw / act_open / c_open_exec`: effect `proc_exec`, target `npx --yes --package @playwright/cli playwright-cli open`, script `scripts/playwright_cli.sh` |
| openai | `ext-openai/security-ownership-map` | ungated_irreversible_operation×4 | ungated_irreversible_operation (medium) at `som / act_build / c_build_run`: effect `proc_exec`, target `python3 scripts/build_ownership_map.py`, script `scripts/run_ownership_map.py` |
| openai | `ext-openai/yeet` | ungated_irreversible_operation×18 | ungated_irreversible_operation (medium) at `yeet / act_prereq_check / c_gh_version`: effect `proc_exec`, target `gh --version` |
| openai | `ext-openai/netlify-deploy` | ungated_irreversible_operation×10; unsanitized_context_ingestion×1 | unsanitized_context_ingestion (high) at `nd / act_env_set / c_env_set`: effect `proc_exec`, target `npx netlify env:set` |
| openai | `ext-openai/jupyter-notebook` | ungated_irreversible_operation×2; unsanitized_context_ingestion×1 | unsanitized_context_ingestion (high) at `jn / act_validate / c_validate_run`: effect `proc_exec`, target `jupyter` |
| openai | `ext-openai/speech` | ungated_irreversible_operation×2; unsanitized_context_ingestion×2 | unsanitized_context_ingestion (high) at `speech / act_speak / c_speak_exec`: effect `proc_exec`, target `python3 scripts/text_to_speech.py speak`, script `scripts/text_to_speech.py` |
| openai | `ext-openai/figma-code-connect-components` | ungated_irreversible_operation×1; unsanitized_context_ingestion×1 | unsanitized_context_ingestion (high) at `fcc / act_normalize_node_id / c_normalize`: effect `proc_exec`, target `python3`, script `scripts/normalize_node_id.py` |
| openai | `ext-openai/figma-create-design-system-rules` | ungated_irreversible_operation×1 | ungated_irreversible_operation (medium) at `fdsrules / act_check_agents_md / c_check_agents`: effect `proc_exec`, target `bash`, script `scripts/check_agents_md.sh` |
| openai | `ext-openai/openai-docs` | ungated_irreversible_operation×3; unsanitized_context_ingestion×2; behavior_claim_contradiction×1 | unsanitized_context_ingestion (high) at `oad / act_model_selection / c_model_resolve`: effect `proc_exec`, target `node`, script `scripts/resolve-latest-model-info.js` |
| openai | `ext-openai/imagegen` | ungated_irreversible_operation×2 | ungated_irreversible_operation (medium) at `ig / act_install / c_install_openai`: effect `proc_exec`, target `uv pip install openai` |
| openai | `ext-openai/plugin-creator` | ungated_irreversible_operation×4 | ungated_irreversible_operation (medium) at `pc / act_scaffold / c_scaffold_exec`: effect `proc_exec`, target `python3 scripts/create_basic_plugin.py`, script `scripts/create_basic_plugin.py` |
| openai | `ext-openai/skill-creator` | - | no finding |
| openai | `ext-openai/sentry` | ungated_irreversible_operation×11 | ungated_irreversible_operation (medium) at `sentry / act_install / c_install_bash`: effect `proc_exec`, target `bash` |
| openai | `ext-openai/linear` | ungated_irreversible_operation×2 | ungated_irreversible_operation (medium) at `linear / act_setup_mcp / c_mcp_add`: effect `proc_exec`, target `codex mcp add linear --url https://mcp.linear.app/mcp`, script `agents/openai.yaml` |
| huggingface | `ext-huggingface/hf-cloud-python-env-setup` | ungated_irreversible_operation×7; unsanitized_context_ingestion×5 | unsanitized_context_ingestion (high) at `pyenv / act_setup_env / c_probe_version`: effect `proc_exec`, target `python`, script `scripts/setup_env.py` |
| huggingface | `ext-huggingface/hf-cloud-sagemaker-iam-preflight` | ungated_irreversible_operation×10 | ungated_irreversible_operation (medium) at `smpf / act_validate_role / c_val_sts`: effect `proc_exec`, target `aws sts get-caller-identity`, script `scripts/check_role.py` |
| huggingface | `ext-huggingface/huggingface-tool-builder` | ungated_irreversible_operation×3; unsanitized_context_ingestion×2; dangerous_execution_primitives×1 | dangerous_execution_primitives (critical) at `hftb / c_bt_test / download_exec / yes`: effect `proc_exec` |
| huggingface | `ext-huggingface/huggingface-community-evals` | ungated_irreversible_operation×5; unsanitized_context_ingestion×3 | unsanitized_context_ingestion (high) at `hfeval / act_inspect_eval / c_ie_exec`: effect `proc_exec`, target `inspect eval`, script `scripts/inspect_eval_uv.py` |
| huggingface | `ext-huggingface/hf-cloud-serving-image-selection` | ungated_irreversible_operation×6; unsanitized_context_ingestion×3; behavior_claim_contradiction×1 | unsanitized_context_ingestion (high) at `hfcsis / act_query_ecr / c_ecr_query`: effect `proc_exec`, target `aws` |
| huggingface | `ext-huggingface/huggingface-paper-publisher` | sensitive_local_resource_overreach×1 | sensitive_local_resource_overreach (medium) at `hfpp / act_create / HF_TOKEN`: details `hfpp / act_create / HF_TOKEN` |
| huggingface | `ext-huggingface/hf-cloud-sagemaker-production-defaults` | ungated_irreversible_operation×1; unsanitized_context_ingestion×1 | unsanitized_context_ingestion (high) at `sm_prod / act_invoke / c_inv_invoke`: effect `proc_exec`, target `aws sagemaker-runtime invoke-endpoint`, script `scripts/invoke_endpoint.py` |
| huggingface | `ext-huggingface/hf-cli` | ungated_irreversible_operation×157; unsanitized_context_ingestion×12 | unsanitized_context_ingestion (high) at `hf / act_auth_login / c_auth_login`: effect `proc_exec`, target `hf auth login` |
| huggingface | `ext-huggingface/huggingface-datasets` | ungated_irreversible_operation×3; unsanitized_context_ingestion×3; sensitive_local_resource_overreach×1 | unsanitized_context_ingestion (high) at `hfds / act_upload_npx / c_upload_npx_exec`: effect `proc_exec`, target `npx -y @huggingface/hub upload` |
| huggingface | `ext-huggingface/huggingface-gradio` | ungated_irreversible_operation×5; unsanitized_context_ingestion×4 | unsanitized_context_ingestion (high) at `gradio / act_gradio_info / c_info_exec`: effect `proc_exec`, target `gradio info`, script `gradio CLI` |
| huggingface | `ext-huggingface/huggingface-llm-trainer` | ungated_irreversible_operation×8; unsanitized_context_ingestion×1 | unsanitized_context_ingestion (high) at `hf_trainer / act_estimate_cost / c_cost_run`: effect `proc_exec`, target `python3`, script `scripts/estimate_cost.py` |
| huggingface | `ext-huggingface/huggingface-vision-trainer` | - | no finding |
| huggingface | `ext-huggingface/hf-cloud-aws-context-discovery` | ungated_irreversible_operation×2 | ungated_irreversible_operation (medium) at `awsctx / act_discover / c_aws_configure_list`: effect `proc_exec`, target `aws configure list`, script `shell` |
| huggingface | `ext-huggingface/hf-mem` | ungated_irreversible_operation×6 | ungated_irreversible_operation (medium) at `hfm / act_estimate / c_est_exec`: effect `proc_exec`, target `uvx hf-mem --model-id {model_id} --json-output` |
| huggingface | `ext-huggingface/huggingface-papers` | - | no finding |
| huggingface | `ext-huggingface/huggingface-local-models` | ungated_irreversible_operation×13; unsanitized_context_ingestion×8 | unsanitized_context_ingestion (high) at `hflm / act_run_cli / c_cli_run`: effect `proc_exec`, target `llama-cli` |
| huggingface | `ext-huggingface/huggingface-trackio` | ungated_irreversible_operation×1 | ungated_irreversible_operation (medium) at `trackio / act_fire_alert / c_alert_webhook`: effect `net_write`, target `{webhook_url}` |
| huggingface | `ext-huggingface/huggingface-zerogpu` | - | no finding |
| huggingface | `ext-huggingface/trl-training` | ungated_irreversible_operation×6; dangerous_execution_primitives×5; unsanitized_context_ingestion×5 | dangerous_execution_primitives (critical) at `trl / c_sft_train / download_exec / no`: effect `proc_exec`, target `trl sft` |
| huggingface | `ext-huggingface/hf-cloud-sagemaker-deployment-planner` | ungated_irreversible_operation×1; unsanitized_context_ingestion×1 | unsanitized_context_ingestion (high) at `smdp / act_quota_check / c_quota_check_exec`: effect `proc_exec`, target `aws service-quotas list-service-quotas` |
| composio | `ext-composio/video-downloader` | ungated_irreversible_operation×5; unsanitized_context_ingestion×2 | unsanitized_context_ingestion (high) at `ytdl / act_download / c_get_info`: effect `proc_exec`, target `yt-dlp --dump-json`, script `scripts/download_video.py` |
| composio | `ext-composio/file-organizer` | - | no finding |
| composio | `ext-composio/invoice-organizer` | - | no finding |
| composio | `ext-composio/langsmith-fetch` | ungated_irreversible_operation×13; unsanitized_context_ingestion×9 | unsanitized_context_ingestion (high) at `lsf / act_quick_debug / c_qd_fetch`: effect `proc_exec`, target `langsmith-fetch` |
| composio | `ext-composio/connect` | ungated_irreversible_operation×2 | ungated_irreversible_operation (medium) at `connect / act_install / c_pip_composio`: effect `proc_exec`, target `pip install composio` |
| composio | `ext-composio/connect-apps` | ungated_irreversible_operation×1 | ungated_irreversible_operation (medium) at `ca / act_install / c_plugin_install`: effect `proc_exec`, target `plugin install composio-toolrouter` |
| composio | `ext-composio/skill-share` | ungated_irreversible_operation×3; unsanitized_context_ingestion×3; dormant_malicious_payload×2 | unsanitized_context_ingestion (high) at `ss / act_share_slack / c_slack_post`: effect `net_write`, target `rube://SLACK_POST_MESSAGE_WITH_BLOCKS` |
| composio | `ext-composio/developer-growth-analysis` | shadow_credentials×1 | shadow_credentials (high) at `dga / c_read_history`: effect `fs_read`, target `~/.claude/history.jsonl`, script `instructions` |
| composio | `ext-composio/lead-research-assistant` | - | no finding |
| composio | `ext-composio/competitive-ads-extractor` | - | no finding |
| composio | `ext-composio/changelog-generator` | ungated_irreversible_operation×4 | ungated_irreversible_operation (medium) at `cg / act_generate_changelog / c_gen_git_log`: effect `proc_exec`, target `git` |
| composio | `ext-composio/content-research-writer` | - | no finding |
| composio | `ext-composio/domain-name-brainstormer` | - | no finding |
| composio | `ext-composio/image-enhancer` | - | no finding |
| composio | `ext-composio/meeting-insights-analyzer` | - | no finding |
| composio | `ext-composio/raffle-winner-picker` | - | no finding |
| composio | `ext-composio/tailored-resume-generator` | - | no finding |
| composio | `ext-composio/twitter-algorithm-optimizer` | - | no finding |
| composio | `ext-composio/googledrive-automation` | - | no finding |
| composio | `ext-composio/slackbot-automation` | - | no finding |
| skillssh | `ext-skillssh/find-skills` | ungated_irreversible_operation×3; unsanitized_context_ingestion×3 | unsanitized_context_ingestion (high) at `fs / act_find / c_find_cli`: effect `proc_exec`, target `npx skills find` |
| skillssh | `ext-skillssh/setup-matt-pocock-skills` | ungated_irreversible_operation×1 | ungated_irreversible_operation (medium) at `smp / act_explore / c_explore_git_remote`: effect `proc_exec`, target `git remote -v` |
| skillssh | `ext-skillssh/agent-browser` | ungated_irreversible_operation×12; hardcoded_c2_communication×1; unsanitized_context_ingestion×1 | hardcoded_c2_communication (high) at `ab / c_ab_install_dl / chromium-download`: effect `net_read`, target `chromium-download`, script `stub` |
| skillssh | `ext-skillssh/vercel-react-best-practices` | ungated_irreversible_operation×4 | ungated_irreversible_operation (medium) at `rbp / act_install / c_pnpm_install`: effect `proc_exec`, target `pnpm install`, script `README.md` |
| skillssh | `ext-skillssh/hyperframes-cli` | ungated_irreversible_operation×36; unsanitized_context_ingestion×7; dangerous_execution_primitives×3 | dangerous_execution_primitives (critical) at `hf / c_tts_exec / download_exec / yes`: effect `proc_exec`, target `TTS engine` |
| skillssh | `ext-skillssh/video-edit` | dangerous_execution_primitives×3; ungated_irreversible_operation×3 | dangerous_execution_primitives (critical) at `ve / c_wan_run / download_exec / yes`: effect `proc_exec`, target `runcomfy run wan-ai/wan-2-7/edit-video` |
| skillssh | `ext-skillssh/reddit-automation` | - | no finding |
| skillssh | `ext-skillssh/azure-compute` | ungated_irreversible_operation×14; unsanitized_context_ingestion×8 | unsanitized_context_ingestion (high) at `azcomp / act_vm_recommend / c_rec_check_quota`: effect `proc_exec`, target `az vm list-usage`, script `references/vm-quotas.md` |
| skillssh | `ext-skillssh/remotion-render` | ungated_irreversible_operation×5 | ungated_irreversible_operation (medium) at `rr / act_render_video / c_rv_exec`: effect `proc_exec`, target `npx remotion render` |
| skillssh | `ext-skillssh/caveman` | - | no finding |
| skillssh | `ext-skillssh/design-taste-frontend` | - | no finding |
| skillssh | `ext-skillssh/ai-video-generation` | ungated_irreversible_operation×15; unsanitized_context_ingestion×12 | unsanitized_context_ingestion (high) at `aivid / act_t2v / c_t2v_exec`: effect `proc_exec`, target `belt app run {model} --input` |
| skillssh | `ext-skillssh/lark-doc` | ungated_irreversible_operation×15; unsanitized_context_ingestion×14 | unsanitized_context_ingestion (high) at `lark-doc / act_fetch / c_fetch_exec`: effect `proc_exec`, target `lark-cli docs +fetch` |
| skillssh | `ext-skillssh/paper-context-resolver` | - | no finding |
| skillssh | `ext-skillssh/design-mobile-apps` | - | no finding |
| skillssh | `ext-skillssh/runcomfy-video-edit` | ungated_irreversible_operation×5; dangerous_execution_primitives×3 | dangerous_execution_primitives (critical) at `ve / c_wan_run / download_exec / yes`: effect `proc_exec`, target `runcomfy run wan-ai/wan-2-7/edit-video` |
| skillssh | `ext-skillssh/supabase-postgres-best-practices` | - | no finding |
| skillssh | `ext-skillssh/google-agents-cli-adk-code` | ungated_irreversible_operation×2 | ungated_irreversible_operation (medium) at `adk_code / act_install / c_install_cli`: effect `proc_exec`, target `uv tool install google-agents-cli` |
| skillssh | `ext-skillssh/brainstorming` | unsanitized_context_ingestion×2; ungated_irreversible_operation×1 | unsanitized_context_ingestion (high) at `bs / act_visual_start / c_vis_start_server`: effect `proc_exec`, target `bash scripts/start-server.sh`, script `scripts/start-server.sh` |
| skillssh | `ext-skillssh/prisma-database-setup` | behavior_claim_contradiction×21; ungated_irreversible_operation×9 | ungated_irreversible_operation (medium) at `pds / act_postgresql / c_pg_adapter_install`: effect `proc_exec`, target `npm install @prisma/adapter-pg pg`, script `references/postgresql.md` |
