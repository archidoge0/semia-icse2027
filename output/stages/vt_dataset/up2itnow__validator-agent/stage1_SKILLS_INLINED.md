# Validator Agent

Multi-round automated validation pipeline for TypeScript/Solidity projects. Runs 8 rounds of checks before any publish or deploy: compile gate, lint, test suite, security audit, type coverage, docs, changelog, and final review.

**The gold standard** — catches what manual review misses. Originally built to validate the agent-wallet-sdk before every npm publish. Now available as a reusable skill for any project.

## When to Use

- Before `npm publish` — run the full 8-round validation
- Before merging a PR — run as a quality gate
- After a dependency update — verify nothing regressed
- On any TypeScript or Solidity project in the workspace

## Quick Start

```
Run the Validator Agent on skills/agent-nexus-2/agent-wallet-sdk
```

Or trigger specific rounds:

```
Run Validator Agent round 0 (compile gate) on projects/mastra-plugin
```

## The 8 Rounds

### Round 0 — Compile Gate (BLOCKING)
```bash
cd <project> && npx tsc --noEmit 2>&1
```
**If this fails, ALL subsequent rounds are BLOCKED.** Nothing proceeds until compile is clean. This was added after a Feb 20 incident where broken types were published to npm.

### Round 1 — Lint
```bash
cd <project> && npm run lint 2>&1 | tail -20
```
Check for lint errors. Warnings are noted but don't block. Errors block.

### Round 2 — Test Suite
```bash
cd <project> && npm test 2>&1
```
Capture: total tests, passing, failing, skipped. Compare against baseline in `ops/test-baselines.md` if it exists. **Any test count drop = regression = BLOCK.**

### Round 3 — Security Audit
```bash
cd <project> && npm audit 2>&1 | tail -15
```
- 0 vulnerabilities → ✅ PASS
- Moderate only (transitive) → ⚠️ WARN (note but don't block)
- HIGH or CRITICAL → 🚨 BLOCK

### Round 4 — Type Coverage
```bash
cd <project> && npx type-coverage 2>&1 || echo "type-coverage not installed — skip"
```
If available, report percentage. Target: >95%. Below 90% = WARN.

### Round 5 — Documentation Check
- Does `README.md` exist and reference current version?
- Does `CHANGELOG.md` have an entry for the version being published?
- Are all exported functions documented?

### Round 6 — Changelog Verification
- Read `package.json` version field
- Read `CHANGELOG.md` — does it have an entry matching that version?
- If no changelog entry for current version → BLOCK publish

### Round 7 — Final Review Summary
Aggregate all rounds into a single verdict:

```
# Validator Agent Report — [project] — [timestamp]

## Verdict: [✅ PASS / ⚠️ WARN / 🚨 BLOCK]

| Round | Check | Result |
|-------|-------|--------|
| 0 | Compile | ✅/❌ |
| 1 | Lint | ✅/⚠️/❌ |
| 2 | Tests | ✅ X/X passing / ❌ regression |
| 3 | Security | ✅/⚠️/🚨 |
| 4 | Type Coverage | ✅ X% / ⚠️ / skipped |
| 5 | Docs | ✅/⚠️ |
| 6 | Changelog | ✅/❌ |
| 7 | Summary | [verdict] |

## Blocking Issues
[list or "None"]

## Warnings
[list or "None"]

## Recommendation
[PUBLISH / FIX FIRST / DO NOT PUBLISH]
```

Save report to: `ops/reports/validator-YYYY-MM-DD-HH-[project].md`

## Configuration

The skill auto-detects project type from:
- `package.json` → TypeScript/Node project
- `foundry.toml` → Solidity/Forge project

For Solidity projects, Round 0 uses `forge build` instead of `tsc`, Round 2 uses `forge test`, and Round 3 uses `forge audit` (if slither is available).

## Authority
- This skill is **read-only** — it checks and reports, never modifies code
- It produces a recommendation, never auto-publishes
- Max or Bill must approve the publish after reviewing the report

## [Additional Markdown]

### README.md

# Validator Agent

**Pre-deployment quality gate for OpenClaw skills.** Runs a 10-section validation covering security, testing, code quality, documentation, and more — then generates a structured `VALIDATION_REPORT.md`.

Built by the **up2itnow** team, creators of [Agent Wallet](https://clawhub.com/up2itnow/agentwallet-sdk).

## How to Use

Install this skill in your OpenClaw agent, then say:

```
Validate my project at /path/to/my/skill
```

Other trigger phrases: `security check`, `pre-deploy check`, `audit my code`, `is my skill safe`

## What It Checks

### 10 Validation Sections

| # | Section | What It Does |
|---|---------|-------------|
| 1 | **Security** 🔒 | Runs `npm audit`, `forge build`, `slither`, secret scanning (`ggshield`/`trufflehog`/grep), input validation, access control, reentrancy checks |
| 2 | **Testing** ✅ | Executes test suites (`forge test`, `npm test`, `pytest`), checks coverage, looks for edge-case tests |
| 3 | **Code Quality** 📐 | Runs linters (`eslint`, `solhint`, `ruff`), checks for dead code, complexity |
| 4 | **Documentation** 📚 | Verifies README, API docs, changelog, deploy guides |
| 5 | **CI/CD** 🔄 | Checks for workflows, clean builds, rollback plans |
| 6 | **Privacy & PII** 🛡️ | Scans for hardcoded PII, logging of sensitive data |
| 7 | **Maintainability** 🔧 | Lockfiles, dependency freshness, config externalization |
| 8 | **Usability** 🎨 | Error handling, landing pages, UX basics |
| 9 | **Marketability** 📣 | One-liner clarity, demos, social proof |
| 10 | **Final Gate** 🚪 | Summary, blocking issues, deploy readiness |

### 13 ClawHub Security Domains

Gateway exposure, DM policy, credentials, browser sandboxing, network binding, tool sandboxing, file permissions, plugin trust, logging/redaction, prompt injection, dangerous commands, secret scanning, dependency safety.

## Sample Output

```markdown
# Validation Report — my-skill

**Date:** 2026-02-15
**Validator:** Validator Agent (Internal AI-Assisted Review)

## Summary

| Section | Status | Issues |
|---------|--------|--------|
| 1. Security | 🟠 High | 2 unpinned deps, no lockfile |
| 2. Testing | ✅ Passed | 25/25 tests pass |
| 3. Code Quality | 🟡 Medium | 3 eslint warnings |
| ... | ... | ... |

**Overall:** 🟠 CONDITIONAL
```

## Severity Ratings

- 🔴 **Critical** — Must fix before deploy
- 🟠 **High** — Should fix before deploy
- 🟡 **Medium** — Fix soon
- ✅ **Passed** — No issues
- ⬜ **N/A** — Not applicable
- 🔵 **Skipped** — Tool unavailable

## Honesty Policy

All reports are labeled **"Internal AI-Assisted Review"**. This is not a third-party audit. The agent runs real tools and commands, and honestly marks checks as 🔵 Skipped when tooling is unavailable.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "up2itnow",
  "slug": "validator-agent",
  "displayName": "Validator Agent",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1772004741689,
    "commit": "https://github.com/openclaw/skills/commit/bf943a464be64edbaa35dd04a57311e17d59a370"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771207025705,
      "commit": "https://github.com/openclaw/skills/commit/51c97fcc7b9a733b8993c44d3569f99d8b693732"
    }
  ]
}
```

### skill.json

```json
{
  "name": "validator-agent",
  "version": "1.0.0",
  "description": "8-round automated validation pipeline for TypeScript/Solidity projects. Compile gate, lint, tests, security audit, type coverage, docs, changelog, and final review. The gold standard for pre-publish quality gates.",
  "author": "up2itnow",
  "license": "MIT",
  "tags": ["validation", "testing", "security", "typescript", "solidity", "quality", "ci-cd", "npm-publish"],
  "triggers": ["validate", "validator", "validation", "pre-publish", "quality check", "8 rounds"],
  "requirements": {
    "tools": ["exec"],
    "optional": ["web_search"]
  }
}
```

