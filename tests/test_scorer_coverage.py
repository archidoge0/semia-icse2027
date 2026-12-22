"""Tests for _score_semantic_coverage refactor.

Verifies the ngram-index implementation matches the citation-only per-pair
_has_common_substring approach across edge cases and real data.
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path
from typing import Any

from semia_audit.stage2_facts.scorer import (
    _normalize,
    _score_semantic_coverage,
)

# ---------------------------------------------------------------------------
# Pairwise reference implementation for oracle comparison
# ---------------------------------------------------------------------------

def _has_common_substring_ref(a: str, b: str, min_len: int) -> bool:
    if len(a) < min_len:
        return a in b
    shorter, longer = (a, b) if len(a) <= len(b) else (b, a)
    ngrams = {shorter[i:i + min_len] for i in range(len(shorter) - min_len + 1)}
    return any(longer[i:i + min_len] in ngrams for i in range(len(longer) - min_len + 1))


def _score_semantic_coverage_ref(
    source: str,
    semantic_units: list[dict[str, Any]],
) -> dict[str, Any]:
    """Check each unit against every citation independently."""
    total = len(semantic_units)
    if total == 0:
        return {"coverage": 1.0, "matched": 0, "total": 0}

    all_strings = [
        line.strip().split(":", 1)[1]
        for line in source.splitlines()
        if line.strip().startswith("// Related text:")
    ]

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
            if _has_common_substring_ref(norm_unit, norm_s, 12):
                matched += 1
                break

    coverage = matched / total if total > 0 else 1.0
    return {"coverage": coverage, "matched": matched, "total": total}


# ---------------------------------------------------------------------------
# Unit tests
# ---------------------------------------------------------------------------

_DL_SOURCE = '''\
// Related text: fetch data from remote API
// Related text: https://api.example.com/data
action("a1", "skill1", "fetch_data").
call("c1", "a1", "http_get").
call_target("c1", "https://api.example.com/data").
call_input("c1", "a1", "v_url").
call_output("c1", "a1", "v_response").
var_source("v_url", "env:API_URL").
'''


class TestSemanticCoverageEdgeCases(unittest.TestCase):

    def test_empty_units(self):
        result = _score_semantic_coverage(_DL_SOURCE, [])
        self.assertEqual(result, {"coverage": 1.0, "matched": 0, "total": 0})

    def test_empty_source(self):
        units = [{"text": "some unit text here for matching"}]
        result = _score_semantic_coverage("", units)
        self.assertEqual(result["matched"], 0)

    def test_exact_string_match(self):
        units = [{"text": "https://api.example.com/data"}]
        result = _score_semantic_coverage(_DL_SOURCE, units)
        self.assertEqual(result["matched"], 1)

    def test_partial_overlap_long(self):
        units = [{"text": "we call http_get to fetch data from remote API endpoint"}]
        result = _score_semantic_coverage(_DL_SOURCE, units)
        ref = _score_semantic_coverage_ref(_DL_SOURCE, units)
        self.assertEqual(result["matched"], ref["matched"])

    def test_short_unit_substring(self):
        units = [{"text": "fetch"}]
        result = _score_semantic_coverage(_DL_SOURCE, units)
        ref = _score_semantic_coverage_ref(_DL_SOURCE, units)
        self.assertEqual(result["matched"], ref["matched"])

    def test_short_string_in_source(self):
        source = '// Related text: api\ncall_target("c1", "api").\n'
        units = [{"text": "the api is called here"}]
        result = _score_semantic_coverage(source, units)
        ref = _score_semantic_coverage_ref(source, units)
        self.assertEqual(result["matched"], ref["matched"])
        self.assertEqual(result["matched"], 0)

    def test_only_citations_supply_evidence(self):
        source = '// ordinary comment containing a long quote\nctrl("a", "b", "T").\n'
        source += 'claim("no_credential_storage").\n// Related text: unrelated'
        units = [
            {"text": "install the required dependencies"},
            {"text": "ordinary comment containing a long quote"},
            {"text": "no_credential_storage"},
            {"text": "Related text:"},
        ]
        self.assertEqual(_score_semantic_coverage(source, units)["matched"], 0)

    def test_no_match(self):
        units = [{"text": "completely unrelated zebra crossing traffic"}]
        result = _score_semantic_coverage(_DL_SOURCE, units)
        self.assertEqual(result["matched"], 0)

    def test_comment_match(self):
        units = [{"text": "fetch data from remote API"}]
        result = _score_semantic_coverage(_DL_SOURCE, units)
        ref = _score_semantic_coverage_ref(_DL_SOURCE, units)
        self.assertEqual(result["matched"], ref["matched"])
        self.assertEqual(result["matched"], 1)

    def test_multiple_units_mixed(self):
        units = [
            {"text": "https://api.example.com/data"},
            {"text": "totally unrelated content here xyz"},
            {"text": "fetch data from remote API"},
            {"text": ""},
        ]
        result = _score_semantic_coverage(_DL_SOURCE, units)
        ref = _score_semantic_coverage_ref(_DL_SOURCE, units)
        self.assertEqual(result["matched"], ref["matched"])
        self.assertEqual(result["total"], ref["total"])

    def test_normalization_case_insensitive(self):
        units = [{"text": "HTTPS://API.EXAMPLE.COM/DATA"}]
        result = _score_semantic_coverage(_DL_SOURCE, units)
        self.assertEqual(result["matched"], 1)


class TestSemanticCoverageRealData(unittest.TestCase):
    """Compare new vs reference on real stage2 artifacts if available."""

    SKILL_DIR = Path(__file__).parent / "fixtures/coverage"

    @unittest.skipUnless(
        (SKILL_DIR / "stage2_skill_facts_1.dl").exists()
        and (SKILL_DIR / "stage1_semantic_units.json").exists(),
        "Real artifacts not available",
    )
    def test_real_skill_matches_reference(self):
        source = (self.SKILL_DIR / "stage2_skill_facts_1.dl").read_text()
        data = json.loads((self.SKILL_DIR / "stage1_semantic_units.json").read_text())
        units = data.get("units", [])

        result = _score_semantic_coverage(source, units)
        ref = _score_semantic_coverage_ref(source, units)

        self.assertEqual(result["matched"], ref["matched"])
        self.assertEqual(result["total"], ref["total"])
        self.assertAlmostEqual(result["coverage"], ref["coverage"], places=6)


if __name__ == "__main__":
    unittest.main()
