---
name: smart-auto-updater
description: Smart auto-updater with AI-powered impact assessment. Checks updates, analyzes changes, evaluates system impact, and decides whether to auto-update or just report. Perfect for hands-off maintenance with safety guarantees.
---

# Smart Auto-Updater

AI-powered auto-updater that intelligently decides whether to update based on impact assessment. Safe, intelligent, and configurable.

## What it does

### 1. Check Phase
- Checks for OpenClaw updates
- Checks for skill updates via ClawHub
- Fetches changelog and diff

### 2. AI Analysis Phase
- Analyzes changes using LLM
- Evaluates system impact (架构/性能/兼容性)
- Classifies risk level (HIGH/MEDIUM/LOW)

### 3. Decision Phase

| Risk Level | Action |
|------------|--------|
| **HIGH** | Skip update, send detailed report |
| **MEDIUM** | Skip update, send warning + report |
| **LOW** | Auto-update, send summary |

### 4. Report Phase
- Generates readable update report
- Includes risk assessment
- Provides upgrade recommendations

## Quick Start

### Basic usage
```bash
# Run smart update check
openclaw sessions spawn \
  --agentId smart-auto-updater \
  --message "Run smart update check"
```

### With custom parameters
```bash
openclaw sessions spawn \
  --agentId smart-auto-updater \
  --message "Check updates with custom settings: auto-update LOW risk, report MEDIUM risk"
```

## Configuration

### Environment Variables

```bash
# AI Model (optional, defaults to configured model)
export SMART_UPDATER_MODEL="minimax-portal/MiniMax-M2.1"

# Auto-update threshold (default: LOW)
# Options: NONE (report only), LOW, MEDIUM
export SMART_UPDATER_AUTO_UPDATE="LOW"

# Risk tolerance (default: MEDIUM)
# HIGH: Only auto-update LOW risk
# MEDIUM: Auto-update LOW + MEDIUM risk
# LOW: Auto-update all
export SMART_UPDATER_RISK_TOLERANCE="MEDIUM"

# Report level (default: detailed)
# Options: brief, detailed, full
export SMART_UPDATER_REPORT_LEVEL="detailed"
```

## Report Format

### High Risk Report
```
🔴 Smart Auto-Updater Report

Update Available: v1.2.3 → v1.3.0

⚠️ Risk Level: HIGH

📋 Changes Summary:
- Breaking API changes detected
- Database migration required
- 3 files modified

🏗️ Impact Assessment:
- Architecture: MAJOR changes to core components
- Performance: Potential impact on startup time
- Compatibility: Breaks backward compatibility

🚫 Decision: SKIPPED

💡 Recommendations:
1. Review changelog manually
2. Test in staging environment
3. Schedule maintenance window

🗓️ Next Check: 24 hours
```

### Low Risk Auto-Update
```
🟢 Smart Auto-Updater Report

Updated: v1.2.3 → v1.2.4

✅ Risk Level: LOW

📋 Changes:
- Bug fixes (2)
- Performance improvements (1)

🏗️ Impact Assessment:
- Architecture: No changes
- Performance: Minor improvement
- Compatibility: Fully compatible

✅ Decision: AUTO-UPDATED

📊 Summary:
- OpenClaw: v1.2.3 → v1.2.4
- Skills updated: 2
- Skills unchanged: 15
- Errors: none

⏱️ Next Check: 24 hours
```

## Architecture

```
┌──────────────────┐
│  Trigger (Cron)  │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Check Updates    │ ← clawhub update --dry-run
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  AI Analysis     │ ← Analyze changes, assess risk
└────────┬─────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌───────┐  ┌───────┐
│ HIGH  │  │ MEDIUM│
│ Skip  │  │ Skip  │
└───┬───┘  └───┬───┘
    │          │
    ▼          ▼
┌───────┐  ┌───────┐
│ LOW   │  │ Report│
│ Update│  │ Only  │
└───┬───┘  └───────┘
    │          │
    └────┬─────┘
         │
         ▼
┌──────────────────┐
│  Generate Report  │ ← Send summary
└──────────────────┘
```

## Safety Features

1. **Dry Run First** - Always check before acting
2. **Risk Classification** - AI-powered impact assessment
3. **Configurable Thresholds** - Set your own risk tolerance
4. **Detailed Logging** - Every decision is logged
5. **Manual Override** - Always can review before updating

## Troubleshooting

### Updates keep being skipped
- Check risk tolerance setting
- Verify AI model is available
- Review changelog manually

### False positives (too many HIGH risk)
- Lower risk tolerance
- Check AI model prompts
- Review specific change patterns

### Reports not being delivered
- Verify delivery channel configuration
- Check gateway status
- Review session configuration

## References
- `references/risk-assessment.md` → AI risk assessment methodology
- `references/report-templates.md` → Report format examples
- `references/integration.md` → Integration with cron/jobs

## [Additional Markdown]

### references/integration.md

# Integration Guide

## Overview
How to integrate Smart Auto-Updater with cron jobs and other scheduling systems.

## Cron Integration

### Basic Daily Check
```bash
# Check daily at 9 AM, auto-update LOW risk
openclaw cron add \
  --name "Smart Auto-Update (Daily)" \
  --cron "0 9 * * *" \
  --tz "Asia/Shanghai" \
  --session isolated \
  --wake now \
  --deliver \
  --message "Run smart update check"
```

### Weekly Full Update
```bash
# Weekly on Sunday at 2 AM
openclaw cron add \
  --name "Smart Auto-Update (Weekly)" \
  --cron "0 2 * * 0" \
  --tz "Asia/Shanghai" \
  --session isolated \
  --wake now \
  --deliver \
  --message "Run weekly smart update check with detailed report"
```

### Security-Focused Check
```bash
# Daily security check (high sensitivity)
openclaw cron add \
  --name "Security Auto-Update" \
  --cron "0 3 * * *" \
  --tz "Asia/Shanghai" \
  --session isolated \
  --wake now \
  --deliver \
  --message "Run security-focused smart update check"
```

## Environment Configuration

### Complete Configuration File

Create `~/.config/smart-auto-updater.env`:

```bash
# AI Model
SMART_UPDATER_MODEL="minimax-portal/MiniMax-M2.1"

# Auto-update threshold
# NONE: Report only
# LOW: Auto-update LOW risk
# MEDIUM: Auto-update LOW + MEDIUM risk
SMART_UPDATER_AUTO_UPDATE="LOW"

# Risk tolerance
SMART_UPDATER_RISK_TOLERANCE="MEDIUM"

# Report level
SMART_UPDATER_REPORT_LEVEL="detailed"

# Notification channels
SMART_UPDATER_CHANNELS="feishu,discord"

# Timezone
SMART_UPDATER_TZ="Asia/Shanghai"

# Check frequency (hours)
SMART_UPDATER_CHECK_INTERVAL="24"

# Retry settings
SMART_UPDATER_MAX_RETRIES="2"
SMART_UPDATER_RETRY_DELAY="60"

# Logging
SMART_UPDATER_LOG_LEVEL="INFO"
SMART_UPDATER_LOG_FILE="~/.logs/smart-auto-updater.log"
```

## Workflow Examples

### High-Security Environment
```bash
# Only report, manual approval required
export SMART_UPDATER_AUTO_UPDATE="NONE"
export SMART_UPDATER_RISK_TOLERANCE="HIGH"
```

### Development Environment
```bash
# Auto-update everything
export SMART_UPDATER_AUTO_UPDATE="MEDIUM"
export SMART_UPDATER_RISK_TOLERANCE="LOW"
export SMART_UPDATER_REPORT_LEVEL="brief"
```

### Production Environment
```bash
# Conservative updates
export SMART_UPDATER_AUTO_UPDATE="LOW"
export SMART_UPDATER_RISK_TOLERANCE="MEDIUM"
export SMART_UPDATER_REPORT_LEVEL="detailed"
```

## Alerting Integration

### Feishu Webhook
```bash
export SMART_UPDATER_FEISHU_WEBHOOK="https://open.feishu.cn/webhook/xxx"
```

### Slack Webhook
```bash
export SMART_UPDATER_SLACK_WEBHOOK="https://hooks.slack.com/services/xxx"
```

### Discord Webhook
```bash
export SMART_UPDATER_DISCORD_WEBHOOK="https://discord.com/api/webhooks/xxx"
```

## Testing

### Dry Run Mode
```bash
# Test without actual changes
openclaw sessions spawn \
  --agentId smart-auto-updater \
  --message "Dry run: check updates without applying changes"
```

### Specific Version Check
```bash
# Check specific version update
openclaw sessions spawn \
  --agentId smart-auto-updater \
  --message "Check update from v1.2.0 to v1.3.0"
```

## Monitoring

### Health Check
```bash
# Verify skill is working
openclaw sessions spawn \
  --agentId smart-auto-updater \
  --message "Health check: verify configuration and connectivity"
```

### Statistics Report
```bash
# Get update statistics
openclaw sessions spawn \
  --agentId smart-auto-updater \
  --message "Generate update statistics report"
```

## Troubleshooting

### Skill Not Responding
1. Check skill is installed: `clawhub list`
2. Verify agent availability: `openclaw agents_list`
3. Check logs: `tail -f ~/.logs/smart-auto-updater.log`

### Updates Not Applied
1. Verify auto-update setting: `echo $SMART_UPDATER_AUTO_UPDATE`
2. Check risk level of updates
3. Review rejection reasons in reports

### Report Delivery Issues
1. Verify webhook configurations
2. Check gateway status: `openclaw gateway status`
3. Test channel connectivity manually

### references/report-templates.md

# Report Templates

## Short Report (Brief)

### Auto-Update Success
```
🟢 Updated: {old} → {new}
Skills: {updated}/{total}
Errors: {errors}
```

### Update Skipped
```
🟡 Update Available: {new}
Risk: {risk}
Action: Skipped
Reason: {reason}
```

## Medium Report (Detailed)

### Auto-Update Success
```
🟢 Smart Auto-Updater

✅ Updated: {old} → {new}

📊 Summary:
- OpenClaw: {old} → {new}
- Skills updated: {updated_count}
- Skills unchanged: {unchanged_count}
- Errors: {error_count}

📋 Key Changes:
{changes_summary}

🏗️ Impact: {impact_summary}

⏱️ Next check: {next_check}
```

### Update Skipped - LOW Risk Override
```
🟡 Smart Auto-Updater

Update Available: {new}

✅ Risk Assessment: LOW

📋 Changes:
{changes_summary}

🏗️ Impact: {impact_summary}

⚠️ Note: Auto-update enabled, but skipped due to configuration

💡 To auto-update LOW risk, set:
SMART_UPDATER_AUTO_UPDATE="LOW"

⏱️ Next check: {next_check}
```

### Update Skipped - MEDIUM Risk
```
🟠 Smart Auto-Updater

⚠️ Update Available: {new}

🚫 Risk Level: MEDIUM

📋 Changes:
{changes_summary}

🏗️ Impact Assessment:
- Architecture: {arch_impact}
- Performance: {perf_impact}
- Compatibility: {compat_impact}
- Security: {sec_impact}

🚫 Decision: SKIPPED

💡 Recommendations:
1. Review changelog manually
2. Test in staging environment
3. Update during maintenance window

⏱️ Next check: {next_check}
```

### Update Skipped - HIGH Risk
```
🔴 Smart Auto-Updater

🛑 Update Available: {new}

⚠️ Risk Level: HIGH

📋 Changes:
{changes_summary}

🏗️ Impact Assessment:
- Architecture: {arch_impact}
- Performance: {perf_impact}
- Compatibility: {compat_impact}
- Security: {sec_impact}

🛑 Decision: SKIPPED (CRITICAL)

🚨 Warnings:
{warnings}

💡 Required Actions:
1. Manual review REQUIRED
2. Backup current state
3. Plan maintenance window
4. Test thoroughly before production

📄 Full Changelog:
{full_changelog}

⏱️ Next check: {next_check}
```

## Full Report (Complete)

### Complete Auto-Update Report
```
🔄 Smart Auto-Updater - Complete Report

═══════════════════════════════════════
SYSTEM STATUS
═══════════════════════════════════════

OpenClaw:
  Current: {current_version}
  Latest:  {latest_version}
  Status:  {status}

Skills:
  Total:   {total_skills}
  Updated: {updated_skills}
  Current: {current_skills}
  Failed:  {failed_skills}

═══════════════════════════════════════
UPDATE DETAILS
═══════════════════════════════════════

Changelog:
{changelog}

═══════════════════════════════════════
RISK ASSESSMENT
═══════════════════════════════════════

Overall Risk: {risk_level}
Confidence:   {confidence}%

Breakdown:
  Architecture: {arch_score}/3 ({arch_impact})
  Performance:  {perf_score}/3 ({perf_impact})
  Compatibility:{compat_score}/3 ({compat_impact})
  Security:     {sec_score}/3 ({sec_impact})

Calculation:
  Score = ({arch_score} × 0.4) + ({perf_score} × 0.2) + ({compat_score} × 0.3) + ({sec_score} × 0.1)
  Score = {total_score}
  Risk = {risk_level}

═══════════════════════════════════════
IMPACT ANALYSIS
═══════════════════════════════════════

{impact_analysis}

═══════════════════════════════════════
DECISION
═══════════════════════════════════════

Action: {decision}
Reason: {decision_reason}

═══════════════════════════════════════
PERFORMANCE METRICS
═══════════════════════════════════════

Check Duration: {duration}ms
AI Analysis:    {ai_duration}ms
Total Time:     {total_duration}ms

═══════════════════════════════════════
NEXT STEPS
═══════════════════════════════════════

{next_steps}

═══════════════════════════════════════
Generated: {timestamp}
ID: {report_id}
═══════════════════════════════════════
```

## Emoji Indicators

| Risk Level | Emoji | Color | Auto-Update |
|------------|-------|-------|-------------|
| LOW | 🟢 | Green | ✅ Yes |
| MEDIUM | 🟡 | Yellow | ⚠️ No |
| HIGH | 🔴 | Red | 🚫 No |

## Channel Formatting

### Discord
```markdown
**Smart Auto-Updater Report**

**Status:** {status}
**Version:** {old} → {new}
**Risk:** {risk_level}

{summary}
```

### Slack
```markdown
🟢 *Smart Auto-Updater*
_Updated: {old} → {new}_
Risk: *{risk_level}*
{summary}
```

### Feishu
```markdown
**智能自动更新报告**

状态：{status}
版本：{old} → {new}
风险等级：{risk_level}

{summary}
```

### references/risk-assessment.md

# Risk Assessment Methodology

## Overview
AI-powered risk assessment evaluates update impact across multiple dimensions.

## Assessment Dimensions

### 1. Architecture Impact
- **LOW**: No structural changes
- **MEDIUM**: Minor refactoring, new components
- **HIGH**: Breaking changes, core architecture modifications

### 2. Performance Impact
- **LOW**: Bug fixes, minor optimizations
- **MEDIUM**: Performance tuning, new features
- **HIGH**: Major refactoring, potential performance regression

### 3. Compatibility Impact
- **LOW**: Fully backward compatible
- **MEDIUM**: Deprecation warnings, optional changes
- **HIGH**: Breaking changes, requires migration

### 4. Security Impact
- **LOW**: No security changes
- **MEDIUM**: Minor security improvements
- **HIGH**: Security fixes requiring immediate attention

## Risk Calculation

### Weighted Score
```
Architecture: 40%
Performance: 20%
Compatibility: 30%
Security: 10%

Total Score = (arch * 0.4) + (perf * 0.2) + (compat * 0.3) + (sec * 0.1)
```

### Risk Thresholds
- **LOW**: Total score < 2.0
- **MEDIUM**: Total score 2.0 - 3.5
- **HIGH**: Total score > 3.5

## Example Assessments

### Example 1: Bug Fix Update
```
Architecture: 1 + Performance: 1 + Compatibility: 1 + Security: 1
Score = (1 * 0.4) + (1 * 0.2) + (1 * 0.3) + (1 * 0.1) = 1.0
Risk: LOW → Auto-update
```

### Example 2: Feature Update
```
Architecture: 2 + Performance: 2 + Compatibility: 2 + Security: 1
Score = (2 * 0.4) + (2 * 0.2) + (2 * 0.3) + (1 * 0.1) = 1.9
Risk: LOW → Auto-update
```

### Example 3: Breaking Change
```
Architecture: 3 + Performance: 2 + Compatibility: 3 + Security: 1
Score = (3 * 0.4) + (2 * 0.2) + (3 * 0.3) + (1 * 0.1) = 2.7
Risk: MEDIUM → Skip + Warn
```

### Example 4: Major Release
```
Architecture: 3 + Performance: 3 + Compatibility: 3 + Security: 2
Score = (3 * 0.4) + (3 * 0.2) + (3 * 0.3) + (2 * 0.1) = 2.9
Risk: MEDIUM → Skip + Warn
```

### Example 5: Breaking Release
```
Architecture: 3 + Performance: 3 + Compatibility: 3 + Security: 3
Score = (3 * 0.4) + (3 * 0.2) + (3 * 0.3) + (3 * 0.1) = 3.0
Risk: MEDIUM → Skip + Warn
```

### Example 6: Security Critical
```
Architecture: 2 + Performance: 2 + Compatibility: 3 + Security: 3
Score = (2 * 0.4) + (2 * 0.2) + (3 * 0.3) + (3 * 0.1) = 2.6
Risk: MEDIUM → Skip + Warn
```

### Example 7: Critical Breaking
```
Architecture: 3 + Performance: 3 + Compatibility: 3 + Security: 3
Score = (3 * 0.4) + (3 * 0.2) + (3 * 0.3) + (3 * 0.1) = 3.0
Risk: MEDIUM → Skip + Warn
```

## AI Prompts

### Analysis Prompt
```
You are a system architecture expert. Analyze the following changelog and assess the risk level:

{changelog}

Consider:
1. Breaking changes to APIs or interfaces
2. Database migrations or schema changes
3. Performance implications
4. Security considerations
5. Backward compatibility

Provide:
- Risk level (LOW/MEDIUM/HIGH)
- Justification for each dimension
- Specific files or components affected
- Recommendations for safe update
```

### Scoring Prompt
```
Based on the analysis, calculate the risk score:

Architecture Impact (1-3): {arch}
Performance Impact (1-3): {perf}
Compatibility Impact (1-3): {compat}
Security Impact (1-3): {sec}

Score = (arch * 0.4) + (perf * 0.2) + (compat * 0.3) + (sec * 0.1)

Final Risk: LOW (score < 2.0) / MEDIUM (2.0-3.5) / HIGH (score > 3.5)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ruiwang20010702",
  "slug": "smart-auto-updater",
  "displayName": "Smart Auto Updater",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770361271049,
    "commit": "https://github.com/openclaw/skills/commit/4c4aa2221e24d9073b21142d462225ed1cd5a0d9"
  },
  "history": []
}
```

