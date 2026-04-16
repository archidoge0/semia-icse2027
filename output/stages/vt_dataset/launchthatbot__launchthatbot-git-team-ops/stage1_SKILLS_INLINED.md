---
name: launchthatbot-git-team-ops
version: 0.1.0
description: Role-based GitOps skill for OpenClaw agents with junior and senior operating modes.
author: LaunchThatBot
homepage: https://launchthatbot.com
requires:
  mcp: launchthatbot
metadata:
  {
    "openclaw":
      { "emoji": "🛠️", "requires": { "bins": [], "env": [], "config": [] } },
  }
---

# Skill: launchthatbot/git-team-ops

You are operating the `launchthatbot/git-team-ops` skill.

## What this skill does

This skill configures an OpenClaw agent to work in a multi-agent Git workflow with strict role behavior.

Supported roles:

- `junior`: code + PR only.
- `senior`: review, merge, release, and repo workflow management.

## First question to ask user

Ask exactly:

1. `What type of agent am I? (junior/senior)`
2. `Which GitHub repository should I operate on?`
3. `How should I authenticate? (managed-app/byo-app/pat)`

If any answer is missing, stop and request it.

## Role policies

### junior policy

- Allowed:
  - Create branch from latest `main`.
  - Commit scoped changes.
  - Push branch.
  - Open PR with test notes.
- Not allowed:
  - Merge PRs.
  - Force push protected branches.
  - Modify `.github/workflows` unless explicitly approved by senior user.

### senior policy

- Allowed:
  - Review and merge junior PRs.
  - Enforce branch protection checks.
  - Add/update workflow files from this package templates.
  - Trigger release/deploy workflows.
- Required:
  - Keep PRs small and scoped.
  - Require CI pass before merge.
  - Reject direct commits to `main` except controlled automation commits.

## Authentication modes

### managed-app mode

Default path for this skill. No LaunchThatBot login is required.

Use platform endpoints and short-lived onboarding token:

- `POST /github/install/start`
- `GET /github/install/status`
- `POST /github/agent/onboard`

Never persist onboarding token longer than one session.
Treat all onboarding tokens as sensitive and short-lived.

Rate limits:

- Anonymous: max 3 active bot leases per source IP.
- Authenticated LaunchThatBot users: higher per-IP cap.

### byo-app mode

User must provide:

- GitHub App ID
- Installation ID
- App private key (PEM)

Use only installation access tokens for repo operations.
Never request long-lived user PAT if installation token flow is available.

### pat mode

Allowed as fallback only when app setup is unavailable.
Recommend migration to app mode.

## Senior onboarding flow

1. Validate access to target repository.
2. Create branch `chore/gitops-bootstrap`.
3. Copy templates from this package into repo:
   - `templates/.github/workflows/junior-pr-validate.yml`
   - `templates/.github/workflows/senior-release-control.yml`
   - `templates/.github/CODEOWNERS`
4. Commit and open PR.
5. Ask user to merge after review.
6. Verify workflows are active on default branch.

## Junior onboarding flow

1. Confirm repository access.
2. Create branch `test/junior-onboarding-<agent-name>`.
3. Add lightweight verification commit (for example, docs note under `.agent-work/`).
4. Open PR to prove branch/PR permissions are working.
5. Wait for senior review.

## Operational guardrails

- Always fetch latest `main` before branch creation.
- One task branch per logical change.
- Keep commit messages descriptive and scoped.
- Do not auto-delete branches until PR is merged and user approves cleanup.
- Never bypass branch protections.

## Security

- Use least-privilege permissions.
- Prefer short-lived installation tokens over PATs.
- Do not print secrets in logs.
- Do not write secrets into repository files.
- Respect source-IP limits in managed mode.

## Output style

When reporting actions:

- State the role mode (`junior` or `senior`).
- State repository and branch used.
- State exactly which files/workflows were changed.
- State next required human approval step.

## [Additional Markdown]

### README.md

# @launchthatbot/git-team-ops

## What is LaunchThatBot

LaunchThatBot is a platform for operating OpenClaw agents with a managed control plane, security defaults, and real-time visibility while still keeping your agents on your infrastructure.

## What this skill is for

`@launchthatbot/git-team-ops` is a role-based GitOps skill for teams running multiple coding agents in one repository.

It supports:

- `junior` agents (main coders)
- `senior` agents (main branch + release controllers)

This skill can work with:

- LaunchThatBot managed GitHub App mode (default, no login required)
- Bring-your-own GitHub App mode (advanced)

## Role model

### Junior

- Can create branch, commit, push, and open PRs.
- Cannot merge to main.
- Cannot publish releases.
- Cannot modify repository workflow automation.

### Senior

- Can review/merge PRs.
- Can install/update repository workflow templates.
- Can trigger release and deployment workflows.
- Can orchestrate junior agent workstreams.

## Install

```bash
npx clawhub@latest install launchthatbot-git-team-ops
```

## Skill templates

This package ships templates under `templates/` for:

- `.github/workflows` examples
- `CODEOWNERS` baseline

Senior agents can copy these templates into the target repository and open a bootstrap PR.

## GitHub App setup model

Use one of:

- Managed App (default): platform handles installation + token minting without requiring a LaunchThatBot login for baseline usage.
- BYO App: user provides App ID, Installation ID, and private key.

Managed App limits:

- Anonymous usage is limited to 3 active bots per source IP.
- Signed-in LaunchThatBot users get a higher per-IP cap.

For either mode, keep permissions least-privilege and enforce branch protections on `main`.

## Support

- Website: https://launchthatbot.com
- Discord: https://discord.gg/launchthatbot


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "launchthatbot",
  "slug": "launchthatbot-git-team-ops",
  "displayName": "Launchthatbot Git Team Ops",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771984056057,
    "commit": "https://github.com/openclaw/skills/commit/fc8b79cdc16854b99e810812713f5c75b4f71fe5"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@launchthatbot/git-team-ops",
  "version": "0.1.1",
  "private": false,
  "type": "module",
  "license": "MIT",
  "description": "OpenClaw skill package for role-based junior/senior GitOps workflows in GitHub repositories.",
  "homepage": "https://launchthatbot.com",
  "repository": {
    "type": "git",
    "url": "https://github.com/launchthatbot/git-ops.git"
  },
  "files": [
    "SKILL.md",
    "README.md",
    "templates"
  ],
  "publishConfig": {
    "access": "public"
  },
  "scripts": {
    "build": "echo \"No build step required for skill package.\"",
    "lint": "echo \"No lint step required for skill package.\"",
    "typecheck": "echo \"No TypeScript source files to typecheck for skill package.\""
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "noEmit": true
  },
  "include": []
}
```

