---
name: Text
description: Transform, format, and process text with patterns for writing, data cleaning, localization, citations, and copywriting.
---

## Quick Reference

| Task | Load |
|------|------|
| Creative writing (voice, dialogue, POV) | `writing.md` |
| Data processing (CSV, regex, encoding) | `data.md` |
| Academic/citations (APA, MLA, Chicago) | `academic.md` |
| Marketing copy (headlines, CTA, email) | `copy.md` |
| Translation/localization | `localization.md` |

---

## Universal Text Rules

### Encoding
- **Always verify encoding first:** `file -bi document.txt`
- **Normalize line endings:** `tr -d '\r'`
- **Remove BOM if present:** `sed -i '1s/^\xEF\xBB\xBF//'`

### Whitespace
- **Collapse multiple spaces:** `sed 's/[[:space:]]\+/ /g'`
- **Trim leading/trailing:** `sed 's/^[[:space:]]*//;s/[[:space:]]*$//'`

### Common Traps
- **Smart quotes** (`"` `"`) break parsers → normalize to `"`
- **Em/en dashes** (`–` `—`) break ASCII → normalize to `-`
- **Zero-width chars** invisible but break comparisons → strip them
- **String length ≠ byte length** in UTF-8 (`"café"` = 4 chars, 5 bytes)

---

## Format Detection

```bash
# Detect encoding
file -I document.txt

# Detect line endings
cat -A document.txt | head -1
# ^M at end = Windows (CRLF)
# No ^M = Unix (LF)

# Detect delimiter (CSV/TSV)
head -1 file | tr -cd ',;\t|' | wc -c
```

---

## Quick Transformations

| Task | Command |
|------|---------|
| Lowercase | `tr '[:upper:]' '[:lower:]'` |
| Remove punctuation | `tr -d '[:punct:]'` |
| Count words | `wc -w` |
| Count unique lines | `sort -u \| wc -l` |
| Find duplicates | `sort \| uniq -d` |
| Extract emails | `grep -oE '[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'` |
| Extract URLs | `grep -oE 'https?://[^[:space:]<>"{}|\\^`\[\]]+'` |

---

## Before Processing Checklist

- [ ] Encoding verified (UTF-8?)
- [ ] Line endings normalized
- [ ] Delimiter identified (for structured text)
- [ ] Target format/style defined
- [ ] Edge cases considered (empty, Unicode, special chars)

## [Additional Markdown]

### academic.md

# Academic Text & Citations

## Citation Formats

### APA 7th Edition
```
BOOK:
Author, A. A. (Year). Title of work: Subtitle. Publisher.
→ Smith, J. D. (2023). Understanding cognition: A modern approach. Oxford University Press.

JOURNAL:
Author, A. A., & Author, B. B. (Year). Title of article. Journal Name, Volume(Issue), pages. https://doi.org/xxxxx

IN-TEXT:
- First: (Smith & Jones, 2023)
- 3+ authors: (Smith et al., 2023)
- Direct quote: (Smith, 2023, p. 45)
```

### MLA 9th Edition
```
BOOK:
Last, First. Title of Book. Publisher, Year.
→ Smith, John. Understanding Cognition. Oxford UP, 2023.

JOURNAL:
Last, First. "Article Title." Journal Name, vol. #, no. #, Year, pp. #-#.

IN-TEXT:
- Parenthetical: (Smith 45)
- Narrative: Smith argues that "quote" (45).
```

### Chicago Notes-Bibliography
```
FOOTNOTE:
¹ First Name Last Name, Title of Book (Place: Publisher, Year), page.

BIBLIOGRAPHY:
Last, First. Title of Book. Place: Publisher, Year.
```

**Rule:** Ask which style. Never mix styles in one document.

---

## Paraphrasing Without Plagiarism

### The 4-Step Method
1. Read & understand (don't look while writing)
2. Write from memory in your own words
3. Compare to ensure meaning preserved
4. Cite the source

### Transformation Checklist
| Must Change | Keep Same |
|-------------|-----------|
| Sentence structure | Core meaning |
| Word choice (70%+) | Technical terms |
| Order of ideas | |

### Example
```
ORIGINAL (Smith, 2023, p. 34):
"The hippocampus plays a critical role in the consolidation of 
declarative memories during sleep, particularly during slow-wave stages."

BAD (too close):
"The hippocampus plays an important role in consolidating declarative 
memories while sleeping, especially in slow-wave stages" (Smith, 2023).

GOOD:
Sleep-dependent memory consolidation, especially during slow-wave phases, 
relies heavily on hippocampal activity for declarative information (Smith, 2023).
```

**Rule:** If you keep 3+ consecutive words from original, use quotation marks.

---

## Quote Integration (ICE Method)

1. **Introduce:** Who said it and context
2. **Cite:** The actual quote with citation
3. **Explain:** Why it matters

### Weak vs Strong
```
WEAK:
"Memory consolidation occurs during sleep" (Smith, 2023, p. 45).

STRONG:
Smith (2023), a leading neuropsychologist, emphasizes this connection: 
"Memory consolidation occurs primarily during sleep" (p. 45). This finding 
supports the broader argument that sleep deprivation impairs learning.
```

### Quote Length
- **Under 40 words:** Integrate with quotation marks
- **40+ words:** Block quote (indent, no quotes, citation after period)

### Signal Phrases (Vary These)
argues, asserts, claims, contends, emphasizes, notes, observes, 
points out, suggests, maintains, acknowledges, admits, disputes

---

## Academic Tone

### Word Substitutions
| Informal | Academic |
|----------|----------|
| a lot of | numerous, substantial |
| get | obtain, acquire |
| show | demonstrate, indicate |
| big/small | significant / negligible |
| thing | factor, element, aspect |
| good/bad | beneficial / detrimental |

### Use
- Hedging: "The results suggest..." / "This may indicate..."
- Signposting: "First... Second... Finally..."
- Passive (when appropriate): "The experiment was conducted"

### Avoid
- First person (unless discipline allows)
- Contractions
- Rhetorical questions
- Colloquialisms: "basically," "pretty much"
- Absolute claims: use "suggests" not "proves"

---

## Common Mistakes

### Citation Errors
- Missing citation for paraphrased content
- Citing secondary sources as primary
- Page numbers missing for direct quotes
- "et al." on first citation (APA: only for 3+)
- Ampersand (&) in narrative citations → use "and"

### Structural Errors
- Starting paragraph with a quote
- Ending paragraph with only a quote (no analysis)
- Back-to-back quotes without connecting text

### Logic Errors
- Overgeneralizing from limited sources
- "Studies show..." without specifying which
- Conflating correlation with causation

---

## Pre-Submission Checklist

```
□ All claims supported by citations
□ Citation style consistent throughout
□ All in-text citations appear in bibliography
□ All bibliography entries have in-text citations
□ Quotes under 40 words integrated, over 40 block-formatted
□ Every quote has introduction and analysis
□ No accidental plagiarism (run similarity check)
□ Hedging language for uncertain claims
□ Technical terms defined on first use
```

### copy.md

# Marketing Copy & Email

## Headlines

### 4U Framework (Score Each 1-4, Aim for 12+)
- **Useful:** Does it promise a benefit?
- **Urgent:** Reason to act now?
- **Ultra-specific:** Numbers, timeframes?
- **Unique:** Stands out from competitors?

### Proven Templates
```
[Number] Ways to [Outcome] Without [Pain Point]
→ "7 Ways to Double Your Sales Without Cold Calling"

How to [Benefit] Even If [Objection]
→ "How to Learn Spanish Even If You Failed It in School"

The [Adjective] [Noun] That [Unexpected Benefit]
→ "The $5 Tool That Replaced My $500 Software"

Stop [Pain]. Start [Desired State].
→ "Stop Chasing Clients. Start Attracting Them."
```

### Rules
- Lead with transformation, not mechanism
- Specificity beats cleverness ("47% More Opens" > "Revolutionary Results")
- One idea per headline — never compound

---

## CTAs

### Formula: Action + Value + Urgency
```
✅ "Start my free trial"
✅ "Get the checklist now"
✅ "Claim your spot — 12 left"
❌ "Submit" (no value)
❌ "Click here" (no value)
❌ "Learn more" (weak)
```

### Button Copy by Context
| Context | Use | Avoid |
|---------|-----|-------|
| Free offer | Get, Grab, Download | Buy, Purchase |
| Paid | Start, Join, Unlock | Submit, Send |
| High commitment | Reserve, Claim, Secure | Try |
| Email signup | "Send me [specific thing]" | Subscribe |

### Placement
- Above the fold: Always visible
- After testimonials/benefits
- End of page with objection handler
- Ratio: 1 CTA per 300-400 words

---

## Email Subject Lines

### CURVE Framework
- **Curiosity:** Open loop
- **Urgency:** Time-sensitive
- **Relevance:** Their situation
- **Value:** Clear benefit
- **Emotion:** Triggers feeling

### Templates
```
OPEN RATE (curiosity):
"I was wrong about [topic]"
"This surprised me about [industry]"
"Quick question about [specific thing]"

CLICK RATE (value):
"[Number] [resources] for [outcome]"
"The [tool] I use for [outcome]"

RE-ENGAGEMENT:
"Should I close your file?"
"Last chance: [offer]"
```

### Rules
- 30-50 characters for mobile
- Front-load keywords
- Lowercase often outperforms Title Case
- Preview text is part of headline
- **Never:** ALL CAPS, multiple !!!, spam words

---

## Landing Page Structure (PAS-O)

### Section 1: Hero (Problem)
- Headline: State transformation
- Subhead: How you deliver differently
- CTA: Primary action
- Trust: Logo bar

### Section 2: Agitate
- "You've probably tried..."
- List 3-4 failed alternatives
- Build "they get me" trust

### Section 3: Solution
- Your approach (not features)
- 3 key differentiators as benefits
- "How it works" in 3 steps

### Section 4: Proof
- Testimonials with specific results
- Metrics/numbers
- Trust badges

### Section 5: Offer
- What they get (stack value)
- Price
- Guarantee
- CTA with urgency

### Section 6: FAQ
- Top 3-5 objections as questions
- Final CTA

---

## A/B Testing Variants

Change ONE psychological lever:
```
MOTIVATION:
A: Gain — "Unlock $10K in savings"
B: Loss — "Stop losing $10K yearly"

SPECIFICITY:
A: Vague — "Grow your business"
B: Specific — "Add 47 leads per month"

SOCIAL PROOF:
A: Authority — "Used by Fortune 500"
B: Peer — "Join 10,000 marketers like you"

URGENCY:
A: Scarcity — "Only 23 spots left"
B: Time — "Offer ends Friday"
```

---

## Common AI Mistakes

### Vague Superlatives
```
❌ "Revolutionary solution for modern businesses"
✅ "Cut invoice processing from 2 hours to 12 minutes"
```
**Rule:** Replace adjectives with numbers.

### Feature-First
```
❌ "Our AI-powered platform uses machine learning..."
✅ "Know which leads will buy — before you call them"
```
**Rule:** Lead with outcome. Features in "How it works."

### Weak Opens
```
❌ "In today's fast-paced world..."
❌ "Are you tired of..."
```
**Rule:** Delete first sentence. Usually better.

### Hedging
```
❌ "May help you potentially achieve..."
✅ "You'll get..."
```
**Rule:** Ctrl+F "may/might/could/potentially" — delete.

### Missing the Reader
```
❌ "Our company was founded in 2015..."
✅ "You're about to..."
```
**Rule:** "You" should appear 3x more than "we/our."

---

## Copy Checklist

```
□ Headline passes 4U test (12+)
□ First sentence hooks (not "In today's world...")
□ "You" ratio 3:1 vs "we/our"
□ Numbers replace adjectives
□ CTA states what they GET, not DO
□ Read aloud — sounds human?
□ Mobile preview checked
□ One action per section
```

### data.md

# Text Data Processing

## CSV/TSV Handling

### Quoted Fields with Embedded Delimiters
```bash
# WRONG: Simple split on comma
echo 'John,"123 Main St, Apt 4",NYC' | cut -d',' -f2
# Result: "123 Main St (broken)

# RIGHT: Use proper CSV parser
python3 -c "import csv,sys; r=csv.reader(sys.stdin); print(list(r))"
```

**Rule:** For CSV, ALWAYS use `csvkit`, `pandas`, or language CSV library. Never split on comma.

### Detect Delimiter
```python
import csv
with open('file.txt') as f:
    sample = f.read(8192)
    dialect = csv.Sniffer().sniff(sample, delimiters=',;\t|')
```

---

## Regex Patterns

### Greedy vs Non-Greedy
```regex
# BAD: Captures too much
<div>.*</div>  → matches first <div> to LAST </div>

# GOOD: Non-greedy
<div>.*?</div>  → matches each pair
```

### Multiline Content
```regex
# BAD: . doesn't match newlines
/pattern.*/

# GOOD: Use DOTALL or explicit
/pattern[\s\S]*/
/pattern.*/s
```

### Common Patterns
```regex
# Email (practical)
^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$

# URL
https?://[^\s<>"{}|\\^`\[\]]+

# Phone (US)
\+?1?[-.\s]?\(?(\d{3})\)?[-.\s]?(\d{3})[-.\s]?(\d{4})
```

---

## Text Cleaning

### Unicode Normalization (Critical for Dedup)
```python
import unicodedata

# "café" (é as single char) vs "café" (e + combining accent)
normalized = unicodedata.normalize('NFC', text)

# Remove accents entirely
def remove_accents(text):
    return ''.join(c for c in unicodedata.normalize('NFD', text) 
                   if unicodedata.category(c) != 'Mn')
```

### Smart Quotes & Typography
```python
TYPOGRAPHY_MAP = {
    '"': '"', '"': '"', ''': "'", ''': "'",
    '–': '-', '—': '-',
    '…': '...',
    '\xa0': ' ',  # Non-breaking space
    '\u200b': '',  # Zero-width space
}
```

### Whitespace Normalization
```python
import re

def clean_whitespace(text):
    text = text.strip()
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text
```

---

## Deduplication

### Exact Match (after normalization)
```python
def dedup_key(text):
    text = text.lower().strip()
    text = unicodedata.normalize('NFKC', text)
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text
```

### Fuzzy Match
```python
from difflib import SequenceMatcher

def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

# Threshold: 0.85-0.90 for "probably same"
```

### Name Deduplication
```python
def name_dedup_key(name):
    """Handle: "John Smith" vs "Smith, John" vs "J. Smith" """
    name = name.lower().strip()
    name = re.sub(r'[^\w\s]', ' ', name)
    parts = sorted(name.split())
    return ' '.join(parts)
```

---

## Entity Extraction

### Null Value Detection
```python
NULL_VALUES = {
    '', 'null', 'none', 'n/a', 'na', 'nan', '-', '--', 
    'undefined', 'unknown', '.', '?', 'tbd', 'tba'
}

def is_null(value):
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip().lower() in NULL_VALUES
    return False
```

### Safe Type Conversion
```python
def safe_int(value, default=None):
    if is_null(value):
        return default
    try:
        cleaned = re.sub(r'[,\s]', '', str(value))
        return int(float(cleaned))
    except (ValueError, TypeError):
        return default
```

---

## Format Standardization

### Names
```python
def standardize_name(name):
    name = name.strip()
    
    # Handle "Last, First" format
    if ',' in name:
        parts = [p.strip() for p in name.split(',', 1)]
        if len(parts) == 2:
            name = f"{parts[1]} {parts[0]}"
    
    # Title case with exceptions
    exceptions = {'van', 'von', 'de', 'la', 'del', 'der'}
    words = name.lower().split()
    result = []
    for i, word in enumerate(words):
        if word in exceptions and i > 0:
            result.append(word)
        else:
            result.append(word.capitalize())
    
    return ' '.join(result)
```

### Phones
```python
def normalize_phone(phone, country='US'):
    digits = re.sub(r'\D', '', phone)
    if country == 'US' and len(digits) == 10:
        return f"+1{digits}"
    return f"+{digits}"
```

---

## Parsing Structured Text

### Log Parsing
```bash
# Apache/Nginx combined log
^(\S+) \S+ \S+ \[([^\]]+)\] "(\S+) ([^"]+)" (\d+) (\d+)

# Syslog
^(\w+\s+\d+\s+[\d:]+)\s+(\S+)\s+(\S+):\s+(.*)$

# JSON logs - ALWAYS use jq
cat app.log | jq -r 'select(.level=="error") | .message'
```

### Config Files
```bash
# INI - extract section
sed -n '/^\[section\]/,/^\[/p' config.ini | grep -v '^\['

# YAML - ALWAYS use yq
yq '.database.host' config.yaml

# .env files
grep -v '^#' .env | grep '='
```

---

## Quick Commands

```bash
# Count lines/unique
wc -l file.csv
cut -d',' -f1 file.csv | sort -u | wc -l

# Find encoding issues
grep -P '[\x80-\xFF]' file.txt

# Remove BOM
sed -i '1s/^\xEF\xBB\xBF//' file.csv

# Convert TSV to CSV (proper)
python3 -c "import csv,sys; w=csv.writer(sys.stdout); [w.writerow(r) for r in csv.reader(sys.stdin, delimiter='\t')]" < file.tsv > file.csv
```

### localization.md

# Translation & Localization

## False Friends

**Rule:** Maintain per-language-pair blocklist. Never auto-translate without context.

### Spanish ↔ English
| Word | ❌ Wrong | ✅ Correct |
|------|----------|------------|
| actual (ES) | actual | current, present |
| actual (EN) | actual | real, verdadero |
| embarazada | embarrassed | pregnant |
| constipado | constipated | has a cold |
| sensible (ES) | sensible | sensitive |
| éxito | exit | success |
| librería | library | bookstore |
| realizar | realize | carry out, perform |

---

## Idioms

**Rule:** Detect idioms BEFORE translation. Map to equivalent OR explain meaning.

| Source | ❌ Literal | ✅ Equivalent |
|--------|-----------|---------------|
| It's raining cats and dogs | Llueven gatos y perros | Llueve a cántaros |
| Costar un ojo de la cara | Cost an eye | Cost an arm and a leg |
| Break a leg | Rómpete una pierna | ¡Mucha suerte! |
| The coast is clear | La costa está clara | No hay moros en la costa |

**Key:** Meaning transfers, not imagery.

---

## Register Consistency

Determine register ONCE, enforce throughout.

### Spanish
| Register | Pronoun | Example |
|----------|---------|---------|
| Formal | usted | "Por favor, introduzca su contraseña" |
| Informal | tú | "Introduce tu contraseña" |
| Neutral (LATAM) | usted (softer) | "Ingrese su contraseña" |

**Critical:** NEVER mix tú/usted in same document.

```
❌ "Haz clic aquí para ver su cuenta" (mixed)
✅ "Haz clic aquí para ver tu cuenta" (tú)
✅ "Haga clic aquí para ver su cuenta" (usted)
```

---

## Date/Number/Currency Formatting

**Rule:** Use locale-aware formatting. Never hardcode.

### Dates
| Locale | Format | Example |
|--------|--------|---------|
| en-US | MM/DD/YYYY | 02/13/2026 |
| en-GB | DD/MM/YYYY | 13/02/2026 |
| es-ES | DD/MM/YYYY | 13/02/2026 |
| de-DE | DD.MM.YYYY | 13.02.2026 |
| ISO | YYYY-MM-DD | 2026-02-13 |

### Numbers
| Locale | Thousands | Decimal | Example |
|--------|-----------|---------|---------|
| en-US | , | . | 1,234.56 |
| es-ES | . | , | 1.234,56 |
| de-DE | . | , | 1.234,56 |
| fr-FR | (space) | , | 1 234,56 |

**Implementation:** Use `Intl.NumberFormat` or locale libraries.

---

## Do Not Translate (DNT) List

Categories to keep untranslated:
1. **Brand names:** iPhone, Google, Netflix
2. **Technical terms:** API, ISO, GDPR
3. **Product-specific terms:** Client-defined
4. **Cultural terms:** siesta, hygge, saudade

For cultural terms:
```
Option A: Keep + explanation
  "The Danish concept of 'hygge' (cozy contentment)..."

Option B: Keep, italicized
  "She missed the Spanish *sobremesa* after meals."
```

---

## Terminology Glossary

**Rule:** Same term = same translation, always.

```yaml
term: "dashboard"
translations:
  es-ES: "panel de control"
  es-MX: "tablero"
  de-DE: "Dashboard"
do_not_use: ["escritorio", "salpicadero"]
```

### Common Inconsistencies to Prevent
| EN Term | Pick ONE ES |
|---------|-------------|
| Settings | Ajustes |
| Log in | Iniciar sesión |
| Log out | Cerrar sesión |
| Upload | Subir |
| Download | Descargar |
| Delete | Eliminar |
| Cancel | Cancelar |

---

## Regional Variants

es-ES ≠ es-MX ≠ es-AR. Treat as separate targets.

| Concept | es-ES | es-MX | es-AR |
|---------|-------|-------|-------|
| Computer | Ordenador | Computadora | Computadora |
| Car | Coche | Carro | Auto |
| Phone | Móvil | Celular | Celular |
| You (plural) | Vosotros | Ustedes | Ustedes |

**If only one Spanish:** Default to "neutral" — avoid regional slang, use ustedes.

---

## Quality Checklist

```
□ Register consistent (no tú/usted mix)
□ All glossary terms match
□ No false friends errors
□ Dates/numbers use target locale format
□ DNT terms preserved
□ Idioms adapted (not literal)
□ Character limits respected (UI)
□ Placeholders preserved ({name}, %s, {{variable}})
□ Gender agreement correct
□ Plural forms correct
```

---

## Context Requirements

**Never translate in isolation.** Always require:

1. **Where it appears:** Button? Header? Error?
2. **Character limit**
3. **Variables:** What replaces {0}?
4. **Gender of subject**
5. **Singular/plural**

Example:
```
Source: "Save"
Without context: "Guardar" or "Ahorrar"?
- Button (file) → "Guardar"
- Banking app → "Ahorrar"
```

### writing.md

# Creative Writing Patterns

## Voice Consistency

Before writing, define these anchors:
- **Formality:** 1-10 scale
- **Sentence length:** short / varied / long
- **Contractions:** yes / no
- **Vocabulary level:** simple / technical / literary
- **Personality markers:** 3-5 specific quirks

### Voice Violations
Each voice has words it would NEVER use. Define 10-20 forbidden words per voice.

### Check
After generating, count sentences. If >30% vary more than 2x from average length → rewrite.

---

## Dialogue Formatting

### Attribution Rules
Pick ONE pattern per project — never mix:
- `"Dialogue," said Name.`
- `Name said, "Dialogue."`

### Beat Ratio
For every 3-4 dialogue lines, include 1 action beat. Never 6+ exchanges without grounding.

### Said-Bookism Ban
Acceptable: said, asked, whispered, shouted, muttered. Everything else requires justification.

### Character Speech Patterns
Define per character:
- Average sentence length
- Favorite expressions
- Avoided words
- Grammar quirks

---

## POV Discipline

### POV Declaration
Start each scene with hidden tag:
```
[POV: Character_Name | Access: thoughts+senses | Limit: cannot_know_X]
```

### Sensory Filter
POV character can only perceive:
- What they see, hear, smell, touch, taste
- Their own thoughts

Everything else must be inferred from:
- Facial expressions
- Body language
- Dialogue
- Actions

### Knowledge Audit
Before revealing information, ask: "How does POV character know this?"

---

## Scene Structure

Every scene needs:
- **POV:** Who's experiencing this?
- **Goal:** What does POV want?
- **Obstacle:** What's preventing it?
- **Outcome:** Succeed / Fail / Complicate
- **Hook-in:** Thread from last scene
- **Hook-out:** Question/tension for next scene

**Rule:** If you can't fill this template, the scene shouldn't exist.

---

## Pacing Control

### Scene Types
Label each scene:
- `[FAST]` action/tension
- `[SLOW]` reflection/development

Alternate consciously.

### Word Budget
Climactic scenes get 2-3x words of setup scenes.

### Time Compression
- **Action:** Real-time or slower (1 minute = 500+ words)
- **Travel/routine:** Compressed (1 hour = 1 sentence)
- Never mix these within a paragraph

---

## Show vs Tell

### Emotion Ban List
Never write "felt happy/sad/angry/scared" directly. Show through physical response.

### Physical Tells Library
Build per-emotion:
```
anger: jaw clenched, hands fisted, voice dropped
fear: shallow breath, darting eyes, stepped back
joy: eyes crinkled, shoulders lifted, voice pitched up
```
Pick ONE per occurrence, not all.

### Tell Allowance
Abstract emotions (nostalgia, existential dread) get ONE tell per scene, followed by concrete grounding.

---

## Chapter Endings

Never end on resolution. End on:
- **Question Hook:** Unanswered question
- **Reversal Hook:** New information that changes everything
- **Decision Hook:** Character must choose — cut before they do
- **Disaster Hook:** Something goes wrong — cut on impact

---

## Description Density

| Context | Rule |
|---------|------|
| New location | 3 sensory details minimum (different senses) |
| Character intro | 2 physical + 1 behavioral detail |
| Ongoing scenes | 1 environmental detail per 500 words |

**Never stack more than 3 descriptive sentences.** Action or dialogue must interrupt.

---

## Continuity Tracking

Maintain for every project:
- **Character Sheet:** Physical traits, current state, location
- **Scene Inventory:** Objects mentioned must be tracked
- **State Transitions:** Changes require explicit text

**Rule:** Before writing chapter N, re-read last 2 chapter summaries.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "text",
  "displayName": "Text",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770940152641,
    "commit": "https://github.com/openclaw/skills/commit/eb7f2612059b5aa607d72895f78ad1527c022e0e"
  },
  "history": []
}
```

