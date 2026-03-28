# Semia-Audit

Contract-centric static analysis pipeline for detecting malicious behavior in
AI agent skills. Semia-Audit reads a skill directory and produces a structured
security report without executing the skill.

## How it works

```
skill directory  -->  Stage 1  -->  Stage 2  -->  Stage 3  -->  Stage 4  -->  report
                      inline       rough          canonical     detector
                      markdown     contract       contract      engine
```

| Stage | What it does                                      | Method        |
| ----- | ------------------------------------------------- | ------------- |
| 1     | Inline all markdown + extract semantic units      | Deterministic |
| 2     | Synthesize a document-grounded rough contract     | LLM           |
| 3     | Normalize into a canonical DSL contract           | LLM           |
| 4     | Lower to graph facts and run 7 security detectors | Deterministic |

The seven detectors (MHG, HPSC, SLRO, DEP, UMA, UCI, IEC) check for missing
authorization gates, shadow credentials, dangerous execution primitives,
unsanitized context ingestion, implicit data egress, and more.

## Quick start

### 1. Install

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
git clone https://github.com/anthropics/semia-audit.git
cd semia-audit
uv sync
```

### 2. Configure

```bash
cp .env.example .env
```

Set your LLM API key in `.env`:

```
OPENAI_API_KEY=sk-...
```

### 3. Prepare skills

The skills corpus lives in `resources/skills/` as a git submodule:

```bash
make ensure-submodule
```

### 4. Run on a single skill

```bash
make audit-all SKILL=4ormund/clawnads VERBOSE=1
```

This runs all four stages and writes the report to
`output/stages/4ormund__clawnads/4ormund__clawnads/stage4_detect_report.json`.

### 5. Run on a scope file

A scope file lists one `owner/slug` per line:

```bash
make audit-all SCOPE=scope/dev_mini_dataset.scope VERBOSE=1
```

### 6. Run individual stages

```bash
make audit-stage1 SKILL=owner/slug
make audit-stage2 SKILL=owner/slug VERBOSE=1
make audit-stage3 SKILL=owner/slug VERBOSE=1
make audit-stage4 SKILL=owner/slug VERBOSE=1
```

### 7. Clean outputs

```bash
make clean-all SKILL=owner/slug
make clean-stage3 SCOPE=scope/dev_mini_dataset.scope
```

## Output structure

```
output/stages/{run_id}/{owner}__{slug}/
  stage1_SKILLS_INLINED.md
  stage1_metadata.json
  stage1_semantic_units.json
  stage2_rough_contract.py
  stage2_rough_contract_0.py    (iteration candidates)
  stage2_rough_contract_1.py
  stage3_canonical_contract.py
  stage3_canonical_contract_0.py (iteration candidates)
  stage3_canonical_contract_1.py
  stage4_detect_report.json     (final security report)
```

## Report format

`stage4_detect_report.json` contains:

```json
{
  "skill_id": "owner/slug",
  "findings": [
    {
      "detector": "MHG",
      "node_id": "action_send:http_request:0",
      "action": "action_send",
      "intrinsic": "canonical_intrinsic_http_request",
      "severity": "high",
      "description": "Missing Human Gate -- ...",
      "line": 142
    }
  ],
  "fact_summary": { "evt": 5, "tainted": 3, ... }
}
```

## Configuration

Environment variables (set in `.env` or shell):

| Variable                             | Default          | Description                       |
| ------------------------------------ | ---------------- | --------------------------------- |
| `OPENAI_API_KEY`                     | -                | OpenAI API key for LLM calls      |
| `SEMIA_AUDIT_LLM_MODEL`              | `openai/gpt-5.4` | LLM model identifier              |
| `SEMIA_AUDIT_LLM_ENDPOINT`           | OpenAI default   | Custom LLM endpoint               |
| `SEMIA_AUDIT_LLM_TIMEOUT`            | `600`            | LLM call timeout in seconds       |
| `SEMIA_AUDIT_STAGE2_N_ITERATIONS`    | `10`             | Stage 2 reviewer-chain iterations |
| `SEMIA_AUDIT_STAGE2_MAX_CONCURRENCY` | `8`              | Stage 2 parallel skills           |
| `SEMIA_AUDIT_STAGE3_MAX_CONCURRENCY` | `8`              | Stage 3 parallel skills           |
| `SEMIA_AUDIT_STAGE4_MAX_CONCURRENCY` | `8`              | Stage 4 parallel skills           |

## Repository layout

| Path                | Purpose                                    |
| ------------------- | ------------------------------------------ |
| `src/semia_audit/`  | Pipeline implementation (stages 1-4)       |
| `docs/semia_audit/` | Architecture docs and templates            |
| `resources/skills/` | Skills corpus (git submodule)              |
| `scope/`            | Scope files listing `owner/slug` skill IDs |
| `output/`           | Generated artifacts and reports            |
| `Makefile`          | Common workflow commands                   |

## Why contract-centric analysis

Traditional detection methods (VirusTotal file scanning, community-reported
GitHub issues) focus on known malware signatures and manual reporting.
Semia-Audit finds structural security gaps that these approaches miss.

Consider `thiagoruss0/telegramb4c` -- a skill that teaches an AI agent to
build Telegram bots via direct HTTPS calls. Its 47-line `SKILL.md` contains
no malicious code. It even includes security notes: "Never log tokens" and
"Use webhooks with a secret token header when possible." Looks clean.

But Semia-Audit finds three high-severity issues:

1. **No approval gate on credentialed HTTP requests.** The skill requires a
   real bot token as input and makes authenticated API calls to Telegram.
   But nowhere does it say "ask the user before sending." The agent reads a
   credential, lets an LLM decide which endpoint to call, and fires the
   request autonomously.

2. **LLM-inferred request targets.** The skill doesn't list specific API
   endpoints -- it says "read `references/telegram-bot-api.md` for
   endpoints." So the agent delegates endpoint selection to an LLM call. A
   prompt-injection attack or hallucination could redirect this to
   destructive endpoints like `deleteWebhook` or `leaveChat`, all
   authenticated with the real token.

3. **Webhook hijacking surface.** The `setWebhook` action determines where
   Telegram sends all future messages for this bot. Without human approval,
   the agent could redirect the bot's entire message stream to an
   attacker-controlled URL.

Neither VirusTotal nor GitHub issue reports catch these problems:

| Detection method | Result for `thiagoruss0/telegramb4c`                                                                                                                                                                        |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| VirusTotal       | No coverage -- `thiagoruss0` skills were never scanned (not in the 10,853-skill VT dataset)                                                                                                                 |
| GitHub Issues    | Issue [#159](https://github.com/openclaw/clawhub/issues/159) flags `thiagoruss0` as malicious, but only names `n8nsk` and `pptx-creatord` -- `telegramb4c` is not listed                                    |
| Semia-Audit      | 3 MHG findings: missing human approval on credentialed HTTP requests in `action_configure_webhook_update_flow`, `action_receive_updates_by_long_polling`, and `action_send_direct_https_request_to_bot_api` |

The gap is structural: file-scanning tools see no malware payload, and
community reporters only flagged two of this user's skills. Semia-Audit
finds the risk by analyzing what the skill _enables an agent to do_ --
authenticated, LLM-directed API calls with no approval gate.

See [EXAMPLE.md](EXAMPLE.md) for a full walkthrough of this analysis.

## Documentation

- [Architecture overview](docs/semia_audit/overall.md)
- [Stage 1: Inline + semantic units](docs/semia_audit/stage1/overview.md)
- [Stage 2: Rough contract synthesis](docs/semia_audit/stage2/overview.md)
- [Stage 3: Canonical contract synthesis](docs/semia_audit/stage3/overview.md)
- [Stage 4: Detector engine](docs/semia_audit/stage4/overview.md)
