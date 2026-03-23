"""Stage 2 scorer — quality metrics for rough contract candidates.

Implements the composite score from docs/semia_audit/stage2/scorer.md:
  score = semantic_coverage × element_utilization

Non-redundancy is reported but excluded from the composite because it is
dominated by source-document repetition rather than contract quality.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from typing import Any

_STRIP_MD_RE = re.compile(r"[*_`#>|]")


def _normalize(text: str) -> str:
    text = text.lower()
    text = _STRIP_MD_RE.sub("", text)
    text = " ".join(text.split())
    return text.strip()


@dataclass
class ScoreResult:
    semantic_coverage: float
    non_redundancy: float
    element_utilization: float
    composite: float
    matched_units: int
    total_units: int
    action_count: int
    total_elements: int


def score(
    source: str,
    semantic_units: list[dict[str, Any]],
) -> ScoreResult:
    """Score a valid rough contract candidate against semantic units."""
    elements = _extract_elements(source)
    total_elements = len(elements)
    action_count = sum(1 for e in elements if e.kind == "action")
    total_units = len(semantic_units)

    if total_units == 0:
        return ScoreResult(
            semantic_coverage=1.0,
            non_redundancy=1.0,
            element_utilization=1.0 if total_elements == 0 else 0.0,
            composite=1.0 if total_elements == 0 else 0.0,
            matched_units=0,
            total_units=0,
            action_count=action_count,
            total_elements=total_elements,
        )

    unit_match_counts: list[int] = []
    elements_with_match: set[int] = set()

    for unit_dict in semantic_units:
        raw_text = unit_dict.get("text", "")
        norm_unit = _normalize(raw_text)
        if not norm_unit:
            unit_match_counts.append(0)
            continue

        match_count = 0
        for ei, elem in enumerate(elements):
            if _unit_matches_element(norm_unit, elem):
                match_count += 1
                elements_with_match.add(ei)

        unit_match_counts.append(match_count)

    matched_units = sum(1 for c in unit_match_counts if c > 0)
    total_match_events = sum(unit_match_counts)

    semantic_coverage = matched_units / total_units
    non_redundancy = (
        matched_units / total_match_events if total_match_events > 0 else 1.0
    )
    element_utilization = (
        len(elements_with_match) / total_elements if total_elements > 0 else 1.0
    )
    composite = semantic_coverage * element_utilization

    return ScoreResult(
        semantic_coverage=semantic_coverage,
        non_redundancy=non_redundancy,
        element_utilization=element_utilization,
        composite=composite,
        matched_units=matched_units,
        total_units=total_units,
        action_count=action_count,
        total_elements=total_elements,
    )


def _unit_matches_element(norm_unit: str, elem: "_Element") -> bool:
    for rt in elem.related_texts:
        norm_rt = _normalize(rt)
        if not norm_rt:
            continue
        if len(norm_unit) <= 8:
            if norm_unit in norm_rt:
                return True
        else:
            if _has_common_substring(norm_unit, norm_rt, 8):
                return True
    return False


def _has_common_substring(a: str, b: str, min_len: int) -> bool:
    """Check if *b* contains any contiguous substring of *a* of length >= *min_len*."""
    for start in range(len(a) - min_len + 1):
        sub = a[start : start + min_len]
        if sub in b:
            return True
    return False


@dataclass
class _Element:
    kind: str  # "message", "policy", "global", "action"
    name: str
    related_texts: list[str] = field(default_factory=list)


def _extract_elements(source: str) -> list[_Element]:
    tree = ast.parse(source)
    elements: list[_Element] = []

    contract_cls: ast.ClassDef | None = None
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == "RoughSkillContract":
            contract_cls = node
            continue

        if isinstance(node, ast.ClassDef):
            elements.append(_Element(
                kind="message",
                name=node.name,
                related_texts=_extract_related_texts(_get_docstring(node)),
            ))
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            elements.append(_Element(
                kind="policy",
                name=node.name,
                related_texts=_extract_related_texts(_get_docstring(node)),
            ))

    if contract_cls is not None:
        prev_ann_name: str | None = None
        for node in contract_cls.body:
            if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                prev_ann_name = node.target.id
                continue
            if prev_ann_name is not None and isinstance(node, ast.Expr):
                val = node.value
                if isinstance(val, ast.Constant) and isinstance(val.value, str):
                    elements.append(_Element(
                        kind="global",
                        name=prev_ann_name,
                        related_texts=_extract_related_texts(val.value),
                    ))
                    prev_ann_name = None
                    continue
            prev_ann_name = None

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                elements.append(_Element(
                    kind="action",
                    name=node.name,
                    related_texts=_extract_related_texts(_get_docstring(node)),
                ))

    return elements


_RELATED_TEXT_RE = re.compile(
    r"Related text:\s*\n(.*?)(?:\n\s*(?:Unresolved|Rules):|$)",
    re.DOTALL,
)


def _extract_related_texts(docstring: str | None) -> list[str]:
    """Extract individual bullet strings from a ``Related text:`` section."""
    if not docstring:
        return []
    texts: list[str] = []
    for match in _RELATED_TEXT_RE.finditer(docstring):
        block = match.group(1)
        for line in block.strip().splitlines():
            line = line.strip()
            if line.startswith("- "):
                line = line[2:].strip()
            if line.startswith('"') and line.endswith('"'):
                line = line[1:-1]
            if line:
                texts.append(line)
    return texts


def _get_docstring(node: Any) -> str | None:
    body = getattr(node, "body", None)
    if not body or not isinstance(body, list):
        return None
    first = body[0]
    if isinstance(first, ast.Expr):
        val = first.value
        if isinstance(val, ast.Constant) and isinstance(val.value, str):
            return val.value
    return None


# ---------------------------------------------------------------------------
# Structural diff between two rough contract sources
# ---------------------------------------------------------------------------

_ELEMENT_KINDS = ("action", "message", "policy", "global")


@dataclass
class DiffResult:
    added: list[tuple[str, str]]
    removed: list[tuple[str, str]]
    retained: list[tuple[str, str]]
    renamed: list[dict[str, Any]]
    counts: dict[str, dict[str, int]]


def structural_diff(
    old_source: str,
    new_source: str,
    rename_threshold: float = 0.6,
) -> DiffResult:
    """Compare two rough contracts and return element-level structural diff."""
    old_elems = _extract_elements(old_source)
    new_elems = _extract_elements(new_source)

    old_pairs = {(e.kind, e.name) for e in old_elems}
    new_pairs = {(e.kind, e.name) for e in new_elems}

    retained = sorted(old_pairs & new_pairs)
    only_old = old_pairs - new_pairs
    only_new = new_pairs - old_pairs

    renamed: list[dict[str, Any]] = []
    matched_old: set[tuple[str, str]] = set()
    matched_new: set[tuple[str, str]] = set()

    for kind in _ELEMENT_KINDS:
        old_of_kind = [(k, n) for k, n in only_old if k == kind]
        new_of_kind = [(k, n) for k, n in only_new if k == kind]
        if not old_of_kind or not new_of_kind:
            continue

        pairs: list[tuple[float, tuple[str, str], tuple[str, str]]] = []
        for op in old_of_kind:
            for np_ in new_of_kind:
                ratio = SequenceMatcher(None, op[1], np_[1]).ratio()
                if ratio >= rename_threshold:
                    pairs.append((ratio, op, np_))

        pairs.sort(key=lambda x: -x[0])
        for ratio, op, np_ in pairs:
            if op in matched_old or np_ in matched_new:
                continue
            renamed.append({
                "old": op[1],
                "new": np_[1],
                "kind": kind,
                "similarity": round(ratio, 4),
            })
            matched_old.add(op)
            matched_new.add(np_)

    added = sorted(only_new - matched_new)
    removed = sorted(only_old - matched_old)

    counts: dict[str, dict[str, int]] = {}
    for kind in _ELEMENT_KINDS:
        counts[kind] = {
            "old": sum(1 for e in old_elems if e.kind == kind),
            "new": sum(1 for e in new_elems if e.kind == kind),
        }

    return DiffResult(
        added=added,
        removed=removed,
        retained=retained,
        renamed=renamed,
        counts=counts,
    )
