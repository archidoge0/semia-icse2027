# Stage 3 Quality Mechanism

## Purpose

Stage 3 ensures canonical contract quality through a self-critique refinement
loop rather than a numerical scorer.  Quality is enforced by two mechanisms:

1. **Structural validation** — the DSL checker (compile + DSL001–DSL005) is a
   hard gate; candidates that fail are rejected with exact feedback.
2. **Semantic refinement** — the LLM critiques its own output against
   principled criteria, then revises.  The loop continues until no issues are
   found or the refinement budget is exhausted.

## Critique Principles

The self-critique prompt evaluates the following dimensions:

| Principle | What it checks |
|-----------|---------------|
| Data flow coherence | Sensitive values flow through real intrinsic reads, not hardcoded placeholders |
| Factoring | Repeated constructions (base URLs, header dicts) are factored into constants or locals |
| `llm_infer` discipline | Used only when a step genuinely cannot be lowered to concrete Python |
| Unresolved accuracy | `Unresolved:` notes reflect actual document ambiguity, not over- or under-statement |

## Refinement Loop

1. After Phase 1 produces a valid candidate, the LLM is asked to critique it.
2. If the critique identifies issues, the LLM emits a revised source.
3. The revision is validated (compile + DSL check). If it passes, it replaces
   the current candidate. If it fails, the previous version is kept.
4. Steps 1–3 repeat until the LLM reports "No issues found" or
   `max_refinements` rounds are exhausted.

## Why Not A Numerical Scorer

Stage 2 uses a numerical scorer (semantic coverage x element utilization)
because it maps from unstructured markdown to a rough contract, and coverage
measurement is well-defined against semantic units.

Stage 3 maps from a rough contract to a canonical contract.  The rough contract
is already structured Python, so "coverage" is less meaningful.  The quality
dimensions that matter at this stage — data flow coherence, proper use of
`SideEffectSummary` facets, appropriate predicate placement — are better
evaluated by LLM self-critique than by surface metrics.

## Worked Example

The system prompt embeds a complete worked example
(`noreplyboter/better-polymarket`) showing the expected rough → canonical
transformation. This gives the LLM a concrete reference for intrinsic
selection, predicate placement, `SideEffectSummary` usage, and structural
decisions.

## Maintenance Rules

- The critique prompt is defined in
  `src/semia_audit/stage3_canonical/prompts.py` (`CRITIQUE_PROMPT_TEMPLATE`).
- The worked example files live under
  `docs/semia_audit/noreplyboter__better-polymarket/`. If the canonical
  template vocabulary changes, regenerate the worked example at the same time.
- If new quality dimensions are added, update both the critique prompt and
  this document.
