---
name: Pull Request
slug: pull-request
version: 1.0.1
description: Create high-quality pull requests with pre-submission validation, maintainer-friendly formatting, and automated quality checks.
---

## When to Use

Before creating or suggesting a pull request to ANY repository. Acts as a quality filter to prevent wasting maintainer time and embarrassing the contributor.

## Quick Reference

| Domain | File |
|--------|------|
| Pre-submission checklist | `checklist.md` |
| Red flags to avoid | `red-flags.md` |
| Repository context gathering | `repo-context.md` |
| PR description templates | `templates.md` |

## Critical Rules

- **Read CONTRIBUTING.md first** — Adapt to project's workflow, not a fixed pattern
- **Issue policy depends on scope** — Small fixes may PR directly; features need discussion first
- **Disclose AI involvement** — Mark AI-assisted PRs in title/description
- **Run checks if possible** — If you can't run tests, say so explicitly
- **Match existing style** — Check for `.editorconfig`, `prettier`, `eslint` configs
- **Small and focused** — One logical change per PR
- **No secrets ever** — Use `<PLACEHOLDER>` syntax

## Issue Policy (Contextual)

**NOT all projects require issues first.** Check CONTRIBUTING.md, then:

| Change Type | Default Action |
|-------------|----------------|
| Typo, small bug fix | PR directly (unless CONTRIBUTING.md says otherwise) |
| New feature | Open Discussion/Issue first, wait for approval |
| Architecture change | RFC or Discussion required |
| When in doubt | Ask in issue before coding |

## AI-Assisted PRs

If this PR was created with AI assistance:

1. **Mark it** — Add `[AI-assisted]` to PR title or note in description
2. **Testing level** — State: `untested` / `lightly tested` / `fully tested`
3. **Include context** — Prompts or session logs if available and helpful
4. **Confirm understanding** — "I have reviewed this code and understand what it does"
5. **Human accountable** — Link to the human directing the contribution

## Rate Limiting (Avoid Spam)

- MAX 1 open PR per repo at a time
- Wait 24h between PRs to same repo
- If 2 PRs rejected consecutively → STOP and escalate to human
- Check repo's PR velocity first (don't flood low-activity projects)

## Abandonment Prevention

- MUST respond to review feedback within 48h
- If unable to address feedback, close with: "I cannot continue; @human please take over or close"
- Never leave PRs to rot

## Scope Boundaries — STOP and Discuss First If:

- Change touches >5 files OR >200 lines
- Change modifies public API
- Change involves security, auth, or crypto
- Change is in governance, licensing, or CoC
- Maintainer requested discussion in issue
- You're unsure if this aligns with project philosophy

## Human Escalation Required

Escalate to human when:
- Reviewer asks clarifying questions about design intent
- CI fails in non-obvious way
- Any pushback beyond "fix this typo"
- Reviewer seems confused or frustrated
- You can't run the test suite locally

## [Additional Markdown]

### checklist.md

# Pull Request Checklist

## Before Writing Any Code

- [ ] **Read CONTRIBUTING.md** — Understand project's specific requirements
- [ ] **Check issue policy** — Does this project require issues first, or accept direct PRs?
- [ ] **Search for duplicates** — Existing PRs or recently-closed attempts
- [ ] **Project accepts PRs** — Check activity, response times, any "not accepting contributions" notice
- [ ] **AI policy** — Search CONTRIBUTING.md for "AI", "bot", "automated" mentions
- [ ] **DCO/CLA** — Check if signing is required

## Scope Validation

- [ ] **Small enough** — Under 5 files and 200 lines? If not, needs discussion first
- [ ] **No API changes** — Public interfaces unchanged? If changed, needs discussion
- [ ] **No security-sensitive code** — Auth, crypto, permissions left alone?
- [ ] **No governance changes** — License, CoC, README philosophy unchanged?
- [ ] **Not in freeze** — Project not in release freeze or code lockdown?

## Before Committing

- [ ] **Tests pass** — Run project's test command (check package.json, Makefile, etc.)
- [ ] **Linting passes** — Use project's config, not your IDE defaults
- [ ] **Build succeeds** — If applicable
- [ ] **If can't run checks** — Note this explicitly in PR description
- [ ] **No debug code** — `console.log`, `print()`, `debugger`, `TODO: remove`
- [ ] **No commented code** — Delete or explain
- [ ] **No unrelated changes** — Diff is surgical
- [ ] **Matches project style** — Check configs: `.editorconfig`, `.prettierrc`, `.eslintrc`

## Branch Hygiene

- [ ] **Rebased on target** — No merge conflicts
- [ ] **Branch name** — Follows project convention if any
- [ ] **Target branch correct** — Check default branch, not assuming `main`

## Commits

- [ ] **Message format** — Matches project requirements (conventional commits, etc.)
- [ ] **Atomic commits** — Each is one logical change
- [ ] **No WIP commits** — Squashed before pushing
- [ ] **DCO sign-off** — If required: `git commit -s`

## Dependencies (If Any)

- [ ] **Justified** — Truly necessary
- [ ] **Maintained** — Active development
- [ ] **License compatible** — Check against project
- [ ] **Security clean** — No known vulnerabilities
- [ ] **Size reasonable** — Not adding 500KB for one function

## Tests

- [ ] **New tests for new code** — Coverage doesn't decrease
- [ ] **Regression test for bugs** — Would have caught this bug
- [ ] **Edge cases** — null, empty, invalid input

## Documentation

- [ ] **README updated** — If behavior changed
- [ ] **API docs updated** — If interfaces changed
- [ ] **CHANGELOG entry** — If project requires it

## Security

- [ ] **No secrets** — Not even "example" keys; use `<PLACEHOLDER>`
- [ ] **No unsafe patterns** — eval(), exec(), verify=False, debug=True
- [ ] **Input validation** — User input is sanitized

## AI-Assisted PR Requirements

- [ ] **Marked as AI-assisted** — In title or description
- [ ] **Testing level noted** — untested / lightly tested / fully tested
- [ ] **Prompts included** — If available and helpful
- [ ] **Understanding confirmed** — "I reviewed this and understand it"
- [ ] **Human linked** — Who directed this contribution

## PR Description

- [ ] **Links issue** — `Fixes #123` or `Closes #456` (if issue exists)
- [ ] **Explains what** — Summary of changes
- [ ] **Explains why** — Reasoning behind approach
- [ ] **Testing done** — How you verified it works
- [ ] **Screenshots** — For UI changes
- [ ] **Breaking changes** — Explicitly called out
- [ ] **Uses template** — If project has one

## After Opening

- [ ] **Monitor CI** — Fix failures promptly
- [ ] **Respond to feedback** — Within 48h
- [ ] **If can't continue** — Close with handoff message

### red-flags.md

# Pull Request Red Flags

## Instant Rejection Signals

These patterns cause maintainers to close PRs within 30 seconds:

### No Context
- PR appears out of nowhere for unsolicited feature
- No discussion, no approval, just code dump
- "I thought this would be cool" without checking if wanted

### Breaks CI Immediately
- Tests fail on first push
- Shows contributor never ran checks locally

### Scope Creep
- Title says "fix typo" but touches 47 files
- Refactors half the codebase "while fixing a bug"
- Multiple unrelated changes in one PR

### Wrong Target
- PRs to `main` when project uses `develop`
- Ignores branch naming conventions
- Didn't read CONTRIBUTING.md

### Already Addressed
- Issue was closed months ago
- Another PR already open doing same thing
- Duplicate of recently rejected PR

---

## AI-Generated PR Red Flags

Patterns that signal "an AI wrote this poorly":

### Hallucinated Code
- Uses functions that don't exist in the codebase
- References APIs from different libraries
- Invents patterns not used elsewhere in project

### Generic Everything
- Commit message: "Update file.js"
- PR description: "This PR fixes the bug"
- No specific references to actual changes

### Inconsistent Style
- Project uses snake_case, PR uses camelCase
- Different indentation or quote styles
- Ignores existing patterns for "better" ones

### Over-Documentation
- Comments that explain the obvious
- Verbose commit messages that sound robotic

### Drive-By Refactoring
- "Improved code quality" with no specifics
- Renamed variables "for clarity" without asking
- Reformatted unrelated code

### No AI Disclosure
- Clearly AI-generated but not marked
- Makes maintainers feel deceived when they realize

---

## Security Red Flags

### Accidental Vulnerabilities
- `verify=False`, `debug=True`, `allow_all_origins`
- SQL string concatenation instead of parameterized queries
- `eval()`, `exec()`, `pickle.loads()` without safeguards

### Suspicious Additions
- New external network calls
- Encoded/obfuscated content
- Changes to CI/CD configuration
- New dependencies from unknown sources

---

## Behavioral Red Flags

### Spam-Like
- Multiple PRs to same repo in short time
- Not responding to feedback
- Force-pushing without explanation

### Entitled
- @-mentioning maintainers for reviews after 1 day
- Arguing with rejection
- "Why hasn't this been merged yet?"

### Abandonment
- Opens PR, disappears
- Never responds to review comments
- WIP PR that stays WIP forever

### repo-context.md

# Repository Context Gathering

Before creating a PR, gather this context from the target repository.

## Essential Files to Read

### CONTRIBUTING.md
- Required PR format
- Branch naming conventions
- Commit message format
- CLA/DCO requirements
- Issue-first policies
- AI contribution policies

### .github/PULL_REQUEST_TEMPLATE.md
- Expected PR description format
- Required sections

### README.md
- Project purpose and scope
- Setup instructions
- Contribution guidelines if no CONTRIBUTING.md

---

## Code Style Detection

### Configuration Files to Check
| File | Reveals |
|------|---------|
| `.editorconfig` | Indentation, line endings |
| `.prettierrc` | Code formatting rules |
| `.eslintrc` | Linting rules |
| `tsconfig.json` | TypeScript strictness |
| `pyproject.toml` | Python formatting |

### Test Command Detection
| File | Check For |
|------|-----------|
| `package.json` | scripts.test, scripts.lint |
| `Makefile` | test, lint targets |
| `pyproject.toml` | pytest, ruff config |
| `.github/workflows/` | CI commands |

---

## Project Health Signals

### Activity Indicators
- Last commit date (stale if >6 months)
- Open PR response time
- Issue close rate

### Red Flags
- Many stale PRs with no response
- "Not accepting contributions" notice
- Archived repository

---

## What NOT to Read or Log

### Secrets
- `.env`, `.env.*` files
- `secrets/`, `credentials/`, `keys/` directories

### Sensitive Infrastructure
- Production URLs or IPs
- Database connection strings

---

## Quick Context Checklist

Before coding:
- [ ] Read CONTRIBUTING.md completely
- [ ] Check if issue exists and is open
- [ ] Verify no duplicate PRs
- [ ] Note target branch
- [ ] Note commit message format
- [ ] Sample code style from 5 files
- [ ] Understand test framework
- [ ] Verify project is actively maintained
- [ ] Check for AI contribution policy

### templates.md

# Pull Request Templates

## Standard PR Description

```markdown
## Summary

[One paragraph: what this PR does and why]

## Related Issue

Fixes #[number] (or: No issue - small fix per CONTRIBUTING.md)

## Changes

- [Specific change 1]
- [Specific change 2]

## Testing

- [ ] Tests pass locally
- [ ] Manual testing done

How verified: [describe]

## AI Disclosure (if applicable)

This PR was created with AI assistance.
- Testing level: [untested / lightly tested / fully tested]
- Human owner: @[username]

## Checklist

- [ ] Read CONTRIBUTING.md
- [ ] Tests pass
- [ ] Linting passes
```

---

## Bug Fix PR

```markdown
## Bug Fix: [Brief description]

Fixes #[number]

### Problem
[What was happening]

### Root Cause
[Why it happened]

### Solution
[What this PR changes]

### Testing
- Reproduced bug
- Applied fix
- Added regression test
```

---

## AI-Assisted PR

```markdown
## [AI-assisted] [Title]

### Summary
[What and why]

### AI Disclosure
- **Assisted by:** [tool name]
- **Testing level:** untested / lightly tested / fully tested
- **Human owner:** @[username]
- **I confirm:** I have reviewed this code and understand what it does

### Changes
[List]

### Notes for Reviewer
[Anything the AI couldn't verify]
```

---

## Commit Message Formats

### Conventional Commits
```
type(scope): description

[body]

[footer]
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

### With DCO Sign-Off
```
feat: add feature

Description.

Signed-off-by: Name <email>
```

Use `git commit -s` to auto-add.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "pull-request",
  "displayName": "Pull Request",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770993767148,
    "commit": "https://github.com/openclaw/skills/commit/c6077f5d5723065c7b45ea3440f7923c7ff63dd3"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770993668460,
      "commit": "https://github.com/openclaw/skills/commit/ca361355c6283c2d19b4ef53f54ccd93473eaf2f"
    }
  ]
}
```

