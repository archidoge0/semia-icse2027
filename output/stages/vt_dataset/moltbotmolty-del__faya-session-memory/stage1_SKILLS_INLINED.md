---
name: session-memory
description: >
  Persistent session memory system that prevents knowledge loss after context compaction.
  Converts session transcripts to searchable Markdown, builds an auto-updating glossary
  index (people, projects, decisions, timeline), and sets up cron jobs for continuous
  indexing. Use when: (1) the agent forgets details after compaction, (2) you want to
  recall who was discussed or what was decided in past sessions, (3) setting up long-term
  memory for a new OpenClaw agent, (4) the user asks about memory loss, session recall,
  or knowledge persistence across sessions.
---

# Session Memory

Solve the #1 problem with long-running AI agents: **knowledge loss after context compaction.**

## The Problem

When sessions compact (summarize old messages to free context), specific details are lost:
names, decisions, file paths, reasoning. The agent retains a summary but loses the ability
to recall "What exactly did Annika say?" or "When did we decide to use v6 format?"

## The Solution: Three-Layer Memory Architecture

```
Layer 1: MEMORY.md          — Curated long-term memory (human-edited)
Layer 2: SESSION-GLOSSAR.md — Auto-generated structured index (people/projects/decisions/timeline)
Layer 3: memory/sessions/   — Full session transcripts as searchable Markdown
```

All three layers live under `memory/` and are automatically vectorized by OpenClaw's
memory search, creating a navigational hierarchy: glossary finds the right session,
session provides the details.

## Setup (run once)

### Step 1: Convert existing sessions to Markdown

```bash
python3 scripts/session-to-memory.py
```

This scans all JSONL session logs in `~/.openclaw/agents/*/sessions/` and converts
them to `memory/sessions/session-YYYY-MM-DD-HHMM-*.md`. Truncates long assistant
responses to 2KB, skips system messages, tracks state to avoid re-processing.

Options:
- `--new` — Only convert sessions not yet processed (for incremental runs)
- `--agent main` — Specify agent ID (default: main)

### Step 2: Build the glossary

```bash
python3 scripts/build-glossary.py
```

Scans all session transcripts and builds `memory/SESSION-GLOSSAR.md` with:
- **People** — Who was mentioned, in how many sessions, date ranges
- **Projects** — Which projects discussed, with relevant topic tags
- **Topics** — Categorized themes (Email Drafts, Website Build, Security, etc.)
- **Timeline** — Per-day summary (session count, people, topics)
- **Decisions** — Extracted decision-like statements with dates

Options:
- `--incremental` — Only process new sessions (uses cached scan state)

### Step 3: Set up cron jobs for auto-updates

Create two cron jobs (use a cheap model like Gemini Flash):

**Job 1: Session sync + glossary rebuild (every 4-6 hours)**
```
Task: Run `python3 scripts/session-to-memory.py --new` then
      `python3 scripts/build-glossary.py --incremental`.
      Report how many new sessions were converted and indexed.
```

**Optional Job 2: Pre-compaction memory flush check**
Already built into AGENTS.md by default — just ensure the agent writes to
`memory/YYYY-MM-DD.md` before each compaction.

## Customizing Entity Detection

Edit `scripts/build-glossary.py` to add your own known people and projects:

```python
KNOWN_PEOPLE = {
    "alice": "Alice Smith — Project Manager",
    "bob": "Bob Jones — CTO",
}

KNOWN_PROJECTS = {
    "website-redesign": "Website Redesign — Q1 Initiative",
    "api-migration": "API Migration — v2 to v3",
}
```

The glossary also detects topics via regex patterns. Add new patterns in the
`topic_patterns` dict for your domain.

## How It Works With memory_search

Once set up, `memory_search("Alice project decision")` will find:
1. The glossary entry for Alice (which sessions she appears in)
2. The actual session transcript where the decision was discussed
3. Any MEMORY.md entry about Alice

This gives the agent a **navigation layer** (glossary) plus **detail access**
(transcripts) — much better than either alone.

## File Structure After Setup

```
memory/
├── MEMORY.md                    — Curated (you maintain this)
├── SESSION-GLOSSAR.md           — Auto-generated index
├── YYYY-MM-DD.md                — Daily notes
├── .glossary-state.json         — Glossary builder state
├── .glossary-scans.json         — Cached scan results
└── sessions/
    ├── .state.json              — Converter state
    ├── session-2026-01-15-0830-abc123.md
    ├── session-2026-01-15-1200-def456.md
    └── ...
```

## Cron Memory Optimizer

Cron jobs run in isolated sessions with zero memory context. The optimizer analyzes your cron jobs and suggests memory-enhanced versions:

```bash
python3 scripts/cron-optimizer.py
```

This scans `~/.openclaw/cron/jobs.json`, identifies jobs that would benefit from memory context, and generates `memory/cron-optimization-report.md` with before/after prompts and implementation guidance.

**Example optimization:**
```
Original: "Run daily research scout..."
Enhanced: "Before starting: Use memory_search to find recent context about research activities. Check memory/SESSION-GLOSSAR.md for relevant people, projects, and recent decisions. Then proceed with the original task using this context.

Run daily research scout..."
```

The script is conservative (suggests only, never auto-modifies) and skips monitoring jobs that don't need context.

## Tips

- Run the full rebuild (`python3 scripts/build-glossary.py` without `--incremental`)
  occasionally to pick up improvements to entity detection
- The glossary is most useful when KNOWN_PEOPLE and KNOWN_PROJECTS are populated —
  spend 5 minutes adding your key contacts and projects
- For agents that run 24/7, the cron job keeps everything current automatically
- Session transcripts can get large (our 297 sessions = 24MB) — this is fine,
  OpenClaw's vector search handles it efficiently
- Use the cron optimizer after setting up memory to enhance existing automation

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moltbotmolty-del",
  "slug": "faya-session-memory",
  "displayName": "Faya Session Memory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771871209336,
    "commit": "https://github.com/openclaw/skills/commit/287f4af616ed1bd8ac3dc3edd2c8076f84a86f0b"
  },
  "history": []
}
```

### scripts/build-glossary.py

```python
#!/usr/bin/env python3
"""
Session Glossary Builder
Scans session transcripts and builds a structured glossary index.
Designed to run periodically (cron) to keep the glossary up-to-date.

Output: memory/SESSION-GLOSSAR.md — a structured index of all sessions,
tagged by people, projects, decisions, tools, and key events.

Usage:
  python3 scripts/build-glossary.py                    # Full rebuild
  python3 scripts/build-glossary.py --incremental      # Only new sessions
"""

import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from collections import defaultdict

WORKSPACE = Path(os.environ.get("WORKSPACE", Path.home() / ".openclaw" / "workspace"))
SESSIONS_DIR = WORKSPACE / "memory" / "sessions"
GLOSSARY_PATH = WORKSPACE / "memory" / "SESSION-GLOSSAR.md"
STATE_PATH = WORKSPACE / "memory" / ".glossary-state.json"

# Known entities to track (bootstrap - will grow over time)
KNOWN_PEOPLE = {
    "annika": "Annika Reiß (@annika.jobwellbeing) — Job & Karriere Coach",
    "ilonka": "Ilonka Kokila Petal (@ilonka_kokila) — Holistic Psychologist",
    "wolf": "Wolf — Sítio do Castelo, Carrapateira",
    "igor": "Igor Pogany — CEO AI Advantage",
    "steffi": "Steffi — Dirks Partnerin, Byron Katie Coach",
    "stephanie": "Stephanie — PM bei AIA",
    "ariadne": "Ariadne — Visuals bei AIA",
    "daniel": "Daniel — Research bei AIA",
    "soraya": "Soraya — Dirks Tochter (~5 Jahre)",
    "tony": "Tony Robbins — AIA Partner",
    "hofreiter": "Hofreiter — Erlebnisfelder, CloneForce-Pitch",
    "thomas": "Thomas Hofreiter — Betreiber Hofreiter Erlebnisfelder",
}

KNOWN_PROJECTS = {
    "content.studio": "Content Studio — Cold Outreach Pipeline",
    "content-studio": "Content Studio — Cold Outreach Pipeline",
    "ilonka.website": "Ilonka Website — Case Study Showcase",
    "ilonka-website": "Ilonka Website — Case Study Showcase",
    "cloneforce": "CloneForce — AI Employee Business",
    "fairchain": "FairChain — Fair-Price Corridor App",
    "skillbook": "SkillBooks — Books for AI Agents",
    "workshop.factory": "Workshop Factory — AIA Curriculum Pipeline",
    "workshop-factory": "Workshop Factory — AIA Curriculum Pipeline",
    "mastery": "AIA Mastery — 12-Month Curriculum",
    "openclaw.starter": "OpenClaw Starter Kit — FaaS Setup",
    "faya.as.a.service": "FaaS — Faya as a Service",
    "faas": "FaaS — Faya as a Service",
}

DECISION_MARKERS = [
    "entscheidung", "decision", "decided", "entschieden",
    "ab jetzt", "from now on", "neue regel", "new rule",
    "standard", "default", "immer", "always", "nie mehr", "never again",
    "lesson", "lektion", "fehler", "mistake", "fix:",
]

def load_state():
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text())
    return {"processed": [], "last_run": None}

def save_state(state):
    STATE_PATH.write_text(json.dumps(state, indent=2))

def extract_date_from_filename(filename):
    """Extract date from session-YYYY-MM-DD-HHMM-*.md"""
    m = re.match(r"session-(\d{4}-\d{2}-\d{2})-(\d{4})", filename)
    if m:
        return m.group(1), m.group(2)
    return None, None

def scan_session(filepath):
    """Scan a session transcript for entities, topics, and key moments."""
    text = filepath.read_text(errors="replace")
    text_lower = text.lower()
    filename = filepath.name
    date, time = extract_date_from_filename(filename)
    
    result = {
        "file": filename,
        "date": date,
        "time": time,
        "size_kb": round(filepath.stat().st_size / 1024, 1),
        "people": [],
        "projects": [],
        "decisions": [],
        "topics": [],
        "summary_hints": [],
    }
    
    # Find people mentions
    for key, desc in KNOWN_PEOPLE.items():
        # Case-insensitive search, but require word boundary-ish matching
        if re.search(rf'\b{re.escape(key)}\b', text_lower):
            result["people"].append(key)
    
    # Find project mentions
    for key, desc in KNOWN_PROJECTS.items():
        pattern = key.replace(".", r"[\.\-_ ]?")
        if re.search(pattern, text_lower):
            result["projects"].append(key)
    
    # Find potential decisions (lines containing decision markers in context)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        line_lower = line.lower()
        for marker in DECISION_MARKERS:
            if marker in line_lower and len(line.strip()) > 30 and len(line.strip()) < 300:
                snippet = line.strip()
                # Skip code, JSON, URLs, table rows, headers with just keywords
                if any(skip in snippet for skip in ['{', '}', 'http', '|', '```', 'MUST read', 'pending']):
                    continue
                if snippet.startswith(("**toolResult", "**Faya:**", "> -")):
                    continue
                if snippet.startswith("**") or snippet.startswith("- "):
                    snippet = snippet.lstrip("*- ").strip()
                if len(snippet) < 20:
                    continue
                if len(snippet) > 150:
                    snippet = snippet[:147] + "..."
                result["decisions"].append(snippet)
                break
    
    # Deduplicate decisions (keep unique-ish ones)
    seen = set()
    unique_decisions = []
    for d in result["decisions"]:
        key = d[:50].lower()
        if key not in seen:
            seen.add(key)
            unique_decisions.append(d)
    result["decisions"] = unique_decisions[:10]  # Cap at 10 per session
    
    # Detect major topics — require stronger signal (multiple mentions or specific context)
    topic_patterns = {
        "Instagram Analyse": r"(instagram.*(analy|scrape|profil)|@\w+.*follower|engagement.rate)",
        "Email Drafts": r"(_v[2-6]\.txt|email.*draft|outreach.*mail|agentmail.*send)",
        "Website Build": r"(vercel.*deploy|next\.?js.*build|ilonka.*vercel|lovable.*app)",
        "Cron Jobs": r"(cron.*(job|erstell|delet|disabl|enabl)|schedule.*every)",
        "Security": r"(security.*harden|prompt.*inject|credentials.*redact|gitignore)",
        "Curriculum": r"(month\s*[1-9]|amplifier|mastery.*curriculum|workshop.*build|PROPOSAL)",
        "Chatbot": r"(chatbot.*widget|chat.*panel|gpt.?4.?1.?nano|chatbot.*fix)",
        "CloneForce": r"(cloneforce|ai.employee|mac.?mini.*setup|mitarbeiter.*config)",
        "Research": r"(research.*engine|program.*discovery|competitor.*analy|reverse.*engineer)",
        "Memory/Sessions": r"(session.*transcript|vektoris|memory.*search|glossar|compact.*memory)",
        "Booking/Cal": r"(cal\.com|booking.*section|stripe.*integr|termin.*buch)",
        "Lead Capture": r"(lead.*captur|kontakt.*form.*submit|agentmail.*notification)",
    }
    for topic, pattern in topic_patterns.items():
        if re.search(pattern, text_lower):
            result["topics"].append(topic)
    
    return result

def build_glossary(sessions_data):
    """Build the glossary markdown from scanned session data."""
    
    # Organize by different dimensions
    people_sessions = defaultdict(list)
    project_sessions = defaultdict(list)
    topic_sessions = defaultdict(list)
    date_sessions = defaultdict(list)
    all_decisions = []
    
    for s in sessions_data:
        date = s["date"] or "unknown"
        date_sessions[date].append(s)
        
        for p in s["people"]:
            people_sessions[p].append(s)
        for p in s["projects"]:
            project_sessions[p].append(s)
        for t in s["topics"]:
            topic_sessions[t].append(s)
        for d in s["decisions"]:
            all_decisions.append({"date": date, "text": d, "file": s["file"]})
    
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    
    lines = [
        f"# SESSION-GLOSSAR",
        f"",
        f"Automatisch generiert: {now}",
        f"Sessions indexiert: {len(sessions_data)}",
        f"",
        f"Dieses Glossar ist ein strukturierter Index über alle Session-Transcripts.",
        f"Nutze es als Einstiegspunkt: finde hier WER, WAS, WANN — dann lies die Session für Details.",
        f"",
    ]
    
    # === PEOPLE ===
    lines.append("## 👤 Personen\n")
    for key in sorted(people_sessions.keys(), key=lambda k: len(people_sessions[k]), reverse=True):
        desc = KNOWN_PEOPLE.get(key, key)
        sessions = people_sessions[key]
        dates = sorted(set(s["date"] for s in sessions if s["date"]))
        date_range = f"{dates[0]} bis {dates[-1]}" if len(dates) > 1 else (dates[0] if dates else "?")
        files = [s["file"] for s in sessions[:5]]
        lines.append(f"### {desc}")
        lines.append(f"- **Erwähnt in:** {len(sessions)} Sessions ({date_range})")
        lines.append(f"- **Sessions:** {', '.join(files[:5])}" + (" ..." if len(sessions) > 5 else ""))
        if key == "annika":
            lines.append(f"- **Detail-Log:** memory/annika-log.md")
        lines.append("")
    
    # === PROJECTS ===
    lines.append("## 📁 Projekte\n")
    seen_projects = set()
    for key in sorted(project_sessions.keys(), key=lambda k: len(project_sessions[k]), reverse=True):
        desc = KNOWN_PROJECTS.get(key, key)
        # Dedupe aliases
        if desc in seen_projects:
            continue
        seen_projects.add(desc)
        sessions = project_sessions[key]
        dates = sorted(set(s["date"] for s in sessions if s["date"]))
        date_range = f"{dates[0]} bis {dates[-1]}" if len(dates) > 1 else (dates[0] if dates else "?")
        lines.append(f"### {desc}")
        lines.append(f"- **Erwähnt in:** {len(sessions)} Sessions ({date_range})")
        # Only show topics that appear in >20% of this project's sessions
        topic_counts = defaultdict(int)
        for s in sessions:
            for t in s["topics"]:
                topic_counts[t] += 1
        threshold = max(1, len(sessions) * 0.2)
        relevant_topics = [t for t, c in sorted(topic_counts.items(), key=lambda x: -x[1]) if c >= threshold]
        if relevant_topics:
            lines.append(f"- **Themen:** {', '.join(relevant_topics[:6])}")
        lines.append("")
    
    # === TOPICS ===
    lines.append("## 🏷️ Themen\n")
    for topic in sorted(topic_sessions.keys(), key=lambda k: len(topic_sessions[k]), reverse=True):
        sessions = topic_sessions[topic]
        dates = sorted(set(s["date"] for s in sessions if s["date"]))
        lines.append(f"- **{topic}:** {len(sessions)} Sessions ({dates[0] if dates else '?'} – {dates[-1] if dates else '?'})")
    lines.append("")
    
    # === TIMELINE ===
    lines.append("## 📅 Timeline\n")
    for date in sorted(date_sessions.keys()):
        sessions = date_sessions[date]
        total_kb = sum(s["size_kb"] for s in sessions)
        all_topics = set()
        all_people = set()
        for s in sessions:
            all_topics.update(s["topics"])
            all_people.update(s["people"])
        topics_str = ", ".join(sorted(all_topics)[:6])
        people_str = ", ".join(sorted(all_people)[:5])
        lines.append(f"### {date}")
        lines.append(f"- **Sessions:** {len(sessions)} ({total_kb:.0f} KB)")
        if all_people:
            lines.append(f"- **Personen:** {people_str}")
        if all_topics:
            lines.append(f"- **Themen:** {topics_str}")
        lines.append("")
    
    # === DECISIONS (last 30) ===
    lines.append("## ⚡ Entscheidungen & Lektionen (neueste zuerst)\n")
    all_decisions.sort(key=lambda d: d["date"], reverse=True)
    for d in all_decisions[:30]:
        lines.append(f"- [{d['date']}] {d['text']}")
    lines.append("")
    
    return "\n".join(lines)

def main():
    incremental = "--incremental" in sys.argv
    
    if not SESSIONS_DIR.exists():
        print(f"No sessions directory at {SESSIONS_DIR}")
        sys.exit(1)
    
    state = load_state() if incremental else {"processed": [], "last_run": None}
    processed_set = set(state["processed"])
    
    # Find all session files
    session_files = sorted(SESSIONS_DIR.glob("session-*.md"))
    print(f"Found {len(session_files)} session files")
    
    if incremental:
        session_files = [f for f in session_files if f.name not in processed_set]
        print(f"  → {len(session_files)} new (incremental mode)")
    
    if not session_files and incremental:
        print("Nothing new to process.")
        return
    
    # Scan all sessions (for full rebuild, scan everything; for incremental, merge)
    all_data = []
    
    # If incremental, load existing scan results
    scan_cache_path = WORKSPACE / "memory" / ".glossary-scans.json"
    if incremental and scan_cache_path.exists():
        all_data = json.loads(scan_cache_path.read_text())
        print(f"  Loaded {len(all_data)} cached scans")
    
    # Scan new files
    for i, fp in enumerate(session_files):
        if (i + 1) % 50 == 0:
            print(f"  Scanning {i+1}/{len(session_files)}...")
        try:
            data = scan_session(fp)
            all_data.append(data)
            processed_set.add(fp.name)
        except Exception as e:
            print(f"  Error scanning {fp.name}: {e}")
    
    print(f"Total sessions indexed: {len(all_data)}")
    
    # Build glossary
    glossary = build_glossary(all_data)
    GLOSSARY_PATH.write_text(glossary)
    print(f"Glossary written to {GLOSSARY_PATH} ({len(glossary)} bytes)")
    
    # Save state + scan cache
    state["processed"] = list(processed_set)
    state["last_run"] = datetime.utcnow().isoformat()
    save_state(state)
    
    scan_cache_path.write_text(json.dumps(all_data, ensure_ascii=False))
    print(f"Scan cache saved ({len(all_data)} entries)")

if __name__ == "__main__":
    main()
```

### scripts/cron-optimizer.py

```python
#!/usr/bin/env python3
"""
OpenClaw Cron Memory Optimizer

Analyzes cron job prompts and suggests memory-enhanced versions that include
context from session memory before executing tasks.

Usage:
  python3 cron-optimizer.py [--input JSON_FILE] [--output MD_FILE]
  
If no input specified, reads from ~/.openclaw/cron/jobs.json
If no output specified, writes to memory/cron-optimization-report.md
"""

import json
import os
import sys
import re
import argparse
from datetime import datetime
from pathlib import Path

# Common topics that benefit from memory context
TOPIC_PATTERNS = {
    'research': ['research', 'scout', 'find', 'search', 'discover', 'analysis', 'investigate'],
    'content': ['content', 'write', 'draft', 'post', 'article', 'blog'],
    'workshop': ['workshop', 'curriculum', 'training', 'course', 'education'],
    'planning': ['plan', 'strategy', 'roadmap', 'goals', 'objectives'],
    'review': ['review', 'evaluate', 'assess', 'analyze', 'audit'],
    'outreach': ['outreach', 'contact', 'email', 'message', 'reach out'],
    'automation': ['automate', 'script', 'process', 'workflow'],
    'monitoring': ['monitor', 'check', 'status', 'health', 'report'],
    'optimization': ['optimize', 'improve', 'enhance', 'refactor', 'upgrade']
}

def extract_topics(prompt_text):
    """Extract likely topics from a cron job prompt."""
    text_lower = prompt_text.lower()
    found_topics = []
    
    for topic, keywords in TOPIC_PATTERNS.items():
        if any(keyword in text_lower for keyword in keywords):
            found_topics.append(topic)
    
    # Extract specific entities that might benefit from memory
    entities = []
    
    # Look for file paths that suggest specific projects
    file_matches = re.findall(r'(/[a-zA-Z0-9_/-]+/[a-zA-Z0-9_.-]+)', prompt_text)
    for match in file_matches:
        if 'research' in match:
            entities.append('research projects')
        elif 'workshop' in match:
            entities.append('workshop development')
        elif 'content' in match:
            entities.append('content creation')
    
    # Look for mentions of specific people or roles
    if re.search(r'\b(dirk|igor|participant|client|user)\b', text_lower):
        entities.append('people and roles')
    
    # Look for business/product mentions
    if re.search(r'\b(aia|mastery|workshop|course|client)\b', text_lower):
        entities.append('business activities')
    
    return found_topics, entities

def generate_memory_preamble(topics, entities, job_name):
    """Generate a memory preamble for the given topics and entities."""
    
    # Determine the main focus
    if 'research' in topics:
        main_topic = 'research activities'
    elif 'workshop' in topics:
        main_topic = 'workshop development'
    elif 'content' in topics:
        main_topic = 'content creation'
    elif 'outreach' in topics:
        main_topic = 'outreach campaigns'
    else:
        main_topic = 'recent activities'
    
    # Build search terms
    search_terms = []
    if entities:
        search_terms.extend(entities[:2])  # Take top 2 entities
    if topics:
        search_terms.append(topics[0])  # Primary topic
    
    search_phrase = ' and '.join(search_terms) if search_terms else main_topic
    
    preamble = f"""Before starting: Use memory_search to find recent context about {search_phrase}. Check memory/SESSION-GLOSSAR.md for relevant people, projects, and recent decisions. Then proceed with the original task using this context.

"""
    
    return preamble

def analyze_cron_job(job):
    """Analyze a single cron job and suggest optimizations."""
    name = job.get('name', 'unknown')
    enabled = job.get('enabled', False)
    message = job.get('payload', {}).get('message', '')
    
    if not message:
        return None
    
    # Skip if already has memory context
    if 'memory_search' in message or 'SESSION-GLOSSAR' in message:
        return {
            'name': name,
            'enabled': enabled,
            'status': 'already_optimized',
            'reason': 'Already includes memory search or glossary references'
        }
    
    # Skip monitoring/reporting jobs that don't benefit from memory
    if any(word in message.lower() for word in ['session_status', 'git log', 'backup', 'cost report']):
        return {
            'name': name,
            'enabled': enabled,
            'status': 'skip_monitoring',
            'reason': 'Monitoring/system task - memory context not beneficial'
        }
    
    topics, entities = extract_topics(message)
    
    if not topics and not entities:
        return {
            'name': name,
            'enabled': enabled,
            'status': 'skip_unclear',
            'reason': 'Could not identify clear topic that would benefit from memory'
        }
    
    # Generate optimized version
    preamble = generate_memory_preamble(topics, entities, name)
    optimized_message = preamble + message
    
    return {
        'name': name,
        'enabled': enabled,
        'status': 'optimizable',
        'topics': topics,
        'entities': entities,
        'original_message': message,
        'optimized_message': optimized_message,
        'preamble': preamble.strip()
    }

def load_cron_jobs(input_file=None):
    """Load cron jobs from file or default location."""
    if input_file:
        with open(input_file, 'r') as f:
            data = json.load(f)
    else:
        # Try default locations
        default_path = os.path.expanduser('~/.openclaw/cron/jobs.json')
        if os.path.exists(default_path):
            with open(default_path, 'r') as f:
                data = json.load(f)
        else:
            # Try finding any cron JSON files
            cron_dir = os.path.expanduser('~/.openclaw/cron')
            if os.path.exists(cron_dir):
                json_files = list(Path(cron_dir).glob('*.json'))
                if json_files:
                    with open(json_files[0], 'r') as f:
                        data = json.load(f)
                else:
                    raise FileNotFoundError("No JSON files found in ~/.openclaw/cron/")
            else:
                raise FileNotFoundError("~/.openclaw/cron/ directory not found")
    
    return data.get('jobs', [])

def generate_report(analyses, output_file):
    """Generate markdown report of optimization suggestions."""
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
    
    # Count by status
    optimizable = [a for a in analyses if a and a['status'] == 'optimizable']
    already_optimized = [a for a in analyses if a and a['status'] == 'already_optimized']
    skipped = [a for a in analyses if a and a['status'].startswith('skip_')]
    
    report = f"""# Cron Memory Optimizer Report

Generated: {timestamp}

## Summary

- **Total jobs analyzed:** {len(analyses)}
- **Can be optimized:** {len(optimizable)}
- **Already optimized:** {len(already_optimized)}
- **Skipped (not beneficial):** {len(skipped)}

## Optimizable Jobs ({len(optimizable)})

These jobs would benefit from memory context:

"""

    for analysis in optimizable:
        if not analysis:
            continue
            
        status_emoji = "✅" if analysis['enabled'] else "⏸️"
        
        report += f"""### {status_emoji} {analysis['name']}

**Topics detected:** {', '.join(analysis['topics']) if analysis['topics'] else 'None'}
**Entities detected:** {', '.join(analysis['entities']) if analysis['entities'] else 'None'}
**Status:** {'Enabled' if analysis['enabled'] else 'Disabled'}

**Current prompt:**
```
{analysis['original_message'][:200]}{'...' if len(analysis['original_message']) > 200 else ''}
```

**Suggested memory preamble:**
```
{analysis['preamble']}
```

**Full optimized prompt:**
```
{analysis['optimized_message'][:500]}{'...' if len(analysis['optimized_message']) > 500 else ''}
```

**Reasoning:** This job appears to work with {', '.join(analysis['topics']) if analysis['topics'] else 'general tasks'} and would benefit from knowing recent context about {', '.join(analysis['entities'][:2]) if analysis['entities'] else 'related activities'} before starting.

---

"""

    if already_optimized:
        report += f"""## Already Optimized Jobs ({len(already_optimized)})

These jobs already include memory context:

"""
        for analysis in already_optimized:
            if analysis:
                status_emoji = "✅" if analysis['enabled'] else "⏸️"
                report += f"- {status_emoji} **{analysis['name']}** - {analysis['reason']}\n"

    if skipped:
        report += f"""

## Skipped Jobs ({len(skipped)})

These jobs don't benefit from memory context:

"""
        for analysis in skipped:
            if analysis:
                status_emoji = "✅" if analysis['enabled'] else "⏸️"
                report += f"- {status_emoji} **{analysis['name']}** - {analysis['reason']}\n"

    report += f"""

## Implementation Notes

### The Memory Preamble Pattern

All suggested optimizations follow this pattern:
```
Before starting: Use memory_search to find recent context about [TOPIC]. 
Check memory/SESSION-GLOSSAR.md for relevant people, projects, and recent decisions. 
Then proceed with the original task using this context.
```

### How to Apply Changes

1. **Review each suggestion** - The optimizer is conservative, but human judgment is needed
2. **Test with one job first** - Pick a low-risk job to validate the approach
3. **Update cron jobs manually** - This script does NOT auto-modify jobs (safety first)
4. **Monitor results** - Check if the memory context improves job output quality

### Memory System Requirements

These optimizations assume you have:
- Session memory skill installed and configured
- `memory/SESSION-GLOSSAR.md` populated with recent activities
- `memory/sessions/*.md` with session transcripts
- Memory search vectorization working

If you don't have these, run the session-memory skill setup first.

### When NOT to Add Memory Context

The optimizer skips these types of jobs automatically:
- System monitoring (cost reports, backups, health checks)
- Simple automation (git operations, file cleanup)
- Jobs that already use memory search
- External API polling without decision-making

### Tips for Better Results

1. **Keep SESSION-GLOSSAR.md updated** - Run glossary builder regularly
2. **Use specific search terms** - The more specific the memory search, the better
3. **Consider job frequency** - High-frequency jobs might want lighter memory checks
4. **Test edge cases** - What happens if memory search returns no results?

Generated by OpenClaw Cron Memory Optimizer v1.0
"""

    # Write report
    os.makedirs(os.path.dirname(output_file) if os.path.dirname(output_file) else '.', exist_ok=True)
    with open(output_file, 'w') as f:
        f.write(report)

def main():
    parser = argparse.ArgumentParser(description='Optimize OpenClaw cron jobs with memory context')
    parser.add_argument('--input', help='Input JSON file (default: ~/.openclaw/cron/jobs.json)')
    parser.add_argument('--output', help='Output markdown file (default: memory/cron-optimization-report.md)')
    
    args = parser.parse_args()
    
    input_file = args.input
    output_file = args.output or 'memory/cron-optimization-report.md'
    
    try:
        # Load cron jobs
        print("Loading cron jobs...")
        jobs = load_cron_jobs(input_file)
        print(f"Found {len(jobs)} cron jobs")
        
        # Analyze each job
        print("Analyzing jobs for optimization opportunities...")
        analyses = []
        for job in jobs:
            analysis = analyze_cron_job(job)
            analyses.append(analysis)
            if analysis and analysis['status'] == 'optimizable':
                print(f"  ✨ {analysis['name']} - can be optimized")
            elif analysis and analysis['status'] == 'already_optimized':
                print(f"  ✅ {analysis['name']} - already optimized")
            elif analysis:
                print(f"  ⏭️  {analysis['name']} - skipped ({analysis['status']})")
        
        # Generate report
        print(f"Generating report: {output_file}")
        generate_report(analyses, output_file)
        
        # Summary
        optimizable_count = len([a for a in analyses if a and a['status'] == 'optimizable'])
        print(f"\n✅ Report generated successfully!")
        print(f"📊 {optimizable_count} jobs can be optimized with memory context")
        print(f"📄 Full report saved to: {output_file}")
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("💡 Try specifying an input file with --input")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/session-to-memory.py

```python
#!/usr/bin/env python3
"""
session-to-memory.py — Convert OpenClaw JSONL session logs to searchable Markdown.

Reads all session JSONL files, converts them to clean Markdown transcripts,
saves them to memory/sessions/, and triggers re-indexing by OpenClaw's
memory vector store (which auto-watches memory/*.md files).

Usage:
    python3 scripts/session-to-memory.py [--force]  # Convert all sessions
    python3 scripts/session-to-memory.py --new       # Only new/changed sessions
"""

import json
import glob
import os
import sys
import hashlib
from datetime import datetime, timezone
from pathlib import Path

SESSIONS_DIR = os.path.expanduser("~/.openclaw/agents/main/sessions")
MEMORY_DIR = os.path.expanduser("~/.openclaw/workspace/memory/sessions")
STATE_FILE = os.path.join(MEMORY_DIR, ".state.json")
MIN_MESSAGES = 5  # Skip tiny sessions (system-only, heartbeats)

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return json.load(f)
    return {}

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def file_hash(path):
    """Quick hash based on size + mtime to detect changes."""
    st = os.stat(path)
    return f"{st.st_size}:{st.st_mtime_ns}"

def extract_text_content(content):
    """Extract readable text from message content (string or array)."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(item.get("text", ""))
                elif item.get("type") == "image_url":
                    parts.append("[image]")
                elif item.get("type") == "tool_use":
                    name = item.get("name", "tool")
                    parts.append(f"[tool: {name}]")
                elif item.get("type") == "tool_result":
                    # Skip verbose tool results — just note it happened
                    parts.append(f"[tool result]")
            elif isinstance(item, str):
                parts.append(item)
        return "\n".join(parts)
    return str(content)

def convert_session(jsonl_path):
    """Convert a JSONL session file to a Markdown transcript."""
    entries = []
    session_info = {}
    messages = []
    compactions = []
    
    with open(jsonl_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            
            etype = entry.get("type")
            
            if etype == "session":
                session_info = entry
            elif etype == "message":
                msg = entry.get("message", {})
                role = msg.get("role", "unknown")
                content = extract_text_content(msg.get("content", ""))
                timestamp = entry.get("timestamp", "")
                
                # Skip empty messages, pure thinking, and tool-only messages
                if not content.strip() or content.strip() in ["", "\n\n"]:
                    continue
                # Skip system messages (usually injected context)
                if role == "system":
                    continue
                    
                messages.append({
                    "role": role,
                    "content": content.strip(),
                    "timestamp": timestamp,
                })
            elif etype == "compaction":
                summary = entry.get("summary", "")
                if summary:
                    compactions.append({
                        "timestamp": entry.get("timestamp", ""),
                        "summary": summary[:500],  # Keep compaction summaries brief
                    })
    
    if len(messages) < MIN_MESSAGES:
        return None
    
    # Determine session date from first message
    first_ts = session_info.get("timestamp") or (messages[0]["timestamp"] if messages else "")
    try:
        session_dt = datetime.fromisoformat(first_ts.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        session_dt = datetime.now(timezone.utc)
    
    session_id = session_info.get("id", os.path.basename(jsonl_path).replace(".jsonl", ""))
    date_str = session_dt.strftime("%Y-%m-%d")
    time_str = session_dt.strftime("%H%M")
    
    # Build markdown
    lines = []
    lines.append(f"# Session {date_str} {session_dt.strftime('%H:%M')} UTC")
    lines.append(f"")
    lines.append(f"- **Session ID:** {session_id[:8]}")
    lines.append(f"- **Date:** {date_str}")
    lines.append(f"- **Messages:** {len(messages)}")
    if compactions:
        lines.append(f"- **Compactions:** {len(compactions)}")
    lines.append(f"")
    
    # Add compaction summaries as context headers
    if compactions:
        lines.append("## Compaction Summaries")
        lines.append("")
        for c in compactions[:3]:  # Max 3 to keep size reasonable
            lines.append(f"### {c['timestamp'][:19]}")
            lines.append(f"{c['summary']}")
            lines.append("")
    
    lines.append("## Conversation")
    lines.append("")
    
    prev_role = None
    for msg in messages:
        role = msg["role"]
        content = msg["content"]
        
        # Clean up system notifications in user messages
        # Keep them but mark them
        if content.startswith("System:"):
            # Trim long system notifications
            if len(content) > 300:
                content = content[:300] + "..."
            lines.append(f"*[System notification]*: {content}")
            lines.append("")
            continue
        
        # Format based on role
        if role == "user":
            # Try to extract just the human text (after timestamps)
            lines.append(f"**Dirk:** {content}")
        elif role == "assistant":
            # Truncate very long assistant responses (tool outputs, code, etc.)
            if len(content) > 2000:
                content = content[:2000] + "\n\n[...truncated...]"
            lines.append(f"**Faya:** {content}")
        else:
            lines.append(f"**{role}:** {content}")
        
        lines.append("")
        prev_role = role
    
    return {
        "markdown": "\n".join(lines),
        "date_str": date_str,
        "time_str": time_str,
        "session_id": session_id,
        "message_count": len(messages),
    }

def main():
    force = "--force" in sys.argv
    new_only = "--new" in sys.argv
    
    os.makedirs(MEMORY_DIR, exist_ok=True)
    
    state = load_state() if not force else {}
    
    jsonl_files = sorted(glob.glob(os.path.join(SESSIONS_DIR, "*.jsonl")), key=os.path.getmtime)
    
    print(f"Found {len(jsonl_files)} session files")
    
    converted = 0
    skipped_small = 0
    skipped_unchanged = 0
    errors = 0
    
    for jsonl_path in jsonl_files:
        basename = os.path.basename(jsonl_path)
        current_hash = file_hash(jsonl_path)
        
        # Skip if unchanged
        if new_only and basename in state and state[basename] == current_hash:
            skipped_unchanged += 1
            continue
        
        try:
            result = convert_session(jsonl_path)
        except Exception as e:
            print(f"  ERROR {basename[:12]}: {e}")
            errors += 1
            continue
        
        if result is None:
            skipped_small += 1
            state[basename] = current_hash
            continue
        
        # Write markdown file
        out_name = f"session-{result['date_str']}-{result['time_str']}-{result['session_id'][:8]}.md"
        out_path = os.path.join(MEMORY_DIR, out_name)
        
        with open(out_path, "w") as f:
            f.write(result["markdown"])
        
        state[basename] = current_hash
        converted += 1
        
        size_kb = len(result["markdown"]) // 1024
        print(f"  ✓ {out_name} ({result['message_count']} msgs, {size_kb}KB)")
    
    save_state(state)
    
    print(f"\nDone: {converted} converted, {skipped_small} too small, {skipped_unchanged} unchanged, {errors} errors")
    print(f"Markdown files in: {MEMORY_DIR}")
    
    # Count total files
    md_files = glob.glob(os.path.join(MEMORY_DIR, "*.md"))
    total_size = sum(os.path.getsize(f) for f in md_files)
    print(f"Total: {len(md_files)} transcripts, {total_size // 1024}KB")

if __name__ == "__main__":
    main()
```

