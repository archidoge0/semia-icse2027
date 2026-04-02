"""Stage 2 structural checker for Souffle SDL facts.

Validates generated .dl facts against the schema in
docs/semia_audit/skill_description_lang.dl. Returns a list of error strings
(empty = pass).
"""

from __future__ import annotations

import re
from collections import defaultdict

# -- Allowed enum values (from skill_description_lang.dl) ---------------------

ALLOWED_EFFECTS: frozenset[str] = frozenset({
    "net_read", "net_write", "fs_read", "fs_write", "fs_list",
    "proc_exec", "code_eval", "crypto_sign", "chain_write",
    "db_read", "db_write", "env_read", "env_write",
    "agent_call", "stdout",
})

ALLOWED_TRIGGERS: frozenset[str] = frozenset({
    "llm", "external", "on_import", "on_install",
})

ALLOWED_VAR_SOURCES: frozenset[str] = frozenset({
    "literal", "param",
})

ALLOWED_GATES: frozenset[str] = frozenset({
    "human_approval", "confirmation_prompt", "allowlist",
    "budget_limit", "credential_bound",
})

ALLOWED_PATTERNS: frozenset[str] = frozenset({
    "curl_pipe_sh", "base64_exec", "eval_dynamic",
    "obfuscated_code", "encoded_binary", "hardcoded_ip", "credential_scan",
})

ALLOWED_CLAIMS: frozenset[str] = frozenset({
    "read_only", "local_only", "no_network", "no_fs_write",
})

# -- Fact parsing -------------------------------------------------------------

_FACT_RE = re.compile(
    r'^(\w+)\(([^)]*)\)\s*\.\s*$'
)

_STRING_RE = re.compile(r'"([^"]*)"')


def _parse_facts(source: str) -> list[tuple[str, list[str], int]]:
    """Parse Souffle facts into (relation, [args], line_number) tuples."""
    facts: list[tuple[str, list[str], int]] = []
    for lineno, line in enumerate(source.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("//") or stripped.startswith("#"):
            continue
        m = _FACT_RE.match(stripped)
        if m:
            relation = m.group(1)
            args_str = m.group(2).strip()
            if not args_str:
                args: list[str] = []
            else:
                args = [a.strip().strip('"') for a in _split_args(args_str)]
            facts.append((relation, args, lineno))
    return facts


def _split_args(args_str: str) -> list[str]:
    """Split comma-separated Souffle arguments, respecting quoted strings."""
    result: list[str] = []
    current: list[str] = []
    in_quote = False
    for ch in args_str:
        if ch == '"':
            in_quote = not in_quote
            current.append(ch)
        elif ch == ',' and not in_quote:
            result.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
    if current:
        result.append("".join(current).strip())
    return result


# -- Checker ------------------------------------------------------------------


def check(source: str) -> list[str]:
    """Run all structural checks. Returns list of error strings (empty = pass)."""
    errors: list[str] = []

    _check_include(source, errors)

    facts = _parse_facts(source)
    if not facts:
        errors.append("FACT001: No facts found in source")
        return errors

    # Build lookup structures
    by_relation: dict[str, list[tuple[list[str], int]]] = defaultdict(list)
    for rel, args, lineno in facts:
        by_relation[rel].append((args, lineno))

    _check_skill(by_relation, errors)

    skill_ids = {args[0] for args, _ in by_relation.get("skill", [])}
    action_ids = {args[0] for args, _ in by_relation.get("action", [])}
    call_ids = {args[0] for args, _ in by_relation.get("call", [])}
    var_ids: set[str] = set()
    for rel in ("call_input", "call_output"):
        for args, _ in by_relation.get(rel, []):
            if len(args) >= 3:
                var_ids.add(args[2])
    for args, _ in by_relation.get("var_source", []):
        if args:
            var_ids.add(args[0])
    for args, _ in by_relation.get("action_param", []):
        if len(args) >= 3:
            var_ids.add(args[2])
    for args, _ in by_relation.get("secret_var", []):
        if args:
            var_ids.add(args[0])

    _check_action_refs(by_relation, skill_ids, errors)
    _check_call_refs(by_relation, action_ids, errors)
    _check_call_next_refs(by_relation, call_ids, errors)
    _check_effects(by_relation, errors)
    _check_var_sources(by_relation, errors)
    _check_triggers(by_relation, errors)
    _check_gates(by_relation, errors)
    _check_patterns(by_relation, errors)
    _check_claims(by_relation, errors)
    _check_call_io_refs(by_relation, call_ids, errors)
    _check_duplicates(facts, errors)
    _check_call_chain_connectivity(by_relation, action_ids, call_ids, errors)

    return errors


def _check_include(source: str, errors: list[str]) -> None:
    """FACT013: #include directive must be present."""
    has_include = False
    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("#include") and "skill_dl_static_analysis.dl" in stripped:
            has_include = True
            break
    if not has_include:
        errors.append(
            'FACT013: Missing #include directive for skill_dl_static_analysis.dl'
        )


def _check_skill(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT002: Exactly one skill declaration."""
    skill_facts = by_relation.get("skill", [])
    if len(skill_facts) != 1:
        errors.append(
            f"FACT002: Expected exactly one skill() fact, found {len(skill_facts)}"
        )


def _check_action_refs(
    by_relation: dict[str, list[tuple[list[str], int]]],
    skill_ids: set[str],
    errors: list[str],
) -> None:
    """FACT003: Every action must reference a declared skill."""
    for args, lineno in by_relation.get("action", []):
        if len(args) >= 2 and args[1] not in skill_ids:
            errors.append(
                f"FACT003: action({args[0]}) references undeclared skill "
                f"'{args[1]}' (line {lineno})"
            )


def _check_call_refs(
    by_relation: dict[str, list[tuple[list[str], int]]],
    action_ids: set[str],
    errors: list[str],
) -> None:
    """FACT004: Every call must reference a declared action."""
    for args, lineno in by_relation.get("call", []):
        if len(args) >= 2 and args[1] not in action_ids:
            errors.append(
                f"FACT004: call({args[0]}) references undeclared action "
                f"'{args[1]}' (line {lineno})"
            )


def _check_call_next_refs(
    by_relation: dict[str, list[tuple[list[str], int]]],
    call_ids: set[str],
    errors: list[str],
) -> None:
    """FACT006: call_next must reference declared calls."""
    for args, lineno in by_relation.get("call_next", []):
        if len(args) >= 2:
            if args[0] not in call_ids:
                errors.append(
                    f"FACT006: call_next references undeclared call "
                    f"'{args[0]}' (line {lineno})"
                )
            if args[1] not in call_ids:
                errors.append(
                    f"FACT006: call_next references undeclared call "
                    f"'{args[1]}' (line {lineno})"
                )


def _check_effects(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT005: effect values must be from allowed set."""
    for args, lineno in by_relation.get("call", []):
        if len(args) >= 3 and args[2] not in ALLOWED_EFFECTS:
            errors.append(
                f"FACT005: call({args[0]}) has invalid effect "
                f"'{args[2]}' (line {lineno})"
            )


def _check_var_sources(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT007: var_source values must be literal or param."""
    for args, lineno in by_relation.get("var_source", []):
        if len(args) >= 2 and args[1] not in ALLOWED_VAR_SOURCES:
            errors.append(
                f"FACT007: var_source({args[0]}) has invalid source "
                f"'{args[1]}' (line {lineno})"
            )


def _check_triggers(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT008: trigger values must be from allowed set."""
    for args, lineno in by_relation.get("action_trigger", []):
        if len(args) >= 2 and args[1] not in ALLOWED_TRIGGERS:
            errors.append(
                f"FACT008: action_trigger({args[0]}) has invalid trigger "
                f"'{args[1]}' (line {lineno})"
            )


def _check_gates(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT009: gate values must be from allowed set."""
    for args, lineno in by_relation.get("barrier_gate", []):
        if len(args) >= 2 and args[1] not in ALLOWED_GATES:
            errors.append(
                f"FACT009: barrier_gate({args[0]}) has invalid gate "
                f"'{args[1]}' (line {lineno})"
            )


def _check_patterns(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT010: pattern values must be from allowed set."""
    for rel in ("script_pattern", "call_pattern", "install_cmd"):
        for args, lineno in by_relation.get(rel, []):
            pattern_idx = {"script_pattern": 2, "call_pattern": 1, "install_cmd": 2}.get(rel, 1)
            if len(args) > pattern_idx and args[pattern_idx] not in ALLOWED_PATTERNS:
                errors.append(
                    f"FACT010: {rel} has invalid pattern "
                    f"'{args[pattern_idx]}' (line {lineno})"
                )


def _check_claims(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT011: claim values must be from allowed set."""
    for args, lineno in by_relation.get("doc_claim", []):
        if len(args) >= 2 and args[1] not in ALLOWED_CLAIMS:
            errors.append(
                f"FACT011: doc_claim has invalid claim "
                f"'{args[1]}' (line {lineno})"
            )


def _check_call_io_refs(
    by_relation: dict[str, list[tuple[list[str], int]]],
    call_ids: set[str],
    errors: list[str],
) -> None:
    """FACT012: call_input/call_output must reference declared calls."""
    for rel in ("call_input", "call_output"):
        for args, lineno in by_relation.get(rel, []):
            if len(args) >= 1 and args[0] not in call_ids:
                errors.append(
                    f"FACT012: {rel} references undeclared call "
                    f"'{args[0]}' (line {lineno})"
                )


def _check_duplicates(
    facts: list[tuple[str, list[str], int]],
    errors: list[str],
) -> None:
    """FACT014: No duplicate facts."""
    seen: set[tuple[str, tuple[str, ...]]] = set()
    for rel, args, lineno in facts:
        key = (rel, tuple(args))
        if key in seen:
            errors.append(
                f"FACT014: Duplicate fact {rel}({', '.join(args)}) "
                f"(line {lineno})"
            )
        seen.add(key)


def _check_call_chain_connectivity(
    by_relation: dict[str, list[tuple[list[str], int]]],
    action_ids: set[str],
    call_ids: set[str],
    errors: list[str],
) -> None:
    """FACT015: Call chain connectivity within each action."""
    # Build action → calls mapping
    action_calls: dict[str, set[str]] = defaultdict(set)
    for args, _ in by_relation.get("call", []):
        if len(args) >= 2:
            action_calls[args[1]].add(args[0])

    # Build call_next graph
    next_edges: dict[str, set[str]] = defaultdict(set)
    prev_edges: dict[str, set[str]] = defaultdict(set)
    for args, _ in by_relation.get("call_next", []):
        if len(args) >= 2:
            next_edges[args[0]].add(args[1])
            prev_edges[args[1]].add(args[0])

    for action_id, calls in action_calls.items():
        if len(calls) <= 1:
            continue

        # Find root calls (no incoming call_next within this action)
        roots = {c for c in calls if not (prev_edges.get(c, set()) & calls)}

        if not roots:
            errors.append(
                f"FACT015: Action '{action_id}' has calls with no root "
                f"(circular call_next chain)"
            )
            continue

        # BFS from roots
        reachable: set[str] = set()
        queue = list(roots)
        while queue:
            current = queue.pop(0)
            if current in reachable:
                continue
            reachable.add(current)
            for nxt in next_edges.get(current, set()):
                if nxt in calls and nxt not in reachable:
                    queue.append(nxt)

        unreachable = calls - reachable
        if unreachable:
            errors.append(
                f"FACT015: Action '{action_id}' has unreachable calls: "
                f"{', '.join(sorted(unreachable))}"
            )
