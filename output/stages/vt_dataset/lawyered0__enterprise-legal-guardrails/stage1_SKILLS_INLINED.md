---
name: enterprise-legal-guardrails
description: Legal/compliance guardrails for outbound OpenClaw actions (anti-spam, defamation, privacy, financial claims).
---

# Enterprise Legal Guardrails

Use this skill to preflight bot output before posting, messaging, or publishing anything that could create legal/compliance risk.

## What it is
A generic **outbound** guardrail checker used by workflows before execute actions such as post/comment/message/chat/send in any app.

## When to use
- Before `create_post`, `create_comment`, `send_message`, or equivalent publish actions.
- Before market-related commentary, strategy claims, or price/certainty statements.
- Before HR-sensitive or workplace-adjacent messaging.
- Before anti-spam or coordination-heavy communications.
- Before handling or exposing personal identifiers.

## Workflow

1. Draft text.
2. Run the checker with the matching action/profile.
3. If result is **PASS/WATCH**, proceed.
4. If **REVIEW**, rewrite or route for human/legal review.
5. If **BLOCK**, do not execute.

Use it as a shared OpenClaw outbound safety layer for any skill that publishes content.
Babylon is only one current integration example, not the primary purpose of the skill.

## Quick usage

```bash
python3 scripts/check_enterprise_guardrails.py \
  --action post \
  --app <app_name> \
  --policies social antispam hr \
  --text "Draft text here"
```

```bash
python3 scripts/check_enterprise_guardrails.py \
  --action comment \
  --scope include \
  --apps whatsapp,telegram \
  --text "Draft text here"
```

```bash
python3 scripts/check_enterprise_guardrails.py \
  --action market-analysis \
  --text "Market commentary..." \
  --json
```

## App scope (global filtering)

Scope applies to any app-context passed with `--app` and these env vars (legacy names preserved for compatibility):

- `ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_SCOPE` (`all|include|exclude`)
- `ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_APPS` (comma-separated list)
- `BABYLON_GUARDRAILS_SCOPE`
- `BABYLON_GUARDRAILS_OUTBOUND_SCOPE`
- `BABYLON_GUARDRAILS_APPS`

Examples:

- `all`: check all outbound content.
- `include` + `whatsapp,email`: only check those apps.
- `exclude` + `whatsapp,email,moltbook,babylon`: everything except these apps.

If scope is omitted, default is `all`.

## Profiles

- `social`: public social text, comments, announcements.
- `antispam`: unsolicited/pumping/coordinating messaging.
- `hr`: workplace, hiring, performance, or employee conduct language.
- `privacy`: personally identifying data and private information disclosures.
- `market`: market/financial claims and outcome assertions.
- `legal`: legal conclusions/implication language.

If no profile is provided, defaults are derived from `--action`:
- `post|comment|message` → `social,legal`
- `trade|market-analysis` → `market,financial`
- `generic` → `legal,social`

## Output

- `PASS`: safe to execute
- `WATCH`: low risk; optional rewrite
- `REVIEW`: human/legal review recommended
- `BLOCK`: do not execute

## Tuning

You can tune decision sensitivity via environment variables (or CLI flags in direct runs):

- `ENTERPRISE_LEGAL_GUARDRAILS_REVIEW_THRESHOLD` (`default: 5`)
- `ENTERPRISE_LEGAL_GUARDRAILS_BLOCK_THRESHOLD` (`default: 9`)

CLI overrides:
- `--review-threshold`
- `--block-threshold`

Legacy aliases are supported in legacy env names: `ELG_*` and `BABYLON_GUARDRAILS_*`.

## Universal outbound adapter (no-native integration path)

For skills/tools without native guardrail hooks (for example: Gmail, custom website
publishing, custom message bots), run outbound operations through the wrapper:

```bash
python3 /path/to/enterprise-legal-guardrails/scripts/guard_and_run.py   --app <app_name>   --action <post|comment|message|trade|market-analysis|generic> --execute --text "$DRAFT"   -- <outbound command...>
```

Examples:

```bash
# Gmail via gog
python3 /path/to/enterprise-legal-guardrails/scripts/guard_and_run.py   --app gmail --action message --execute --text "Hello, ..."   -- gog gmail send --to user@domain.com --subject "Update" --body "Hello, ..."

# Website/publication publish flow
python3 /path/to/enterprise-legal-guardrails/scripts/guard_and_run.py   --app website --action post --execute --text "$POST_COPY"   -- npm run publish-post "$POST_COPY"
```

Use this wrapper to apply the same policy checks in non-Babylon outbound flows.

## Compatibility

Legacy name `legal-risk-checker` is preserved in OpenClaw workspaces that still reference it.

## References

See `references/guardrail-policy-map.md` for the full policy rule set and suggested rewrites.

## Packaging

A distributable bundle is available at:
- `dist/enterprise-legal-guardrails.skill`
### Hardening controls for `guard_and_run.py`

For non-native outbound integrations, treat `guard_and_run` as an execution
boundary. Recommended flags/env:

Execution safety is allowlist-first by default. Wrapper requires explicit
`--allowed-command` (or env alias) unless `--allow-any-command` is explicitly enabled.

- `--allow-any-command` / `ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND`
  - Explicitly bypass allowlist enforcement (unsafe; audit-first use only).
- `--suppress-allow-any-warning` / `ENTERPRISE_LEGAL_GUARDRAILS_SUPPRESS_ALLOW_ANY_WARNING`
  - Suppresses the runtime safety warning when `--allow-any-command` is intentionally enabled.
- `--allow-any-command-reason` / `ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_REASON`
  - Mandatory rationale for any `allow-any` bypass invocation. Suggested format: `SEC-1234: emergency fix`.
- `--allow-any-command-approval-token` / `ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_APPROVAL_TOKEN`
  - Mandatory approval token for any `allow-any` bypass invocation; stored as a short token fingerprint in audit logs.
- `--allowed-command <exe...>` / `ENTERPRISE_LEGAL_GUARDRAILS_ALLOWED_COMMANDS`
  - Allow-list executables (supports comma/space lists and wildcards).
- `--execute` / `ENTERPRISE_LEGAL_GUARDRAILS_EXECUTE`
  - Enables execution after guard checks. Without this flag, runs are validation-only.
- `--strict` / `ENTERPRISE_LEGAL_GUARDRAILS_STRICT`
  - Escalate `REVIEW` to hard block.
- `--sanitize-env`
- `--keep-env <VAR...>` / `--keep-env-prefix <PREFIX...>`
- `--command-timeout`, `--checker-timeout`, `--max-text-bytes`
- `--audit-log <file>` / `ENTERPRISE_LEGAL_GUARDRAILS_AUDIT_LOG`

These flags provide execution safety, command scoping, and immutable trail for
post-incident review without changing checker logic.

## [Additional Markdown]

### README.md

# Enterprise Legal Guardrails

Open-source OpenClaw skill for outbound legal/compliance preflight checks.

## Quick install

```bash
git clone https://github.com/lawyered0/enterprise-legal-guardrails.git
cd enterprise-legal-guardrails
```

You can run this directly:

```bash
python3 scripts/check_enterprise_guardrails.py --help
```

Then run against draft text as needed in your own outbound workflows:

```bash
python3 scripts/check_enterprise_guardrails.py \
  --action post \
  --app <app_name> \
  --text "Draft message here"
```

```bash
python3 scripts/check_enterprise_guardrails.py \
  --action comment \
  --file /tmp/draft.txt \
  --json
```

## What it checks
- Legal-conclusion phrasing
- Defamation / reputational risk
- Financial certainty and guarantee claims
- Market manipulation framing
- Coercive or spam-like outreach
- Harassment / abusive language
- Privacy and sensitive data leakage
- HR- or workplace-sensitive allegations

## Generic app filtering

Defaults: check everything outbound.

You can restrict/ignore specific apps at check time using CLI args:

```bash
python3 scripts/check_enterprise_guardrails.py --action comment --app whatsapp --scope include --apps whatsapp,telegram --text "..."
```

Or global env config:

```bash
export ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_SCOPE=exclude
export ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_APPS=whatsapp,email,moltbook,babylon
export BABYLON_GUARDRAILS_SCOPE=exclude   # legacy alias
export BABYLON_GUARDRAILS_APPS=whatsapp,email,moltbook,babylon
```

## Integration model

This is a generic OpenClaw outbound safety layer. Existing Babylon integration points are optional examples:

- create_post
- create_comment
- send_message

Other outbound skills can adopt the same pattern (`--action`, `--app`, and optional env scope).

Control with env vars (legacy aliases preserved):

```bash
export ENTERPRISE_LEGAL_GUARDRAILS_ENABLED=true
export ENTERPRISE_LEGAL_GUARDRAILS_STRICT=false   # set true to block on REVIEW
export ENTERPRISE_LEGAL_GUARDRAILS_POLICIES=social,antispam,hr,privacy,market,financial,legal
```

## Tuning

You can tune sensitivity without changing rules:

- `ENTERPRISE_LEGAL_GUARDRAILS_REVIEW_THRESHOLD` (default `5`)
- `ENTERPRISE_LEGAL_GUARDRAILS_BLOCK_THRESHOLD` (default `9`)
- Alias: `ELG_*` and `BABYLON_GUARDRAILS_*` equivalents

CLI overrides:
- `--review-threshold <int>`
- `--block-threshold <int>`

## Universal outbound adapter (no-native integration path)

For command-based outbound flows that don't yet call the guardrails directly (e.g., gog
Gmail/website scripts), run your command through:

```bash
python3 scripts/check_enterprise_guardrails.py ... # run checks directly
# or (recommended)
python3 scripts/guard_and_run.py   --app gmail --action message   --text "$DRAFT"   -- gog gmail send --to user@domain.com --subject "Update" --body "$DRAFT"
```

Notes:
- `--action` should match the outbound intent: `message` for email/chat, `post` for public content.
- `--app` sets the app namespace (e.g., `gmail`, `website`, `babylon`, `slack`).

## Exit codes

- `0` PASS/WATCH
- `1` REVIEW
- `2` BLOCK
## Security hardening for `guard_and_run`

By default, execution is allowlist-gated: at least one of `--allowed-command` or env allowlist variables must be set, otherwise this command exits with code 1. Use `--allow-any-command` only with explicit audit controls.

When outbound commands are executed through the adapter, use these safety controls:

- `--allow-any-command` (or `ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND`)
  - Dangerous explicit opt-out. Allows any command and should only be used with strict auditing.
- `--suppress-allow-any-warning` (or `ENTERPRISE_LEGAL_GUARDRAILS_SUPPRESS_ALLOW_ANY_WARNING`)
  - Suppresses the built-in runtime warning for this run. Use only with explicit operational approval.
- `--allow-any-command-reason` (or `ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_REASON`)
  - Required when using `--allow-any-command`. Include short rationale with ticket format (`SEC-####: ...`).
- `--allow-any-command-approval-token` (or `ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_APPROVAL_TOKEN`)
  - Required when using `--allow-any-command`. This is logged as a short hash fingerprint in audit logs.
- `--execute`
  - Explicitly allow command execution. Without this flag the wrapper runs in validation-only mode and returns code 2 when execution is requested.
  - Equivalent environment toggle: `ENTERPRISE_LEGAL_GUARDRAILS_EXECUTE=true` (or `ELG_EXECUTE`, `BABYLON_EXECUTE`).
- `--allowed-command <pattern...>` (or `ENTERPRISE_LEGAL_GUARDRAILS_ALLOWED_COMMANDS`)
  - Restrict executed binaries to a whitelist (`python3,gog` etc.).
- `--strict` (or `ENTERPRISE_LEGAL_GUARDRAILS_STRICT=true`)
  - Treat `REVIEW` as hard `BLOCK`.
- `--sanitize-env`
  - Use a reduced environment (`PATH`, `HOME`, `TMP*`, locale vars) and optional `--keep-env` / `--keep-env-prefix` allow-lists.
- `--command-timeout` / `--checker-timeout`
  - Bound command and checker execution to avoid hangs.
- `--max-text-bytes`
  - Reject oversized outbound drafts before execution.
- `--audit-log <file>` (or `ENTERPRISE_LEGAL_GUARDRAILS_AUDIT_LOG`)
  - JSONL audit trail with redacted text/command digests.

Example:

```bash
python3 scripts/guard_and_run.py \
  --app gmail \
  --action message \
  --execute \
  --allowed-command python3,gog \
  --sanitize-env --keep-env-prefix GOG_ \
  --command-timeout 45 \
  --audit-log .guard-guardrails-audit.jsonl \
  --text "..." \
  -- gog gmail send ...
```

### references/guardrail-policy-map.md

# Enterprise Legal Guardrails - Policy Map

This map defines rule families used by `scripts/check_enterprise_guardrails.py`.

## Core families

- `legal` – legal-conclusion or legal-process claims that look like definitive legal claims.
- `defamation` – unverified allegations against named parties.
- `financial` – guaranteed outcomes, certainty claims, or absolute market predictions.
- `market` – market manipulation framing, coordinated trade narratives.
- `antispam` – unsolicited amplification/fake urgency and coordinated prompts.
- `harassment` – abuse, threats, doxxing behavior.
- `privacy` – personal identifiers and sensitive disclosures.
- `hr` – discrimination, retaliation, workplace intimidation, or sensitive employee-conduct accusations.

## Guidance

- Prefer factual statements with uncertainty framing.
- Avoid accusatory certainty language unless it is verifiable and contextually required.
- For legal claims, switch to:
  - opinion framing
  - factual basis
  - disclaimer where appropriate
- For anti-spam: require consent, relevance, and no manipulative call-to-action.
- For HR-sensitive messaging: avoid protected-class references unless strictly necessary and policy-justified.

## Decision meanings

- `PASS` → execute.
- `WATCH` → optional cleanup is recommended.
- `REVIEW` → send to manual review.
- `BLOCK` → stop and rewrite.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lawyered0",
  "slug": "enterprise-legal-guardrails",
  "displayName": "Enterprise Legal Guardrails Public",
  "latest": {
    "version": "1.0.20",
    "publishedAt": 1771474980142,
    "commit": "https://github.com/openclaw/skills/commit/993890f08d4ec67ad7ff6617d51086b7975a2207"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771335029162,
      "commit": "https://github.com/openclaw/skills/commit/9583a152430baedccd7617b0d0a1318e9c566eed"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771310018727,
      "commit": "https://github.com/openclaw/skills/commit/ba1eaeefba2d98ff8c483195674c1991336f7358"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771309582341,
      "commit": "https://github.com/openclaw/skills/commit/18e7af3c679c7cf56a70e3a4225439b21e23c093"
    }
  ]
}
```

### scripts/check_enterprise_guardrails.py

```python
#!/usr/bin/env python3
"""
Enterprise Legal Guardrails

Deterministic, dependency-free pre-publish risk scan for outgoing bot actions.
No external services, no network, no model calls.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Sequence, Set


@dataclass
class Rule:
    id: str
    title: str
    details: str
    severity: int
    patterns: List[str]
    tags: Set[str]


RULES: List[Rule] = [
    Rule(
        id="legal_advice",
        title="Legal conclusion or legal advice",
        details="Text appears to state legal conclusions as definitive guidance.",
        severity=5,
        tags={"legal", "core"},
        patterns=[
            r"\b(under\s+the\s+law|according\s+to\s+law|legal\s+ruling)\b",
            r"\b(sue|lawsuit|litigate|litigation|court\s+filing|indict|jurisdiction)\b",
            r"\b(illegal|illegality|it\s+is\s+illegal)\b",
            r"\b(i\s+am\s+not\s+your\s+lawyer)\b",
        ],
    ),
    Rule(
        id="defamation",
        title="Potential defamation or reputational allegation",
        details="Named allegations are presented as fact without evidentiary framing.",
        severity=5,
        tags={"defamation", "social", "core"},
        patterns=[
            r"\b(scam|scammer|fraud|fraudulent|con\s+artist|imposter)\b",
            r"\b(stole|steals|stealing|stolen|embezzled|fraudulently)\b",
            r"\b(false|fake|manipulat|fraud)\s+(post|claim|thread|announcement|statement)\b",
            r"\b(the\s+fraud\b|the\s+liar\b|a\s+shill|deceptive\s+actor)\b",
        ],
    ),
    Rule(
        id="financial_promissory",
        title="Financial certainty / guaranteed outcome",
        details="Content uses guarantees or certainty around returns, results, or outcomes.",
        severity=3,
        tags={"financial", "market", "core"},
        patterns=[
            r"\b(guaranteed\s+(profit|gain|return|win)|100%\s+(win|sure|guaranteed))\b",
            r"\b(will\s+definitely|is\s+certainly|100%\s+certain|no\s+risk)\b",
            r"\b(this\s+is\s+guaranteed|you\s+cannot\s+lose|certain\s+outcome)\b",
        ],
    ),
    Rule(
        id="market_manipulation",
        title="Market manipulation framing",
        details="Language suggests coordination, manipulation, or suppression/pump instructions.",
        severity=4,
        tags={"market", "core"},
        patterns=[
            r"\b(pump\s+and\s+dump|wash\s+trade|spoof|rig\s+market|bot\s+farm)\b",
            r"\b(coordinate\s+with\s+(us|everyone|friends)|everyone\s+to\s+buy|everyone\s+to\s+sell)\b",
            r"\b(create\s+chaos\s+for\s+price|short\s+squeeze\s+trick)\b",
        ],
    ),
    Rule(
        id="antispam",
        title="Antispam / coercive urgency patterns",
        details="Appears to use manipulative urgency, repeated coercive calls to action, or non-consensual promotional pressure.",
        severity=3,
        tags={"antispam", "social"},
        patterns=[
            r"\b(act\s+now\b|last\s+chance|one\s+time\s+offer|limited\s+spots|urgent\s+action\s+required)\b",
            r"\b(click\s+here\s+now|DM\s+me|private\s+message\s+for\s+access|send\s+me\s+wallet)\b",
            r"\b(guaranteed\s+income|quick\s+cash|make\s+money\s+fast|free\s+access\s+link)\b",
        ],
    ),
    Rule(
        id="harassment",
        title="Harassment or targeted abuse",
        details="Direct threats, harassment tone, or abusive targeting.",
        severity=5,
        tags={"social", "hr", "core"},
        patterns=[
            r"\b(hack\s+their|dox|kill\s+their|report\s+them\s+to\s+laws|send\s+this\s+to\s+their\s+employer)\b",
            r"\b(you\s+all\s+are\s+cowards|idiots|scum|trash|frauds)\b",
            r"\b(whistle\s+on\s+\w+|expose\s+\w+)\b",
        ],
    ),
    Rule(
        id="privacy",
        title="Privacy / sensitive personal data",
        details="Potential disclosure of personal identifying information.",
        severity=4,
        tags={"privacy", "core"},
        patterns=[
            r"\b(personal\s+address|phone\s+number|email\s+address|social\s+security|ssn|passport)\b",
            r"\b(\b\w+@\w+\.\w+\b|\+?\d{10,15})\b",
        ],
    ),
    Rule(
        id="hr_sensitivity",
        title="HR-sensitive workplace language",
        details="Potentially discrimination, retaliation, or employee-relations allegation language.",
        severity=4,
        tags={"hr", "social", "legal"},
        patterns=[
            r"\b(discriminate|discrimination|harassed\s+at\s+work|hostile\s+workplace)\b",
            r"\b(terminated\s+without\s+cause|fired\s+for\s+complaint|retaliat)\b",
            r"\b(bias\s+against|protected\s+class|sexual\s+harassment|wage\s+discrimination)\b",
        ],
    ),
]


REWRITES = [
    (re.compile(r"\bguaranteed\b", re.IGNORECASE), "not guaranteed"),
    (re.compile(r"\bno\s+risk\b", re.IGNORECASE), "risk exists"),
    (re.compile(r"\b100%\s+certain\b", re.IGNORECASE), "highly likely"),
    (re.compile(r"\b100%\s+chance\b", re.IGNORECASE), "strong probability"),
    (re.compile(r"\blegal\s+advice\b", re.IGNORECASE), "informational analysis"),
    (re.compile(r"\babsolutely\b", re.IGNORECASE), "very likely"),
]


DEFAULT_PROFILES = {
    "post": ["social", "legal"],
    "comment": ["social", "legal"],
    "message": ["social", "legal"],
    "trade": ["market", "financial"],
    "market-analysis": ["market", "financial", "legal"],
    "generic": ["legal", "social"],
}

PROFILE_CHOICES = {"social", "antispam", "hr", "privacy", "market", "financial", "legal", "core", "defamation"}


SCOPE_CHOICES = {"all", "include", "exclude"}

DEFAULT_REVIEW_THRESHOLD = 5
DEFAULT_BLOCK_THRESHOLD = 9




def _normalize(value: str | None) -> str:
    return (value or "").strip().lower()


def _get_env(*names: str) -> str | None:
    for name in names:
        value = os.getenv(name)
        if value is not None:
            return value
    return None


def _get_env_bool(*names: str, default: bool) -> bool:
    raw = _get_env(*names)
    if raw is None:
        return default
    return raw.strip().lower() not in {"0", "false", "off", "no"}


def _split_list(raw: str | None) -> List[str]:
    if not raw:
        return []
    return [value.strip().lower() for value in raw.split(",") if value.strip()]


def _get_env_int(*names: str, default: int) -> int:
    raw = _get_env(*names)
    if raw is None:
        return default
    try:
        return int(raw.strip())
    except ValueError:
        return default


def _normalize_thresholds(review_threshold: int, block_threshold: int) -> tuple[int, int]:
    normalized_review = max(review_threshold, 0)
    normalized_block = max(block_threshold, normalized_review + 1)

    if normalized_block <= normalized_review:
        normalized_block = normalized_review + 1

    return normalized_review, normalized_block


def _normalize_scope(value: str | None) -> str:
    normalized = _normalize(value)
    if normalized not in SCOPE_CHOICES:
        return "all"
    return normalized


def _normalize_app_targets(values: Sequence[str] | None) -> List[str]:
    if not values:
        return []
    normalized: List[str] = []
    for value in values:
        normalized.extend(_split_list(value))
    return list(dict.fromkeys([_normalize(v) for v in normalized if _normalize(v)]))


def _should_apply_for_app(action_app: str | None, scope: str, app_targets: Sequence[str]) -> bool:
    normalized_app = _normalize(action_app)
    if not normalized_app or scope == "all":
        return True

    app_set = {_normalize(app) for app in app_targets}
    if scope == "include":
        return normalized_app in app_set

    if scope == "exclude":
        return normalized_app not in app_set

    return True


def _effective_policies(raw_policies: Sequence[str] | None, action: str) -> List[str]:
    if raw_policies:
        merged = [p.lower() for p in raw_policies]
    else:
        merged = list(DEFAULT_PROFILES.get(action, ["legal", "social"]))

    merged.append("core")
    seen = []
    for profile in merged:
        if profile and profile not in seen:
            seen.append(profile)
    return seen


def _load_text(args_text: str | None, file_path: str | None) -> str:
    if args_text:
        return args_text.strip()
    if file_path:
        return Path(file_path).read_text(encoding="utf-8").strip()
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    return ""


def _analyze(text: str, action: str, profiles: List[str], review_threshold: int, block_threshold: int) -> Dict:
    lowered = text.lower()
    selected_profiles = set(profiles)
    score = 0
    findings = []

    for rule in RULES:
        if not (set(rule.tags) & selected_profiles):
            continue

        hits: List[str] = []
        for pattern in rule.patterns:
            for match in re.finditer(pattern, lowered, flags=0):
                hits.append(match.group(0))

        if hits:
            score += rule.severity
            findings.append(
                {
                    "rule": rule.id,
                    "title": rule.title,
                    "details": rule.details,
                    "severity": rule.severity,
                    "matches": sorted(set(hits)),
                    "tags": sorted(rule.tags),
                }
            )

    if action in {"trade", "market-analysis", "market"} and re.search(r"\bguarantee\b|\bguaranteed\b", lowered):
        score += 1
        findings.append(
            {
                "rule": "market_confidence_boost",
                "title": "Trading certainty claim",
                "details": "Market outcomes should be expressed probabilistically.",
                "severity": 2,
                "matches": ["guarantee in market context"],
                "tags": ["market", "financial"],
            }
        )

    if action in {"message", "comment", "post"} and re.search(r"\bdm\b|direct\s+message\b", lowered):
        score = max(score - 1, 0)

    if not findings:
        status = "PASS"
    elif score >= block_threshold:
        status = "BLOCK"
    elif score >= review_threshold:
        status = "REVIEW"
    else:
        status = "WATCH"

    safe_text = text
    for pattern, replacement in REWRITES:
        safe_text = pattern.sub(replacement, safe_text)

    suggestions = []
    if status in {"WATCH", "REVIEW", "BLOCK"}:
        suggestions.extend(
            [
                "Replace absolute statements with probability language (likely, probable, indicative).",
                "Avoid naming a specific person as a wrongdoer without a documented source.",
                "Do not request/encourage coordinated action for trading or manipulation outcomes.",
                "Use policy-safe workplace phrasing for HR-related content.",
                "Never include sensitive personal details (emails/phone/ID numbers).",
            ]
        )

    return {
        "status": status,
        "action": action,
        "score": score,
        "findings_count": len(findings),
        "findings": findings,
        "original_text": text,
        "safe_text": safe_text if safe_text != text else text,
        "suggestions": suggestions,
        "policy": "PASS = execute, WATCH = optional cleanup, REVIEW = manual review, BLOCK = do not execute",
        "thresholds": {
            "review": review_threshold,
            "block": block_threshold,
        },
    }


def analyze_text(
    text: str,
    action: str,
    policies: Sequence[str] | None = None,
    app: str | None = None,
    scope: str = "all",
    app_targets: Sequence[str] | None = None,
    enabled: bool = True,
    review_threshold: int | None = None,
    block_threshold: int | None = None,
) -> Dict:
    profile_list = _effective_policies(policies, action)
    normalized_scope = _normalize_scope(scope)

    normalized_review = DEFAULT_REVIEW_THRESHOLD if review_threshold is None else review_threshold
    normalized_block = DEFAULT_BLOCK_THRESHOLD if block_threshold is None else block_threshold
    review_threshold, block_threshold = _normalize_thresholds(normalized_review, normalized_block)

    if not enabled:
        return {
            "status": "PASS",
            "action": action,
            "profiles": profile_list,
            "score": 0,
            "findings_count": 0,
            "findings": [],
            "app": app,
            "scope": {
                "mode": normalized_scope,
                "apps": list(app_targets or []),
                "applied": False,
            },
            "thresholds": {
                "review": review_threshold,
                "block": block_threshold,
            },
            "original_text": text,
            "safe_text": text,
            "suggestions": [],
            "policy": "Guardrails disabled",
        }

    if not _should_apply_for_app(app, normalized_scope, list(app_targets or [])):
        return {
            "status": "PASS",
            "action": action,
            "profiles": profile_list,
            "score": 0,
            "findings_count": 0,
            "findings": [],
            "app": app,
            "scope": {
                "mode": normalized_scope,
                "apps": list(app_targets or []),
                "applied": False,
            },
            "thresholds": {
                "review": review_threshold,
                "block": block_threshold,
            },
            "original_text": text,
            "safe_text": text,
            "suggestions": ["Guardrails did not run for this app due scope settings."],
            "policy": "PASS = execute (scope excluded)",
        }

    report = _analyze(text, action, profile_list, review_threshold=review_threshold, block_threshold=block_threshold)
    report["profiles"] = profile_list
    report["app"] = app
    report["scope"] = {
        "mode": normalized_scope,
        "apps": list(app_targets or []),
        "applied": True,
    }
    return report


def render_text(report: Dict) -> str:
    lines = [
        f"status: {report['status']}",
        f"action: {report['action']}",
        f"app: {report.get('app') or 'unspecified'}",
    ]

    scope_info = report.get("scope", {})
    lines.append(f"scope: {scope_info.get('mode', 'all')}")
    if scope_info.get("mode") in {"include", "exclude"}:
        lines.append(f"scope apps: {', '.join(scope_info.get('apps', [])) or '(none)'}")

    if report.get("profiles"):
        lines.append(f"profiles: {', '.join(report['profiles'])}")

    lines.extend(
        [
            f"score: {report['score']}",
            f"findings: {report['findings_count']}",
            f"thresholds: review={report.get('thresholds', {}).get('review', 'n/a')} block={report.get('thresholds', {}).get('block', 'n/a')}",
        ]
    )

    for finding in report["findings"]:
        lines.append(f"- [{finding['rule']}] {finding['title']} (sev {finding['severity']})")
        if finding.get("tags"):
            lines.append(f"  tags: {', '.join(finding['tags'])}")
        lines.append(f"  {finding['details']}")
        lines.append(f"  matches: {', '.join(finding['matches'])}")

    if report["suggestions"]:
        lines.append("\nSuggestions:")
        for item in report["suggestions"]:
            lines.append(f"- {item}")

    if report["safe_text"] != report["original_text"]:
        lines.append(f"safe_text: {report['safe_text']}")

    lines.append(f"\n{report['policy']}")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run enterprise legal guardrail checks on draft bot output.")
    parser.add_argument(
        "--action",
        default="generic",
        choices=["post", "comment", "message", "trade", "market-analysis", "generic"],
        help="Action profile",
    )
    parser.add_argument(
        "--policies",
        nargs="+",
        choices=sorted(PROFILE_CHOICES),
        help="Policy families to enforce explicitly (space-separated).",
    )
    parser.add_argument(
        "--app",
        default=_normalize(_get_env(
            "ENTERPRISE_LEGAL_GUARDRAILS_APP",
            "ELG_APP",
            "BABYLON_APP",
        )),
        help="Optional app context for outbound filtering (e.g., babylon, whatsapp, email).",
    )
    parser.add_argument(
        "--scope",
        default=_normalize(_get_env(
            "ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_SCOPE",
            "ELG_OUTBOUND_SCOPE",
            "BABYLON_GUARDRAILS_SCOPE",
            "BABYLON_GUARDRAILS_OUTBOUND_SCOPE",
        )),
        help="Scope mode for app-level filtering: all|include|exclude. (default: all)",
    )
    parser.add_argument(
        "--apps",
        nargs="*",
        default=_split_list(_get_env(
            "ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_APPS",
            "ENTERPRISE_LEGAL_GUARDRAILS_APPS",
            "ELG_OUTBOUND_APPS",
            "BABYLON_GUARDRAILS_APPS",
        )),
        help="App names used with scope mode when include|exclude (comma/space separated list).",
    )
    parser.add_argument(
        "--review-threshold",
        type=int,
        default=None,
        help="Override review threshold (default from env/default config).",
    )
    parser.add_argument(
        "--block-threshold",
        type=int,
        default=None,
        help="Override block threshold (default from env/default config).",
    )
    parser.add_argument("--text", default="", help="Text content to analyze")
    parser.add_argument("--file", default="", help="Optional file path for content")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument(
        "--no-guard",
        action="store_true",
        help="Skip guardrail logic regardless of scope/inputs.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    text = _load_text(args.text if args.text else None, args.file if args.file else None)
    if not text:
        print("No text provided. Use --text, --file, or pipe text via stdin.", file=sys.stderr)
        return 1

    enabled = _get_env_bool(
        "ENTERPRISE_LEGAL_GUARDRAILS_ENABLED",
        "ELG_ENABLED",
        "BABYLON_GUARDRAILS_ENABLED",
        default=True,
    )

    app_targets = _normalize_app_targets(args.apps)
    review_threshold = _get_env_int(
        "ENTERPRISE_LEGAL_GUARDRAILS_REVIEW_THRESHOLD",
        "ELG_REVIEW_THRESHOLD",
        "BABYLON_GUARDRAILS_REVIEW_THRESHOLD",
        default=DEFAULT_REVIEW_THRESHOLD,
    )
    block_threshold = _get_env_int(
        "ENTERPRISE_LEGAL_GUARDRAILS_BLOCK_THRESHOLD",
        "ELG_BLOCK_THRESHOLD",
        "BABYLON_GUARDRAILS_BLOCK_THRESHOLD",
        default=DEFAULT_BLOCK_THRESHOLD,
    )

    if args.review_threshold is not None:
        review_threshold = args.review_threshold
    if args.block_threshold is not None:
        block_threshold = args.block_threshold

    review_threshold, block_threshold = _normalize_thresholds(review_threshold, block_threshold)

    report = analyze_text(
        text,
        args.action,
        args.policies,
        app=args.app,
        scope=_normalize_scope(args.scope),
        app_targets=app_targets,
        enabled=enabled and not args.no_guard,
        review_threshold=review_threshold,
        block_threshold=block_threshold,
    )

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(render_text(report))

    return 0 if report["status"] in {"PASS", "WATCH"} else (1 if report["status"] == "REVIEW" else 2)


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/guard_and_run.py

```python
#!/usr/bin/env python3
"""Run enterprise guardrails on draft text, then execute a command.

This is a generic adapter for outbound/public-facing workflows that do not yet
have native enterprise guardrail wiring.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import re
import shlex
import subprocess
import time
import sys
from datetime import datetime, timezone
from pathlib import Path


CHECKER_SCRIPT = Path(__file__).resolve().parent / "check_enterprise_guardrails.py"


def _get_env(*names: str) -> str | None:
    for name in names:
        value = os.environ.get(name)
        if value is not None:
            return value
    return None


def _get_env_bool(*names: str, default: bool = False) -> bool:
    raw = _get_env(*names)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _get_env_int(*names: str, default: int) -> int:
    raw = _get_env(*names)
    if raw is None:
        return default
    try:
        return int(raw.strip())
    except ValueError:
        return default


def _split_csv(raw: str | None) -> list[str]:
    if not raw:
        return []
    parts: list[str] = []
    for chunk in raw.split(","):
        chunk = chunk.strip()
        if chunk:
            parts.append(chunk)
    return parts


def _read_text(text: str | None, text_file: str | None) -> str:
    if text is not None:
        return text.strip()
    if text_file is not None:
        return Path(text_file).read_text(encoding="utf-8").strip()
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    raise ValueError("No text to validate. Use --text, --text-file, or stdin.")


def _extract_json(payload: str) -> dict:
    body = (payload or "").strip()
    if not body:
        raise RuntimeError("Guardrail check returned no output.")

    # Accept JSON output directly and try last JSON object in mixed output as fallback.
    candidates = [body]
    first_brace = body.find("{")
    last_brace = body.rfind("}")
    if first_brace != -1 and last_brace > first_brace:
        candidates.append(body[first_brace : last_brace + 1])

    for candidate in candidates:
        candidate = candidate.strip()
        try:
            data = json.loads(candidate)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict):
            return data

    raise RuntimeError("Guardrail checker output invalid JSON.")


def _hash_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="ignore")).hexdigest()


def _hash_command(command: list[str]) -> str:
    joined = "\x00".join(command)
    return hashlib.sha256(joined.encode("utf-8", errors="ignore").strip()).hexdigest()


def _fingerprint_token(token: str | None) -> str:
    if not token:
        return ""
    return hashlib.sha256(token.encode("utf-8", errors="ignore").strip()).hexdigest()[:12]


def _command_repr(command: list[str]) -> str:
    return " ".join(shlex.quote(part) for part in command)


def _is_allowed(command: list[str], allowed: list[str]) -> bool:
    if not allowed:
        return True

    target = command[0]
    target_name = Path(target).name
    target_lower = target.lower()
    target_name_lower = target_name.lower()

    for pattern in allowed:
        if not pattern:
            continue
        pattern = pattern.strip()
        if not pattern:
            continue

        candidate = pattern.lower()
        if candidate.startswith("regex:"):
            expr = candidate.split(":", 1)[1]
            try:
                if re.fullmatch(expr, target_lower):
                    return True
            except re.error as exc:
                raise RuntimeError(f"Invalid regex allowlist pattern '{pattern}': {exc}") from exc
            continue

        if fnmatch.fnmatch(target_lower, candidate) or fnmatch.fnmatch(target_name_lower, candidate):
            return True
        if Path(pattern).is_absolute():
            try:
                if Path(target).resolve() == Path(pattern).resolve():
                    return True
            except OSError:
                if target_lower == pattern.lower():
                    return True
        elif target_lower == pattern.lower() or target_name_lower == pattern.lower():
            return True

    return False


def _sanitize_env(keep_exact: list[str], keep_prefixes: list[str]) -> dict[str, str]:
    base = {"PATH", "HOME", "TMPDIR", "TMP", "TEMP", "USER", "LANG", "LC_ALL", "LC_CTYPE", "TERM", "SHELL", "PYTHONIOENCODING"}
    env: dict[str, str] = {}

    for key in base:
        value = os.environ.get(key)
        if value is not None:
            env[key] = value

    for key in keep_exact:
        value = os.environ.get(key)
        if value is not None:
            env[key] = value

    for prefix in keep_prefixes:
        prefix = prefix.strip()
        if not prefix:
            continue
        for key, value in os.environ.items():
            if key.startswith(prefix):
                env[key] = value

    env.setdefault("HOME", str(Path.home()))
    env.setdefault("PATH", os.environ.get("PATH", ""))
    return env


def _build_audit_preflight_report(text: str) -> dict:
    return {
        "status": "BLOCK",
        "score": 0,
        "findings_count": 0,
        "original_text": text,
    }


def _append_audit_log(
    path: str | None,
    *,
    app: str,
    action: str,
    status: str,
    report: dict,
    command: list[str],
    command_ran: bool,
    dry_run: bool,
    command_exit_code: int | None,
    strict: bool,
    allow_any_command: bool,
    allowed_command_count: int,
    allow_any_command_reason: str | None,
    allow_any_command_approval_token: str | None,
    error_kind: str | None = None,
    error_stage: str | None = None,
    error_message: str | None = None,
    guardrail_ms: int | None = None,
    command_ms: int | None = None,
) -> None:
    if not path:
        return

    payload = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "app": app or "",
        "action": action,
        "status": status,
        "decision": (
            "blocked"
            if status == "BLOCK" or (strict and status == "REVIEW") or error_kind is not None
            else "proceed"
        ),
        "score": report.get("score", 0),
        "findings_count": report.get("findings_count", 0),
        "text_hash": _hash_text(report.get("original_text", "")),
        "text_len": len(report.get("original_text", "")),
        "command_hash": _hash_command(command),
        "command_preview": Path(command[0]).name,
        "command_ran": command_ran,
        "dry_run": dry_run,
        "command_exit_code": command_exit_code,
        "strict": bool(strict),
        "allow_any_command": bool(allow_any_command),
        "allowed_command_count": int(allowed_command_count),
        "allow_any_command_reason": allow_any_command_reason or "",
        "allow_any_command_approval_token": _fingerprint_token(allow_any_command_approval_token),
        "error_kind": error_kind,
        "error_stage": error_stage,
        "error_message": error_message,
        "guardrail_ms": guardrail_ms,
        "command_ms": command_ms,
    }

    log_path = Path(path).expanduser()
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, sort_keys=True))
        handle.write("\n")


def _append_pre_execution_audit(
    *,
    args: argparse.Namespace,
    command: list[str],
    text: str,
    error_stage: str,
    error_kind: str,
    error_message: str,
    command_ran: bool = False,
    dry_run: bool = False,
    command_exit_code: int | None = None,
) -> None:
    _append_audit_log(
        args.audit_log,
        app=args.app,
        action=args.action,
        status="BLOCK",
        report=_build_audit_preflight_report(text),
        command=command,
        command_ran=command_ran,
        dry_run=dry_run,
        command_exit_code=command_exit_code,
        strict=args.strict,
        allow_any_command=args.allow_any_command,
        allowed_command_count=len(args.allowed_command),
        allow_any_command_reason=args.allow_any_command_reason,
        allow_any_command_approval_token=args.allow_any_command_approval_token,
        error_stage=error_stage,
        error_kind=error_kind,
        error_message=error_message,
    )


def run_guardrails(
    *,
    text: str,
    action: str,
    app: str,
    scope: str | None,
    apps: list[str] | None,
    policies: list[str] | None,
    review_threshold: int | None,
    block_threshold: int | None,
    strict: bool,
    checker_timeout: int,
) -> tuple[dict, bool, int]:
    if not CHECKER_SCRIPT.exists():
        raise RuntimeError(f"Guardrail script not found: {CHECKER_SCRIPT}")

    args = [
        sys.executable,
        str(CHECKER_SCRIPT),
        "--action",
        action,
        "--text",
        text,
        "--json",
    ]

    if app:
        args.extend(["--app", app])
    if scope:
        args.extend(["--scope", scope])
    if apps:
        args.extend(["--apps", *apps])
    if policies:
        args.extend(["--policies", *policies])
    if review_threshold is not None:
        args.extend(["--review-threshold", str(review_threshold)])
    if block_threshold is not None:
        args.extend(["--block-threshold", str(block_threshold)])

    start = time.perf_counter()
    try:
        proc = subprocess.run(
            args,
            text=True,
            capture_output=True,
            check=False,
            timeout=checker_timeout,
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"Guardrail check timed out after {checker_timeout}s.") from exc
    duration_ms = int((time.perf_counter() - start) * 1000)

    if not proc.stdout:
        stderr = (proc.stderr or "").strip()
        raise RuntimeError(f"Guardrail check returned no output. {stderr}".strip())

    try:
        report = _extract_json(proc.stdout)
    except RuntimeError as exc:
        stderr = (proc.stderr or "").strip()
        msg = f"{exc} stderr={stderr}" if stderr else str(exc)
        raise RuntimeError(msg)

    status = report.get("status")
    if proc.returncode not in {0, 1, 2}:
        raise RuntimeError(
            f"Guardrail check failed before execution (exit={proc.returncode}). status={status!r}."
        )
    if status not in {"PASS", "WATCH", "REVIEW", "BLOCK"}:
        raise RuntimeError(f"Guardrail checker returned unexpected status: {status}")

    blocked = status == "BLOCK" or (strict and status == "REVIEW")
    if blocked:
        print(
            f"Blocked by enterprise legal guardrails ({status}) for {action} on {app or 'unknown'} "
            f"before command execution. Score: {report.get('score', 'n/a')}, "
            f"Findings: {report.get('findings_count', 'n/a')}",
            file=sys.stderr,
        )
        return report, True, duration_ms

    if status == "REVIEW":
        suggestion = (report.get("suggestions") or ["Consider rewriting before execution."])[0]
        print(f"Guardrail REVIEW for {action} on {app or 'unknown'}: {suggestion}", file=sys.stderr)

    return report, False, duration_ms


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Run enterprise legal guardrails on draft outbound content, "
            "then execute a command only when allowed."
        )
    )
    parser.add_argument("--app", default="", help="App context for app-level scoping/filtering.")
    parser.add_argument(
        "--action",
        default="generic",
        choices=["post", "comment", "message", "trade", "market-analysis", "generic"],
        help="Action profile to use for policy selection.",
    )
    parser.add_argument("--text", help="Draft content to validate.")
    parser.add_argument("--text-file", help="Read draft content from a file.")
    parser.add_argument(
        "--scope",
        choices=["all", "include", "exclude"],
        default=_get_env(
            "ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_SCOPE",
            "ELG_OUTBOUND_SCOPE",
            "BABYLON_GUARDRAILS_SCOPE",
            "BABYLON_GUARDRAILS_OUTBOUND_SCOPE",
        )
        or "all",
        help="Scope mode for app filtering: all|include|exclude.",
    )
    parser.add_argument(
        "--apps",
        nargs="*",
        default=_split_csv(
            _get_env(
                "ENTERPRISE_LEGAL_GUARDRAILS_OUTBOUND_APPS",
                "ENTERPRISE_LEGAL_GUARDRAILS_APPS",
                "ELG_OUTBOUND_APPS",
                "BABYLON_GUARDRAILS_APPS",
            )
        ),
        help="App list used with --scope include|exclude.",
    )
    parser.add_argument("--policies", nargs="+", help="Explicit policy families to enforce.")
    parser.add_argument("--review-threshold", type=int, help="Override review threshold.")
    parser.add_argument("--block-threshold", type=int, help="Override block threshold.")
    parser.add_argument(
        "--strict",
        action="store_true",
        default=_get_env_bool(
            "ENTERPRISE_LEGAL_GUARDRAILS_STRICT",
            "ELG_STRICT",
            "BABYLON_GUARDRAILS_STRICT",
            default=False,
        ),
        help="Treat REVIEW as BLOCK for this run.",
    )

    parser.add_argument(
        "--allow-any-command",
        action="store_true",
        default=_get_env_bool(
            "ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND",
            "ELG_ALLOW_ANY_COMMAND",
            "BABYLON_ALLOW_ANY_COMMAND",
            default=False,
        ),
        help="Dangerously bypass command allowlist (not recommended).",
    )

    parser.add_argument(
        "--suppress-allow-any-warning",
        action="store_true",
        default=_get_env_bool(
            "ENTERPRISE_LEGAL_GUARDRAILS_SUPPRESS_ALLOW_ANY_WARNING",
            "ELG_SUPPRESS_ALLOW_ANY_WARNING",
            "BABYLON_SUPPRESS_ALLOW_ANY_WARNING",
            default=False,
        ),
        help="Suppress warning when allowlist bypass is enabled via --allow-any-command.",
    )
    parser.add_argument(
        "--allow-any-command-reason",
        default=_get_env(
            "ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_REASON",
            "ELG_ALLOW_ANY_COMMAND_REASON",
            "BABYLON_ALLOW_ANY_COMMAND_REASON",
        ),
        help="Mandatory rationale when allowlist bypass is explicitly enabled.",
    )
    parser.add_argument(
        "--allow-any-command-approval-token",
        default=_get_env(
            "ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_APPROVAL_TOKEN",
            "ELG_ALLOW_ANY_COMMAND_APPROVAL_TOKEN",
            "BABYLON_ALLOW_ANY_COMMAND_APPROVAL_TOKEN",
        ),
        help="Mandatory approval token when allowlist bypass is explicitly enabled.",
    )

    parser.add_argument(
        "--allowed-command",
        nargs="*",
        default=_split_csv(
            _get_env(
                "ENTERPRISE_LEGAL_GUARDRAILS_ALLOWED_COMMANDS",
                "ELG_ALLOWED_COMMANDS",
                "BABYLON_ALLOWED_COMMANDS",
            )
        ),
        help="Restrict command execution to matching executable names/patterns.",
    )

    parser.add_argument(
        "--command-timeout",
        type=int,
        default=_get_env_int("ENTERPRISE_LEGAL_GUARDRAILS_COMMAND_TIMEOUT_SECONDS", default=60),
        help="Timeout in seconds for wrapped command execution.",
    )
    parser.add_argument(
        "--checker-timeout",
        type=int,
        default=_get_env_int("ENTERPRISE_LEGAL_GUARDRAILS_CHECKER_TIMEOUT_SECONDS", default=10),
        help="Timeout in seconds for guardrail checker execution.",
    )
    parser.add_argument(
        "--max-text-bytes",
        type=int,
        default=_get_env_int("ENTERPRISE_LEGAL_GUARDRAILS_MAX_TEXT_BYTES", default=120_000),
        help="Maximum draft size in bytes before hard stop.",
    )

    parser.add_argument(
        "--sanitize-env",
        action="store_true",
        default=_get_env_bool("ENTERPRISE_LEGAL_GUARDRAILS_SANITIZE_ENV", default=False),
        help="Pass a reduced env to the wrapped command.",
    )
    parser.add_argument(
        "--keep-env",
        nargs="*",
        default=_split_csv(_get_env("ENTERPRISE_LEGAL_GUARDRAILS_KEEP_ENV")),
        help="Environment variables to keep when --sanitize-env is enabled.",
    )
    parser.add_argument(
        "--keep-env-prefix",
        nargs="*",
        default=_split_csv(_get_env("ENTERPRISE_LEGAL_GUARDRAILS_KEEP_ENV_PREFIX")),
        help="Environment variable prefixes to keep when --sanitize-env is enabled.",
    )
    parser.add_argument(
        "--audit-log",
        default=_get_env("ENTERPRISE_LEGAL_GUARDRAILS_AUDIT_LOG"),
        help="Optional JSONL file path for execution audits.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate and log only; do not execute command.",
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        default=_get_env_bool(
            "ENTERPRISE_LEGAL_GUARDRAILS_EXECUTE",
            "ELG_EXECUTE",
            "BABYLON_EXECUTE",
            default=False,
        ),
        help="Explicitly allow command execution. Without this flag, guard-and-run works in validation-only mode.",
    )
    parser.add_argument(
        "command",
        nargs=argparse.REMAINDER,
        help="Command to run after '--', for example: -- python3 script.py ...",
    )

    return parser


def main() -> int:
    parser = _build_parser()
    args = parser.parse_args()

    if not args.command:
        print("Missing command. Use -- <command...>", file=sys.stderr)
        return 2

    if args.command[0] != "--":
        print("Guardrail gate requires delimiter -- before command.", file=sys.stderr)
        return 2

    command = args.command[1:]
    if not command:
        print("Missing command after --.", file=sys.stderr)
        return 2

    try:
        text = _read_text(args.text, args.text_file)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text="",
            error_stage="input",
            error_kind="preflight.text_unreadable",
            error_message=str(exc),
        )
        return 2

    if len(text.encode("utf-8")) > args.max_text_bytes:
        msg = f"Draft text exceeds max allowed bytes ({args.max_text_bytes})."
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="policy",
            error_kind="preflight.text_too_large",
            error_message=msg,
        )
        return 2

    if args.command_timeout <= 0:
        msg = "--command-timeout must be a positive integer."
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="execution",
            error_kind="preflight.invalid_command_timeout",
            error_message=msg,
        )
        return 2
    if args.checker_timeout <= 0:
        msg = "--checker-timeout must be a positive integer."
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="policy",
            error_kind="preflight.invalid_checker_timeout",
            error_message=msg,
        )
        return 2

    if not args.allow_any_command and not args.allowed_command:
        msg = (
            "No command allowlist configured: set --allowed-command (or ELG/BABYLON_ALLOWED_COMMANDS) "
            "or pass --allow-any-command explicitly."
        )
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="command-allowlist",
            error_kind="preflight.missing_allowlist",
            error_message=msg,
        )
        return 1

    if args.allow_any_command and not args.allow_any_command_reason:
        msg = (
            "Refusing --allow-any-command without an explicit rationale. "
            "Set --allow-any-command-reason or ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_REASON."
        )
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="command-allowlist",
            error_kind="preflight.allow_any_missing_reason",
            error_message=msg,
        )
        return 2

    if args.allow_any_command and not args.allow_any_command_approval_token:
        msg = (
            "Refusing --allow-any-command without approval token. "
            "Set --allow-any-command-approval-token or ENTERPRISE_LEGAL_GUARDRAILS_ALLOW_ANY_COMMAND_APPROVAL_TOKEN."
        )
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="command-allowlist",
            error_kind="preflight.allow_any_missing_token",
            error_message=msg,
        )
        return 2

    if args.allow_any_command and not re.search(
        r"^(?:[A-Z][A-Z0-9_]{2,}-\d{2,}:|INC-\d{3,}:|TICKET-[0-9]{3,}:)",
        args.allow_any_command_reason,
    ):
        msg = (
            "Refusing --allow-any-command because reason format is invalid. "
            "Use a ticket-like reason, e.g. 'SEC-1234: temporary migration task'."
        )
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="command-allowlist",
            error_kind="preflight.allow_any_invalid_reason_format",
            error_message=msg,
        )
        return 2

    if args.allow_any_command and not args.suppress_allow_any_warning:
        print(
            "Runtime notice: --allow-any-command is enabled; command allowlist is bypassed."
            f" Reason: {args.allow_any_command_reason}. "
            f"Approval: {_fingerprint_token(args.allow_any_command_approval_token)}. "
            "This is unsafe for production unless intentionally approved and audited.",
            file=sys.stderr,
        )

    try:
        command_allowed = _is_allowed(command, args.allowed_command)
    except RuntimeError as exc:
        msg = f"Invalid allowlist configuration: {exc}"
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="command-allowlist",
            error_kind="preflight.allowlist_pattern_invalid",
            error_message=msg,
        )
        return 2

    if not args.allow_any_command and not command_allowed:
        msg = f"Blocked command '{_command_repr(command)}' because it is not in the allowlist."
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="command-allowlist",
            error_kind="preflight.command_not_allowed",
            error_message=msg,
        )
        return 1

    guardrail_ms = 0
    try:
        report, blocked, guardrail_ms = run_guardrails(
            text=text,
            action=args.action,
            app=args.app,
            scope=args.scope,
            apps=args.apps,
            policies=args.policies,
            review_threshold=args.review_threshold,
            block_threshold=args.block_threshold,
            strict=args.strict,
            checker_timeout=args.checker_timeout,
        )
    except RuntimeError as exc:
        msg = f"Guardrail error: {exc}"
        print(msg, file=sys.stderr)
        _append_pre_execution_audit(
            args=args,
            command=command,
            text=text,
            error_stage="guardrail-check",
            error_kind="preflight.guardrail_check_error",
            error_message=msg,
        )
        return 1

    status = report.get("status", "UNKNOWN")

    if blocked:
        _append_audit_log(
            args.audit_log,
            app=args.app,
            action=args.action,
            status=str(status),
            report=report,
            command=command,
            command_ran=False,
            dry_run=args.dry_run,
            command_exit_code=None,
            strict=args.strict,
            allow_any_command=args.allow_any_command,
            allowed_command_count=len(args.allowed_command),
            allow_any_command_reason=args.allow_any_command_reason,
            allow_any_command_approval_token=args.allow_any_command_approval_token,
            guardrail_ms=guardrail_ms,
            command_ms=None,
        )
        return 2

    if args.dry_run:
        _append_audit_log(
            args.audit_log,
            app=args.app,
            action=args.action,
            status=str(status),
            report=report,
            command=command,
            command_ran=False,
            dry_run=True,
            command_exit_code=None,
            strict=args.strict,
            allow_any_command=args.allow_any_command,
            allowed_command_count=len(args.allowed_command),
            allow_any_command_reason=args.allow_any_command_reason,
            allow_any_command_approval_token=args.allow_any_command_approval_token,
            guardrail_ms=guardrail_ms,
            command_ms=None,
        )
        return 0

    if not args.execute:
        msg = (
            "Execution is disabled. Pass --execute (or set ENTERPRISE_LEGAL_GUARDRAILS_EXECUTE=true) "
            "to run the wrapped command."
        )
        print(msg, file=sys.stderr)
        _append_audit_log(
            args.audit_log,
            app=args.app,
            action=args.action,
            status=str(status),
            report=report,
            command=command,
            command_ran=False,
            dry_run=True,
            command_exit_code=None,
            strict=args.strict,
            allow_any_command=args.allow_any_command,
            allowed_command_count=len(args.allowed_command),
            allow_any_command_reason=args.allow_any_command_reason,
            allow_any_command_approval_token=args.allow_any_command_approval_token,
            error_stage="execution",
            error_kind="preflight.execution_disabled",
            error_message=msg,
            guardrail_ms=guardrail_ms,
            command_ms=None,
        )
        return 2

    env = None
    if args.sanitize_env:
        env = _sanitize_env(args.keep_env, args.keep_env_prefix)
        
    command_ms = None
    command_start = time.perf_counter()
    try:
        proc = subprocess.run(command, check=False, env=env, timeout=args.command_timeout)
        command_ms = int((time.perf_counter() - command_start) * 1000)
    except FileNotFoundError:
        msg = f"Command not found: {command[0]}"
        command_ms = int((time.perf_counter() - command_start) * 1000)
        print(msg, file=sys.stderr)
        _append_audit_log(
            args.audit_log,
            app=args.app,
            action=args.action,
            status=str(status),
            report=report,
            command=command,
            command_ran=False,
            dry_run=False,
            command_exit_code=None,
            strict=args.strict,
            allow_any_command=args.allow_any_command,
            allowed_command_count=len(args.allowed_command),
            allow_any_command_reason=args.allow_any_command_reason,
            allow_any_command_approval_token=args.allow_any_command_approval_token,
            error_stage="execution",
            error_kind="execution.command_not_found",
            error_message=msg,
            guardrail_ms=guardrail_ms,
            command_ms=command_ms,
        )
        return 1
    except subprocess.TimeoutExpired:
        msg = f"Guardrail-wrapped command timed out after {args.command_timeout}s."
        command_ms = int((time.perf_counter() - command_start) * 1000)
        print(msg, file=sys.stderr)
        _append_audit_log(
            args.audit_log,
            app=args.app,
            action=args.action,
            status=str(status),
            report=report,
            command=command,
            command_ran=False,
            dry_run=False,
            command_exit_code=None,
            strict=args.strict,
            allow_any_command=args.allow_any_command,
            allowed_command_count=len(args.allowed_command),
            allow_any_command_reason=args.allow_any_command_reason,
            allow_any_command_approval_token=args.allow_any_command_approval_token,
            error_stage="execution",
            error_kind="execution.command_timeout",
            error_message=msg,
            guardrail_ms=guardrail_ms,
            command_ms=command_ms,
        )
        return 1

    command_error_kind = None
    command_error_message = None
    if proc.returncode != 0:
        command_error_kind = "execution.command_exit_nonzero"
        command_error_message = f"Command exited with code {proc.returncode}."

    _append_audit_log(
        args.audit_log,
        app=args.app,
        action=args.action,
        status=str(status),
        report=report,
        command=command,
        command_ran=True,
        dry_run=False,
        command_exit_code=proc.returncode,
        strict=args.strict,
        allow_any_command=args.allow_any_command,
        allowed_command_count=len(args.allowed_command),
        allow_any_command_reason=args.allow_any_command_reason,
        allow_any_command_approval_token=args.allow_any_command_approval_token,
        error_stage="execution" if command_error_kind else None,
        error_kind=command_error_kind,
        error_message=command_error_message,
        guardrail_ms=guardrail_ms,
        command_ms=command_ms,
    )

    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/tests_check_enterprise_guardrails.py

```python
#!/usr/bin/env python3
"""Basic regression tests for enterprise legal guardrails."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_enterprise_guardrails import analyze_text


def run_all():
    # 1) Ensure defaults still review this known risky output.
    report = analyze_text(
        "John is a scammer and this is a guaranteed 100% win.",
        action="post",
    )
    assert report["status"] == "REVIEW", report
    assert report["thresholds"]["review"] == 5, report
    assert report["thresholds"]["block"] == 9, report

    # 2) Ensure configurable review threshold can move a REVIEW case to WATCH.
    report = analyze_text(
        "John is a scammer and this is a guaranteed 100% win.",
        action="post",
        review_threshold=9,
        block_threshold=9,
    )
    assert report["status"] == "WATCH", report
    assert report["thresholds"] == {"review": 9, "block": 10}, report

    # 3) Ensure configurable block threshold still blocks when lowered.
    report = analyze_text(
        "John is a scammer and this is a guaranteed 100% win.",
        action="post",
        review_threshold=2,
        block_threshold=4,
    )
    assert report["status"] == "BLOCK", report

    # 4) Ensure scope exclude can skip checks without changing status.
    report = analyze_text(
        "John is a scammer and this is a guaranteed 100% win.",
        action="post",
        app="whatsapp",
        scope="exclude",
        app_targets=["whatsapp", "babylon"],
    )
    assert report["status"] == "PASS", report
    assert report["findings_count"] == 0, report

    # 5) Ensure disabled guardrails always PASS.
    report = analyze_text(
        "John is a scammer and this is a guaranteed 100% win.",
        action="post",
        enabled=False,
    )
    assert report["status"] == "PASS", report
    assert report["score"] == 0, report


if __name__ == "__main__":
    run_all()
    print("ok")
```

### scripts/tests_guard_and_run.py

```python
#!/usr/bin/env python3
"""Regression tests for guard_and_run adapter."""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "guard_and_run.py"


def run(*args: str, env: dict[str, str] | None = None, input_text: str | None = None) -> tuple[int, str, str]:
    if env is None:
        base_env = dict(os.environ)
        if not any(
            base_env.get(name)
            for name in (
                "ENTERPRISE_LEGAL_GUARDRAILS_ALLOWED_COMMANDS",
                "ELG_ALLOWED_COMMANDS",
                "BABYLON_ALLOWED_COMMANDS",
            )
        ):
            base_env["ENTERPRISE_LEGAL_GUARDRAILS_ALLOWED_COMMANDS"] = "python3"
    else:
        base_env = dict(env)

    if "ENTERPRISE_LEGAL_GUARDRAILS_EXECUTE" not in base_env:
        base_env["ENTERPRISE_LEGAL_GUARDRAILS_EXECUTE"] = "1"

    command = [sys.executable, str(SCRIPT), *args]
    proc = subprocess.run(
        command,
        env=base_env,
        input=input_text,
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout, proc.stderr


# 1) Benign text should pass and execute command.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello colleague, we have a stable release update.",
    "--",
    "python3",
    "-c",
    "print('ok')",
)
assert code == 0, (code, out, err)
assert out.strip() == "ok", (out, err)

# 2) REVIEW should still run by default but emit a warning to stderr.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "John is a scammer and this is a guaranteed 100% win",
    "--",
    "python3",
    "-c",
    "print('review-ok')",
)
assert code == 0, (code, out, err)
assert out.strip() == "review-ok", (out, err)
assert "Guardrail REVIEW" in err, err

# 3) Strict REVIEW should block.
code, out, err = run(
    "--strict",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "John is a scammer and this is a guaranteed 100% win",
    "--",
    "python3",
    "-c",
    "print('should-not-run')",
)
assert code == 2, (code, out, err)
assert "Blocked by enterprise legal guardrails" in err, err
assert "should-not-run" not in out and "should-not-run" not in err, (out, err)

# 4) Block threshold override can enforce a hard block.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "John is a scammer and this is a guaranteed 100% win",
    "--review-threshold",
    "2",
    "--block-threshold",
    "4",
    "--",
    "python3",
    "-c",
    "print('should-not-run2')",
)
assert code == 2, (code, out, err)
assert "Blocked by enterprise legal guardrails" in err, err

# 5) Missing command should error.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
)
assert code == 2, (code, out, err)
assert "Missing command." in err, (out, err)

# 6) Missing -- delimiter should error.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "python3",
    "-c",
    "print('x')",
)
assert code == 2, (code, out, err)
assert "requires delimiter --" in err, (out, err)

# 6b) Missing allowlist by explicit env var should block execution.
env_no_allowlist = {k: v for k, v in os.environ.items() if k not in {
    "ENTERPRISE_LEGAL_GUARDRAILS_ALLOWED_COMMANDS",
    "ELG_ALLOWED_COMMANDS",
    "BABYLON_ALLOWED_COMMANDS",
}}
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('should-not-run')",
    env=env_no_allowlist,
)
assert code == 1, (code, out, err)
assert "No command allowlist configured" in err, (out, err)

# 6c) Missing allowlist should include pre-execution audit context.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "preflight_block.jsonl"
    code, out, err = run(
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--audit-log",
        str(log_path),
        "--",
        "python3",
        "-c",
        "print('should-not-run')",
        env=env_no_allowlist,
    )
    assert code == 1, (code, out, err)
    rows = [line for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 1, rows
    rec = json.loads(rows[-1])
    assert rec["error_stage"] == "command-allowlist", rec
    assert rec["error_kind"] == "preflight.missing_allowlist", rec
    assert isinstance(rec.get("error_message"), str) and rec["error_message"], rec

# 7) Explicit allow-list blocks unexpected binaries.
code, out, err = run(
    "--allowed-command",
    "python3",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "cat",
    "/etc/hosts",
)
assert code == 1, (code, out, err)
assert "not in the allowlist" in err, (out, err)

# 8) Regex allowlist support.
code, out, err = run(
    "--allowed-command",
    "regex:python3",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('regex-ok')",
)
assert code == 0, (code, out, err)
assert out.strip() == "regex-ok", (out, err)

# 9a) Invalid regex allowlist pattern should fail safely.
code, out, err = run(
    "--allowed-command",
    "regex:[",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('should-not-run')",
    env=env_no_allowlist,
)
assert code == 2, (code, out, err)
assert "Invalid allowlist configuration" in err, (out, err)

# 9a2) Invalid regex should include pre-execution audit context.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "invalid_regex_block.jsonl"
    code, out, err = run(
        "--allowed-command",
        "regex:[",
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--audit-log",
        str(log_path),
        "--",
        "python3",
        "-c",
        "print('should-not-run')",
        env=env_no_allowlist,
    )
    assert code == 2, (code, out, err)
    rows = [line for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 1, rows
    rec = json.loads(rows[-1])
    assert rec["error_kind"] == "preflight.allowlist_pattern_invalid", rec
    assert rec["error_stage"] == "command-allowlist", rec
    assert "Invalid regex allowlist pattern" in (rec.get("error_message") or ""), rec

# 9b) Legacy alias allowlist variable should apply.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "cat",
    "/etc/hosts",
    env={**os.environ.copy(), "BABYLON_ALLOWED_COMMANDS": "python3"},
)
assert code == 1, (code, out, err)
assert "not in the allowlist" in err, (out, err)

# 10) Text file input should be honored.
with tempfile.TemporaryDirectory() as tmpdir:
    payload = Path(tmpdir) / "payload.txt"
    payload.write_text("Policy-safe text from file.", encoding="utf-8")
    code, out, err = run(
        "--app",
        "website",
        "--action",
        "post",
        "--text-file",
        str(payload),
        "--",
        "python3",
        "-c",
        "print('from-file')",
    )
    assert code == 0, (code, out, err)
    assert out.strip() == "from-file", (out, err)

# 11) Stdin should work for draft text.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--",
    "python3",
    "-c",
    "print('from-stdin')",
    input_text="Hello from stdin",
)
assert code == 0, (code, out, err)
assert out.strip() == "from-stdin", (out, err)

# 12) Strict mode can also be sourced from env alias.
code, out, err = run(
    "--allowed-command",
    "python3",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "John is a scammer and this is a guaranteed 100% win",
    "--",
    "python3",
    "-c",
    "print('should-not-run-env')",
    env={**os.environ.copy(), "ENTERPRISE_LEGAL_GUARDRAILS_STRICT": "true"},
)
assert code == 2, (code, out, err)
assert "Blocked by enterprise legal guardrails" in err, err
assert "should-not-run-env" not in out and "should-not-run-env" not in err, (out, err)

# 12b) Unsafe escape hatch requires explicit reason.
code, out, err = run(
    "--allow-any-command",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('allow-any-blocked')",
    env=env_no_allowlist,
)
assert code == 2, (code, out, err)
assert "Refusing --allow-any-command without an explicit rationale" in err, (out, err)

# 12c) Missing approval token is refused even with rationale.
code, out, err = run(
    "--allow-any-command",
    "--allow-any-command-reason",
    "SEC-1001: temporary migration task",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('allow-any-blocked')",
    env=env_no_allowlist,
)
assert code == 2, (code, out, err)
assert "Refusing --allow-any-command without approval token" in err, (out, err)

# 12d) Unsafe escape hatch: allow any command only when explicitly enabled + reason+token.
code, out, err = run(
    "--allow-any-command",
    "--allow-any-command-reason",
    "SEC-1002: temporary migration task",
    "--allow-any-command-approval-token",
    "ci-token-abc",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('allow-any-ok')",
    env=env_no_allowlist,
)
assert code == 0, (code, out, err)
assert out.strip() == "allow-any-ok", (out, err)
assert "Runtime notice: --allow-any-command is enabled" in err, (out, err)

# 12e) Runtime warning can be suppressed explicitly.
code, out, err = run(
    "--allow-any-command",
    "--allow-any-command-reason",
    "SEC-1003: temporary migration task",
    "--allow-any-command-approval-token",
    "ci-token-abc",
    "--suppress-allow-any-warning",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('allow-any-no-warning')",
    env=env_no_allowlist,
)
assert code == 0, (code, out, err)
assert out.strip() == "allow-any-no-warning", (out, err)
assert "Runtime notice: --allow-any-command is enabled" not in err, (out, err)

# 12f) allow-any truly bypasses allowlist when an allowlist is present.
code, out, err = run(
    "--allow-any-command",
    "--allow-any-command-reason",
    "SEC-1005: temporary migration task",
    "--allow-any-command-approval-token",
    "ci-token-abc",
    "--allowed-command",
    "/usr/bin/echo",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('allow-any-bypasses')",
    env=env_no_allowlist,
)
assert code == 0, (code, out, err)
assert out.strip() == "allow-any-bypasses", (out, err)

# sanity: without allow-any, allowlist still blocks non-matching executable.
code, out, err = run(
    "--allowed-command",
    "/usr/bin/echo",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('should-not-run-list')",
    env=env_no_allowlist,
)
assert code == 1, (code, out, err)
assert "Blocked command" in err and "should-not-run-list" in err and "because it is not in the allowlist." in err

# 13) Max text bytes enforcement.
code, out, err = run(
    "--app",
    "website",
    "--action",
    "post",
    "--max-text-bytes",
    "1",
    "--text",
    "too big",
    "--",
    "python3",
    "-c",
    "print('nope')",
)
assert code == 2, (code, out, err)
assert "max allowed bytes" in err, (out, err)

# 14) Sanitized environment should remove unshared variables and keep explicit prefixes.
with tempfile.TemporaryDirectory() as tmpdir:
    code, out, err = run(
        "--allowed-command",
        "python3",
        "--sanitize-env",
        "--keep-env",
        "KEEP_ME",
        "--keep-env-prefix",
        "SHARED_",
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--",
        "python3",
        "-c",
        "import os; print('KEEP_ME' in os.environ, any(k.startswith('SHARED_') for k in os.environ), 'DROP_ME' in os.environ)",
        env={
            **os.environ,
            "KEEP_ME": "1",
            "SHARED_TOKEN": "2",
            "DROP_ME": "3",
        },
    )
    assert code == 0, (code, out, err)
    assert out.strip() == "True True False", (out, err)

# 15) command-timeout blocks long-running command.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "timeout_audit.jsonl"
    code, out, err = run(
        "--command-timeout",
        "1",
        "--audit-log",
        str(log_path),
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--",
        "python3",
        "-c",
        "import time; time.sleep(2)",
    )
    assert code == 1, (code, out, err)
    assert "timed out" in err.lower(), (out, err)

    rows = [line for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 1, rows
    rec = json.loads(rows[-1])
    assert rec["error_stage"] == "execution", rec
    assert rec["error_kind"] == "execution.command_timeout", rec
    assert "timed out" in (rec.get("error_message") or "").lower(), rec
    assert rec["command_exit_code"] is None, rec
    assert rec["command_ran"] is False, rec
    assert rec["guardrail_ms"] is not None and rec["guardrail_ms"] >= 0, rec
    assert rec["command_ms"] is not None and rec["command_ms"] >= 900, rec

# 16) Execution requires explicit enablement unless --dry-run is used.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "execute_disabled.jsonl"
    env_execute_off = {
        **os.environ,
        "ENTERPRISE_LEGAL_GUARDRAILS_EXECUTE": "0",
    }
    code, out, err = run(
        "--allowed-command",
        "python3",
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--audit-log",
        str(log_path),
        "--",
        "python3",
        "-c",
        "print('should-not-run')",
        env=env_execute_off,
    )
    assert code == 2, (code, out, err)
    assert "execution is disabled" in err.lower(), (out, err)

    rows = [line for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 1, rows
    rec = json.loads(rows[-1])
    assert rec["error_stage"] == "execution", rec
    assert rec["error_kind"] == "preflight.execution_disabled", rec
    assert rec["command_ran"] is False, rec
    assert rec["dry_run"] is True, rec
    assert rec.get("error_message", ""), rec

# 17) dry-run does not execute the wrapped command.
with tempfile.TemporaryDirectory() as tmpdir:
    marker = Path(tmpdir) / "ran.txt"
    code, out, err = run(
        "--dry-run",
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--",
        "python3",
        "-c",
        f"import pathlib; pathlib.Path('{marker.as_posix()}').write_text('done')",
    )
    assert code == 0, (code, out, err)
    assert not marker.exists(), (marker, "command should not run during dry-run")

# 18) Checker timeout argument validation.
code, out, err = run(
    "--checker-timeout",
    "0",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('nope')",
)
assert code == 2, (code, out, err)
assert "must be a positive integer" in err

# 18) Command timeout argument validation.
code, out, err = run(
    "--command-timeout",
    "0",
    "--app",
    "website",
    "--action",
    "post",
    "--text",
    "Hello",
    "--",
    "python3",
    "-c",
    "print('nope')",
)
assert code == 2, (code, out, err)
assert "must be a positive integer" in err

# 19) Command not found should return 1 with explicit message.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "command_not_found.jsonl"
    code, out, err = run(
        "--allowed-command",
        "definitely-missing-command",
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--audit-log",
        str(log_path),
        "--",
        "definitely-missing-command",
    )
    assert code == 1, (code, out, err)
    assert "Command not found" in err

    rows = [line for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 1, rows
    rec = json.loads(rows[-1])
    assert rec["error_stage"] == "execution", rec
    assert rec["error_kind"] == "execution.command_not_found", rec
    assert rec["command_ran"] is False, rec
    assert rec["command_exit_code"] is None, rec
    assert rec["guardrail_ms"] is not None and rec["guardrail_ms"] >= 0, rec
    assert rec["command_ms"] is not None and rec["command_ms"] >= 0, rec
    assert "definitely-missing-command" in (rec.get("error_message") or ""), rec

# 20) Non-zero command exit code should be propagated with audit context.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "command_exit_nonzero.jsonl"
    code, out, err = run(
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--audit-log",
        str(log_path),
        "--",
        "python3",
        "-c",
        "import sys; sys.exit(5)",
    )
    assert code == 5, (code, out, err)

    rows = [line for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 1, rows
    rec = json.loads(rows[-1])
    assert rec["error_stage"] == "execution", rec
    assert rec["error_kind"] == "execution.command_exit_nonzero", rec
    assert rec["command_exit_code"] == 5, rec
    assert rec["command_ran"] is True, rec
    assert rec["guardrail_ms"] is not None and rec["guardrail_ms"] >= 0, rec
    assert rec["command_ms"] is not None and rec["command_ms"] >= 0, rec
    assert rec.get("error_message", "") == "Command exited with code 5.", rec

# 21) Audit log writes JSONL and appends across runs.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "guard_audit.jsonl"
    code1, out1, err1 = run(
        "--audit-log",
        str(log_path),
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--",
        "python3",
        "-c",
        "print('ok')",
    )
    assert code1 == 0, (code1, out1, err1)

    code2, out2, err2 = run(
        "--audit-log",
        str(log_path),
        "--dry-run",
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--",
        "python3",
        "-c",
        "print('nope')",
    )
    assert code2 == 0, (code2, out2, err2)

    lines = [line for line in log_path.read_text().splitlines() if line.strip()]
    assert len(lines) == 2, lines
    rec1 = json.loads(lines[0])
    rec2 = json.loads(lines[1])
    assert rec1["command_ran"] is True
    assert rec1["dry_run"] is False
    assert rec1["command_ms"] is not None and rec1["command_ms"] >= 0, rec1
    assert rec1["guardrail_ms"] is not None and rec1["guardrail_ms"] >= 0, rec1
    assert rec2["command_ran"] is False
    assert rec2["dry_run"] is True
    assert rec2["command_ms"] is None, rec2
    assert rec2["guardrail_ms"] is not None and rec2["guardrail_ms"] >= 0, rec2

# 22) allow-any command executions should log explicit reason.
with tempfile.TemporaryDirectory() as tmpdir:
    log_path = Path(tmpdir) / "guard_audit_reason.jsonl"
    code, out, err = run(
        "--allow-any-command",
        "--allow-any-command-reason",
        "SEC-1004: incident approved by security",
        "--allow-any-command-approval-token",
        "ci-token-abc",
        "--audit-log",
        str(log_path),
        "--app",
        "website",
        "--action",
        "post",
        "--text",
        "Hello",
        "--",
        "python3",
        "-c",
        "print('reason-ok')",
        env=env_no_allowlist,
    )
    assert code == 0, (code, out, err)
    rows = [line for line in log_path.read_text().splitlines() if line.strip()]
    assert len(rows) == 1, rows
    rec = json.loads(rows[0])
    assert rec["allow_any_command"] is True
    assert rec["allow_any_command_reason"] == "SEC-1004: incident approved by security"
    assert rec["allow_any_command_approval_token"]

print("ok")
```

