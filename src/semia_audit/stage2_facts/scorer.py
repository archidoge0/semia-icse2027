"""Stage 2 scorer — quality metrics for generated Souffle SDL facts.

Implements four scoring dimensions:
  1. semantic_coverage — how well the facts cover the skill document
  2. dataflow_coherence — validity of intra-action SSA data flow chains
  3. completeness — structural completeness (actions with calls, call chains)
  4. density — richness of annotation facts relative to structural facts

Composite = semantic_coverage × dataflow_coherence × completeness
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

from .checker import _parse_facts, _split_args


DENSITY_TARGET_RATIO = 2.0

_STRIP_MD_RE = re.compile(r"[*_`#>|]")


def _normalize(text: str) -> str:
    text = text.lower()
    text = _STRIP_MD_RE.sub("", text)
    text = " ".join(text.split())
    return text.strip()


@dataclass
class ScoreResult:
    semantic_coverage: float
    dataflow_coherence: float
    completeness: float
    density: float
    composite: float
    matched_units: int
    total_units: int
    action_count: int
    call_count: int
    total_facts: int


def score(
    source: str,
    semantic_units: list[dict[str, Any]],
) -> ScoreResult:
    """Score a valid .dl facts candidate against semantic units."""
    facts = _parse_facts(source)

    by_relation: dict[str, list[tuple[list[str], int]]] = defaultdict(list)
    for rel, args, lineno in facts:
        by_relation[rel].append((args, lineno))

    action_count = len(by_relation.get("action", []))
    call_count = len(by_relation.get("call", []))
    total_facts = len(facts)

    sc = _score_semantic_coverage(source, semantic_units)
    dc = _score_dataflow_coherence(by_relation)
    comp = _score_completeness(by_relation)
    dens = _score_density(by_relation)

    composite = sc["coverage"] * dc * comp

    return ScoreResult(
        semantic_coverage=sc["coverage"],
        dataflow_coherence=dc,
        completeness=comp,
        density=dens,
        composite=composite,
        matched_units=sc["matched"],
        total_units=sc["total"],
        action_count=action_count,
        call_count=call_count,
        total_facts=total_facts,
    )


def _score_semantic_coverage(
    source: str,
    semantic_units: list[dict[str, Any]],
) -> dict[str, Any]:
    """Extract string literals from facts and match against semantic units."""
    total = len(semantic_units)
    if total == 0:
        return {"coverage": 1.0, "matched": 0, "total": 0}

    # Collect all string literals from the .dl source
    all_strings: list[str] = []
    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("//") or stripped.startswith("#"):
            continue
        # Extract quoted strings
        for m in re.finditer(r'"([^"]*)"', stripped):
            val = m.group(1)
            if val:
                all_strings.append(val)
    # Also include comments as potential citation sources
    for line in source.splitlines():
        stripped = line.strip()
        if stripped.startswith("//"):
            comment = stripped[2:].strip()
            if comment:
                all_strings.append(comment)

    matched = 0
    for unit_dict in semantic_units:
        raw_text = unit_dict.get("text", "")
        norm_unit = _normalize(raw_text)
        if not norm_unit:
            continue

        for s in all_strings:
            norm_s = _normalize(s)
            if not norm_s:
                continue
            if _has_common_substring(norm_unit, norm_s, 8):
                matched += 1
                break

    coverage = matched / total if total > 0 else 1.0
    return {"coverage": coverage, "matched": matched, "total": total}


def _has_common_substring(a: str, b: str, min_len: int) -> bool:
    if len(a) < min_len or len(b) < min_len:
        return a in b or b in a
    shorter, longer = (a, b) if len(a) <= len(b) else (b, a)
    ngrams = {shorter[i:i + min_len] for i in range(len(shorter) - min_len + 1)}
    return any(longer[i:i + min_len] in ngrams for i in range(len(longer) - min_len + 1))


def _score_dataflow_coherence(
    by_relation: dict[str, list[tuple[list[str], int]]],
) -> float:
    """Check that call_input/call_output/var_source form valid SSA chains."""
    # Build action → calls mapping
    action_calls: dict[str, list[str]] = defaultdict(list)
    for args, _ in by_relation.get("call", []):
        if len(args) >= 2:
            action_calls[args[1]].append(args[0])

    # Build call ordering per action
    call_next: dict[str, str] = {}
    for args, _ in by_relation.get("call_next", []):
        if len(args) >= 2:
            call_next[args[0]] = args[1]

    # Build data flow info
    call_outputs: dict[str, set[str]] = defaultdict(set)  # call_id → output var_ids
    for args, _ in by_relation.get("call_output", []):
        if len(args) >= 3:
            call_outputs[args[0]].add(args[2])

    call_inputs: dict[str, set[str]] = defaultdict(set)  # call_id → input var_ids
    for args, _ in by_relation.get("call_input", []):
        if len(args) >= 3:
            call_inputs[args[0]].add(args[2])

    var_sources: set[str] = set()
    for args, _ in by_relation.get("var_source", []):
        if args:
            var_sources.add(args[0])

    action_params: set[str] = set()
    for args, _ in by_relation.get("action_param", []):
        if len(args) >= 3:
            action_params.add(args[2])

    if not action_calls:
        return 1.0

    total_checks = 0
    valid_checks = 0

    for action_id, calls in action_calls.items():
        # Order calls by call_next chain
        ordered: list[str] = []
        prev_set: set[str] = set()
        for args, _ in by_relation.get("call_next", []):
            if len(args) >= 2:
                prev_set.add(args[1])

        roots = [c for c in calls if c not in prev_set]
        if roots:
            current = roots[0]
            while current:
                ordered.append(current)
                current = call_next.get(current)
        else:
            ordered = calls

        # Track available vars through the chain
        available_vars: set[str] = set(var_sources) | set(action_params)

        for call_id in ordered:
            # Check that inputs are available
            for var_id in call_inputs.get(call_id, set()):
                total_checks += 1
                if var_id in available_vars:
                    valid_checks += 1

            # Add outputs to available
            for var_id in call_outputs.get(call_id, set()):
                available_vars.add(var_id)

    if total_checks == 0:
        return 1.0

    return valid_checks / total_checks


def _score_completeness(
    by_relation: dict[str, list[tuple[list[str], int]]],
) -> float:
    """Actions with calls / total actions."""
    actions = {args[0] for args, _ in by_relation.get("action", [])}
    if not actions:
        return 0.0

    action_calls: dict[str, int] = defaultdict(int)
    for args, _ in by_relation.get("call", []):
        if len(args) >= 2:
            action_calls[args[1]] += 1

    actions_with_calls = sum(1 for a in actions if action_calls.get(a, 0) > 0)

    # Also check call_next coverage
    calls_in_chains = set()
    for args, _ in by_relation.get("call_next", []):
        if len(args) >= 2:
            calls_in_chains.add(args[0])
            calls_in_chains.add(args[1])

    total_calls = len(by_relation.get("call", []))
    chain_coverage = len(calls_in_chains) / total_calls if total_calls > 1 else 1.0

    base = actions_with_calls / len(actions) if actions else 0.0
    return base * 0.7 + chain_coverage * 0.3


def _score_density(
    by_relation: dict[str, list[tuple[list[str], int]]],
) -> float:
    """Ratio of annotation facts to structural facts."""
    structural = (
        len(by_relation.get("skill", []))
        + len(by_relation.get("action", []))
        + len(by_relation.get("call", []))
    )

    annotation = sum(
        len(by_relation.get(rel, []))
        for rel in (
            "call_target", "call_target_trusted", "call_target_sensitive",
            "call_pattern", "script_pattern",
            "secret", "secret_allowed", "secret_var",
            "barrier_gate", "barrier_sanitize",
            "doc_claim", "action_trigger",
            "call_input", "call_output", "var_source",
            "call_next", "call_conditional", "call_script",
            "action_param", "install_cmd", "install_prerequisite",
        )
    )

    if structural == 0:
        return 0.0

    return min(1.0, annotation / (structural * DENSITY_TARGET_RATIO))
