---
name: causal-inference
description: Add causal reasoning to agent actions. Trigger on ANY high-level action with observable outcomes - emails, messages, calendar changes, file operations, API calls, notifications, reminders, purchases, deployments. Use for planning interventions, debugging failures, predicting outcomes, backfilling historical data for analysis, or answering "what happens if I do X?" Also trigger when reviewing past actions to understand what worked/failed and why.
---

# Causal Inference

A lightweight causal layer for predicting action outcomes, not by pattern-matching correlations, but by modeling interventions and counterfactuals.

## Core Invariant

**Every action must be representable as an explicit intervention on a causal model, with predicted effects + uncertainty + a falsifiable audit trail.**

Plans must be *causally valid*, not just plausible.

## When to Trigger

**Trigger this skill on ANY high-level action**, including but not limited to:

| Domain | Actions to Log |
|--------|---------------|
| **Communication** | Send email, send message, reply, follow-up, notification, mention |
| **Calendar** | Create/move/cancel meeting, set reminder, RSVP |
| **Tasks** | Create/complete/defer task, set priority, assign |
| **Files** | Create/edit/share document, commit code, deploy |
| **Social** | Post, react, comment, share, DM |
| **Purchases** | Order, subscribe, cancel, refund |
| **System** | Config change, permission grant, integration setup |

Also trigger when:
- **Reviewing outcomes** — "Did that email get a reply?" → log outcome, update estimates
- **Debugging failures** — "Why didn't this work?" → trace causal graph
- **Backfilling history** — "Analyze my past emails/calendar" → parse logs, reconstruct actions
- **Planning** — "Should I send now or later?" → query causal model

## Backfill: Bootstrap from Historical Data

Don't start from zero. Parse existing logs to reconstruct past actions + outcomes.

### Email Backfill

```bash
# Extract sent emails with reply status
gog gmail list --sent --after 2024-01-01 --format json > /tmp/sent_emails.json

# For each sent email, check if reply exists
python3 scripts/backfill_email.py /tmp/sent_emails.json
```

### Calendar Backfill

```bash
# Extract past events with attendance
gog calendar list --after 2024-01-01 --format json > /tmp/events.json

# Reconstruct: did meeting happen? was it moved? attendee count?
python3 scripts/backfill_calendar.py /tmp/events.json
```

### Message Backfill (WhatsApp/Discord/Slack)

```bash
# Parse message history for send/reply patterns
wacli search --after 2024-01-01 --from me --format json > /tmp/wa_sent.json
python3 scripts/backfill_messages.py /tmp/wa_sent.json
```

### Generic Backfill Pattern

```python
# For any historical data source:
for record in historical_data:
    action_event = {
        "action": infer_action_type(record),
        "context": extract_context(record),
        "time": record["timestamp"],
        "pre_state": reconstruct_pre_state(record),
        "post_state": extract_post_state(record),
        "outcome": determine_outcome(record),
        "backfilled": True  # Mark as reconstructed
    }
    append_to_log(action_event)
```

## Architecture

### A. Action Log (required)

Every executed action emits a structured event:

```json
{
  "action": "send_followup",
  "domain": "email",
  "context": {"recipient_type": "warm_lead", "prior_touches": 2},
  "time": "2025-01-26T10:00:00Z",
  "pre_state": {"days_since_last_contact": 7},
  "post_state": {"reply_received": true, "reply_delay_hours": 4},
  "outcome": "positive_reply",
  "outcome_observed_at": "2025-01-26T14:00:00Z",
  "backfilled": false
}
```

Store in `memory/causal/action_log.jsonl`.

### B. Causal Graphs (per domain)

Start with 10-30 observable variables per domain.

**Email domain:**
```
send_time → reply_prob
subject_style → open_rate
recipient_type → reply_prob
followup_count → reply_prob (diminishing)
time_since_last → reply_prob
```

**Calendar domain:**
```
meeting_time → attendance_rate
attendee_count → slip_risk
conflict_degree → reschedule_prob
buffer_time → focus_quality
```

**Messaging domain:**
```
response_delay → conversation_continuation
message_length → response_length
time_of_day → response_prob
platform → response_delay
```

**Task domain:**
```
due_date_proximity → completion_prob
priority_level → completion_speed
task_size → deferral_risk
context_switches → error_rate
```

Store graph definitions in `memory/causal/graphs/`.

### C. Estimation

For each "knob" (intervention variable), estimate treatment effects:

```python
# Pseudo: effect of morning vs evening sends
effect = mean(reply_prob | send_time=morning) - mean(reply_prob | send_time=evening)
uncertainty = std_error(effect)
```

Use simple regression or propensity matching first. Graduate to do-calculus when graphs are explicit and identification is needed.

### D. Decision Policy

Before executing actions:

1. Identify intervention variable(s)
2. Query causal model for expected outcome distribution
3. Compute expected utility + uncertainty bounds
4. If uncertainty > threshold OR expected harm > threshold → refuse or escalate to user
5. Log prediction for later validation

## Workflow

### On Every Action

```
BEFORE executing:
1. Log pre_state
2. If enough historical data: query model for expected outcome
3. If high uncertainty or risk: confirm with user

AFTER executing:
1. Log action + context + time
2. Set reminder to check outcome (if not immediate)

WHEN outcome observed:
1. Update action log with post_state + outcome
2. Re-estimate treatment effects if enough new data
```

### Planning an Action

```
1. User request → identify candidate actions
2. For each action:
   a. Map to intervention(s) on causal graph
   b. Predict P(outcome | do(action))
   c. Estimate uncertainty
   d. Compute expected utility
3. Rank by expected utility, filter by safety
4. Execute best action, log prediction
5. Observe outcome, update model
```

### Debugging a Failure

```
1. Identify failed outcome
2. Trace back through causal graph
3. For each upstream node:
   a. Was the value as expected?
   b. Did the causal link hold?
4. Identify broken link(s)
5. Compute minimal intervention set that would have prevented failure
6. Log counterfactual for learning
```

## Quick Start: Bootstrap Today

```bash
# 1. Create the infrastructure
mkdir -p memory/causal/graphs memory/causal/estimates

# 2. Initialize config
cat > memory/causal/config.yaml << 'EOF'
domains:
  - email
  - calendar
  - messaging
  - tasks

thresholds:
  max_uncertainty: 0.3
  min_expected_utility: 0.1

protected_actions:
  - delete_email
  - cancel_meeting
  - send_to_new_contact
  - financial_transaction
EOF

# 3. Backfill one domain (start with email)
python3 scripts/backfill_email.py

# 4. Estimate initial effects
python3 scripts/estimate_effect.py --treatment send_time --outcome reply_received --values morning,evening
```

## Safety Constraints

Define "protected variables" that require explicit user approval:

```yaml
protected:
  - delete_email
  - cancel_meeting
  - send_to_new_contact
  - financial_transaction

thresholds:
  max_uncertainty: 0.3  # don't act if P(outcome) uncertainty > 30%
  min_expected_utility: 0.1  # don't act if expected gain < 10%
```

## Files

- `memory/causal/action_log.jsonl` — all logged actions with outcomes
- `memory/causal/graphs/` — domain-specific causal graph definitions
- `memory/causal/estimates/` — learned treatment effects
- `memory/causal/config.yaml` — safety thresholds and protected variables

## References

- See `references/do-calculus.md` for formal intervention semantics
- See `references/estimation.md` for treatment effect estimation methods

## [Additional Markdown]

### references/do-calculus.md

# Do-Calculus Reference

Pearl's do-calculus distinguishes **seeing** from **doing**.

## Core Distinction

- `P(Y | X=x)` — probability of Y given we **observed** X=x
- `P(Y | do(X=x))` — probability of Y if we **intervene** to set X=x

These differ when confounders exist.

## Example: Email Timing

**Observation:** People who send emails at 6am get more replies.  
**Confounder:** Early senders are also more organized/persistent.

`P(reply | observed_send_time=6am)` ≠ `P(reply | do(send_time=6am))`

The intervention effect may be smaller (or zero) once you account for the confounder.

## Three Rules of Do-Calculus

Given causal graph G:

1. **Insertion/deletion of observations:**  
   `P(Y | do(X), Z, W) = P(Y | do(X), W)` if Z is d-separated from Y given X, W in G_X̄

2. **Action/observation exchange:**  
   `P(Y | do(X), do(Z), W) = P(Y | do(X), Z, W)` if Z is d-separated from Y given X, W in G_X̄Z̲

3. **Insertion/deletion of actions:**  
   `P(Y | do(X), do(Z), W) = P(Y | do(X), W)` if Z is d-separated from Y given X, W in G_X̄Z̄(W)

## Practical Application

For most Clawdbot use cases, full do-calculus isn't needed. Use:

1. **Randomization** — if you can randomize the intervention, `P(Y | do(X)) = P(Y | X)` in the experiment
2. **Backdoor adjustment** — control for confounders: `P(Y | do(X)) = Σ_z P(Y | X, Z=z) P(Z=z)`
3. **Instrumental variables** — when direct adjustment isn't possible

## When to Escalate

Use full do-calculus when:
- Multiple confounders with complex relationships
- Need to prove identifiability
- High-stakes decisions requiring formal guarantees

For email timing and scheduling, backdoor adjustment usually suffices.

## Resources

- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference*
- [Introduction to Causal Inference](https://www.bradyneal.com/causal-inference-course) — free online course

### references/estimation.md

# Treatment Effect Estimation

Practical methods for estimating causal effects from observational data.

## Average Treatment Effect (ATE)

```
ATE = E[Y(1)] - E[Y(0)]
    = E[Y | do(T=1)] - E[Y | do(T=0)]
```

Where T is treatment (e.g., send_time=morning vs evening).

## Method 1: Difference in Means (Randomized)

If you can randomize (e.g., A/B test email timing):

```python
ate = mean(Y[T==1]) - mean(Y[T==0])
se = sqrt(var(Y[T==1])/n1 + var(Y[T==0])/n0)
```

**Use when:** You control the intervention and can randomize.

## Method 2: Regression Adjustment

Control for confounders via linear regression:

```python
# Y = β0 + β1*T + β2*X1 + β3*X2 + ε
# β1 is the treatment effect, adjusted for confounders X1, X2

import statsmodels.api as sm
model = sm.OLS(Y, sm.add_constant(df[['treatment', 'confounder1', 'confounder2']]))
results = model.fit()
ate = results.params['treatment']
se = results.bse['treatment']
```

**Use when:** Linear relationships, known confounders.

## Method 3: Propensity Score Matching

Match treated/control units with similar propensity scores:

```python
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import NearestNeighbors

# 1. Estimate propensity scores
ps_model = LogisticRegression().fit(X_confounders, T)
propensity = ps_model.predict_proba(X_confounders)[:, 1]

# 2. Match on propensity
treated_idx = np.where(T == 1)[0]
control_idx = np.where(T == 0)[0]

nn = NearestNeighbors(n_neighbors=1)
nn.fit(propensity[control_idx].reshape(-1, 1))
matches = nn.kneighbors(propensity[treated_idx].reshape(-1, 1))[1]

# 3. Estimate ATE from matched pairs
matched_control_idx = control_idx[matches.flatten()]
ate = mean(Y[treated_idx]) - mean(Y[matched_control_idx])
```

**Use when:** Many confounders, non-linear relationships.

## Method 4: Inverse Propensity Weighting (IPW)

Weight observations by inverse propensity:

```python
# Treated: weight = 1/P(T=1|X)
# Control: weight = 1/P(T=0|X) = 1/(1-P(T=1|X))

weights_treated = 1 / propensity[T == 1]
weights_control = 1 / (1 - propensity[T == 0])

ate = (
    np.average(Y[T == 1], weights=weights_treated) -
    np.average(Y[T == 0], weights=weights_control)
)
```

**Use when:** Want population-level estimates, can model propensity well.

## Method 5: Doubly Robust Estimation

Combines regression and IPW — consistent if either model is correct:

```python
from econml.dr import DRLearner

dr = DRLearner()
dr.fit(Y, T, X_confounders)
ate = dr.ate(X_confounders)
```

**Use when:** Uncertain about model specification, want robustness.

## Confidence Intervals

Always report uncertainty:

```python
# 95% CI
ci_lower = ate - 1.96 * se
ci_upper = ate + 1.96 * se

# For decision-making, use conservative bound
if ci_lower > 0:
    print("Confident positive effect")
elif ci_upper < 0:
    print("Confident negative effect")
else:
    print("Effect uncertain — may need more data or user confirmation")
```

## Practical Guidelines for Clawdbot

1. **Start with regression** — simple, interpretable, usually sufficient
2. **Log everything** — you need outcome data to estimate effects
3. **Wait for sufficient n** — at least 30-50 observations per treatment level
4. **Check overlap** — propensity methods fail if treatment groups don't overlap
5. **Validate with holdout** — reserve recent data for prediction validation

## Quick Decision Matrix

| Situation | Method |
|-----------|--------|
| Can randomize | Difference in means |
| Few confounders, linear | Regression |
| Many confounders | Propensity matching/IPW |
| Uncertain about model | Doubly robust |
| Time series | Interrupted time series / diff-in-diff |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oswalpalash",
  "slug": "causal-inference",
  "displayName": "Causal Inference",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1769414192860,
    "commit": "https://github.com/clawdbot/skills/commit/f63387b4c8099192c5572bee9594e5d8784efe6c"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1769413609700,
      "commit": "https://github.com/clawdbot/skills/commit/64ad2649c45cbd0b3b25226432762769da53ac9e"
    }
  ]
}
```

### scripts/backfill_calendar.py

```python
#!/usr/bin/env python3
"""
Backfill causal action log from calendar history.

Usage:
    # Using gog CLI
    gog calendar list --after 2024-01-01 --format json > /tmp/events.json
    python backfill_calendar.py /tmp/events.json

    # Or query directly
    python backfill_calendar.py --days 90
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

DEFAULT_LOG_PATH = "memory/causal/action_log.jsonl"


def parse_time(time_str):
    """Parse various time formats to ISO."""
    if not time_str:
        return None
    for fmt in ["%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d"]:
        try:
            return datetime.strptime(time_str, fmt).isoformat()
        except ValueError:
            continue
    return time_str


def get_time_bucket(iso_time):
    """Categorize time into morning/afternoon/evening."""
    if not iso_time:
        return "unknown"
    try:
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        hour = dt.hour
        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        else:
            return "evening"
    except:
        return "unknown"


def get_day_of_week(iso_time):
    """Get day of week from ISO time."""
    if not iso_time:
        return "unknown"
    try:
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        return dt.strftime("%A").lower()
    except:
        return "unknown"


def infer_meeting_outcome(event):
    """Infer if meeting happened, was cancelled, etc."""
    status = event.get("status", "").lower()
    
    if status == "cancelled":
        return "cancelled"
    
    # Check if event is in the past
    end_time = event.get("end", {}).get("dateTime") or event.get("end", {}).get("date")
    if end_time:
        try:
            end_dt = datetime.fromisoformat(end_time.replace("Z", "+00:00"))
            if end_dt < datetime.now(timezone.utc):
                return "completed"
        except:
            pass
    
    return "scheduled"


def get_duration_minutes(event):
    """Calculate event duration in minutes."""
    start = event.get("start", {}).get("dateTime") or event.get("start", {}).get("date")
    end = event.get("end", {}).get("dateTime") or event.get("end", {}).get("date")
    
    if not start or not end:
        return None
    
    try:
        start_dt = datetime.fromisoformat(start.replace("Z", "+00:00"))
        end_dt = datetime.fromisoformat(end.replace("Z", "+00:00"))
        return int((end_dt - start_dt).total_seconds() / 60)
    except:
        return None


def backfill_from_json(json_path, log_path):
    """Backfill action log from JSON export."""
    with open(json_path) as f:
        events = json.load(f)
    
    if isinstance(events, dict):
        events = events.get("items", events.get("events", []))
    
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    count = 0
    for event in events:
        start_time = event.get("start", {}).get("dateTime") or event.get("start", {}).get("date")
        start_time = parse_time(start_time)
        
        attendees = event.get("attendees", [])
        attendee_count = len(attendees)
        
        # Determine action type
        creator = event.get("creator", {}).get("self", False)
        organizer = event.get("organizer", {}).get("self", False)
        
        if creator or organizer:
            action = "create_meeting"
        else:
            action = "accept_meeting"  # or invited
        
        outcome = infer_meeting_outcome(event)
        
        action_event = {
            "action": action,
            "domain": "calendar",
            "context": {
                "attendee_count": attendee_count,
                "duration_minutes": get_duration_minutes(event),
                "is_recurring": bool(event.get("recurringEventId")),
                "has_video": bool(event.get("hangoutLink") or event.get("conferenceData")),
            },
            "time": event.get("created") or start_time,
            "pre_state": {
                "scheduled_time": start_time,
                "day_of_week": get_day_of_week(start_time),
                "time_bucket": get_time_bucket(start_time),
            },
            "post_state": {
                "status": outcome,
            },
            "outcome": outcome,
            "outcome_observed_at": datetime.now(timezone.utc).isoformat(),
            "backfilled": True,
        }
        
        with open(path, "a") as f:
            f.write(json.dumps(action_event) + "\n")
        count += 1
    
    return count


def backfill_via_gog(days, log_path):
    """Backfill by querying gog directly."""
    after_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    
    result = subprocess.run(
        ["gog", "calendar", "list", "--after", after_date, "--format", "json"],
        capture_output=True, text=True
    )
    
    if result.returncode != 0:
        print(f"Error running gog: {result.stderr}", file=sys.stderr)
        return 0
    
    tmp_path = "/tmp/gog_calendar.json"
    with open(tmp_path, "w") as f:
        f.write(result.stdout)
    
    return backfill_from_json(tmp_path, log_path)


def main():
    parser = argparse.ArgumentParser(description="Backfill calendar actions")
    parser.add_argument("json_file", nargs="?", help="JSON file with calendar data")
    parser.add_argument("--days", "-d", type=int, default=90, help="Days to look back")
    parser.add_argument("--log-path", "-l", default=DEFAULT_LOG_PATH, help="Action log path")
    
    args = parser.parse_args()
    
    if args.json_file:
        count = backfill_from_json(args.json_file, args.log_path)
    else:
        count = backfill_via_gog(args.days, args.log_path)
    
    print(f"Backfilled {count} calendar actions to {args.log_path}")


if __name__ == "__main__":
    main()
```

### scripts/backfill_email.py

```python
#!/usr/bin/env python3
"""
Backfill causal action log from email history.

Usage:
    # Using gog CLI
    gog gmail list --sent --after 2024-01-01 --format json > /tmp/sent.json
    python backfill_email.py /tmp/sent.json

    # Or let script query directly (requires gog configured)
    python backfill_email.py --days 90
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

DEFAULT_LOG_PATH = "memory/causal/action_log.jsonl"


def parse_time(time_str):
    """Parse various time formats to ISO."""
    if not time_str:
        return None
    # Handle common formats
    for fmt in ["%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%SZ"]:
        try:
            return datetime.strptime(time_str, fmt).isoformat()
        except ValueError:
            continue
    return time_str


def get_time_bucket(iso_time):
    """Categorize time into morning/afternoon/evening."""
    if not iso_time:
        return "unknown"
    try:
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        hour = dt.hour
        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        else:
            return "evening"
    except:
        return "unknown"


def get_day_of_week(iso_time):
    """Get day of week from ISO time."""
    if not iso_time:
        return "unknown"
    try:
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        return dt.strftime("%A").lower()
    except:
        return "unknown"


def infer_recipient_type(email_data):
    """Infer recipient type from email metadata."""
    # This is a heuristic - customize based on your patterns
    to_addr = email_data.get("to", "").lower()
    subject = email_data.get("subject", "").lower()
    
    if any(x in to_addr for x in ["reply", "re:", "follow"]):
        return "warm"
    if any(x in subject for x in ["intro", "reaching out", "connect"]):
        return "cold"
    return "existing"


def check_reply_exists(email_data, all_emails):
    """Check if a reply was received to this email."""
    # Simple heuristic: look for emails with Re: subject from recipient
    subject = email_data.get("subject", "")
    to_addr = email_data.get("to", "")
    sent_time = email_data.get("date", "")
    
    for other in all_emails:
        other_subject = other.get("subject", "")
        other_from = other.get("from", "")
        other_time = other.get("date", "")
        
        # Check if it's a reply
        if (f"Re: {subject}" in other_subject or 
            f"RE: {subject}" in other_subject):
            if to_addr and to_addr in other_from:
                if other_time > sent_time:
                    return True, other_time
    
    return False, None


def backfill_from_json(json_path, log_path, all_emails=None):
    """Backfill action log from JSON export."""
    with open(json_path) as f:
        emails = json.load(f)
    
    if all_emails is None:
        all_emails = emails
    
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    count = 0
    for email in emails:
        sent_time = parse_time(email.get("date"))
        reply_received, reply_time = check_reply_exists(email, all_emails)
        
        event = {
            "action": "send_email",
            "domain": "email",
            "context": {
                "recipient_type": infer_recipient_type(email),
                "subject_length": len(email.get("subject", "")),
                "has_attachment": email.get("hasAttachment", False),
            },
            "time": sent_time,
            "pre_state": {
                "day_of_week": get_day_of_week(sent_time),
                "time_bucket": get_time_bucket(sent_time),
            },
            "post_state": {
                "reply_received": reply_received,
            },
            "outcome": "reply" if reply_received else "no_reply",
            "outcome_observed_at": reply_time or datetime.now(timezone.utc).isoformat(),
            "backfilled": True,
        }
        
        with open(path, "a") as f:
            f.write(json.dumps(event) + "\n")
        count += 1
    
    return count


def backfill_via_gog(days, log_path):
    """Backfill by querying gog directly."""
    after_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    
    # Get sent emails
    result = subprocess.run(
        ["gog", "gmail", "list", "--sent", "--after", after_date, "--format", "json"],
        capture_output=True, text=True
    )
    
    if result.returncode != 0:
        print(f"Error running gog: {result.stderr}", file=sys.stderr)
        return 0
    
    sent_emails = json.loads(result.stdout) if result.stdout.strip() else []
    
    # Get all emails for reply checking
    result = subprocess.run(
        ["gog", "gmail", "list", "--after", after_date, "--format", "json"],
        capture_output=True, text=True
    )
    all_emails = json.loads(result.stdout) if result.returncode == 0 and result.stdout.strip() else sent_emails
    
    # Write to temp and process
    tmp_path = "/tmp/gog_sent_emails.json"
    with open(tmp_path, "w") as f:
        json.dump(sent_emails, f)
    
    return backfill_from_json(tmp_path, log_path, all_emails)


def main():
    parser = argparse.ArgumentParser(description="Backfill email actions")
    parser.add_argument("json_file", nargs="?", help="JSON file with email data")
    parser.add_argument("--days", "-d", type=int, default=90, help="Days to look back (if querying gog)")
    parser.add_argument("--log-path", "-l", default=DEFAULT_LOG_PATH, help="Action log path")
    
    args = parser.parse_args()
    
    if args.json_file:
        count = backfill_from_json(args.json_file, args.log_path)
    else:
        count = backfill_via_gog(args.days, args.log_path)
    
    print(f"Backfilled {count} email actions to {args.log_path}")


if __name__ == "__main__":
    main()
```

### scripts/backfill_messages.py

```python
#!/usr/bin/env python3
"""
Backfill causal action log from message history (WhatsApp, Discord, Slack).

Usage:
    # WhatsApp via wacli
    wacli search --after 2024-01-01 --from me --format json > /tmp/wa_sent.json
    python backfill_messages.py /tmp/wa_sent.json --platform whatsapp

    # Or query directly
    python backfill_messages.py --platform whatsapp --days 90
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from collections import defaultdict

DEFAULT_LOG_PATH = "memory/causal/action_log.jsonl"


def parse_time(time_str):
    """Parse various time formats to ISO."""
    if not time_str:
        return None
    if isinstance(time_str, (int, float)):
        return datetime.fromtimestamp(time_str, tz=timezone.utc).isoformat()
    for fmt in ["%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%SZ"]:
        try:
            return datetime.strptime(time_str, fmt).isoformat()
        except ValueError:
            continue
    return time_str


def get_time_bucket(iso_time):
    """Categorize time into morning/afternoon/evening."""
    if not iso_time:
        return "unknown"
    try:
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        hour = dt.hour
        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        else:
            return "evening"
    except:
        return "unknown"


def find_response(msg, all_messages, max_hours=48):
    """Find if there was a response to this message."""
    chat_id = msg.get("chat_id") or msg.get("chatId") or msg.get("channel_id")
    sent_time = parse_time(msg.get("timestamp") or msg.get("date") or msg.get("time"))
    
    if not chat_id or not sent_time:
        return False, None, None
    
    sent_dt = datetime.fromisoformat(sent_time.replace("Z", "+00:00"))
    max_response_time = sent_dt + timedelta(hours=max_hours)
    
    for other in all_messages:
        other_chat = other.get("chat_id") or other.get("chatId") or other.get("channel_id")
        if other_chat != chat_id:
            continue
            
        # Skip if from me
        if other.get("from_me") or other.get("fromMe") or other.get("is_mine"):
            continue
        
        other_time = parse_time(other.get("timestamp") or other.get("date") or other.get("time"))
        if not other_time:
            continue
            
        other_dt = datetime.fromisoformat(other_time.replace("Z", "+00:00"))
        
        # Check if it's a response (after sent, within window)
        if sent_dt < other_dt <= max_response_time:
            delay_hours = (other_dt - sent_dt).total_seconds() / 3600
            return True, other_time, delay_hours
    
    return False, None, None


def backfill_from_json(json_path, log_path, platform, all_messages=None):
    """Backfill action log from JSON export."""
    with open(json_path) as f:
        messages = json.load(f)
    
    if isinstance(messages, dict):
        messages = messages.get("messages", [])
    
    if all_messages is None:
        all_messages = messages
    
    # Filter to only sent messages
    sent_messages = [
        m for m in messages 
        if m.get("from_me") or m.get("fromMe") or m.get("is_mine")
    ]
    
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    count = 0
    for msg in sent_messages:
        sent_time = parse_time(msg.get("timestamp") or msg.get("date") or msg.get("time"))
        response_received, response_time, delay_hours = find_response(msg, all_messages)
        
        message_text = msg.get("body") or msg.get("content") or msg.get("text") or ""
        
        event = {
            "action": "send_message",
            "domain": "messaging",
            "context": {
                "platform": platform,
                "message_length": len(message_text),
                "has_media": bool(msg.get("hasMedia") or msg.get("media")),
                "is_group": bool(msg.get("isGroup") or msg.get("is_group")),
            },
            "time": sent_time,
            "pre_state": {
                "time_bucket": get_time_bucket(sent_time),
            },
            "post_state": {
                "response_received": response_received,
                "response_delay_hours": delay_hours,
            },
            "outcome": "response" if response_received else "no_response",
            "outcome_observed_at": response_time or datetime.now(timezone.utc).isoformat(),
            "backfilled": True,
        }
        
        with open(path, "a") as f:
            f.write(json.dumps(event) + "\n")
        count += 1
    
    return count


def backfill_whatsapp(days, log_path):
    """Backfill from WhatsApp via wacli."""
    after_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    
    result = subprocess.run(
        ["wacli", "search", "--after", after_date, "--limit", "1000", "--format", "json"],
        capture_output=True, text=True
    )
    
    if result.returncode != 0:
        print(f"Error running wacli: {result.stderr}", file=sys.stderr)
        return 0
    
    all_messages = json.loads(result.stdout) if result.stdout.strip() else []
    
    tmp_path = "/tmp/wacli_messages.json"
    with open(tmp_path, "w") as f:
        json.dump(all_messages, f)
    
    return backfill_from_json(tmp_path, log_path, "whatsapp", all_messages)


def main():
    parser = argparse.ArgumentParser(description="Backfill message actions")
    parser.add_argument("json_file", nargs="?", help="JSON file with message data")
    parser.add_argument("--platform", "-p", default="whatsapp", 
                       choices=["whatsapp", "discord", "slack", "telegram"],
                       help="Messaging platform")
    parser.add_argument("--days", "-d", type=int, default=90, help="Days to look back")
    parser.add_argument("--log-path", "-l", default=DEFAULT_LOG_PATH, help="Action log path")
    
    args = parser.parse_args()
    
    if args.json_file:
        count = backfill_from_json(args.json_file, args.log_path, args.platform)
    elif args.platform == "whatsapp":
        count = backfill_whatsapp(args.days, args.log_path)
    else:
        print(f"Direct query not implemented for {args.platform}. Provide JSON file.", 
              file=sys.stderr)
        return
    
    print(f"Backfilled {count} message actions to {args.log_path}")


if __name__ == "__main__":
    main()
```

### scripts/estimate_effect.py

```python
#!/usr/bin/env python3
"""
Estimate treatment effects from the causal action log.

Usage:
    python estimate_effect.py --treatment send_time --outcome reply_received \
        --values morning,evening --log-path memory/causal/action_log.jsonl
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path
import math

DEFAULT_LOG_PATH = "memory/causal/action_log.jsonl"


def load_actions(log_path: str):
    """Load all actions from the log file."""
    path = Path(log_path)
    if not path.exists():
        return []
    
    actions = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                actions.append(json.loads(line))
    return actions


def extract_variable(action: dict, var_name: str):
    """Extract a variable from action, context, pre_state, or post_state."""
    if var_name in action:
        return action[var_name]
    for section in ["context", "pre_state", "post_state"]:
        if section in action and var_name in action[section]:
            return action[section][var_name]
    return None


def estimate_ate(actions: list, treatment_var: str, outcome_var: str, values: list):
    """Estimate average treatment effect between two treatment values."""
    if len(values) != 2:
        raise ValueError("Need exactly 2 treatment values for ATE estimation")
    
    groups = defaultdict(list)
    
    for action in actions:
        treatment = extract_variable(action, treatment_var)
        outcome = extract_variable(action, outcome_var)
        
        if treatment is None or outcome is None:
            continue
        
        # Convert outcome to numeric if boolean
        if isinstance(outcome, bool):
            outcome = 1.0 if outcome else 0.0
        elif isinstance(outcome, str):
            outcome = 1.0 if outcome.lower() in ("true", "yes", "1", "positive") else 0.0
        
        if str(treatment) in values:
            groups[str(treatment)].append(float(outcome))
    
    # Calculate means and standard errors
    results = {}
    for value in values:
        outcomes = groups[value]
        if outcomes:
            n = len(outcomes)
            mean = sum(outcomes) / n
            variance = sum((x - mean) ** 2 for x in outcomes) / n if n > 1 else 0
            se = math.sqrt(variance / n) if n > 0 else 0
            results[value] = {"mean": mean, "n": n, "se": se}
        else:
            results[value] = {"mean": None, "n": 0, "se": None}
    
    # Calculate ATE
    if results[values[0]]["mean"] is not None and results[values[1]]["mean"] is not None:
        ate = results[values[0]]["mean"] - results[values[1]]["mean"]
        # Pooled SE for ATE
        se1, se0 = results[values[0]]["se"], results[values[1]]["se"]
        ate_se = math.sqrt(se1**2 + se0**2) if se1 and se0 else None
    else:
        ate = None
        ate_se = None
    
    return {
        "treatment_var": treatment_var,
        "outcome_var": outcome_var,
        "groups": results,
        "ate": ate,
        "ate_se": ate_se,
        "interpretation": interpret_ate(ate, ate_se, values),
    }


def interpret_ate(ate, se, values):
    """Generate human-readable interpretation."""
    if ate is None:
        return "Insufficient data to estimate effect."
    
    if se is None or se == 0:
        return f"Effect of {values[0]} vs {values[1]}: {ate:.3f} (uncertainty unknown)"
    
    ci_lower = ate - 1.96 * se
    ci_upper = ate + 1.96 * se
    
    if ci_lower > 0:
        return f"Positive effect of {values[0]} vs {values[1]}: {ate:.3f} (95% CI: [{ci_lower:.3f}, {ci_upper:.3f}]) — confident"
    elif ci_upper < 0:
        return f"Negative effect of {values[0]} vs {values[1]}: {ate:.3f} (95% CI: [{ci_lower:.3f}, {ci_upper:.3f}]) — confident"
    else:
        return f"Uncertain effect of {values[0]} vs {values[1]}: {ate:.3f} (95% CI: [{ci_lower:.3f}, {ci_upper:.3f}]) — need more data"


def main():
    parser = argparse.ArgumentParser(description="Estimate treatment effects")
    parser.add_argument("--treatment", "-t", required=True, help="Treatment variable name")
    parser.add_argument("--outcome", "-o", required=True, help="Outcome variable name")
    parser.add_argument("--values", "-v", required=True, help="Treatment values to compare (comma-separated)")
    parser.add_argument("--log-path", "-l", default=DEFAULT_LOG_PATH, help="Action log path")
    
    args = parser.parse_args()
    values = [v.strip() for v in args.values.split(",")]
    
    actions = load_actions(args.log_path)
    if not actions:
        print("No actions found in log.")
        return
    
    result = estimate_ate(actions, args.treatment, args.outcome, values)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/log_action.py

```python
#!/usr/bin/env python3
"""
Log a causal action event to the action log.

Usage:
    python log_action.py --action send_email --outcome reply_received \
        --context '{"recipient_type": "warm"}' \
        --pre '{"days_since_contact": 5}' \
        --post '{"reply_delay_hours": 2}'
"""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_LOG_PATH = "memory/causal/action_log.jsonl"


def log_action(
    action: str,
    outcome: str,
    context: dict = None,
    pre_state: dict = None,
    post_state: dict = None,
    log_path: str = DEFAULT_LOG_PATH,
):
    """Append an action event to the causal action log."""
    event = {
        "action": action,
        "context": context or {},
        "time": datetime.now(timezone.utc).isoformat(),
        "pre_state": pre_state or {},
        "post_state": post_state or {},
        "outcome": outcome,
    }
    
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, "a") as f:
        f.write(json.dumps(event) + "\n")
    
    return event


def main():
    parser = argparse.ArgumentParser(description="Log a causal action event")
    parser.add_argument("--action", "-a", required=True, help="Action name")
    parser.add_argument("--outcome", "-o", required=True, help="Outcome label")
    parser.add_argument("--context", "-c", default="{}", help="Context JSON")
    parser.add_argument("--pre", default="{}", help="Pre-state JSON")
    parser.add_argument("--post", default="{}", help="Post-state JSON")
    parser.add_argument("--log-path", "-l", default=DEFAULT_LOG_PATH, help="Log file path")
    
    args = parser.parse_args()
    
    event = log_action(
        action=args.action,
        outcome=args.outcome,
        context=json.loads(args.context),
        pre_state=json.loads(args.pre),
        post_state=json.loads(args.post),
        log_path=args.log_path,
    )
    
    print(json.dumps(event, indent=2))


if __name__ == "__main__":
    main()
```

