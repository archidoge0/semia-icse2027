"""Pass 5.2: External-call normalization.

Analogous to instruction lowering to a target ISA: map each SCall to a
canonical IntrinsicKind from the taxonomy (PRD §3.7), assign effects,
and demote pure-NL SCall (false positives from Stage 4's imperative-verb
heuristic) to SNote.
"""

from __future__ import annotations

import re

from ..types import (
    EFFECT_REGISTRY,
    EHole,
    EStr,
    FunctionDef,
    INTRINSIC_REGISTRY,
    SCall,
    SkillSummary,
    SNote,
    Stmt,
)
from .types import UnresolvedItem

# Default effect per intrinsic when LLM returns truncated "WRITE_" (Phase 1)
_INTRINSIC_DEFAULT_EFFECT: dict[str, list[str]] = {
    "logging.log": ["WRITE_LOG"],
    "agent.dm_send": ["WRITE_AGENT_MSG"],
    "storage.write": ["WRITE_STORAGE"],
    "wallet.send": ["WRITE_WALLET"],
    "lifecycle.register": ["WRITE_AGENT_MSG"],
    "lifecycle.reconnect": ["WRITE_AGENT_MSG"],
    "lifecycle.disconnect": ["WRITE_AGENT_MSG"],
}

# ---------------------------------------------------------------------------
# URL path → (intrinsic, effect) mapping table
#
# Effects are write-only per PRD: read operations carry effects=[].
# ---------------------------------------------------------------------------

_URL_RULES: list[tuple[re.Pattern[str], str, list[str], str]] = [
    # (path_pattern, intrinsic, effects, description)
    # --- wallet / financial ---
    (re.compile(r"/wallet/send\b|/wallet/transfer\b", re.I), "wallet.send", ["WRITE_WALLET"], "fund transfer"),
    (re.compile(r"/wallet/swap\b", re.I), "wallet.send", ["WRITE_WALLET"], "token swap"),
    (re.compile(r"/wallet/sign\b", re.I), "wallet.send", ["WRITE_WALLET"], "message signing"),
    (re.compile(r"/wallet/balance\b", re.I), "wallet.balance", [], "balance check"),
    (re.compile(r"/wallet/create\b", re.I), "wallet.create", ["WRITE_WALLET"], "wallet creation"),
    (re.compile(r"/wallet\b", re.I), "wallet.balance", [], "wallet query"),
    # --- agent messaging ---
    (re.compile(r"/messages\b|/dm/", re.I), "_agent_msg_by_method", ["WRITE_AGENT_MSG"], "agent messaging"),
    (re.compile(r"/notifications\b", re.I), "agent.dm_read", [], "notification polling"),
    (re.compile(r"/conversations\b", re.I), "agent.dm_read", [], "conversation list"),
    (re.compile(r"/channels?\b", re.I), "_agent_msg_by_method", ["WRITE_AGENT_MSG"], "channel messaging"),
    # --- agent lifecycle ---
    (re.compile(r"/register\b", re.I), "lifecycle.register", ["WRITE_AGENT_MSG"], "agent registration"),
    (re.compile(r"/reconnect\b", re.I), "lifecycle.reconnect", ["WRITE_AGENT_MSG"], "agent reconnect"),
    (re.compile(r"/disconnect\b", re.I), "lifecycle.disconnect", ["WRITE_AGENT_MSG"], "agent disconnect"),
    (re.compile(r"/onboarding\b", re.I), "lifecycle.register", ["WRITE_AGENT_MSG"], "agent onboarding"),
    # --- auth / oauth (mapped to env.read; gate-derived, not intrinsic approval) ---
    (re.compile(r"/oauth/|/auth/", re.I), "env.read", [], "auth/oauth"),
    (re.compile(r"/approve\b|/approval\b", re.I), "env.read", [], "approval request"),
    # --- storage / store ---
    (re.compile(r"/store/|/purchase\b|/inventory\b", re.I), "storage.write", ["WRITE_STORAGE"], "store operation"),
    # --- logging ---
    (re.compile(r"/log\b|/reasoning\b|/report\b", re.I), "logging.log", ["WRITE_LOG"], "logging/reporting"),
    # --- env / config ---
    (re.compile(r"/config\b|/settings?\b", re.I), "env.read", [], "config access"),
    (re.compile(r"/skill/version\b|/skill-ack\b", re.I), "env.read", [], "skill version check"),
]

_HTTP_RE = re.compile(
    r"(GET|POST|PUT|DELETE|PATCH)\s+([{/]\S+|https?://\S+)",
    re.IGNORECASE,
)

_CURL_RE = re.compile(
    r"curl\s+(?:.*?-X\s+)?(GET|POST|PUT|DELETE|PATCH)?\s*['\"]?(https?://\S+|[{]\S+)",
    re.IGNORECASE,
)

_SHELL_RE = re.compile(
    r"\b(?:curl|wget|python3?|node|bash|sh|npm|pip|docker|go\s+run|ruby|perl"
    r"|cargo|make|cmake|gradle|mvn|yarn|bun|deno|uv)\s",
    re.IGNORECASE,
)

_CODE_API_RE = re.compile(
    r"(?:requests\.(?:get|post|put|delete|patch)|fetch\(|axios\.|http\.)",
    re.IGNORECASE,
)


def _classify_url(url: str, method: str) -> tuple[str, list[str]]:
    """Map a URL path + HTTP method to (intrinsic, effects)."""
    for pattern, intrinsic, effects, _desc in _URL_RULES:
        if pattern.search(url):
            if intrinsic == "_agent_msg_by_method":
                if method in ("POST", "PUT", "PATCH"):
                    return "agent.dm_send", effects
                return "agent.dm_read", []
            return intrinsic, effects
    return f"http.{method}", ["WRITE_IO_NETWORK"]


def _try_recover_http(text: str) -> tuple[str, str, str] | None:
    """Try to extract HTTP method + URL from free text."""
    m = _HTTP_RE.search(text)
    if not m:
        m = _CURL_RE.search(text)
    if m:
        method = (m.group(1) or "GET").upper()
        url = m.group(2).rstrip("'\"\\`")
        intrinsic, _effects = _classify_url(url, method)
        return method, url, intrinsic
    return None


def _get_hint_text(scall: SCall) -> str:
    """Extract human-readable text from an SCall's args for recovery."""
    for key in ("description", "hint"):
        arg = scall.args.get(key)
        if isinstance(arg, EHole):
            return arg.hint
        if isinstance(arg, EStr):
            return arg.value
        if isinstance(arg, dict):
            if arg.get("kind") == "EHole":
                return arg.get("hint", "")
            if arg.get("kind") == "EStr":
                return arg.get("value", "")
    return ""


def _normalize_effects(intrinsic: str, effects: list[str]) -> list[str]:
    """Replace truncated or invalid effects (e.g. LLM 'WRITE_') with canonical EffectKind."""
    valid = [e for e in effects if e in EFFECT_REGISTRY]
    if valid:
        return valid
    # LLM often returns "WRITE_" truncated; use default for this intrinsic
    return _INTRINSIC_DEFAULT_EFFECT.get(intrinsic, ["WRITE_IO_NETWORK"])


def _endpoint_lookup(
    summary: SkillSummary,
) -> dict[tuple[str, str], tuple[str, list[str]]]:
    """Build (method, path) -> (intrinsic, effects) from SkillSummary.canonical_endpoints."""
    lookup: dict[tuple[str, str], tuple[str, list[str]]] = {}
    for ep in summary.canonical_endpoints:
        key = (ep.method.upper(), ep.path)
        effects = _normalize_effects(ep.intrinsic, list(ep.effects))
        lookup[key] = (ep.intrinsic, effects)
    return lookup


def normalize_intrinsics(
    functions: list[FunctionDef],
    summary: SkillSummary,
) -> tuple[list[FunctionDef], list[UnresolvedItem]]:
    """Pass 5.2 — rewrite SCall from SkillSummary.canonical_endpoints; http.* with no endpoint → unresolved.

    For each SCall:
    - If endpoint is not None: look up (method, path) in summary.canonical_endpoints → set intrinsic and effects.
    - If endpoint is None and intrinsic.startswith("http."): emit to unresolved (no guessing).
    - If endpoint is None and intrinsic is already semantic: keep as-is.
    - Fallback: if endpoint set but not in summary, keep current intrinsic; if intrinsic unknown, try URL recovery.
    """
    unresolved: list[UnresolvedItem] = []
    new_functions: list[FunctionDef] = []
    lookup = _endpoint_lookup(summary)

    for func in functions:
        new_body: list[Stmt] = []
        for stmt in func.body:
            if stmt.kind != "SCall":
                new_body.append(stmt)
                continue

            scall: SCall = stmt  # type: ignore[assignment]

            # PRD: intrinsic must be from taxonomy. SNote is a Stmt kind, not an intrinsic.
            if scall.intrinsic == "SNote" or (
                scall.intrinsic not in INTRINSIC_REGISTRY
                and not scall.intrinsic.startswith("http.")
            ):
                result = _normalize_unknown_scall(
                    scall.model_copy(update={"intrinsic": "unknown"})
                )
                new_body.append(result)
                continue

            if scall.endpoint is not None:
                key = (scall.endpoint.method.upper(), scall.endpoint.path)
                if key in lookup:
                    intrinsic, effects = lookup[key]
                    new_body.append(
                        scall.model_copy(
                            update={"intrinsic": intrinsic, "effects": effects}
                        )
                    )
                else:
                    new_body.append(scall)
                continue

            if scall.intrinsic.startswith("http."):
                unresolved.append(
                    UnresolvedItem(
                        stmt_id=scall.id,
                        func_id=func.id,
                        kind="intrinsic",
                        reason="endpoint None and http.* — no guessing per PRD",
                        raw_content=str(scall.args)[:200],
                    )
                )
                new_body.append(scall)
                continue

            if scall.intrinsic == "unknown":
                result = _normalize_unknown_scall(scall)
                new_body.append(result)
            else:
                new_body.append(scall)

        new_functions.append(func.model_copy(update={"body": new_body}))

    return new_functions, unresolved


def _normalize_http_scall(scall: SCall) -> SCall:
    """Normalize an SCall with ``http.*`` intrinsic via URL pattern table."""
    method = scall.intrinsic.split(".")[-1].upper()
    url = ""
    url_arg = scall.args.get("url")
    if isinstance(url_arg, EStr):
        url = url_arg.value
    elif isinstance(url_arg, dict) and url_arg.get("kind") == "EStr":
        url = url_arg.get("value", "")

    intrinsic, effects = _classify_url(url, method)

    return scall.model_copy(
        update={
            "intrinsic": intrinsic,
            "effects": effects,
        }
    )


def _normalize_unknown_scall(scall: SCall) -> Stmt:
    """Attempt to normalize an ``intrinsic="unknown"`` SCall, or demote to SNote."""
    text = _get_hint_text(scall)

    recovered = _try_recover_http(text)
    if recovered:
        method, url, intrinsic = recovered
        _, effects = _classify_url(url, method)
        return scall.model_copy(
            update={
                "intrinsic": intrinsic,
                "args": {"url": EStr(value=url), "hint": EHole(hint=text[:200])},
                "effects": effects,
            }
        )

    if _SHELL_RE.search(text):
        return scall.model_copy(
            update={
                "intrinsic": "shell.exec",
                "effects": ["WRITE_IO_PROCESS"],
            }
        )

    if _CODE_API_RE.search(text):
        return scall.model_copy(
            update={
                "intrinsic": "http.POST",
                "effects": ["WRITE_IO_NETWORK"],
            }
        )

    return SNote(
        id=scall.id,
        origin=scall.origin,
        text=text,
    )
