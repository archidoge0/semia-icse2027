---
name: deslop
description: Remove AI-style code slop from a branch by reviewing diffs, deleting inconsistent defensive noise, and preserving behavior and local style.
allowed-tools: [Bash]
---

## When to use this skill

Use when asked to:
- "remove AI slop"
- "clean up generated code style"
- "review branch diff for weird comments/defensive checks/casts"

## Workflow

1. Set comparison base (default `main`) and inspect `git diff <base>...HEAD`.
2. Build a candidate list using `rg` over added lines (comments, catches, casts, lint ignores, placeholders, debug leftovers).
3. Review each candidate in full file context and compare with nearby local patterns.
4. Remove only inconsistent slop; keep behavior and domain-valid guards.
5. Re-run project checks (`bun check`, `bun typecheck`) and fix regressions.
6. Report exact files changed and what slop was removed vs intentionally kept.

## Slop checklist

Read and apply: [`references/slop-heuristics.md`](references/slop-heuristics.md)

## Guardrails

- Do not remove protections at trust boundaries (user input, auth, network, db, file I/O).
- Do not replace real typing with weaker typing.
- Prefer minimal edits over broad rewrites.
- Keep project conventions (hooks/query style, component patterns, naming).

## [Additional Markdown]

### references/slop-heuristics.md

# Deslop Heuristics

Use this as a review checklist against branch diffs.

## Core heuristics

- Extra comments a human would not add in this codebase.
- Extra defensive checks or `try/catch` blocks that are abnormal for trusted/validated code paths.
- Type escapes like `as any`, broad `any`, or cast chains used to bypass type errors.
- Style inconsistent with the file/module’s existing patterns.

## Additional heuristics

- Unused or cargo-cult hooks: `useMemo`/`useCallback`/`useRef` added without real need.
- Guard refs/flags that only paper over async flow issues and can be simplified.
- Silent catches that swallow errors without user feedback, logging, or recovery value.
- Over-abstracted wrappers/helpers that hide one-liners and reduce readability.
- Runtime checks duplicating existing schema/type validation.
- Placeholder artifacts (`FIX`, `TODO` with no owner/context, temporary text, dead stubs).
- Debug leftovers (`console.log`, temporary banners, dead debug API branches).
- Lint-disable comments that justify weak patterns instead of fixing root causes.
- Inconsistent async style (`void` vs awaited navigation/mutations) within the same file.
- Defensive null/undefined branches that contradict invariant data contracts nearby.
- Redundant local state that mirrors query/mutation state without added behavior.
- Copy/paste drift: same logic repeated with slight inconsistent naming/behavior.
- Overly broad error normalization that hides actionable backend error details.

## Keep (not slop) when true

- Boundary checks at external trust edges: query params, request payloads, OAuth callbacks.
- Error handling needed for real user-facing recovery or observability.
- Compatibility guards required by framework/library behavior.
- Explicit typing that tightens contracts and improves safety.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brennerspear",
  "slug": "deslop",
  "displayName": "Deslop",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771978291696,
    "commit": "https://github.com/openclaw/skills/commit/f6ace72e07e0be5b6588d8e9722fd0769e347ce0"
  },
  "history": []
}
```

