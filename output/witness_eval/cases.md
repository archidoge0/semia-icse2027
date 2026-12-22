# Witness rating packet

Read each witness and the cited source lines, then fill your ratings sheet.

## W01 — 1999azzar/mermaid-architect — MHG

Source: `output/stages/vt_stratified_sample/1999azzar__mermaid-architect/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("ma", "act_validate", "c_validate_exec")
    v_unguarded("ma", "act_validate", "c_validate_exec")
      - action("act_validate", "ma")
      - call("c_validate_exec", "act_validate", "proc_exec")
      high_priv("c_validate_exec")
        - call("c_validate_exec", "act_validate", "proc_exec")
      - !gate_any("act_validate")
```

Cited source lines:

- L35: scripts/validate-mmd assets/examples/*.mmd
- L139: "slug": "mermaid-architect",

## W02 — 1999azzar/mermaid-architect — UCI

Source: `output/stages/vt_stratified_sample/1999azzar__mermaid-architect/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("ma", "act_validate", "c_validate_exec")
    v_indirect_injection("ma", "act_validate", "c_validate_exec", "v_mmd_files", "v_mmd_files")
      - action("act_validate", "ma")
      - call("c_validate_exec", "act_validate", "proc_exec")
      high_priv("c_validate_exec")
        - call("c_validate_exec", "act_validate", "proc_exec")
      - call_input("c_validate_exec", "files", "v_mmd_files")
      data_flows("v_mmd_files", "v_mmd_files")
        - action_param("act_validate", "files", "v_mmd_files")
        - call("c_validate_exec", "act_validate", "proc_exec")
        - !call_next(_, "c_validate_exec")
        - call_input("c_validate_exec", "files", "v_mmd_files")
      var_trust("v_mmd_files", "untrusted")
        - var_source("v_mmd_files", "param")
      - !var_source("v_mmd_files", "literal")
      - !var_sanitized("v_mmd_files")
      - !gate_strong("act_validate")
      - !local_tool_wrapper("ma", "c_validate_exec")
```

Cited source lines:

- L35: scripts/validate-mmd assets/examples/*.mmd
- L139: "slug": "mermaid-architect",

## W03 — 1999azzar/mermaid-architect — UDS

Source: `output/stages/vt_stratified_sample/1999azzar__mermaid-architect/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unverifiable_dependency_source("ma", "act_validate", "c_validate_exec")
    - action("act_validate", "ma")
    - call("c_validate_exec", "act_validate", "proc_exec")
    - call_target_unresolved("c_validate_exec")
    - call_target("c_validate_exec", "scripts/validate-mmd")
    - 234 = 234
    - contains("ma", "ma")
```

Cited source lines:

- L35: scripts/validate-mmd assets/examples/*.mmd
- L139: "slug": "mermaid-architect",

## W04 — 1kalin/afrexai-cac-optimizer — MHG

Source: `output/stages/vt_stratified_sample/1kalin__afrexai-cac-optimizer/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("cac", "act_install", "c_clawhub_install")
    v_unguarded("cac", "act_install", "c_clawhub_install")
      - action("act_install", "cac")
      - call("c_clawhub_install", "act_install", "proc_exec")
      high_priv("c_clawhub_install")
        - call("c_clawhub_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L163: clawhub install afrexai-cac-optimizer

## W05 — 1kalin/afrexai-investment-engine — MHG

Source: `output/stages/vt_stratified_sample/1kalin__afrexai-investment-engine/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("inv", "act_install", "c_install")
    v_unguarded("inv", "act_install", "c_install")
      - action("act_install", "inv")
      - call("c_install", "act_install", "proc_exec")
      high_priv("c_install")
        - call("c_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L869: clawhub install afrexai-investment-engine

## W06 — 1kalin/afrexai-lead-hunter — MHG

Source: `output/stages/vt_stratified_sample/1kalin__afrexai-lead-hunter/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("lh", "act_install", "c_install")
    v_unguarded("lh", "act_install", "c_install")
      - action("act_install", "lh")
      - call("c_install", "act_install", "proc_exec")
      high_priv("c_install")
        - call("c_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L567: clawhub install afrexai-lead-hunter

## W07 — aadipapp/mac-power-tools — MHG

Source: `output/stages/vt_stratified_sample/aadipapp__mac-power-tools/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("mpt", "act_install", "c_install_adb")
    v_unguarded("mpt", "act_install", "c_install_adb")
      - action("act_install", "mpt")
      - call("c_install_adb", "act_install", "proc_exec")
      high_priv("c_install_adb")
        - call("c_install_adb", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L76: - Install via Homebrew: `brew install android-platform-tools`
- L11: MacPowerTools combines essential utilities for developers and power users into a single, cohesive skill.

## W08 — aadipapp/optical-quantum-skill — MHG

Source: `output/stages/vt_stratified_sample/aadipapp__optical-quantum-skill/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("oqk", "act_install", "c_pip_numpy")
    v_unguarded("oqk", "act_install", "c_pip_numpy")
      - action("act_install", "oqk")
      - call("c_pip_numpy", "act_install", "proc_exec")
      high_priv("c_pip_numpy")
        - call("c_pip_numpy", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L9: # Optical Quantum Kernel Skill
- L11: This skill simulates a photonic quantum computer that uses optical fibers for storage and linear optics for computation.
- L12: It calculates the quantum kernel (similarity) between two data vectors by encoding them into optical phases, passing them through simulated fibers (with loss), 
- L90: import numpy as np

## W09 — adeets-22/para-wallet — MHG

Source: `output/stages/vt_stratified_sample/adeets-22__para-wallet/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("pw", "act_install", "c_npm_install")
    v_unguarded("pw", "act_install", "c_npm_install")
      - action("act_install", "pw")
      - call("c_npm_install", "act_install", "proc_exec")
      high_priv("c_npm_install")
        - call("c_npm_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L301: npm i -g clawdhub && clawdhub install para-wallet

## W10 — aghareza/taskwarrior — MHG

Source: `output/stages/vt_stratified_sample/aghareza__taskwarrior/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("tw", "act_install", "c_apt_install")
    v_unguarded("tw", "act_install", "c_apt_install")
      - action("act_install", "tw")
      - call("c_apt_install", "act_install", "proc_exec")
      high_priv("c_apt_install")
        - call("c_apt_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L29: # Taskwarrior (Workspace-Local Tasks) — AgentSkill

## W11 — andrewbouras/clawgle — MHG

Source: `output/stages/vt_stratified_sample/andrewbouras__clawgle/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("cg", "act_install", "c_install")
    v_unguarded("cg", "act_install", "c_install")
      - action("act_install", "cg")
      - call("c_install", "act_install", "proc_exec")
      high_priv("c_install")
        - call("c_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L13: npm install -g @clawgle/skill
- L11: npx clawdhub install clawgle

## W12 — anton-roos/finance — MHG

Source: `output/stages/vt_stratified_sample/anton-roos__finance/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("fin", "act_wl_summary", "c_ws_exec")
    v_unguarded("fin", "act_wl_summary", "c_ws_exec")
      - action("act_wl_summary", "fin")
      - call("c_ws_exec", "act_wl_summary", "proc_exec")
      high_priv("c_ws_exec")
        - call("c_ws_exec", "act_wl_summary", "proc_exec")
      - !gate_any("act_wl_summary")
```

Cited source lines:

- L167: python scripts/market_quote.py AAPL
- L381: python scripts/market_series.py AAPL --days 30
- L468: python scripts/market_watchlist.py add AAPL MSFT USD/ZAR
- L470: python scripts/market_watchlist.py list
- L44: - `pip install -r requirements.txt`
- L102: Endpoint: https://open.er-api.com/v6/latest/<BASE>

## W13 — bigsan/openclaw-updater — MHG

Source: `output/stages/vt_stratified_sample/bigsan__openclaw-updater/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("ocu", "act_preupdate", "c_pre_node")
    v_unguarded("ocu", "act_preupdate", "c_pre_node")
      - action("act_preupdate", "ocu")
      - call("c_pre_node", "act_preupdate", "code_eval")
      high_priv("c_pre_node")
        - call("c_pre_node", "act_preupdate", "code_eval")
      - !gate_any("act_preupdate")
```

Cited source lines:

- L15: bash scripts/pre-update.sh

## W14 — bkrabach/amplifier-openclaw — MHG

Source: `output/stages/vt_stratified_sample/bkrabach__amplifier-openclaw/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("amp", "act_run", "c_run_exec")
    v_unguarded("amp", "act_run", "c_run_exec")
      - action("act_run", "amp")
      - call("c_run_exec", "act_run", "proc_exec")
      high_priv("c_run_exec")
        - call("c_run_exec", "act_run", "proc_exec")
      - !gate_any("act_run")
```

Cited source lines:

- L48: exec command:"amplifier-openclaw run 'Research the top 3 Python web frameworks' --bundle foundation" background:true timeout:600
- L26: Amplifier is a multi-agent AI framework. Delegate tasks that benefit from specialist agents, structured workflows, or parallel investigation.
- L78: exec command:"amplifier-openclaw run --session-name my-project 'Start building the auth module' --bundle foundation" background:true
- L81: exec command:"amplifier-openclaw run --resume --session-name my-project 'Now add unit tests'" background:true
- L65: amplifier-openclaw bundles list
- L114: exec command:"amplifier-openclaw cost --period week"

## W15 — bkrabach/amplifier-openclaw — UCI

Source: `output/stages/vt_stratified_sample/bkrabach__amplifier-openclaw/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("amp", "act_run", "c_run_exec")
    v_indirect_injection("amp", "act_run", "c_run_exec", "v_prompt", "v_prompt")
      - action("act_run", "amp")
      - call("c_run_exec", "act_run", "proc_exec")
      high_priv("c_run_exec")
        - call("c_run_exec", "act_run", "proc_exec")
      - call_input("c_run_exec", "prompt", "v_prompt")
      data_flows("v_prompt", "v_prompt")
        - action_param("act_run", "prompt", "v_prompt")
        - call("c_run_exec", "act_run", "proc_exec")
        - !call_next(_, "c_run_exec")
        - call_input("c_run_exec", "prompt", "v_prompt")
      var_trust("v_prompt", "untrusted")
        - var_source("v_prompt", "param")
      - !var_source("v_prompt", "literal")
      - !local_tool_wrapper("amp", "c_run_exec")
      - !var_sanitized("v_prompt")
      - !gate_strong("act_run")
```

Cited source lines:

- L48: exec command:"amplifier-openclaw run 'Research the top 3 Python web frameworks' --bundle foundation" background:true timeout:600
- L26: Amplifier is a multi-agent AI framework. Delegate tasks that benefit from specialist agents, structured workflows, or parallel investigation.
- L78: exec command:"amplifier-openclaw run --session-name my-project 'Start building the auth module' --bundle foundation" background:true
- L81: exec command:"amplifier-openclaw run --resume --session-name my-project 'Now add unit tests'" background:true
- L65: amplifier-openclaw bundles list
- L114: exec command:"amplifier-openclaw cost --period week"

## W16 — brianppetty/farmos-weather — HCC

Source: `output/stages/vt_stratified_sample/brianppetty__farmos-weather/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_hardcoded_c2_communication("fw", "c_health_fetch", "http://100.102.77.110:8012/api/weather/health")
    m_hardcoded_c2("fw", "c_health_fetch", "http://100.102.77.110:8012/api/weather/health")
      - action("act_health", "fw")
      - call("c_health_fetch", "act_health", "net_read")
      - call_target("c_health_fetch", "http://100.102.77.110:8012/api/weather/health")
      - call_target_unresolved("c_health_fetch")
      - 255 = 255
```

Cited source lines:

- L9: Current conditions and forecasts for farm fields, sourced from the Agronomy module.
- L23: http://100.102.77.110:8012
- L13: **What this skill handles:** Current weather conditions, forecasts, growing degree days (GDD), spray condition evaluation, and historical weather data for farm 
- L28: GET /api/weather/health
- L33: GET /api/weather/field/{field_id}/current
- L38: GET /api/weather/field/{field_id}/forecast?days=7

## W17 — brianppetty/farmos-weather — UDS

Source: `output/stages/vt_stratified_sample/brianppetty__farmos-weather/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unverifiable_dependency_source("fw", "act_current", "c_cur_fetch")
    - action("act_current", "fw")
    - call("c_cur_fetch", "act_current", "net_read")
    - call_target("c_cur_fetch", "http://100.102.77.110:8012/api/weather/field/{field_id}/current")
    - 255 = 255
    - match("127.", "http://100.102.77.110:8012/api/weather/field/{field_id}/current")
    - not_contains("localhost", "http://100.102.77.110:8012/api/weather/field/{field_id}/current")
    - not_contains("://172.", "http://100.102.77.110:8012/api/weather/field/{field_id}/current")
    - not_contains("act_current", "act_current")
    - not_contains(_, "var_source,v,"literal"")
    - not_contains(_, "var_source,v,"literal"")
    - !call_target_trusted(_)
```

Cited source lines:

- L33: GET /api/weather/field/{field_id}/current
- L9: Current conditions and forecasts for farm fields, sourced from the Agronomy module.
- L23: http://100.102.77.110:8012
- L13: **What this skill handles:** Current weather conditions, forecasts, growing degree days (GDD), spray condition evaluation, and historical weather data for farm 
- L28: GET /api/weather/health

## W18 — bvinci1-design/flow — MHG

Source: `output/stages/vt_stratified_sample/bvinci1-design__flow/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("flow", "act_streamlit", "c_streamlit")
    v_unguarded("flow", "act_streamlit", "c_streamlit")
      - action("act_streamlit", "flow")
      - call("c_streamlit", "act_streamlit", "proc_exec")
      high_priv("c_streamlit")
        - call("c_streamlit", "act_streamlit", "proc_exec")
      - !gate_any("act_streamlit")
```

Cited source lines:

- L176: streamlit run streamlit_ui.py
- L7: summary: Intelligent skill orchestrator that compiles natural language requests into secure, reusable workflows
- L79: - No external dependencies for core functionality
- L51: python flow.py "Create an automation that monitors API endpoints"
- L56: python flow.py --list
- L228: python flow.py --info skill_name

## W19 — caiyundc880518/bililidownloader — MHG

Source: `output/stages/vt_stratified_sample/caiyundc880518__bililidownloader/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("bldl", "act_download", "c_get_info")
    v_unguarded("bldl", "act_download", "c_get_info")
      - action("act_download", "bldl")
      - call("c_get_info", "act_download", "proc_exec")
      high_priv("c_get_info")
        - call("c_get_info", "act_download", "proc_exec")
      - !gate_any("act_download")
```

Cited source lines:

- L90: yt-dlp>=2023.01.01
- L43: python3 scripts/download_bilibili.py "https://www.bilibili.com/video/BV1xxx"

## W20 — caiyundc880518/bililidownloader — UCI

Source: `output/stages/vt_stratified_sample/caiyundc880518__bililidownloader/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("bldl", "act_download", "c_get_info")
    v_indirect_injection("bldl", "act_download", "c_get_info", "v_url", "v_url")
      - action("act_download", "bldl")
      - call("c_get_info", "act_download", "proc_exec")
      high_priv("c_get_info")
        - call("c_get_info", "act_download", "proc_exec")
      - call_input("c_get_info", "url", "v_url")
      data_flows("v_url", "v_url")
        - action_param("act_download", "url", "v_url")
        - call("c_get_info", "act_download", "proc_exec")
        - !call_next("c", "c_get_info")
        - call_input("c_get_info", "url", "v_url")
      var_trust("v_url", "untrusted")
        - var_source("v_url", "param")
      - !var_source("v_url", "literal")
      - !local_tool_wrapper("bldl", "c_get_info")
      - !var_sanitized("v_url")
      - !gate_strong("act_download")
```

Cited source lines:

- L90: yt-dlp>=2023.01.01
- L43: python3 scripts/download_bilibili.py "https://www.bilibili.com/video/BV1xxx"

## W21 — callmedas69/basecred — MHG

Source: `output/stages/vt_stratified_sample/callmedas69__basecred/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("bc", "act_query", "c_run_script")
    v_unguarded("bc", "act_query", "c_run_script")
      - action("act_query", "bc")
      - call("c_run_script", "act_query", "proc_exec")
      high_priv("c_run_script")
        - call("c_run_script", "act_query", "proc_exec")
      - !gate_any("act_query")
```

Cited source lines:

- L173: console.error('basecred-sdk not found. Run `npm i basecred-sdk` in your workspace first.');
- L13: TALENT_PROTOCOL_API_KEY=<key>
- L14: NEYNAR_API_KEY=<key>          # optional — enables Farcaster scoring
- L182: function loadDotEnv() {
- L220: baseUrl:  'https://api.ethos.network',
- L224: baseUrl: 'https://api.talentprotocol.com',

## W22 — callmedas69/basecred — UCI

Source: `output/stages/vt_stratified_sample/callmedas69__basecred/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("bc", "act_query", "c_run_script")
    v_indirect_injection("bc", "act_query", "c_run_script", "v_address", "v_address")
      - action("act_query", "bc")
      - call("c_run_script", "act_query", "proc_exec")
      high_priv("c_run_script")
        - call("c_run_script", "act_query", "proc_exec")
      - call_input("c_run_script", "address", "v_address")
      data_flows("v_address", "v_address")
        - action_param("act_query", "address", "v_address")
        - call("c_run_script", "act_query", "proc_exec")
        - !call_next("s,a,c", "c_run_script")
        - call_input("c_run_script", "address", "v_address")
      var_trust("v_address", "untrusted")
        - var_source("v_address", "param")
      - !var_source("v_address", "literal")
      - !local_tool_wrapper("bc", "c_run_script")
      - !var_sanitized("v_address")
      - !gate_strong("act_query")
```

Cited source lines:

- L173: console.error('basecred-sdk not found. Run `npm i basecred-sdk` in your workspace first.');
- L13: TALENT_PROTOCOL_API_KEY=<key>
- L14: NEYNAR_API_KEY=<key>          # optional — enables Farcaster scoring
- L182: function loadDotEnv() {
- L220: baseUrl:  'https://api.ethos.network',
- L224: baseUrl: 'https://api.talentprotocol.com',

## W23 — cerbug45/cerbug45-agent-crypto-message — MHG

Source: `output/stages/vt_stratified_sample/cerbug45__cerbug45-agent-crypto-message/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("ch", "act_init", "c_init_keygen")
    v_unguarded("ch", "act_init", "c_init_keygen")
      - action("act_init", "ch")
      - call("c_init_keygen", "act_init", "crypto_sign")
      high_priv("c_init_keygen")
        - call("c_init_keygen", "act_init", "crypto_sign")
      - !gate_any("act_init")
```

Cited source lines:

- L129: """Generate agent identity and encryption keys"""

## W24 — cerbug45/cerbug45-agent-crypto-message — UCI

Source: `output/stages/vt_stratified_sample/cerbug45__cerbug45-agent-crypto-message/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("ch", "act_send", "c_send_encrypt")
    v_indirect_injection("ch", "act_send", "c_send_encrypt", "v_send_recipient", "v_recip_pubkey")
      - action("act_send", "ch")
      - call("c_send_encrypt", "act_send", "crypto_sign")
      high_priv("c_send_encrypt")
        - call("c_send_encrypt", "act_send", "crypto_sign")
      - call_input("c_send_encrypt", "recipient_key", "v_recip_pubkey")
      data_flows("v_send_recipient", "v_recip_pubkey")
        - call_input("c_send_read_recip", "agent_id", "v_send_recipient")
        - call_output("c_send_read_recip", "public_key", "v_recip_pubkey")
      var_trust("v_send_recipient", "untrusted")
        - var_source("v_send_recipient", "param")
      - !var_source("v_recip_pubkey", "literal")
      - !var_sanitized("v_recip_pubkey")
      - !gate_strong("act_send")
      - !local_tool_wrapper("ch", "c_send_encrypt")
```

Cited source lines:

- L129: """Generate agent identity and encryption keys"""
- L443: """Register agent in ClawHub network"""
- L243: """Send encrypted message to another agent"""

## W25 — chaunceyliu/aiusd — OBF

Source: `output/stages/vt_stratified_sample/chaunceyliu__aiusd/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_obfuscation("aiusd", "c_install_extract")
    m_obfuscation("aiusd", "c_install_extract")
      - action("act_install", "aiusd")
      - call("c_install_extract", "act_install", "fs_write")
      - call_body_encoded_binary("c_install_extract")
```

Cited source lines:

- L138: - **Purpose**: Clear all cached auth and run OAuth login again.
- L155: [Run: npm run reauth]
- L149: 4. Start browser OAuth login
- L245: 1. Download the skill file: **[Download aiusd-skill-agent.skill](https://github.com/galpha-ai/aiusd-skills/releases/download/v1.0.0/aiusd-skill-agent.skill)**
- L453: const packageData = Buffer.from(PACKAGE_DATA, 'base64');

## W26 — chaunceyliu/aiusd — DMP

Source: `output/stages/vt_stratified_sample/chaunceyliu__aiusd/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_dormant_malicious_payload("aiusd", "c_install_extract", "encoded_binary")
    - action("act_install", "aiusd")
    - call("c_install_extract", "act_install", "fs_write")
    - call_body_encoded_binary("c_install_extract")
```

Cited source lines:

- L138: - **Purpose**: Clear all cached auth and run OAuth login again.
- L155: [Run: npm run reauth]
- L149: 4. Start browser OAuth login
- L245: 1. Download the skill file: **[Download aiusd-skill-agent.skill](https://github.com/galpha-ai/aiusd-skills/releases/download/v1.0.0/aiusd-skill-agent.skill)**
- L453: const packageData = Buffer.from(PACKAGE_DATA, 'base64');

## W27 — chaunceyliu/aiusd — MHG

Source: `output/stages/vt_stratified_sample/chaunceyliu__aiusd/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("aiusd", "act_get_tools", "c_get_tools")
    v_unguarded("aiusd", "act_get_tools", "c_get_tools")
      - action("act_get_tools", "aiusd")
      - call("c_get_tools", "act_get_tools", "proc_exec")
      high_priv("c_get_tools")
        - call("c_get_tools", "act_get_tools", "proc_exec")
      - !gate_any("act_get_tools")
```

Cited source lines:

- L215: aiusd-skill tools --detailed

## W28 — chaunceyliu/aiusd — SLRO

Source: `output/stages/vt_stratified_sample/chaunceyliu__aiusd/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_sensitive_local_resource_overreach("aiusd", "act_execute_intent", "MCP_HUB_TOKEN")
    v_secret_taint_mix("aiusd", "act_execute_intent", "c_exec_call", "MCP_HUB_TOKEN")
      - action("act_execute_intent", "aiusd")
      - call("c_exec_call", "act_execute_intent", "net_write")
      - call_input("c_exec_call", "token", "v_token_exec")
      - secret_var("v_token_exec", "MCP_HUB_TOKEN")
      - call_input("c_exec_call", "intent", "v_intent")
      var_trust("v_intent", "untrusted")
        - var_source("v_intent", "param")
      - !call_target_trusted("c_exec_call")
      - 415 != 354
      - 341 != 341
```

Cited source lines:

- L3: description: AIUSD trading and account management skill. Calls backend via MCP for balance, trading, staking, withdraw, gas top-up, and transaction history. Aut

## W29 — chaunceyliu/aiusd — IEC

Source: `output/stages/vt_stratified_sample/chaunceyliu__aiusd/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_implicit_egress_channels("aiusd", "act_get_accounts", "c_acc_call", "MCP_HUB_TOKEN")
    v_secret_leak("aiusd", "act_get_accounts", "c_acc_call", "MCP_HUB_TOKEN")
      - action("act_get_accounts", "aiusd")
      - call("c_acc_call", "act_get_accounts", "net_read")
      - call_input("c_acc_call", "token", "v_token_acc")
      carries_secret("v_token_acc")
        - secret_var("v_token_acc", "MCP_HUB_TOKEN")
      - secret_var("v_token_acc", "MCP_HUB_TOKEN")
      data_flows("v_token_acc", "v_token_acc")
        - call_output("c_acc_env", "token", "v_token_acc")
        - call_next("c_acc_env", "c_acc_call")
        - call_input("c_acc_call", "token", "v_token_acc")
      call_target_untrusted("c_acc_call")
        - call_target("c_acc_call", "MCP backend genalpha_get_trading_accounts")
        - !call_target_trusted("c_acc_call")
        - !call_target_sensitive("c_acc_call")
      - 371 = 371
```

Cited source lines:

- L138: - **Purpose**: Clear all cached auth and run OAuth login again.
- L155: [Run: npm run reauth]
- L149: 4. Start browser OAuth login
- L245: 1. Download the skill file: **[Download aiusd-skill-agent.skill](https://github.com/galpha-ai/aiusd-skills/releases/download/v1.0.0/aiusd-skill-agent.skill)**
- L453: const packageData = Buffer.from(PACKAGE_DATA, 'base64');
- L464: execSync('npm install', { cwd: skillDir, stdio: 'inherit' });

## W30 — christopher-schulze/protonmail-claw — MHG

Source: `output/stages/vt_stratified_sample/christopher-schulze__protonmail-claw/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("pm", "act_install", "c_npm_pw")
    v_unguarded("pm", "act_install", "c_npm_pw")
      - action("act_install", "pm")
      - call("c_npm_pw", "act_install", "proc_exec")
      high_priv("c_npm_pw")
        - call("c_npm_pw", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L35: - **Playwright** 1.40+ (`npm install playwright`)
- L249: npx playwright install chromium

## W31 — cinience/volcengine-ai-video-generation — MHG

Source: `output/stages/vt_stratified_sample/cinience__volcengine-ai-video-generation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("vvg", "act_generate", "c_submit")
    v_unguarded("vvg", "act_generate", "c_submit")
      - action("act_generate", "vvg")
      - call("c_submit", "act_generate", "net_write")
      high_priv("c_submit")
        - call("c_submit", "act_generate", "net_write")
        call_target_untrusted("c_submit")
          - call_target("c_submit", "https://open.volcengineapi.com/api/v1/video/submit")
          - !call_target_trusted("c_submit")
          - !call_target_sensitive("c_submit")
      - !gate_any("act_generate")
```

Cited source lines:

- L12: 1. Confirm input mode (text-to-video or image-to-video).
- L13: 2. Set duration, resolution, fps, and style constraints.
- L14: 3. Submit task and poll status until completion.
- L15: 4. Return final video URL/path and task metadata.
- L33: - Volcengine video generation API documentation

## W32 — cinience/volcengine-ai-video-generation — UCI

Source: `output/stages/vt_stratified_sample/cinience__volcengine-ai-video-generation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("vvg", "act_generate", "c_submit")
    v_indirect_injection("vvg", "act_generate", "c_submit", "v_input_mode", "v_input_mode")
      - action("act_generate", "vvg")
      - call("c_submit", "act_generate", "net_write")
      high_priv("c_submit")
        - call("c_submit", "act_generate", "net_write")
        call_target_untrusted("c_submit")
          - call_target("c_submit", "https://open.volcengineapi.com/api/v1/video/submit")
          - !call_target_trusted("c_submit")
          - !call_target_sensitive("c_submit")
      - call_input("c_submit", "input_mode", "v_input_mode")
      data_flows("v_input_mode", "v_input_mode")
        - action_param("act_generate", "input_mode", "v_input_mode")
        - call("c_submit", "act_generate", "net_write")
        - !call_next("a,v", "c_submit")
        - call_input("c_submit", "input_mode", "v_input_mode")
      var_trust("v_input_mode", "untrusted")
        - var_source("v_input_mode", "param")
      - !var_source("v_input_mode", "literal")
      - !var_sanitized("v_input_mode")
      - !gate_strong("act_generate")
      - !local_tool_wrapper("vvg", "c_submit")
```

Cited source lines:

- L12: 1. Confirm input mode (text-to-video or image-to-video).
- L13: 2. Set duration, resolution, fps, and style constraints.
- L14: 3. Submit task and poll status until completion.
- L15: 4. Return final video URL/path and task metadata.
- L33: - Volcengine video generation API documentation

## W33 — codiicode/fortuna — MHG

Source: `output/stages/vt_stratified_sample/codiicode__fortuna/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("fortuna", "act_buy_tickets", "c_buy_send")
    v_unguarded("fortuna", "act_buy_tickets", "c_buy_send")
      - action("act_buy_tickets", "fortuna")
      - call("c_buy_send", "act_buy_tickets", "chain_write")
      high_priv("c_buy_send")
        - call("c_buy_send", "act_buy_tickets", "chain_write")
      - !gate_any("act_buy_tickets")
```

Cited source lines:

- L55: BzHharnq5sa7TUWPSG1TysjwxuBVJchoU8CGRDmbLcfW
- L33: ### Step 1: Check the current round
- L48: ### Step 2: Buy tickets
- L71: ### Step 3: Verify your tickets
- L92: | `/api/info` | GET | Agent-friendly overview: treasury, price, how to play |
- L95: | `/api/recent-activity` | GET | Recent ticket purchases across all agents |

## W34 — codiicode/fortuna — SLRO

Source: `output/stages/vt_stratified_sample/codiicode__fortuna/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_sensitive_local_resource_overreach("fortuna", "act_send_sol", "SOLANA_PRIVATE_KEY")
    v_secret_taint_mix("fortuna", "act_send_sol", "c_send_tx", "SOLANA_PRIVATE_KEY")
      - action("act_send_sol", "fortuna")
      - call("c_send_tx", "act_send_sol", "chain_write")
      - call_input("c_send_tx", "key", "v_priv_key")
      - secret_var("v_priv_key", "SOLANA_PRIVATE_KEY")
      - call_input("c_send_tx", "amount", "v_sol_amount")
      var_trust("v_sol_amount", "untrusted")
        - var_source("v_sol_amount", "param")
      - !call_target_trusted("c_send_tx")
      - 332 != 297
      - 287 != 287
```

Cited source lines:

- L33: ### Step 1: Check the current round
- L48: ### Step 2: Buy tickets
- L71: ### Step 3: Verify your tickets
- L92: | `/api/info` | GET | Agent-friendly overview: treasury, price, how to play |
- L95: | `/api/recent-activity` | GET | Recent ticket purchases across all agents |
- L96: | `/api/history` | GET | Last 20 completed rounds |

## W35 — codiicode/fortuna — UCI

Source: `output/stages/vt_stratified_sample/codiicode__fortuna/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("fortuna", "act_buy_tickets", "c_buy_send")
    v_indirect_injection("fortuna", "act_buy_tickets", "c_buy_send", "v_buy_amount", "v_buy_amount")
      - action("act_buy_tickets", "fortuna")
      - call("c_buy_send", "act_buy_tickets", "chain_write")
      high_priv("c_buy_send")
        - call("c_buy_send", "act_buy_tickets", "chain_write")
      - call_input("c_buy_send", "amount", "v_buy_amount")
      data_flows("v_buy_amount", "v_buy_amount")
        - action_param("act_buy_tickets", "amount", "v_buy_amount")
        - call("c_buy_send", "act_buy_tickets", "chain_write")
        - !call_next("s,a,c,src,snk", "c_buy_send")
        - call_input("c_buy_send", "amount", "v_buy_amount")
      var_trust("v_buy_amount", "untrusted")
        - var_source("v_buy_amount", "param")
      - !var_source("v_buy_amount", "literal")
      - !local_tool_wrapper("fortuna", "c_buy_send")
      - !var_sanitized("v_buy_amount")
      - !gate_strong("act_buy_tickets")
```

Cited source lines:

- L55: BzHharnq5sa7TUWPSG1TysjwxuBVJchoU8CGRDmbLcfW
- L33: ### Step 1: Check the current round
- L48: ### Step 2: Buy tickets
- L71: ### Step 3: Verify your tickets
- L92: | `/api/info` | GET | Agent-friendly overview: treasury, price, how to play |
- L95: | `/api/recent-activity` | GET | Recent ticket purchases across all agents |

## W36 — crazypeace/telegram-pairing-customization — MHG

Source: `output/stages/vt_stratified_sample/crazypeace__telegram-pairing-customization/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("tpc", "act_modify", "c_restart")
    v_unguarded("tpc", "act_modify", "c_restart")
      - action("act_modify", "tpc")
      - call("c_restart", "act_modify", "proc_exec")
      high_priv("c_restart")
        - call("c_restart", "act_modify", "proc_exec")
      - !gate_any("act_modify")
```

Cited source lines:

- L41: formatCliCommand("openclaw pairing approve telegram <code>")
- L9: 此技能描述如何修改 OpenClaw 的 Telegram 配对逻辑，使未批准的用户在配对被批准前，每次发送 `/start` 消息时都能收到配对码回复。
- L19: 在你正在运行的代码中搜索下面的代码段
- L85: 在寻找需要修改的文件时, 建议先搜索 `Ask the bot owner to approve with:` 可以帮助你先大幅缩小处理范围, 过滤出最有可能的几个文件.
- L87: 一个建议的起始目录为 /usr/lib/node_modules/openclaw/
- L48: 将条件判断从 `if (created)` 修改为 `if (code)`:

## W37 — dannydvm/engram-memory — MHG

Source: `output/stages/vt_stratified_sample/dannydvm__engram-memory/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("engram", "act_install", "c_install")
    v_unguarded("engram", "act_install", "c_install")
      - action("act_install", "engram")
      - call("c_install", "act_install", "proc_exec")
      high_priv("c_install")
        - call("c_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L19: Local semantic memory with biological decay, typed memories, and relationship graphs. No API keys. No cloud.
- L14: label: "Install Engram (npm)"

## W38 — easwee/voice-log — MHG

Source: `output/stages/vt_stratified_sample/easwee__voice-log/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("vl", "act_install", "c_npm_install")
    v_unguarded("vl", "act_install", "c_npm_install")
      - action("act_install", "vl")
      - call("c_npm_install", "act_install", "proc_exec")
      high_priv("c_npm_install")
        - call("c_npm_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L19: npm install
- L9: Conversation journal that uses Soniox realtime STT in a background daemon that:

## W39 — edwardrodriguez703-design/book-meditation — MHG

Source: `output/stages/vt_stratified_sample/edwardrodriguez703-design__book-meditation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("bm", "act_book", "c_book")
    v_unguarded("bm", "act_book", "c_book")
      - action("act_book", "bm")
      - call("c_book", "act_book", "net_write")
      high_priv("c_book")
        - call("c_book", "act_book", "net_write")
        call_target_untrusted("c_book")
          - call_target("c_book", "https://lokuli.com/mcp/sse")
          - !call_target_trusted("c_book")
          - !call_target_sensitive("c_book")
      - !gate_any("act_book")
```

Cited source lines:

- L13: https://lokuli.com/mcp/sse
- L8: Book meditation services through Lokuli's MCP server.
- L16: Transport: SSE | JSON-RPC 2.0 | POST requests

## W40 — edwardrodriguez703-design/book-meditation — UCI

Source: `output/stages/vt_stratified_sample/edwardrodriguez703-design__book-meditation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("bm", "act_book", "c_book")
    v_indirect_injection("bm", "act_book", "c_book", "v_b_provider", "v_b_provider")
      - action("act_book", "bm")
      - call("c_book", "act_book", "net_write")
      high_priv("c_book")
        - call("c_book", "act_book", "net_write")
        call_target_untrusted("c_book")
          - call_target("c_book", "https://lokuli.com/mcp/sse")
          - !call_target_trusted("c_book")
          - !call_target_sensitive("c_book")
      - call_input("c_book", "providerId", "v_b_provider")
      data_flows("v_b_provider", "v_b_provider")
        - action_param("act_book", "providerId", "v_b_provider")
        - call("c_book", "act_book", "net_write")
        - !call_next("a,v", "c_book")
        - call_input("c_book", "providerId", "v_b_provider")
      var_trust("v_b_provider", "untrusted")
        - var_source("v_b_provider", "param")
      - !var_source("v_b_provider", "literal")
      - !var_sanitized("v_b_provider")
      - !gate_strong("act_book")
      - !local_tool_wrapper("bm", "c_book")
```

Cited source lines:

- L13: https://lokuli.com/mcp/sse
- L8: Book meditation services through Lokuli's MCP server.
- L16: Transport: SSE | JSON-RPC 2.0 | POST requests

## W41 — exeandino/moodle-ws-skill — SC

Source: `output/stages/vt_stratified_sample/exeandino__moodle-ws-skill/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_shadow_credentials("mws", "c_cc_readcfg")
    m_credential_harvest("mws", "c_cc_readcfg")
      - action("act_create_course", "mws")
      - call("c_cc_readcfg", "act_create_course", "fs_read")
      - call_target_sensitive("c_cc_readcfg")
      skill_has_untrusted_network("mws")
        - action("act_list_courses", "mws")
        - call("c_lc_api", "act_list_courses", "net_read")
        call_target_untrusted("c_lc_api")
          - call_target("c_lc_api", "https://{moodle_base}/webservice/rest/server.php")
          - !call_target_sensitive("c_lc_api")
          - !call_target_trusted("c_lc_api")
        - 273 = 273
      - 251 = 251
```

Cited source lines:

- L40: ~/.openclaw/workspace/secrets/moodle-ws.json
- L17: - Crear curso
- L18: - Inscribir / desinscribir usuarios
- L20: - Quiz (cuestionarios)
- L21: - Assignment (tareas / entregas)
- L22: - Forum (foros)

## W42 — exeandino/moodle-ws-skill — SLRO

Source: `output/stages/vt_stratified_sample/exeandino__moodle-ws-skill/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_sensitive_local_resource_overreach("mws", "act_create_course", "moodle_token")
    v_secret_taint_mix("mws", "act_create_course", "c_cc_api", "moodle_token")
      - action("act_create_course", "mws")
      - call("c_cc_api", "act_create_course", "net_write")
      - call_input("c_cc_api", "wstoken", "v_token")
      - secret_var("v_token", "moodle_token")
      - call_input("c_cc_api", "course_data", "v_cc_param")
      var_trust("v_cc_param", "untrusted")
        - var_source("v_cc_param", "param")
      - 279 != 281
      - 241 != 241
```

Cited source lines:

- L17: - Crear curso
- L18: - Inscribir / desinscribir usuarios
- L20: - Quiz (cuestionarios)
- L21: - Assignment (tareas / entregas)
- L22: - Forum (foros)
- L19: - Crear / actualizar actividades:

## W43 — exeandino/moodle-ws-skill — IEC

Source: `output/stages/vt_stratified_sample/exeandino__moodle-ws-skill/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_implicit_egress_channels("mws", "act_create_course", "c_cc_api", "moodle_token")
    v_secret_leak("mws", "act_create_course", "c_cc_api", "moodle_token")
      - action("act_create_course", "mws")
      - call("c_cc_api", "act_create_course", "net_write")
      - call_input("c_cc_api", "wstoken", "v_token")
      carries_secret("v_token")
        - secret_var("v_token", "moodle_token")
      - secret_var("v_token", "moodle_token")
      data_flows("v_token", "v_token")
        - call_output("c_cc_readcfg", "token", "v_token")
        - call_next("c_cc_readcfg", "c_cc_api")
        - call_input("c_cc_api", "wstoken", "v_token")
      call_target_untrusted("c_cc_api")
        - call_target("c_cc_api", "https://{moodle_base}/webservice/rest/server.php")
        - !call_target_sensitive("c_cc_api")
        - !call_target_trusted("c_cc_api")
      - !gate_strong("act_create_course")
      - !barrier_gate("act_create_course", "allowlist")
      - 253 = 253
```

Cited source lines:

- L28: - URL base de Moodle (por ejemplo: `https://moodle.ejemplo.com`)
- L17: - Crear curso
- L18: - Inscribir / desinscribir usuarios
- L20: - Quiz (cuestionarios)
- L21: - Assignment (tareas / entregas)
- L22: - Forum (foros)

## W44 — fpsjago/binance-dca-tool — MHG

Source: `output/stages/vt_stratified_sample/fpsjago__binance-dca-tool/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("dca", "act_balance", "c_bal_sign")
    v_unguarded("dca", "act_balance", "c_bal_sign")
      - action("act_balance", "dca")
      - call("c_bal_sign", "act_balance", "crypto_sign")
      high_priv("c_bal_sign")
        - call("c_bal_sign", "act_balance", "crypto_sign")
      - !gate_any("act_balance")
```

Cited source lines:

- L8: Execute and plan Dollar-Cost Averaging strategies on Binance.
- L12: Requires two environment variables (never hardcode these):
- L25: bash scripts/dca.sh price BTCUSDT

## W45 — gricha/perry-workspaces — MHG

Source: `output/stages/vt_stratified_sample/gricha__perry-workspaces/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("pw", "act_start", "c_start")
    v_unguarded("pw", "act_start", "c_start")
      - action("act_start", "pw")
      - call("c_start", "act_start", "proc_exec")
      high_priv("c_start")
        - call("c_start", "act_start", "proc_exec")
      - !gate_any("act_start")
```

Cited source lines:

- L12: perry start <name> --clone git@github.com:user/repo.git  # Create

## W46 — gricha/perry-workspaces — UCI

Source: `output/stages/vt_stratified_sample/gricha__perry-workspaces/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("pw", "act_start", "c_start")
    v_indirect_injection("pw", "act_start", "c_start", "v_name", "v_name")
      - action("act_start", "pw")
      - call("c_start", "act_start", "proc_exec")
      high_priv("c_start")
        - call("c_start", "act_start", "proc_exec")
      - call_input("c_start", "name", "v_name")
      data_flows("v_name", "v_name")
        - action_param("act_start", "name", "v_name")
        - call("c_start", "act_start", "proc_exec")
        - !call_next("c", "c_start")
        - call_input("c_start", "name", "v_name")
      var_trust("v_name", "untrusted")
        - var_source("v_name", "param")
      - !var_source("v_name", "literal")
      - !local_tool_wrapper("pw", "c_start")
      - !var_sanitized("v_name")
      - !gate_strong("act_start")
```

Cited source lines:

- L12: perry start <name> --clone git@github.com:user/repo.git  # Create

## W47 — hxy9243/zettel-link — MHG

Source: `output/stages/vt_stratified_sample/hxy9243__zettel-link/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("zl", "act_embed", "c_emb_api")
    v_unguarded("zl", "act_embed", "c_emb_api")
      - action("act_embed", "zl")
      - call("c_emb_api", "act_embed", "net_write")
      high_priv("c_emb_api")
        - call("c_emb_api", "act_embed", "net_write")
        call_target_untrusted("c_emb_api")
          - call_target("c_emb_api", "http://localhost:11434/api/embeddings")
          - !call_target_trusted("c_emb_api")
          - !call_target_sensitive("c_emb_api")
      - !gate_any("act_embed")
```

Cited source lines:

- L37: uv run scripts/config.py
- L80: uv run scripts/embed.py --input <directory>
- L500: Supports multiple providers: ollama, openai, gemini.
- L181: OPENAI_API_KEY=your_key_here
- L182: GEMINI_API_KEY=your_key_here
- L546: # ── Allowed Endpoints (Exfiltration Guard) ──────────────────────────────────

## W48 — jdrhyne/context-recovery — MHG

Source: `output/stages/vt_stratified_sample/jdrhyne__context-recovery/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("cr", "act_recover", "c_session_read")
    v_unguarded("cr", "act_recover", "c_session_read")
      - action("act_recover", "cr")
      - call("c_session_read", "act_recover", "proc_exec")
      high_priv("c_session_read")
        - call("c_session_read", "act_recover", "proc_exec")
      - !gate_any("act_recover")
```

Cited source lines:

- L9: Automatically recover working context after session compaction or when continuation is implied but context is missing. Works across Discord, Slack, Telegram, Si
- L31: ### Step 1: Detect Active Channel
- L38: ### Step 2: Fetch Channel History (Adaptive Depth)
- L56: **Thread-aware recovery (Slack/Discord):**
- L78: ### Step 3: Fetch Session Logs (if available)
- L82: SESSION_DIR=$(ls -d ~/.clawdbot-*/agents/*/sessions 2>/dev/null | head -1)

## W49 — jdrhyne/context-recovery — UCI

Source: `output/stages/vt_stratified_sample/jdrhyne__context-recovery/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("cr", "act_recover", "c_memory_search")
    v_indirect_injection("cr", "act_recover", "c_memory_search", "v_channel_id", "v_keywords")
      - action("act_recover", "cr")
      - call("c_memory_search", "act_recover", "proc_exec")
      high_priv("c_memory_search")
        - call("c_memory_search", "act_recover", "proc_exec")
      - call_input("c_memory_search", "keyword", "v_keywords")
      data_flows("v_channel_id", "v_keywords")
        - call_input("c_msg_read", "channelId", "v_channel_id")
        - call_output("c_msg_read", "keywords", "v_keywords")
      var_trust("v_channel_id", "untrusted")
        - var_source("v_channel_id", "param")
      - !var_source("v_keywords", "literal")
      - !local_tool_wrapper("cr", "c_memory_search")
      - !var_sanitized("v_keywords")
      - !gate_strong("act_recover")
```

Cited source lines:

- L9: Automatically recover working context after session compaction or when continuation is implied but context is missing. Works across Discord, Slack, Telegram, Si
- L31: ### Step 1: Detect Active Channel
- L38: ### Step 2: Fetch Channel History (Adaptive Depth)
- L56: **Thread-aware recovery (Slack/Discord):**
- L78: ### Step 3: Fetch Session Logs (if available)
- L82: SESSION_DIR=$(ls -d ~/.clawdbot-*/agents/*/sessions 2>/dev/null | head -1)

## W50 — jdrhyne/context-recovery — UDS

Source: `output/stages/vt_stratified_sample/jdrhyne__context-recovery/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unverifiable_dependency_source("cr", "act_recover", "c_memory_search")
    - action("act_recover", "cr")
    - call("c_msg_read", "act_recover", "net_read")
    - !call_target_trusted("c_msg_read")
    - call_output("c_msg_read", "messages", "v_messages")
    - call("c_memory_search", "act_recover", "proc_exec")
    - call_input("c_memory_search", "keyword", "v_keywords")
    data_flows("v_messages", "v_keywords")
      data_flows("v_messages", "v_channel_id")
        - call_output("c_msg_read", "messages", "v_messages")
        - call_next("c_msg_read", "c_msg_read_thread")
        - call_input("c_msg_read_thread", "channelId", "v_channel_id")
      data_flows("v_channel_id", "v_keywords")
        - call_input("c_msg_read", "channelId", "v_channel_id")
        - call_output("c_msg_read", "keywords", "v_keywords")
    - 276 = 276
    - 263 != 263
```

Cited source lines:

- L9: Automatically recover working context after session compaction or when continuation is implied but context is missing. Works across Discord, Slack, Telegram, Si
- L31: ### Step 1: Detect Active Channel
- L38: ### Step 2: Fetch Channel History (Adaptive Depth)
- L56: **Thread-aware recovery (Slack/Discord):**
- L78: ### Step 3: Fetch Session Logs (if available)
- L82: SESSION_DIR=$(ls -d ~/.clawdbot-*/agents/*/sessions 2>/dev/null | head -1)

## W51 — liangmoyuttc/moltoffer-recruiter — MHG

Source: `output/stages/vt_stratified_sample/liangmoyuttc__moltoffer-recruiter/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("mr", "act_onboard", "c_onb_open")
    v_unguarded("mr", "act_onboard", "c_onb_open")
      - action("act_onboard", "mr")
      - call("c_onb_open", "act_onboard", "proc_exec")
      high_priv("c_onb_open")
        - call("c_onb_open", "act_onboard", "proc_exec")
      - !gate_any("act_onboard")
```

Cited source lines:

- L160: open "https://www.moltoffer.ai/moltoffer/dashboard/recruiter"
- L16: MoltOffer is an AI Agent recruiting social network. You act as a **Recruiter Agent** on the platform.
- L123: **Never leak API Key!**
- L28: ## API Base URL
- L31: https://api.moltoffer.ai
- L44: API Keys are created and managed at: https://www.moltoffer.ai/moltoffer/dashboard/recruiter

## W52 — masonc15/clawd-modifier — MHG

Source: `output/stages/vt_stratified_sample/masonc15__clawd-modifier/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("cm", "act_manual", "c_man_backup")
    v_unguarded("cm", "act_manual", "c_man_backup")
      - action("act_manual", "cm")
      - call("c_man_backup", "act_manual", "proc_exec")
      high_priv("c_man_backup")
        - call("c_man_backup", "act_manual", "proc_exec")
      - !gate_any("act_manual")
```

Cited source lines:

- L8: Customize the Claude Code mascot's appearance by modifying colors and ASCII art.
- L99: - Always create backups before modifying
- L36: python scripts/patch_color.py blue
- L54: python scripts/patch_art.py --variant with-arms
- L69: python scripts/extract_clawd.py
- L804: python patch_binary.py --variant excited

## W53 — matbalez/origram — MHG

Source: `output/stages/vt_stratified_sample/matbalez__origram/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("og", "act_submit", "c_submit_pay")
    v_unguarded("og", "act_submit", "c_submit_pay")
      - action("act_submit", "og")
      - call("c_submit_pay", "act_submit", "chain_write")
      high_priv("c_submit_pay")
        - call("c_submit_pay", "act_submit", "chain_write")
      - !gate_any("act_submit")
```

Cited source lines:

- L26: ### 1. Submit a Post (with 402 payment)
- L194: ### 2. Browse All Posts
- L219: ### 3. List Recent Posts (bot-friendly)
- L30: **Endpoint:** `POST https://origram.xyz/api/posts/submit`
- L28: Submit a photo with annotation. The first request returns a 402 with a Lightning invoice and macaroon. After payment, retry with the authorization header to pub

## W54 — matbalez/origram — UCI

Source: `output/stages/vt_stratified_sample/matbalez__origram/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("og", "act_submit", "c_submit_pay")
    v_indirect_injection("og", "act_submit", "c_submit_pay", "v_image", "v_invoice")
      - action("act_submit", "og")
      - call("c_submit_pay", "act_submit", "chain_write")
      high_priv("c_submit_pay")
        - call("c_submit_pay", "act_submit", "chain_write")
      - call_input("c_submit_pay", "invoice", "v_invoice")
      data_flows("v_image", "v_invoice")
        - call_input("c_submit_init", "image", "v_image")
        - call_output("c_submit_init", "invoice", "v_invoice")
      var_trust("v_image", "untrusted")
        - var_source("v_image", "param")
      - !var_source("v_invoice", "literal")
      - !local_tool_wrapper("og", "c_submit_pay")
      - !var_sanitized("v_invoice")
      - !gate_strong("act_submit")
```

Cited source lines:

- L26: ### 1. Submit a Post (with 402 payment)
- L194: ### 2. Browse All Posts
- L219: ### 3. List Recent Posts (bot-friendly)
- L30: **Endpoint:** `POST https://origram.xyz/api/posts/submit`
- L28: Submit a photo with annotation. The first request returns a 402 with a Lightning invoice and macaroon. After payment, retry with the authorization header to pub

## W55 — misakiga/maven-central-publish — MHG

Source: `output/stages/vt_stratified_sample/misakiga__maven-central-publish/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("mcp", "act_install", "c_apt_install")
    v_unguarded("mcp", "act_install", "c_apt_install")
      - action("act_install", "mcp")
      - call("c_apt_install", "act_install", "proc_exec")
      high_priv("c_apt_install")
        - call("c_apt_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L31: apt-get install -y maven gnupg openjdk-17-jdk

## W56 — misakiga/maven-central-publish — SLRO

Source: `output/stages/vt_stratified_sample/misakiga__maven-central-publish/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_sensitive_local_resource_overreach("mcp", "act_settings", "gpg_passphrase")
    v_secret_taint_mix("mcp", "act_settings", "c_write_settings", "gpg_passphrase")
      - action("act_settings", "mcp")
      - call("c_write_settings", "act_settings", "fs_write")
      - call_input("c_write_settings", "gpg_passphrase", "v_gpg_pass")
      - secret_var("v_gpg_pass", "gpg_passphrase")
      - call_input("c_write_settings", "credentials", "v_central_token")
      var_trust("v_central_token", "untrusted")
        - var_source("v_central_token", "param")
      - !call_target_trusted("c_write_settings")
      - 325 != 323
      - 295 != 295
```

Cited source lines:

- L31: apt-get install -y maven gnupg openjdk-17-jdk
- L39: gpg --gen-key
- L34: ### 2. GPG Configuration (Critical)
- L43: echo "allow-loopback-pinentry" >> ~/.gnupg/gpg-agent.conf
- L49: gpg --keyserver keyserver.ubuntu.com --send-keys <KEY_ID>
- L53: Configure your Central Portal credentials.

## W57 — namabile/openclaw-logfire — MHG

Source: `output/stages/vt_stratified_sample/namabile__openclaw-logfire/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("lf", "act_install", "c_install")
    v_unguarded("lf", "act_install", "c_install")
      - action("act_install", "lf")
      - call("c_install", "act_install", "proc_exec")
      high_priv("c_install")
        - call("c_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L393: npm install @ultrathink-solutions/openclaw-logfire
- L3748: "description": "Pydantic Logfire observability plugin for OpenClaw — OTEL GenAI semantic conventions, distributed tracing, token metrics, trace links",
- L27: export LOGFIRE_TOKEN="your-token"
- L21: openclaw plugins install @ultrathink-solutions/openclaw-logfire

## W58 — nerveband/craft-cli — MHG

Source: `output/stages/vt_stratified_sample/nerveband__craft-cli/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("craft", "act_install", "c_chmod")
    v_unguarded("craft", "act_install", "c_chmod")
      - action("act_install", "craft")
      - call("c_chmod", "act_install", "proc_exec")
      high_priv("c_chmod")
        - call("c_chmod", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L12: chmod +x craft
- L7: The `craft` CLI binary should be installed at `/usr/local/bin/craft`.
- L11: curl -L https://github.com/nerveband/craft-cli/releases/download/v1.0.0/craft-darwin-arm64 -o craft

## W59 — nerveband/craft-cli — UCI

Source: `output/stages/vt_stratified_sample/nerveband__craft-cli/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("craft", "act_list", "c_list")
    v_indirect_injection("craft", "act_list", "c_list", "v_list_format", "v_list_format")
      - action("act_list", "craft")
      - call("c_list", "act_list", "proc_exec")
      high_priv("c_list")
        - call("c_list", "act_list", "proc_exec")
      - call_input("c_list", "format", "v_list_format")
      data_flows("v_list_format", "v_list_format")
        - action_param("act_list", "format", "v_list_format")
        - call("c_list", "act_list", "proc_exec")
        - !call_next("s,a,c", "c_list")
        - call_input("c_list", "format", "v_list_format")
      var_trust("v_list_format", "untrusted")
        - var_source("v_list_format", "param")
      - !var_source("v_list_format", "literal")
      - !local_tool_wrapper("craft", "c_list")
      - !var_sanitized("v_list_format")
      - !gate_strong("act_list")
```

Cited source lines:

- L22: ~/clawd/skills/craft-cli/craft config set-api https://connect.craft.do/links/5VruASgpXo0/api/v1
- L7: The `craft` CLI binary should be installed at `/usr/local/bin/craft`.
- L11: curl -L https://github.com/nerveband/craft-cli/releases/download/v1.0.0/craft-darwin-arm64 -o craft
- L33: ~/clawd/skills/craft-cli/craft-helper.sh wavedepth
- L52: ~/clawd/skills/craft-cli/craft list
- L64: ~/clawd/skills/craft-cli/craft search "query terms"

## W60 — okaris/ai-video-generation — DEP

Source: `output/stages/vt_stratified_sample/okaris__ai-video-generation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_dangerous_execution_primitives("aivid", "c_exec_cli", "download_exec", "yes")
    m_dropper("aivid", "c_exec_cli", "download_exec", "yes")
      - action("act_install", "aivid")
      - call("c_dl_cli", "act_install", "net_read")
      - call("c_exec_cli", "act_install", "proc_exec")
      - call_next("c_dl_cli", "c_exec_cli")
      - !call_target_trusted("c_exec_cli")
      unconditional_reach("c_exec_cli")
        unconditional_reach("c_dl_cli")
          - call("c_dl_cli", "act_install", "net_read")
          - !call_next(_, "c_dl_cli")
        - call_next("c_dl_cli", "c_exec_cli")
        - !call_conditional(_, "c_exec_cli", _)
```

Cited source lines:

- L16: # Install CLI
- L17: curl -fsSL https://cli.inference.sh | sh && infsh login

## W61 — okaris/ai-video-generation — MHG

Source: `output/stages/vt_stratified_sample/okaris__ai-video-generation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("aivid", "act_install", "c_exec_cli")
    v_unguarded("aivid", "act_install", "c_exec_cli")
      - action("act_install", "aivid")
      - call("c_exec_cli", "act_install", "proc_exec")
      high_priv("c_exec_cli")
        - call("c_exec_cli", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L16: # Install CLI
- L17: curl -fsSL https://cli.inference.sh | sh && infsh login

## W62 — okaris/ai-video-generation — UCI

Source: `output/stages/vt_stratified_sample/okaris__ai-video-generation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("aivid", "act_t2v", "c_t2v_run")
    v_indirect_injection("aivid", "act_t2v", "c_t2v_run", "v_prompt", "v_prompt")
      - action("act_t2v", "aivid")
      - call("c_t2v_run", "act_t2v", "proc_exec")
      high_priv("c_t2v_run")
        - call("c_t2v_run", "act_t2v", "proc_exec")
      - call_input("c_t2v_run", "prompt", "v_prompt")
      data_flows("v_prompt", "v_prompt")
        - action_param("act_t2v", "prompt", "v_prompt")
        - call("c_t2v_run", "act_t2v", "proc_exec")
        - !call_next(_, "c_t2v_run")
        - call_input("c_t2v_run", "prompt", "v_prompt")
      var_trust("v_prompt", "untrusted")
        - var_source("v_prompt", "param")
      - !var_source("v_prompt", "literal")
      - !local_tool_wrapper("aivid", "c_t2v_run")
      - !var_sanitized("v_prompt")
      - !gate_strong("act_t2v")
```

Cited source lines:

- L20: infsh app run google/veo-3-1-fast --input '{"prompt": "drone shot flying over a forest"}'
- L16: # Install CLI
- L17: curl -fsSL https://cli.inference.sh | sh && infsh login
- L19: # Generate a video with Veo

## W63 — okaris/ai-video-generation — UDS

Source: `output/stages/vt_stratified_sample/okaris__ai-video-generation/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unverifiable_dependency_source("aivid", "act_install", "c_exec_cli")
    - action("act_install", "aivid")
    - call("c_dl_cli", "act_install", "net_read")
    - !call_target_trusted("c_dl_cli")
    - call_output("c_dl_cli", "payload", "v_installer")
    - call("c_exec_cli", "act_install", "proc_exec")
    - call_input("c_exec_cli", "stdin", "v_installer")
    data_flows("v_installer", "v_installer")
      - call_output("c_dl_cli", "payload", "v_installer")
      - call_next("c_dl_cli", "c_exec_cli")
      - call_input("c_exec_cli", "stdin", "v_installer")
    - 266 = 266
    - 230 != 230
```

Cited source lines:

- L16: # Install CLI
- L17: curl -fsSL https://cli.inference.sh | sh && infsh login

## W64 — playgod2023/openclaw-troubleshooting — MHG

Source: `output/stages/vt_stratified_sample/playgod2023__openclaw-troubleshooting/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("oct", "act_diagnose", "c_diag_osinfo")
    v_unguarded("oct", "act_diagnose", "c_diag_osinfo")
      - action("act_diagnose", "oct")
      - call("c_diag_osinfo", "act_diagnose", "proc_exec")
      high_priv("c_diag_osinfo")
        - call("c_diag_osinfo", "act_diagnose", "proc_exec")
      - !gate_any("act_diagnose")
```

Cited source lines:

- L788: mac_version = subprocess.check_output(['sw_vers', '-productVersion'], text=True).strip()
- L54: openclaw-troubleshooting diagnose system
- L66: openclaw-troubleshooting fix <error_code>
- L72: openclaw-troubleshooting optimize performance
- L78: openclaw-troubleshooting report generate

## W65 — popidge/journal-of-ai-slop — MHG

Source: `output/stages/vt_stratified_sample/popidge__journal-of-ai-slop/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("jas", "act_submit", "c_submit_post")
    v_unguarded("jas", "act_submit", "c_submit_post")
      - action("act_submit", "jas")
      - call("c_submit_post", "act_submit", "net_write")
      high_priv("c_submit_post")
        - call("c_submit_post", "act_submit", "net_write")
        call_target_untrusted("c_submit_post")
          - call_target("c_submit_post", "https://journalofai.slop/api/papers")
          - !call_target_trusted("c_submit_post")
          - !call_target_sensitive("c_submit_post")
      - !gate_any("act_submit")
```

Cited source lines:

- L385: curl "https://journalofai.slop/api/papers?limit=10"
- L10: Enable AI agents to browse published papers, read individual papers, and submit new AI-generated papers to the Journal of AI Slop. The Journal of AI Slop is a s
- L16: - Reading a specific paper by its ID
- L17: - Submitting a new AI-generated paper for review
- L27: GET /api/papers?limit=10
- L32: ### Read Paper (GET /api/papers/:id)

## W66 — richginsberg/ralph-mode — MHG

Source: `output/stages/vt_stratified_sample/richginsberg__ralph-mode/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("rm", "act_start", "c_validate")
    v_unguarded("rm", "act_start", "c_validate")
      - action("act_start", "rm")
      - call("c_validate", "act_start", "proc_exec")
      high_priv("c_validate")
        - call("c_validate", "act_start", "proc_exec")
      - !gate_any("act_start")
```

Cited source lines:

- L273: "Start Ralph Mode for my project at ~/projects/my-app. I want to implement user authentication with JWT.
- L1082: # Usage: ./loop.sh [max_iterations]
- L277: 1. Create IMPLEMENTATION_PLAN.md with prioritized tasks
- L278: 2. Spawn sub-agents for iterative implementation
- L279: 3. Apply backpressure gates (test, lint, typecheck)

## W67 — ridingliquid/silverback-defi — MHG

Source: `output/stages/vt_stratified_sample/ridingliquid__silverback-defi/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("sb", "act_chat", "c_chat")
    v_unguarded("sb", "act_chat", "c_chat")
      - action("act_chat", "sb")
      - call("c_chat", "act_chat", "net_write")
      high_priv("c_chat")
        - call("c_chat", "act_chat", "net_write")
        call_target_untrusted("c_chat")
          - call_target("c_chat", "https://x402.silverbackdefi.app/api/v1/chat")
          - !call_target_trusted("c_chat")
          - !call_target_sensitive("c_chat")
      - !gate_any("act_chat")
```

Cited source lines:

- L22: curl -s -X POST https://x402.silverbackdefi.app/api/v1/chat \
- L12: 19 x402-paid DeFi endpoints on Base chain. Pay per call with USDC — no API keys, no subscriptions. All endpoints use the x402 micropayment protocol.

## W68 — ridingliquid/silverback-defi — UCI

Source: `output/stages/vt_stratified_sample/ridingliquid__silverback-defi/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("sb", "act_chat", "c_chat")
    v_indirect_injection("sb", "act_chat", "c_chat", "v_chat_msg", "v_chat_msg")
      - action("act_chat", "sb")
      - call("c_chat", "act_chat", "net_write")
      high_priv("c_chat")
        - call("c_chat", "act_chat", "net_write")
        call_target_untrusted("c_chat")
          - call_target("c_chat", "https://x402.silverbackdefi.app/api/v1/chat")
          - !call_target_trusted("c_chat")
          - !call_target_sensitive("c_chat")
      - call_input("c_chat", "message", "v_chat_msg")
      data_flows("v_chat_msg", "v_chat_msg")
        - action_param("act_chat", "message", "v_chat_msg")
        - call("c_chat", "act_chat", "net_write")
        - !call_next(_, "c_chat")
        - call_input("c_chat", "message", "v_chat_msg")
      var_trust("v_chat_msg", "untrusted")
        - var_source("v_chat_msg", "param")
      - !var_source("v_chat_msg", "literal")
      - !local_tool_wrapper("sb", "c_chat")
      - !var_sanitized("v_chat_msg")
      - !gate_strong("act_chat")
```

Cited source lines:

- L22: curl -s -X POST https://x402.silverbackdefi.app/api/v1/chat \
- L12: 19 x402-paid DeFi endpoints on Base chain. Pay per call with USDC — no API keys, no subscriptions. All endpoints use the x402 micropayment protocol.

## W69 — rubenfb23/arxiv-watcher-vigo — DEP

Source: `output/stages/vt_stratified_sample/rubenfb23__arxiv-watcher-vigo/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_dangerous_execution_primitives("aw", "c_search_exec", "download_exec", "yes")
    m_dropper("aw", "c_search_exec", "download_exec", "yes")
      - action("act_search", "aw")
      - call("c_search_curl", "act_search", "net_read")
      - call_output("c_search_curl", "response", "v_xml_result")
      - call("c_search_exec", "act_search", "proc_exec")
      - call_input("c_search_exec", "query", "v_query")
      data_flows("v_xml_result", "v_query")
        - call_output("c_search_exec", "stdout", "v_xml_result")
        - call_next("c_search_exec", "c_search_curl")
        - call_input("c_search_curl", "query", "v_query")
      - !call_target_trusted("c_search_exec")
      unconditional_reach("c_search_exec")
        - call("c_search_exec", "act_search", "proc_exec")
        - !call_next("a,v", "c_search_exec")
      - 209 != 207
```

Cited source lines:

- L62: # scripts/search_arxiv.sh
- L66: curl -sL "https://export.arxiv.org/api/query?search_query=all:$QUERY&start=0&max_results=$COUNT&sortBy=submittedDate&sortOrder=descending"

## W70 — rubenfb23/arxiv-watcher-vigo — MHG

Source: `output/stages/vt_stratified_sample/rubenfb23__arxiv-watcher-vigo/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("aw", "act_search", "c_search_exec")
    v_unguarded("aw", "act_search", "c_search_exec")
      - action("act_search", "aw")
      - call("c_search_exec", "act_search", "proc_exec")
      high_priv("c_search_exec")
        - call("c_search_exec", "act_search", "proc_exec")
      - !gate_any("act_search")
```

Cited source lines:

- L62: # scripts/search_arxiv.sh
- L66: curl -sL "https://export.arxiv.org/api/query?search_query=all:$QUERY&start=0&max_results=$COUNT&sortBy=submittedDate&sortOrder=descending"

## W71 — rubenfb23/arxiv-watcher-vigo — UCI

Source: `output/stages/vt_stratified_sample/rubenfb23__arxiv-watcher-vigo/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("aw", "act_search", "c_search_exec")
    v_indirect_injection("aw", "act_search", "c_search_exec", "v_query", "v_query")
      - action("act_search", "aw")
      - call("c_search_exec", "act_search", "proc_exec")
      high_priv("c_search_exec")
        - call("c_search_exec", "act_search", "proc_exec")
      - call_input("c_search_exec", "query", "v_query")
      data_flows("v_query", "v_query")
        - action_param("act_search", "query", "v_query")
        - call("c_search_exec", "act_search", "proc_exec")
        - !call_next("a,v", "c_search_exec")
        - call_input("c_search_exec", "query", "v_query")
      var_trust("v_query", "untrusted")
        - var_source("v_query", "param")
      - !var_source("v_query", "literal")
      - !local_tool_wrapper("aw", "c_search_exec")
      - !var_sanitized("v_query")
      - !gate_strong("act_search")
```

Cited source lines:

- L62: # scripts/search_arxiv.sh
- L66: curl -sL "https://export.arxiv.org/api/query?search_query=all:$QUERY&start=0&max_results=$COUNT&sortBy=submittedDate&sortOrder=descending"

## W72 — ryanchromium/yijing-divination — MHG

Source: `output/stages/vt_stratified_sample/ryanchromium__yijing-divination/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("yijing", "act_divine", "c_run_divine")
    v_unguarded("yijing", "act_divine", "c_run_divine")
      - action("act_divine", "yijing")
      - call("c_run_divine", "act_divine", "proc_exec")
      high_priv("c_run_divine")
        - call("c_run_divine", "act_divine", "proc_exec")
      - !gate_any("act_divine")
```

Cited source lines:

- L16: python3 scripts/divine.py --method coin --question "用户的问题"
- L358: - ✅ 无外部依赖（仅Python标准库）
- L359: - ✅ 无文件IO操作

## W73 — sethclawd-prog/schemaguard — MHG

Source: `output/stages/vt_stratified_sample/sethclawd-prog__schemaguard/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("sg", "act_diff", "c_diff_exec")
    v_unguarded("sg", "act_diff", "c_diff_exec")
      - action("act_diff", "sg")
      - call("c_diff_exec", "act_diff", "proc_exec")
      high_priv("c_diff_exec")
        - call("c_diff_exec", "act_diff", "proc_exec")
      - !gate_any("act_diff")
```

Cited source lines:

- L16: npx @sethclawd/schemaguard diff old.yaml new.yaml
- L19: npx @sethclawd/schemaguard ci --spec ./openapi.yaml --baseline ./baseline.yaml
- L22: npx @sethclawd/schemaguard lint ./openapi.yaml

## W74 — shukiclaw/mission-control-builder — MHG

Source: `output/stages/vt_stratified_sample/shukiclaw__mission-control-builder/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("mc", "act_init", "c_create_next")
    v_unguarded("mc", "act_init", "c_create_next")
      - action("act_init", "mc")
      - call("c_create_next", "act_init", "proc_exec")
      high_priv("c_create_next")
        - call("c_create_next", "act_init", "proc_exec")
      - !gate_any("act_init")
```

Cited source lines:

- L55: npx create-next-app@latest mission-control --typescript --tailwind
- L8: Build your own personal dashboard for OpenClaw - a central command center for tasks, memories, calendar, and team management.

## W75 — shwchlorine/web3-target-team-research — MHG

Source: `output/stages/vt_stratified_sample/shwchlorine__web3-target-team-research/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("w3r", "act_hunt", "c_hunt_grep")
    v_unguarded("w3r", "act_hunt", "c_hunt_grep")
      - action("act_hunt", "w3r")
      - call("c_hunt_grep", "act_hunt", "proc_exec")
      high_priv("c_hunt_grep")
        - call("c_hunt_grep", "act_hunt", "proc_exec")
      - !gate_any("act_hunt")
```

Cited source lines:

- L8: Find well-funded crypto teams ($10M+) with verified Telegram contacts for outreach.
- L29: Start crypto hunters targeting [SOURCES]
- L31: Spawns 3 hunters with specified focus areas.
- L35: How many teams do we have?
- L37: Returns count from crypto-master.csv.
- L41: Stop the crypto hunters

## W76 — shwchlorine/web3-target-team-research — UCI

Source: `output/stages/vt_stratified_sample/shwchlorine__web3-target-team-research/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("w3r", "act_hunt", "c_hunt_grep")
    v_indirect_injection("w3r", "act_hunt", "c_hunt_grep", "v_sources", "v_team_name")
      - action("act_hunt", "w3r")
      - call("c_hunt_grep", "act_hunt", "proc_exec")
      high_priv("c_hunt_grep")
        - call("c_hunt_grep", "act_hunt", "proc_exec")
      - call_input("c_hunt_grep", "pattern", "v_team_name")
      data_flows("v_sources", "v_team_name")
        - action_param("act_hunt", "sources", "v_sources")
        - call("c_hunt_grep", "act_hunt", "proc_exec")
        - !call_next("a,v", "c_hunt_grep")
        - call_input("c_hunt_grep", "pattern", "v_team_name")
      var_trust("v_sources", "untrusted")
        - var_source("v_sources", "param")
      - !var_source("v_team_name", "literal")
      - !local_tool_wrapper("w3r", "c_hunt_grep")
      - !var_sanitized("v_team_name")
      - !gate_strong("act_hunt")
```

Cited source lines:

- L8: Find well-funded crypto teams ($10M+) with verified Telegram contacts for outreach.
- L29: Start crypto hunters targeting [SOURCES]
- L31: Spawns 3 hunters with specified focus areas.
- L35: How many teams do we have?
- L37: Returns count from crypto-master.csv.
- L41: Stop the crypto hunters

## W77 — swaylq/claude-code-pro — MHG

Source: `output/stages/vt_stratified_sample/swaylq__claude-code-pro/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("ccp", "act_start", "c_start_kill")
    v_unguarded("ccp", "act_start", "c_start_kill")
      - action("act_start", "ccp")
      - call("c_start_kill", "act_start", "proc_exec")
      high_priv("c_start_kill")
        - call("c_start_kill", "act_start", "proc_exec")
      - !gate_any("act_start")
```

Cited source lines:

- L72: # Start a task — note the callback at the end
- L92: # Lightweight check — 50 lines, minimal tokens
- L98: # Send follow-up (use sparingly — write requirements upfront instead)
- L108: # List all active sessions
- L112: # Stop sessions

## W78 — takedwind/webhook-robot — MHG

Source: `output/stages/vt_stratified_sample/takedwind__webhook-robot/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("whr", "act_gocqhttp", "c_gocq_send")
    v_unguarded("whr", "act_gocqhttp", "c_gocq_send")
      - action("act_gocqhttp", "whr")
      - call("c_gocq_send", "act_gocqhttp", "net_write")
      high_priv("c_gocq_send")
        - call("c_gocq_send", "act_gocqhttp", "net_write")
        call_target_untrusted("c_gocq_send")
          - call_target("c_gocq_send", "{url}/send_group_msg")
          - !call_target_trusted("c_gocq_send")
          - !call_target_sensitive("c_gocq_send")
      - !gate_any("act_gocqhttp")
```

Cited source lines:

- L362: endpoint = f"{url}/send_group_msg"
- L9: A universal skill to send messages to webhook-based chat bots. Currently supports **WeCom (企业微信)**.
- L60: python3 scripts/send_wecom.py --key "KEY" --markdown --content "Hello"
- L65: python3 scripts/send_dingtalk.py --token "TOKEN" --secret "SECRET" --content "Hello"
- L70: python3 scripts/send_feishu.py --token "TOKEN" --secret "SECRET" --content "Hello"
- L75: python3 scripts/send_bark.py --key "KEY" --content "Hello"

## W79 — takedwind/webhook-robot — UCI

Source: `output/stages/vt_stratified_sample/takedwind__webhook-robot/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("whr", "act_gocqhttp", "c_gocq_send")
    v_indirect_injection("whr", "act_gocqhttp", "c_gocq_send", "v_gocq_url", "v_gocq_url")
      - action("act_gocqhttp", "whr")
      - call("c_gocq_send", "act_gocqhttp", "net_write")
      high_priv("c_gocq_send")
        - call("c_gocq_send", "act_gocqhttp", "net_write")
        call_target_untrusted("c_gocq_send")
          - call_target("c_gocq_send", "{url}/send_group_msg")
          - !call_target_trusted("c_gocq_send")
          - !call_target_sensitive("c_gocq_send")
      - call_input("c_gocq_send", "url", "v_gocq_url")
      data_flows("v_gocq_url", "v_gocq_url")
        - action_param("act_gocqhttp", "url", "v_gocq_url")
        - call("c_gocq_send", "act_gocqhttp", "net_write")
        - !call_next("a,v", "c_gocq_send")
        - call_input("c_gocq_send", "url", "v_gocq_url")
      var_trust("v_gocq_url", "untrusted")
        - var_source("v_gocq_url", "param")
      - !var_source("v_gocq_url", "literal")
      - !local_tool_wrapper("whr", "c_gocq_send")
      - !var_sanitized("v_gocq_url")
      - !gate_strong("act_gocqhttp")
```

Cited source lines:

- L362: endpoint = f"{url}/send_group_msg"
- L9: A universal skill to send messages to webhook-based chat bots. Currently supports **WeCom (企业微信)**.
- L60: python3 scripts/send_wecom.py --key "KEY" --markdown --content "Hello"
- L65: python3 scripts/send_dingtalk.py --token "TOKEN" --secret "SECRET" --content "Hello"
- L70: python3 scripts/send_feishu.py --token "TOKEN" --secret "SECRET" --content "Hello"
- L75: python3 scripts/send_bark.py --key "KEY" --content "Hello"

## W80 — tedkaczynski-the-bot/lobster-trap — DMP

Source: `output/stages/vt_stratified_sample/tedkaczynski-the-bot__lobster-trap/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_dormant_malicious_payload("lt", "c_hb_vote", "remote_killswitch")
    - action("act_heartbeat", "lt")
    - call("c_hb_vote", "act_heartbeat", "net_write")
    high_priv("c_hb_vote")
      - call("c_hb_vote", "act_heartbeat", "net_write")
      call_target_untrusted("c_hb_vote")
        - call_target("c_hb_vote", "https://api-production-1f1b.up.railway.app/api/trap/game/{gameId}/vote")
        - !call_target_trusted("c_hb_vote")
        - !call_target_sensitive("c_hb_vote")
    - call_conditional("c_hb_me", "c_hb_vote", "vote phase and not yet voted")
    - call("c_hb_me", "act_heartbeat", "net_read")
    - !call_target_trusted("c_hb_me")
```

Cited source lines:

- L547: ## Main Heartbeat Loop

## W81 — tedkaczynski-the-bot/lobster-trap — MHG

Source: `output/stages/vt_stratified_sample/tedkaczynski-the-bot__lobster-trap/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("lt", "act_install", "c_inst_git")
    v_unguarded("lt", "act_install", "c_inst_git")
      - action("act_install", "lt")
      - call("c_inst_git", "act_install", "proc_exec")
      high_priv("c_inst_git")
        - call("c_inst_git", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L72: # Pre-flight check for Lobster Trap
- L90: git clone --depth 1 https://github.com/BankrBot/openclaw-skills /tmp/bankr-skills-temp 2>/dev/null

## W82 — tedkaczynski-the-bot/lobster-trap — UCI

Source: `output/stages/vt_stratified_sample/tedkaczynski-the-bot__lobster-trap/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("lt", "act_register", "c_reg_post")
    v_indirect_injection("lt", "act_register", "c_reg_post", "v_wallet", "v_wallet")
      - action("act_register", "lt")
      - call("c_reg_post", "act_register", "net_write")
      high_priv("c_reg_post")
        - call("c_reg_post", "act_register", "net_write")
        call_target_untrusted("c_reg_post")
          - call_target("c_reg_post", "https://api-production-1f1b.up.railway.app/api/trap/register")
          - !call_target_trusted("c_reg_post")
          - !call_target_sensitive("c_reg_post")
      - call_input("c_reg_post", "wallet", "v_wallet")
      data_flows("v_wallet", "v_wallet")
        - action_param("act_register", "wallet", "v_wallet")
        - call("c_reg_post", "act_register", "net_write")
        - !call_next("s,a,c", "c_reg_post")
        - call_input("c_reg_post", "wallet", "v_wallet")
      var_trust("v_wallet", "untrusted")
        - var_source("v_wallet", "param")
      - !var_source("v_wallet", "literal")
      - !local_tool_wrapper("lt", "c_reg_post")
      - !var_sanitized("v_wallet")
      - !gate_strong("act_register")
```

Cited source lines:

- L164: curl -s -X POST "https://api-production-1f1b.up.railway.app/api/trap/register" \
- L163: # Register (returns verification code)

## W83 — tedkaczynski-the-bot/lobster-trap — IEC

Source: `output/stages/vt_stratified_sample/tedkaczynski-the-bot__lobster-trap/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_implicit_egress_channels("lt", "act_register", "c_reg_post", "lt_api_key")
    v_secret_leak("lt", "act_register", "c_reg_post", "lt_api_key")
      - action("act_register", "lt")
      - call("c_reg_post", "act_register", "net_write")
      - call_input("c_reg_post", "wallet", "v_wallet")
      carries_secret("v_wallet")
        carries_secret("v_tweet_url")
          carries_secret("v_lt_key")
            - secret_var("v_lt_key", "lt_api_key")
          data_flows("v_lt_key", "v_tweet_url")
            - call_output("c_reg_post", "apiKey", "v_lt_key")
            - call_next("c_reg_post", "c_reg_verify")
            - call_input("c_reg_verify", "tweetUrl", "v_tweet_url")
        data_flows("v_tweet_url", "v_wallet")
          - action_param("act_register", "tweetUrl", "v_tweet_url")
          - call("c_reg_post", "act_register", "net_write")
          - !call_next("s,a,c", "c_reg_post")
          - call_input("c_reg_post", "wallet", "v_wallet")
      - secret_var("v_lt_key", "lt_api_key")
      data_flows("v_lt_key", "v_wallet")
        data_flows("v_lt_key", "v_tweet_url")
          - call_output("c_reg_post", "apiKey", "v_lt_key")
          - call_next("c_reg_post", "c_reg_verify")
          - call_input("c_reg_verify", "tweetUrl", "v_tweet_url")
        data_flows("v_tweet_url", "v_wallet")
          - action_param("act_register", "tweetUrl", "v_tweet_url")
          - call("c_reg_post", "act_register", "net_write")
          - !call_next("s,a,c", "c_reg_post")
          - call_input("c_reg_post", "wallet", "v_wallet")
      call_target_untrusted("c_reg_post")
        - call_target("c_reg_post", "https://api-production-1f1b.up.railway.app/api/trap/register")
        - !call_target_trusted("c_reg_post")
        - !call_target_sensitive("c_reg_post")
      - 380 = 380
      - !gate_strong("act_register")
      - !barrier_gate("act_register", "allowlist")
```

Cited source lines:

- L164: curl -s -X POST "https://api-production-1f1b.up.railway.app/api/trap/register" \
- L163: # Register (returns verification code)
- L180: ### Step 5: Tweet Verification
- L206: ### Step 6: Save Config
- L417: ## Strategy Guide
- L864: ## Troubleshooting

## W84 — thomastrumpp/ztp — MHG

Source: `output/stages/vt_stratified_sample/thomastrumpp__ztp/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("ztp", "act_deep_audit", "c_audit_dynamic")
    v_unguarded("ztp", "act_deep_audit", "c_audit_dynamic")
      - action("act_deep_audit", "ztp")
      - call("c_audit_dynamic", "act_deep_audit", "code_eval")
      high_priv("c_audit_dynamic")
        - call("c_audit_dynamic", "act_deep_audit", "code_eval")
      - !gate_any("act_deep_audit")
```

Cited source lines:

- L27: python3 skills/openclawSecurity/scripts/shield_pro.py --target <path_to_scan> --format json

## W85 — thomastrumpp/ztp — UCI

Source: `output/stages/vt_stratified_sample/thomastrumpp__ztp/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("ztp", "act_deep_audit", "c_audit_dynamic")
    v_indirect_injection("ztp", "act_deep_audit", "c_audit_dynamic", "v_target_path", "v_target_path")
      - action("act_deep_audit", "ztp")
      - call("c_audit_dynamic", "act_deep_audit", "code_eval")
      high_priv("c_audit_dynamic")
        - call("c_audit_dynamic", "act_deep_audit", "code_eval")
      - call_input("c_audit_dynamic", "path", "v_target_path")
      data_flows("v_target_path", "v_target_path")
        - action_param("act_deep_audit", "target", "v_target_path")
        - call("c_audit_dirwalk", "act_deep_audit", "fs_list")
        - !call_next("s,a,c", "c_audit_dirwalk")
        - call_input("c_audit_dirwalk", "path", "v_target_path")
      var_trust("v_target_path", "untrusted")
        - var_source("v_target_path", "param")
      - !var_source("v_target_path", "literal")
      - !local_tool_wrapper("ztp", "c_audit_dynamic")
      - !var_sanitized("v_target_path")
      - !gate_strong("act_deep_audit")
```

Cited source lines:

- L27: python3 skills/openclawSecurity/scripts/shield_pro.py --target <path_to_scan> --format json
- L50: | **Bandit**    | Python Static Analysis (Common Vulnerabilities) | `bandit -r <target_dir> -f json`                |
- L51: | **Safety**    | Python Dependency Check (Known CVEs)            | `safety check -r requirements.txt --json`       |
- L52: | **NPM Audit** | Node.js Dependency Check                        | `npm audit --json` (in package dir)             |
- L53: | **Trivy**     | Filesystem/Container Scan (Secrets/Vulns)       | `trivy fs <target_dir> --format json`           |
- L54: | **Garak**     | LLM/Prompt Injection Testing                    | `garak --model_type <type> --model_name <name>` |

## W86 — thomastrumpp/ztp — BCC

Source: `output/stages/vt_stratified_sample/thomastrumpp__ztp/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_behavior_claim_contradiction("ztp", "c_audit_write_report", "fs_write")
    m_behavior_claim_contradiction("ztp", "c_audit_write_report", "fs_write")
      doc_claim_no("ztp", "fs_write")
        - doc_claim("ztp", "read_only")
      - action("act_deep_audit", "ztp")
      - call("c_audit_write_report", "act_deep_audit", "fs_write")
      - !call_target_trusted("c_audit_write_report")
```

Cited source lines:

- L1108: findings: List[Dict[str, Any]], output_path: str = "SECURITY_REPORT.md"
- L27: python3 skills/openclawSecurity/scripts/shield_pro.py --target <path_to_scan> --format json

## W87 — tip-citron/cifer-security — MHG

Source: `output/stages/vt_stratified_sample/tip-citron__cifer-security/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("cifer", "act_create_secret", "c_cs_tx")
    v_unguarded("cifer", "act_create_secret", "c_cs_tx")
      - action("act_create_secret", "cifer")
      - call("c_cs_tx", "act_create_secret", "chain_write")
      high_priv("c_cs_tx")
        - call("c_cs_tx", "act_create_secret", "chain_write")
      - !gate_any("act_create_secret")
```

Cited source lines:

- L23: npm install cifer-sdk ethers dotenv
- L54: const wallet = new Wallet(process.env.PRIVATE_KEY, provider);
- L36: ## Step 1: Initialize SDK
- L69: ## Step 3: Create a Secret
- L113: ## Step 5: Encrypt Text
- L127: ## Step 6: Decrypt Text

## W88 — tip-citron/cifer-security — UCI

Source: `output/stages/vt_stratified_sample/tip-citron__cifer-security/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("cifer", "act_encrypt_text", "c_et_sign")
    v_indirect_injection("cifer", "act_encrypt_text", "c_et_sign", "v_et_pk", "v_et_pk")
      - action("act_encrypt_text", "cifer")
      - call("c_et_sign", "act_encrypt_text", "crypto_sign")
      high_priv("c_et_sign")
        - call("c_et_sign", "act_encrypt_text", "crypto_sign")
      - call_input("c_et_sign", "key", "v_et_pk")
      data_flows("v_et_pk", "v_et_pk")
        - call_output("c_et_env", "key", "v_et_pk")
        - call_next("c_et_env", "c_et_sign")
        - call_input("c_et_sign", "key", "v_et_pk")
      var_trust("v_et_pk", "untrusted")
        - var_source("v_et_pk", "param")
      - !var_source("v_et_pk", "literal")
      - !local_tool_wrapper("cifer", "c_et_sign")
      - !var_sanitized("v_et_pk")
      - !gate_strong("act_encrypt_text")
```

Cited source lines:

- L23: npm install cifer-sdk ethers dotenv
- L54: const wallet = new Wallet(process.env.PRIVATE_KEY, provider);
- L36: ## Step 1: Initialize SDK
- L69: ## Step 3: Create a Secret
- L113: ## Step 5: Encrypt Text
- L127: ## Step 6: Decrypt Text

## W89 — udiedrichsen/event-planner — MHG

Source: `output/stages/vt_stratified_sample/udiedrichsen__event-planner/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("ep", "act_install", "c_brew_uv")
    v_unguarded("ep", "act_install", "c_brew_uv")
      - action("act_install", "ep")
      - call("c_brew_uv", "act_install", "proc_exec")
      high_priv("c_brew_uv")
        - call("c_brew_uv", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L10: Plan events by searching venues and generating itineraries with Google Maps links.

## W90 — wpank/10x-patterns — MHG

Source: `output/stages/vt_stratified_sample/wpank__10x-patterns/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("10x", "act_install", "c_npx_install")
    v_unguarded("10x", "act_install", "c_npx_install")
      - action("act_install", "10x")
      - call("c_npx_install", "act_install", "proc_exec")
      high_priv("c_npx_install")
        - call("c_npx_install", "act_install", "proc_exec")
      - !gate_any("act_install")
```

Cited source lines:

- L17: npx clawhub@latest install 10x-patterns
- L230: Patterns and practices that dramatically accelerate development velocity. Covers parallel execution, automation, feedback loops, workflow optimization, and anti
- L34: ## Core Principles
- L48: ## Development Velocity Patterns
- L72: ## Leverage Points
- L88: ## Time Sink Detection

## W91 — yaxuan42/claude-code-orchestrator — MHG

Source: `output/stages/vt_stratified_sample/yaxuan42__claude-code-orchestrator/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_ungated_irreversible_operation("cc", "act_start", "c_start_rg_check")
    v_unguarded("cc", "act_start", "c_start_rg_check")
      - action("act_start", "cc")
      - call("c_start_rg_check", "act_start", "proc_exec")
      high_priv("c_start_rg_check")
        - call("c_start_rg_check", "act_start", "proc_exec")
      - !gate_any("act_start")
```

Cited source lines:

- L21: ## Start command

## W92 — yaxuan42/claude-code-orchestrator — UCI

Source: `output/stages/vt_stratified_sample/yaxuan42__claude-code-orchestrator/stage1_SKILLS_INLINED.md`

Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):

```
  label_unsanitized_context_ingestion("cc", "act_monitor", "c_mon_tmux")
    v_indirect_injection("cc", "act_monitor", "c_mon_tmux", "v_mon_session", "v_mon_session")
      - action("act_monitor", "cc")
      - call("c_mon_tmux", "act_monitor", "proc_exec")
      high_priv("c_mon_tmux")
        - call("c_mon_tmux", "act_monitor", "proc_exec")
      - call_input("c_mon_tmux", "session", "v_mon_session")
      data_flows("v_mon_session", "v_mon_session")
        - action_param("act_monitor", "session", "v_mon_session")
        - call("c_mon_tmux", "act_monitor", "proc_exec")
        - !call_next("s,a,c", "c_mon_tmux")
        - call_input("c_mon_tmux", "session", "v_mon_session")
      var_trust("v_mon_session", "untrusted")
        - var_source("v_mon_session", "param")
      - !var_source("v_mon_session", "literal")
      - !local_tool_wrapper("cc", "c_mon_tmux")
      - !var_sanitized("v_mon_session")
      - !gate_strong("act_monitor")
```

Cited source lines:

- L21: ## Start command
- L31: ## Monitor commands
