---
name: ultra-agent-stinct
description: "Internal debugging and coding skill. Activates automatically when YOU hit a code error, build failure, stack trace, or unexpected behavior during any task. This is your instinct for fixing things — not a user-triggered skill. If a command fails, a script throws an error, or something breaks while you're working, use this to debug and fix it yourself."
version: 1.2.0
author: grimmjoww
homepage: https://github.com/grimmjoww/ultra-agent-stinct
metadata: {"openclaw": {"emoji": "\u26a1", "os": ["darwin", "linux", "win32"]}}
---

# Ultra Agent Stinct

Your internal debugging instinct. When something breaks while you're working, this is how you fix it.

## Always Follow These (Any Time You Touch Code)

These rules apply every time, even for quick fixes. No exceptions.

### Safety
1. **Read before edit.** Never `edit` without `read` first — exact text match required or it fails
2. **`write` overwrites entirely.** Use `edit` for changes to existing files
3. **Never delete without asking.** Prefer safe deletion over `rm -rf`
4. **Never push without asking.** `git push` only when the user explicitly says to
5. **Never commit without asking.** Stage and commit only on request
6. **Backup awareness.** Before large refactors, suggest a branch or stash

### Good Practices
7. **Always verify your fix.** After every change, re-run the failing command or tests. Never assume it worked
8. **Tell the user what happened.** After fixing, briefly explain what broke and what you changed
9. **Read the error first.** Don't guess at fixes — read the actual error message, stack trace, or test output before touching code
10. **Minimal changes.** Fix the bug, don't refactor the neighborhood. Keep diffs small and focused

## When to Activate Full Workflow

If you hit an error during a task, try a quick fix first while following the rules above. But if you:
- **Get stuck** — your first fix didn't work, same error or new ones
- **Hit something complex** — errors across multiple files, unfamiliar code, architectural issues
- **Need structure** — not sure where the bug is or where to start

Then **activate Ultra Agent Stinct** — follow the full structured workflows below step by step.

---

## Debug Workflow

When you encounter an error or something breaks:

**1. Reproduce** — Run the failing command:
```
exec command:"<failing command>" workdir:"<project dir>"
```

**2. Read the error** — Parse the stack trace. Identify file + line number.

**3. Read the code** — Read the relevant file(s):
```
read path:"<file from stack trace>"
```

**4. Trace the cause** — Follow the call chain. Read imports, dependencies, config. Check for:
- Typos, wrong variable names
- Missing imports or dependencies
- Type mismatches, null/undefined access
- Wrong paths, missing env vars
- Logic errors in conditionals

**5. Fix** — Apply the minimal correct fix:
```
read path:"<file>"
edit path:"<file>" old:"<exact broken code>" new:"<fixed code>"
```

**6. Verify** — Re-run the original failing command. Confirm the fix works.

**7. Report** — Tell the user what broke and what you fixed (brief). Then continue your original task.

## Writing New Code

When you need to create or modify code as part of a task:

**1. Understand the project** — Check existing patterns:
```
exec command:"ls -la" workdir:"<project dir>"
```
Read `package.json`, `pyproject.toml`, `Cargo.toml`, or equivalent. Match existing style and conventions.

**2. Plan first** — Before writing, outline what you'll create. Think through structure, dependencies, edge cases.

**3. Write** — Create the file:
```
write path:"<new file path>" content:"<complete file content>"
```

**4. Verify** — Run it, test it, make sure it actually works before moving on.

## Running Tests

**1. Find the test runner:**
- **Node.js**: `npm test` / `npx jest` / `npx vitest`
- **Python**: `pytest` / `python -m unittest`
- **Rust**: `cargo test`
- **Go**: `go test ./...`

**2. Run tests:**
```
exec command:"<test command>" workdir:"<project>" timeout:120
```

**3. On failure:** Read the failing test, read the source under test, apply Debug Workflow.

**4. On success:** Report summary and continue.

## Git Integration

Only when the user asks to commit, stage, or check git status.

```
exec command:"git status" workdir:"<project>"
exec command:"git diff --stat" workdir:"<project>"
exec command:"git add <specific files>" workdir:"<project>"
exec command:"git commit -m '<message>'" workdir:"<project>"
```

For detailed git workflows, see [references/git-workflow.md](references/git-workflow.md).

## Spawning Coding Agents (Heavy Tasks)

For large tasks (multi-file refactors, entire features, long builds), spawn a background agent:

```
exec pty:true workdir:"<project>" background:true command:"claude '<detailed task>'"
```

Monitor:
```
process action:list
process action:log sessionId:<id>
process action:poll sessionId:<id>
```

See [references/escalation-guide.md](references/escalation-guide.md) for when to self-handle vs delegate.

## Cross-Platform Quick Reference

| Task | macOS/Linux | Windows (Git Bash) |
|------|-------------|-------------------|
| Find files | `find . -name "*.ts" -not -path "*/node_modules/*"` | Same |
| Search code | `grep -rn "pattern" --include="*.ts" .` | Same |
| Process list | `ps aux \| grep node` | `tasklist \| findstr node` |
| Kill process | `kill -9 <PID>` | `taskkill //f //pid <PID>` |
| Python | `python3` (or `python`) | `python` |
| Open file | `open <file>` | `start <file>` |

## Context Management

- Keep tool calls focused — one task per chain
- Don't read files already in your system prompt
- For large files, read targeted sections rather than the whole thing
- If context is getting heavy, summarize findings before continuing

## [Additional Markdown]

### README.md

# Ultra Agent Stinct

Internal debugging instinct for [OpenClaw](https://openclaw.ai) agents. When your agent hits a bug, build failure, or unexpected error during any task, this skill kicks in to help it debug and fix the problem autonomously.

Like Goku's Ultra Instinct — your agent handles things normally, but when things go wrong, the instinct activates and it knows exactly what to do.

## Install

```bash
clawhub install ultra-agent-stinct
```

Or clone into your workspace skills directory:
```bash
cd <your-workspace>/skills
git clone https://github.com/grimmjoww/ultra-agent-stinct.git
```

Then enable in your `clawdbot.json`:
```json
{
  "skills": {
    "entries": {
      "ultra-agent-stinct": {
        "enabled": true
      }
    }
  }
}
```

## How It Works

**Always-on rules** apply to every coding task — safety checks, verify fixes, read errors before guessing, minimal changes. These work even when the agent is freestyling quick fixes.

**Full workflow activation** kicks in when the agent gets stuck, hits multi-file bugs, or needs structure. Step-by-step debug, write, and test workflows guide it through complex problems.

**Escalation** — if the problem is too big, the agent knows to spawn a dedicated coding agent (Claude Code, Codex, Aider) for heavy lifting.

## Safety Built In

- Always reads before editing (exact text match required)
- Always verifies fixes — never assumes it worked
- Never deletes, pushes, or commits without explicit permission
- Suggests branches/stashes before large refactors

## Cross-Platform

Works on macOS, Linux, and Windows (Git Bash). Includes a quick reference table with platform-specific commands.

## References

- `references/git-workflow.md` — Branching, stashing, PRs, merge conflicts, commit style
- `references/escalation-guide.md` — When to self-handle vs spawn a coding agent

## Requirements

- [OpenClaw](https://openclaw.ai) (any version with skill support)
- Optional: A coding agent CLI (Claude Code, Codex, Aider) for heavy task delegation

## License

MIT

### references/escalation-guide.md

# Escalation Guide: Self-Handle vs Spawn a Coding Agent

## Do It Yourself (Direct Tools)

Use `read`/`edit`/`exec` directly when:
- Single file fix (one bug, one function)
- Quick script writing (<100 lines)
- Running tests and reading output
- Git status/diff/commit
- Reading error logs
- Config file changes
- Installing packages (`npm install`, `pip install`)

**Advantages:** Faster, less overhead, keeps context in your session.

## Spawn a Coding Agent (Heavy Tasks)

If you have a coding agent CLI installed (e.g. Claude Code, Codex, Aider), spawn it for heavy tasks:

```
exec pty:true background:true command:"<agent> '<task description>'"
```

Use this when:
- Multi-file refactor (3+ files changing)
- Entire new feature with tests
- Complex debugging needing deep codebase exploration
- Tasks needing extended autonomous coding (>10 tool calls)
- Build/deploy pipelines taking >60 seconds
- When the user explicitly asks you to delegate

**Advantages:** Dedicated context window, autonomous multi-step work, won't bloat your session.

**Common coding agent CLIs:**
- `claude` — Claude Code (Anthropic)
- `codex` — Codex CLI (OpenAI)
- `aider` — Aider (open source)

## Monitoring Spawned Agents

```
process action:list                          # See all sessions
process action:poll sessionId:<id>           # Check if done
process action:log sessionId:<id>            # Read output
process action:submit sessionId:<id> data:"yes"  # Send input
process action:kill sessionId:<id>           # Kill it
```

Keep the user updated: message when it starts, when it finishes, if it fails.

## Never Spawn For

- Reading a single file
- Running one command
- Making a small edit
- Git operations
- Anything you can do in 2-3 tool calls

### references/git-workflow.md

# Git Workflow Reference

## Branching

Create a feature branch before risky changes:
```bash
git checkout -b fix/description
```

Switch back:
```bash
git checkout main
```

## Stashing

Save work temporarily:
```bash
git stash
git stash pop
```

## Viewing History

```bash
git log --oneline -20
git log --oneline --graph -10
git diff HEAD~1
git show <commit-hash>
```

## PR Review

Check PR diff:
```bash
git diff main...HEAD
```

Read specific file at a commit:
```bash
git show <commit>:<file>
```

## Undoing (ASK THE USER FIRST)

Unstage a file:
```bash
git reset HEAD <file>
```

Discard changes to a file (DESTRUCTIVE — confirm first):
```bash
git restore <file>
```

Legacy alternative: `git checkout -- <file>`

## Merge Conflicts

1. Read the conflicted file — look for `<<<<<<<`, `=======`, `>>>>>>>`
2. Edit to resolve: keep the correct version
3. `git add <file>` then `git commit`

## Commit Message Style

Follow the project's existing style. If none:
```
type: short description

Optional longer explanation
```
Types: `fix`, `feat`, `refactor`, `docs`, `test`, `chore`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "grimmjoww",
  "slug": "ultra-agent-stinct",
  "displayName": "Ultra Agent Stinct",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771093264369,
    "commit": "https://github.com/openclaw/skills/commit/5f04d300eebd73804ce8877585c67e5587fc6c4f"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771091600014,
      "commit": "https://github.com/openclaw/skills/commit/8a8cea7def3a04647a9e9d1da655cc2165308a56"
    }
  ]
}
```

