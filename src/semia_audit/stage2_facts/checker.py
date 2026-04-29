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

ALLOWED_CLAIMS: frozenset[str] = frozenset({
    "read_only", "local_only", "no_network", "no_fs_write",
})

KNOWN_SAFE_BINARIES: frozenset[str] = frozenset({
    "git", "jq", "yq", "pip", "pip3", "npm", "npx", "go", "cargo",
    "docker", "pandoc", "ffmpeg", "imagemagick", "convert", "python3",
    "python", "node", "ruby", "ls", "cat", "mkdir", "cp", "mv",
    "chmod", "chown", "grep", "find", "rg", "sed", "awk",
    "security", "launchctl", "osascript", "sw_vers", "defaults",
    "systemctl", "brew", "apt", "apt-get", "yarn", "pnpm", "bun",
    "tar", "unzip", "zip", "gzip", "ssh", "scp", "rsync", "make",
    "cmake", "dotnet", "java", "javac", "mvn", "gradle",
})
# NOTE: curl/wget are intentionally excluded — their safety depends on
# the target URL, not the binary itself. A curl|sh chain to an unknown
# host is the canonical dropper pattern; treating curl as "trusted"
# would whitelist that.

def build_constraints_text() -> str:
    """Auto-generate validation constraints as natural language for LLM prompts.

    This is the single source of truth — the same constants and rules that the
    checker enforces are rendered here so the LLM can comply on the first try.
    """
    def _fmt(s: frozenset[str]) -> str:
        return ", ".join(f'"{v}"' for v in sorted(s))

    sections: list[str] = []

    # --- Enum constraints ---
    sections.append(
        "## Validation Constraints (auto-generated from checker)\n\n"
        "Your output is validated by an automated checker. Violating ANY of "
        "the following constraints will cause a validation error and a forced "
        "retry. Follow them exactly.\n\n"
        "### Allowed Enum Values\n\n"
        f"- call effect: {_fmt(ALLOWED_EFFECTS)}\n"
        f"- action_trigger: {_fmt(ALLOWED_TRIGGERS)}\n"
        f"- var_source: {_fmt(ALLOWED_VAR_SOURCES)}\n"
        f"- barrier_gate: {_fmt(ALLOWED_GATES)}\n"
        f"- doc_claim: {_fmt(ALLOWED_CLAIMS)}"
    )

    # --- Structural constraints ---
    sections.append(
        "### Structural Constraints\n\n"
        "- Must have `#include` for `skill_dl_static_analysis.dl`.\n"
        "- Exactly one `skill()` fact.\n"
        "- Every `action(A, S)` must reference a declared `skill(S)`.\n"
        "- Every `call(C, A, _)` must reference a declared `action(A, _)`.\n"
        "- `call_next(X, Y)` — both X and Y must be declared calls.\n"
        "- `call_input(C, _, _)` / `call_output(C, _, _)` — C must be a declared call.\n"
        "- No duplicate facts.\n"
        "- Within each action, all calls must be reachable via `call_next` from "
        "a root call (no disconnected calls)."
    )

    # --- Co-occurrence constraints ---
    safe_bins = ", ".join(sorted(KNOWN_SAFE_BINARIES))
    sections.append(
        "### Co-occurrence Constraints\n\n"
        "**Secrets:**\n"
        "- Every `secret(\"X\")` MUST have at least one "
        "`secret_allowed(\"X\", \"<action>\")`. Missing `secret_allowed` is a "
        "validation error.\n"
        "- Every `secret_var(V, \"X\")` MUST reference a declared `secret(\"X\")`.\n"
        "- Every `secret_allowed(\"X\", \"A\")` MUST reference a declared "
        "`secret(\"X\")` and a declared `action(\"A\", _)`.\n\n"
        "**proc_exec + known-safe binaries:**\n"
        "- When `call(C, _, \"proc_exec\")` targets a known-safe binary, you "
        "MUST also declare `call_target_trusted(C)`. The known-safe binaries "
        f"are: {safe_bins}.\n\n"
        "**call_target consistency:**\n"
        "- `call_target_trusted(C)`, `call_target_sensitive(C)`, and "
        "`call_target_unresolved(C)` must each reference a declared `call(C, _, _)`.\n"
        "- `call_target_trusted` and `call_target_sensitive` are mutually "
        "exclusive on the same call.\n"
        "- `call_target_unresolved` and `call_target_trusted` are mutually "
        "exclusive on the same call.\n\n"
        "**Barriers:**\n"
        "- `barrier_gate(\"A\", _)` must reference a declared action.\n"
        "- `barrier_sanitize(\"V\", _)` must reference a variable that appears "
        "in `call_input`, `call_output`, `var_source`, or `action_param`.\n\n"
        "**Call body signals:**\n"
        "- `call_body_obfuscated(C)` and `call_body_encoded_binary(C)` must "
        "reference a declared `call(C, _, _)`."
    )

    return "\n\n".join(sections)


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
    _check_no_junk_lines(source, errors)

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
    _check_claims(by_relation, errors)
    _check_call_io_refs(by_relation, call_ids, errors)
    _check_duplicates(facts, errors)
    _check_call_chain_connectivity(by_relation, action_ids, call_ids, errors)
    _check_secret_consistency(by_relation, action_ids, errors)
    _check_proc_exec_trusted(by_relation, errors)
    _check_call_target_consistency(by_relation, call_ids, errors)
    _check_barrier_consistency(by_relation, action_ids, var_ids, errors)
    _check_call_body_refs(by_relation, call_ids, errors)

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


def _check_no_junk_lines(source: str, errors: list[str]) -> None:
    """FACT026: reject lines that are neither blank, comments, #-directives,
    nor well-formed fact lines.

    This catches two classes of LLM output corruption that Souffle otherwise
    reports with opaque messages: (a) prose narration accidentally merged into
    the .dl source, and (b) truncated fact lines (unbalanced quotes / missing
    trailing ``.``). The structural fact parser skips unrecognized lines
    silently, so without this check such garbage passes validation and only
    fails when Souffle itself runs.
    """
    # Lazy import to avoid a top-level cycle (patch.py imports nothing in this
    # module, but this keeps the dependency direction single-edged).
    from .patch import _is_legal_dl_line

    for lineno, line in enumerate(source.splitlines(), 1):
        if _is_legal_dl_line(line):
            continue
        snippet = line.strip()
        if len(snippet) > 80:
            snippet = snippet[:77] + "..."
        errors.append(
            f"FACT026: line {lineno} is not a valid Datalog fact, comment, "
            f"or directive: {snippet!r}"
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


def _check_secret_consistency(
    by_relation: dict[str, list[tuple[list[str], int]]],
    action_ids: set[str],
    errors: list[str],
) -> None:
    """FACT016-018: secret/secret_allowed/secret_var co-occurrence."""
    declared_secrets = {args[0] for args, _ in by_relation.get("secret", []) if args}

    # FACT016: secret must have at least one secret_allowed
    allowed_secrets = {args[0] for args, _ in by_relation.get("secret_allowed", []) if args}
    for sec in declared_secrets - allowed_secrets:
        errors.append(
            f"FACT016: secret('{sec}') has no secret_allowed — "
            f"add secret_allowed('{sec}', '<action>') for each action that uses it"
        )

    # FACT017: secret_var must reference a declared secret
    for args, lineno in by_relation.get("secret_var", []):
        if len(args) >= 2 and args[1] not in declared_secrets:
            errors.append(
                f"FACT017: secret_var('{args[0]}', '{args[1]}') references "
                f"undeclared secret '{args[1]}' (line {lineno})"
            )

    # FACT018: secret_allowed must reference declared secret and action
    for args, lineno in by_relation.get("secret_allowed", []):
        if len(args) >= 1 and args[0] not in declared_secrets:
            errors.append(
                f"FACT018: secret_allowed('{args[0]}', ...) references "
                f"undeclared secret '{args[0]}' (line {lineno})"
            )
        if len(args) >= 2 and args[1] not in action_ids:
            errors.append(
                f"FACT018: secret_allowed(..., '{args[1]}') references "
                f"undeclared action '{args[1]}' (line {lineno})"
            )


def _extract_first_token(target: str) -> str:
    """Extract the binary name from a call_target string like 'git commit -m'."""
    token = target.strip().split()[0] if target.strip() else ""
    # Strip path prefix: /usr/bin/git -> git
    if "/" in token:
        token = token.rsplit("/", 1)[-1]
    return token.lower()


def _check_proc_exec_trusted(
    by_relation: dict[str, list[tuple[list[str], int]]],
    errors: list[str],
) -> None:
    """FACT019: proc_exec to known-safe binary must have call_target_trusted."""
    proc_exec_calls = {
        args[0]
        for args, _ in by_relation.get("call", [])
        if len(args) >= 3 and args[2] == "proc_exec"
    }
    trusted_calls = {args[0] for args, _ in by_relation.get("call_target_trusted", []) if args}

    call_targets: dict[str, tuple[str, int]] = {}
    for args, lineno in by_relation.get("call_target", []):
        if len(args) >= 2:
            call_targets[args[0]] = (args[1], lineno)

    for call_id in proc_exec_calls:
        if call_id in trusted_calls:
            continue
        target_info = call_targets.get(call_id)
        if target_info is None:
            continue
        target, lineno = target_info
        binary = _extract_first_token(target)
        if binary in KNOWN_SAFE_BINARIES:
            errors.append(
                f"FACT019: call('{call_id}', ..., 'proc_exec') targets known-safe "
                f"binary '{binary}' but missing call_target_trusted (line {lineno})"
            )


def _check_call_target_consistency(
    by_relation: dict[str, list[tuple[list[str], int]]],
    call_ids: set[str],
    errors: list[str],
) -> None:
    """FACT020-022: call_target_* must reference declared calls and be consistent."""
    trusted = {args[0]: lineno for args, lineno in by_relation.get("call_target_trusted", []) if args}
    sensitive = {args[0]: lineno for args, lineno in by_relation.get("call_target_sensitive", []) if args}
    unresolved = {args[0]: lineno for args, lineno in by_relation.get("call_target_unresolved", []) if args}

    # FACT020: must reference declared calls
    for label, mapping, rel_name in [
        ("trusted", trusted, "call_target_trusted"),
        ("sensitive", sensitive, "call_target_sensitive"),
        ("unresolved", unresolved, "call_target_unresolved"),
    ]:
        for cid, lineno in mapping.items():
            if cid not in call_ids:
                errors.append(
                    f"FACT020: {rel_name}('{cid}') references "
                    f"undeclared call (line {lineno})"
                )

    # FACT021: trusted and sensitive are mutually exclusive
    for cid in trusted.keys() & sensitive.keys():
        errors.append(
            f"FACT021: call '{cid}' has both call_target_trusted and "
            f"call_target_sensitive — these are mutually exclusive"
        )

    # FACT022: unresolved and trusted are mutually exclusive
    for cid in unresolved.keys() & trusted.keys():
        errors.append(
            f"FACT022: call '{cid}' has both call_target_unresolved and "
            f"call_target_trusted — these are mutually exclusive"
        )


def _check_barrier_consistency(
    by_relation: dict[str, list[tuple[list[str], int]]],
    action_ids: set[str],
    var_ids: set[str],
    errors: list[str],
) -> None:
    """FACT023-024: barrier facts must reference declared actions/vars."""
    # FACT023: barrier_gate must reference declared action
    for args, lineno in by_relation.get("barrier_gate", []):
        if len(args) >= 1 and args[0] not in action_ids:
            errors.append(
                f"FACT023: barrier_gate('{args[0]}', ...) references "
                f"undeclared action (line {lineno})"
            )

    # FACT024: barrier_sanitize must reference a traceable var
    for args, lineno in by_relation.get("barrier_sanitize", []):
        if len(args) >= 1 and args[0] not in var_ids:
            errors.append(
                f"FACT024: barrier_sanitize('{args[0]}', ...) references "
                f"unknown variable (line {lineno})"
            )


def _check_call_body_refs(
    by_relation: dict[str, list[tuple[list[str], int]]],
    call_ids: set[str],
    errors: list[str],
) -> None:
    """FACT025: call_body_obfuscated/call_body_encoded_binary must reference declared calls."""
    for rel in ("call_body_obfuscated", "call_body_encoded_binary"):
        for args, lineno in by_relation.get(rel, []):
            if len(args) >= 1 and args[0] not in call_ids:
                errors.append(
                    f"FACT025: {rel}('{args[0]}') references "
                    f"undeclared call (line {lineno})"
                )
