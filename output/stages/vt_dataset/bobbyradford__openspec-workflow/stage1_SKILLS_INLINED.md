---
name: openspec-workflow
description: "Autonomous spec-driven development with OpenSpec CLI and Claude Code. You orchestrate (draft artifacts, make judgment calls, ship PRs) while Claude Code reviews with real codebase access and implements tasks. Use when: (1) making any code change in a repo that uses OpenSpec, (2) creating or modifying proposals, designs, specs, or task breakdowns, (3) shipping PRs that need spec artifacts, (4) setting up auto-archive CI for OpenSpec repos. Covers the full lifecycle: issue → OpenSpec artifacts → Claude Code review → Claude Code implementation → PR → auto-archive on merge. Requires: openspec CLI, claude CLI (Claude Code), gh CLI, git."
---

# OpenSpec Workflow

Ship spec-driven changes autonomously with review quality gates.

## Architecture

**You are the orchestrator.** You serve as the "human in the loop" — you make judgment calls, draft spec artifacts, process review feedback, and decide what ships. Claude Code is your hands — it explores the codebase, reviews with real code context, and implements tasks.

| Role | Who | What |
|------|-----|------|
| **Orchestrator** | You (the agent running this skill) | OpenSpec CLI, artifact drafting, review judgment, PR shipping |
| **Reviewer** | Claude Code (or subagent) | Codebase exploration, claim verification, artifact challenges |
| **Implementer** | Claude Code | Task implementation, code changes, commits |

**Why this split:** The OpenSpec CLI is designed for scripting and automation — perfect for an orchestrator. Claude Code gets full codebase context automatically — perfect for review and implementation. The interactive plugin adds friction that doesn't help when an AI is the decision-maker.

## When to Use This Skill

**Use OpenSpec when** the change affects what the product *does*:
- New features or capabilities
- Refactors that change behavior
- Breaking changes or migrations
- Anything that modifies or creates specs

**Skip OpenSpec, just ship a PR when** the change is supplementary:
- Examples, tutorials, sample projects
- Typo fixes, README updates, comment tweaks
- CI/CD config (GitHub Actions, linting)
- Dependency bumps

The key question: *"Does this change what the product does, or just add stuff around it?"*

## Prerequisites

- `openspec` CLI installed (`npm install -g @fission-ai/openspec`)
- `claude` CLI installed (Claude Code)
- `gh` CLI authenticated with repo access
- Git repo with `openspec/` directory initialized
- Working directory is the repo root (or a git worktree)

## Timeouts

When running this workflow as a sub-agent, set `runTimeoutSeconds` based on change size:

| Change type | Timeout | Why |
|-------------|---------|-----|
| Doc-only / trivial | 300 (5 min) | 1-2 artifacts, maybe skip review, quick implementation |
| Standard code change | 900 (15 min) | 4 artifacts × Claude Code review + implementation |
| Large / multi-file | 1200 (20 min) | Complex reviews, big implementation, possible re-reviews |

Each Claude Code invocation (review or implement) takes 1-3 minutes. A full workflow with 4 reviewed artifacts + implementation = 5-8 Claude Code calls minimum.

## Quick Start

```
1. openspec new change "<name>"
2. For each artifact: draft → review loop → write
3. Implement tasks
4. Commit, push, open PR with "OpenSpec change: <name>" in body
```

## Workflow

### Step 1: Create the Change

```bash
openspec new change "<kebab-case-name>"
openspec status --change "<name>"
```

### Step 2: Artifact Loop

For each artifact in order (typically: proposal → design → specs → tasks):

```bash
openspec instructions <artifact-id> --change "<name>"
```

Read the template and dependencies. Draft the artifact content.

**Then decide: review or skip?**

- **Skip review** if the artifact is genuinely trivial (one-liner, obvious config, mechanical rename). Log: `Skipped review — trivial: <reason>`.
- **Send to review** for anything with real design decisions, trade-offs, or ambiguity.

Spawn reviewers as subagents with the **repo path** so they can explore the codebase independently — read files, grep for patterns, verify "no code changes" claims. Don't just paste the artifact; give them the tools to challenge it. See `references/review-loop.md` for the full protocol and prompt template.

After writing the artifact, confirm progress:

```bash
openspec status --change "<name>"
```

Continue to the next artifact.

### Step 3: Implement via Claude Code

**Do not implement tasks directly.** Delegate to Claude Code, which has full codebase context and can make changes safely.

```bash
# Get the task list for Claude Code's prompt
cat openspec/changes/<name>/tasks.md
```

Launch Claude Code in the repo (or worktree) with PTY and `--dangerously-skip-permissions`:

```bash
exec pty:true workdir:<repo-path> background:true command:"claude --dangerously-skip-permissions -p 'Implement these tasks from openspec/changes/<name>/tasks.md. Read the tasks file, the proposal, design, and specs in that change directory for full context. Mark tasks complete as you go. Commit when done.

When completely finished, run: openclaw system event --text \"Done: implemented <name>\" --mode now'"
```

Monitor via `process action:log sessionId:<id>`. Claude Code will:
- Read the OpenSpec artifacts for context
- Implement each task
- Mark `[x]` as it goes
- Commit the changes

For trivial changes (pure doc edits, one-line fixes), you may implement directly instead. Log: `Implemented directly — trivial: <reason>`.

### Step 4: Ship

**Before committing**, verify the change name matches the actual directory:

```bash
# Get the exact change directory name
CHANGE=$(ls openspec/changes/ | grep -v archive | head -1)
echo "Change name: $CHANGE"
```

Use this exact name everywhere — commit message AND PR body:

```bash
git add -A
git commit -m "<type>(scope): <description> (#<issue>)

OpenSpec change: $CHANGE"
git push origin <branch>
gh pr create --repo <owner/repo> --base main --head <branch> \
  --title "<type>: <description>" \
  --body "Closes #<issue>

OpenSpec change: $CHANGE"
```

**Critical:** The `OpenSpec change: <name>` in the PR body must **exactly match** the directory name under `openspec/changes/`. The auto-archive GitHub Action uses this to locate the change. A mismatch means the archive silently skips. Always verify with `ls openspec/changes/` before writing the PR body.

### Step 5: Address PR Review Comments

After opening the PR, code review agents may leave comments. Monitor and respond:

```bash
# Check for review comments
gh pr view <number> --repo <owner/repo> --json reviews,comments
gh api repos/<owner>/<repo>/pulls/<number>/comments
```

For each review comment:

1. **Evaluate** — Is it significant? Does it catch a real bug, missing edge case, or design issue?
2. **If significant:** Fix it in the worktree, commit, push. The PR updates automatically.
   ```bash
   # Fix, then:
   git add -A && git commit -m "fix: address review — <what changed>"
   git push origin <branch>
   ```
3. **If not significant:** Reply inline with your justification.
   ```bash
   gh api repos/<owner>/<repo>/pulls/<number>/comments/<comment-id>/replies \
     -f body="<your justification>"
   ```

Apply the same judgment rules as the artifact review loop: accept valid concerns, reject with reasoning, partially accept where appropriate. Don't blindly apply every suggestion — you're the decision-maker.

### Step 6: Document & Report

Post the workflow log to the GitHub issue:

```bash
gh issue comment <number> --repo <owner/repo> --body '<workflow log>'
```

Include: each artifact's draft, review challenges, revisions, skip decisions with reasoning, and final implementation notes.

**Always end by linking the user to the issue and PR:**
- Issue: `https://github.com/<owner>/<repo>/issues/<number>`
- PR: `https://github.com/<owner>/<repo>/pull/<number>`

## Artifact Guidelines

### proposal.md
- **Why** (1-2 sentences), **What Changes** (bullet list), **Capabilities** (new + modified specs), **Impact**
- List every spec that will be created or modified in Capabilities — this drives the specs artifact

### design.md
- **Context**, **Goals / Non-Goals**, **Decisions** (with alternatives considered), **Risks / Trade-offs**
- Skip for trivial changes (pure doc fixes, one-line config changes)

### specs/\<capability\>/spec.md
- Delta format: `## ADDED Requirements`, `## MODIFIED Requirements`, `## REMOVED Requirements`
- Every requirement needs `### Requirement: <name>` + at least one `#### Scenario:`
- MODIFIED must include the full updated requirement text (not just the diff)
- Use existing spec names from `openspec/specs/` for modified capabilities

### tasks.md
- Numbered groups with checkboxes: `- [ ] 1.1 Task description`
- Small enough to complete in one session
- Ordered by dependency

## GitHub Action: Auto-Archive on Merge

For repos that want automatic spec sync and archiving, add this workflow. See `references/archive-action.md` for the complete GitHub Action YAML.

The action:
1. Triggers on PR merge
2. Extracts change name from `OpenSpec change: <name>` in PR body
3. Runs `openspec archive --yes` on a new branch
4. Opens a PR with the archive and spec sync changes
5. Deletes the original merged branch

## [Additional Markdown]

### references/archive-action.md

# GitHub Action: OpenSpec Auto-Archive on Merge

Add this to `.github/workflows/openspec-archive.yml` in any repo using OpenSpec.

## How It Works

1. Triggers when a PR is merged to main
2. Looks for `OpenSpec change: <name>` in the PR body
3. Runs `openspec archive --yes` on a new branch
4. Opens a PR with the archive and spec sync changes
5. Deletes the original merged branch

## Requirements

- PR body must contain `OpenSpec change: <change-name>` (exact format, must match directory name under `openspec/changes/`)
- The change directory must exist at `openspec/changes/<change-name>/` on main after merge
- Main specs must be in valid format (`## Purpose` + `## Requirements` sections)

## Workflow YAML

```yaml
name: OpenSpec Archive on Merge

on:
  pull_request:
    types: [closed]

jobs:
  archive:
    if: github.event.pull_request.merged == true
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
    steps:
      - uses: actions/checkout@v4
        with:
          ref: main
          fetch-depth: 0

      - uses: actions/setup-node@v4
        with:
          node-version: '22'

      - name: Install OpenSpec CLI
        run: npm install -g @fission-ai/openspec

      - name: Extract change name from PR body
        id: extract
        env:
          PR_BODY: ${{ github.event.pull_request.body }}
        run: |
          CHANGE=$(echo "$PR_BODY" | grep -oP 'OpenSpec change:\s*\K[\w-]+' | head -1)
          if [ -z "$CHANGE" ]; then
            echo "No 'OpenSpec change: <name>' found in PR body, skipping."
            echo "skip=true" >> $GITHUB_OUTPUT
          else
            echo "Found OpenSpec change: $CHANGE"
            echo "change=$CHANGE" >> $GITHUB_OUTPUT
            echo "skip=false" >> $GITHUB_OUTPUT
          fi

      - name: Verify change exists
        if: steps.extract.outputs.skip == 'false'
        id: verify
        run: |
          if [ -d "openspec/changes/${{ steps.extract.outputs.change }}" ]; then
            echo "Change directory found."
            echo "exists=true" >> $GITHUB_OUTPUT
          else
            echo "Change directory not found at openspec/changes/${{ steps.extract.outputs.change }}, skipping."
            echo "exists=false" >> $GITHUB_OUTPUT
          fi

      - name: Archive and sync specs
        if: steps.extract.outputs.skip == 'false' && steps.verify.outputs.exists == 'true'
        run: openspec archive --yes "${{ steps.extract.outputs.change }}"

      - name: Open archive PR
        if: steps.extract.outputs.skip == 'false' && steps.verify.outputs.exists == 'true'
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          CHANGE="${{ steps.extract.outputs.change }}"
          BRANCH="openspec/archive-${CHANGE}"
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git checkout -b "$BRANCH"
          git add -A
          git diff --cached --quiet && echo "Nothing to commit" && exit 0
          git commit -m "chore(openspec): archive and sync ${CHANGE}"
          git push origin "$BRANCH"
          gh pr create \
            --base main \
            --head "$BRANCH" \
            --title "chore(openspec): archive ${CHANGE}" \
            --body "Auto-generated by OpenSpec Archive workflow.

Syncs delta specs into main specs and moves \`openspec/changes/${CHANGE}\` to archive.

Source PR: #${{ github.event.pull_request.number }}"

      - name: Clean up merged branch
        if: steps.extract.outputs.skip == 'false'
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          BRANCH="${{ github.event.pull_request.head.ref }}"
          git push origin --delete "$BRANCH" 2>/dev/null || echo "Branch already deleted or protected"

```

## Troubleshooting

**Archive fails with validation error:** Main specs are likely malformed. Run `openspec validate --specs` and fix any issues. All specs need `## Purpose` and `## Requirements` sections.

**Change directory not found:** The PR's OpenSpec change name doesn't match a directory in `openspec/changes/`. Check for typos in the PR body. Always verify with `ls openspec/changes/` before writing the PR body.

**Nothing to commit:** The archive was already done (idempotent) or the change was already archived.

**Archive PR conflicts:** If multiple changes merge close together, archive PRs may conflict. Merge them sequentially.

### references/review-loop.md

# Review Loop Protocol

## When to Review

Review any artifact with real design decisions, trade-offs, or ambiguity. Skip only genuinely trivial artifacts.

**Review:** proposals with multiple approaches, designs with architectural decisions, specs introducing new capabilities, complex task breakdowns.

**Skip:** one-line doc fixes, obvious config changes, mechanical renames, tasks for trivial changes. Always log: `Skipped review — trivial: <reason>`.

## How to Review

Two options depending on change complexity:

### Option A: Claude Code Review (preferred for code changes)

Launch Claude Code as the reviewer. It gets full codebase context automatically.

```bash
exec pty:true workdir:<repo-path> background:true command:"claude --dangerously-skip-permissions -p 'You are a skeptical spec reviewer. Your job is to challenge this [ARTIFACT TYPE] and find weaknesses.

## Your Job
1. Read the change artifacts: openspec/changes/[CHANGE_NAME]/
2. Read the existing specs: openspec/specs/[RELEVANT_SPEC]/spec.md
3. Explore the codebase — grep for patterns, read files that will be affected, verify claims
4. Then challenge. Based on what you actually found:
   - [2-4 specific questions relevant to this artifact type]

## [ARTIFACT TYPE] to Review
[Paste the full artifact content]

Rules:
- State APPROVED if satisfied
- Otherwise, list 2-5 specific challenges (not nitpicks)
- For each challenge, cite what you found in the code and suggest an alternative
- Be direct

When finished, run: openclaw system event --text \"Review complete: [APPROVED or NOT APPROVED with summary]\" --mode now'"
```

Claude Code can read any file in the repo, run grep, check git history, and verify assumptions — it's the most thorough reviewer.

### Option B: Subagent Review (lighter weight, for spec/doc changes)

Spawn a reviewer subagent using `sessions_spawn`. Include the repo path so it can explore:

```
You are a skeptical spec reviewer with full repo access.

## Repo
Path: [REPO_PATH]

## Project Context
[Brief project context]

## Existing Specs
Run `cat [REPO_PATH]/openspec/specs/[RELEVANT_SPEC]/spec.md` to see current requirements.

## [ARTIFACT TYPE] to Review
[Paste the full artifact content]

## Your Job
1. Explore first. Read relevant code and specs. Grep for patterns. Verify claims.
2. Then challenge based on what you found:
   - [2-4 specific questions]

Rules:
- APPROVED if satisfied, otherwise 2-5 challenges with code citations
- Be direct
```

### When to Use Which

- **Claude Code (Option A):** Code changes, complex refactors, anything where the reviewer needs deep codebase exploration, git history, or to run tests
- **Subagent (Option B):** Doc-only changes, spec rewrites, proposals where the artifact content is self-contained

**Key:** Either way, the reviewer must have access to the repo. Never review blind — always give the reviewer tools to verify claims independently.

### Artifact-Specific Review Focus

**Proposal:** Is the problem real? Grep for the patterns being discussed — is the "inconsistency" actually there? Are there simpler solutions? Is the scope right? Are the right specs identified? Check `openspec/specs/` for existing spec names.

**Design:** Will this actually work at implementation time? Read the files that will be modified. Are there hidden dependencies? Are alternatives properly considered? Are risks realistic?

**Specs:** Are requirements testable? Do scenarios cover edge cases? Is the delta format correct? Read the existing main spec to verify the MODIFIED section is accurate. Will the merged spec be valid?

**Tasks:** Are tasks small enough? Right order? Missing any steps? Can they be verified? Check that referenced files actually exist at the paths mentioned.

## Processing Feedback

For each reviewer challenge, the drafter must do one of:

1. **Accept and revise** — update the artifact, note what changed
2. **Reject with reasoning** — explain why the challenge doesn't apply: `Rejected: <reason>`
3. **Partially accept** — take the useful part, explain what was left out and why

After revising, resubmit to the reviewer. The loop continues until:
- Reviewer states **APPROVED**, or
- Drafter is confident all remaining concerns are addressed/dismissed with stated reasoning

## Logging

The workflow log should capture for each artifact:
```
### [Artifact Name]

**Draft:** [summary of what was written]

**Review Round 1:**
- Challenge: [reviewer's point] (based on: [what reviewer found in code])
  → Accepted: [revision made]
- Challenge: [reviewer's point]
  → Rejected: [reasoning]

**Review Round 2:** (if needed)
- APPROVED

**Final:** [written to path]
```

Or for skipped reviews:
```
### [Artifact Name]
Skipped review — trivial: [reasoning]
**Final:** [written to path]
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bobbyradford",
  "slug": "openspec-workflow",
  "displayName": "OpenSpec Workflow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771521211464,
    "commit": "https://github.com/openclaw/skills/commit/451498a46f8b3d271c2f05a7fd4787c5979f5880"
  },
  "history": []
}
```

