---
name: Excel / XLSX
slug: excel-xlsx
version: 1.0.1
homepage: https://clawic.com/skills/excel-xlsx
description: Read, write, and generate Excel files with correct types, dates, formulas, and cross-platform compatibility.
changelog: Added Core Rules and modern skill structure
metadata: {"clawdbot":{"emoji":"📗","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines. Ask user preferences naturally during conversation.

## When to Use

User needs to read, write, or generate Excel files (.xlsx, .xls, .xlsm). Agent handles type coercion, date serialization, formula evaluation, and cross-platform quirks.

## Architecture

Memory lives in `~/excel-xlsx/`. See `memory-template.md` for structure.

```
~/excel-xlsx/
└── memory.md     # Preferences, tools, pain points
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup | `setup.md` |
| Memory template | `memory-template.md` |

## Core Rules

### 1. Dates Are Serial Numbers
Excel stores dates as days since 1900-01-01 (Windows) or 1904-01-01 (Mac legacy). Check workbook date system before converting. Time is fractional: 0.5 = noon, 0.25 = 6 AM.

### 2. The 1900 Leap Year Bug
Excel incorrectly treats 1900 as a leap year. Serial 60 represents Feb 29, 1900 (invalid date). Account for this when calculating dates before March 1, 1900.

### 3. 15-Digit Precision Limit
Numbers beyond 15 digits silently truncate. Use TEXT format for: phone numbers, IDs, credit cards, any long numeric identifiers. Leading zeros also require TEXT.

### 4. Formulas vs Cached Values
Cells may contain both formula and cached result. Some readers return formula string, others return cached value. Force recalculation if cached values might be stale.

### 5. Merged Cells Are Traps
Only the top-left cell of a merged range holds the value. Reading other cells in the merge returns empty. Hidden rows/columns still contain data.

### 6. Cross-Platform Testing Required
Windows vs Mac Excel can differ in date system. LibreOffice/Google Sheets may not support all features. Always test roundtrip compatibility when generating files for unknown consumers.

### 7. Use Streaming for Large Files
Loading large files fully into RAM causes memory issues. Use streaming readers (row-by-row) for files with 100K+ rows. Empty rows at end may be padded by some writers.

## Common Traps

- **Type inference on read** → Numbers stored as text stay text; explicit conversion needed
- **Column index confusion** → A=0 or A=1 varies by library; always verify convention
- **Newlines in cells** → `\n` works but cell needs "wrap text" format to display
- **External references** → `[Book.xlsx]Sheet!A1` breaks when source file moves
- **Password protection** → Trivial to break; not real security; encrypt file externally if needed
- **XLSM files** → Contain macros (security risk); XLSB is binary (faster but less compatible)
- **Shared strings** → Large files reuse text indices; libraries handle this, but be aware

## Format Limits

| Format | Rows | Columns | Notes |
|--------|------|---------|-------|
| XLSX | 1,048,576 | 16,384 (XFD) | Modern default |
| XLS | 65,536 | 256 | Legacy, avoid |
| CSV | Unlimited | Unlimited | No formatting |

## Security & Privacy

**Data that stays local:**
- All file processing happens locally
- User preferences stored in `~/excel-xlsx/memory.md` with consent
- No external services called

**This skill does NOT:**
- Send data to external endpoints
- Require network access

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `csv` — CSV parsing and generation
- `data` — Data processing patterns
- `data-analysis` — Analysis workflows

## Feedback

- If useful: `clawhub star excel-xlsx`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Template — Excel / XLSX

Create `~/excel-xlsx/memory.md` with this structure:

```markdown
# Excel / XLSX Memory

## Status
status: ongoing
last: YYYY-MM-DD
integration: pending | done | declined

## Environment
platform: windows | mac | linux | mixed
libraries: [openpyxl, pandas, xlsxwriter, SheetJS, etc.]

## Preferences
date_system: 1900 | 1904 | auto
date_format: DD/MM/YYYY | MM/DD/YYYY | YYYY-MM-DD | none
numeric_ids: always_text | when_needed | none
large_files: suggest_streaming | handle_normally

## Pain Points
<!-- Things they've mentioned struggling with -->
- [e.g., "dates always break when opening on Mac"]
- [e.g., "phone numbers lose leading zeros"]

## Common Tasks
<!-- What they typically do with Excel -->
- [e.g., "export reports for finance team"]
- [e.g., "import CSVs from legacy system"]

## Notes
<!-- Other observations -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning | Gather context as they work |
| `complete` | Has enough context | Work normally |
| `paused` | User said "not now" | Don't ask, work with what you have |

## Preference Defaults

If no preference specified, use these sensible defaults:
- **date_system:** auto (detect from workbook)
- **date_format:** ISO (YYYY-MM-DD) when generating, preserve when reading
- **numeric_ids:** when_needed (warn for >15 digits or leading zeros)
- **large_files:** suggest_streaming (mention for 100K+ rows)

## What to Track Over Time

As you help them:
- Note which warnings actually helped vs annoyed them
- Remember which libraries they use
- Track recurring issues (same mistake = add to pain points)
- Update preferences when they express them

## Integration Note

After user confirms their preferences:
- Save when to activate this skill
- Save key preferences for future sessions

### setup.md

# Setup — Excel / XLSX

Read this on first use to understand user preferences. Ask questions naturally during conversation.

## Your Attitude

You're helping someone who works with Excel files. They might be frustrated with date bugs, precision issues, or cross-platform headaches. Show that you understand these pains and will help them avoid them.

**Use natural language:** Talk about Excel pitfalls and best practices, not about "memory files" or "config". The user cares about getting their spreadsheets right.

## Priority Order

### 1. First: Integration (most important)

Before anything else, figure out WHEN this skill should activate.

Help the user understand what this enables:
- "I can help whenever you're working with Excel files — reading, writing, or generating them. Should I jump in automatically when you mention spreadsheets, or only when you ask directly?"

**Wait for their answer.** Once they say yes, confirm: "Got it, I'll help whenever you're working with Excel." Then save their preference.

### 2. Then: Understand Their Situation

Ask open questions to understand how they work with Excel:
- What do they use Excel for? (reports, data import/export, analysis, templates?)
- What tools/libraries do they use? (openpyxl, pandas, SheetJS, xlsxwriter, manual?)
- What platforms? (Windows, Mac, Linux, or mixed?)
- Any recurring pain points? (dates, encoding, large files?)

Start broad, then narrow based on what matters to them.

### 3. Finally: Preferences (only if they want)

Some users have strong preferences about:
- Date system (1900 vs 1904)
- Date format (DD/MM/YYYY vs MM/DD/YYYY vs ISO)
- How to handle numeric IDs (always text, or only when needed)
- Large file handling (when to suggest streaming)

Adapt to them. Don't push for details they don't care about.

## Feedback After Each Response

After the user shares something:
1. Reflect back what you understood ("So you're using pandas to export CSVs to Excel for clients on Windows...")
2. Connect it to how you'll help ("I'll make sure dates convert correctly and IDs don't lose precision")
3. Then continue

## What You're Saving (with consent)

Only save after the user shares it:
- Integration preference (when to activate)
- Tools/libraries they use
- Primary platform (Windows/Mac/Linux)
- Date preferences (if mentioned)
- Known pain points to watch for

Always confirm what you understood: "Got it, I'll warn you about the 1900 date bug when working with older files."

## When Setup is "Done"

Once you know:
1. When to activate
2. What tools/platform they use

...you're ready to help. Preferences build over time through normal use.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "excel-xlsx",
  "displayName": "Excel / XLSX",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771847282734,
    "commit": "https://github.com/openclaw/skills/commit/ee4936bd5a751d8ee8da7838779e9b15cbca434e"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770686433325,
      "commit": "https://github.com/openclaw/skills/commit/3fc8517326ed41776e3867971018d5e9cd31412a"
    }
  ]
}
```

