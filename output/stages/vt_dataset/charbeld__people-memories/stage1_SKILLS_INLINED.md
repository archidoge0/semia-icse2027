---
name: people-memories
description: Capture short personal notes about people you mention, store them in a lightweight DB, and recall those details whenever you ask about them later. Use when you want to remember preferences, reminders, or the context around a person without digging through past chats.
---

# People memories skill

## Purpose
Keep a short-lived, searchable memory vault about people you talk to so your assistant can recall follow-ups instantly. The skill handles:
- `remember` cues (voice or text) to persist comments, preferences, and context.
- Summaries + exports so you can package a person’s “fact card.”
- Search, recall, and list commands for quick lookups.
- Optional auto-trigger from voice transcripts (when you say “remember …”).

## Structure & storage
`~/.clawdbot/people-memory.json` now stores:
```
{
  "people": {
    "alex": {
      "displayName": "Alex",
      "notes": [
        {
          "timestamp": "2026-01-29T12:05:00Z",
          "note": "Likes cats and doing late-night music practice",
          "source": "voice",
          "tags": ["pets", "music"]
        }
      ]
    }
  },
  "index": {
    "music": ["alex"],
    "cats": ["alex"]
  }
}
```
- Names are normalized (lowercase keys) but store the display name.
- Each note captures `timestamp`, `note`, `source`, and `tags`.
- An `index` map keeps keywords → people for super-fast lookups.

## CLI commands
Use the bundled script to manage the database:
```
skills/people-memories/scripts/people_memory.py <command> [options]
```
- `remember --person Alex --note "loves chai" --tags drinks,preferences` – adds a note.
- `recall --person Alex --limit 3` – reads the latest notes.
- `summarize --person Alex` – prints fact card with counts, tags, last updates.
- `search --query coffee` – finds people whose notes mention “coffee”.
- `export --person Alex --format md --out ~/Desktop/alex.md` – dumps the notes as Markdown (or JSON). 
- `list` – enumerates everyone stored plus note counts.

## Auto capture (voice/chat)
The `extensions/people-memories` extension listens to `/voice-chat` transcripts. When you say something like “remember Alex likes cats,” it automatically runs the `remember` command and logs the note. The index updates in the background, and we keep confirmations quiet unless you explicitly ask for them.

## Reminders & automation
Event metadata (type + date) is attached whenever a note mentions birthdays or anniversaries. A helper cron job runs `python3 skills/people-memories/scripts/people_memory.py reminders --days 0 --window 7 --format message` each morning and delivers the resulting digest over Telegram so you’re nudged about the next week’s birthdays/anniversaries without manual effort. If you prefer a different cadence or channel, rerun the command yourself or update the schedule.

## Enhancements in this version
1. **Smart indexing** – Tags + keyword extraction keep the lookup index updated so searches find matching people even when you reuse adjectives.
2. **Summaries & exports** – Quickly produce a fact card or shareable Markdown/JSON of anyone’s notes.
3. **Voice integration + logging** – transcripts feed the database so you don’t type commands manually.
4. **Structured data** – normalized keys + timestamps plus tag metadata make it easy for other tools (cron, dashboards) to consume the memory store.

## Next steps / nice-to-haves
- Add optional confirmation responses “Noted, saved for Alex.” via the runtime `api.message` helper.
- Integrate with reminders/cron so tagged notes like `birthday` trigger alerts.
- Build a simple watch UI (web or terminal) that previews the latest people cards.

Let me know which direction to automate next (priority filters, notifications, cross-agent sync, etc.)."}

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "charbeld",
  "slug": "people-memories",
  "displayName": "People Memories",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769691822105,
    "commit": "https://github.com/clawdbot/skills/commit/e7f429e542e7449f97bb2f69887e3589948d09b3"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1769764202900,
      "commit": "https://github.com/clawdbot/skills/commit/bbf437b97fd1c39d4f47f3d5cd64acbaf487dfec"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1769691822105,
      "commit": "https://github.com/clawdbot/skills/commit/401d9dac8d982d38d89c1187a4d32e6069a02609"
    }
  ]
}
```

### extensions/people-memories/clawdbot.plugin.json

```json
{
  "name": "people-memories",
  "version": "0.1.0",
  "clawdbot": {
    "extensions": ["./index.js"]
  }
}
```

### extensions/people-memories/index.js

```javascript
import { execFile } from "node:child_process";
import path from "node:path";

const SCRIPT_PATH = path.resolve("skills/people-memories/scripts/people_memory.py");
const REMEMBER_PATTERN = /remember\s+(?<person>[A-Z][\w\-]+(?:\s+[A-Z][\w\-]+)*)\s+(?<note>.+)/i;

function runRemember(person, note, source = "voice") {
  const args = [SCRIPT_PATH, "remember", "--person", person, "--note", note, "--source", source];
  execFile("python3", args, { stdio: "ignore" }, (err) => {
    if (err) {
      console.error("people-memory remember failed", err);
    }
  });
}

export default async function registerPeopleMemories(api) {
  const handle = async ({ text }) => {
    if (!text) return;
    const match = text.match(REMEMBER_PATTERN);
    if (!match) return;
    const person = match.groups.person.trim();
    const note = match.groups.note.trim();
    runRemember(person, note);
    api?.log?.("People memory noted", person, note);
  };
  api?.on?.("voice-chat:transcript", handle);
  return {
    name: "people-memories",
    unload: () => {
      api?.off?.("voice-chat:transcript", handle);
    },
  };
}
```

### scripts/people_memory.py

```python
#!/usr/bin/env python3
import argparse
import calendar
import json
import os
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from dateutil.parser import ParserError, parse

PEOPLE_FILE = os.path.expanduser("~/.clawdbot/people-memory.json")
WORD_RE = re.compile(r"\b[\w']+\b")

EVENT_TYPES = {"birthday", "anniversary"}
EVENT_KEYWORDS = {
    "birthday": {
        "tags": {"birthday", "birthdays", "birthdate", "bday"},
        "text": ["birthday", "bday", "born", "born on"],
    },
    "anniversary": {
        "tags": {"anniversary", "anniv", "wedding"},
        "text": ["anniversary", "wedding", "married on"],
    },
}


def find_event_type(note, tags, override=None):
    if override and override.lower() in EVENT_TYPES:
        return override.lower()
    normalized_tags = {t.lower() for t in tags if t}
    note_lower = note.lower()
    for event_type, criteria in EVENT_KEYWORDS.items():
        if normalized_tags & criteria["tags"]:
            return event_type
        if any(keyword in note_lower for keyword in criteria["text"]):
            return event_type
    return None


def parse_event_date(text, reference=None):
    if not text:
        return None
    reference = reference or datetime.utcnow()
    default = datetime(reference.year, 1, 1)
    try:
        parsed = parse(text, fuzzy=True, default=default)
        return parsed.date()
    except (ParserError, ValueError, OverflowError):
        return None


def build_event_metadata(event_type, date_obj, note, source):
    return {
        "type": event_type,
        "date": date_obj.isoformat(),
        "month": date_obj.month,
        "day": date_obj.day,
        "year": date_obj.year,
        "note": note.strip(),
        "source": source,
    }


def detect_event_metadata(note, tags, provided_type=None, provided_date=None, source="chat"):
    event_type = find_event_type(note, tags, provided_type)
    if not event_type:
        return None
    if provided_date:
        event_date = parse_event_date(provided_date)
        if not event_date:
            return None
    else:
        event_date = parse_event_date(note)
        if not event_date:
            return None
    return build_event_metadata(event_type, event_date, note, source)

def load_store():
    if os.path.exists(PEOPLE_FILE):
        with open(PEOPLE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"people": {}, "index": {}}


def save_store(data):
    os.makedirs(os.path.dirname(PEOPLE_FILE), exist_ok=True)
    with open(PEOPLE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def ensure_person_entry(store, person_key, display_name):
    people = store["people"]
    if person_key not in people:
        people[person_key] = {"displayName": display_name.strip(), "notes": []}
    else:
        people[person_key]["displayName"] = display_name.strip()
    return people[person_key]


def add_to_index(store, person_key, keywords):
    index = store.setdefault("index", {})
    for keyword in keywords:
        keyword = keyword.lower()
        index.setdefault(keyword, []).append(person_key)
    for keyword in index:
        index[keyword] = sorted(set(index[keyword]))
    store["index"] = index


def add_note(person, note, source, tags, event_type=None, event_date=None):
    store = load_store()
    person_key = person.strip().lower()
    entry = ensure_person_entry(store, person_key, person.strip())
    timestamp = datetime.utcnow().isoformat() + "Z"
    clean_tags = [t.strip().lower() for t in tags if t.strip()]
    note_entry = {
        "timestamp": timestamp,
        "note": note.strip(),
        "source": source,
        "tags": clean_tags,
    }
    event = detect_event_metadata(note, clean_tags, provided_type=event_type, provided_date=event_date, source=source)
    if event:
        note_entry["event"] = event
        entry.setdefault("events", {})[event["type"]] = {**event, "updatedAt": timestamp}
    entry["notes"].append(note_entry)
    keywords = set(clean_tags)
    keywords.update(w.lower() for w in WORD_RE.findall(note))
    add_to_index(store, person_key, keywords)
    save_store(store)
    print(f"Saved note for {entry['displayName']}: {note}")


def recall(person, limit):
    store = load_store()
    person_key = person.strip().lower()
    entry = store.get("people", {}).get(person_key)
    if not entry or not entry.get("notes"):
        print(f"No notes found for {person.strip()}.")
        return
    notes = entry["notes"]
    for idx, note in enumerate(reversed(notes[-limit:]), 1):
        tags = f" [tags: {', '.join(note['tags'])}]" if note["tags"] else ""
        print(f"{idx}. {note['note']} (source: {note['source']}, {note['timestamp']}){tags}")


def summarize(person):
    store = load_store()
    person_key = person.strip().lower()
    entry = store.get("people", {}).get(person_key)
    if not entry or not entry.get("notes"):
        print(f"No notes found for {person.strip()}.")
        return
    notes = entry["notes"]
    last_updated = notes[-1]["timestamp"]
    tag_counts = {}
    for note in notes:
        for tag in note["tags"]:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
    tags = sorted(tag_counts, key=lambda k: (-tag_counts[k], k))[:5]
    print(f"Person: {entry['displayName']}")
    print(f"Notes count: {len(notes)}")
    print(f"Last updated: {last_updated}")
    if tags:
        print(f"Top tags: {', '.join(tags)}")
    print("Recent notes:")
    for note in notes[-3:]:
        print(f"- {note['note']} ({note['timestamp']})")


def search(query, limit):
    store = load_store()
    query_lower = query.lower()
    index = store.get("index", {})
    person_keys = index.get(query_lower, [])
    if person_keys:
        for idx, key in enumerate(person_keys[:limit], 1):
            person = store["people"][key]
            latest = person["notes"][-1]
            print(f"{idx}. {person['displayName']}: {latest['note']} ({latest['timestamp']})")
        return
    matches = []
    for person_key, person in store.get("people", {}).items():
        for note in person.get("notes", []):
            if query_lower in note["note"].lower():
                matches.append((person['displayName'], note))
    if not matches:
        print("No entries match that query.")
        return
    for idx, (person, note) in enumerate(matches[:limit], 1):
        tags = f" [tags: {', '.join(note['tags'])}]" if note['tags'] else ""
        print(f"{idx}. {person}: {note['note']} ({note['timestamp']}){tags}")


def list_people():
    store = load_store()
    people = sorted(store.get("people", {}).items(), key=lambda x: x[1]["displayName"].lower())
    if not people:
        print("No people stored yet.")
        return
    for _, entry in people:
        print(f"- {entry['displayName']} ({len(entry['notes'])} notes, updated {entry['notes'][-1]['timestamp']})")


def export_person(person, fmt, out_path):
    store = load_store()
    person_key = person.strip().lower()
    entry = store.get("people", {}).get(person_key)
    if not entry or not entry.get("notes"):
        print(f"No notes found for {person.strip()}.")
        return
    notes = entry["notes"]
    if fmt == "md":
        lines = [f"# {entry['displayName']}\n", f"*Updated {notes[-1]['timestamp']}*\n"]
        for note in notes:
            tags = f" (tags: {', '.join(note['tags'])})" if note['tags'] else ""
            lines.append(f"- {note['note']}{tags} [{note['timestamp']}]\n")
        out = "".join(lines)
    else:
        out = json.dumps(entry, ensure_ascii=False, indent=2)
    if out_path:
        Path(out_path).write_text(out, encoding="utf-8")
        print(f"Exported {entry['displayName']} to {out_path}.")
    else:
        print(out)


def next_occurrence(event, reference_date):
    month = event.get("month")
    day = event.get("day")
    if not month or not day:
        return None
    for year in (reference_date.year, reference_date.year + 1):
        if month == 2 and day == 29 and not calendar.isleap(year):
            continue
        try:
            candidate = date(year, month, day)
        except ValueError:
            continue
        if candidate >= reference_date:
            return candidate
    return None


def gather_upcoming_events(store, reference_date, lookahead=0, include_types=None):
    results = []
    people = store.get("people", {})
    for entry in people.values():
        display = entry.get("displayName", "Unknown")
        events = entry.get("events", {})
        for event_type, data in events.items():
            if include_types and event_type not in include_types:
                continue
            occurrence = next_occurrence(data, reference_date)
            if not occurrence:
                continue
            days_until = (occurrence - reference_date).days
            if 0 <= days_until <= lookahead:
                event_year = data.get("year")
                age = None
                if event_year and event_year <= occurrence.year:
                    age = occurrence.year - event_year
                results.append({
                    "person": display,
                    "event_type": event_type,
                    "occurrence": occurrence,
                    "note": data.get("note"),
                    "age": age,
                    "days_until": days_until,
                })
    results.sort(key=lambda e: (e["days_until"], e["person"].lower()))
    return results


def format_reminder_message(events, reference_date, lookahead, fmt="text"):
    if not events:
        return f"No birthday or anniversary reminders for {reference_date.strftime('%B %d, %Y')}"
    if lookahead == 0:
        header = f"People memories reminders for {reference_date.strftime('%B %d, %Y')}:"
    else:
        end_date = reference_date + timedelta(days=lookahead)
        header = (
            f"People memories reminders from {reference_date.strftime('%b %d')}"
            f" through {end_date.strftime('%b %d')}:"
        )
    lines = []
    for event in events:
        date_str = event["occurrence"].strftime("%b %d")
        suffix = ""
        if event["event_type"] == "birthday" and event["age"]:
            suffix = f" (turning {event['age']})"
        note_info = f": {event['note']}" if event['note'] else ""
        lines.append(
            f"- {event['person']} ({event['event_type'].title()}) on {date_str}{suffix}{note_info}"
        )
    if fmt == "message":
        return "\n".join(lines)
    return "\n".join([header] + lines)


def run_reminders(reference_offset=0, lookahead=0, type_filter="all", fmt="text"):
    store = load_store()
    reference_date = datetime.utcnow().date() + timedelta(days=reference_offset)
    types = None if type_filter == "all" else [type_filter]
    events = gather_upcoming_events(store, reference_date, lookahead, types)
    message = format_reminder_message(events, reference_date, lookahead, fmt)
    print(message)


def main():
    parser = argparse.ArgumentParser(description="Store and recall informal notes about people.")
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    remember = subparsers.add_parser("remember", help="Save a note about someone.")
    remember.add_argument("--person", required=True)
    remember.add_argument("--note", required=True)
    remember.add_argument("--source", default="chat")
    remember.add_argument("--event-type", choices=["birthday", "anniversary"], help="Optional event type to associate with this note.")
    remember.add_argument("--event-date", help="Optional event date (natural language) for birthdays or anniversaries.")
    remember.add_argument("--tags", default="", help="Comma-separated keywords.")

    recall_parser = subparsers.add_parser("recall", help="Show latest notes for a person.")
    recall_parser.add_argument("--person", required=True)
    recall_parser.add_argument("--limit", type=int, default=5)

    summarize_parser = subparsers.add_parser("summarize", help="Summarize notes for a person.")
    summarize_parser.add_argument("--person", required=True)

    search_parser = subparsers.add_parser("search", help="Search notes by keyword.")
    search_parser.add_argument("--query", required=True)
    search_parser.add_argument("--limit", type=int, default=5)

    export_parser = subparsers.add_parser("export", help="Export a person’s notes.")
    export_parser.add_argument("--person", required=True)
    export_parser.add_argument("--format", choices=["md", "json"], default="md")
    export_parser.add_argument("--out", help="Optional output file path.")

    list_parser = subparsers.add_parser("list", help="List all people tracked.")

    remind_parser = subparsers.add_parser("reminders", help="List upcoming birthday/anniversary reminders.")
    remind_parser.add_argument("--days", type=int, default=0, help="Days from today to anchor the reminder window.")
    remind_parser.add_argument("--window", type=int, default=0, help="How many days forward (inclusive) to check for events.")
    remind_parser.add_argument("--event-types", choices=["all", "birthday", "anniversary"], default="all", help="Beware: choose a specific event type or all.")
    remind_parser.add_argument("--format", choices=["text", "message"], default="text", help="Output style for the reminder text.")
    args = parser.parse_args()
    if args.cmd == "remember":
        tags = args.tags.split(",") if args.tags else []
        add_note(
            args.person,
            args.note,
            args.source,
            tags,
            event_type=args.event_type,
            event_date=args.event_date,
        )
    elif args.cmd == "recall":
        recall(args.person, args.limit)
    elif args.cmd == "summarize":
        summarize(args.person)
    elif args.cmd == "search":
        search(args.query, args.limit)
    elif args.cmd == "export":
        export_person(args.person, args.format, args.out)
    elif args.cmd == "list":
        list_people()
    elif args.cmd == "reminders":
        run_reminders(
            reference_offset=args.days,
            lookahead=args.window,
            type_filter=args.event_types,
            fmt=args.format,
        )


if __name__ == "__main__":
    main()
```

