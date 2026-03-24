# Stage 2 Scorer

## Purpose

The Stage 2 scorer computes a quality score for each valid rough contract
candidate. The score is used by the reviewer-chain synthesis loop to decide
whether to accept or reject each iteration.

## Input

- A valid `stage2_rough_contract.py` candidate (already passed validation)
- `stage1_semantic_units.json` (ground truth semantic units from Stage 1)

## Metrics

### Semantic coverage

Measures how much of the original skill document the rough contract preserves.

For each semantic unit in `stage1_semantic_units.json`, check whether any
`Related text:` string in the rough contract (across all elements: messages,
policies, globals, constants, and actions) matches the unit after
normalization using the two-tier rule:

- **Short unit** (normalized text ≤ 8 characters): the Related text contains
  the entire normalized unit text as an exact substring.
- **Long unit** (normalized text > 8 characters): the Related text contains a
  contiguous substring of 8 or more characters from the normalized unit text.

```
semantic_coverage = matched_units / total_units
```

Normalization: lowercase, collapse whitespace, strip markdown formatting
characters (`*`, `_`, `` ` ``, `#`, `>`, `|`).

See `docs/semia_audit/stage1/overview.md` § Coverage Metric for the
authoritative match method and normalization specification.

### Non-redundancy

Measures whether semantic units are distributed across distinct elements rather
than duplicated across many elements.

For each matched semantic unit, count how many distinct elements (message
classes, policy functions, globals/constants, and action methods) match it.
Call this `match_count_i`.

```
total_match_events = Σ match_count_i    (summed over all matched units)
unique_matched     = count of matched units (each counted once)
non_redundancy     = unique_matched / total_match_events
```

- When every matched unit is matched by exactly one element (ideal partition):
  `non_redundancy = 1`.
- When every matched unit is duplicated across K elements:
  `non_redundancy = 1/K`.

### Element utilization

Measures whether every declared element in the rough contract is grounded in
the source document.

An element is any message class, policy function, global/constant annotation,
or action method in the emitted file.

```
element_utilization = elements_with_at_least_one_match / total_elements
```

- When every declared element matches at least one semantic unit:
  `element_utilization = 1`.
- When only a few elements have document grounding:
  `element_utilization` approaches 0.

## Composite Score

```
score = semantic_coverage × element_utilization
```

The two factors address orthogonal failure modes:

| Factor                | Failure mode it penalizes          |
| --------------------- | ---------------------------------- |
| `semantic_coverage`   | Information loss (missing content) |
| `element_utilization` | Structural inflation (unjustified or hallucinated elements) |

The multiplicative form ensures that a severe deficiency in either dimension
pulls the score down without requiring tunable weights.

Non-redundancy is **excluded** from the composite score because it is dominated
by source-document repetition (e.g. a skill with nine markdown files repeating
the same content will always yield low non-redundancy, regardless of contract
quality). It remains a reported metric for cross-iteration stability monitoring.

## Accept/Reject

A candidate is accepted if:

```
new_score >= current_best_score
```

### Tie-breaking

If two candidates have the same score, the current-best candidate is retained
(the earlier accepted iteration wins).

## Related Text Overlap Check

The checker detects pairs of elements whose `Related text:` citation sets
overlap by more than 50% (measured against the smaller set). Overlapping
elements indicate redundant splits that should be merged or differentiated.
This check is a validation error fed back to the LLM during retry, preventing
unbounded element inflation across review iterations.

## Structural Diff

When the reviewer chain produces a new candidate from an existing one, a
structural diff is computed between the parent contract and the new candidate.

### Elements

An element is a `(kind, name)` pair extracted from the Python AST, where
`kind` is one of `"action"`, `"message"`, `"policy"`, or `"global"`.

### Algorithm

1. Extract all elements from the old (parent) and new (candidate) sources.
2. Build `(kind, name)` sets for both.
3. **Retained**: intersection of old and new sets (exact name match within the
   same kind).
4. **Rename detection**: for each kind, unmatched old and new names are compared
   pairwise using `difflib.SequenceMatcher.ratio()`. Pairs with similarity
   >= `rename_threshold` (default 0.6) are matched greedily in descending
   similarity order. Each element can be matched at most once.
5. **Added**: new elements not in retained and not matched by rename.
6. **Removed**: old elements not in retained and not matched by rename.
7. **Counts**: per-kind element counts for old and new.

`SequenceMatcher` is deterministic and stdlib-only.

### Diff Schema

```json
{
  "added": [["action", "detect_result_file"]],
  "removed": [],
  "retained": [["action", "monitor_agent_conversations"]],
  "renamed": [
    {"old": "report_status", "new": "cli_status", "kind": "action", "similarity": 0.7}
  ],
  "counts": {
    "action": {"old": 21, "new": 23},
    "message": {"old": 8, "new": 9},
    "policy": {"old": 4, "new": 5},
    "global": {"old": 12, "new": 12}
  }
}
```

The structural diff is recorded in `stage2_metadata.json` for each valid
iteration that has a parent. Iteration 0 (seed) has no structural diff.

## Additional Reported Metrics

These are reported alongside the score but do not affect accept/reject:

| Metric              | Definition                                       |
| ------------------- | ------------------------------------------------ |
| Action count        | Number of action methods in `RoughSkillContract` |
| Semantic coverage   | `matched_units / total_units`                    |
| Non-redundancy      | `unique_matched / total_match_events`            |
| Element utilization | `elements_with_match / total_elements`           |
| Structural diff     | Element-level added/removed/retained/renamed     |

## Maintenance Rules

- The match method (two-tier: exact for short units, 8-character contiguous
  substring for long units) and normalization rules are part of the scoring
  contract. Changing them invalidates previous scores.
- The authoritative match and normalization definition lives in
  `docs/semia_audit/stage1/overview.md`. Keep both documents in sync.
- The composite formula and the set of factors are part of the scoring
  contract. Adding, removing, or redefining a factor invalidates previous
  scores.
- The structural diff algorithm (SequenceMatcher-based rename detection with
  greedy matching) is part of the scoring contract. Changing the rename
  threshold or matching strategy invalidates previous diffs.
