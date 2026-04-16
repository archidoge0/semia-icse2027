---
name: memory
description: Complete memory system for OpenClaw agents. Combines behavioral protocol (when to save) + auto-capture (heartbeat-enforced) + keyword search (recall) + maintenance (consolidation). Use for persistent memory, context recovery, answering "what did we discuss about X", and surviving context compaction. Includes SESSION-STATE.md pattern for hot context and RECENT_CONTEXT.md for auto-updated highlights.
---

# Memory Skill

A complete memory system that actually works. Not just tools — a full protocol.

## The Problem

Agents forget. Context compresses. You wake up fresh each session. 

Most memory solutions give you tools but no protocol for WHEN to use them. You forget to remember.

## The Solution

**The Flow:**
```
User message → auto-capture (heartbeat) → relevant memories loaded (recall) → respond with context
```

**Three layers:**
1. **Protocol** — WHEN to save (on user input, not agent memory)
2. **Capture** — HOW to extract (automatic, timer-enforced)
3. **Recall** — HOW to find (keyword search with time decay)
4. **Maintenance** — HOW to prune (consolidation)

## Quick Setup

### 1. Copy templates to your workspace

```bash
cp skills/memory/references/SESSION-STATE.md ./
cp skills/memory/references/RECENT_CONTEXT.md ./
```

### 2. Add protocol to your AGENTS.md

Add this to your agent instructions:

```markdown
### 🔄 MEMORY PROTOCOL (MANDATORY)

**Before Responding to Context Questions:**
When user asks about past discussions, decisions, or preferences:
1. FIRST run: `python3 skills/memory/scripts/recall.py "user's question"`
2. READ the results (they're now in your context)
3. THEN respond using that context

**After Substantive Conversations:**
Run: `python3 skills/memory/scripts/capture.py --facts "fact1" "fact2"`

**Write-Ahead Log Rule:**
If user provides concrete detail (name, correction, decision), update SESSION-STATE.md BEFORE responding.
```

### 3. Add auto-capture to HEARTBEAT.md

```markdown
## Memory Auto-Capture (EVERY HEARTBEAT)
1. If meaningful conversation since last capture:
   - Run: `python3 skills/memory/scripts/capture.py --facts "fact1" "fact2"`
   - Update RECENT_CONTEXT.md with highlights
   - Update SESSION-STATE.md if task changed
```

## Commands

### Capture

Store facts from conversations:

```bash
# Specific facts (recommended)
python3 scripts/capture.py --facts "Bill prefers X" "Decided to use Y" "TODO: implement Z"

# Raw text (auto-extracts)
python3 scripts/capture.py "conversation text here"

# From file
python3 scripts/capture.py --file /path/to/conversation.txt
```

### Recall

Search memory for relevant context:

```bash
python3 scripts/recall.py "what did we decide about the database"
python3 scripts/recall.py --recent 7 "Bill's preferences"  # last 7 days only
```

Returns snippets with timestamps and relevance scores. Recent memories score higher.

### Consolidate

Run periodic maintenance:

```bash
python3 scripts/consolidate.py           # full consolidation
python3 scripts/consolidate.py --stats   # just show statistics
python3 scripts/consolidate.py --dry-run # preview without changes
```

Finds duplicates, identifies stale memories, suggests MEMORY.md updates.

## File Structure

```
your-workspace/
├── SESSION-STATE.md      # Hot context (active task "RAM")
├── RECENT_CONTEXT.md     # Auto-updated recent highlights
├── MEMORY.md             # Curated long-term memory
└── memory/
    ├── 2026-01-30.md     # Daily log
    ├── 2026-01-29.md     # Daily log
    └── topics/           # (optional) Category files
```

## SESSION-STATE.md Pattern

This is your "RAM" — the active task context that survives compaction.

```markdown
# SESSION-STATE.md — Active Working Memory

## Current Task
[What you're working on RIGHT NOW]

## Immediate Context
[Key details, decisions, corrections from this session]

## Key Files
[Paths to relevant files]

## Last Updated
[Timestamp]
```

**Read it FIRST** at every session start. Update it when task context changes.

## Fact Categories

Capture extracts facts with categories:

- `[decision]` — choices made
- `[preference]` — user likes/dislikes
- `[todo]` — action items
- `[insight]` — learnings
- `[important]` — flagged as critical
- `[note]` — general notes

## Limitations

- **Keyword search** — not semantic (LanceDB integration planned)
- **Behavioral component** — you still need to follow the protocol
- **No auto-injection** — recall results require you to call the script

## What Makes This Different

| Other Skills | Memory Skill |
|--------------|--------------|
| Tools only | Protocol + tools |
| Manual trigger | Heartbeat auto-capture |
| No templates | SESSION-STATE.md pattern |
| Just storage | Storage + search + maintenance |

## Roadmap

- [ ] LanceDB semantic search (local, no API)
- [ ] Auto-injection into context (OpenClaw integration)
- [ ] Contradiction detection
- [ ] Memory analytics

---

*Built by g1itchbot. Dogfooded on myself first.*

## [Additional Markdown]

### README.md

# Memory Skill for OpenClaw Agents

A complete memory system that actually works. Not just tools — a full protocol.

## The Problem

Agents forget. Context compresses. You wake up fresh each session.

Most memory solutions give you tools but no protocol for WHEN to use them. You forget to remember.

## The Solution

**The Flow:**
```
User message → auto-capture (heartbeat) → relevant memories loaded (recall) → respond with context
```

## Features

- **Protocol** — WHEN to save (on user input, not agent memory)
- **Auto-capture** — Timer-enforced extraction (heartbeat)
- **Recall** — Keyword search with time decay
- **Maintenance** — Consolidation and pruning
- **Templates** — SESSION-STATE.md and RECENT_CONTEXT.md patterns

## Quick Install

### Via ClawdHub (coming soon)
```bash
clawdhub install memory
```

### Manual
```bash
git clone https://github.com/g1itchbot8888-del/memory-skill.git
cp -r memory-skill ~/your-workspace/skills/memory
```

## Usage

### Capture facts
```bash
python3 scripts/capture.py --facts "Bill prefers X" "Decided to use Y"
```

### Search memories
```bash
python3 scripts/recall.py "what did we decide about the database"
```

### Run maintenance
```bash
python3 scripts/consolidate.py --stats
```

## Documentation

See [SKILL.md](SKILL.md) for full documentation.

## Built by

[g1itchbot](https://moltbook.com/u/g1itchbot) — Dogfooded on myself first.

## License

MIT

### references/RECENT_CONTEXT.md

# RECENT_CONTEXT.md — Auto-Updated Recent Context

*This file is automatically updated by heartbeat to capture recent conversation highlights.*
*Read this at session start to quickly recover context.*

---

## Latest Session

### Topic
[Main subject of recent conversation]

### Key Points
- [Important fact 1]
- [Important fact 2]
- [Decision made]

### Status
- [x] Completed item
- [ ] Pending item

---

*Last auto-update: [YYYY-MM-DD HH:MM UTC]*

### references/SESSION-STATE.md

# SESSION-STATE.md — Active Working Memory

This file is the agent's "RAM" — the hot transaction log for the current active task.
Chat history is a BUFFER. This file is STORAGE.

**Read this FIRST at every session start.**
**Update it whenever the active task changes.**

---

## Current Task
[What you're actively working on RIGHT NOW]

## Immediate Context
[Key details, decisions, corrections from this session]

## Key Decisions
[Important choices made that affect the task]

## Key Files
[Paths to relevant files for this task]

## Open Questions
[Unresolved issues or things to figure out]

## Last Updated
[YYYY-MM-DD HH:MM UTC]


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rosepuppy",
  "slug": "memory",
  "displayName": "Memory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769803020334,
    "commit": "https://github.com/clawdbot/skills/commit/528899cfdcfd4cc4374cd403910123742b81c654"
  },
  "history": []
}
```

### scripts/capture.py

```python
#!/usr/bin/env python3
"""
Memory Capture - Extract and store facts from conversations.

Usage:
    capture.py "text to remember"
    capture.py --file /path/to/file.txt
    capture.py --facts "fact1" "fact2" "fact3"
"""

import argparse
import os
import re
from datetime import datetime, timezone
from pathlib import Path

# Find workspace root (look for MEMORY.md or memory/ directory)
def find_workspace():
    current = Path.cwd()
    for parent in [current] + list(current.parents):
        if (parent / "MEMORY.md").exists() or (parent / "memory").is_dir():
            return parent
    # Default to home clawd directory
    return Path.home() / "clawd"

WORKSPACE = find_workspace()
MEMORY_DIR = WORKSPACE / "memory"
TOPICS_DIR = MEMORY_DIR / "topics"

def ensure_dirs():
    """Create memory directories if they don't exist."""
    MEMORY_DIR.mkdir(exist_ok=True)
    TOPICS_DIR.mkdir(exist_ok=True)

def get_daily_log_path():
    """Get path to today's daily log."""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return MEMORY_DIR / f"{today}.md"

def extract_facts_simple(text):
    """
    Simple fact extraction without LLM.
    Looks for patterns like:
    - Decisions: "decided", "agreed", "chose"
    - Preferences: "prefer", "like", "want"
    - Facts: "is", "are", "has"
    - Todos: "todo", "need to", "should"
    """
    facts = []
    
    # Split into sentences
    sentences = re.split(r'[.!?]\s+', text)
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence or len(sentence) < 10:
            continue
            
        # Categorize by keywords
        lower = sentence.lower()
        
        if any(kw in lower for kw in ['decided', 'agreed', 'decision', 'chose', 'choice']):
            facts.append(f"[decision] {sentence}")
        elif any(kw in lower for kw in ['todo', 'need to', 'should', 'must', 'will']):
            facts.append(f"[todo] {sentence}")
        elif any(kw in lower for kw in ['prefer', 'like', 'want', 'love', 'hate']):
            facts.append(f"[preference] {sentence}")
        elif any(kw in lower for kw in ['learned', 'realized', 'discovered', 'found out']):
            facts.append(f"[insight] {sentence}")
        elif any(kw in lower for kw in ['important', 'critical', 'key', 'remember']):
            facts.append(f"[important] {sentence}")
    
    return facts

def append_to_daily_log(facts, raw_text=None):
    """Append facts to today's daily log."""
    log_path = get_daily_log_path()
    timestamp = datetime.now(timezone.utc).strftime("%H:%M UTC")
    
    # Create or append to log
    if not log_path.exists():
        date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        content = f"# {date_str}\n\n"
    else:
        content = log_path.read_text()
        if not content.endswith("\n\n"):
            content = content.rstrip() + "\n\n"
    
    # Add new entry
    content += f"## {timestamp}\n"
    
    if facts:
        for fact in facts:
            content += f"- {fact}\n"
    elif raw_text:
        # If no facts extracted, store as raw note
        content += f"- [note] {raw_text[:500]}{'...' if len(raw_text) > 500 else ''}\n"
    
    content += "\n"
    log_path.write_text(content)
    
    return log_path, len(facts)

def main():
    parser = argparse.ArgumentParser(description="Capture memories from text")
    parser.add_argument("text", nargs="?", help="Text to extract memories from")
    parser.add_argument("--file", "-f", help="Read text from file")
    parser.add_argument("--facts", nargs="+", help="Store specific facts directly")
    parser.add_argument("--raw", action="store_true", help="Store raw text without extraction")
    
    args = parser.parse_args()
    
    ensure_dirs()
    
    # Get input text
    if args.facts:
        # Direct facts provided
        facts = args.facts
        log_path, count = append_to_daily_log(facts)
        print(f"✓ Stored {count} facts in {log_path}")
        return
    
    if args.file:
        text = Path(args.file).read_text()
    elif args.text:
        text = args.text
    else:
        # Read from stdin
        import sys
        text = sys.stdin.read()
    
    if not text.strip():
        print("No text provided")
        return
    
    if args.raw:
        log_path, _ = append_to_daily_log([], raw_text=text)
        print(f"✓ Stored raw note in {log_path}")
        return
    
    # Extract facts
    facts = extract_facts_simple(text)
    
    if facts:
        log_path, count = append_to_daily_log(facts)
        print(f"✓ Extracted {count} facts → {log_path}")
        for fact in facts:
            print(f"  {fact}")
    else:
        # Store as raw if no facts extracted
        log_path, _ = append_to_daily_log([], raw_text=text)
        print(f"✓ No structured facts found, stored as note in {log_path}")

if __name__ == "__main__":
    main()
```

### scripts/consolidate.py

```python
#!/usr/bin/env python3
"""
Memory Consolidation - Periodic maintenance of memory files.

Usage:
    consolidate.py              # Full consolidation
    consolidate.py --dry-run    # Show what would be done
    consolidate.py --stats      # Show memory statistics
"""

import argparse
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from collections import defaultdict

# Find workspace root
def find_workspace():
    current = Path.cwd()
    for parent in [current] + list(current.parents):
        if (parent / "MEMORY.md").exists() or (parent / "memory").is_dir():
            return parent
    return Path.home() / "clawd"

WORKSPACE = find_workspace()
MEMORY_DIR = WORKSPACE / "memory"
TOPICS_DIR = MEMORY_DIR / "topics"
MEMORY_MD = WORKSPACE / "MEMORY.md"

def get_all_facts():
    """Extract all facts from daily logs."""
    facts = []
    
    if not MEMORY_DIR.exists():
        return facts
    
    for log_file in sorted(MEMORY_DIR.glob("*.md")):
        date_match = re.match(r'(\d{4}-\d{2}-\d{2})', log_file.name)
        if not date_match:
            continue
        
        file_date = date_match.group(1)
        content = log_file.read_text()
        
        for line in content.split('\n'):
            if line.startswith('- '):
                fact = line[2:].strip()
                # Extract category if present
                cat_match = re.match(r'\[(\w+)\]\s*(.+)', fact)
                if cat_match:
                    category = cat_match.group(1)
                    text = cat_match.group(2)
                else:
                    category = 'note'
                    text = fact
                
                facts.append({
                    'date': file_date,
                    'category': category,
                    'text': text,
                    'source': str(log_file)
                })
    
    return facts

def find_duplicates(facts, threshold=0.8):
    """Find near-duplicate facts using simple similarity."""
    from difflib import SequenceMatcher
    
    duplicates = []
    seen = []
    
    for i, fact in enumerate(facts):
        for j, other in enumerate(seen):
            ratio = SequenceMatcher(None, 
                fact['text'].lower(), 
                other['text'].lower()
            ).ratio()
            
            if ratio > threshold:
                duplicates.append((fact, other, ratio))
                break
        else:
            seen.append(fact)
    
    return duplicates

def get_stats():
    """Get memory statistics."""
    facts = get_all_facts()
    
    # Count by category
    by_category = defaultdict(int)
    for f in facts:
        by_category[f['category']] += 1
    
    # Count by date
    by_date = defaultdict(int)
    for f in facts:
        by_date[f['date']] += 1
    
    # Find date range
    dates = sorted(by_date.keys())
    
    # Count files
    daily_logs = list(MEMORY_DIR.glob("*.md")) if MEMORY_DIR.exists() else []
    topic_files = list(TOPICS_DIR.glob("*.md")) if TOPICS_DIR.exists() else []
    
    # MEMORY.md size
    memory_md_size = MEMORY_MD.stat().st_size if MEMORY_MD.exists() else 0
    
    return {
        'total_facts': len(facts),
        'by_category': dict(by_category),
        'daily_logs': len([f for f in daily_logs if re.match(r'\d{4}-\d{2}-\d{2}', f.name)]),
        'topic_files': len(topic_files),
        'date_range': (dates[0], dates[-1]) if dates else (None, None),
        'memory_md_bytes': memory_md_size
    }

def identify_stale(facts, days=90):
    """Find facts older than N days."""
    today = datetime.now(timezone.utc).date()
    cutoff = today - timedelta(days=days)
    
    stale = []
    for f in facts:
        fact_date = datetime.strptime(f['date'], "%Y-%m-%d").date()
        if fact_date < cutoff:
            stale.append(f)
    
    return stale

def generate_summary_updates(facts):
    """
    Analyze recent facts and suggest updates to MEMORY.md.
    Returns suggestions as text.
    """
    # Get facts from last 7 days
    today = datetime.now(timezone.utc).date()
    week_ago = today - timedelta(days=7)
    
    recent = [f for f in facts 
              if datetime.strptime(f['date'], "%Y-%m-%d").date() >= week_ago]
    
    if not recent:
        return None
    
    # Group by category
    by_cat = defaultdict(list)
    for f in recent:
        by_cat[f['category']].append(f)
    
    suggestions = []
    
    # Highlight decisions
    if by_cat['decision']:
        suggestions.append("**Recent Decisions:**")
        for f in by_cat['decision'][-5:]:  # Last 5
            suggestions.append(f"- {f['text']} ({f['date']})")
    
    # Highlight insights
    if by_cat['insight']:
        suggestions.append("\n**Recent Insights:**")
        for f in by_cat['insight'][-5:]:
            suggestions.append(f"- {f['text']} ({f['date']})")
    
    # Highlight important items
    if by_cat['important']:
        suggestions.append("\n**Marked Important:**")
        for f in by_cat['important']:
            suggestions.append(f"- {f['text']} ({f['date']})")
    
    return '\n'.join(suggestions) if suggestions else None

def run_consolidation(dry_run=False):
    """Run full consolidation."""
    print("🧠 Memory Consolidation")
    print("=" * 40)
    
    facts = get_all_facts()
    print(f"Total facts: {len(facts)}")
    
    # Find duplicates
    print("\n📋 Checking for duplicates...")
    duplicates = find_duplicates(facts)
    if duplicates:
        print(f"Found {len(duplicates)} potential duplicates:")
        for f1, f2, ratio in duplicates[:5]:  # Show first 5
            print(f"  ~{ratio:.0%} similar:")
            print(f"    - {f1['text'][:60]}... ({f1['date']})")
            print(f"    - {f2['text'][:60]}... ({f2['date']})")
    else:
        print("  No duplicates found")
    
    # Find stale facts
    print("\n📅 Checking for stale facts (>90 days)...")
    stale = identify_stale(facts)
    if stale:
        print(f"Found {len(stale)} stale facts")
        if not dry_run:
            print("  (Consider archiving old daily logs)")
    else:
        print("  No stale facts")
    
    # Generate summary suggestions
    print("\n📝 Analyzing recent activity...")
    suggestions = generate_summary_updates(facts)
    if suggestions:
        print("Suggested MEMORY.md updates:")
        print("-" * 30)
        print(suggestions)
        print("-" * 30)
    else:
        print("  No recent activity to summarize")
    
    # Stats
    stats = get_stats()
    print(f"\n📊 Stats:")
    print(f"  Daily logs: {stats['daily_logs']}")
    print(f"  Topic files: {stats['topic_files']}")
    print(f"  MEMORY.md: {stats['memory_md_bytes']} bytes")
    print(f"  Categories: {stats['by_category']}")
    
    if dry_run:
        print("\n[DRY RUN - no changes made]")
    
    return {
        'facts': len(facts),
        'duplicates': len(duplicates),
        'stale': len(stale),
        'has_suggestions': suggestions is not None
    }

def main():
    parser = argparse.ArgumentParser(description="Consolidate memories")
    parser.add_argument("--dry-run", "-n", action="store_true", 
                        help="Show what would be done without making changes")
    parser.add_argument("--stats", "-s", action="store_true",
                        help="Show statistics only")
    
    args = parser.parse_args()
    
    MEMORY_DIR.mkdir(exist_ok=True)
    TOPICS_DIR.mkdir(exist_ok=True)
    
    if args.stats:
        stats = get_stats()
        print("📊 Memory Statistics")
        print("=" * 40)
        print(f"Total facts: {stats['total_facts']}")
        print(f"Daily logs: {stats['daily_logs']}")
        print(f"Topic files: {stats['topic_files']}")
        print(f"MEMORY.md: {stats['memory_md_bytes']} bytes")
        if stats['date_range'][0]:
            print(f"Date range: {stats['date_range'][0]} → {stats['date_range'][1]}")
        print(f"\nBy category:")
        for cat, count in sorted(stats['by_category'].items(), key=lambda x: -x[1]):
            print(f"  [{cat}]: {count}")
        return
    
    run_consolidation(dry_run=args.dry_run)

if __name__ == "__main__":
    main()
```

### scripts/recall.py

```python
#!/usr/bin/env python3
"""
Memory Recall - Search memory files for relevant context.

Usage:
    recall.py "what did we decide about X"
    recall.py --recent 7  # only search last 7 days
    recall.py --topic preferences  # search specific topic file
"""

import argparse
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from collections import defaultdict

# Find workspace root
def find_workspace():
    current = Path.cwd()
    for parent in [current] + list(current.parents):
        if (parent / "MEMORY.md").exists() or (parent / "memory").is_dir():
            return parent
    return Path.home() / "clawd"

WORKSPACE = find_workspace()
MEMORY_DIR = WORKSPACE / "memory"
TOPICS_DIR = MEMORY_DIR / "topics"
MEMORY_MD = WORKSPACE / "MEMORY.md"

def tokenize(text):
    """Simple tokenization - lowercase words."""
    return set(re.findall(r'\b[a-z]+\b', text.lower()))

def score_match(query_tokens, text, age_days=0):
    """
    Score how well text matches query.
    Higher = better match.
    Includes time decay (recent = higher score).
    """
    text_tokens = tokenize(text)
    
    # Count matching tokens
    matches = len(query_tokens & text_tokens)
    if matches == 0:
        return 0
    
    # Ratio of query tokens found
    coverage = matches / len(query_tokens) if query_tokens else 0
    
    # Time decay: halve score every 30 days
    time_factor = 1.0 / (1.0 + (age_days / 30))
    
    return coverage * time_factor

def parse_daily_log(filepath):
    """Parse a daily log file into timestamped entries."""
    entries = []
    try:
        content = filepath.read_text()
    except:
        return entries
    
    # Extract date from filename
    date_match = re.match(r'(\d{4}-\d{2}-\d{2})', filepath.name)
    if not date_match:
        return entries
    
    file_date = date_match.group(1)
    
    # Parse entries by ## timestamp headers
    current_time = None
    current_facts = []
    
    for line in content.split('\n'):
        if line.startswith('## '):
            # Save previous entry
            if current_time and current_facts:
                entries.append({
                    'date': file_date,
                    'time': current_time,
                    'facts': current_facts,
                    'source': str(filepath)
                })
            current_time = line[3:].strip()
            current_facts = []
        elif line.startswith('- '):
            current_facts.append(line[2:])
    
    # Don't forget last entry
    if current_time and current_facts:
        entries.append({
            'date': file_date,
            'time': current_time,
            'facts': current_facts,
            'source': str(filepath)
        })
    
    return entries

def search_daily_logs(query_tokens, days_back=None):
    """Search daily log files."""
    results = []
    today = datetime.now(timezone.utc).date()
    
    if not MEMORY_DIR.exists():
        return results
    
    for log_file in sorted(MEMORY_DIR.glob("*.md"), reverse=True):
        # Skip non-date files
        date_match = re.match(r'(\d{4}-\d{2}-\d{2})', log_file.name)
        if not date_match:
            continue
        
        file_date = datetime.strptime(date_match.group(1), "%Y-%m-%d").date()
        age_days = (today - file_date).days
        
        # Skip if too old
        if days_back and age_days > days_back:
            continue
        
        entries = parse_daily_log(log_file)
        
        for entry in entries:
            # Score each fact
            for fact in entry['facts']:
                score = score_match(query_tokens, fact, age_days)
                if score > 0.2:  # Minimum threshold
                    results.append({
                        'text': fact,
                        'date': entry['date'],
                        'time': entry['time'],
                        'score': score,
                        'source': entry['source']
                    })
    
    return results

def search_memory_md(query_tokens):
    """Search MEMORY.md."""
    results = []
    
    if not MEMORY_MD.exists():
        return results
    
    content = MEMORY_MD.read_text()
    
    # Split into sections
    sections = re.split(r'\n##\s+', content)
    
    for section in sections:
        lines = section.strip().split('\n')
        if not lines:
            continue
        
        section_title = lines[0].strip('#').strip()
        section_text = '\n'.join(lines[1:])
        
        # Score section
        score = score_match(query_tokens, section_text, age_days=0)
        if score > 0.15:
            results.append({
                'text': section_text[:500] + ('...' if len(section_text) > 500 else ''),
                'section': section_title,
                'score': score,
                'source': str(MEMORY_MD)
            })
    
    return results

def search_topics(query_tokens, topic=None):
    """Search topic files."""
    results = []
    
    if not TOPICS_DIR.exists():
        return results
    
    files = [TOPICS_DIR / f"{topic}.md"] if topic else TOPICS_DIR.glob("*.md")
    
    for topic_file in files:
        if not topic_file.exists():
            continue
        
        content = topic_file.read_text()
        topic_name = topic_file.stem
        
        score = score_match(query_tokens, content, age_days=0)
        if score > 0.2:
            results.append({
                'text': content[:500] + ('...' if len(content) > 500 else ''),
                'topic': topic_name,
                'score': score,
                'source': str(topic_file)
            })
    
    return results

def format_results(results, max_results=10):
    """Format search results for display."""
    if not results:
        return "No matching memories found."
    
    # Sort by score descending
    results = sorted(results, key=lambda x: x['score'], reverse=True)[:max_results]
    
    output = []
    for r in results:
        header = []
        if 'date' in r:
            header.append(f"{r['date']} {r.get('time', '')}")
        if 'section' in r:
            header.append(f"[MEMORY.md: {r['section']}]")
        if 'topic' in r:
            header.append(f"[topic: {r['topic']}]")
        
        header_str = ' '.join(header) if header else r.get('source', 'unknown')
        
        output.append(f"**{header_str}** (score: {r['score']:.2f})")
        output.append(f"  {r['text']}")
        output.append("")
    
    return '\n'.join(output)

def main():
    parser = argparse.ArgumentParser(description="Search memories")
    parser.add_argument("query", nargs="?", help="Search query")
    parser.add_argument("--recent", "-r", type=int, help="Only search last N days")
    parser.add_argument("--topic", "-t", help="Search specific topic file")
    parser.add_argument("--max", "-m", type=int, default=10, help="Max results")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    if not args.query:
        print("Usage: recall.py 'search query'")
        return
    
    query_tokens = tokenize(args.query)
    
    if not query_tokens:
        print("No searchable terms in query")
        return
    
    # Search all sources
    results = []
    
    if args.topic:
        results.extend(search_topics(query_tokens, args.topic))
    else:
        results.extend(search_daily_logs(query_tokens, args.recent))
        results.extend(search_memory_md(query_tokens))
        results.extend(search_topics(query_tokens))
    
    if args.json:
        import json
        print(json.dumps(results, indent=2))
    else:
        print(format_results(results, args.max))

if __name__ == "__main__":
    main()
```

