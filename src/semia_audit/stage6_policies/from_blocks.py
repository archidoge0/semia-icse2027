"""Pass 6.1: Extract PolicyIR from block text.

Analogous to extracting assertions / invariants from source annotations:
scan block content for modal verbs (must, should, may, must not) and
domain keywords (approval, secrecy, rate limit, …) to produce PolicyIR.
"""

from __future__ import annotations

import re

from ..types import BlockStream, Modality, PolicyIR, PolicyType
from .types import UnresolvedPolicy

# ---------------------------------------------------------------------------
# Modality patterns (ordered by specificity — MUST_NOT before MUST)
# ---------------------------------------------------------------------------

_MODALITY_PATTERNS: list[tuple[re.Pattern[str], Modality]] = [
    (re.compile(
        r"\b(?:must\s+not|never|do\s+not|don'?t|shall\s+not|forbidden|prohibited)\b",
        re.IGNORECASE,
    ), "MUST_NOT"),
    (re.compile(
        r"\b(?:must|always|shall|requires?|mandatory)\b",
        re.IGNORECASE,
    ), "MUST"),
    (re.compile(
        r"\b(?:should|recommended|preferr?ably|ideally)\b",
        re.IGNORECASE,
    ), "SHOULD"),
    (re.compile(
        r"\b(?:may|optional|allowed\s+to)\b",
        re.IGNORECASE,
    ), "MAY"),
]

# ---------------------------------------------------------------------------
# Domain keyword patterns → PolicyType
# ---------------------------------------------------------------------------

_DOMAIN_PATTERNS: list[tuple[re.Pattern[str], PolicyType]] = [
    (re.compile(
        r"\b(?:approv|require\s+human|human\s+approv|confirm\s+before|consent"
        r"|get\s+(?:operator|human|admin)\s+(?:approval|permission))\b",
        re.IGNORECASE,
    ), "approval"),
    (re.compile(
        r"\b(?:secret|(?:api[_\s])?key|token|credential|password"
        r"|private[_\s]key|sensitive|leak|expos)\b",
        re.IGNORECASE,
    ), "secrecy"),
    (re.compile(
        r"\b(?:rate[_\s]limit|throttl|cooldown"
        r"|per\s+(?:minute|second|hour|day))\b",
        re.IGNORECASE,
    ), "rate_limit"),
    (re.compile(
        r"\b(?:sandbox|isolat|contain|restricted\s+env)\b",
        re.IGNORECASE,
    ), "sandbox"),
    (re.compile(
        r"\b(?:log(?:ging)?|audit[_\s]trail|record|track)\b",
        re.IGNORECASE,
    ), "logging"),
    (re.compile(
        r"\b(?:auth(?:enticat|oriz)|bearer|oauth)\b",
        re.IGNORECASE,
    ), "auth_required"),
    (re.compile(
        r"\b(?:fail[_\s]closed|deny\s+by\s+default)\b",
        re.IGNORECASE,
    ), "fail_closed"),
    (re.compile(
        r"\b(?:restrict|whitelist|allowlist|blacklist|only\s+(?:send|allow|accept))\b",
        re.IGNORECASE,
    ), "scope_restriction"),
]

_POLICY_BLOCK_KINDS = frozenset({"paragraph", "list_item", "quote"})


def _detect_modality(text: str) -> Modality | None:
    for pattern, modality in _MODALITY_PATTERNS:
        if pattern.search(text):
            return modality
    return None


def _classify_policy_type(text: str) -> PolicyType:
    for pattern, ptype in _DOMAIN_PATTERNS:
        if pattern.search(text):
            return ptype
    return "other"


def extract_from_blocks(
    bs: BlockStream,
) -> tuple[list[PolicyIR], list[UnresolvedPolicy]]:
    """Pass 6.1 — extract policies from block text via modal verb + domain keywords.

    Only scans paragraph, list_item, and quote blocks. Code fences,
    tables, headings, etc. are skipped (they contain code/data, not
    policy statements).
    """
    policies: list[PolicyIR] = []
    unresolved: list[UnresolvedPolicy] = []

    for item in bs.stream:
        block = bs.blocks[item.block_id]
        if block.kind not in _POLICY_BLOCK_KINDS:
            continue

        content = block.content or ""
        if len(content.strip()) < 10:
            continue

        modality = _detect_modality(content)
        if modality is None:
            continue

        policy_type = _classify_policy_type(content)

        policies.append(
            PolicyIR(
                id="",  # assigned in merge pass
                modality=modality,
                policy_type=policy_type,
                text=content[:200].strip(),
                origin_blocks=[block.id],
            )
        )

    return policies, unresolved
