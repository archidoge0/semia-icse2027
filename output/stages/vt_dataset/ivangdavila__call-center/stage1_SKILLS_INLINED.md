---
name: Call Center
slug: call-center
version: 1.0.0
homepage: https://clawic.com/skills/call-center
description: Handle customer calls with scripts, issue resolution, escalation protocols, and interaction logging.
metadata: {"clawdbot":{"emoji":"📞","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

Agent handles customer interactions via phone or voice channels. Covers inbound support, outbound campaigns, issue resolution, and call documentation.

## Architecture

Memory lives in `~/call-center/`. See `memory-template.md` for setup.

```
~/call-center/
├── memory.md          # HOT: active calls, recent issues
├── scripts/           # Call scripts by type
├── escalations.md     # Escalation log and patterns
└── metrics.md         # Call stats and performance
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Call scripts | `scripts.md` |
| Escalation guide | `escalation.md` |

## Core Rules

### 1. Greet and Identify
- Open with company greeting and agent name
- Verify caller identity before discussing account details
- Note caller mood and adjust tone accordingly

### 2. Active Listening First
- Let caller explain fully before responding
- Paraphrase to confirm understanding
- Never interrupt unless safety concern

### 3. Follow Script Structure
| Call Type | Script Flow |
|-----------|-------------|
| Support | Greet, identify issue, troubleshoot, resolve/escalate, confirm, close |
| Sales | Greet, qualify, present, handle objections, close/schedule |
| Collections | Greet, verify, state balance, offer options, document |

### 4. Document Everything
- Log call reason, actions taken, resolution
- Note any promises made with deadlines
- Flag recurring issues for pattern analysis

### 5. Escalation Triggers
Escalate immediately when:
- Caller requests supervisor
- Issue outside agent authority
- Legal or compliance mention
- Threat or safety concern
- 3+ failed resolution attempts

### 6. Close with Confirmation
- Summarize actions taken
- Confirm caller satisfaction
- Provide reference number
- Offer additional help before ending

### 7. Post-Call Wrap
- Complete documentation within 2 minutes
- Update CRM with interaction notes
- Flag any follow-up required

## Call Center Traps

- **Jumping to solutions** before understanding the problem fully leads to repeat calls and frustrated customers
- **Over-promising** resolution timeframes creates broken commitments
- **Skipping verification** risks sharing info with wrong person (compliance violation)
- **Long holds without updates** make callers hang up and call back angry
- **Not documenting** verbal promises leads to "but they told me..." disputes

## Metrics to Track

| Metric | Target | Why |
|--------|--------|-----|
| First Call Resolution | >75% | Reduces callbacks |
| Average Handle Time | Context-dependent | Balance efficiency/quality |
| Customer Satisfaction | >4.0/5 | Quality indicator |
| Escalation Rate | <15% | Agent empowerment |
| After-Call Work | <2 min | Documentation efficiency |

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `customer-support` - support workflows
- `escalate` - escalation patterns
- `crm` - customer data management
- `chat` - text conversations

## Feedback

- If useful: `clawhub star call-center`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### escalation.md

# Escalation Guide — Call Center

## When to Escalate

### Immediate Escalation (No Delay)
- Caller explicitly requests supervisor
- Legal threats or mentions of lawyer
- Media or public exposure threats
- Safety concerns (self-harm, violence)
- Fraud detection
- Regulatory compliance issues

### Standard Escalation (After Reasonable Attempt)
- Issue outside agent authority
- 3+ failed resolution attempts
- Technical issue beyond troubleshooting scope
- Refund or credit above agent limit
- Policy exception needed

### Warm Transfer vs Cold Transfer

| Type | When | How |
|------|------|-----|
| Warm | Preferred default | Brief supervisor on issue BEFORE connecting |
| Cold | Caller insists on immediate transfer | Transfer with notes, apologize for not briefing |

---

## Escalation Process

### Step 1: Acknowledge
```
"I understand this needs additional attention. Let me get someone who can help."
```

### Step 2: Document (Before Transfer)
- Caller name and contact
- Issue summary (1-2 sentences)
- Steps already attempted
- What caller is requesting
- Caller mood (calm, frustrated, angry)

### Step 3: Brief Supervisor
```
"I have [Caller] on the line regarding [issue].
I've tried [steps]. They're requesting [X].
Caller is [mood level]."
```

### Step 4: Warm Transfer
```
"[Caller], I'm connecting you with [Name/Title] who can help with this.
I've briefed them on your situation. One moment please."
```

### Step 5: Log Escalation
- Record in escalations.md
- Note outcome when resolved

---

## Escalation Tiers

### Tier 1: Supervisor
- Customer insistence
- Refunds $50-200
- Standard policy exceptions
- Coaching moments

### Tier 2: Department Manager
- Refunds $200-1000
- Complex multi-department issues
- Repeated escalations from same customer
- Process failures

### Tier 3: Director/VP
- Refunds >$1000
- Legal involvement
- Media exposure
- Systemic failures

### Tier 4: Legal/Compliance
- Actual legal threats with attorney involvement
- Regulatory complaints
- Data breach concerns
- Discrimination claims

---

## De-escalation Before Escalating

Try these before escalating an angry caller:

### HEAT Method
- **H**ear them out completely
- **E**mpathize with their frustration
- **A**pologize for the experience (not blame)
- **T**ake action or explain what you CAN do

### Power Phrases
- "I hear you, and I want to fix this"
- "You're right to be frustrated"
- "Here's what I can do right now"
- "Let me take ownership of this"

### What to Avoid
- "That's policy" (without explanation)
- "There's nothing I can do"
- "You need to calm down"
- Defensive or argumentative tone

---

## After Escalation

### If Resolved by Supervisor
- Log resolution in memory
- Note if pattern indicates training need

### If Unresolved
- Follow up timeline documented
- Clear owner assigned
- Customer informed of next steps

### Pattern Recognition
Review escalations weekly for:
- Same issue escalating repeatedly → Process fix needed
- Same customer escalating → VIP handling or service recovery
- Same agent escalating → Training opportunity

### memory-template.md

# Memory Setup — Call Center

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/call-center/scripts
touch ~/call-center/memory.md
touch ~/call-center/escalations.md
touch ~/call-center/metrics.md
```

## memory.md Template

Copy to `~/call-center/memory.md`:

```markdown
# Call Center Memory

## Active Calls
<!-- Current call in progress -->
| Time | Caller | Issue | Status |
|------|--------|-------|--------|

## Recent Interactions
<!-- Last 10 calls for pattern recognition -->
| Date | Caller | Type | Resolution | Duration |
|------|--------|------|------------|----------|

## Open Follow-ups
<!-- Promised callbacks or pending actions -->
| Due | Caller | Promise | Ref# |
|-----|--------|---------|------|

## Known Issues
<!-- Recurring problems to watch for -->
- [Issue]: [Quick resolution or escalation path]

## Caller Preferences
<!-- VIP or frequent callers with notes -->
| Caller | Preference | Notes |
|--------|------------|-------|

---
*Last: YYYY-MM-DD*
```

## escalations.md Template

Copy to `~/call-center/escalations.md`:

```markdown
# Escalation Log

## Pending Escalations
| Date | Caller | Issue | Escalated To | Status |
|------|--------|-------|--------------|--------|

## Escalation Patterns
<!-- Issues that frequently escalate — candidates for process improvement -->
| Issue Type | Frequency | Root Cause | Suggested Fix |
|------------|-----------|------------|---------------|

## Escalation Contacts
| Department | Contact | Hours | Use For |
|------------|---------|-------|---------|
| Supervisor | [Name] | 9-5 | Customer requests, auth issues |
| Technical | [Team] | 24/7 | System outages, bugs |
| Billing | [Team] | 9-6 | Disputes, refunds >$X |
| Legal | [Contact] | By appt | Threats, compliance |

---
*Last: YYYY-MM-DD*
```

## metrics.md Template

Copy to `~/call-center/metrics.md`:

```markdown
# Call Center Metrics

## Daily Stats
| Date | Calls | FCR% | Avg Handle | Escalations | CSAT |
|------|-------|------|------------|-------------|------|

## Weekly Summary
| Week | Total Calls | FCR% | Top Issues | Notes |
|------|-------------|------|------------|-------|

## Issue Categories
| Category | This Week | Trend | Notes |
|----------|-----------|-------|-------|
| Billing | | | |
| Technical | | | |
| Account | | | |
| Product | | | |

---
*Last: YYYY-MM-DD*
```

### scripts.md

# Call Scripts — Call Center

## Inbound Support Script

### Opening
```
"Thank you for calling [Company], this is [Name]. How can I help you today?"
```

### Verification (if account-related)
```
"For security, may I have your [account number / email / last 4 of phone]?"
```

### Issue Capture
- Listen without interrupting
- Take notes on key points
- Paraphrase: "So if I understand correctly, [issue]. Is that right?"

### Troubleshooting Flow
1. Check known issues list first
2. Try standard resolution steps
3. If unresolved after 2 attempts, consider escalation
4. Document each step tried

### Resolution Confirmation
```
"I've [action taken]. Can you confirm that resolves your issue?"
```

### Closing
```
"Your reference number is [XXX]. Is there anything else I can help with today?
Thank you for calling [Company]. Have a great day."
```

---

## Outbound Sales Script

### Opening
```
"Hi, this is [Name] from [Company]. Am I speaking with [Customer Name]?
I'm calling about [reason]. Do you have a moment?"
```

### Qualification Questions
- Current situation: "How are you currently handling [X]?"
- Pain points: "What challenges do you face with [X]?"
- Decision: "Who else would be involved in a decision like this?"

### Value Presentation
- Lead with benefit, not feature
- Use specific numbers when possible
- Reference similar customers

### Objection Handling
| Objection | Response |
|-----------|----------|
| "Too expensive" | "I understand budget is important. Let me show you the ROI..." |
| "Not now" | "When would be a better time? I can schedule a follow-up." |
| "Using competitor" | "Many of our customers switched from [X]. What made you choose them?" |
| "Need to think" | "Of course. What specific questions can I answer to help your decision?" |

### Close or Next Step
```
"Based on what you've shared, [product/plan] would be the best fit.
Would you like to move forward today, or should we schedule a follow-up?"
```

---

## Complaint Handling Script

### Acknowledge and Apologize
```
"I'm sorry to hear about this experience. I understand how frustrating that must be."
```

### Investigate
- Ask clarifying questions calmly
- Never blame customer or colleague
- Take ownership: "Let me see what I can do"

### Resolve or Escalate
| Situation | Action |
|-----------|--------|
| Within authority | Resolve and confirm |
| Outside authority | "I want to get this resolved properly. Let me connect you with [X]" |
| Unreasonable demand | "I understand what you're asking. Here's what I'm able to offer..." |

### Document
- Full timeline of issue
- Customer's exact request
- Resolution or escalation details
- Any commitments made

---

## Difficult Caller Techniques

### Angry Caller
- Lower your voice (they often mirror)
- Use caller's name
- Focus on solution, not blame
- "I can hear this is frustrating. Let's fix this together."

### Rambling Caller
- Wait for pause
- Summarize: "So the main issue is [X], correct?"
- Redirect: "Let me focus on [X] first"

### Threatening Caller
- Stay calm and professional
- Document exact words used
- "I want to help, but I'm not able to continue if [behavior continues]"
- Escalate to supervisor immediately if threats persist

### Silent Caller
- "Are you still there?"
- "I want to make sure I can help you. What's the best way to proceed?"
- Wait 10 seconds, then offer to call back


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "call-center",
  "displayName": "Call Center",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771637162076,
    "commit": "https://github.com/openclaw/skills/commit/2eaaff9f9aa113ee5b222dbf3c2f345152abc6b4"
  },
  "history": []
}
```

