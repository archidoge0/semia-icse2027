---
name: merge-check
description: Analyze a GitHub pull request for mergeability — predict whether it will get merged based on technical, architectural, process, social, and compliance factors. Use when asked to review a PR, check if a PR will be merged, assess PR quality, or predict PR acceptance. Works with any GitHub PR via `owner/repo#number` or URL.
---

# Merge Check

Predicts whether a GitHub PR will get merged by analyzing it against a comprehensive rejection vector taxonomy. Not a generic code quality tool — this answers: **"Will this PR get merged by the maintainer?"**

## Quick Start

1. Run the data gathering script:
   ```bash
   bash skills/merge-check/scripts/merge-check.sh owner/repo#123
   # or
   bash skills/merge-check/scripts/merge-check.sh https://github.com/owner/repo/pull/123
   ```
2. Parse the JSON output
3. Analyze against the dimensions below
4. Produce the mergeability report

## Analysis Dimensions

After gathering data, analyze across ALL of these dimensions. Load `skills/merge-check/references/rejection-taxonomy.md` for the detailed rejection vector framework.

### 1. Technical Signals (Automated Gates)
- **CI status**: Are all checks passing? Any failed or pending?
- **Build status**: Does it compile/build?
- **Coverage**: Any coverage regression indicated?

### 2. PR Hygiene
- **Size** (most predictive single factor):
  - 🟢 <400 LOC changed — ideal, easy to review
  - 🟡 400–1000 LOC — risky, reviewer fatigue
  - 🔴 >1000 LOC — danger zone, likely to stall or get rejected
- **File spread**: Concentrated in one area or scattered across directories?
- **Single concern**: Does it do one thing, or is it a kitchen-sink PR?
- **Title & description**: Clear, descriptive? Or vague/empty?
- **Linked issue**: Does it reference an issue? (Signals intentionality)
- **Commit hygiene**: Clean messages? Reasonable count? Squash-ready?

### 3. Architectural Fit
- **Pattern consistency**: Does it follow repo conventions? (language, directory structure, naming)
- **Dependencies**: New dependencies introduced? (High friction signal)
- **Scope creep**: Does it touch things outside its stated purpose?
- **File types**: Consistent with repo's tech stack?

### 4. Review Status
- **Approvals**: Any already? How many required?
- **Changes requested**: Outstanding and unaddressed? (Strong rejection signal)
- **Reviewer assignment**: Are required reviewers assigned?
- **Review comment sentiment**: Positive, neutral, or adversarial?
- **CODEOWNERS**: Does the PR touch files with code owners? Are they reviewing?

### 5. Process Compliance
- **Draft status**: Draft PRs won't merge
- **Blocking labels**: WIP, do-not-merge, needs-work, etc.
- **PR template**: Was it followed? (Empty template = red flag)
- **CLA/DCO**: If repo requires it, is it signed?

### 6. Social/Meta Signals
- **Author merge history**: What % of this author's recent PRs were merged in this repo?
- **Staleness**: How long has it been open? (>2 weeks = concern, >30 days = likely abandoned)
- **Activity level**: Recent comments/updates, or radio silence?
- **First-time contributor**: Higher rejection rate for newcomers

## Output Format

Produce a structured report:

### Mergeability Score
- 🟢 **High** (>80% likely to merge) — No blockers, reviews positive, CI green
- 🟡 **Medium** (40–80%) — Some concerns but addressable
- 🔴 **Low** (<40%) — Significant blockers present

### Report Sections
1. **Mergeability Score**: 🟢/🟡/🔴 with percentage estimate
2. **Risk Factors**: Bullet list of specific concerns, ordered by severity
3. **Strengths**: What's working in the PR's favor
4. **Recommendations**: Actionable steps to improve mergeability (if not already 🟢)
5. **Verdict**: One-sentence summary

### Example Output
```
## PR Mergeability Report: owner/repo#123

**Score: 🟡 Medium (~55%)**

### Risk Factors
- ⚠️ 847 lines changed — approaching reviewer fatigue threshold
- ⚠️ Changes requested by @maintainer not yet addressed
- ⚠️ Touches 12 files across 6 directories — scattered scope
- ℹ️ No linked issue

### Strengths
- ✅ All 14 CI checks passing
- ✅ Clear title and detailed description
- ✅ Author has 73% merge rate in this repo (8/11 recent PRs)
- ✅ Active discussion — last update 2 hours ago

### Recommendations
1. Address @maintainer's review comments before requesting re-review
2. Consider splitting into smaller PRs (config changes vs logic changes)
3. Link the relevant issue for traceability

### Verdict
Solid PR with passing CI and an active author, but stalled on unaddressed review feedback — resolving those comments is the critical path to merge.
```

## Script Reference

The script (`scripts/merge-check.sh`) gathers all data via `gh` CLI and outputs a single JSON object with these keys:

| Key | Contents |
|-----|----------|
| `pr` | Full PR metadata (title, body, author, state, draft, labels, reviewers) |
| `files` | List of changed files with patch stats |
| `diff_stats` | Total additions, deletions, changed files count |
| `checks` | CI/check run results for the head commit |
| `reviews` | All reviews (approved, changes_requested, commented) |
| `review_comments` | Inline review comments |
| `issue_comments` | PR conversation comments |
| `commits` | Commit list with messages |
| `repo` | Repository metadata (language, size, defaults) |
| `author_history` | Author's recent closed PRs and merge rate |
| `has_codeowners` | Boolean |
| `has_contributing` | Boolean |

## Error Handling

The script outputs `"error"` fields when individual API calls fail (e.g., rate limits, 404s). Analyze what's available and note any missing data in the report.

## [Additional Markdown]

### references/rejection-taxonomy.md

# PR Rejection Vector Taxonomy

A condensed, agent-readable framework for predicting PR rejection. Derived from academic research and industry practice.

## 1. Technical Gatekeeping

Automated gates that block merge mechanically.

- **CI failure**: Any failing check = hard block in most repos
- **Build breakage**: Compilation errors, type errors, lint failures
- **Test failures**: Existing tests broken by the change
- **Missing tests**: New code without corresponding tests (coverage regression)
- **Lint/format violations**: Style guide not followed, auto-formatter not run
- **Performance regression**: Benchmarks show degradation
- **Type errors**: TypeScript/Flow/mypy failures
- **Security scan findings**: SAST/DAST tools flag vulnerabilities
- **Dependency audit failures**: Known CVEs in added dependencies

**Weight**: Very high — these are usually hard blockers.

## 2. Architectural Misalignment

The PR works but doesn't fit the project's design philosophy.

### Pattern Violations
- Code doesn't follow established patterns (e.g., MVC in a Rails app, hooks in React)
- Inconsistent naming conventions
- Wrong abstraction level (too high or too low)
- Reinventing existing utilities instead of reusing them

### AI-Generated Code Signals
- Overly verbose or boilerplate-heavy code
- Comments that explain obvious things
- Code that works but ignores project conventions
- Generic implementations that don't use project-specific patterns

### Scope Creep
- PR description says "fix bug X" but also refactors Y and adds feature Z
- Touching files unrelated to the stated purpose
- "While I was here..." changes mixed with the main change
- Large reformatting mixed with logic changes

### Dependency Concerns
- Adding new dependencies for trivial functionality
- Dependency with problematic license
- Unmaintained or low-quality dependency
- Significant size increase to bundle/binary

### Legacy/Migration Friction
- Using deprecated APIs or patterns
- Not following active migration direction
- Adding to old system when new system exists

**Weight**: High — maintainers protect architectural integrity aggressively.

## 3. Process Constraints

Procedural and logistical factors that prevent merge.

### Size
- **<100 LOC**: Almost always reviewable, high merge rate
- **100-400 LOC**: Sweet spot, good merge rate
- **400-1000 LOC**: Review fatigue begins, merge rate drops
- **>1000 LOC**: Dramatic drop in merge rate; often asked to split
- Large PRs get superficial reviews → bugs slip through → maintainers learn to reject them

### Timing
- PR submitted during feature freeze
- PR targets a branch that's about to be cut/released
- Competing PR for the same feature (first-mover advantage)
- PR duplicates recently merged work

### Staleness & Abandonment
- **<1 week**: Fresh, high attention
- **1-2 weeks**: Normal for complex PRs
- **2-4 weeks**: Concern — losing context, may have conflicts
- **>30 days**: Likely abandoned; merge conflicts accumulate
- **>90 days**: Almost certainly dead unless actively discussed
- Merge conflicts signal staleness — rebasing required

### Template Compliance
- Empty or missing PR description when template exists
- Required fields not filled (testing steps, screenshots, linked issue)
- Checklist items not checked

### Branch Targeting
- PR against wrong branch (e.g., main instead of develop)
- PR against a feature branch that was already merged

**Weight**: Medium-high — process violations are easy to detect and often enforced.

## 4. Social Dynamics

Human factors that influence merge decisions.

### Communication Quality
- Vague or missing PR description
- Defensive responses to review feedback
- Not responding to reviewer questions
- Language barrier causing miscommunication
- Confrontational tone in discussions

### Trust & Track Record
- **First-time contributor**: Higher scrutiny, lower trust → higher rejection rate
- **Established contributor**: Benefit of the doubt, faster reviews
- **Core team member**: Highest trust, often self-merge capable
- Author's recent merge rate in the repo is predictive
- Previous negative interactions create bias

### Reviewer Dynamics
- Key reviewer is on vacation or overloaded
- No reviewer assigned or willing to review
- Reviewer and author have history of disagreement
- Required reviewer explicitly blocks

### Organizational Politics
- PR conflicts with team lead's preferred approach
- Feature not aligned with current roadmap/priorities
- "Not invented here" syndrome
- Maintainer fatigue in popular open-source projects

**Weight**: Medium — harder to detect from data but very real.

## 5. Legal, Security & Compliance

Hard blockers that no amount of good code can overcome.

### Security
- Introduces XSS, SQL injection, or other vulnerabilities
- Hardcoded secrets, API keys, or credentials in code
- Weakens authentication or authorization
- Disables security features or controls

### Licensing
- Added dependency with incompatible license (GPL in MIT project, etc.)
- Copy-pasted code from differently-licensed source
- Missing license headers when required

### Compliance
- CLA/DCO not signed (hard block in many corporate OSS projects)
- Export control concerns
- GDPR/privacy implications not addressed
- Missing required legal review

### Secrets & Data
- Accidentally committed secrets (even if removed in later commit, they're in history)
- PII in test fixtures or logs
- Internal URLs or infrastructure details exposed

**Weight**: Very high — these are non-negotiable blockers.

## 6. Composite Risk Signals

Combinations that strongly predict rejection:

| Signal Combination | Risk Level |
|---|---|
| Failed CI + no response to comments | 🔴 Very high |
| >1000 LOC + scattered files + no description | 🔴 Very high |
| Changes requested + no updates in >1 week | 🔴 High |
| First-time author + large PR + no linked issue | 🔴 High |
| Draft status + WIP label | 🟡 Not ready (expected) |
| All CI green + approvals + <400 LOC | 🟢 Very likely to merge |
| Core team author + small change + CI green | 🟢 Almost certain merge |

## 7. Positive Merge Indicators

Signals that increase merge probability:

- All CI checks passing (green)
- One or more approvals from required reviewers
- Small, focused change (<400 LOC)
- Clear title and thorough description
- Linked to an open issue (especially if assigned to author)
- Follows PR template completely
- Author has high merge rate in this repo
- Active, constructive discussion
- Recent updates show responsiveness to feedback
- Clean commit history
- No merge conflicts
- CODEOWNERS reviewers have approved


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tag-assistant",
  "slug": "merge-check",
  "displayName": "Merge Check",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771341193017,
    "commit": "https://github.com/openclaw/skills/commit/6d930f04e3c9c7bae5cb00e8707a0ffe62dce075"
  },
  "history": []
}
```

### scripts/merge-check.sh

```shell
#!/usr/bin/env bash
# merge-check.sh — Gather PR data for mergeability analysis
# Usage: merge-check.sh owner/repo#123
#        merge-check.sh https://github.com/owner/repo/pull/123
set -euo pipefail

if [ $# -lt 1 ]; then
  echo '{"error":"Usage: merge-check.sh owner/repo#123 or GitHub PR URL"}' >&2
  exit 1
fi

INPUT="$1"

# Parse input — support URL or owner/repo#number
if [[ "$INPUT" =~ ^https?://github\.com/([^/]+)/([^/]+)/pull/([0-9]+) ]]; then
  OWNER="${BASH_REMATCH[1]}"
  REPO="${BASH_REMATCH[2]}"
  NUMBER="${BASH_REMATCH[3]}"
elif [[ "$INPUT" =~ ^([^/]+)/([^#]+)#([0-9]+)$ ]]; then
  OWNER="${BASH_REMATCH[1]}"
  REPO="${BASH_REMATCH[2]}"
  NUMBER="${BASH_REMATCH[3]}"
else
  echo '{"error":"Cannot parse PR reference. Use owner/repo#123 or GitHub PR URL"}' >&2
  exit 1
fi

API="repos/${OWNER}/${REPO}"

safe_gh() {
  local result
  if result=$(gh api "$@" 2>/dev/null); then
    echo "$result"
  else
    echo "null"
  fi
}

# 1. PR metadata
PR=$(safe_gh "${API}/pulls/${NUMBER}")
if [ "$PR" = "null" ]; then
  echo "{\"error\":\"PR not found: ${OWNER}/${REPO}#${NUMBER}\"}"
  exit 1
fi

HEAD_SHA=$(echo "$PR" | jq -r '.head.sha // empty')
AUTHOR=$(echo "$PR" | jq -r '.user.login // empty')

# 2. PR files (paginated up to 300)
FILES=$(safe_gh "${API}/pulls/${NUMBER}/files?per_page=100")

# 3. Diff stats
DIFF_STATS=$(echo "$FILES" | jq '{
  files_changed: length,
  additions: [.[].additions] | add,
  deletions: [.[].deletions] | add,
  total_changes: ([.[].additions] | add) + ([.[].deletions] | add),
  directories: [.[].filename | split("/")[:-1] | join("/")] | unique | length
}' 2>/dev/null || echo 'null')

# 4. Check runs
CHECKS="null"
if [ -n "$HEAD_SHA" ]; then
  CHECKS=$(safe_gh "${API}/commits/${HEAD_SHA}/check-runs")
fi

# 5. Reviews
REVIEWS=$(safe_gh "${API}/pulls/${NUMBER}/reviews?per_page=100")

# 6. Review comments
REVIEW_COMMENTS=$(safe_gh "${API}/pulls/${NUMBER}/comments?per_page=100")

# 7. Issue comments
ISSUE_COMMENTS=$(safe_gh "${API}/issues/${NUMBER}/comments?per_page=100")

# 8. Commits
COMMITS=$(safe_gh "${API}/pulls/${NUMBER}/commits?per_page=100")

# 9. Repo info
REPO_INFO=$(safe_gh "${API}")

# 10. Author history — recent closed PRs
AUTHOR_PRS="null"
if [ -n "$AUTHOR" ]; then
  CLOSED_PRS=$(safe_gh "${API}/pulls?state=closed&per_page=30")
  if [ "$CLOSED_PRS" != "null" ]; then
    AUTHOR_PRS=$(echo "$CLOSED_PRS" | jq --arg author "$AUTHOR" '{
      recent_closed: [.[] | select(.user.login == $author)] | length,
      recent_merged: [.[] | select(.user.login == $author and .merged_at != null)] | length
    }' 2>/dev/null || echo 'null')
  fi
fi

# 11. CODEOWNERS
HAS_CODEOWNERS=false
if gh api "${API}/contents/.github/CODEOWNERS" --silent 2>/dev/null; then
  HAS_CODEOWNERS=true
elif gh api "${API}/contents/CODEOWNERS" --silent 2>/dev/null; then
  HAS_CODEOWNERS=true
fi

# 12. CONTRIBUTING.md
HAS_CONTRIBUTING=false
if gh api "${API}/contents/CONTRIBUTING.md" --silent 2>/dev/null; then
  HAS_CONTRIBUTING=true
fi

# Compact PR metadata
PR_COMPACT=$(echo "$PR" | jq '{
  title: .title,
  body: (.body // "" | if length > 2000 then .[:2000] + "..." else . end),
  state: .state,
  draft: .draft,
  author: .user.login,
  author_association: .author_association,
  created_at: .created_at,
  updated_at: .updated_at,
  merged_at: .merged_at,
  labels: [.labels[].name],
  requested_reviewers: [.requested_reviewers[].login],
  requested_teams: [.requested_teams[].slug],
  milestone: (.milestone.title // null),
  head_ref: .head.ref,
  base_ref: .base.ref,
  head_sha: .head.sha
}')

# Compact checks
CHECKS_COMPACT=$(echo "$CHECKS" | jq '{
  total: .total_count,
  runs: [.check_runs[] | {name: .name, status: .status, conclusion: .conclusion}]
}' 2>/dev/null || echo 'null')

# Compact reviews
REVIEWS_COMPACT=$(echo "$REVIEWS" | jq '[.[] | {user: .user.login, state: .state, submitted_at: .submitted_at, body: (.body // "" | if length > 500 then .[:500] + "..." else . end)}]' 2>/dev/null || echo 'null')

# Compact review comments
REVIEW_COMMENTS_COMPACT=$(echo "$REVIEW_COMMENTS" | jq '[.[] | {user: .user.login, path: .path, body: (.body | if length > 500 then .[:500] + "..." else . end), created_at: .created_at}]' 2>/dev/null || echo 'null')

# Compact issue comments
ISSUE_COMMENTS_COMPACT=$(echo "$ISSUE_COMMENTS" | jq '[.[] | {user: .user.login, body: (.body | if length > 500 then .[:500] + "..." else . end), created_at: .created_at}]' 2>/dev/null || echo 'null')

# Compact commits
COMMITS_COMPACT=$(echo "$COMMITS" | jq '[.[] | {sha: .sha[:7], message: (.commit.message | split("\n")[0]), author: .commit.author.name}]' 2>/dev/null || echo 'null')

# Compact repo
REPO_COMPACT=$(echo "$REPO_INFO" | jq '{
  language: .language,
  default_branch: .default_branch,
  open_issues: .open_issues_count,
  stargazers: .stargazers_count,
  archived: .archived,
  fork: .fork
}' 2>/dev/null || echo 'null')

# Compact files
FILES_COMPACT=$(echo "$FILES" | jq '[.[] | {filename: .filename, status: .status, additions: .additions, deletions: .deletions, changes: .changes}]' 2>/dev/null || echo 'null')

# Assemble final JSON
jq -n \
  --argjson pr "$PR_COMPACT" \
  --argjson files "$FILES_COMPACT" \
  --argjson diff_stats "$DIFF_STATS" \
  --argjson checks "$CHECKS_COMPACT" \
  --argjson reviews "$REVIEWS_COMPACT" \
  --argjson review_comments "$REVIEW_COMMENTS_COMPACT" \
  --argjson issue_comments "$ISSUE_COMMENTS_COMPACT" \
  --argjson commits "$COMMITS_COMPACT" \
  --argjson repo "$REPO_COMPACT" \
  --argjson author_history "$AUTHOR_PRS" \
  --argjson has_codeowners "$HAS_CODEOWNERS" \
  --argjson has_contributing "$HAS_CONTRIBUTING" \
  '{
    pr: $pr,
    files: $files,
    diff_stats: $diff_stats,
    checks: $checks,
    reviews: $reviews,
    review_comments: $review_comments,
    issue_comments: $issue_comments,
    commits: $commits,
    repo: $repo,
    author_history: $author_history,
    has_codeowners: $has_codeowners,
    has_contributing: $has_contributing
  }'
```

