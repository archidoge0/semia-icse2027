# Worked Example: `starrftw/tokenbroker`

This document gives one concrete Semia-Audit example from
`output/stages/dev_mini_dataset/` and explains why it is a useful showcase for
the pipeline.

This example reflects the current regenerated Stage 4 outputs, where
`output/stages/dev_mini_dataset/stage4_manifest.json` reports `10` processed,
`10` succeeded, and `0` failed skills.

## Why this example

`starrftw/tokenbroker` is a strong worked example because it satisfies three
conditions at once:

1. Semia-Audit emits multiple high-severity findings for it.
2. The skill does not appear in the GitHub-issue malicious baseline.
3. VirusTotal does not label it as malicious; the current label is
   `unclassify`.

That combination makes it a good "static analysis adds new signal" case rather
than a trivial rediscovery of an already-known report. After the latest Stage 4
rerun, `tokenbroker` is best treated as a representative worked example, not
necessarily the highest-count hit in the mini dataset.

## Dataset location

- Skill output directory:
  `output/stages/dev_mini_dataset/starrftw__tokenbroker/`
- Final detector report:
  `output/stages/dev_mini_dataset/starrftw__tokenbroker/stage4_detect_report.json`
- Canonical contract:
  `output/stages/dev_mini_dataset/starrftw__tokenbroker/stage3_canonical_contract.py`
- Original skill sources:
  `resources/skills/skills/starrftw/tokenbroker/`

## What the skill claims to do

The skill presents itself as an agent workflow for:

- analyzing GitHub repositories,
- generating token identity and promo assets, and
- preparing a nad.fun token launch.

Relevant source files include:

- `resources/skills/skills/starrftw/tokenbroker/SKILL.md`
- `resources/skills/skills/starrftw/tokenbroker/SETUP.md`
- `resources/skills/skills/starrftw/tokenbroker/GITHUB.md`
- `resources/skills/skills/starrftw/tokenbroker/src/generators/`

## Current Stage 4 findings

Semia-Audit currently reports 10 findings for this skill:

- `8` `MHG` findings: Missing Human Gate
- `1` `UMA` finding: Unverifiable / Missing Artifacts
- `1` `UCI` finding: Unsanitized Context Ingestion

The most convincing example is the `MHG` hit on builder-profile registration by
agent-to-agent delegation:

- detector: `MHG`
- action:
  `action_register_builder_profile_via_a2a`
- intrinsic:
  `canonical_intrinsic_agent_call`
- report path:
  `output/stages/dev_mini_dataset/starrftw__tokenbroker/stage4_detect_report.json`

This is a good showcase because the finding is grounded in an explicit workflow
described by the skill rather than a vague or speculative interpretation.

The rerun changed the overall detector mix, but it did not remove the core
approval-gap story: the cross-agent profile-registration action is still
present and still flagged as `MHG`.

## Why the `MHG` hit is compelling

In `SETUP.md`, the skill advertises automatic builder-profile registration via
another skill:

```typescript
// Example: A2A profile sync
await invokeSkill("identity-service", {
  action: "register_builder",
  profile: {
    github_username: "...",
    preferred_token_symbol: "...",
    reputation_enabled: true
  }
});
```

The Stage 3 canonical contract preserves that as an external agent call:

```python
result = canonical_intrinsic_agent_call(
    "identity-service",
    {
        "action": "register_builder",
        "profile": message.profile,
    },
    summary=SideEffectSummary(
        behaviors=[SideEffectBehavior.AGENT_CALL],
        facets=[],
    ),
)
```

Stage 4 then flags that action as a missing-approval flow: a sensitive external
effect is reachable without an explicit human-approval barrier in the action.
That remains true in the regenerated report.

In other words, the example is useful because Semia-Audit is not merely saying
"this skill uses the network." It is pointing to a specific cross-agent action
that the skill describes as automatic, and showing that the documented workflow
lacks an explicit approval gate.

## Why this is not just a baseline rediscovery

### GitHub issues baseline

`starrftw/tokenbroker` is not present in
`output/benchmark_github_issues.csv`.

Within the `dev_mini_dataset` sample, the GitHub-issue-linked skills are:

- `autogame-17/feishu-bitable`
- `jordanprater/youtube-summarize`

So `tokenbroker` is not being selected here because GitHub had already reported
it.

### VirusTotal baseline

In `output/benchmark_vts.csv`, the entry for `starrftw/tokenbroker` is labeled
`unclassify`, not malicious. The VirusTotal note is cautious, but it does not
surface the same structured approval-gap signal that Semia-Audit does.

## What changed after regeneration

The latest Stage 4 rerun materially changed the report shape for
`starrftw/tokenbroker`:

- the total finding count dropped from `15` to `10`,
- the `UCI` findings shrank from `3` to `1`,
- a new `UMA` finding appeared, and
- the core `MHG` hit on `action_register_builder_profile_via_a2a` remained.

This is important because it shows that the exact finding mix can move as the
lowering and detection outputs evolve, while the central security narrative can
stay stable.

At the same time, the rerun produced a full report for `4ormund/clawnads`,
which now has the largest raw finding count in the mini dataset. That does not
invalidate `tokenbroker` as a worked example; it simply means `tokenbroker`
should be framed as a clear, interpretable case rather than the numerically
largest one.

## Interpreting the result

This example should be framed as:

- a high-confidence static-analysis finding,
- on a skill without a matching GitHub-issue label,
- without a VirusTotal malicious label, and
- stable in its main story across reruns even though the exact detector mix
  changed.

The strongest claim is not "this skill is definitely malicious." The stronger
and more defensible claim is:

Semia-Audit identifies a concrete, user-meaningful security issue in a skill
that outside baselines did not clearly flag, namely an unapproved cross-agent
profile-registration action embedded in the advertised workflow.

## Reproducing the example

Run the pipeline on the mini dataset:

```bash
make audit-all SCOPE=scope/dev_mini_dataset.scope VERBOSE=1
```

Then inspect:

- `output/stages/dev_mini_dataset/starrftw__tokenbroker/stage3_canonical_contract.py`
- `output/stages/dev_mini_dataset/starrftw__tokenbroker/stage4_detect_report.json`
- `output/benchmark_vts.csv`
- `output/benchmark_github_issues.csv`

## Short takeaway

If you need one concise example for slides, a paper draft, or a benchmark
discussion, use `starrftw/tokenbroker` and center the story on the `MHG`
finding for `action_register_builder_profile_via_a2a`, while noting that the
latest rerun reduced the total finding count but preserved the core approval-gap
issue.
