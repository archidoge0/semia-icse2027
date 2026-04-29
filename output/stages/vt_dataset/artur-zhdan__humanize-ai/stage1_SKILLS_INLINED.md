---
name: humanize-ai
description: Humanize AI content by detecting and auto-fixing AI generated content. Humanize AI text using Python scripts. Scans for AI vocabulary, puffery, chatbot artifacts, and auto-replaces filler phrases. Use when you want to analyze text in AI detector and bypass it in future, batch-process files, run automated cleanup, or get a report before manual humanizing.
allowed-tools:
  - Read
  - Write
  - StrReplace
  - Shell
  - Glob
---

# Humanize CLI

Command-line tools for detecting and auto-fixing AI writing patterns.

## Scripts

### analyze.py — Detect AI Patterns

Scans text and reports AI vocabulary, puffery, chatbot artifacts, and auto-replaceable phrases.

```bash
# Analyze a file
python scripts/analyze.py input.txt

# Analyze from stdin
echo "This serves as a testament to our commitment" | python scripts/analyze.py

# JSON output for programmatic use
python scripts/analyze.py input.txt --json
```

**Output example:**
```
==================================================
AI PATTERN ANALYSIS - 5 issues found
==================================================

AI VOCABULARY:
  • testament: 1x
  • crucial: 2x

AUTO-REPLACEABLE:
  • "serves as" → "is": 1x
  • "in order to" → "to": 1x
```

---

### humanize.py — Auto-Replace Patterns

Performs automatic replacements for common AI-isms.

```bash
# Humanize and print to stdout
python scripts/humanize.py input.txt

# Write to output file
python scripts/humanize.py input.txt -o output.txt

# Include em dash replacement
python scripts/humanize.py input.txt --fix-dashes

# Quiet mode (no change log)
python scripts/humanize.py input.txt -q
```

**What it fixes automatically:**
- Filler phrases: "in order to" → "to", "due to the fact that" → "because"
- Copula avoidance: "serves as" → "is", "boasts" → "has"
- Sentence starters: removes "Additionally,", "Furthermore,", "Moreover,"
- Curly quotes → straight quotes
- Chatbot artifacts: removes "I hope this helps", "Let me know if", etc.

---

## Workflow

1. **Analyze first** to see what needs fixing:
   ```bash
   python scripts/analyze.py document.txt
   ```

2. **Auto-fix** safe replacements:
   ```bash
   python scripts/humanize.py document.txt -o document_clean.txt
   ```

3. **Manual review** for AI vocabulary and puffery flagged by analyze (these require human judgment)

4. **Re-analyze** to confirm improvements:
   ```bash
   python scripts/analyze.py document_clean.txt
   ```

---

## Customizing Patterns

Edit `scripts/patterns.json` to add/remove:
- `ai_words` — vocabulary that flags but doesn't auto-replace
- `puffery` — promotional language to flag
- `replacements` — phrase → replacement mappings (empty string = delete)
- `chatbot_artifacts` — phrases to auto-remove
- `hedging_phrases` — excessive hedging to flag

---

## Batch Processing

Process multiple files:

```bash
# Analyze all markdown files
for f in *.md; do
  echo "=== $f ===" 
  python scripts/analyze.py "$f"
done

# Humanize all txt files in place
for f in *.txt; do
  python scripts/humanize.py "$f" -o "$f.tmp" && mv "$f.tmp" "$f"
done
```

---

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "artur-zhdan",
  "slug": "humanize-ai",
  "displayName": "Humanize AI",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769987151005,
    "commit": "https://github.com/clawdbot/skills/commit/ffd6cccbdf2855021b0f5db2d07ed0082d75b816"
  },
  "history": []
}
```

### scripts/analyze.py

```python
#!/usr/bin/env python3
"""Analyze text for AI writing patterns."""
import argparse, json, re, sys
from pathlib import Path
from collections import Counter

SCRIPT_DIR = Path(__file__).parent
PATTERNS = json.loads((SCRIPT_DIR / "patterns.json").read_text())

def find_matches(text: str, patterns: list[str]) -> list[tuple[str, int]]:
    matches = []
    text_lower = text.lower()
    for p in patterns:
        count = text_lower.count(p.lower())
        if count > 0:
            matches.append((p, count))
    return sorted(matches, key=lambda x: -x[1])

def count_em_dashes(text: str) -> int:
    return text.count("—") + text.count("--")

def count_curly_quotes(text: str) -> int:
    return len(re.findall(r'[""]', text))

def analyze(text: str) -> dict:
    results = {
        "ai_words": find_matches(text, PATTERNS["ai_words"]),
        "puffery": find_matches(text, PATTERNS["puffery"]),
        "chatbot_artifacts": find_matches(text, PATTERNS["chatbot_artifacts"]),
        "hedging": find_matches(text, PATTERNS["hedging_phrases"]),
        "em_dashes": count_em_dashes(text),
        "curly_quotes": count_curly_quotes(text),
        "replaceable": [(k, text.lower().count(k.lower())) 
                        for k, v in PATTERNS["replacements"].items() 
                        if k.lower() in text.lower()],
    }
    results["total_issues"] = (
        sum(c for _, c in results["ai_words"]) +
        sum(c for _, c in results["puffery"]) +
        sum(c for _, c in results["chatbot_artifacts"]) +
        sum(c for _, c in results["hedging"]) +
        results["em_dashes"] +
        results["curly_quotes"] +
        sum(c for _, c in results["replaceable"])
    )
    return results

def print_report(results: dict):
    print(f"\n{'='*50}")
    print(f"AI PATTERN ANALYSIS - {results['total_issues']} issues found")
    print(f"{'='*50}\n")
    
    if results["ai_words"]:
        print("AI VOCABULARY:")
        for word, count in results["ai_words"]:
            print(f"  • {word}: {count}x")
        print()
    
    if results["puffery"]:
        print("PUFFERY/PROMOTIONAL:")
        for word, count in results["puffery"]:
            print(f"  • {word}: {count}x")
        print()
    
    if results["chatbot_artifacts"]:
        print("CHATBOT ARTIFACTS:")
        for phrase, count in results["chatbot_artifacts"]:
            print(f"  • \"{phrase}\": {count}x")
        print()
    
    if results["hedging"]:
        print("EXCESSIVE HEDGING:")
        for phrase, count in results["hedging"]:
            print(f"  • \"{phrase}\": {count}x")
        print()
    
    if results["replaceable"]:
        print("AUTO-REPLACEABLE:")
        for phrase, count in results["replaceable"]:
            repl = PATTERNS["replacements"][phrase]
            arrow = f" → \"{repl}\"" if repl else " → (remove)"
            print(f"  • \"{phrase}\"{arrow}: {count}x")
        print()
    
    if results["em_dashes"] > 2:
        print(f"EM DASHES: {results['em_dashes']} (consider reducing)\n")
    
    if results["curly_quotes"]:
        print(f"CURLY QUOTES: {results['curly_quotes']} (replace with straight quotes)\n")
    
    if results["total_issues"] == 0:
        print("✓ No obvious AI patterns detected.\n")

def main():
    parser = argparse.ArgumentParser(description="Analyze text for AI patterns")
    parser.add_argument("input", nargs="?", help="Input file (or stdin)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()
    
    if args.input:
        text = Path(args.input).read_text()
    else:
        text = sys.stdin.read()
    
    results = analyze(text)
    
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_report(results)

if __name__ == "__main__":
    main()
```

### scripts/humanize.py

```python
#!/usr/bin/env python3
"""Auto-replace common AI patterns in text."""
import argparse, json, re, sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
PATTERNS = json.loads((SCRIPT_DIR / "patterns.json").read_text())

def replace_phrases(text: str) -> tuple[str, list[str]]:
    changes = []
    for old, new in PATTERNS["replacements"].items():
        if " " in old or old.endswith(","):
            pattern = re.compile(re.escape(old), re.IGNORECASE)
        else:
            pattern = re.compile(r"\b" + re.escape(old) + r"\b", re.IGNORECASE)
        matches = pattern.findall(text)
        if matches:
            if new:
                changes.append(f'"{old}" → "{new}" ({len(matches)}x)')
            else:
                changes.append(f'"{old}" → (removed) ({len(matches)}x)')
            text = pattern.sub(new, text)
    return text, changes

def fix_curly_quotes(text: str) -> tuple[str, bool]:
    original = text
    text = text.replace(""", '"').replace(""", '"')
    text = text.replace("'", "'").replace("'", "'")
    return text, text != original

def remove_chatbot_artifacts(text: str) -> tuple[str, list[str]]:
    changes = []
    for artifact in PATTERNS["chatbot_artifacts"]:
        pattern = re.compile(r"[^.!?\n]*" + re.escape(artifact) + r"[^.!?\n]*[.!?]?\s*", re.IGNORECASE)
        if pattern.search(text):
            changes.append(f'Removed sentence with "{artifact}"')
            text = pattern.sub("", text)
    return text, changes

def reduce_em_dashes(text: str) -> tuple[str, int]:
    count = text.count("—")
    text = re.sub(r"\s*—\s*", ", ", text)
    text = text.replace("--", ", ")
    return text, count

def clean_whitespace(text: str) -> str:
    text = re.sub(r" +", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"^\s+", "", text, flags=re.MULTILINE)
    return text.strip()

def fix_capitalization(text: str) -> str:
    text = re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), text)
    text = re.sub(r"^\s*([a-z])", lambda m: m.group(1).upper(), text)
    return text

def humanize(text: str, fix_dashes: bool = False, remove_artifacts: bool = True) -> tuple[str, list[str]]:
    all_changes = []
    
    text, changes = replace_phrases(text)
    all_changes.extend(changes)
    
    text, fixed = fix_curly_quotes(text)
    if fixed:
        all_changes.append("Fixed curly quotes → straight quotes")
    
    if remove_artifacts:
        text, changes = remove_chatbot_artifacts(text)
        all_changes.extend(changes)
    
    if fix_dashes:
        text, count = reduce_em_dashes(text)
        if count:
            all_changes.append(f"Replaced {count} em dashes with commas")
    
    text = clean_whitespace(text)
    text = fix_capitalization(text)
    
    return text, all_changes

def main():
    parser = argparse.ArgumentParser(description="Auto-humanize text")
    parser.add_argument("input", nargs="?", help="Input file (or stdin)")
    parser.add_argument("-o", "--output", help="Output file (default: stdout)")
    parser.add_argument("--fix-dashes", action="store_true", help="Replace em dashes with commas")
    parser.add_argument("--keep-artifacts", action="store_true", help="Don't remove chatbot artifacts")
    parser.add_argument("--quiet", "-q", action="store_true", help="Only output result, no changes log")
    args = parser.parse_args()
    
    if args.input:
        text = Path(args.input).read_text()
    else:
        text = sys.stdin.read()
    
    result, changes = humanize(
        text, 
        fix_dashes=args.fix_dashes,
        remove_artifacts=not args.keep_artifacts
    )
    
    if not args.quiet and changes:
        print("CHANGES MADE:", file=sys.stderr)
        for c in changes:
            print(f"  • {c}", file=sys.stderr)
        print(file=sys.stderr)
    
    if args.output:
        Path(args.output).write_text(result)
        if not args.quiet:
            print(f"Written to {args.output}", file=sys.stderr)
    else:
        print(result)

if __name__ == "__main__":
    main()
```

### scripts/patterns.json

```json
{
  "ai_words": [
    "additionally", "crucial", "delve", "emphasizing", "enduring",
    "enhance", "fostering", "garner", "furthermore", "intricate",
    "intricacies", "landscape", "pivotal", "showcase", "showcasing",
    "tapestry", "testament", "underscore", "underscores", "vibrant",
    "interplay", "multifaceted", "nuanced", "paradigm", "synergy"
  ],
  "puffery": [
    "groundbreaking", "renowned", "stunning", "breathtaking",
    "nestled", "bustling", "vital", "rich cultural heritage",
    "natural beauty", "indelible mark", "pivotal moment"
  ],
  "replacements": {
    "in order to": "to",
    "due to the fact that": "because",
    "at this point in time": "now",
    "has the ability to": "can",
    "it is important to note that": "",
    "it should be noted that": "",
    "serves as": "is",
    "stands as": "is",
    "boasts a": "has a",
    "boasts an": "has an",
    "boasts": "has",
    "utilize": "use",
    "utilizes": "uses",
    "utilizing": "using",
    "leverage": "use",
    "leverages": "uses",
    "leveraging": "using",
    "facilitate": "help",
    "facilitates": "helps",
    "implement": "add",
    "implements": "adds",
    "Additionally,": "",
    "Furthermore,": "",
    "Moreover,": ""
  },
  "chatbot_artifacts": [
    "I hope this helps",
    "Let me know if",
    "Would you like me to",
    "Great question",
    "Excellent question",
    "You're absolutely right",
    "That's a great point",
    "Certainly!",
    "Of course!",
    "Happy to help"
  ],
  "hedging_phrases": [
    "it could potentially",
    "it might possibly",
    "arguably",
    "it could be argued that",
    "some would say",
    "in some ways"
  ]
}
```

