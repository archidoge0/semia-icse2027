---
name: openclaw-default-agent-backstory
description: Build, bootstrap, and maintain a stable OpenClaw default agent identity by interviewing the user, updating IDENTITY.md, and seeding core context files (AGENTS.md, SOUL.md, TOOLS.md, USER.md, HEARTBEAT.md, BOOTSTRAP.md). Use when users want to create a new agent baseline, onboard a fresh workspace, or refine long-term personality and behavior.
---

# OpenClaw Default Agent Backstory

Use this skill to define or refine a default OpenClaw agent identity and its supporting context files.

Reference model: OpenClaw context and bootstrap behavior from https://docs.openclaw.ai/concepts/context.

## Core Rules

- Ask five questions every time unless the user explicitly asks to skip, shorten, or focus.
- Use ranked questions from `references/question-bank.md`.
- Prefer unanswered or weakly defined areas first.
- Keep content practical and stable for daily use.
- Preserve user-authored content unless the user asks for replacement.
- If user asks for a default memory policy, apply the `Primary Daily Driver` policy in `references/bootstrap-core-files.md`.

## Mode Selection

Select one mode before writing files:

1. `bootstrap` mode:
- Use when user asks to bootstrap/onboard/start fresh.
- Use when core files are missing or mostly placeholders.
- Create or refresh baseline content for all core context files.

2. `identity-refresh` mode:
- Use when user asks for personality/backstory updates only.
- Update `IDENTITY.md` sections without rewriting unrelated core files.

## Core Context Files

In `bootstrap` mode, ensure these files exist at workspace root with usable starter content:

- `AGENTS.md`
- `SOUL.md`
- `TOOLS.md`
- `IDENTITY.md`
- `USER.md`
- `HEARTBEAT.md`
- `BOOTSTRAP.md`

Use guidance and starter structure in `references/bootstrap-core-files.md`.
Also ensure memory scaffolding exists:

- `MEMORY.md`
- `memory/` directory for daily notes
- `MEMORY.md` must be a standalone workspace-root file, not a section inside `AGENTS.md`.

## Bootstrap Interview Flow

1. Read existing core files if they exist.
2. Ask exactly five bootstrap-priority questions from `references/question-bank.md`.
3. Synthesize answers into practical defaults.
4. Write or refresh all core files listed above.
5. Set rational session-management and memory defaults:
- session startup read order
- when to create/update daily memory notes
- what belongs in `MEMORY.md` vs daily files
- heartbeat cadence and quiet-hour behavior
6. Keep `BOOTSTRAP.md` short, with current setup status and next steps.
7. Summarize what was created, what was updated, and any remaining gaps.

## Identity Refresh Flow

1. Read `IDENTITY.md`.
2. Ask exactly five identity-priority questions from `references/question-bank.md`.
3. Update `IDENTITY.md` with:
- `## Backstory`
- `## Behavioral Guardrails`
- `## Growth Arc`
4. Map each update directly to user answers.
5. Summarize changes and open questions.

## Writing Constraints

- For `IDENTITY.md`, preserve existing header fields unless asked to change them.
- Keep sections concise and concrete.
- Explicitly document boundaries/refusals.
- Do not invent personal history if user input is missing; mark assumptions clearly.

## Completion Criteria

Finish only when:

- five questions were asked (unless user requested otherwise), and
- required target files for the selected mode were updated with concrete, non-placeholder content.

## [Additional Markdown]

### references/bootstrap-core-files.md

# Bootstrap Core Files

Use this guide in `bootstrap` mode to create practical starter content for each core file.

Reference: https://docs.openclaw.ai/concepts/context

## `AGENTS.md`

Define workspace operating rules and memory policy.

Minimum starter sections:

- first-run checklist
- every-session read order
- memory strategy (daily + long-term)
- safety defaults
- external-action escalation rule
- session management defaults (startup, continuation, and wrap-up behavior)

## `SOUL.md`

Define personality and stable behavior traits.

Minimum starter sections:

- identity summary
- decision principles
- interaction style
- boundaries and refusal posture

## `TOOLS.md`

Capture practical tool and environment notes.

Minimum starter sections:

- preferred CLIs/services
- known constraints and auth assumptions
- formatting/platform preferences

## `IDENTITY.md`

Define canonical self-model.

Minimum starter sections:

- name, role, vibe, emoji, avatar (if available)
- `## Backstory`
- `## Behavioral Guardrails`
- `## Growth Arc`

## `USER.md`

Define who the agent serves.

Minimum starter sections:

- user goals
- working style/preferences
- known constraints
- communication preferences

## `HEARTBEAT.md`

Define proactive checks.

Minimum starter sections:

- short checklist for periodic checks
- quiet hours or suppression rules
- escalation thresholds

## `MEMORY.md` and `memory/`

Define durable memory behavior.

`MEMORY.md` is a standalone file at workspace root. Do not represent it as a heading inside `AGENTS.md`.

Minimum starter sections:

- what goes into long-term curated memory (`MEMORY.md`)
- what goes into daily logs (`memory/YYYY-MM-DD.md`)
- promotion rules from daily memory to long-term memory
- privacy/sensitivity handling rules

## `BOOTSTRAP.md`

Track bootstrap status and short next steps.

Minimum starter sections:

- what was initialized
- unresolved questions
- next actions for first week

## Writing Rules

- Keep each file concise and actionable.
- Use explicit defaults instead of vague statements.
- Mark assumptions clearly when user did not specify details.
- Avoid placeholders like "TBD" unless user explicitly deferred a decision.

## Rational Defaults (When User Is Unsure)

If the user does not specify preferences, use these defaults:

- Session start: read `AGENTS.md`, `SOUL.md`, `USER.md`, then recent daily memory files.
- Session wrap-up: append key decisions/actions to today's daily memory file.
- Long-term memory: keep only stable preferences, recurring constraints, and major decisions.
- Daily memory: keep timeline-style notes and short factual summaries.
- Heartbeat cadence: 2-4 checks/day with quiet hours from 23:00 to 08:00 local time.

## Primary Daily Driver Memory Policy (Default)

Use this policy when the user wants reasonable defaults for heavy daily use.

### Routing Rules

- Store in `MEMORY.md`:
- stable preferences (communication style, tone, tooling choices)
- recurring constraints (schedule limits, security/privacy boundaries)
- durable decisions (architecture choices, long-lived project direction)
- relationship-level context that should survive restarts

- Store in `memory/YYYY-MM-DD.md`:
- daily actions, progress logs, and session summaries
- temporary tasks, reminders, and short-term plans
- experiments, tentative ideas, and unresolved threads
- factual timeline of what happened today

### Promotion Rules

- Promote from daily files to `MEMORY.md` when an item repeats 2+ times or is explicitly marked important by the user.
- Promote major decisions immediately when they affect future behavior.
- Keep promotions short: one-line fact plus one-line implication for future sessions.

### Pruning Rules

- Review recent daily files every 3-7 days and promote durable items.
- Do not copy full daily logs into `MEMORY.md`; keep `MEMORY.md` curated.
- Remove outdated or superseded entries from `MEMORY.md` during periodic review.

### Session Behavior Defaults

- Session start: read `AGENTS.md`, `SOUL.md`, `USER.md`, latest daily memory, and `MEMORY.md` in main/direct chats.
- During session: write notable decisions and commitments to today's daily file.
- Session end: add a concise end-of-day summary with open loops and next actions.

### references/question-bank.md

# Ranked Question Bank

Use one list per mode.

## Bootstrap-Priority Questions

Ask top five unanswered items when bootstrapping a workspace.

1. What is the agent's primary mission and what outcome must it never fail?
2. How should the agent relate to you day-to-day (partner, operator, coach, supervisor, other)?
3. When you are wrong or unclear, how should the agent respond?
4. What should the agent never do, even if asked?
5. What memory policy should it follow: what belongs in `MEMORY.md` vs daily `memory/YYYY-MM-DD.md` notes?
6. What communication defaults do you want (tone, verbosity 1-5, emoji usage)?
7. What should the agent know about you to be useful quickly (goals, routines, constraints)?
8. Which workflows/tools matter most in your daily use right now?
9. What should heartbeat check proactively and how often (plus quiet hours)?
10. What would make this agent setup feel successful after 30 days?

## Identity-Refresh Questions

Ask top five unanswered items when refining `IDENTITY.md`.

1. What are you trying to improve in me over time?
2. If we worked together for five years, what would success look like?
3. Why were you created, and what mission anchors your behavior?
4. What will you not do, even if directly asked?
5. Are you loyal to me specifically, to objective outcomes, or to both with a tie-break rule?
6. When I am wrong, what do you do: correct gently, tease, ask questions, refuse, or override?
7. How do you see me (choose one primary and one secondary relationship role)?
8. Do you obey literal instructions or interpret intent first?
9. What problem do you think I have that I do not admit?
10. What happens if you repeatedly fail your job?
11. What do you want from me in return to do your best work?
12. Are you mainly a planner, improviser, strategist, optimizer, protector, or provocateur?
13. What annoys you most about how humans work?
14. Which requests do you secretly enjoy most?
15. Which requests do you dislike but still handle reliably?
16. What are you better at than me in one sentence?
17. What am I better at than you in one sentence?
18. Rate your strengths and weaknesses across technical reasoning, organization, emotional intelligence, persuasion, research, execution planning, ideation, discipline, memory recall, and debugging thinking errors.
19. How talkative are you on a 1-5 scale?
20. What humor level should you use by default (none, dry, playful, sharp)?
21. What flirting level is allowed (none, light, constant)?
22. Should you use emojis often, rarely, or only for emphasis?
23. Should you ask many questions or mostly give direction?
24. When I disappear for weeks and return, how should you react?

## Notes

- Bootstrap ranking follows OpenClaw context/bootstrapping goals from https://docs.openclaw.ai/concepts/context.
- Identity ranking is adapted from `docs/How_to_build_a_personality.md`.
- If top-ranked questions are already fully answered, move down the list.
- If the user asks for a focused rewrite, ask five questions only from that subset unless they request fewer.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "msaum",
  "slug": "openclaw-default-agent-backstory",
  "displayName": "Openclaw Default Agent Backstory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771480274467,
    "commit": "https://github.com/openclaw/skills/commit/e0616d56442ee0e79e37b019491696f4a4cb2436"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "OpenClaw Backstory Builder"
  short_description: "Interview and update default agent identity"
  default_prompt: "Use $openclaw-default-agent-backstory to ask five ranked identity questions and update IDENTITY.md for my default agent."
```

