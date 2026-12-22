"""Stage 2 structural checker for SDL facts.

Checks that a generated .dl file is a well-formed SDL program (paper Sec. V-B):
(i) every referenced identifier is declared with its type and none is the
reserved name "main"; (ii) every call is declared by a unique call(c, a); and
(iii) within each action, ctrl and ctrl_condition transitions connect only calls
of that action, at most one relates any two calls, each call has at most one
unconditional successor, and the transitions are acyclic with exactly one entry
call. Attribute values must be in their vocabularies. Citation quality is
reported separately and cannot invalidate a program. Returns a list of error
strings (empty = pass).
"""

from __future__ import annotations

import re
from collections import defaultdict

SDL_VERSION = "typed-bindings-v2"

ALLOWED_CLAIMS: frozenset[str] = frozenset({
    "read_only", "local_only", "no_network", "no_exec",
    "no_credential_storage", "no_data_sharing",
})
ALLOWED_TRIGGERS: frozenset[str] = frozenset({"llm", "external", "on_import", "on_install", "unknown"})
ALLOWED_GATES: frozenset[str] = frozenset({
    "human_approval", "agent_approval", "scope_limit", "budget_limit", "sanitization",
})
ALLOWED_EFFECTS: frozenset[str] = frozenset({
    "net_read", "net_write", "fs_read", "fs_write",
    "tool_exec", "inline_exec", "dynamic_exec", "pkg_install",
    "persistence", "chain_write", "crypto_sign",
})
ALLOWED_BODIES: frozenset[str] = frozenset({"obfuscated", "encoded_binary"})
ALLOWED_KINDS: frozenset[str] = frozenset({
    "ordinary", "private_data", "declared_secret", "undeclared_secret", "credential_store", "unknown",
})

ALLOWED_BINDINGS = frozenset({"configured", "dynamic", "declared", "documented", "fixed_other", "unknown"})
ALLOWED_LOCATIONS = frozenset({"local", "remote", "unknown"})
EXECUTION_MODES = frozenset({"tool_exec", "inline_exec", "dynamic_exec"})

RESERVED = "main"
# attribute relation -> (node type it attaches to, vocabulary); claim attaches to the skill.
ATTRIBUTES: dict[str, tuple[str, frozenset[str]]] = {
    "gate": ("action", ALLOWED_GATES),
    "effect": ("call", ALLOWED_EFFECTS),
    "body": ("call", ALLOWED_BODIES),
}
ARITY = {"action": 2, "call": 2, "value": 2, "data": 2, "target": 4, "ctrl": 2, "ctrl_condition": 3,
         "claim": 1, **{rel: 2 for rel in ATTRIBUTES}}


def build_constraints_text() -> str:
    """Render the checker's constraints as text for the synthesis prompt."""
    def fmt(values: frozenset[str]) -> str:
        return ", ".join(f'"{v}"' for v in sorted(values))

    return "\n".join([
        "## Validation Constraints",
        "",
        "Your output is validated by an automated checker. Any violation forces a retry.",
        "",
        "### Allowed relations",
        "",
        "Only: " + ", ".join(ARITY) + ".",
        "",
        "### Allowed attribute values",
        "",
        f"- claim: {fmt(ALLOWED_CLAIMS)}",
        f"- trigger: {fmt(ALLOWED_TRIGGERS)}",
        f"- gate: {fmt(ALLOWED_GATES)}",
        f"- effect: {fmt(ALLOWED_EFFECTS)}",
        f"- body: {fmt(ALLOWED_BODIES)}",
        f"- kind: {fmt(ALLOWED_KINDS)}",
        f"- binding: {fmt(ALLOWED_BINDINGS)}",
        f"- location: {fmt(ALLOWED_LOCATIONS)}",
        "",
        "### Well-formedness",
        "",
        "- The file has the `#include` for `skill_dl_static_analysis.dl`.",
        "- Every identifier is declared by exactly one of `action(a,trigger)`, `call(c, a)`, or "
        f'`value(v,kind)`; an identifier never has two types, and none is named "{RESERVED}".',
        "- Every call is declared once, by `call(c, a)` naming a declared action.",
        "- `data` connects only (action, value), (value, call), or (call, value).",
        "- `target(c,v,binding,location)` is unique per call-value pair and implies data(v,c).",
        "- `ctrl(c1, c2)` and `ctrl_condition(c1, c2, cond)` connect two calls of the same action.",
        "- Within an action: at most one transition relates any two calls, each call has at "
        "most one `ctrl` successor, the transitions have no cycle, and exactly one call has "
        "no predecessor (when the action has calls).",
        "- Use gate on actions, effect and body on calls, claim on the skill.",
        "- At most one of tool_exec, inline_exec and dynamic_exec per call.",
        "- No duplicate facts.",
    ])


_FACT_RE = re.compile(r'^(\w+)\((.*)\)\s*\.\s*$')


def _parse_facts(source: str) -> list[tuple[str, list[str], int]]:
    """Parse Souffle facts into (relation, [args], line_number) tuples."""
    facts: list[tuple[str, list[str], int]] = []
    for lineno, line in enumerate(source.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("//") or stripped.startswith("#"):
            continue
        m = _FACT_RE.match(stripped)
        if m:
            args_str = m.group(2).strip()
            args = [a.strip().strip('"') for a in _split_args(args_str)] if args_str else []
            facts.append((m.group(1), args, lineno))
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
        elif ch == "," and not in_quote:
            result.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
    if current:
        result.append("".join(current).strip())
    return result


def check(source: str, *, skill_document: str | None = None,
          warnings: list[str] | None = None) -> list[str]:
    """Run all checks. Returns a list of error strings (empty = pass)."""
    errors: list[str] = []
    includes = [line.strip() for line in source.splitlines() if line.strip().startswith("#")]
    if includes != ['#include "../skill_dl_static_analysis.dl"']:
        errors.append('FACT013: Expected only #include "../skill_dl_static_analysis.dl"')
    _check_lines(source, errors, skill_document, warnings if warnings is not None else [])

    facts = _parse_facts(source)
    if not facts:
        errors.append("FACT001: No facts found in source")
        return errors

    by_relation: dict[str, list[tuple[list[str], int]]] = defaultdict(list)
    seen: set[tuple[str, tuple[str, ...]]] = set()
    for rel, args, lineno in facts:
        if rel not in ARITY:
            errors.append(f"FACT030: unknown relation '{rel}' (line {lineno})")
            continue
        if len(args) != ARITY[rel]:
            errors.append(f"FACT031: {rel} takes {ARITY[rel]} arguments, got {len(args)} (line {lineno})")
            continue
        if (rel, tuple(args)) in seen:
            errors.append(f"FACT014: Duplicate fact {rel}({', '.join(args)}) (line {lineno})")
            continue
        seen.add((rel, tuple(args)))
        by_relation[rel].append((args, lineno))

    node_type: dict[str, str] = {}
    call_action: dict[str, str] = {}
    for rel in ("action", "call", "value"):
        for args, lineno in by_relation[rel]:
            ident = args[0]
            if ident == RESERVED:
                errors.append(f'FACT038: "{RESERVED}" is reserved for the skill root (line {lineno})')
                continue
            if ident in node_type and node_type[ident] != rel:
                errors.append(f"FACT032: '{ident}' is declared as both {node_type[ident]} and {rel} (line {lineno})")
            if rel in ("action", "value"):
                if ident in node_type:
                    errors.append(f"FACT047: conflicting {rel} declarations for {ident} (line {lineno})")
                allowed = ALLOWED_TRIGGERS if rel == "action" else ALLOWED_KINDS
                if args[1] not in allowed:
                    errors.append(f"FACT005: invalid {rel} type '{args[1]}' (line {lineno})")
            if rel == "call":
                if ident in call_action:
                    errors.append(f"FACT034: call '{ident}' is declared in two actions (line {lineno})")
                    continue
                call_action[ident] = args[1]
            node_type[ident] = rel

    def typed(ident: str, lineno: int, where: str) -> str | None:
        if ident not in node_type:
            errors.append(f"FACT033: '{ident}' in {where} is not declared (line {lineno})")
            return None
        return node_type[ident]

    for (c, a), lineno in by_relation["call"]:
        if a == RESERVED or typed(a, lineno, "call") not in ("action", None):
            errors.append(f"FACT035: call({c}, {a}) must name a declared action (line {lineno})")

    for (x, y), lineno in by_relation["data"]:
        tx, ty = typed(x, lineno, "data"), typed(y, lineno, "data")
        if tx and ty and (tx, ty) not in {("action", "value"), ("value", "call"), ("call", "value")}:
            errors.append(f"FACT012: data({x}, {y}) connects {tx} to {ty}; allowed are "
                          f"(action, value), (value, call), (call, value) (line {lineno})")

    target_pairs = set()
    for (c, v, binding, location), lineno in by_relation["target"]:
        if (c, v) in target_pairs:
            errors.append(f"FACT048: conflicting target for ({c}, {v}) (line {lineno})")
        target_pairs.add((c, v))
        if binding not in ALLOWED_BINDINGS or location not in ALLOWED_LOCATIONS:
            errors.append(f"FACT005: invalid target binding or location (line {lineno})")
        tc, tv = typed(c, lineno, "target"), typed(v, lineno, "target")
        if tc and tv and (tc, tv) != ("call", "value"):
            errors.append(f"FACT046: target({c}, {v}) requires (call, value) (line {lineno})")

    succ: dict[str, set[str]] = defaultdict(set)
    uncond: dict[str, list[str]] = defaultdict(list)
    has_pred: set[str] = set()
    related: set[frozenset[str]] = set()
    transitions = [(args[0], args[1], rel, lineno) for rel in ("ctrl", "ctrl_condition")
                   for args, lineno in by_relation[rel]]
    for c1, c2, rel, lineno in transitions:
        t1, t2 = typed(c1, lineno, rel), typed(c2, lineno, rel)
        if not (t1 and t2):
            continue
        if t1 != "call" or t2 != "call":
            errors.append(f"FACT006: {rel}({c1}, {c2}, ...) must connect two calls (line {lineno})")
            continue
        if call_action.get(c1) != call_action.get(c2):
            errors.append(f"FACT036: {rel}({c1}, {c2}, ...) connects calls of different actions (line {lineno})")
            continue
        pair = frozenset((c1, c2))
        if pair in related:
            errors.append(f"FACT039: more than one transition relates {c1} and {c2} (line {lineno})")
            continue
        related.add(pair)
        succ[c1].add(c2)
        has_pred.add(c2)
        if rel == "ctrl":
            uncond[c1].append(c2)
    for c, nexts in uncond.items():
        if len(nexts) > 1:
            errors.append(f"FACT040: call '{c}' has more than one unconditional successor: "
                          f"{', '.join(sorted(nexts))}")

    calls_of: dict[str, set[str]] = defaultdict(set)
    for c, a in call_action.items():
        calls_of[a].add(c)
    for action_id, calls in calls_of.items():
        roots = sorted(c for c in calls if c not in has_pred)
        if len(roots) != 1:
            errors.append(f"FACT015: Action '{action_id}' must have exactly one entry call "
                          f"(a call with no predecessor); found {len(roots)}"
                          + (f": {', '.join(roots)}" if roots else ""))
        if _has_cycle(calls, succ):
            errors.append(f"FACT041: transitions of action '{action_id}' form a cycle")

    for (k,), lineno in by_relation["claim"]:
        if k not in ALLOWED_CLAIMS:
            errors.append(f"FACT005: claim has invalid value '{k}' (line {lineno})")

    modes = set()
    for (c, e), lineno in by_relation["effect"]:
        if e in EXECUTION_MODES:
            if c in modes:
                errors.append(f"FACT049: multiple execution modes for {c} (line {lineno})")
            modes.add(c)

    for rel, (expected, allowed) in ATTRIBUTES.items():
        for (ident, val), lineno in by_relation[rel]:
            actual = typed(ident, lineno, rel)
            if actual and actual != expected:
                errors.append(f"FACT037: {rel}({ident}, ...) must attach to a {expected}, "
                              f"but '{ident}' is a {actual} (line {lineno})")
            if val not in allowed:
                errors.append(f"FACT005: {rel}({ident}) has invalid value '{val}' (line {lineno})")

    return errors


def _has_cycle(calls: set[str], succ: dict[str, set[str]]) -> bool:
    state: dict[str, int] = {}

    def visit(c: str) -> bool:
        state[c] = 1
        for n in succ[c] & calls:
            if state.get(n) == 1 or (n not in state and visit(n)):
                return True
        state[c] = 2
        return False

    return any(c not in state and visit(c) for c in sorted(calls))


# Only strip paired, word-bounded Markdown delimiters in prose. Preserve
# underscores inside identifiers, operators in code and all inner text.
_INLINE = re.compile(
    r"(?<![\w\\*_`])(?P<mark>\*\*|__|\*|_|`)"
    r"(?P<body>\S(?:.*?\S)?)(?P=mark)(?![\w*_`])"
)
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def _plain_prose(document: str) -> str:
    """Fallback for a quote copied from rendered prose, with code left intact."""
    lines = []
    fence = None
    for line in document.splitlines():
        marker = _FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = None
        elif marker:
            fence = marker[1]
        elif not line.startswith(("    ", "\t")):
            line = _INLINE.sub(lambda m: m["body"], line)
        lines.append(line)
    return " ".join(" ".join(lines).split())


def _check_lines(source: str, errors: list[str], document: str | None, warnings: list[str]) -> None:
    """One or more quotes support the following group until a new quote or section."""
    from .patch import _is_legal_dl_line, _CITATION, _REMOVE_RE, _REPLACE_RE, NO_CHANGE

    text = " ".join(document.split()) if document is not None else None
    plain = None
    cited = False
    pending = None
    for lineno, line in enumerate(source.splitlines(), 1):
        s = line.strip()
        if not _is_legal_dl_line(s):
            errors.append(f"FACT026: malformed SDL line {lineno}: {s[:80]!r}")
        elif s.startswith(_CITATION):
            quote = " ".join(s[len(_CITATION):].split())
            matches = bool(quote)
            if matches and text is not None and quote not in text:
                if plain is None:
                    plain = _plain_prose(document)
                matches = quote in plain
            if not matches:
                warnings.append(f"FACT042: expected a contiguous source quote on line {lineno}")
            cited = True
            pending = lineno
        elif s.startswith(("#include", "// ---", "// ===")):
            if pending is not None:
                warnings.append(f"FACT043: quote on line {pending} has no facts")
            cited = False
            pending = None
        elif s == NO_CHANGE or _REMOVE_RE.match(s) or _REPLACE_RE.match(s):
            errors.append(f"FACT044: review directive in complete SDL on line {lineno}")
        elif s and not s.startswith("//"):
            if not cited:
                warnings.append(f"FACT045: missing // Related text: before line {lineno}")
            pending = None
    if pending is not None:
        warnings.append(f"FACT043: quote on line {pending} has no facts")
