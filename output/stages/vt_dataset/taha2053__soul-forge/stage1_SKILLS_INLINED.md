---
name: soulforge
version: "1.0.0"
description: Evolves your SOUL.md automatically based on who you actually are — not who you thought you were when you wrote it. Watches your conversations, decisions, tone, and recurring patterns across sessions. Surfaces insights. Proposes edits. Your agent's soul grows with you. Triggers on: "update my soul", "what have I become", "forge my soul", "reflect on me", "what patterns do you notice", "evolve my soul", or automatically after every 10 sessions.
homepage: https://github.com/Taha2053/soulforge
metadata:
  clawdbot:
    emoji: "🔥"
    requires:
      env: []
    files:
      - "scripts/*"
---

# SoulForge — Your Soul, Evolving

> You wrote your SOUL.md once. But you've changed since then.

Every OpenClaw agent has a SOUL.md — a file that defines who it is. It gets read on every wake. It shapes every response. It's the closest thing to identity an AI agent has.

But there's a problem: **you wrote it once, and it never changed.**

SoulForge watches who you actually are across sessions — your real decisions, your recurring phrases, your values in action, your blindspots — and evolves your SOUL.md to match. Not who you aspired to be. Who you are.

---

## External Endpoints

| Endpoint | Purpose | Data Sent |
|---|---|---|
| None | Fully local analysis | Nothing leaves your machine |

SoulForge reads your local session history and SOUL.md only. All analysis is local. No telemetry. No external API calls.

---

## Security & Privacy

- **Zero external calls.** Everything happens on your local filesystem.
- **No credentials required.** No API keys, tokens, or env vars.
- **Read-mostly.** SoulForge reads session history and only writes to SOUL.md with your explicit approval.
- **You approve every change.** SoulForge never silently edits your soul. It proposes — you decide.
- **Your data stays yours.** Session history never leaves your machine.

> **Trust Statement:** SoulForge reads files you already have locally (SOUL.md, session logs) and proposes edits for your review. Nothing is transmitted anywhere. You have full control over every change.

---

## Model Invocation Note

SoulForge can be invoked manually at any time. It also runs a lightweight passive observation pass automatically every 10 sessions — surfacing patterns without changing anything unless you ask it to. You can disable auto-observation by adding `soulforge: observe: false` to your OpenClaw config.

---

## What SoulForge Does

### 1. 👁️ Observes (passive, automatic)
Every session, SoulForge quietly notes:
- Recurring phrases and vocabulary you actually use
- Topics you return to unprompted
- How you handle disagreement, uncertainty, pressure
- What you ask for vs. what you actually want
- Patterns in your decisions over time
- Emotional register: when you're focused, frustrated, curious, playful

Nothing is stored externally. Observations accumulate locally in `memory/observations.json`.

### 2. 🔍 Reflects (on demand or every 10 sessions)
When triggered, SoulForge surfaces what it's noticed:

```
"Over the last 3 weeks, I've noticed:
- You consistently push back on vague answers — you want precision
- You start most sessions with a task but end them with a question
- You say 'actually' before your real opinion, not your first one
- You've mentioned your project 14 times but never asked for help with it
- Your tone shifts at night — more reflective, less task-driven

Want me to propose updates to your SOUL.md based on this?"
```

### 3. ✏️ Proposes (with your approval)
SoulForge generates a diff — a clear, readable set of proposed changes to your SOUL.md. You see exactly what would change and why. You accept, reject, or edit each one.

```
PROPOSED CHANGE — Communication Style:

CURRENT:  "I prefer direct answers."
PROPOSED: "I prefer direct answers. I push back on vague responses — 
           ask me to commit to a position if I'm hedging."

REASON: You've explicitly asked for specificity 11 times in 3 weeks.

[Accept] [Reject] [Edit]
```

### 4. 🔥 Forges (applies approved changes)
Once you approve, SoulForge writes the changes to your SOUL.md, backs up the previous version to `backups/soul-YYYY-MM-DD.md`, and logs the change with a timestamp and reason.

Your agent wakes up tomorrow and reads a soul that actually fits.

---

## Trigger Phrases

```
"Update my soul"
"What patterns have you noticed in me?"
"Forge my soul"
"Reflect on who I've become"
"What have you observed about me?"
"Does my SOUL.md still fit?"
"Evolve my soul based on what you know"
"What would you change about my soul file?"
"Run soulforge"
"Soul check"
```

Or automatically, every 10 sessions (configurable).

---

## What SoulForge Tracks

| Signal | What It Captures |
|---|---|
| Vocabulary patterns | Words and phrases you actually use vs. never use |
| Topic gravity | Subjects you return to without being prompted |
| Decision style | How you handle tradeoffs, uncertainty, reversals |
| Tone fingerprint | Your register across contexts — work, personal, creative |
| Aspiration gaps | Things declared in SOUL.md that don't show up in behavior |
| Blindspots | What you consistently avoid, deflect, or underestimate |
| Time patterns | How your communication changes by time of day or session length |
| Engagement spikes | What makes you go deep vs. skim |

---

## The Aspiration Gap

The most powerful thing SoulForge does is detect the gap between **who you said you are** in your SOUL.md and **who you actually are** in your sessions.

Examples of aspiration gaps SoulForge catches:

> *"Your SOUL.md says you value brevity, but you've asked for more detail 23 times and never asked for a shorter answer."*

> *"Your SOUL.md says you prefer async communication, but you always respond within 2 minutes."*

> *"Your SOUL.md says you're decisive, but you've changed direction mid-task 8 times this month."*

These gaps aren't failures — they're data. SoulForge surfaces them without judgment and asks what you actually want your soul to say.

---

## Soul History

Every version of your SOUL.md is preserved in `backups/`. You can restore any previous version:

```
"Restore my soul from last week"
"Show me how my soul has changed over time"
"Undo the last soulforge update"
```

SoulForge also generates a **Soul Timeline** — a readable changelog of who you've become, one soul version at a time.

---

## Example: A Soul Evolution Over 30 Days

**Day 1 SOUL.md excerpt:**
```
I am decisive and prefer moving fast over perfecting.
I value brevity in responses.
I work best in the mornings.
```

**Day 30 SOUL.md excerpt (after SoulForge):**
```
I move fast on reversible decisions. I slow down on people and 
architecture — ask me to flag which kind a decision is before 
I commit.

I value brevity until a topic matters to me. If I start asking 
follow-up questions, go deeper — I'm engaged.

I work best in the mornings for execution. I think best at night — 
save complex open questions for evening sessions.
```

The second version is truer. Not better — truer. And a truer soul makes your agent more useful to you every single day.

---

## File Structure

```
soulforge/
├── SKILL.md                     ← You are here
├── README.md                    ← Install guide
├── scripts/
│   ├── observe.py               ← Passive session observer
│   ├── reflect.py               ← Pattern analysis + insight generator
│   └── forge.py                 ← Diff generator + SOUL.md writer
└── memory/
    ├── observations.json        ← Accumulated session signals
    ├── soul-baseline.md         ← Copy of SOUL.md at install time
    └── backups/                 ← All previous SOUL.md versions
```

---

## Philosophy

Your soul file should feel like a mirror, not a resume.

A resume is who you want others to think you are. A mirror shows who you actually are. SoulForge turns your SOUL.md from a resume into a mirror — and updates it every time you change.

The goal isn't a perfect soul file. The goal is an honest one.

## [Additional Markdown]

### README.md

# 🔥 soulforge

> Your agent has a soul. This skill makes it true.

![ClawHub](https://img.shields.io/badge/ClawHub-skill-blue)
![Version](https://img.shields.io/badge/version-1.0.0-green)
![No External Calls](https://img.shields.io/badge/external%20calls-none-brightgreen)
![Stdlib Only](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

You wrote your SOUL.md once. But you've changed since then.

SoulForge watches who you actually are across sessions — your real decisions, recurring phrases, values in action, blindspots — and evolves your SOUL.md to match. Not who you aspired to be. Who you are.

---

## Install

```bash
clawhub install soulforge
```

---

## How It Works

SoulForge has three modes:

**1. Observe** (passive, runs in background)
Quietly accumulates behavioral signals from your sessions — vocabulary, tone, decisiveness patterns, precision preferences, topic gravity.

**2. Reflect** (on demand or every 10 sessions)
Surfaces what it's noticed in plain language:
```
"You push back for more precision 2.3x per session"
"70% of your sessions are reflective, not execution-focused"  
"Your SOUL.md says decisive — but you hedge 60% of the time"
```

**3. Forge** (with your approval)
Proposes specific edits to your SOUL.md. You see exactly what would change and why. You approve each one. It backs up your previous soul before touching anything.

---

## The Aspiration Gap

The most powerful thing SoulForge does: it catches the gap between who your SOUL.md says you are and who your behavior shows you to be.

```
Your SOUL.md says: "I prefer brevity"
SoulForge notices: 60% of your sessions are deep and extended
SoulForge proposes: nuancing that claim to reflect when you actually go deep
```

These gaps aren't failures. They're the most honest thing your soul file can contain.

---

## Usage

### Via OpenClaw (natural language)
```
"Update my soul"
"What patterns have you noticed in me?"
"Run soulforge"
"Does my SOUL.md still fit?"
"Evolve my soul"
"Soul check"
```

### Via CLI (direct)

```bash
# Observe a session log
python3 skills/soulforge/scripts/observe.py --file ./session.txt

# Observe from stdin
cat session.txt | python3 skills/soulforge/scripts/observe.py --stdin

# Check observer status
python3 skills/soulforge/scripts/observe.py --status

# Generate reflection report
python3 skills/soulforge/scripts/reflect.py --soul ~/.openclaw/workspace/SOUL.md

# Propose and apply soul evolution (interactive)
python3 skills/soulforge/scripts/forge.py --soul ~/.openclaw/workspace/SOUL.md

# Dry run — see proposals without applying
python3 skills/soulforge/scripts/forge.py --soul ~/.openclaw/workspace/SOUL.md --dry-run

# Auto-accept high-confidence proposals
python3 skills/soulforge/scripts/forge.py --soul ~/.openclaw/workspace/SOUL.md --auto-accept
```

---

## What Gets Tracked

| Signal | What It Captures |
|---|---|
| Vocabulary | Words you actually use across sessions |
| Tone | Execution vs. reflective vs. urgent register |
| Decisiveness | Hedging vs. commitment language ratio |
| Precision | How often you push back for more specificity |
| Session depth | Brief/medium/deep engagement patterns |
| Topic gravity | Subjects you return to unprompted |
| Aspiration gaps | SOUL.md claims vs. actual behavior |

---

## Safety

- **You approve every change.** SoulForge never silently edits your SOUL.md.
- **Every version is backed up.** `memory/backups/soul-YYYY-MM-DD.md` before every change.
- **Zero external calls.** All analysis is local. Nothing leaves your machine.
- **Read-mostly.** The only file SoulForge writes to is your SOUL.md — and only with your approval.
- **Stdlib only.** No pip dependencies. Read `scripts/` before trusting it.

---

## File Structure

```
soulforge/
├── SKILL.md                  ← OpenClaw skill instructions
├── README.md                 ← This file
├── scripts/
│   ├── observe.py            ← Passive session signal collector
│   ├── reflect.py            ← Pattern analyzer + insight reporter
│   └── forge.py              ← Diff generator + SOUL.md writer
└── memory/
    ├── observations.json     ← Accumulated behavioral signals
    └── backups/              ← All previous SOUL.md versions
```

---

## Philosophy

Your soul file should feel like a mirror, not a resume.

A resume is who you want others to think you are. A mirror shows who you actually are. SoulForge turns your SOUL.md from a resume into a mirror — and updates it every time you change.

The goal isn't a perfect soul file. The goal is an honest one.

---

## License

MIT — use freely, modify, share, contribute.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "taha2053",
  "slug": "soul-forge",
  "displayName": "SoulForge",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771598459036,
    "commit": "https://github.com/openclaw/skills/commit/8f3e4a228361e677da2f1c2eb5a25e6205670a45"
  },
  "history": []
}
```

### forge.py

```python
#!/usr/bin/env python3
# SECURITY MANIFEST:
#   Environment variables accessed: none
#   External endpoints called: none
#   Local files read: memory/observations.json, SOUL.md (path provided by user)
#   Local files written: SOUL.md (only with explicit user approval), memory/backups/*

"""
SoulForge Forge — proposes and applies SOUL.md evolution.
Generates readable diffs. Requires explicit approval before writing.
Stdlib only. No external dependencies. No network calls.
"""

import sys
import os
import json
import shutil
import argparse
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

SKILL_DIR = Path(__file__).parent.parent
MEMORY_DIR = SKILL_DIR / "memory"
OBSERVATIONS_FILE = MEMORY_DIR / "observations.json"
BACKUPS_DIR = MEMORY_DIR / "backups"
BACKUPS_DIR.mkdir(parents=True, exist_ok=True)


def load_observations() -> dict:
    if not OBSERVATIONS_FILE.exists():
        print("No observations found. Run observe.py first.", file=sys.stderr)
        sys.exit(1)
    with open(OBSERVATIONS_FILE) as f:
        return json.load(f)


def load_soul(soul_path: str) -> str:
    p = Path(soul_path)
    if not p.exists():
        print(f"SOUL.md not found at: {soul_path}", file=sys.stderr)
        sys.exit(1)
    return p.read_text(errors="replace")


def backup_soul(soul_path: str):
    """Save a timestamped backup of SOUL.md before any changes."""
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%S")
    backup_path = BACKUPS_DIR / f"soul-{timestamp}.md"
    shutil.copy2(soul_path, backup_path)
    return str(backup_path)


def generate_proposals(obs: dict, soul_content: str) -> list:
    """
    Generate proposed SOUL.md additions based on observed patterns.
    Each proposal is a dict with: section, current, proposed, reason, confidence
    """
    proposals = []
    soul_lower = soul_content.lower()

    # ── Proposal 1: Precision/directness preference based on pushback
    sessions = obs.get("session_count", 0)
    pushback = obs.get("pushback_total", 0)
    if sessions > 0:
        pushback_rate = pushback / sessions
        if pushback_rate > 1.5:
            has_precision_note = any(phrase in soul_lower for phrase in [
                "specific", "precise", "detail", "exact", "thorough"
            ])
            if not has_precision_note:
                proposals.append({
                    "section": "Communication Preferences",
                    "current": "(no precision preference noted)",
                    "proposed": "I push back when answers are vague or approximate. "
                                "Default to specificity. If you're not sure, say so explicitly "
                                "rather than approximating.",
                    "reason": f"You've pushed back for more precision {pushback} times "
                              f"across {sessions} sessions ({pushback_rate:.1f}x per session).",
                    "confidence": "high"
                })

    # ── Proposal 2: Tone calibration based on dominant mode
    tone_history = obs.get("tone_history", [])
    if len(tone_history) >= 5:
        tone_counts = Counter(tone_history)
        dominant_tone, dominant_count = tone_counts.most_common(1)[0]
        dominant_ratio = dominant_count / len(tone_history)

        if dominant_tone == "reflective" and dominant_ratio > 0.5:
            if "reflect" not in soul_lower and "think" not in soul_lower[:300]:
                proposals.append({
                    "section": "Working Style",
                    "current": "(no reflective tendency noted)",
                    "proposed": "I think out loud and often arrive at what I actually "
                                "want through conversation, not before it. Give me space "
                                "to work through ideas rather than jumping to conclusions.",
                    "reason": f"{int(dominant_ratio*100)}% of sessions show a reflective, "
                              "exploratory tone rather than pure task execution.",
                    "confidence": "medium"
                })

        elif dominant_tone == "execution" and dominant_ratio > 0.6:
            if "efficient" not in soul_lower and "focused" not in soul_lower:
                proposals.append({
                    "section": "Working Style",
                    "current": "(no execution preference noted)",
                    "proposed": "I'm task-first. Lead with the action or answer, "
                                "then context if needed. Don't warm me up — "
                                "I come ready.",
                    "reason": f"{int(dominant_ratio*100)}% of sessions are execution-focused. "
                              "You come to get things done.",
                    "confidence": "high"
                })

    # ── Proposal 3: Session depth preference
    lengths = obs.get("session_lengths", [])
    if len(lengths) >= 5:
        depth_counts = Counter(lengths)
        deep_ratio = depth_counts.get("deep", 0) / len(lengths)
        brief_ratio = depth_counts.get("brief", 0) / len(lengths)

        if deep_ratio > 0.5 and "depth" not in soul_lower and "deep" not in soul_lower:
            proposals.append({
                "section": "Engagement Style",
                "current": "(no depth preference noted)",
                "proposed": "When I engage, I go deep. Don't truncate. "
                            "If a topic interests me, I want the full picture — "
                            "not the summary.",
                "reason": f"{int(deep_ratio*100)}% of sessions are deep/extended. "
                          "You consistently invest time when you show up.",
                "confidence": "medium"
            })
        elif brief_ratio > 0.6 and "brief" not in soul_lower and "quick" not in soul_lower:
            proposals.append({
                "section": "Engagement Style",
                "current": "(no brevity pattern noted)",
                "proposed": "I prefer focused, efficient interactions. "
                            "Respect my time — give me what I need and let me move.",
                "reason": f"{int(brief_ratio*100)}% of sessions are brief and focused.",
                "confidence": "medium"
            })

    # ── Proposal 4: Vocabulary signature
    vocab = obs.get("vocabulary", {})
    top_words = sorted(vocab.items(), key=lambda x: -x[1])[:5]
    if top_words and sessions >= 8:
        word_list = ", ".join(f'"{w}"' for w, _ in top_words)
        if "vocabulary" not in soul_lower and "language" not in soul_lower[:200]:
            proposals.append({
                "section": "Identity / Voice",
                "current": "(no vocabulary signature noted)",
                "proposed": f"My natural vocabulary includes words like {word_list}. "
                            "Mirror my language register — don't formalize or dumb down.",
                "reason": f"These words appear consistently across {sessions} sessions, "
                          "suggesting a genuine vocabulary fingerprint.",
                "confidence": "low"
            })

    # ── Proposal 5: Decisiveness calibration
    hedging = obs.get("hedging", {})
    total_signals = hedging.get("total_hedges", 0) + hedging.get("total_commits", 0)
    if total_signals > 20:
        hedge_ratio = hedging.get("total_hedges", 0) / total_signals

        decisive_claimed = any(w in soul_lower for w in ["decisive", "direct", "commit", "bold"])
        if decisive_claimed and hedge_ratio > 0.55:
            proposals.append({
                "section": "Decision Making",
                "current": "Decisive/direct (as declared in SOUL.md)",
                "proposed": "I'm decisive on reversible choices. I hedge on high-stakes "
                            "or irreversible ones — and that's intentional. "
                            "Read my hedging as a signal that stakes are high.",
                "reason": f"Your SOUL.md claims decisiveness but {int(hedge_ratio*100)}% "
                          "of your language signals are hedges. This nuance matters.",
                "confidence": "high"
            })

    return proposals


def display_proposals(proposals: list, soul_content: str) -> list:
    """Display proposals and collect user approvals interactively."""
    if not proposals:
        print("✨ No significant new patterns to add to your SOUL.md yet.")
        print("   Keep using your agent — deeper patterns take more sessions to emerge.")
        return []

    bar = "━" * 52
    print(bar)
    print("🔥 SOULFORGE — PROPOSED SOUL EVOLUTION")
    print(f"   {len(proposals)} proposed update(s) based on your behavioral patterns")
    print(bar)
    print()

    approved = []

    for i, proposal in enumerate(proposals, 1):
        confidence_emoji = {"high": "🟢", "medium": "🟡", "low": "🔴"}.get(
            proposal["confidence"], "⚪"
        )
        print(f"PROPOSAL {i} of {len(proposals)} — {proposal['section']}")
        print(f"Confidence: {confidence_emoji} {proposal['confidence'].upper()}")
        print()
        print(f"  CURRENT:  {proposal['current']}")
        print()
        print(f"  PROPOSED: {proposal['proposed']}")
        print()
        print(f"  REASON:   {proposal['reason']}")
        print()

        if sys.stdin.isatty():
            while True:
                choice = input("  [A]ccept / [R]eject / [S]kip all remaining? ").strip().lower()
                if choice in {"a", "accept"}:
                    approved.append(proposal)
                    print("  ✅ Accepted")
                    break
                elif choice in {"r", "reject"}:
                    print("  ❌ Rejected")
                    break
                elif choice in {"s", "skip"}:
                    print("  Skipping remaining proposals.")
                    return approved
                else:
                    print("  Please enter A, R, or S")
        else:
            # Non-interactive mode: print proposals only, don't apply
            print("  [Non-interactive mode — review proposals above]")

        print()

    return approved


def apply_proposals(proposals: list, soul_path: str) -> str:
    """Append approved proposals to SOUL.md with a SoulForge section."""
    if not proposals:
        return None

    soul_content = Path(soul_path).read_text(errors="replace")

    # Build new section
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    new_section = f"\n\n---\n## SoulForge Update — {timestamp}\n\n"
    new_section += "*The following was added by SoulForge based on observed behavioral patterns.*\n\n"

    for proposal in proposals:
        new_section += f"### {proposal['section']}\n"
        new_section += f"{proposal['proposed']}\n\n"
        new_section += f"> *Observed: {proposal['reason']}*\n\n"

    updated_content = soul_content.rstrip() + new_section

    with open(soul_path, "w") as f:
        f.write(updated_content)

    return updated_content


def main():
    parser = argparse.ArgumentParser(
        description="SoulForge Forge — propose and apply SOUL.md evolution"
    )
    parser.add_argument("--soul", required=True,
                        help="Path to your SOUL.md file")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show proposals without applying (no file writes)")
    parser.add_argument("--auto-accept", action="store_true",
                        help="Accept all high-confidence proposals automatically")

    args = parser.parse_args()

    obs = load_observations()

    if obs["session_count"] < 5:
        print(f"⏳ Only {obs['session_count']} sessions observed so far.")
        print("   SoulForge needs at least 5 sessions to generate meaningful proposals.")
        print("   Keep using your agent and run forge.py again later.")
        sys.exit(0)

    soul_content = load_soul(args.soul)
    proposals = generate_proposals(obs, soul_content)

    if args.dry_run:
        if not proposals:
            print("No proposals generated yet.")
            return
        print(f"DRY RUN — {len(proposals)} proposal(s) would be generated:\n")
        for i, p in enumerate(proposals, 1):
            print(f"{i}. [{p['confidence'].upper()}] {p['section']}")
            print(f"   {p['proposed'][:80]}...")
            print()
        return

    if args.auto_accept:
        approved = [p for p in proposals if p["confidence"] == "high"]
        if not approved:
            print("No high-confidence proposals to auto-accept.")
            return
        print(f"Auto-accepting {len(approved)} high-confidence proposal(s)...")
    else:
        approved = display_proposals(proposals, soul_content)

    if approved:
        # Backup first
        backup_path = backup_soul(args.soul)
        print(f"✅ Backed up previous SOUL.md to: {backup_path}")

        # Apply changes
        apply_proposals(approved, args.soul)
        print(f"🔥 {len(approved)} update(s) applied to your SOUL.md")
        print(f"   Your agent will read the evolved soul on next wake.")
    else:
        print("No changes applied.")


if __name__ == "__main__":
    main()
```

### observe.py

```python
#!/usr/bin/env python3
# SECURITY MANIFEST:
#   Environment variables accessed: none
#   External endpoints called: none
#   Local files read: session history files (local only), memory/observations.json
#   Local files written: memory/observations.json

"""
SoulForge Observer — passive session signal collector.
Reads session logs and accumulates behavioral signals into observations.json.
Stdlib only. No external dependencies. No network calls.
"""

import sys
import os
import re
import json
import argparse
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter, defaultdict

SKILL_DIR = Path(__file__).parent.parent
MEMORY_DIR = SKILL_DIR / "memory"
OBSERVATIONS_FILE = MEMORY_DIR / "observations.json"
MEMORY_DIR.mkdir(exist_ok=True)


# ─────────────────────────────────────────────
# SIGNAL EXTRACTORS
# ─────────────────────────────────────────────

def extract_vocabulary(text: str) -> dict:
    """Extract distinctive vocabulary patterns."""
    words = re.findall(r"\b[a-z]{4,}\b", text.lower())
    freq = Counter(words)
    # Filter out extremely common words
    stopwords = {
        "that","this","with","have","from","they","will","been","were",
        "said","what","when","your","about","would","there","their",
        "which","some","time","very","just","also","than","then","into",
        "more","other","could","these","those","like","only","over",
        "know","well","make","take","want","need","think","actually",
        "really","maybe","something","anything","everything","nothing"
    }
    return {w: c for w, c in freq.most_common(50) if w not in stopwords}


def extract_hedging_patterns(text: str) -> list:
    """Detect when user hedges vs. commits."""
    hedges = []
    hedge_patterns = [
        r"\bmaybe\b", r"\bperhaps\b", r"\bkind of\b", r"\bsort of\b",
        r"\bi think\b", r"\bi guess\b", r"\bnot sure\b", r"\bprobably\b",
        r"\bmight\b", r"\bcould be\b"
    ]
    commits = []
    commit_patterns = [
        r"\bdefinitely\b", r"\babsolutely\b", r"\bfor sure\b",
        r"\bclearly\b", r"\bobviously\b", r"\bactually\b", r"\bexactly\b"
    ]
    for p in hedge_patterns:
        hedges.extend(re.findall(p, text.lower()))
    for p in commit_patterns:
        commits.extend(re.findall(p, text.lower()))
    return {"hedges": len(hedges), "commits": len(commits)}


def extract_topic_signals(text: str) -> list:
    """Extract topics the user raises unprompted."""
    # Look for self-initiated topic introductions
    topic_patterns = [
        r"(?:i've been thinking about|i keep coming back to|this is about|"
        r"what i really want|the thing is|honestly|actually)",
    ]
    signals = []
    for p in topic_patterns:
        matches = re.findall(p + r"(.{0,60})", text.lower())
        signals.extend(matches)
    return signals[:10]  # Cap at 10 per session


def extract_pushback_signals(text: str) -> int:
    """Count times user pushed back or asked for more precision."""
    pushback_patterns = [
        r"\bmore specific\b", r"\bmore detail\b", r"\bmore precise\b",
        r"\bthat's not what\b", r"\bnot quite\b", r"\bactually no\b",
        r"\bthat's wrong\b", r"\bwait\b", r"\bhold on\b", r"\bno,\b",
        r"\bincorrect\b", r"\bthat's not right\b", r"\bwhat i meant\b"
    ]
    count = 0
    for p in pushback_patterns:
        count += len(re.findall(p, text.lower()))
    return count


def estimate_tone(text: str) -> str:
    """Estimate emotional register of session."""
    task_words = len(re.findall(
        r"\b(do|make|create|build|fix|write|run|check|get|find|update|add|remove)\b",
        text.lower()
    ))
    reflective_words = len(re.findall(
        r"\b(feel|think|wonder|realize|notice|believe|sense|understand|learn|grow)\b",
        text.lower()
    ))
    urgent_words = len(re.findall(
        r"\b(urgent|asap|now|immediately|quickly|fast|hurry|deadline|critical)\b",
        text.lower()
    ))

    if urgent_words > 2:
        return "urgent"
    elif task_words > reflective_words * 2:
        return "execution"
    elif reflective_words > task_words:
        return "reflective"
    else:
        return "balanced"


def estimate_session_length_signal(text: str) -> str:
    words = len(text.split())
    if words < 100:
        return "brief"
    elif words < 500:
        return "medium"
    else:
        return "deep"


# ─────────────────────────────────────────────
# OBSERVATION ACCUMULATOR
# ─────────────────────────────────────────────

def load_observations() -> dict:
    if OBSERVATIONS_FILE.exists():
        try:
            with open(OBSERVATIONS_FILE) as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "session_count": 0,
        "vocabulary": {},
        "hedging": {"total_hedges": 0, "total_commits": 0},
        "tone_history": [],
        "pushback_total": 0,
        "topic_signals": [],
        "session_lengths": [],
        "last_observed": None,
        "aspiration_checks": []
    }


def save_observations(obs: dict):
    with open(OBSERVATIONS_FILE, "w") as f:
        json.dump(obs, f, indent=2)


def observe_session(session_text: str, session_id: str = None):
    """Process a single session and accumulate signals."""
    obs = load_observations()

    # Extract signals
    vocab = extract_vocabulary(session_text)
    hedging = extract_hedging_patterns(session_text)
    topics = extract_topic_signals(session_text)
    pushback = extract_pushback_signals(session_text)
    tone = estimate_tone(session_text)
    length = estimate_session_length_signal(session_text)

    # Accumulate vocabulary (merge counts)
    for word, count in vocab.items():
        obs["vocabulary"][word] = obs["vocabulary"].get(word, 0) + count

    # Accumulate hedging
    obs["hedging"]["total_hedges"] += hedging["hedges"]
    obs["hedging"]["total_commits"] += hedging["commits"]

    # Accumulate tone history (keep last 30)
    obs["tone_history"].append(tone)
    obs["tone_history"] = obs["tone_history"][-30:]

    # Accumulate pushback
    obs["pushback_total"] += pushback

    # Accumulate topic signals (keep last 50)
    obs["topic_signals"].extend(topics)
    obs["topic_signals"] = obs["topic_signals"][-50:]

    # Accumulate session lengths
    obs["session_lengths"].append(length)
    obs["session_lengths"] = obs["session_lengths"][-30:]

    # Increment session count
    obs["session_count"] += 1
    obs["last_observed"] = datetime.now(timezone.utc).isoformat()

    save_observations(obs)
    print(f"✓ Session observed. Total sessions tracked: {obs['session_count']}")
    return obs


def observe_from_file(path: str):
    """Observe a session from a file path."""
    p = Path(path)
    if not p.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        sys.exit(1)
    text = p.read_text(errors="replace")
    session_id = p.stem
    return observe_session(text, session_id)


def observe_from_stdin():
    """Observe a session piped via stdin."""
    text = sys.stdin.read()
    return observe_session(text, "stdin")


def check_aspiration_gap(soul_path: str) -> list:
    """
    Compare SOUL.md claims against observed behavior.
    Returns list of potential gaps.
    """
    soul_file = Path(soul_path)
    if not soul_file.exists():
        return []

    soul_content = soul_file.read_text(errors="replace").lower()
    obs = load_observations()

    gaps = []

    # Brevity claim vs. deep session behavior
    if "brief" in soul_content or "concise" in soul_content or "short" in soul_content:
        deep_sessions = obs["session_lengths"].count("deep")
        total = len(obs["session_lengths"])
        if total > 5 and deep_sessions / total > 0.5:
            gaps.append({
                "claim": "Values brevity or concise responses",
                "observation": f"{deep_sessions}/{total} recent sessions were deep/long",
                "insight": "You may actually prefer depth when topics engage you"
            })

    # Decisiveness claim vs. hedging behavior
    if "decisive" in soul_content or "direct" in soul_content:
        total_signals = obs["hedging"]["total_hedges"] + obs["hedging"]["total_commits"]
        if total_signals > 20:
            hedge_ratio = obs["hedging"]["total_hedges"] / total_signals
            if hedge_ratio > 0.6:
                gaps.append({
                    "claim": "Values decisiveness or directness",
                    "observation": f"Hedging language used {int(hedge_ratio*100)}% of the time",
                    "insight": "Consider whether hedging is context-dependent, not universal"
                })

    return gaps


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="SoulForge Observer — accumulate behavioral signals from sessions"
    )
    parser.add_argument("--file", help="Path to session log file to observe")
    parser.add_argument("--stdin", action="store_true", help="Read session from stdin")
    parser.add_argument("--status", action="store_true", help="Show current observation summary")
    parser.add_argument("--gaps", help="Check aspiration gaps against SOUL.md at this path")

    args = parser.parse_args()

    if args.status:
        obs = load_observations()
        print(f"📊 SoulForge Observer Status")
        print(f"Sessions tracked: {obs['session_count']}")
        print(f"Last observed: {obs.get('last_observed', 'never')}")
        top_words = sorted(obs["vocabulary"].items(), key=lambda x: -x[1])[:10]
        if top_words:
            print(f"Top vocabulary: {', '.join(w for w,_ in top_words)}")
        if obs["tone_history"]:
            tone_counts = Counter(obs["tone_history"])
            print(f"Tone distribution: {dict(tone_counts)}")
        print(f"Pushback signals: {obs['pushback_total']}")
        return

    if args.gaps:
        gaps = check_aspiration_gap(args.gaps)
        if gaps:
            print("🔍 Aspiration Gaps Detected:")
            for g in gaps:
                print(f"\n  Claim: {g['claim']}")
                print(f"  Observed: {g['observation']}")
                print(f"  Insight: {g['insight']}")
        else:
            print("✅ No significant aspiration gaps detected yet.")
        return

    if args.file:
        observe_from_file(args.file)
    elif args.stdin:
        observe_from_stdin()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### reflect.py

```python
#!/usr/bin/env python3
# SECURITY MANIFEST:
#   Environment variables accessed: none
#   External endpoints called: none
#   Local files read: memory/observations.json, SOUL.md (path provided by user)
#   Local files written: none

"""
SoulForge Reflector — surfaces patterns and insights from accumulated observations.
Generates human-readable reflection report.
Stdlib only. No external dependencies. No network calls.
"""

import sys
import os
import json
import argparse
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

SKILL_DIR = Path(__file__).parent.parent
MEMORY_DIR = SKILL_DIR / "memory"
OBSERVATIONS_FILE = MEMORY_DIR / "observations.json"


def load_observations() -> dict:
    if not OBSERVATIONS_FILE.exists():
        print("No observations yet. Run observe.py on some sessions first.", file=sys.stderr)
        sys.exit(0)
    with open(OBSERVATIONS_FILE) as f:
        return json.load(f)


def generate_reflection(soul_path: str = None) -> str:
    obs = load_observations()
    lines = []
    bar = "━" * 52

    lines.append(bar)
    lines.append("🔥 SOULFORGE REFLECTION")
    lines.append(f"Based on {obs['session_count']} sessions observed")
    lines.append(bar)
    lines.append("")

    # ── Vocabulary fingerprint
    top_words = sorted(obs.get("vocabulary", {}).items(), key=lambda x: -x[1])[:15]
    if top_words:
        lines.append("📝 YOUR VOCABULARY FINGERPRINT")
        lines.append("Words you actually use (vs. generic assistant vocab):")
        lines.append("  " + ", ".join(f"{w} ({c}x)" for w, c in top_words[:8]))
        lines.append("")

    # ── Tone patterns
    tone_history = obs.get("tone_history", [])
    if len(tone_history) >= 3:
        tone_counts = Counter(tone_history)
        dominant = tone_counts.most_common(1)[0]
        lines.append("🎭 TONE PATTERN")
        lines.append(f"  Dominant mode: {dominant[0]} ({dominant[1]}/{len(tone_history)} sessions)")
        if "urgent" in tone_counts and tone_counts["urgent"] > 2:
            lines.append("  ⚠️  Multiple urgent sessions — you may be under consistent pressure")
        if tone_counts.get("reflective", 0) > tone_counts.get("execution", 0):
            lines.append("  You tend toward reflection over pure task execution")
        else:
            lines.append("  You tend toward execution — you like getting things done")
        lines.append("")

    # ── Session depth
    lengths = obs.get("session_lengths", [])
    if lengths:
        depth_counts = Counter(lengths)
        lines.append("⏱️  SESSION DEPTH")
        lines.append(f"  Brief: {depth_counts.get('brief', 0)} | "
                     f"Medium: {depth_counts.get('medium', 0)} | "
                     f"Deep: {depth_counts.get('deep', 0)}")
        if depth_counts.get("deep", 0) > depth_counts.get("brief", 0):
            lines.append("  You tend to go deep. You engage fully when something matters.")
        else:
            lines.append("  You tend toward focused, efficient sessions.")
        lines.append("")

    # ── Decisiveness signal
    hedging = obs.get("hedging", {})
    total_signals = hedging.get("total_hedges", 0) + hedging.get("total_commits", 0)
    if total_signals > 10:
        hedge_ratio = hedging.get("total_hedges", 0) / total_signals
        lines.append("🎯 DECISIVENESS SIGNAL")
        if hedge_ratio < 0.35:
            lines.append(f"  You communicate with strong commitment ({int((1-hedge_ratio)*100)}% direct language)")
            lines.append("  You commit to positions. You don't leave many escape hatches.")
        elif hedge_ratio > 0.6:
            lines.append(f"  You use hedging language frequently ({int(hedge_ratio*100)}% of signals)")
            lines.append("  This could be intellectual humility — or avoidance of commitment.")
        else:
            lines.append(f"  You balance hedging and commitment roughly equally")
            lines.append("  Context-dependent — you commit when confident, hedge when uncertain.")
        lines.append("")

    # ── Pushback signal
    pushback = obs.get("pushback_total", 0)
    if obs["session_count"] > 0:
        pushback_per_session = pushback / obs["session_count"]
        lines.append("↩️  PRECISION SIGNAL")
        if pushback_per_session > 2:
            lines.append(f"  High pushback frequency ({pushback} total, {pushback_per_session:.1f}/session)")
            lines.append("  You push back when answers aren't precise enough.")
            lines.append("  Your agent should default to specificity, not approximation.")
        elif pushback_per_session > 0.5:
            lines.append(f"  Moderate pushback ({pushback} total)")
            lines.append("  You course-correct when needed, but not obsessively.")
        else:
            lines.append(f"  Low pushback ({pushback} total)")
            lines.append("  You tend to work with what you get, or you're getting good answers.")
        lines.append("")

    # ── Aspiration gap check
    if soul_path:
        soul_file = Path(soul_path)
        if soul_file.exists():
            from observe import check_aspiration_gap  # nocheck
            gaps = check_aspiration_gap(soul_path)
            if gaps:
                lines.append("🪞 ASPIRATION GAPS")
                lines.append("  Things your SOUL.md says vs. what your behavior shows:")
                for g in gaps:
                    lines.append(f"")
                    lines.append(f"  Claim:    \"{g['claim']}\"")
                    lines.append(f"  Reality:  {g['observation']}")
                    lines.append(f"  Insight:  {g['insight']}")
                lines.append("")

    # ── Soul evolution prompt
    lines.append(bar)
    if obs["session_count"] >= 5:
        lines.append("✨ Ready to evolve your soul.")
        lines.append("Run: python3 scripts/forge.py --soul ~/.openclaw/workspace/SOUL.md")
        lines.append("     to generate proposed SOUL.md edits based on these patterns.")
    else:
        sessions_needed = 5 - obs["session_count"]
        lines.append(f"⏳ {sessions_needed} more session(s) needed before SoulForge can propose edits.")
        lines.append("   Keep using your agent — patterns take time to emerge.")
    lines.append(bar)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="SoulForge Reflector — surface patterns from your observed sessions"
    )
    parser.add_argument("--soul", help="Path to SOUL.md to check for aspiration gaps")
    parser.add_argument("--json", action="store_true", help="Output raw observations as JSON")

    args = parser.parse_args()

    if args.json:
        obs = load_observations()
        print(json.dumps(obs, indent=2))
        return

    report = generate_reflection(soul_path=args.soul)
    print(report)


if __name__ == "__main__":
    main()
```

