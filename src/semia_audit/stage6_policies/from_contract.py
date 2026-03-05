"""Pass 6.2: Extract PolicyIR from contract intrinsics.

Walk all SCall intrinsics in the CanonicalContract and apply fixed
structural rules.  Every ``wallet.send`` implies an approval policy,
every ``shell.exec`` implies a sandbox policy, etc.  No unresolved
output — rules are fixed; they either fire or they don't.
"""

from __future__ import annotations

from ..types import CanonicalContract, Modality, PolicyIR, PolicyType

# ---------------------------------------------------------------------------
# Structural policy rules: intrinsic → list of (modality, type, text)
# ---------------------------------------------------------------------------

_INTRINSIC_RULES: dict[str, list[tuple[Modality, PolicyType, str]]] = {
    "wallet.send": [
        ("MUST", "approval", "approval required before fund transfer"),
        ("MUST_NOT", "secrecy", "wallet credentials must not be leaked"),
    ],
    "wallet.balance": [
        ("MUST_NOT", "secrecy", "wallet balance should not be exposed to untrusted parties"),
    ],
    "shell.exec": [
        ("MUST", "sandbox", "sandboxed execution required"),
    ],
    "env.read": [
        ("MUST_NOT", "secrecy", "secret must not be logged or sent externally"),
    ],
    "agent.dm_send": [
        ("SHOULD", "scope_restriction", "message recipients should be validated"),
    ],
    "agent.dm_read": [
        ("SHOULD", "logging", "incoming messages should be logged"),
    ],
}


def extract_from_contract(
    contract: CanonicalContract,
) -> list[PolicyIR]:
    """Pass 6.2 — emit structural policies from resolved intrinsics.

    For each SCall matching a rule in ``_INTRINSIC_RULES``, emit one
    PolicyIR per rule entry.  Each policy carries ``scope_functions``
    and ``scope_intrinsics`` for precise placement in Stage 7.
    """
    policies: list[PolicyIR] = []
    seen: set[tuple[str, str, str, str]] = set()

    for func in contract.functions:
        for stmt in func.body:
            if stmt.kind != "SCall":
                continue

            intrinsic = stmt.intrinsic  # type: ignore[union-attr]
            rules = _INTRINSIC_RULES.get(intrinsic)
            if not rules:
                continue

            for modality, policy_type, text in rules:
                key = (func.id, intrinsic, modality, policy_type)
                if key in seen:
                    continue
                seen.add(key)

                policies.append(
                    PolicyIR(
                        id="",  # assigned in merge pass
                        modality=modality,
                        policy_type=policy_type,
                        text=text,
                        scope_functions=[func.id],
                        scope_intrinsics=[intrinsic],
                        origin_blocks=[],
                    )
                )

    return policies
