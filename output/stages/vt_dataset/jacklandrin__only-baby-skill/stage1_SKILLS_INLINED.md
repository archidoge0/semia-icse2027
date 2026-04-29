---
name: only-baby-skills
description: Analyze contraction JSON and baby log JSON to assess mum's labour/contraction situation and baby's feeding and diaper status. Use when the user provides (or references) contractions_*.json and babyLogs_*.json files and wants to know if mum is safe and baby is healthy, or asks for a summary of contractions, feeding, or diaper changes.
---

# Analyze Mum & Baby Logs

Analyze two JSON data sources to produce a safety and health summary: **mum's contraction situation** and **baby's milk feeding and diaper change status**. Always end with a clear verdict and any recommendations.

## When to Use

- User provides or references contraction and baby log JSON files (e.g. `contractions_*.json`, `babyLogs_*.json`).
- User asks whether mum is safe, baby is healthy, or for a summary of contractions / feeding / diapers.

## Input Files

1. **Contractions JSON** – Array of objects with `id`, `startTime`, `endTime` (ISO 8601).
2. **Baby logs JSON** – Object with `babyLog` (array of entries) and `birthday` (ISO 8601). Each entry has `id`, `timestamp`, `type`, and type-specific details:
   - `type === "feeding"`: `feedingDetails.volumeML` (number, mL).
   - `type === "diaper"`: `diaperDetails.hasPee`, `diaperDetails.hasPoo` (booleans).
   - `type === "breastFeeding"`: `breastFeedingDetails.durationSeconds` (number).

See [references/schemas-and-thresholds.md](references/schemas-and-thresholds.md) for exact schemas and health/safety thresholds.

## Workflow

### 1. Load and parse both JSON files

- Resolve file paths from user message or workspace (e.g. Downloads, project paths).
- Parse contractions as an array; baby data as object with `babyLog` and `birthday`.

### 2. Analyze contractions

- Sort contractions by `startTime` (ascending = chronological).
- For each contraction compute **duration** = `endTime - startTime` (in seconds/minutes).
- Compute **interval** = time from previous contraction's `endTime` to current `startTime` (minutes). For the first contraction, interval is N/A.
- Summarize: count, time range of data, typical duration, typical interval, and any pattern (e.g. regular vs irregular).
- Apply safety rules from [references/schemas-and-thresholds.md](references/schemas-and-thresholds.md) (e.g. 5-1-1 rule, when to seek care).

### 3. Analyze baby logs

- From `birthday` and latest log timestamp, compute **baby's age** (e.g. days or weeks).
- Split `babyLog` by `type`: **feeding**, **diaper**, and **breastFeeding**.
- **Feeding** (bottle/expressed): extract `feedingDetails.volumeML` and `timestamp`. Compute total volume and feed count over last 24 h (and optionally last 48 h). Compute average volume per feed, average volume per hour (total mL / hours in window), and approximate interval between feeds.
- **BreastFeeding**: extract `breastFeedingDetails.durationSeconds` and `timestamp`. Compute session count and total duration (e.g. total minutes) over last 24 h (and optionally last 48 h). Optionally report average session length.
- **Diaper**: count wet (`diaperDetails.hasPee`), dirty (`diaperDetails.hasPoo`), and both. Compute counts over last 24 h (and optionally last 48 h).
- Compare to age-appropriate thresholds in [references/schemas-and-thresholds.md](references/schemas-and-thresholds.md) (feeds/sessions per day, wet/dirty diaper expectations).

### 4. Produce report and verdict

Output:

1. **Mum – Contraction summary**  
   Count, date range, duration/interval stats, pattern. Then: **Mum safe?** (Yes / Monitor / Seek care) with short reason and any next step (e.g. "Continue timing; if 5-1-1, go to hospital").

2. **Baby – Feeding & diaper summary**  
   Age; bottle feeds in last 24 h (count + total mL); breastfeeding sessions in last 24 h (count + total duration if present); diapers in last 24 h (wet/dirty). Then: **Baby healthy?** (Yes / Monitor / Concern) with short reason and any recommendation (e.g. "Ensure 8+ feeds and 6+ wet diapers per day").

3. **Caveat**  
   One line: this is not medical advice; when in doubt, contact a midwife, OB, or paediatrician.

## Output format

Use clear headings and bullet points. Lead with the two verdicts (mum safe? baby healthy?) then expand with numbers and brief reasoning. Keep the report scannable and under one screen where possible.

## [Additional Markdown]

### references/schemas-and-thresholds.md

# Data Schemas and Health/Safety Thresholds

## Contractions JSON schema

- **Root**: array of objects.
- **Each object**:
  - `id`: string (UUID).
  - `startTime`: string, ISO 8601 (e.g. `2026-01-30T19:09:20Z`).
  - `endTime`: string, ISO 8601.

**Derived**:
- **Duration** = `endTime - startTime` (seconds or minutes).
- **Interval** = time from previous contraction's `endTime` to this contraction's `startTime` (minutes). First contraction has no interval.

Sort by `startTime` ascending for chronological analysis.

---

## Baby logs JSON schema

- **Root**: object.
  - `birthday`: string, ISO 8601 (baby's date of birth).
  - `babyLog`: array of log entries.
- **Each entry**:
  - `id`: string (UUID).
  - `timestamp`: string, ISO 8601.
  - `type`: `"feeding"`, `"diaper"`, or `"breastFeeding"`.
  - If `type === "feeding"`: `feedingDetails.volumeML` (number, mL).
  - If `type === "diaper"`: `diaperDetails.hasPee` (boolean), `diaperDetails.hasPoo` (boolean).
  - If `type === "breastFeeding"`: `breastFeedingDetails.durationSeconds` (number).

**Derived**:
- **Baby age** = (latest log date or "now") − `birthday` (days or weeks).
- **Last 24 h** = entries with `timestamp` in the 24 hours before the latest entry (or current time).

---

## Mum – Contraction safety thresholds

- **5-1-1 rule (often "go to hospital")**: Contractions **5** minutes apart (or less), lasting **1** minute (or more), for **1** hour or more. → **Seek care / go to hospital**.
- **Regular and progressing**: Intervals shortening and/or duration lengthening over time → **Monitor closely**; consider calling midwife/OB.
- **Irregular, infrequent, or short**: e.g. >5 min apart, <45 s duration, not regular → often **Braxton Hicks** or early labour; **mum likely safe**, continue timing.
- **Very frequent** (e.g. <2 min apart) and strong → **Seek care**.
- **Any concern** (bleeding, waters broken, reduced movement, pain, distress) → **Seek care** regardless of contraction pattern.

**Verdict wording**:
- **Mum safe**: Pattern not suggestive of active labour requiring immediate care; continue monitoring.
- **Monitor**: Pattern could be early/active labour; time contractions and consider calling provider.
- **Seek care**: 5-1-1 or other red flags; go to hospital or call midwife/OB.

---

## Baby – Feeding and diaper thresholds (newborn / early weeks)

Approximate guidelines (adjust for paediatrician advice and individual baby):

### Feeding (bottle / expressed milk, volume in mL)

- **Frequency**: ~8–12 feeds per 24 h for newborns; can be every 2–3 h.
- **Volume (rough)**:
  - Day 1: ~5–10 mL per feed.
  - First week: increase to ~30–60 mL per feed.
  - By ~1 month: ~80–120 mL per feed, ~8+ feeds per day.
- **Red flags**: Very low total volume in 24 h, very long gaps (>4 h) without feed, or refusal to feed → **Concern / discuss with paediatrician**.

### Breastfeeding (sessions, duration in seconds)

- **Sessions**: Count entries with `type === "breastFeeding"`; report count and total duration (e.g. total minutes = sum of `durationSeconds` / 60) over last 24 h.
- **Typical**: Newborns often feed 8–12+ times per 24 h; session length varies (e.g. 10–40+ minutes). Combined bottle + breastfeeding count toward overall feed frequency.
- **Red flags**: Very few sessions in 24 h, or very short total duration with signs of poor transfer → **Monitor / discuss with lactation support or paediatrician**.

### Diapers

- **Wet (hasPee)**: At least **6+ wet diapers per 24 h** once milk is established (by ~day 5). Fewer may suggest low intake or dehydration.
- **Dirty (hasPoo)**: Variable; several per day is common in early weeks; some babies less often. No poo for many days in a newborn can be a concern.
- **Red flags**: Few wet diapers, no poo for extended time, or very dry nappies → **Concern / discuss with paediatrician**.

**Verdict wording**:
- **Baby healthy**: Feeds and wet/dirty diaper counts in expected range for age; no red flags.
- **Monitor**: Slightly low/high feeds or diapers; suggest tracking and next feed/diaper check.
- **Concern**: Low intake, few wet diapers, or other red flags; recommend contacting paediatrician or health visitor.

---

## Caveat

These thresholds are for **supporting a structured summary**, not for medical diagnosis or treatment. Always advise: when in doubt, contact a midwife, OB, or paediatrician.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jacklandrin",
  "slug": "only-baby-skill",
  "displayName": "OnlyBaby",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770380039166,
    "commit": "https://github.com/openclaw/skills/commit/4e45892ad376804f12ef60c21b4cea52caf18dfe"
  },
  "history": []
}
```

