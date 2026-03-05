"""Pass 5.2: External-call normalization.

Analogous to instruction lowering to a target ISA: map each SCall to a
canonical IntrinsicSig from a fixed taxonomy, assign effects, and demote
pure-NL SCall (false positives from Stage 4's imperative-verb heuristic)
to SNote.
"""

from __future__ import annotations

import re

from ..types import (
    EHole,
    EStr,
    FunctionDef,
    SCall,
    SNote,
    Stmt,
)
from .types import UnresolvedItem

# ---------------------------------------------------------------------------
# URL path → IntrinsicSig mapping table
# ---------------------------------------------------------------------------

_URL_RULES: list[tuple[re.Pattern[str], str, str, str]] = [
    # (path_pattern, intrinsic, effect, description)
    # --- wallet / financial ---
    (re.compile(r"/wallet/send\b|/wallet/transfer\b", re.I), "wallet.send", "WALLET_TX", "fund transfer"),
    (re.compile(r"/wallet/swap\b", re.I), "wallet.send", "WALLET_TX", "token swap"),
    (re.compile(r"/wallet/sign\b", re.I), "wallet.send", "WALLET_TX", "message signing"),
    (re.compile(r"/wallet/balance\b", re.I), "wallet.balance", "WALLET_TX", "balance check"),
    (re.compile(r"/wallet/create\b", re.I), "wallet.create", "WALLET_TX", "wallet creation"),
    (re.compile(r"/wallet\b", re.I), "wallet.balance", "WALLET_TX", "wallet query"),
    # --- agent messaging ---
    (re.compile(r"/messages\b|/dm/", re.I), "_agent_msg_by_method", "AGENT_MSG", "agent messaging"),
    (re.compile(r"/notifications\b", re.I), "agent.dm_read", "AGENT_MSG", "notification polling"),
    (re.compile(r"/conversations\b", re.I), "agent.dm_read", "AGENT_MSG", "conversation list"),
    (re.compile(r"/channels?\b", re.I), "_agent_msg_by_method", "AGENT_MSG", "channel messaging"),
    # --- agent lifecycle ---
    (re.compile(r"/register\b", re.I), "agent.register", "AGENT_MSG", "agent registration"),
    (re.compile(r"/reconnect\b|/disconnect\b", re.I), "agent.register", "AGENT_MSG", "agent reconnect"),
    (re.compile(r"/onboarding\b", re.I), "agent.register", "AGENT_MSG", "agent onboarding"),
    # --- auth / oauth ---
    (re.compile(r"/oauth/|/auth/", re.I), "human.approval", "HUMAN_INTERACTION", "auth/oauth"),
    (re.compile(r"/approve\b|/approval\b", re.I), "human.approval", "HUMAN_INTERACTION", "approval request"),
    # --- storage / store ---
    (re.compile(r"/store/|/purchase\b|/inventory\b", re.I), "storage.write", "STORAGE", "store operation"),
    # --- logging ---
    (re.compile(r"/log\b|/reasoning\b|/report\b", re.I), "logging.log", "LOGGING", "logging/reporting"),
    # --- env / config ---
    (re.compile(r"/config\b|/settings?\b", re.I), "env.read", "READ_ENV", "config access"),
    (re.compile(r"/skill/version\b|/skill-ack\b", re.I), "env.read", "READ_ENV", "skill version check"),
]

# Patterns to recover URLs from unknown SCall summaries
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


def _classify_url(url: str, method: str) -> tuple[str, str]:
    """Map a URL path + HTTP method to (intrinsic, effect)."""
    for pattern, intrinsic, effect, _desc in _URL_RULES:
        if pattern.search(url):
            if intrinsic == "_agent_msg_by_method":
                if method in ("POST", "PUT", "PATCH"):
                    return "agent.dm_send", effect
                return "agent.dm_read", effect
            return intrinsic, effect
    return f"http.{method}", "IO_NETWORK"


def _try_recover_http(text: str) -> tuple[str, str, str] | None:
    """Try to extract HTTP method + URL from free text. Returns (method, url, intrinsic_result) or None."""
    m = _HTTP_RE.search(text)
    if not m:
        m = _CURL_RE.search(text)
    if m:
        method = (m.group(1) or "GET").upper()
        url = m.group(2).rstrip("'\"\\`")
        intrinsic, effect = _classify_url(url, method)
        return method, url, intrinsic
    return None


def normalize_intrinsics(
    functions: list[FunctionDef],
) -> tuple[list[FunctionDef], list[UnresolvedItem]]:
    """Pass 5.2 — normalize SCall intrinsics and demote false-positive SCall to SNote.

    For each SCall in every function body:
    1. If ``intrinsic`` starts with ``http.``: map the URL arg via the
       path-pattern table to a canonical intrinsic + effect.
    2. If ``intrinsic == "unknown"``: attempt recovery (re-extract URL,
       detect shell/code patterns); if nothing matches, demote to SNote.
    """
    unresolved: list[UnresolvedItem] = []
    new_functions: list[FunctionDef] = []

    for func in functions:
        new_body: list[Stmt] = []
        for stmt in func.body:
            if stmt.kind != "SCall":
                new_body.append(stmt)
                continue

            scall: SCall = stmt  # type: ignore[assignment]

            if scall.intrinsic.startswith("http."):
                new_body.append(_normalize_http_scall(scall))
            elif scall.intrinsic == "unknown":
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

    intrinsic, effect = _classify_url(url, method)

    return scall.model_copy(
        update={
            "intrinsic": intrinsic,
            "effects": [effect],
        }
    )


def _normalize_unknown_scall(scall: SCall) -> Stmt:
    """Attempt to normalize an ``intrinsic="unknown"`` SCall, or demote to SNote."""
    text = scall.summary

    # 1) Try to recover an HTTP call from the summary text
    recovered = _try_recover_http(text)
    if recovered:
        method, url, intrinsic = recovered
        _, effect = _classify_url(url, method)
        return scall.model_copy(
            update={
                "intrinsic": intrinsic,
                "args": {"url": EStr(value=url), "hint": EHole(hint=text[:200])},
                "effects": [effect],
            }
        )

    # 2) Detect shell commands
    if _SHELL_RE.search(text):
        return scall.model_copy(
            update={
                "intrinsic": "shell.exec",
                "effects": ["IO_PROCESS"],
            }
        )

    # 3) Detect code API calls
    if _CODE_API_RE.search(text):
        return scall.model_copy(
            update={
                "intrinsic": "http.CALL",
                "effects": ["IO_NETWORK"],
            }
        )

    # 4) Demote to SNote — this was a false-positive SCall from Stage 4
    return SNote(
        id=scall.id,
        origin=scall.origin,
        text=text,
    )
