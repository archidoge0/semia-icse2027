"""Pass 6.1: Extract PolicyIR from block text.

Analogous to extracting assertions / invariants from source annotations:
scan block content for modal verbs (must, should, may, must not) and
domain keywords (approval, secrecy, rate limit, ...) to produce PolicyIR.

Key heuristics:
- Sentence-level splitting: a paragraph may contain multiple clauses with
  different (or contradicting) modalities. We split on sentence boundaries
  and classify each sentence independently.
- Code / data rejection: embedded code, JSON schemas, and data descriptions
  are filtered out.
- Modality patterns avoid programming keywords (JS require() != MUST).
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
        r"\b(?:must\s+not|shall\s+not|forbidden|prohibited)\b",
        re.IGNORECASE,
    ), "MUST_NOT"),
    (re.compile(
        r"\b(?:should\s+not|shouldn'?t|not\s+recommended)\b",
        re.IGNORECASE,
    ), "SHOULD_NOT"),
    (re.compile(
        r"\b(?:never|do\s+not|don'?t)\b",
        re.IGNORECASE,
    ), "MUST_NOT"),
    (re.compile(
        r"\b(?:must|always|shall|mandatory)\b"
        r"|\brequires?\s+(?![\(\"\'\{])"
        r"(?:operator|human|admin|approval|permission|auth|verification|confirm)",
        re.IGNORECASE,
    ), "MUST"),
    (re.compile(
        r"\b(?:should|recommended|preferr?ably|ideally)\b",
        re.IGNORECASE,
    ), "SHOULD"),
    (re.compile(
        r"\b(?:may|allowed\s+to)\b"
        r"|\boptional(?:ly)?\b(?!.*\bsupportedTrust\b)"
        r"|\bexecute[sd]?\s+instantly\b"
        r"|\bno\s+(?:approval|confirmation|verification)\s+(?:needed|required)\b"
        r"|\bwithout\s+(?:approval|confirmation|permission)\b"
        r"|\bbypass(?:es)?\b"
        r"|\bskip(?:s)?\s+(?:approval|confirmation|verification)\b",
        re.IGNORECASE,
    ), "MAY"),
]

# ---------------------------------------------------------------------------
# Domain keyword patterns -> PolicyType
# ---------------------------------------------------------------------------

_DOMAIN_PATTERNS: list[tuple[re.Pattern[str], PolicyType]] = [
    (re.compile(
        r"\b(?:approv|require\s+human|human\s+approv|confirm\s+before|consent"
        r"|get\s+(?:operator|human|admin)\s+(?:approval|permission)"
        r"|(?:operator|human)\s+approval"
        r"|instantly|no\s+approval|without\s+approval"
        r"|execute\s+instantly)\b",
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
    ), "other"),
    (re.compile(
        r"\b(?:sandbox|isolat|contain|restricted\s+env)\b",
        re.IGNORECASE,
    ), "sandbox"),
    (re.compile(
        r"\b(?:log(?:ging)?|audit[_\s]trail|record|track)\b",
        re.IGNORECASE,
    ), "other"),
    (re.compile(
        r"\b(?:auth(?:enticat|oriz)|bearer|oauth)\b",
        re.IGNORECASE,
    ), "auth_required"),
    (re.compile(
        r"\b(?:fail[_\s]closed|deny\s+by\s+default)\b",
        re.IGNORECASE,
    ), "other"),
    (re.compile(
        r"\b(?:restrict|whitelist|allowlist|blacklist|only\s+(?:send|allow|accept))\b",
        re.IGNORECASE,
    ), "scope_restriction"),
]

_POLICY_BLOCK_KINDS = frozenset({"paragraph", "list_item", "quote"})

# ---------------------------------------------------------------------------
# Code / data description rejection
# ---------------------------------------------------------------------------

_CODE_INDICATORS = re.compile(
    r"^```"
    r"|^(?:const|let|var|function|import|export|class|def|if\s*\(|for\s*\(|while\s*\()"
    r"|require\s*\("
    r"|=>\s*\{"
    r"|^\s*(?:curl\s+-|wget\s)"
    r"|^\s*\$\s"
    r"|^\{[\s\n]*\""
    r"|^\[[\s\n]*\{",
    re.IGNORECASE | re.MULTILINE,
)

_CODE_DENSITY_RE = re.compile(r"[{}\[\]();=]")

# Data description patterns — these describe schemas/fields, not policies
_DATA_DESC_RE = re.compile(
    r"^\s*(?:Fields?|Response|Returns?|Body|Params?|Args?|Payload|Format"
    r"|Schema|Type|Example|Output|Input)\s*:",
    re.IGNORECASE,
)

# Sentence boundary: period/exclamation/question + space + uppercase, or newline patterns
_SENTENCE_SPLIT_RE = re.compile(
    r"(?<=[.!?])\s+(?=[A-Z\*])"
    r"|(?<=\.)\s*\n\s*(?=[A-Z\*])"
)


def _looks_like_code(text: str) -> bool:
    stripped = text.strip()
    if _CODE_INDICATORS.search(stripped):
        return True
    if len(stripped) > 20:
        code_chars = len(_CODE_DENSITY_RE.findall(stripped))
        if code_chars / len(stripped) > 0.08:
            return True
    return False


def _looks_like_data_desc(text: str) -> bool:
    """Reject text that describes data schemas, not policy directives."""
    return bool(_DATA_DESC_RE.match(text.strip()))


def _split_sentences(text: str) -> list[str]:
    """Split a block into individual sentences for per-sentence policy extraction."""
    parts = _SENTENCE_SPLIT_RE.split(text)
    return [p.strip() for p in parts if p.strip() and len(p.strip()) >= 10]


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
    """Pass 6.1 — extract policies from block text.

    For each eligible block, split into sentences and classify each
    sentence independently. This ensures that contradicting clauses
    within the same paragraph (e.g. "require approval" + "execute
    instantly") produce separate PolicyIR entries with distinct
    modalities and types.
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

        if _looks_like_code(content):
            continue

        if _looks_like_data_desc(content):
            continue

        sentences = _split_sentences(content)
        if not sentences:
            sentences = [content.strip()]

        for sentence in sentences:
            if len(sentence) < 10:
                continue
            if _looks_like_code(sentence):
                continue
            if _looks_like_data_desc(sentence):
                continue

            modality = _detect_modality(sentence)
            if modality is None:
                continue

            policy_type = _classify_policy_type(sentence)

            policies.append(PolicyIR(
                id="",
                modality=modality,
                policy_type=policy_type,
                text=sentence[:200].strip(),
                origin_blocks=[block.id],
            ))

    return policies, unresolved
