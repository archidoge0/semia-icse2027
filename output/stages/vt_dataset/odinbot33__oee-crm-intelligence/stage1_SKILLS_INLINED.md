# 🐾 CRM Intelligence — Smart Contact Filtering

> by Odin's Eye Enterprises — Ancient Wisdom. Modern Intelligence.

2-stage Berman-style filtering and contact scoring for your personal CRM. Learns what matters to you.

## What It Does

1. **Stage 1** — Quick keyword/pattern filter (fast, cheap)
2. **Stage 2** — AI-powered relevance scoring (deeper analysis)
3. **Learns** from your feedback to improve over time

## Trigger Phrases

- "filter my contacts"
- "score this lead"
- "who should I reach out to"
- "CRM filter"
- "prioritize contacts"

## Usage

```bash
# Filter contacts from a CSV/JSON
python crm_filter.py filter contacts.json

# Score a specific contact
python crm_filter.py score "John Doe" --context "met at conference"

# Show learning stats
python crm_filter.py stats
```

## Files

- `crm_filter.py` — main filtering engine
- `learning.json` — learned preferences (auto-updated)

## Requirements

- Python 3.10+
- `ANTHROPIC_API_KEY` environment variable (for Stage 2 AI scoring)

## For Agents

Run from the skill directory. Filter results come as JSON on stdout.

```bash
python crm_filter.py filter contacts.json --top 10
```

<!-- 🐾 Huginn watches, Muninn remembers -->

## [Additional Markdown]

### README.md

# CRM Intel Module 🐾

**Berman-style 2-stage filtering + contact scoring** for OEE's Personal CRM.

## Architecture

```
Contact → Stage 1 (Hard Filters) → Stage 2 (AI / Haiku) → Scoring → Decision
```

### Stage 1 — Hard Filters (instant, no API cost)
- Own emails/domains
- Generic inboxes (`info@`, `team@`, `noreply@`, etc.)
- Marketing domains (`tx.`, `cx.`, `mail.`, `email.` prefixes)
- Known skip domains (GitHub notifications, Stripe, etc.)
- Previously rejected contacts

### Stage 2 — AI Classification (Claude Haiku)
- Rejects automated senders, newsletters, cold outreach
- Approves real people with genuine 2-way interaction
- Requires `ANTHROPIC_API_KEY` env var

### Scoring (0–150+)

| Signal | Points |
|---|---|
| Base | 50 |
| Per exchange (max 4) | +5 each |
| Per meeting (max 5) | +3 each |
| Preferred title | +15 |
| Small meetings (≤3 ppl) | +10 |
| Last interaction ≤7d | +10 |
| Last interaction ≤30d | +5 |
| In both email + calendar | +25 |
| Recognizable role | +10 |
| Known company | +5 |

## Usage

```python
from crm_filter import CRMFilter

crm = CRMFilter("learning.json")

# Single contact
result = crm.evaluate_contact({
    "email": "jane@startup.com",
    "name": "Jane Smith",
    "title": "CEO",
    "exchange_count": 4,
    "meeting_count": 2,
    "meeting_avg_attendees": 2,
    "last_interaction": "2026-02-10T12:00:00",
    "in_email": True,
    "in_calendar": True,
    "has_role": True,
    "known_company": True,
    "has_replies": True,
    "subjects": ["Catch up", "Partnership idea"],
})

# Batch
results = crm.evaluate_batch(contacts_list)
print(crm.summary(results))
crm.save_config()  # persist rejected contacts
```

### CLI

```bash
# Quick stage-1 check
python crm_filter.py --email noreply@github.com

# Batch from JSON file
python crm_filter.py --input contacts.json

# Demo mode
python crm_filter.py
```

## Configuration — `learning.json`

Edit to customize filtering behavior:

- **`own_emails`** / **`own_domains`** — your addresses (always filtered)
- **`skip_domains`** — notification/marketing domains
- **`prefer_titles`** — titles that get +15 score boost
- **`skip_keywords`** — subject-line signals for AI rejection
- **`min_exchanges`** — minimum exchanges for consideration
- **`max_days_between`** — contacts go STALE after this many days
- **`rejected_contacts`** — auto-populated, persisted across runs

## Dependencies

- `anthropic` Python SDK (for Stage 2 AI classification)
- `ANTHROPIC_API_KEY` environment variable

```bash
pip install anthropic
```

---
*🐾*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "odinbot33",
  "slug": "oee-crm-intelligence",
  "displayName": "OEE CRM Intelligence",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771081030976,
    "commit": "https://github.com/openclaw/skills/commit/10e709f62a003384ab5654eb2a250c36c19b689e"
  },
  "history": []
}
```

### crm_filter.py

```python
#!/usr/bin/env python3
"""
CRM Intelligence Module — Berman-style 2-stage filtering + contact scoring.
Part of OEE's Personal CRM toolkit.

Usage:
    from crm_filter import CRMFilter
    crm = CRMFilter("learning.json")
    result = crm.evaluate_contact(contact_dict)

🐾 hidden paw prints throughout
"""

import json
import os
import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

# 🐾
PAW = "\U0001F43E"

# ---------------------------------------------------------------------------
# Generic inbox prefixes & marketing subdomain prefixes
# ---------------------------------------------------------------------------
GENERIC_PREFIXES = {"info", "team", "partnerships", "noreply", "no-reply",
                    "support", "hello", "sales", "billing", "admin",
                    "contact", "help", "feedback", "mailer-daemon"}

MARKETING_DOMAIN_PREFIXES = {"noreply.", "tx.", "cx.", "mail.", "email.",
                             "bounce.", "post.", "msg.", "e.", "em."}


class CRMFilter:
    """Two-stage contact filter with scoring, powered by learning.json."""

    def __init__(self, learning_path: str = "learning.json"):
        self.learning_path = Path(learning_path)
        self.config = self._load_config()
        # Cache for rejected emails (runtime + persisted)
        self._rejected: set[str] = set(self.config.get("rejected_contacts", []))

    # -- config ----------------------------------------------------------------

    def _load_config(self) -> dict:
        if self.learning_path.exists():
            with open(self.learning_path) as f:
                return json.load(f)
        return {}

    def save_config(self):
        """Persist learning.json (e.g. after adding rejected contacts)."""
        self.config["rejected_contacts"] = sorted(self._rejected)
        with open(self.learning_path, "w") as f:
            json.dump(self.config, f, indent=2)
            f.write("\n")  # 🐾

    # -- Stage 1: hard filters -------------------------------------------------

    def _is_own_email(self, email: str) -> bool:
        own_emails = {e.lower() for e in self.config.get("own_emails", [])}
        own_domains = {d.lower() for d in self.config.get("own_domains", [])}
        if email.lower() in own_emails:
            return True
        domain = email.split("@")[-1].lower()
        return domain in own_domains

    def _is_generic_inbox(self, email: str) -> bool:
        local = email.split("@")[0].lower()
        return local in GENERIC_PREFIXES

    def _is_marketing_domain(self, email: str) -> bool:
        domain = email.split("@")[-1].lower()
        return any(domain.startswith(p) for p in MARKETING_DOMAIN_PREFIXES)

    def _is_skip_domain(self, email: str) -> bool:
        domain = email.split("@")[-1].lower()
        return domain in {d.lower() for d in self.config.get("skip_domains", [])}

    def _was_rejected(self, email: str) -> bool:
        return email.lower() in self._rejected

    def stage1_filter(self, email: str) -> tuple[bool, str]:
        """Return (reject, reason). reject=True means hard-filtered out."""
        email = email.strip().lower()
        if self._is_own_email(email):
            return True, "own_email"
        if self._is_generic_inbox(email):
            return True, "generic_inbox"
        if self._is_marketing_domain(email):
            return True, "marketing_domain"
        if self._is_skip_domain(email):
            return True, "skip_domain"
        if self._was_rejected(email):
            return True, "previously_rejected"
        return False, "passed"  # 🐾

    # -- Stage 2: AI classification --------------------------------------------

    def stage2_classify(self, contact: dict) -> tuple[str, str]:
        """
        Use Claude Haiku to classify a contact as APPROVE or REJECT.
        Returns (decision, reasoning).
        Requires ANTHROPIC_API_KEY env var.
        """
        try:
            import anthropic
        except ImportError:
            # Fallback: approve and let scoring sort it out
            return "APPROVE", "anthropic SDK not installed — skipping AI stage"

        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            return "APPROVE", "no ANTHROPIC_API_KEY — skipping AI stage"

        client = anthropic.Anthropic(api_key=api_key)

        skip_kw = ", ".join(self.config.get("skip_keywords", []))
        prompt = f"""Classify this email contact for a personal CRM.

Contact info:
- Email: {contact.get('email', 'unknown')}
- Name: {contact.get('name', 'unknown')}
- Sample subjects: {contact.get('subjects', [])}
- Exchange count: {contact.get('exchange_count', 0)}
- Has replies from them: {contact.get('has_replies', False)}
- Last interaction: {contact.get('last_interaction', 'unknown')}

Skip keywords (signals for rejection): {skip_kw}

Rules:
- REJECT automated/notification senders
- REJECT newsletters, digests, automated reports
- REJECT cold outreach with low engagement (0-1 exchanges, no replies)
- APPROVE only real people with genuine 2-way interaction

Respond with exactly one line: APPROVE or REJECT followed by a brief reason.
Example: APPROVE - Real person, 5 exchanges, genuine conversation"""

        resp = client.messages.create(
            model="claude-3-5-haiku-latest",
            max_tokens=100,
            messages=[{"role": "user", "content": prompt}],
        )

        text = resp.content[0].text.strip()
        decision = "APPROVE" if text.upper().startswith("APPROVE") else "REJECT"
        return decision, text  # 🐾

    # -- Scoring ---------------------------------------------------------------

    def score_contact(self, contact: dict) -> tuple[int, list[str]]:
        """
        Score a contact 0-100+. Returns (score, breakdown).

        Expected contact keys:
            email, name, title, company,
            exchange_count, meeting_count, meeting_avg_attendees,
            last_interaction (ISO date str),
            in_email (bool), in_calendar (bool),
            has_role (bool), known_company (bool)
        """
        score = 50
        breakdown: list[str] = ["base: 50"]

        # Exchanges: +5 each, max +20
        exchanges = min(contact.get("exchange_count", 0), 4)
        ex_pts = exchanges * 5
        if ex_pts:
            score += ex_pts
            breakdown.append(f"exchanges({exchanges}): +{ex_pts}")

        # Meetings: +3 each, max +15
        meetings = min(contact.get("meeting_count", 0), 5)
        mt_pts = meetings * 3
        if mt_pts:
            score += mt_pts
            breakdown.append(f"meetings({meetings}): +{mt_pts}")

        # Preferred titles
        title = (contact.get("title") or "").lower()
        prefer = self.config.get("prefer_titles", [])
        if any(t.lower() in title for t in prefer):
            score += 15
            breakdown.append("preferred_title: +15")

        # Small meetings (≤3 attendees)
        avg_att = contact.get("meeting_avg_attendees", 99)
        if avg_att <= 3 and meetings > 0:
            score += 10
            breakdown.append("small_meetings: +10")

        # Recency
        last = contact.get("last_interaction")
        if last:
            try:
                dt = datetime.fromisoformat(last)
                days = (datetime.now() - dt).days
                if days <= 7:
                    score += 10
                    breakdown.append("recency(≤7d): +10")
                elif days <= 30:
                    score += 5
                    breakdown.append("recency(≤30d): +5")
            except (ValueError, TypeError):
                pass  # 🐾

        # Cross-source bonus
        if contact.get("in_email") and contact.get("in_calendar"):
            score += 25
            breakdown.append("cross_source(email+cal): +25")

        # Role & company
        if contact.get("has_role"):
            score += 10
            breakdown.append("recognizable_role: +10")
        if contact.get("known_company"):
            score += 5
            breakdown.append("known_company: +5")

        return score, breakdown

    # -- Full evaluation -------------------------------------------------------

    def evaluate_contact(self, contact: dict) -> dict:
        """
        Full pipeline: stage1 → stage2 → score.

        Returns dict with keys:
            email, decision, stage, reason, score, breakdown
        """
        email = contact.get("email", "").strip().lower()

        # Stage 1
        rejected, reason = self.stage1_filter(email)
        if rejected:
            self._rejected.add(email)
            return {
                "email": email,
                "decision": "REJECT",
                "stage": 1,
                "reason": reason,
                "score": 0,
                "breakdown": [],
            }

        # Stage 2
        decision, ai_reason = self.stage2_classify(contact)
        if decision == "REJECT":
            self._rejected.add(email)
            return {
                "email": email,
                "decision": "REJECT",
                "stage": 2,
                "reason": ai_reason,
                "score": 0,
                "breakdown": [],
            }

        # Scoring
        score, breakdown = self.score_contact(contact)

        # Check max_days_between
        max_days = self.config.get("max_days_between", 180)
        last = contact.get("last_interaction")
        if last:
            try:
                days = (datetime.now() - datetime.fromisoformat(last)).days
                if days > max_days:
                    return {
                        "email": email,
                        "decision": "STALE",
                        "stage": 3,
                        "reason": f"no interaction in {days}d (max {max_days}d)",
                        "score": score,
                        "breakdown": breakdown,
                    }
            except (ValueError, TypeError):
                pass

        return {
            "email": email,
            "decision": "APPROVE",
            "stage": 3,
            "reason": ai_reason,
            "score": score,
            "breakdown": breakdown,
        }  # 🐾

    # -- Batch -----------------------------------------------------------------

    def evaluate_batch(self, contacts: list[dict]) -> list[dict]:
        """Evaluate a list of contacts, return sorted by score descending."""
        results = [self.evaluate_contact(c) for c in contacts]
        results.sort(key=lambda r: r["score"], reverse=True)
        return results

    def reject_contact(self, email: str):
        """Manually reject a contact (persists on save)."""
        self._rejected.add(email.lower())

    def summary(self, results: list[dict]) -> str:
        """Print a human-readable summary of evaluation results."""
        approved = [r for r in results if r["decision"] == "APPROVE"]
        rejected = [r for r in results if r["decision"] == "REJECT"]
        stale = [r for r in results if r["decision"] == "STALE"]
        lines = [
            f"CRM Intel Summary {PAW}",
            f"  Approved: {len(approved)}",
            f"  Rejected: {len(rejected)}",
            f"  Stale:    {len(stale)}",
            "",
            "Top contacts:",
        ]
        for r in approved[:10]:
            lines.append(f"  {r['score']:3d}  {r['email']}  ({', '.join(r['breakdown'][:3])}...)")
        return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="CRM Intel Filter & Scorer")
    parser.add_argument("--config", default="learning.json", help="Path to learning.json")
    parser.add_argument("--input", help="JSON file with contact list")
    parser.add_argument("--email", help="Single email to quick-check stage 1")
    args = parser.parse_args()

    crm = CRMFilter(args.config)

    if args.email:
        rejected, reason = crm.stage1_filter(args.email)
        status = "REJECTED" if rejected else "PASSED"
        print(f"{status}: {args.email} ({reason})")
    elif args.input:
        with open(args.input) as f:
            contacts = json.load(f)
        results = crm.evaluate_batch(contacts)
        print(crm.summary(results))
        crm.save_config()
    else:
        # Demo 🐾
        demo = [
            {"email": "noreply@github.com", "name": "GitHub"},
            {"email": "jane@startup.com", "name": "Jane Smith",
             "title": "CEO", "exchange_count": 4, "meeting_count": 2,
             "meeting_avg_attendees": 2, "last_interaction": datetime.now().isoformat(),
             "in_email": True, "in_calendar": True, "has_role": True,
             "known_company": True, "has_replies": True,
             "subjects": ["Catch up", "Partnership idea"]},
        ]
        results = crm.evaluate_batch(demo)
        print(crm.summary(results))
```

### learning.json

```json
{
  "skip_domains": [
    "noreply.github.com",
    "notifications.google.com",
    "facebookmail.com",
    "linkedin.com",
    "amazonses.com",
    "sendgrid.net",
    "mailchimp.com",
    "constantcontact.com",
    "hubspot.com",
    "intercom.io",
    "zendesk.com",
    "stripe.com",
    "slack.com",
    "atlassian.net",
    "jira.com"
  ],
  "prefer_titles": [
    "CEO", "CTO", "CFO", "COO", "CMO",
    "Founder", "Co-Founder", "Cofounder",
    "VP", "Vice President",
    "Head of", "Director",
    "Engineer", "Developer",
    "Partner", "Principal",
    "Manager", "Lead"
  ],
  "skip_keywords": [
    "unsubscribe", "opt out", "no-reply",
    "automated message", "do not reply",
    "mailing list", "newsletter",
    "invoice", "receipt", "statement",
    "security alert", "verification code",
    "password reset", "confirm your"
  ],
  "min_exchanges": 2,
  "max_days_between": 180,
  "own_emails": [],
  "own_domains": [],
  "rejected_contacts": [],
  "_paw": "🐾"
}
```

