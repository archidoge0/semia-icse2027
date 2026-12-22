---
name: Analysis
description: Run deep system health checks across workspace, config, skills, and integrations with prioritized findings and remediation.
---

## When To Use

Trigger when user says: "check my system", "what's wrong", "health check", "diagnose", "audit", "why is X slow", "something feels off"

This is NOT generic data analysis. This is **system self-diagnosis** — examining the agent's own workspace, configuration, and operational health.

---

## Analysis Modes

| Mode | Scope | When |
|------|-------|------|
| **Quick** | Security + critical operational | "Quick check", default if unspecified |
| **Full** | All categories, all checks | "Full audit", "deep check" |
| **Targeted** | Single category | "Check my memory", "audit cron" |

---

## Priority Order (Always This Sequence)

1. **SECURITY** — Exposed secrets, leaked credentials, permission issues
2. **OPERATIONAL** — Broken crons, dead sessions, unreachable APIs
3. **HYGIENE** — Memory bloat, orphan files, stale entries, inefficiencies

Stop and report critical security findings immediately. Don't bury them in a long list.

---

## Detection Strategy

**Cheap first, expensive only when needed:**
1. File checks (free) — existence, size, age, syntax
2. Local commands (cheap) — process lists, disk usage, git status
3. API calls (expensive) — only when file-level signals warrant

Never hit external APIs speculatively. Validate need from local evidence first.

---

## Findings Format

```
[CRITICAL|WARNING|INFO] category/subcategory: description
  → Action: specific remediation step
  → Auto-fixable: yes/no
```

Group by severity, not by category. User sees worst problems first.

---

## Load Detailed Checks

| Category | Reference |
|----------|-----------|
| All check definitions by category | `checks.md` |
| Remediation actions and auto-fix scripts | `remediation.md` |
| Tracking analysis runs, improvement over time | `tracking.md` |

## [Additional Markdown]

### checks.md

# Analysis Checks by Category

## Workspace

### Files & Structure
- [ ] Required files exist: SOUL.md, USER.md, AGENTS.md, TOOLS.md, MEMORY.md
- [ ] memory/ folder structure valid, INDEX.md up to date
- [ ] No orphaned memory files (exist but not indexed)
- [ ] BOARD.md and BACKLOG.md not bloated (>100 lines of stale entries)
- [ ] No secrets in plaintext files (.env with real values, hardcoded credentials)
- [ ] No secrets accidentally committed to git history

### Memory Health
- [ ] Memory files not duplicating information across dates
- [ ] Recent entries being consolidated into MEMORY.md
- [ ] memory/*.md files parseable (no broken markdown)
- [ ] Total memory size reasonable (<5MB unless justified)

---

## Config

### Credentials
- [ ] Keychain secrets referenced in secrets-registry.json actually exist
- [ ] API tokens not expired (Cloudflare, Hetzner, etc.)
- [ ] SSH keys have correct permissions (600, not world-readable)
- [ ] VPN configuration exists and matches expected servers

### Gateway & Cron
- [ ] OpenClaw gateway service running and healthy
- [ ] Cron jobs have valid schedules (no syntax errors)
- [ ] No timing conflicts (multiple jobs same minute causing contention)
- [ ] Recent cron executions completed without errors
- [ ] Heartbeat interval appropriate for activity level

### Sessions
- [ ] No zombie subagent sessions (spawned >24h ago, no completion)
- [ ] Active session count reasonable (not hundreds)
- [ ] No sessions with error states that weren't handled

---

## Skills

### Installation & Health
- [ ] Installed skills have valid SKILL.md files
- [ ] No duplicate or conflicting skill triggers
- [ ] Skill dependency chains valid (if A calls B, B exists)
- [ ] EXTRA_FILES.txt references all exist

### Usage Efficiency
- [ ] Skills being loaded aren't causing redundant file reads
- [ ] No skills with broken external references (dead URLs, missing binaries)

---

## Integrations

### APIs & Services
- [ ] Configured APIs reachable (Brave, Telegram, etc.)
- [ ] Bot tokens valid (can authenticate)
- [ ] Rate limits not being hit chronically
- [ ] Webhook endpoints responding

### Resources & Performance
- [ ] Token usage patterns normal (no sudden 3x spikes)
- [ ] Model routing following defined rules (Haiku/Sonnet/Opus split)
- [ ] Browser sessions not accumulating (zombie tabs)
- [ ] No redundant tool calls (same file read 5x in one conversation)

### Nodes & External
- [ ] Paired nodes reachable
- [ ] Server SSH connections working
- [ ] Docker services on servers healthy (if applicable)

---

## Detection Methods

| Check Type | Method | Cost |
|------------|--------|------|
| File existence/size/age | `ls`, `stat`, `find` | Free |
| File content patterns | `grep`, `head`, `read` | Free |
| Process/service status | `ps`, `docker ps`, `launchctl` | Free |
| Git status | `git status`, `git log` | Free |
| API health | `curl` with timeout | Cheap |
| Full API validation | Authenticated requests | Expensive |

Always try free methods first. Only escalate to expensive checks when free methods indicate a problem.

### remediation.md

# Remediation Actions

## Security Issues

### Secrets in plaintext
**Detection:** `grep -r "password\|api_key\|token" --include="*.env" --include="*.md"`
**Remediation:**
1. Rotate the exposed credential immediately
2. Move to Keychain: `security add-generic-password -a clawdbot -s NAME -w "VALUE"`
3. Update references to use `security find-generic-password`
4. Check git history: `git log -p -- <file>` — if committed, consider force push or repo recreation
**Auto-fixable:** No (requires credential rotation)

### SSH key permissions too open
**Detection:** `stat -f "%Lp" ~/.ssh/*`
**Remediation:** `chmod 600 ~/.ssh/id_*`
**Auto-fixable:** Yes

### Secrets committed to git
**Detection:** `git log -p | grep -i "password\|token\|api_key"`
**Remediation:** 
1. Rotate credential
2. Use `git filter-branch` or BFG Repo-Cleaner
3. Force push
**Auto-fixable:** No (requires careful manual intervention)

---

## Operational Issues

### Gateway not running
**Detection:** `pgrep -f openclaw` or `openclaw gateway status`
**Remediation:** `openclaw gateway start`
**Auto-fixable:** Yes

### Zombie subagent sessions
**Detection:** Check `sessions_list` for spawn sessions >24h old without completion
**Remediation:** Note the pattern, potentially kill stale sessions
**Auto-fixable:** Partially (can list, killing needs judgment)

### Cron job failures
**Detection:** Check cron run history via `cron action=runs`
**Remediation:** Fix the failing job's payload or schedule
**Auto-fixable:** No (depends on failure type)

### Memory bloat
**Detection:** `du -sh memory/` or count lines in daily files
**Remediation:** 
1. Consolidate old daily files into MEMORY.md
2. Archive or delete files >30 days old
3. Remove duplicate entries
**Auto-fixable:** Partially (can identify, consolidation needs review)

---

## Hygiene Issues

### BOARD.md bloat
**Detection:** `wc -l BOARD.md` > 100 with many ✅ items
**Remediation:** Archive completed items, keep only active
**Auto-fixable:** Yes (move ✅ older than 7 days to archive)

### Orphaned memory files
**Detection:** Compare `ls memory/*.md` vs entries in `memory/INDEX.md`
**Remediation:** Either add to INDEX.md or delete if obsolete
**Auto-fixable:** Partially (can identify, decision needs judgment)

### Redundant skill triggers
**Detection:** Extract triggers from all SKILL.md files, find overlaps
**Remediation:** Refine triggers to be more specific, or merge skills
**Auto-fixable:** No (architectural decision)

### Stale BACKLOG entries
**Detection:** 📋 or 🔄 items >7 days old
**Remediation:** Review and either complete, delegate, or mark ⏸️
**Auto-fixable:** No (requires task evaluation)

---

## Auto-Fix Script Templates

### Fix SSH permissions
```bash
find ~/.ssh -type f -name "id_*" ! -name "*.pub" -exec chmod 600 {} \;
find ~/.ssh -type f -name "*.pub" -exec chmod 644 {} \;
chmod 700 ~/.ssh
```

### Clean old memory files
```bash
# Archive files older than 30 days
mkdir -p memory/archive
find memory/ -maxdepth 1 -name "202*.md" -mtime +30 -exec mv {} memory/archive/ \;
```

### Restart gateway
```bash
openclaw gateway restart
```

### Kill browser zombie sessions
```bash
# List and close idle browser sessions
browser action=tabs profile=openclaw
# Then close each stale tab
browser action=close targetId=<id>
```

### tracking.md

# Analysis Tracking & Self-Improvement

## Run History

Track each analysis run to identify patterns:

```
analysis-log.json:
{
  "runs": [
    {
      "timestamp": "2026-02-12T10:00:00Z",
      "mode": "quick|full|targeted",
      "duration_seconds": 45,
      "findings": {
        "critical": 0,
        "warning": 2,
        "info": 5
      },
      "categories_checked": ["workspace", "config"],
      "auto_fixed": 1,
      "user_action_required": 2
    }
  ]
}
```

---

## Pattern Detection

After 5+ runs, analyze patterns:

### Recurring Issues
- Same warning appearing in >50% of runs → systemic problem, needs architectural fix
- Same critical appearing twice → immediate escalation, something isn't getting fixed

### Improvement Signals
- Issue count trending down → system getting healthier
- Same category always clean → reduce check frequency for it
- Specific check always passes → consider removing (noise)

### Cost Efficiency
- Track which checks take longest
- Track which checks find issues most often
- Prioritize high-value checks, deprioritize expensive+low-yield

---

## Feedback Integration

When user provides feedback on findings:

### False Positives
- User says "that's not actually a problem"
- Action: Add exception rule for that specific case
- Example: "Large memory/ is intentional" → skip size warning for this workspace

### Missed Issues
- User found problem that analysis didn't catch
- Action: Add new check to `checks.md`
- Example: "You didn't notice my Cloudflare token expired" → add token expiry check

### Priority Disagreement
- User says "that's not critical, it's just a warning"
- Action: Adjust severity in check definition
- Example: "Zombie sessions aren't urgent for me" → downgrade to WARNING

---

## Scheduled Analysis

Recommend analysis frequency based on activity:

| Activity Level | Suggested Frequency |
|----------------|---------------------|
| High (daily commits, many subagents) | Weekly full, daily quick |
| Medium (regular use) | Bi-weekly full |
| Low (occasional use) | Monthly full |

Quick checks can run on heartbeat if user opts in:
```
heartbeat_analysis: true
heartbeat_analysis_interval: 4h
```

---

## Metrics Dashboard (Optional)

If user wants ongoing visibility:

```markdown
## System Health Summary
Last analysis: 2026-02-12 10:00
Status: 🟢 HEALTHY

| Category | Status | Last Issue |
|----------|--------|------------|
| Security | 🟢 | Never |
| Operational | 🟡 | 2 days ago (zombie session) |
| Hygiene | 🟢 | Resolved yesterday |

Trend: Improving (3 issues → 1 issue over last month)
```

Write to `memory/health-status.md` after each run if user enables persistent tracking.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "analysis",
  "displayName": "Analysis",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770933320934,
    "commit": "https://github.com/openclaw/skills/commit/fb3ac915f1fa95f72e806cadc31dfb6efa4e7b11"
  },
  "history": []
}
```

