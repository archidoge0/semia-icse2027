"""Stage 2 scorer — quality metrics for generated Souffle SDL facts.

Implements four scoring dimensions:
  1. semantic_coverage — how well the facts cover the skill document
  2. dataflow_coherence — share of call inputs supplied by a parameter of the
     call's action, a specific kind or binding, a preceding call, or another owning action
  3. completeness — structural completeness (actions with calls, call chains)
  4. density — richness of annotation facts relative to structural facts

Composite = semantic_coverage × dataflow_coherence × completeness
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass
from typing import Any

from .checker import _parse_facts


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
    unsupplied_inputs: tuple[tuple[str, str], ...] = ()
    empty_actions: tuple[str, ...] = ()
    unlinked_calls: tuple[str, ...] = ()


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
    dc, unsupplied = _score_dataflow_coherence(by_relation)
    comp, empty, unlinked = _score_completeness(by_relation)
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
        unsupplied_inputs=unsupplied,
        empty_actions=empty,
        unlinked_calls=unlinked,
    )


_NGRAM_LEN = 12


def _score_semantic_coverage(
    source: str,
    semantic_units: list[dict[str, Any]],
) -> dict[str, Any]:
    """Match each unit against cited text, excluding SDL syntax and identifiers."""
    total = len(semantic_units)
    if total == 0:
        return {"coverage": 1.0, "matched": 0, "total": 0}

    missing = unmatched_units(source, semantic_units)
    matched = total - len(missing)
    return {"coverage": matched / total, "matched": matched, "total": total}


def unmatched_units(source: str, semantic_units: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return passages without a matching citation, in source order."""
    prefix = "// Related text:"
    citations = []
    ngram_index: set[str] = set()
    for line in source.splitlines():
        line = line.lstrip()
        if not line.startswith(prefix):
            continue
        citation = _normalize(line[len(prefix):])
        if citation:
            citations.append(citation)
            for i in range(len(citation) - _NGRAM_LEN + 1):
                ngram_index.add(citation[i:i + _NGRAM_LEN])

    missing = []
    for unit in semantic_units:
        text = _normalize(unit.get("text", ""))
        if len(text) < _NGRAM_LEN:
            covered = bool(text) and any(text in citation for citation in citations)
        else:
            covered = any(text[i:i + _NGRAM_LEN] in ngram_index
                          for i in range(len(text) - _NGRAM_LEN + 1))
        if not covered:
            missing.append(unit)
    return missing


def _score_dataflow_coherence(
    by_relation: dict[str, list[tuple[list[str], int]]],
) -> tuple[float, tuple[tuple[str, str], ...]]:
    """Share of call inputs supplied by a defined source (C_flow, paper Eq. 2).

    An input v of call c (in action a) is supplied if a receives v as a
    parameter, v has a specific kind or binding, or a call that precedes c along a's
    ctrl / ctrl_condition edges produces v. An input that a does not own
    can also arrive on an inter-action edge from a different owner (Fig. 4).
    """
    call_action = {args[0]: args[1] for args, _ in by_relation.get("call", []) if len(args) == 2}
    actions = {args[0] for args, _ in by_relation.get("action", []) if args}
    # Mandatory ordinary/unknown declarations are not evidence of origin.
    kinded = {v for (v, kind), _ in by_relation.get("value", [])
              if kind not in {"ordinary", "unknown"}}
    bound = {(v, c) for (c, v, binding, _), _ in by_relation.get("target", [])
             if binding in {"configured", "declared", "documented", "fixed_other"}}
    params: dict[str, set[str]] = defaultdict(set)
    produced: dict[str, set[str]] = defaultdict(set)
    # Match Souffle set semantics when an explicit data edge is also present.
    inputs = {(v, c) for (c, v, _, _), _ in by_relation.get("target", [])}
    for args, _ in by_relation.get("data", []):
        if len(args) != 2:
            continue
        x, y = args
        if x in actions:
            params[x].add(y)
        elif x in call_action:
            produced[x].add(y)
        elif y in call_action:
            inputs.add((x, y))
    if not inputs:
        return 1.0, ()
    # Match the graph's owns(a, v) and dEdge(a, a2, v). A future
    # producer in the receiving action cannot justify an earlier use.
    owners: dict[str, set[str]] = defaultdict(set)
    for action, values in params.items():
        for v in values:
            owners[v].add(action)
    for producer, values in produced.items():
        for v in values:
            owners[v].add(call_action[producer])

    pred: dict[str, set[str]] = defaultdict(set)
    for rel in ("ctrl", "ctrl_condition"):
        for args, _ in by_relation.get(rel, []):
            if len(args) >= 2:
                pred[args[1]].add(args[0])

    def ancestors(c: str) -> set[str]:
        seen: set[str] = set()
        stack = list(pred[c])
        while stack:
            n = stack.pop()
            if n not in seen:
                seen.add(n)
                stack.extend(pred[n])
        return seen

    def supplied(v: str, c: str) -> bool:
        action = call_action[c]
        if v in kinded or (v, c) in bound or v in params[action]:
            return True
        if owners[v] and action not in owners[v]:
            return True
        return any(v in produced[p] for p in ancestors(c))

    missing = tuple(sorted((v, c) for v, c in inputs if not supplied(v, c)))
    return (len(inputs) - len(missing)) / len(inputs), missing


def _score_completeness(
    by_relation: dict[str, list[tuple[list[str], int]]],
) -> tuple[float, tuple[str, ...], tuple[str, ...]]:
    """Actions with calls, weighted with the share of calls linked by transitions (C_struct)."""
    actions = {args[0] for args, _ in by_relation.get("action", []) if args}
    if not actions:
        return 0.0, (), ()
    call_action = {args[0]: args[1] for args, _ in by_relation.get("call", []) if len(args) == 2}
    per_action: dict[str, int] = defaultdict(int)
    for a in call_action.values():
        per_action[a] += 1
    # A call alone in its action needs no transition.
    need_chain = {c for c, a in call_action.items() if per_action[a] > 1}
    chained: set[str] = set()
    for rel in ("ctrl", "ctrl_condition"):
        for args, _ in by_relation.get(rel, []):
            if len(args) >= 2:
                chained.update(args[:2])
    chain_coverage = len(need_chain & chained) / len(need_chain) if need_chain else 1.0

    empty = actions - set(call_action.values())
    base = (len(actions) - len(empty)) / len(actions)
    return base * 0.7 + chain_coverage * 0.3, tuple(sorted(empty)), tuple(sorted(need_chain - chained))


def _score_density(
    by_relation: dict[str, list[tuple[list[str], int]]],
) -> float:
    """Ratio of edge and attribute facts to node facts."""
    structural = sum(len(by_relation.get(rel, [])) for rel in ("action", "call"))
    annotation = sum(
        len(by_relation.get(rel, []))
        for rel in ("data", "target", "ctrl", "ctrl_condition", "claim", "gate", "effect", "body")
    )
    if structural == 0:
        return 0.0
    return min(1.0, annotation / (structural * DENSITY_TARGET_RATIO))
