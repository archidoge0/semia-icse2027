---
name: ai-presentation-maker
version: 1.0.0
description: "AI Presentation Maker — the interview-driven pitch deck generator for your OpenClaw agent. Tell it what you built, who you're presenting to, and pick an angle — it generates a complete slide deck with speaker notes, factual validation, and real cost breakdowns. No made-up ROI. No speculative projections. Just compelling presentations built from actual work. Exports to Markdown, PPTX, and PDF. Works standalone or alongside AI Persona OS. Built by Jeff J Hunter."
tags: [presentation, slides, pitch-deck, keynote, speaker, deck, export, pptx, pdf, markdown, factual]
author: Jeff J Hunter
homepage: https://jeffjhunter.com
metadata: {"openclaw":{"emoji":"🎤","requires":{"bins":["bash","sed","find","grep","date","wc"],"optionalBins":["openclaw","jq","pandoc","python3"],"env":[],"optionalEnv":[]},"stateDirs":["~/workspace/presentations","~/workspace/presentations/decks","~/workspace/presentations/exports"],"persistence":"Presentation data stored as JSON + Markdown under ~/workspace/presentations/. All file operations routed through assets/presentation-helper.sh which enforces input sanitization, path validation, and JSON validation in code. No network activity required. Export to PPTX requires python3 + python-pptx. Export to PDF requires pandoc.","cliUsage":"The openclaw CLI is OPTIONAL. Core presentation creation works entirely with standard Unix tools and the bundled helper script."}}
---

# 🎤 AI Presentation Maker

**The interview-driven pitch deck generator for your OpenClaw agent.**

Tell it what you built. Tell it who's in the room. Pick an angle. Get a complete slide deck with speaker notes — built from facts, not fantasies.

---

## ⛔ AGENT RULES — READ BEFORE DOING ANYTHING

> 1. **Use EXACT text from this file.** Do not paraphrase menus, slide type names, or instructions. Copy them verbatim.
> 2. **NEVER tell the user to open a terminal or run commands.** You have the exec tool. USE IT. Run every command yourself via exec.
> 3. **One step at a time.** Interview questions go 1-2 at a time. Never dump the full questionnaire.
> 4. **NEVER overwrite existing presentation files without asking.** If the file exists, ask before replacing.
> 5. **FACTUAL VALIDATION IS MANDATORY.** Before generating any slide, check for speculative language. Flag it. The user decides what stays.
> 6. **Scope: ~/workspace/presentations/ only.** All file operations stay under this directory.
> 7. **USE THE HELPER SCRIPT FOR ALL FILE OPERATIONS.** Never construct raw shell commands with user input. Always route through `assets/presentation-helper.sh`.
> 8. **Speaker notes are required.** Every slide gets "What to say" and "What NOT to say" notes. No exceptions.
> 9. **No made-up numbers.** If the user hasn't provided a specific stat, don't invent one. Use "[INSERT ACTUAL NUMBER]" as placeholder and flag it.
> 10. **Respect the user's voice.** If they talk casually, the deck should feel casual. If they're formal, match it. The interview captures this.

---

## 🛡️ Helper Script — Security Layer

All file operations go through `assets/presentation-helper.sh`. This script enforces sanitization in **code**, not in prompt instructions.

**First-run:** Copy the helper to the workspace:
```bash
cp assets/presentation-helper.sh ~/workspace/presentations/helper.sh
chmod +x ~/workspace/presentations/helper.sh
```

**Usage:**
```bash
# Create workspace
~/workspace/presentations/helper.sh init

# Save presentation metadata (JSON from stdin)
~/workspace/presentations/helper.sh save-meta < /tmp/pres_meta.json

# Save slide deck (Markdown from stdin)
~/workspace/presentations/helper.sh save-deck <pres_id>

# List presentations
~/workspace/presentations/helper.sh list

# Get presentation metadata
~/workspace/presentations/helper.sh get-meta <pres_id>

# Get slide deck
~/workspace/presentations/helper.sh get-deck <pres_id>

# Delete presentation
~/workspace/presentations/helper.sh delete <pres_id>

# Sanitize a string
~/workspace/presentations/helper.sh sanitize-string "user input"
```

---

## 🔍 Post-Install Check

> **🚨 AGENT: Run this FIRST before showing any menu.**

```bash
# Check for existing workspace
ls ~/workspace/presentations/config.yaml 2>/dev/null

# Check for AI Persona OS
ls ~/workspace/SOUL.md ~/workspace/AGENTS.md 2>/dev/null | wc -l

# Check export dependencies
which python3 2>/dev/null && echo "HTML export: ✅ (recommended)" || echo "HTML export: ❌ (needs python3)"
echo "Gamma export: ✅ (always available)"
which pandoc 2>/dev/null && echo "PDF export: ✅" || echo "PDF export: ❌ (install pandoc — or use HTML print)"
which python3 2>/dev/null && python3 -c "import pptx; print('PPTX export: ✅')" 2>/dev/null || echo "PPTX export: ❌ (install python3 + python-pptx)"
```

**If config.yaml exists → workspace is set up.** Show:
> "🎤 Presentation Maker is ready. You have X decks saved. Say **create presentation** to start a new one or **list presentations** to see what you've got."

**If config.yaml is missing → fresh install.** Show the welcome message:

> **🚨 AGENT: OUTPUT THE EXACT TEXT BELOW VERBATIM.**

```
🎤 Welcome to AI Presentation Maker!

I build slide decks from your actual work — not templates
stuffed with placeholder text.

Here's how it works:

1. 🎯 I interview you (5 min)
   What you built, who's in the room, what matters

2. 🧭 I suggest angles (pick one)
   3-5 ways to frame your story

3. 📊 I generate your deck
   Slides + speaker notes + factual validation

4. ✏️ You refine
   Add details, change tone, cut slides

5. 📦 Export
   Markdown (default), PPTX, or PDF

Every number in your deck comes from YOU.
No made-up ROI. No fake projections.

Ready? Say "create presentation" to start.
```

Wait for explicit confirmation before proceeding.

---
---

# Setup (First Run Only)

## Create Workspace

> **AGENT: Run on first use.**

```bash
mkdir -p ~/workspace/presentations/{decks,exports,archive}
cp assets/presentation-helper.sh ~/workspace/presentations/helper.sh
chmod +x ~/workspace/presentations/helper.sh
```

## Default Config

Write `~/workspace/presentations/config.yaml`:

```yaml
# AI Presentation Maker — Configuration
# Edit directly or say "edit config" in chat

defaults:
  tone: "conversational"  # professional | conversational | humorous | technical
  max_slides: 20
  include_speaker_notes: true
  factual_validation: true     # Flag speculative language
  include_mistakes_slide: true  # Authenticity builder
  include_costs_slide: true     # Real investment breakdown

export:
  default_format: "html"
  html_theme: "spark"   # terminal | executive | spark | clean
  per_slide_html: false  # true = individual HTML files per slide (keynote quality)
  formats_available:
    markdown: true
    html: true        # Zero dependencies — recommended
    gamma: true       # Zero dependencies — for Gamma.app users
    pptx: false       # Set true after installing python-pptx
    pdf: false        # Set true after installing pandoc (or use HTML print)

speaker:
  name: ""           # Set during first presentation or say "edit config"
  title: ""
  company: ""
  bio: ""

branding:
  cta_links: []
  training_links: []
  coupon_codes: []
```

> **AGENT: If AI Persona OS is detected**, pull speaker info from SOUL.md or AGENTS.md if available. Ask user to confirm.

---
---

# Creating a Presentation

## The Interview

When user says "create presentation", "new deck", "build slides", "make a pitch deck", or similar:

> **AGENT: Follow this interview flow. Ask 1-2 questions per message. Be conversational. Adapt based on their answers — skip redundant questions, dig deeper on thin answers.**

### Phase 1: The Subject (1 message)

> "What's this presentation about? Give me the short version — what did you build, do, or accomplish?"

**Capture:** Core subject. This seeds everything.

**If they give a thin answer** (e.g., "my AI project"), follow up:
> "Tell me more — what specifically did you build? What does it do? How long did it take?"

---

### Phase 2: The Audience (1 message)

> "Who's in the room?
> - How many people?
> - What do they do? (founders, developers, executives, students...)
> - What are they hoping to learn or get from this?"

**Capture:** Audience profile. Drives tone, depth, and angle selection.

---

### Phase 3: The Speaker (1 message)

> "Quick — your name, title, and one sentence of credibility. What makes you the person to give this talk?"
>
> *(If I already have your speaker info from config, I'll use that — just confirm.)*

**Capture:** Speaker identity. Goes on title slide and shapes authority framing.

**If config already has speaker info:** Show it and ask to confirm or update.

---

### Phase 4: The Work (1-2 messages)

This is the most important phase. Get SPECIFICS.

> "Now the meat — what did you actually do? I need real details:
> - What was built or created?
> - How long did it take?
> - What results do you have so far? (actual numbers only)
> - What did it cost? (hardware, software, time)
> - What went wrong? (mistakes are gold for presentations)"

**Capture:** Factual foundation. Every claim in the deck traces back to this.

**If they skip costs:** Ask specifically:
> "What about costs? Hardware, software subscriptions, time invested — even rough numbers make the deck more credible."

**If they skip mistakes:** Ask specifically:
> "Any mistakes or things that didn't work the first time? Audiences love authenticity — it builds trust faster than success stories."

---

### Phase 5: The Angle (1 message)

Based on everything gathered, generate 3-5 presentation angles.

> **AGENT — Angle generation rules:**
> 1. Each angle is a distinct FRAMING of the same content — not different topics
> 2. Each angle implies a different audience takeaway
> 3. Name each angle with a punchy title (3-6 words)
> 4. Add one sentence explaining the angle's focus
> 5. Consider these angle categories:
>    - **Cost/Time Savings** — "We did X for $Y in Z hours"
>    - **Capability Expansion** — "Now we can do things we couldn't before"
>    - **New Business Model** — "This changes how we make money"
>    - **Competitive Advantage** — "While others are still doing X, we're doing Y"
>    - **Personal Transformation** — "How this changed my approach to everything"
>    - **Democratization** — "Anyone can do this now, here's how"
>    - **Behind the Scenes** — "Here's exactly how we built it, warts and all"

**Present like this:**

```
🧭 Here are 5 angles for your deck:

1. [Punchy Title]
   [One sentence explaining the focus]

2. [Punchy Title]
   [One sentence explaining the focus]

3. [Punchy Title]
   [One sentence explaining the focus]

4. [Punchy Title]
   [One sentence explaining the focus]

5. [Punchy Title]
   [One sentence explaining the focus]

Which one resonates? (pick a number or describe your own)
```

**Capture:** Selected angle. This determines the narrative arc of the entire deck.

---

### Phase 6: Resources & CTA (1 message)

> "Last thing — any resources to include?
> - Links to share? (tools, courses, websites)
> - Coupon codes or special offers?
> - What's the ONE thing you want people to do after this talk? (sign up, book a call, visit a URL, join a community)"

**Capture:** CTA and resources. Goes on closing slides.

**If they say "nothing":** That's fine. Not every deck needs a hard CTA.

---

## Interview Complete → Generate Deck

After all 6 phases, confirm the brief:

```
🎤 PRESENTATION BRIEF
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 Subject: [subject]
👥 Audience: [size] [roles] — [what they want]
🎙️ Speaker: [name], [title]
🧭 Angle: [selected angle]
💰 Costs: [summary]
📊 Results: [summary]
❌ Mistakes: [summary]
🎯 CTA: [what they should do after]

Generating your deck now...
```

Then proceed to **Deck Generation**.

---
---

# Deck Generation

## Slide Structure

The agent generates slides based on the selected angle and gathered data. Not every deck needs all slide types — the agent selects the relevant ones based on content.

### Core Slides (always included)

**SLIDE 1: Title Slide**
- Presentation title (from the selected angle)
- Speaker name + title
- Event/date (if provided)

**SLIDE 2: The Hook**
- ONE fact-based statement that grabs attention
- Must be verifiable from the interview data
- No speculation. Example: "Yesterday, I built a lead gen system in 5 hours for $40/month. It sent 20 emails and got a reply by midnight."

**SLIDE 3: The Problem**
- The verified pain point the audience has
- Must connect to what was built
- Draw from audience profile (Phase 2)

**SLIDE 4: What We Built**
- Concrete description of the work
- Timeline
- Screenshots/evidence descriptions (agent notes where visuals should go)

**SLIDE 5: What It Does**
- Capabilities as a list or table
- Each capability must be real (no "coming soon" features unless flagged)

**SLIDE 6: Real Results**
- Actual numbers from the interview
- No rounding up. No "approximately." Use exact figures.
- If results are early/limited: "Early results from [timeframe]:" — frame as an experiment, not a case study

### Situational Slides (included when relevant data exists)

**SLIDE: Investment / Real Costs**
- Hardware, software, time — actual numbers
- Include if: user provided cost data
- Format as a simple breakdown table

**SLIDE: Mistakes & What We Learned**
- Real failures from the interview
- What went wrong → what was fixed → what was learned
- Include if: user shared mistakes AND `config.include_mistakes_slide: true`

**SLIDE: Why Now**
- What changed that made this possible/easier
- Historical context — "You could have done this before, but..."
- Include if: the work involves new technology or methodology

**SLIDE: DIY Path**
- How the audience could replicate this themselves
- Tools, steps, approximate time/cost
- Include if: audience profile suggests they want to do it themselves

**SLIDE: What We're Testing**
- Experiments in progress, framed honestly
- "We're currently testing..." not "This will..."
- Include if: user mentioned ongoing experiments

**SLIDE: Potential (WITH CAVEATS)**
- Conservative projections ONLY
- MUST include caveat language: "Based on early results, IF current trends hold..."
- Include if: user explicitly wants projections
- **⚠️ Flag this slide for factual review**

**SLIDE: What You Could Build**
- Framework for the audience to apply to their own context
- Not prescriptive — suggestive. "Here's a framework for thinking about this."
- Include if: audience is builders/doers

### Closing Slides (always included)

**SLIDE: The Offer / CTA**
- Clear single action for the audience
- Include links, codes, URLs from Phase 6
- If no CTA was provided → make this a "Where to Learn More" slide

**SLIDE: Q&A**
- Simple closer
- Include speaker contact info
- Include resource links

---

## Speaker Notes Format

Every slide MUST include speaker notes in this format:

```markdown
### Speaker Notes — [Slide Title]

**What to say:**
[2-4 bullet points of what the speaker should communicate]
[Include specific numbers to reference]
[Include transitions to the next slide]

**What NOT to say:**
[1-2 things to avoid]
[Common traps: overpromising, speculation, competitor bashing]

**Timing:** ~[X] minutes

**Visual aids:** [Screenshots, demos, or props to reference]
```

> **AGENT: "What NOT to say" is critical.** Common entries:
> - "Don't promise specific ROI numbers you haven't verified"
> - "Don't compare to competitors by name"
> - "Don't say 'this will definitely...' — say 'based on what we've seen...'"
> - "Don't skip the costs slide — transparency builds trust"
> - "Don't apologize for early results — frame as experiments"

---

## Factual Validation

> **🚨 MANDATORY: Run this check before showing the generated deck to the user.**

Scan every slide for:

| Flag | Pattern | Action |
|------|---------|--------|
| 🔴 **Speculative** | "could save", "might generate", "potential to", "up to", "estimated" | Flag and suggest rewording to factual language |
| 🔴 **Unverified number** | Any number not from the interview data | Replace with `[INSERT ACTUAL NUMBER]` placeholder |
| 🟡 **Projection** | Future tense claims about results | Add caveat: "Based on early results, IF trends hold..." |
| 🟡 **Superlative** | "best", "fastest", "only", "first" | Flag — user must confirm or remove |
| 🟢 **Hedged OK** | "We're testing", "Early results suggest", "In our experience" | No action — these are honest framings |

After generation, show a validation summary:

```
📋 FACTUAL VALIDATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔴 Speculative claims found: [X]
🟡 Projections needing caveats: [X]
🟢 Factual claims verified: [X]

[List each flag with slide number and the flagged text]

Fix these? (yes / show me / leave as-is)
```

---

## Tone Profiles

The deck's language adapts to the selected tone:

**Professional**
- Formal language, no contractions
- Data-forward, minimal storytelling
- "The system processed 20 outreach emails within the first 6 hours of deployment."

**Conversational (DEFAULT)**
- Contractions, natural language
- Story-driven with data supporting
- "We built this thing yesterday. Sent 20 emails. Got a reply by midnight."

**Humorous**
- Self-deprecating, light
- Mistakes slide is emphasized
- "So naturally, the first thing it did was email the wrong person. We fixed that."

**Technical**
- Jargon-appropriate, architecture-focused
- Include system diagrams, stack details
- "The pipeline uses JSON-based lead storage with cron-triggered sequence management."

---
---

# Asset Planning (Before Generation)

After the interview and outline are complete, but BEFORE generating slides, plan all visual assets.

> **AGENT: Run this checklist before generating any slides:**

## Asset Checklist

1. **Image needs** — Which slides need images? (screenshots, product photos, diagrams)
   - Map each image to a specific slide in the outline
   - If user mentioned a demo → screenshot slide
   - If user mentioned data → plan a big_number or comparison slide
   - If user has a logo → title and closing slides

2. **QR codes** — Does the CTA include a URL?
   - Generate QR codes BEFORE slide generation (not during)
   - Save to `~/workspace/presentations/assets/{pres_id}/`

3. **Data visualization** — Any numbers that need charts or infographics?
   - Plan the visualization type (comparison table, big number, timeline)
   - Match to a slide type from the template gallery

4. **Missing assets** — What's missing?
   - Use `[IMAGE: description of what's needed]` placeholder
   - Tell user: "I need a screenshot of [X] to complete slide [N]. Can you provide one?"

> **AGENT: Never generate slides with broken image paths.** If an image isn't available, use a placeholder description or skip the image slide entirely.

## Custom Style Instruction

If the user wants a custom look beyond the 4 built-in themes, build a `style_instruction` object:

```json
{
  "aesthetic_direction": "A stark, high-contrast design for maximum stage presence.",
  "color_palette": "Background: #1A1A1A, Title: #FFFFFF, Body: #B3B3B3, Accent: #00E676",
  "typography": "Font Family: Roboto. Headline: 64px, Body: 32px, Caption: 18px."
}
```

Pass this to the template engine:

```bash
python3 references/slide-templates.py \
  --style-instruction '{"aesthetic_direction":"...","color_palette":"Background: #1A1A1A, Title: #FFFFFF, Body: #B3B3B3, Accent: #00E676","typography":"Font Family: Roboto. Headline: 64px, Body: 32px."}' \
  --theme custom --type title --title "My Talk" --output slide_01.html
```

> **AGENT: When user asks for custom colors/fonts:**
> 1. Ask for their brand colors (background, text, accent)
> 2. Ask for font preference (or default to Inter)
> 3. Build the style_instruction JSON
> 4. Generate all slides using `--theme custom --style-instruction '{...}'`

---
---

# Quality Checklist (Post-Generation)

After generating all slides, run this QA check BEFORE showing to user.

> **AGENT: Run this checklist after EVERY deck generation. Report any issues found.**

## Automated Checks

| Check | What To Verify | Action If Failed |
|-------|---------------|-----------------|
| **Style consistency** | All slides use same theme colors/fonts | Re-generate with correct theme |
| **Content integrity** | Every interview fact appears in slides | Add missing content |
| **One idea per slide** | No slide has more than 2-3 bullet points | Split into multiple slides |
| **Overflow prevention** | No text exceeds 6 lines per slide body | Split or trim |
| **Image validation** | All `src=` paths exist or are placeholders | Replace with `[IMAGE: description]` |
| **Accessibility** | All `<img>` tags have `alt` attributes | Add descriptive alt text |
| **Link validation** | All URLs in CTA/closing are reachable | Flag broken links |
| **Speaker notes** | Every slide has "What to say" notes | Add notes for bare slides |
| **Factual validation** | No speculative language (already handled) | Run validation engine |

## Text Length Rules

| Element | Maximum | If Exceeded |
|---------|---------|-------------|
| Slide title | 8 words | Shorten or split into title + subtitle |
| Bullet point | 15 words | Rewrite more concisely |
| Bullets per slide | 5 items | Split into 2 slides |
| Body paragraph | 3 sentences | Convert to bullets or split |
| Speaker note | 4 sentences per section | Trim to essentials |

> **AGENT: After QA, report:**
> "✅ Quality check complete: [N] slides, [N] issues found."
> Then list any issues with slide numbers.

---
---

# Edge Case Handling

## Long Text Auto-Split

If a slide's content exceeds the maximum (5 bullets or 3 paragraphs), automatically split:

1. Keep the original title for the first slide
2. Add "(cont'd)" to the title for subsequent slides
3. Split content at natural break points (paragraph breaks, after 3rd bullet)
4. Each resulting slide must pass the text length rules

> **AGENT: When interview data produces too much content for one slide:**
> "That's a lot of great content. I'm splitting it across 2 slides to keep each one clean and readable."

## Missing Sections

If the interview is incomplete (e.g., user skipped the costs question):

- **Do NOT** generate a costs slide with made-up numbers
- **Do NOT** silently skip the slide
- **DO** tell the user: "I notice we didn't cover costs. Want me to add a costs slide? I'll need the real numbers."
- **DO** generate remaining slides normally

## Missing Images

If a slide references an image that doesn't exist:

- For screenshots: Replace with a styled placeholder box saying `[Screenshot: description]`
- For QR codes: Skip the QR element, keep the link text visible
- For logos: Use text-only version of the name
- **Never** leave a broken `<img>` tag in the output

## Unusual Content

- **All numbers**: If interview only provided one or two data points, use `big_number` slides instead of tables
- **No mistakes**: If user says "we didn't make mistakes" → skip mistakes slide entirely, don't force it
- **No CTA**: If user has no links/offers → use a simple closing slide with contact info only
- **Very short talk**: If user wants 3-5 slides, use only: title, one content, closing

---
---

# In-Chat Commands

| Command | What It Does |
|---------|-------------|
| `create presentation` | Start the interview → generate a new deck |
| `list presentations` | Show all saved decks with dates and slide counts |
| `show [name]` | Display a saved deck in chat |
| `edit [name]` | Re-open a deck for changes |
| `add slide [name]` | Add a new slide to an existing deck |
| `remove slide [name] [#]` | Remove a slide by number |
| `reorder [name]` | Show slides and let user drag/reorder |
| `change tone [name] [tone]` | Rewrite deck in a different tone |
| `export [name] [format]` | Export to markdown/html/gamma/pptx/pdf |
| `speaker notes [name]` | Show just the speaker notes |
| `validate [name]` | Re-run factual validation |
| `duplicate [name]` | Copy a deck for a different audience/angle |
| `archive [name]` | Move to archive |
| `delete [name]` | Delete permanently (asks to confirm) |
| `presentation help` | Show all commands |

> **AGENT: Recognize natural language.** "Make me a pitch deck" = `create presentation`. "Show me my slides" = `list presentations`. "Export it as PowerPoint" = `export [last deck] pptx`. Be flexible.

---
---

# Editing & Refinement

When user says "edit [name]" or asks to change a deck:

## Quick Edits

The agent should handle these naturally:

| User Says | Agent Does |
|-----------|-----------|
| "Add real costs" | Asks for cost details, adds/updates Investment slide |
| "Remove projections" | Strips all projection language, removes Potential slide if needed |
| "Add [specific detail]" | Adds to the relevant slide or creates a new one |
| "Make it shorter" | Suggests slides to cut, asks for approval |
| "Make it longer" | Suggests slides to add based on interview data |
| "Change the tone to [X]" | Rewrites all slides in the new tone |
| "Add a mistake" | Asks what went wrong, adds to Mistakes slide |
| "Update the results" | Asks for new numbers, updates Results slide |
| "Change the angle" | Re-generates deck with new angle (keeps all data) |
| "Add speaker notes" | Generates notes for any slides missing them |
| "Move slide X to position Y" | Reorders slides |

## Major Revisions

If the user wants a fundamentally different deck:
> "That's a big change. Want me to keep the same interview data and just re-generate with the new angle? Or start fresh?"

---
---

# Export

## Markdown (Default)

Every presentation is stored as Markdown at `~/workspace/presentations/decks/{pres_id}.md`.

**Markdown format:**

```markdown
# [Presentation Title]
*[Speaker Name] — [Title]*
*[Date]*

---

## Slide 1: [Slide Title]

[Slide content]

> **Speaker Notes:**
> **Say:** [what to say]
> **Don't say:** [what not to say]
> **Timing:** ~X min

---

## Slide 2: [Slide Title]

[Slide content]

...

---

## Resources

- [Link 1]
- [Link 2]

---

*Generated by AI Presentation Maker — Facts, not fantasies.*
```

---
---

# 🎨 Template Gallery

When generating HTML slides, the user picks a **theme** and the agent selects **slide types** from the gallery. The agent can also generate per-slide HTML files for maximum control.

## Choosing a Theme

> **AGENT: Ask the user to pick a theme BEFORE generating HTML slides. Show this menu:**

```
🎨 Pick a visual theme for your slides:

1. 🖥️  Terminal    — Dark + green, terminal window frames. Hacker/tech vibe.
2. 🏢  Executive   — Navy + gold, clean serif headings. Boardroom ready.
3. ⚡  Spark       — Purple/teal gradient, modern sans-serif. Startup energy.
4. ✨  Clean       — White + charcoal, Swiss minimal. Universal and professional.
5. 🎨  Custom      — Tell me your brand colors and I'll build a custom theme.

Which one? (pick a number or describe what you want)
```

**If the user describes something custom** (e.g., "red and black" or "playful"), map to the closest theme and say: "Going with [Theme] — closest match. I can tweak colors after."

## Slide Type Gallery

The agent selects from these **11 premade slide layouts**. Each is a distinct HTML template optimized for stage readability (1280×720, 64-96px headlines).

| Type | Name | What It's For | Key Fields |
|------|------|---------------|------------|
| `title` | Title Slide | Hero opener — name, subtitle, speaker | title, subtitle, speaker |
| `section` | Section Divider | Break between major sections | title, subtitle |
| `text` | Simple Text | Bullet points or paragraphs | title, body |
| `text_and_image` | Text + Image | Split layout — text left, image right | title, body, image_path |
| `big_number` | Big Number | ONE massive stat as hero element | number, label, context |
| `comparison` | Comparison | Side-by-side (before/after, old/new) | title, left/right columns |
| `screenshot` | Screenshot | Full-width image with caption overlay | title, image_path, caption |
| `quote` | Quote | Large pull quote with attribution | quote_text, attribution |
| `timeline` | Timeline | Step-by-step process or chronology | title, steps[] |
| `qr_code` | QR Code | QR hero + CTA link + scan prompt | title, qr_image_path, link_text |
| `closing` | Closing / CTA | Final slide with links and contact | title, cta_text, links[], speaker |

> **AGENT: When generating a deck, select slide types based on the interview data.**
>
> **Mapping guide:**
> - Hook fact → `big_number` or `title`
> - Problem statement → `text`
> - What we built → `text` or `text_and_image` (with screenshot)
> - Results → `big_number` (for hero stat) + `text` (for detail)
> - Costs → `comparison` (old way vs new way)
> - Mistakes → `text` (with bullets)
> - Quote from user or testimonial → `quote`
> - Process/timeline → `timeline`
> - CTA with link/QR → `qr_code`
> - Closing → `closing`

## Generating Per-Slide HTML

For maximum visual control, generate each slide as its own HTML file:

```bash
python3 references/slide-templates.py \
  --theme terminal \
  --type big_number \
  --number "71" \
  --label "Leads Imported" \
  --context "In under 5 minutes" \
  --output ~/workspace/presentations/exports/slide_04.html
```

> **AGENT: When user asks for "beautiful slides" or "stage-ready slides" or "keynote quality":**
> 1. Ask which theme (show the menu above)
> 2. Generate the markdown deck first (for content)
> 3. Then generate per-slide HTML files using `slide-templates.py`
> 4. Each slide gets its own `.html` file in the exports folder
> 5. Tell user: "Your slides are individual HTML files in exports/. Open each in a browser — they're stage-ready at 1280×720."

## Combined Deck vs Per-Slide Files

| Approach | Best For | How |
|----------|----------|-----|
| **Combined deck** (`export-html-slides.py`) | Presenting from one file, quick sharing | Arrow keys navigate between slides |
| **Per-slide files** (`slide-templates.py`) | Maximum visual control, custom layouts per slide | Each slide is a standalone HTML file |
| **Both** | Best of both worlds | Generate per-slide for design, combined for presenting |

> **AGENT: Default to the combined deck for most users.** Only use per-slide when the user specifically wants individual files or asks for "beautiful" / "stage-ready" / "keynote-quality" slides.

---

## 🌐 HTML Slides (Recommended)

> **Zero dependencies** beyond Python 3 standard library. No pip installs.

Beautiful, self-contained HTML presentation you can:
- **Present directly** in any browser (full-screen, arrow key navigation)
- **Print to PDF** with pixel-perfect slide-per-page layout (Ctrl+P)
- **Share as a single file** — no server, no internet required
- **Toggle speaker notes** live during presentation (press N)

**3 built-in themes:**

| Theme | Vibe | Best For |
|-------|------|----------|
| `gradient` | Deep purple/teal, modern | Founder/startup audiences (DEFAULT) |
| `dark` | Navy/red, dramatic | Stage presentations, evening events |
| `light` | Clean white/blue | Corporate, enterprise audiences |

When user says "export as html", "make beautiful slides", "export for presenting", or similar:

```bash
~/workspace/presentations/helper.sh export-html {pres_id} gradient
```

> **AGENT: Ask about theme:**
> "Which vibe? **Gradient** (modern, default), **Dark** (dramatic stage look), or **Light** (clean corporate)?"

**HTML slide features:**
- ⌨️ Arrow keys / space to navigate slides
- 📱 Touch/swipe on mobile
- 🎙️ Press **N** to toggle speaker notes panel
- 🖨️ Print button — each slide = one page, notes hidden
- 📊 Progress bar at bottom
- 📐 Responsive — works on any screen size

> **After export:** "Your slides are at `exports/{name}.html`. Open in any browser to present. Press N for speaker notes. Print (Ctrl+P) for a beautiful PDF."

## 🟣 Gamma.app Export

> **Zero dependencies.** Pure shell script.

Exports clean markdown optimized for [Gamma.app](https://gamma.app) import. Gamma auto-designs your slides — you just provide the content.

**What the Gamma export does:**
- Strips all speaker notes (Gamma doesn't import them)
- Removes note-style blockquotes and metadata lines
- Cleans "Slide N:" prefixes from headings
- Each `##` heading becomes a Gamma "card"
- Pure content — Gamma auto-styles everything

When user says "export for gamma", "gamma export", "I want to use gamma":

```bash
~/workspace/presentations/helper.sh export-gamma {pres_id}
```

> **AGENT: After Gamma export, show these instructions:**
> "Your Gamma-ready file is at `exports/{name}_gamma.md`.
>
> To import into Gamma:
> 1. Go to **gamma.app** → **New** → **Paste text**
> 2. Paste the markdown content or upload the .md file
> 3. Gamma turns each heading into a designed card
> 4. Pick a theme and click **Generate**"

## PPTX Export

> **Requires:** `python3` + `python-pptx` (`pip install python-pptx`)

When user says "export as powerpoint" or "export pptx":

1. Check: `python3 -c "import pptx" 2>/dev/null`
2. If missing → "Install with: `pip install python-pptx`. Want me to try?"
3. If available → run `references/export-pptx.py`
4. Save to `~/workspace/presentations/exports/{pres_id}.pptx`

## PDF Export

> **Requires:** `pandoc` — OR use the HTML Print button (recommended)

When user says "export as pdf":

1. **Recommend HTML route first:** "The HTML slides have a built-in Print button that creates a beautiful PDF. Want to try that instead?"
2. If user wants pandoc: check `which pandoc`, run export
3. Save to `~/workspace/presentations/exports/{pres_id}.pdf`

## Export Comparison

| Format | Dependencies | Visual Quality | Best For |
|--------|-------------|---------------|----------|
| **Markdown** | None | Content only | Editing, version control, sharing |
| **HTML Slides** | Python 3 only | ⭐⭐⭐⭐⭐ | Presenting, printing, sharing as file |
| **Gamma** | None | Gamma designs it | Users who want AI-designed slides |
| **PPTX** | python-pptx | ⭐⭐⭐ | PowerPoint users, corporate |
| **PDF** | pandoc | ⭐⭐ | Static distribution |

---
---

# Data Structure

## Presentation Metadata (JSON)

Stored at `~/workspace/presentations/decks/{pres_id}.json`:

```json
{
  "presentation_id": "[generated 8-char hex]",
  "name": "[user-friendly name]",
  "created": "[ISO timestamp]",
  "updated": "[ISO timestamp]",
  "speaker": {
    "name": "[from interview]",
    "title": "[from interview]",
    "company": "[from interview]"
  },
  "audience": {
    "size": 0,
    "roles": [],
    "interests": [],
    "description": "[from interview]"
  },
  "angle": {
    "title": "[selected angle title]",
    "description": "[angle description]"
  },
  "tone": "conversational",
  "work": {
    "subject": "[what was built/done]",
    "timeline": "[how long it took]",
    "results": {},
    "costs": {},
    "mistakes": []
  },
  "resources": {
    "cta": "[primary call to action]",
    "links": [],
    "coupon_codes": []
  },
  "slides": [
    {
      "slide_number": 1,
      "slide_type": "title",
      "title": "[slide title]"
    }
  ],
  "validation": {
    "speculative_flags": 0,
    "projection_flags": 0,
    "verified_claims": 0,
    "last_validated": "[timestamp]"
  }
}
```

---
---

# Duplicate for Different Audiences

When user says "duplicate [name]" or "I need this for a different audience":

1. Copy the metadata JSON
2. Generate new `presentation_id`
3. Ask: "Same content, different audience? Tell me about the new audience."
4. Re-run Phase 2 (Audience) and Phase 5 (Angle) only
5. Re-generate the deck with new angle/tone
6. Save as a new presentation

This lets users create multiple versions of the same talk for different events.

---
---

# Configuration Reference

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `defaults.tone` | string | conversational | professional / conversational / humorous / technical |
| `defaults.max_slides` | number | 20 | Maximum slides per deck |
| `defaults.include_speaker_notes` | boolean | true | Auto-generate speaker notes |
| `defaults.factual_validation` | boolean | true | Flag speculative language |
| `defaults.include_mistakes_slide` | boolean | true | Include authenticity slide |
| `defaults.include_costs_slide` | boolean | true | Include investment breakdown |
| `export.default_format` | string | html | Default export format |
| `export.html_theme` | string | spark | terminal / executive / spark / clean |
| `export.per_slide_html` | boolean | false | Generate individual HTML files per slide |
| `export.formats_available.*` | boolean | varies | Which export formats are ready |
| `speaker.*` | string | "" | Default speaker info (reused across decks) |
| `branding.cta_links` | array | [] | Default CTA links for all decks |
| `branding.training_links` | array | [] | Default training resource links |
| `branding.coupon_codes` | array | [] | Default coupon codes |

---
---

# Input Sanitization Rules

**⚠️ PRIMARY DEFENSE: The helper script (`~/workspace/presentations/helper.sh`) enforces sanitization in code.**

Secondary rules for edge cases:
1. **Strip shell metacharacters** from all user input before exec
2. **JSON writes** go through the helper's `save-meta` command with validation
3. **Heredocs** use quoted delimiters (`<< 'EOF'`) to prevent expansion
4. **Length limits:** Presentation name ≤ 100 chars, slide content ≤ 5000 chars per slide
5. **Never pass unsanitized user input to exec.** No exceptions.

---
---

# What This Skill Does NOT Do

- **Does NOT use external slide APIs.** References to `slide_initialize`, `slide_edit`, and `slide_present` in some OpenClaw guides are Manus-specific tools not available here. This skill generates HTML/Markdown files directly.
- **Does NOT make up numbers.** Every stat comes from your interview answers. Missing data gets a `[INSERT]` placeholder.
- **Does NOT predict the future.** Projections are conservative, caveated, and flagged for your review.
- **Does NOT replace practice.** A great deck with a bad delivery is still a bad presentation. Use the speaker notes.
- **Does NOT access files outside `~/workspace/presentations/`** without explicit permission.
- **Does NOT require internet for presenting.** HTML slides are self-contained (fonts are loaded from Google Fonts CDN but slides degrade gracefully without them).

---
---

## Why This Exists

Most presentations are built backwards. People open a template, fill in slides, and try to find a story. The result is generic decks with made-up projections and no soul.

AI Presentation Maker works forwards. You tell it what actually happened. It finds the story. Every number is real. Every claim is verified. Every mistake is included because authenticity sells better than perfection.

The interview takes 5 minutes. The deck takes 30 seconds. The refinement takes however long you want. And when you stand up to present, you know every word is true.

---

## Who Built This

**Jeff J Hunter** is the creator of the AI Persona Method and founder of the world's first AI Certified Consultant program.

He runs the largest AI community (3.6M+ members) and has been featured in Entrepreneur, Forbes, ABC, and CBS. As founder of VA Staffer (150+ virtual assistants), Jeff has spent a decade building systems that let humans and AI work together effectively.

AI Presentation Maker is part of the AI Persona ecosystem — the same system Jeff uses to build his own keynotes.

---

## Want to Make Money with AI?

Most people burn API credits with nothing to show for it.

This skill gives you the pitch deck. But if you want to turn AI into actual income, you need the complete playbook.

**→ Join AI Money Group:** https://aimoneygroup.com

Learn how to build AI systems that pay for themselves.

---

## Connect

- **Website:** https://jeffjhunter.com
- **AI Persona Method:** https://aipersonamethod.com
- **AI Money Group:** https://aimoneygroup.com
- **LinkedIn:** /in/jeffjhunter

---

## License

MIT — Use freely, modify, distribute. Attribution appreciated.

---

*AI Presentation Maker — Facts, not fantasies.* 🎤

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeffjhunter",
  "slug": "ai-presentation-maker",
  "displayName": "AI Presentation Maker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771653850272,
    "commit": "https://github.com/openclaw/skills/commit/f7efa21a2e9fa17448ff43c1eeae160ff11c2341"
  },
  "history": []
}
```

### assets/presentation-helper.sh

```shell
#!/usr/bin/env bash
# presentation-helper.sh — Safe operations for AI Presentation Maker
# All user-provided input passes through code-enforced sanitization.
#
# Usage:
#   bash presentation-helper.sh <command> [args...]
#
# Commands:
#   init                        — Create workspace directories
#   save-meta                   — Validate and save presentation JSON from stdin
#   save-deck <pres_id>        — Save markdown deck from stdin
#   get-meta <pres_id>         — Read presentation metadata
#   get-deck <pres_id>         — Read markdown deck
#   list                        — List all presentations
#   delete <pres_id>           — Delete a presentation (metadata + deck)
#   archive <pres_id>          — Move to archive
#   duplicate <pres_id>        — Copy presentation with new ID
#   export-pdf <pres_id>       — Export to PDF via pandoc
#   export-pptx <pres_id>      — Export to PPTX via python-pptx
#   sanitize-string <string>   — Echo sanitized version of input

set -euo pipefail

PRES_DIR="${HOME}/workspace/presentations"
DECKS_DIR="${PRES_DIR}/decks"
EXPORTS_DIR="${PRES_DIR}/exports"
ARCHIVE_DIR="${PRES_DIR}/archive"

# ──────────────────────────────────────────────
# SANITIZATION FUNCTIONS
# ──────────────────────────────────────────────

sanitize_string() {
  local input="$1"
  local max_len="${2:-200}"
  local clean
  clean=$(printf '%s' "$input" | tr -d '`$\\!(){}|;&<>#' | sed "s/['\"]//g")
  printf '%s' "$clean" | head -c "$max_len"
}

sanitize_filename() {
  local input="$1"
  local clean
  clean=$(printf '%s' "$input" | tr -cd 'a-zA-Z0-9_-' | head -c 50)
  printf '%s' "$clean"
}

validate_path() {
  local target="$1"
  local resolved
  resolved=$(realpath -m "$target" 2>/dev/null || echo "$target")
  if [[ "$resolved" != "${PRES_DIR}"* ]]; then
    echo "ERROR: Path traversal blocked — must be within ${PRES_DIR}" >&2
    return 1
  fi
  printf '%s' "$resolved"
}

validate_json() {
  local file="$1"
  if command -v jq &>/dev/null; then
    jq empty "$file" 2>/dev/null || { echo "ERROR: Invalid JSON in $file" >&2; return 1; }
  else
    local first last
    first=$(head -c 1 "$file")
    last=$(tail -c 2 "$file" | head -c 1)
    if [[ "$first" != "{" ]] || [[ "$last" != "}" ]]; then
      echo "ERROR: File does not appear to be valid JSON" >&2
      return 1
    fi
  fi
}

# ──────────────────────────────────────────────
# COMMANDS
# ──────────────────────────────────────────────

cmd_init() {
  mkdir -p "${DECKS_DIR}" "${EXPORTS_DIR}" "${ARCHIVE_DIR}"
  echo "✅ Workspace created at ${PRES_DIR}"
}

cmd_save_meta() {
  local tmp="/tmp/pres_meta_tmp.json"
  cat > "$tmp"
  
  validate_json "$tmp"
  
  local pres_id
  if command -v jq &>/dev/null; then
    pres_id=$(jq -r '.presentation_id // empty' "$tmp")
  else
    pres_id=$(grep -o '"presentation_id": *"[^"]*"' "$tmp" | head -1 | cut -d'"' -f4)
  fi
  
  [[ -z "$pres_id" ]] && { echo "ERROR: No presentation_id in JSON" >&2; rm -f "$tmp"; return 1; }
  
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local target="${DECKS_DIR}/${safe_id}.json"
  
  validate_path "$target" >/dev/null
  
  cp "$tmp" "$target"
  rm -f "$tmp"
  echo "✅ Metadata saved: ${safe_id}.json"
}

cmd_save_deck() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local target="${DECKS_DIR}/${safe_id}.md"
  
  validate_path "$target" >/dev/null
  
  # Read markdown from stdin
  cat > "$target"
  
  if [[ -s "$target" ]]; then
    local slide_count
    slide_count=$(grep -c "^## " "$target" 2>/dev/null || echo 0)
    echo "✅ Deck saved: ${safe_id}.md (${slide_count} slides)"
  else
    echo "ERROR: Deck file is empty" >&2
    return 1
  fi
}

cmd_get_meta() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local target="${DECKS_DIR}/${safe_id}.json"
  
  validate_path "$target" >/dev/null
  [[ -f "$target" ]] || { echo "ERROR: Presentation not found: ${safe_id}" >&2; return 1; }
  
  cat "$target"
}

cmd_get_deck() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local target="${DECKS_DIR}/${safe_id}.md"
  
  validate_path "$target" >/dev/null
  [[ -f "$target" ]] || { echo "ERROR: Deck not found: ${safe_id}" >&2; return 1; }
  
  cat "$target"
}

cmd_list() {
  if [[ ! -d "$DECKS_DIR" ]] || [[ -z "$(ls -A "$DECKS_DIR"/*.json 2>/dev/null)" ]]; then
    echo "No presentations found."
    return 0
  fi
  
  for f in "${DECKS_DIR}"/*.json; do
    [[ -f "$f" ]] || continue
    
    local name created slide_count angle
    if command -v jq &>/dev/null; then
      name=$(jq -r '.name // "Untitled"' "$f")
      created=$(jq -r '.created // "Unknown"' "$f")
      angle=$(jq -r '.angle.title // "No angle"' "$f")
      slide_count=$(jq -r '.slides | length // 0' "$f")
    else
      name=$(grep -o '"name": *"[^"]*"' "$f" | head -1 | cut -d'"' -f4)
      created=$(grep -o '"created": *"[^"]*"' "$f" | head -1 | cut -d'"' -f4)
      angle=$(grep -o '"title": *"[^"]*"' "$f" | head -1 | cut -d'"' -f4)
      slide_count="?"
    fi
    
    local pres_id
    pres_id=$(basename "$f" .json)
    printf '%-12s %-30s %-25s %s slides  %s\n' "$pres_id" "${name:0:29}" "${angle:0:24}" "$slide_count" "${created:0:10}"
  done
}

cmd_delete() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  
  local meta="${DECKS_DIR}/${safe_id}.json"
  local deck="${DECKS_DIR}/${safe_id}.md"
  
  validate_path "$meta" >/dev/null
  validate_path "$deck" >/dev/null
  
  local deleted=0
  [[ -f "$meta" ]] && { rm -f "$meta"; deleted=$((deleted + 1)); }
  [[ -f "$deck" ]] && { rm -f "$deck"; deleted=$((deleted + 1)); }
  
  # Also remove exports
  rm -f "${EXPORTS_DIR}/${safe_id}".*  2>/dev/null
  
  if [[ $deleted -gt 0 ]]; then
    echo "✅ Deleted: ${safe_id} (${deleted} files)"
  else
    echo "ERROR: Presentation not found: ${safe_id}" >&2
    return 1
  fi
}

cmd_archive() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  
  local meta_src="${DECKS_DIR}/${safe_id}.json"
  local deck_src="${DECKS_DIR}/${safe_id}.md"
  
  validate_path "$meta_src" >/dev/null
  
  local moved=0
  [[ -f "$meta_src" ]] && { mv "$meta_src" "${ARCHIVE_DIR}/"; moved=$((moved + 1)); }
  [[ -f "$deck_src" ]] && { mv "$deck_src" "${ARCHIVE_DIR}/"; moved=$((moved + 1)); }
  
  if [[ $moved -gt 0 ]]; then
    echo "✅ Archived: ${safe_id}"
  else
    echo "ERROR: Presentation not found: ${safe_id}" >&2
    return 1
  fi
}

cmd_duplicate() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  
  local meta_src="${DECKS_DIR}/${safe_id}.json"
  local deck_src="${DECKS_DIR}/${safe_id}.md"
  
  [[ -f "$meta_src" ]] || { echo "ERROR: Presentation not found: ${safe_id}" >&2; return 1; }
  
  # Generate new ID
  local new_id
  new_id="pres_$(head -c 4 /dev/urandom | od -An -tx1 | tr -d ' ')"
  local safe_new_id
  safe_new_id=$(sanitize_filename "$new_id")
  
  local meta_dst="${DECKS_DIR}/${safe_new_id}.json"
  local deck_dst="${DECKS_DIR}/${safe_new_id}.md"
  
  # Copy metadata with new ID
  if command -v jq &>/dev/null; then
    jq --arg id "$safe_new_id" --arg now "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
      '.presentation_id = $id | .created = $now | .updated = $now | .name = .name + " (copy)"' \
      "$meta_src" > "$meta_dst"
  else
    sed "s/\"presentation_id\": *\"[^\"]*\"/\"presentation_id\": \"${safe_new_id}\"/" "$meta_src" > "$meta_dst"
  fi
  
  # Copy deck
  [[ -f "$deck_src" ]] && cp "$deck_src" "$deck_dst"
  
  echo "✅ Duplicated: ${safe_id} → ${safe_new_id}"
  echo "New ID: ${safe_new_id}"
}

cmd_export_pdf() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local deck="${DECKS_DIR}/${safe_id}.md"
  local output="${EXPORTS_DIR}/${safe_id}.pdf"
  
  validate_path "$deck" >/dev/null
  [[ -f "$deck" ]] || { echo "ERROR: Deck not found: ${safe_id}" >&2; return 1; }
  
  command -v pandoc &>/dev/null || { echo "ERROR: pandoc not installed. Install with your package manager." >&2; return 1; }
  
  pandoc "$deck" -o "$output" --pdf-engine=xelatex 2>/dev/null || \
  pandoc "$deck" -o "$output" 2>/dev/null || \
  { echo "ERROR: PDF export failed. Try: pandoc $deck -o $output" >&2; return 1; }
  
  echo "✅ PDF exported: ${output}"
}

cmd_export_pptx() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local deck="${DECKS_DIR}/${safe_id}.md"
  local meta="${DECKS_DIR}/${safe_id}.json"
  local output="${EXPORTS_DIR}/${safe_id}.pptx"
  
  validate_path "$deck" >/dev/null
  [[ -f "$deck" ]] || { echo "ERROR: Deck not found: ${safe_id}" >&2; return 1; }
  
  python3 -c "import pptx" 2>/dev/null || { echo "ERROR: python-pptx not installed. Install with: pip install python-pptx" >&2; return 1; }
  
  # Generate PPTX using the export script
  local script_dir
  script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  
  local export_script="${script_dir}/../references/export-pptx.py"
  [[ -f "$export_script" ]] || export_script="${script_dir}/export-pptx.py"
  
  if [[ -f "$export_script" ]]; then
    python3 "$export_script" "$deck" "$output" "$meta"
  else
    echo "ERROR: export-pptx.py not found" >&2
    return 1
  fi
  
  echo "✅ PPTX exported: ${output}"
}

cmd_export_html() {
  local pres_id="$1"
  local theme="${2:-gradient}"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local deck="${DECKS_DIR}/${safe_id}.md"
  local meta="${DECKS_DIR}/${safe_id}.json"
  local output="${EXPORTS_DIR}/${safe_id}.html"
  
  validate_path "$deck" >/dev/null
  [[ -f "$deck" ]] || { echo "ERROR: Deck not found: ${safe_id}" >&2; return 1; }
  
  which python3 &>/dev/null || { echo "ERROR: python3 not found" >&2; return 1; }
  
  local script_dir
  script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  
  local export_script="${script_dir}/../references/export-html-slides.py"
  [[ -f "$export_script" ]] || export_script="${script_dir}/export-html-slides.py"
  
  if [[ -f "$export_script" ]]; then
    local meta_arg=""
    [[ -f "$meta" ]] && meta_arg="$meta"
    python3 "$export_script" "$deck" "$output" $meta_arg --theme "$theme"
  else
    echo "ERROR: export-html-slides.py not found" >&2
    return 1
  fi
}

cmd_export_gamma() {
  local pres_id="$1"
  local safe_id
  safe_id=$(sanitize_filename "$pres_id")
  local deck="${DECKS_DIR}/${safe_id}.md"
  local output="${EXPORTS_DIR}/${safe_id}_gamma.md"
  
  validate_path "$deck" >/dev/null
  [[ -f "$deck" ]] || { echo "ERROR: Deck not found: ${safe_id}" >&2; return 1; }
  
  local script_dir
  script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  
  local export_script="${script_dir}/../references/export-gamma.sh"
  [[ -f "$export_script" ]] || export_script="${script_dir}/export-gamma.sh"
  
  if [[ -f "$export_script" ]]; then
    bash "$export_script" "$deck" "$output"
  else
    echo "ERROR: export-gamma.sh not found" >&2
    return 1
  fi
}

cmd_sanitize_string() {
  sanitize_string "$1" "${2:-200}"
}

# ──────────────────────────────────────────────
# MAIN DISPATCH
# ──────────────────────────────────────────────

case "${1:-}" in
  init)             cmd_init ;;
  save-meta)        cmd_save_meta ;;
  save-deck)        cmd_save_deck "${2:?ERROR: pres_id required}" ;;
  get-meta)         cmd_get_meta "${2:?ERROR: pres_id required}" ;;
  get-deck)         cmd_get_deck "${2:?ERROR: pres_id required}" ;;
  list)             cmd_list ;;
  delete)           cmd_delete "${2:?ERROR: pres_id required}" ;;
  archive)          cmd_archive "${2:?ERROR: pres_id required}" ;;
  duplicate)        cmd_duplicate "${2:?ERROR: pres_id required}" ;;
  export-pdf)       cmd_export_pdf "${2:?ERROR: pres_id required}" ;;
  export-pptx)      cmd_export_pptx "${2:?ERROR: pres_id required}" ;;
  export-html)      cmd_export_html "${2:?ERROR: pres_id required}" "${3:-gradient}" ;;
  export-gamma)     cmd_export_gamma "${2:?ERROR: pres_id required}" ;;
  sanitize-string)  cmd_sanitize_string "${2:?ERROR: string required}" "${3:-200}" ;;
  *)
    echo "presentation-helper.sh — Safe operations for AI Presentation Maker"
    echo ""
    echo "Commands:"
    echo "  init                        Create workspace"
    echo "  save-meta                   Save presentation JSON from stdin"
    echo "  save-deck <pres_id>         Save markdown deck from stdin"
    echo "  get-meta <pres_id>          Read presentation metadata"
    echo "  get-deck <pres_id>          Read markdown deck"
    echo "  list                        List all presentations"
    echo "  delete <pres_id>            Delete presentation"
    echo "  archive <pres_id>           Move to archive"
    echo "  duplicate <pres_id>         Copy with new ID"
    echo "  export-pdf <pres_id>        Export to PDF"
    echo "  export-pptx <pres_id>       Export to PPTX"
    echo "  export-html <pres_id> [theme]  Export to HTML slides (dark/light/gradient)"
    echo "  export-gamma <pres_id>      Export for Gamma.app import"
    echo "  sanitize-string <str> [max] Sanitize input"
    ;;
esac
```

### references/export-gamma.sh

```shell
#!/usr/bin/env bash
# export-gamma.sh — Convert a Presentation Maker deck to Gamma.app import format
#
# Gamma imports markdown with these rules:
# - Each ## heading becomes a new card (slide)
# - Supports bold, italic, lists, tables, blockquotes
# - Speaker notes are NOT imported — strip them
# - No HTML — pure markdown only
# - Less formatting = better auto-styling by Gamma
# - Horizontal rules (---) separate cards
# - Images via ![alt](url) if hosted
#
# Usage:
#   bash export-gamma.sh <deck.md> <output.md>

set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: bash export-gamma.sh <deck.md> <output.md>"
  exit 1
fi

INPUT="$1"
OUTPUT="$2"

[[ -f "$INPUT" ]] || { echo "ERROR: File not found: $INPUT" >&2; exit 1; }

# Process the markdown:
# 1. Remove speaker notes blocks (everything between "**Speaker Notes" and the next --- or ##)
# 2. Remove lines starting with > (blockquote notes)
# 3. Remove "**What to say:**", "**What NOT to say:**", "**Timing:**", "**Visual aids:**" lines
# 4. Remove empty lines that result from stripping
# 5. Clean up multiple blank lines
# 6. Remove "Slide N: " prefix from headings
# 7. Keep everything else (clean content)

awk '
  BEGIN { in_notes = 0; skip_next_rule = 0 }

  # Detect speaker notes start
  /\*\*Speaker Notes/ { in_notes = 1; next }
  /\*\*What to say/ { in_notes = 1; next }
  /\*\*Say:\*\*/ { in_notes = 1; next }
  /\*\*What NOT to say/ { in_notes = 1; next }
  /\*\*Don.t say/ { in_notes = 1; next }
  /\*\*Timing:\*\*/ { next }
  /\*\*Visual aids:\*\*/ { next }

  # End notes on heading or horizontal rule
  /^## / { in_notes = 0 }
  /^---$/ {
    if (in_notes) { in_notes = 0; next }
    # Print separator for Gamma card breaks
    print "---"
    next
  }

  # Skip if in notes
  in_notes { next }

  # Skip blockquote lines that are speaker note style
  /^> \*\*Speaker/ { next }
  /^> \*\*Say/ { next }
  /^> \*\*Don/ { next }
  /^> \*\*Timing/ { next }
  /^> \*\*Visual/ { next }

  # Clean "Slide N: " prefix from headings
  /^## Slide [0-9]+: / {
    sub(/^## Slide [0-9]+: /, "## ")
    print
    next
  }

  # Remove the "Generated by" footer
  /Generated by AI Presentation Maker/ { next }
  /Facts, not fantasies/ { next }

  # Print everything else
  { print }
' "$INPUT" | \
# Clean up multiple blank lines (max 2 consecutive)
awk '
  /^$/ { blank++; if (blank <= 2) print; next }
  { blank = 0; print }
' > "$OUTPUT"

# Count cards (## headings)
CARDS=$(grep -c "^## " "$OUTPUT" 2>/dev/null || echo 0)
TITLE=$(head -1 "$OUTPUT" | sed 's/^# //')

echo "✅ Gamma export ready: $OUTPUT"
echo "   Title: $TITLE"
echo "   Cards: $CARDS"
echo ""
echo "📋 To import into Gamma:"
echo "   1. Go to gamma.app → New → Import"
echo "   2. Choose 'Paste text' or upload the .md file"
echo "   3. Gamma will auto-style each ## heading as a card"
echo "   4. Choose a theme and hit 'Generate'"
```

### references/export-html-slides.py

```python
#!/usr/bin/env python3
"""
export-html-slides.py — Convert a Presentation Maker markdown deck to beautiful HTML slides.
Zero dependencies beyond Python 3 standard library.

Features:
- Full-screen slide presentation in browser
- Keyboard navigation (arrow keys, space)
- Print-optimized (each slide = one page)
- Speaker notes toggle (press 'N')
- Progress bar
- Dark/light theme toggle
- Self-contained single HTML file

Usage:
  python3 export-html-slides.py <deck.md> <output.html> [metadata.json] [--theme dark|light|gradient]
"""

import sys
import re
import json
from pathlib import Path
from html import escape


def parse_markdown_slides(md_path: str) -> dict:
    """Parse markdown into title + slides with content and speaker notes."""
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    title_text = ""
    subtitle_text = ""
    slides = []
    current_slide = None
    in_notes = False

    for line in content.split('\n'):
        # Main title
        if line.startswith('# ') and not line.startswith('## '):
            title_text = line[2:].strip()
            continue

        # Subtitle line (italic)
        if line.startswith('*') and not title_text == "" and not slides:
            subtitle_text = line.strip('* ')
            continue

        # New slide
        if line.startswith('## '):
            if current_slide:
                slides.append(current_slide)
            title = line[3:].strip()
            title = re.sub(r'^Slide \d+:\s*', '', title)
            current_slide = {
                'title': title,
                'content': [],
                'notes': [],
                'raw_content': ''
            }
            in_notes = False
            continue

        if not current_slide:
            continue

        # Detect speaker notes section
        if '**Speaker Notes' in line or '**What to say' in line or '**Say:**' in line:
            in_notes = True
            continue

        # Horizontal rule resets notes
        if line.strip() == '---':
            in_notes = False
            continue

        if in_notes:
            clean = line.strip()
            clean = re.sub(r'^>\s*', '', clean)
            if clean:
                current_slide['notes'].append(clean)
        else:
            stripped = line.strip()
            if stripped and stripped != '---':
                current_slide['content'].append(line)

    if current_slide:
        slides.append(current_slide)

    return {
        'title': title_text,
        'subtitle': subtitle_text,
        'slides': slides
    }


def md_to_html(lines: list) -> str:
    """Convert markdown lines to HTML."""
    html_parts = []
    in_list = False
    in_table = False
    table_rows = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if in_list:
                html_parts.append('</ul>')
                in_list = False
            continue

        # Table detection
        if '|' in stripped and stripped.startswith('|'):
            cells = [c.strip() for c in stripped.split('|')[1:-1]]
            if all(re.match(r'^[-:]+$', c) for c in cells):
                continue  # Skip separator row
            if not in_table:
                in_table = True
                html_parts.append('<table>')
                tag = 'th'
            else:
                tag = 'td'
            row = ''.join(f'<{tag}>{escape(c)}</{tag}>' for c in cells)
            html_parts.append(f'<tr>{row}</tr>')
            continue
        elif in_table:
            html_parts.append('</table>')
            in_table = False

        # List items
        if re.match(r'^[-*•]\s', stripped):
            if not in_list:
                html_parts.append('<ul>')
                in_list = True
            item = re.sub(r'^[-*•]\s+', '', stripped)
            item = apply_inline(item)
            html_parts.append(f'<li>{item}</li>')
            continue

        # Numbered list
        if re.match(r'^\d+\.\s', stripped):
            item = re.sub(r'^\d+\.\s+', '', stripped)
            item = apply_inline(item)
            html_parts.append(f'<li>{item}</li>')
            continue

        if in_list:
            html_parts.append('</ul>')
            in_list = False

        # Blockquote
        if stripped.startswith('>'):
            text = apply_inline(stripped.lstrip('> '))
            html_parts.append(f'<blockquote>{text}</blockquote>')
            continue

        # Regular paragraph
        text = apply_inline(stripped)
        html_parts.append(f'<p>{text}</p>')

    if in_list:
        html_parts.append('</ul>')
    if in_table:
        html_parts.append('</table>')

    return '\n'.join(html_parts)


def apply_inline(text: str) -> str:
    """Apply inline markdown formatting."""
    # Bold
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    # Italic
    text = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', text)
    # Code
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    # Links
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    return text


def generate_html(data: dict, metadata: dict = None, theme: str = "gradient") -> str:
    """Generate a complete self-contained HTML presentation."""

    slides_html = []

    # Title slide
    speaker_info = ""
    if metadata:
        sp = metadata.get('speaker', {})
        parts = [sp.get('name', ''), sp.get('title', '')]
        speaker_info = ' — '.join(p for p in parts if p)

    slides_html.append(f"""
    <section class="slide title-slide">
      <div class="slide-content">
        <h1>{escape(data['title'])}</h1>
        <p class="subtitle">{escape(speaker_info or data['subtitle'])}</p>
      </div>
    </section>""")

    # Content slides
    for i, slide in enumerate(data['slides']):
        content_html = md_to_html(slide['content'])
        notes_html = ''
        if slide['notes']:
            notes_items = '\n'.join(f'<li>{apply_inline(escape(n))}</li>' for n in slide['notes'])
            notes_html = f'<div class="speaker-notes"><h4>Speaker Notes</h4><ul>{notes_items}</ul></div>'

        slides_html.append(f"""
    <section class="slide" data-index="{i + 1}">
      <div class="slide-content">
        <h2>{escape(slide['title'])}</h2>
        <div class="body">{content_html}</div>
      </div>
      {notes_html}
    </section>""")

    all_slides = '\n'.join(slides_html)
    total = len(data['slides']) + 1

    # Theme colors
    themes = {
        "dark": {
            "bg": "#1a1a2e",
            "card": "#16213e",
            "text": "#e8e8e8",
            "accent": "#4a90d9",
            "highlight": "#e94560",
            "title_bg": "linear-gradient(135deg, #0f3460 0%, #1a1a2e 100%)",
        },
        "light": {
            "bg": "#f5f5f5",
            "card": "#ffffff",
            "text": "#2d2d2d",
            "accent": "#4a90d9",
            "highlight": "#e74c3c",
            "title_bg": "linear-gradient(135deg, #4a90d9 0%, #357abd 100%)",
        },
        "gradient": {
            "bg": "#0f0c29",
            "card": "rgba(255,255,255,0.05)",
            "text": "#f0f0f0",
            "accent": "#302b63",
            "highlight": "#24c6dc",
            "title_bg": "linear-gradient(135deg, #24c6dc 0%, #514a9d 50%, #302b63 100%)",
        },
        "terminal": {
            "bg": "#1A1A1A",
            "card": "#252525",
            "text": "#FFFFFF",
            "accent": "#333333",
            "highlight": "#00E676",
            "title_bg": "linear-gradient(135deg, #252525 0%, #1A1A1A 100%)",
        },
        "executive": {
            "bg": "#0D1B2A",
            "card": "#1B2838",
            "text": "#FFFFFF",
            "accent": "#2D3F52",
            "highlight": "#FFB700",
            "title_bg": "linear-gradient(135deg, #1B2838 0%, #0D1B2A 100%)",
        },
        "spark": {
            "bg": "#0f0c29",
            "card": "rgba(255,255,255,0.05)",
            "text": "#f0f0f0",
            "accent": "#302b63",
            "highlight": "#24c6dc",
            "title_bg": "linear-gradient(135deg, #24c6dc 0%, #514a9d 50%, #302b63 100%)",
        },
        "clean": {
            "bg": "#FFFFFF",
            "card": "#F8F8F8",
            "text": "#1A1A1A",
            "accent": "#E0E0E0",
            "highlight": "#E63946",
            "title_bg": "linear-gradient(135deg, #E63946 0%, #C5303C 100%)",
        },
    }
    t = themes.get(theme, themes["gradient"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(data['title'])}</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

  *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

  :root {{
    --bg: {t['bg']};
    --card: {t['card']};
    --text: {t['text']};
    --accent: {t['accent']};
    --highlight: {t['highlight']};
    --title-bg: {t['title_bg']};
  }}

  body {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background: var(--bg);
    color: var(--text);
    overflow: hidden;
    height: 100vh;
    width: 100vw;
  }}

  /* ── SLIDE CONTAINER ── */
  .deck {{ position: relative; width: 100vw; height: 100vh; }}

  .slide {{
    position: absolute;
    top: 0; left: 0;
    width: 100vw;
    height: 100vh;
    display: none;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 5vh 8vw;
    opacity: 0;
    transition: opacity 0.4s ease;
  }}
  .slide.active {{ display: flex; opacity: 1; }}

  .slide-content {{
    max-width: 1100px;
    width: 100%;
  }}

  /* ── TITLE SLIDE ── */
  .title-slide {{
    background: var(--title-bg);
    text-align: center;
  }}
  .title-slide h1 {{
    font-size: clamp(2.5rem, 5vw, 4.5rem);
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.1;
    margin-bottom: 1rem;
    color: #fff;
  }}
  .title-slide .subtitle {{
    font-size: clamp(1rem, 2vw, 1.5rem);
    font-weight: 300;
    opacity: 0.85;
    color: #fff;
  }}

  /* ── CONTENT SLIDES ── */
  .slide:not(.title-slide) {{
    background: var(--bg);
  }}
  h2 {{
    font-size: clamp(1.8rem, 3.5vw, 3rem);
    font-weight: 700;
    margin-bottom: 2rem;
    color: var(--highlight);
    letter-spacing: -0.01em;
  }}
  .body {{ font-size: clamp(1rem, 1.8vw, 1.35rem); line-height: 1.7; }}
  .body p {{ margin-bottom: 1rem; }}
  .body ul {{ margin: 1rem 0 1rem 1.5rem; }}
  .body li {{ margin-bottom: 0.6rem; }}
  .body strong {{ color: var(--highlight); font-weight: 600; }}
  .body table {{
    width: 100%;
    border-collapse: collapse;
    margin: 1.5rem 0;
  }}
  .body th, .body td {{
    padding: 0.75rem 1rem;
    text-align: left;
    border-bottom: 1px solid rgba(255,255,255,0.1);
  }}
  .body th {{ font-weight: 600; color: var(--highlight); }}
  .body blockquote {{
    border-left: 4px solid var(--highlight);
    padding: 0.5rem 1.5rem;
    margin: 1rem 0;
    opacity: 0.9;
    font-style: italic;
  }}
  .body code {{
    background: rgba(255,255,255,0.1);
    padding: 0.15em 0.4em;
    border-radius: 4px;
    font-size: 0.9em;
  }}
  .body a {{ color: var(--highlight); text-decoration: underline; }}

  /* ── SPEAKER NOTES ── */
  .speaker-notes {{
    display: none;
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    background: rgba(0,0,0,0.92);
    color: #ccc;
    padding: 1.5rem 3rem;
    font-size: 0.85rem;
    max-height: 35vh;
    overflow-y: auto;
    border-top: 2px solid var(--highlight);
    z-index: 100;
  }}
  .speaker-notes h4 {{ color: var(--highlight); margin-bottom: 0.5rem; }}
  .speaker-notes ul {{ margin-left: 1.2rem; }}
  .speaker-notes li {{ margin-bottom: 0.3rem; }}
  body.show-notes .slide.active .speaker-notes {{ display: block; }}

  /* ── PROGRESS BAR ── */
  .progress {{
    position: fixed;
    bottom: 0;
    left: 0;
    height: 4px;
    background: var(--highlight);
    transition: width 0.3s ease;
    z-index: 200;
  }}

  /* ── CONTROLS ── */
  .controls {{
    position: fixed;
    top: 1.5rem;
    right: 2rem;
    display: flex;
    gap: 0.5rem;
    z-index: 200;
    opacity: 0.3;
    transition: opacity 0.3s;
  }}
  .controls:hover {{ opacity: 1; }}
  .controls button {{
    background: rgba(255,255,255,0.1);
    border: 1px solid rgba(255,255,255,0.2);
    color: var(--text);
    padding: 0.4rem 0.8rem;
    border-radius: 6px;
    cursor: pointer;
    font-size: 0.75rem;
    font-family: inherit;
  }}
  .controls button:hover {{ background: rgba(255,255,255,0.2); }}
  .controls button.active {{ background: var(--highlight); color: #fff; }}

  .slide-counter {{
    position: fixed;
    bottom: 1.5rem;
    right: 2rem;
    font-size: 0.8rem;
    opacity: 0.4;
    z-index: 200;
  }}

  /* ── PRINT STYLES ── */
  @media print {{
    body {{ overflow: visible; background: #fff; color: #222; }}
    .deck {{ position: static; }}
    .slide {{
      position: relative !important;
      display: flex !important;
      opacity: 1 !important;
      page-break-after: always;
      height: 100vh;
      width: 100vw;
      background: #fff !important;
      color: #222 !important;
    }}
    .title-slide {{
      background: var(--title-bg) !important;
      color: #fff !important;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    h2 {{ color: #333 !important; }}
    .body strong {{ color: #333 !important; font-weight: 700; }}
    .body th {{ color: #333 !important; }}
    .body td, .body th {{ border-bottom-color: #ddd !important; }}
    .speaker-notes {{ display: none !important; }}
    .controls, .slide-counter, .progress {{ display: none !important; }}
  }}

  /* ── RESPONSIVE ── */
  @media (max-width: 768px) {{
    .slide {{ padding: 3vh 5vw; }}
    .controls {{ top: 0.5rem; right: 0.5rem; }}
  }}
</style>
</head>
<body>

<div class="controls">
  <button onclick="toggleNotes()" id="notesBtn" title="Toggle speaker notes (N)">Notes</button>
  <button onclick="window.print()" title="Print / Save as PDF">Print</button>
</div>

<div class="deck" id="deck">
{all_slides}
</div>

<div class="progress" id="progress"></div>
<div class="slide-counter" id="counter"></div>

<script>
  let current = 0;
  const slides = document.querySelectorAll('.slide');
  const total = slides.length;

  function showSlide(n) {{
    slides.forEach(s => s.classList.remove('active'));
    current = Math.max(0, Math.min(n, total - 1));
    slides[current].classList.add('active');
    document.getElementById('progress').style.width = ((current + 1) / total * 100) + '%';
    document.getElementById('counter').textContent = (current + 1) + ' / ' + total;
  }}

  function next() {{ showSlide(current + 1); }}
  function prev() {{ showSlide(current - 1); }}

  function toggleNotes() {{
    document.body.classList.toggle('show-notes');
    document.getElementById('notesBtn').classList.toggle('active');
  }}

  document.addEventListener('keydown', e => {{
    if (e.key === 'ArrowRight' || e.key === ' ') {{ e.preventDefault(); next(); }}
    else if (e.key === 'ArrowLeft') {{ e.preventDefault(); prev(); }}
    else if (e.key === 'n' || e.key === 'N') {{ toggleNotes(); }}
    else if (e.key === 'Home') {{ showSlide(0); }}
    else if (e.key === 'End') {{ showSlide(total - 1); }}
  }});

  // Touch support
  let touchStartX = 0;
  document.addEventListener('touchstart', e => {{ touchStartX = e.touches[0].clientX; }});
  document.addEventListener('touchend', e => {{
    const diff = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(diff) > 50) {{ diff > 0 ? prev() : next(); }}
  }});

  showSlide(0);
</script>

</body>
</html>"""


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 export-html-slides.py <deck.md> <output.html> [metadata.json] [--theme dark|light|gradient]")
        sys.exit(1)

    md_path = sys.argv[1]
    output_path = sys.argv[2]
    meta_path = None
    theme = "gradient"

    for i, arg in enumerate(sys.argv[3:], 3):
        if arg == '--theme' and i + 1 < len(sys.argv):
            theme = sys.argv[i + 1]
        elif not arg.startswith('--') and arg.endswith('.json'):
            meta_path = arg

    metadata = None
    if meta_path and Path(meta_path).exists():
        with open(meta_path, 'r', encoding='utf-8') as f:
            metadata = json.load(f)

    data = parse_markdown_slides(md_path)
    if not data['slides']:
        print("ERROR: No slides found in markdown", file=sys.stderr)
        sys.exit(1)

    html = generate_html(data, metadata, theme)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"✅ HTML slides saved: {output_path} ({len(data['slides']) + 1} slides, theme: {theme})")


if __name__ == '__main__':
    main()
```

### references/export-pptx.py

```python
#!/usr/bin/env python3
"""
export-pptx.py — Convert a Presentation Maker markdown deck to PPTX.
Requires: python-pptx (pip install python-pptx)

Usage:
  python3 export-pptx.py <deck.md> <output.pptx> [metadata.json]
"""

import sys
import re
import json
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.enum.text import PP_ALIGN
except ImportError:
    print("ERROR: python-pptx not installed. Run: pip install python-pptx", file=sys.stderr)
    sys.exit(1)


def parse_markdown_slides(md_path: str) -> list:
    """Parse markdown file into slide objects."""
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    slides = []
    current_slide = None

    for line in content.split('\n'):
        # Title slide (# heading)
        if line.startswith('# ') and not line.startswith('## '):
            if current_slide:
                slides.append(current_slide)
            current_slide = {
                'type': 'title',
                'title': line[2:].strip(),
                'content': [],
                'speaker_notes': []
            }
        # Regular slide (## heading)
        elif line.startswith('## '):
            if current_slide:
                slides.append(current_slide)
            # Extract slide title (remove "Slide N: " prefix if present)
            title = line[3:].strip()
            title = re.sub(r'^Slide \d+:\s*', '', title)
            current_slide = {
                'type': 'content',
                'title': title,
                'content': [],
                'speaker_notes': []
            }
        # Speaker notes marker
        elif current_slide and ('**Speaker Notes' in line or '**Say:**' in line or '**What to say' in line):
            current_slide['_in_notes'] = True
        elif current_slide and line.startswith('---'):
            if current_slide.get('_in_notes'):
                current_slide.pop('_in_notes', None)
        elif current_slide:
            if current_slide.get('_in_notes'):
                # Clean markdown formatting for notes
                clean = re.sub(r'\*\*([^*]+)\*\*', r'\1', line.strip())
                clean = re.sub(r'^>\s*', '', clean)
                if clean:
                    current_slide['speaker_notes'].append(clean)
            else:
                clean = line.strip()
                if clean and not clean.startswith('>'):
                    current_slide['content'].append(clean)

    if current_slide:
        slides.append(current_slide)

    # Clean up internal flags
    for s in slides:
        s.pop('_in_notes', None)

    return slides


def create_pptx(slides: list, output_path: str, metadata: dict = None):
    """Generate a PPTX file from parsed slides."""
    prs = Presentation()

    # Set slide dimensions (widescreen 16:9)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    for slide_data in slides:
        if slide_data['type'] == 'title':
            # Title slide
            layout = prs.slide_layouts[0]  # Title Slide layout
            slide = prs.slides.add_slide(layout)

            title = slide.shapes.title
            if title:
                title.text = slide_data['title']
                title.text_frame.paragraphs[0].font.size = Pt(36)

            # Add subtitle from metadata
            if metadata and slide.placeholders:
                for ph in slide.placeholders:
                    if ph.placeholder_format.idx == 1:  # Subtitle
                        speaker = metadata.get('speaker', {})
                        subtitle_parts = []
                        if speaker.get('name'):
                            subtitle_parts.append(speaker['name'])
                        if speaker.get('title'):
                            subtitle_parts.append(speaker['title'])
                        ph.text = ' — '.join(subtitle_parts)
                        break

        else:
            # Content slide
            layout = prs.slide_layouts[1]  # Title and Content layout
            slide = prs.slides.add_slide(layout)

            # Set title
            title = slide.shapes.title
            if title:
                title.text = slide_data['title']
                title.text_frame.paragraphs[0].font.size = Pt(28)

            # Set content
            content_text = '\n'.join(slide_data['content'])
            # Clean markdown formatting
            content_text = re.sub(r'\*\*([^*]+)\*\*', r'\1', content_text)
            content_text = re.sub(r'\*([^*]+)\*', r'\1', content_text)
            content_text = re.sub(r'^- ', '• ', content_text, flags=re.MULTILINE)
            content_text = re.sub(r'^\d+\. ', '• ', content_text, flags=re.MULTILINE)

            for ph in slide.placeholders:
                if ph.placeholder_format.idx == 1:  # Content area
                    ph.text = content_text
                    for para in ph.text_frame.paragraphs:
                        para.font.size = Pt(18)
                    break

        # Add speaker notes
        if slide_data['speaker_notes']:
            notes_text = '\n'.join(slide_data['speaker_notes'])
            notes_slide = slide.notes_slide
            notes_slide.notes_text_frame.text = notes_text

    prs.save(output_path)
    print(f"✅ PPTX saved: {output_path} ({len(slides)} slides)")


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 export-pptx.py <deck.md> <output.pptx> [metadata.json]")
        sys.exit(1)

    md_path = sys.argv[1]
    output_path = sys.argv[2]
    meta_path = sys.argv[3] if len(sys.argv) > 3 else None

    metadata = None
    if meta_path and Path(meta_path).exists():
        with open(meta_path, 'r', encoding='utf-8') as f:
            metadata = json.load(f)

    slides = parse_markdown_slides(md_path)
    if not slides:
        print("ERROR: No slides found in markdown file", file=sys.stderr)
        sys.exit(1)

    create_pptx(slides, output_path, metadata)


if __name__ == '__main__':
    main()
```

### references/slide-templates.py

```python
#!/usr/bin/env python3
"""
slide-templates.py — Premade slide templates with theme support.

Generates individual per-slide HTML files OR a combined deck.
Each slide type has a layout optimized for stage presentations (1280x720).

THEMES:
  terminal  — Dark + green accent, terminal window frames (hacker/tech vibe)
  executive — Dark navy + gold, clean lines (corporate/boardroom)
  spark     — Gradient purple/teal, modern curves (startup/founder)
  clean     — White + charcoal, Swiss-style minimal (professional/universal)

SLIDE TYPES:
  title            — Hero title + subtitle + speaker name
  section          — Section divider with large heading
  text             — Simple text slide (bullets or paragraphs)
  text_and_image   — Split layout: text left, image right
  big_number       — One massive stat as the hero element
  comparison       — Side-by-side columns (before/after, us/them)
  screenshot       — Full-width image with caption overlay
  quote            — Large pull quote with attribution
  timeline         — Horizontal or vertical timeline steps
  qr_code          — QR code hero with call to action
  closing          — Final CTA slide with links/contact

Usage:
  python3 slide-templates.py --list-themes
  python3 slide-templates.py --list-types
  python3 slide-templates.py --theme terminal --type title --title "My Talk" --subtitle "The Real Story" --speaker "Jeff J Hunter" --output slide_01.html
  python3 slide-templates.py --theme spark --type big_number --number "71" --label "Leads Imported" --context "In under 5 minutes" --output slide_04.html
"""

import sys
import argparse
from html import escape

# ══════════════════════════════════════════════
# THEME DEFINITIONS
# ══════════════════════════════════════════════

THEMES = {
    "terminal": {
        "name": "Terminal",
        "description": "Dark + green accent, terminal window frames. Hacker/tech vibe.",
        "bg": "#1A1A1A",
        "card_bg": "#252525",
        "text": "#FFFFFF",
        "muted": "#B3B3B3",
        "accent": "#00E676",
        "accent_dark": "#00C853",
        "border": "#333333",
        "font_heading": "'Roboto', sans-serif",
        "font_body": "'Roboto', sans-serif",
        "font_mono": "'Roboto Mono', monospace",
        "google_fonts": "Roboto:wght@400;700;900&family=Roboto+Mono:wght@400;700",
        "has_terminal_frame": True,
        "heading_transform": "uppercase",
        "heading_spacing": "2px",
    },
    "executive": {
        "name": "Executive",
        "description": "Dark navy + gold, clean lines. Corporate/boardroom.",
        "bg": "#0D1B2A",
        "card_bg": "#1B2838",
        "text": "#FFFFFF",
        "muted": "#8899AA",
        "accent": "#FFB700",
        "accent_dark": "#E5A500",
        "border": "#2D3F52",
        "font_heading": "'Playfair Display', serif",
        "font_body": "'Source Sans 3', sans-serif",
        "font_mono": "'Source Code Pro', monospace",
        "google_fonts": "Playfair+Display:wght@700;900&family=Source+Sans+3:wght@400;600&family=Source+Code+Pro:wght@400;600",
        "has_terminal_frame": False,
        "heading_transform": "none",
        "heading_spacing": "0",
    },
    "spark": {
        "name": "Spark",
        "description": "Gradient purple/teal, modern curves. Startup/founder.",
        "bg": "#0f0c29",
        "card_bg": "rgba(255,255,255,0.06)",
        "text": "#F0F0F0",
        "muted": "#A0B0C0",
        "accent": "#24C6DC",
        "accent_dark": "#514A9D",
        "border": "rgba(255,255,255,0.1)",
        "font_heading": "'Space Grotesk', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "google_fonts": "Space+Grotesk:wght@400;700&family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;600",
        "has_terminal_frame": False,
        "heading_transform": "none",
        "heading_spacing": "-0.02em",
    },
    "clean": {
        "name": "Clean",
        "description": "White + charcoal, Swiss-style minimal. Professional/universal.",
        "bg": "#FFFFFF",
        "card_bg": "#F8F8F8",
        "text": "#1A1A1A",
        "muted": "#666666",
        "accent": "#E63946",
        "accent_dark": "#C5303C",
        "border": "#E0E0E0",
        "font_heading": "'DM Sans', sans-serif",
        "font_body": "'DM Sans', sans-serif",
        "font_mono": "'DM Mono', monospace",
        "google_fonts": "DM+Sans:wght@400;700&family=DM+Mono:wght@400",
        "has_terminal_frame": False,
        "heading_transform": "none",
        "heading_spacing": "-0.01em",
    },
}

# ══════════════════════════════════════════════
# SLIDE TYPE DEFINITIONS
# ══════════════════════════════════════════════

SLIDE_TYPES = {
    "title": {
        "name": "Title Slide",
        "description": "Hero opening slide with title, subtitle, and speaker name",
        "fields": ["title", "subtitle", "speaker"],
    },
    "section": {
        "name": "Section Divider",
        "description": "Large heading to introduce a new section of the talk",
        "fields": ["title", "subtitle"],
    },
    "text": {
        "name": "Simple Text",
        "description": "Text slide with heading and bullet points or paragraphs",
        "fields": ["title", "body"],
    },
    "text_and_image": {
        "name": "Text + Image",
        "description": "Split layout: text on left, image on right",
        "fields": ["title", "body", "image_path", "image_caption"],
    },
    "big_number": {
        "name": "Big Number",
        "description": "One massive stat as the hero element with context",
        "fields": ["number", "label", "context"],
    },
    "comparison": {
        "name": "Comparison",
        "description": "Side-by-side columns (before/after, old/new)",
        "fields": ["title", "left_title", "left_items", "right_title", "right_items"],
    },
    "screenshot": {
        "name": "Screenshot",
        "description": "Full-width image with header and caption overlay",
        "fields": ["title", "subtitle", "image_path", "caption"],
    },
    "quote": {
        "name": "Quote",
        "description": "Large pull quote with attribution",
        "fields": ["quote_text", "attribution"],
    },
    "timeline": {
        "name": "Timeline",
        "description": "Step-by-step process or chronological events",
        "fields": ["title", "steps"],
    },
    "qr_code": {
        "name": "QR Code",
        "description": "QR code hero with call to action text and link",
        "fields": ["title", "subtitle", "qr_image_path", "link_text", "cta_text"],
    },
    "closing": {
        "name": "Closing / CTA",
        "description": "Final slide with call to action, links, contact info",
        "fields": ["title", "cta_text", "links", "speaker", "contact"],
    },
}


# ══════════════════════════════════════════════
# BASE STYLES (shared across all themes)
# ══════════════════════════════════════════════

def base_css(t):
    """Generate base CSS from a theme dict."""
    return f"""
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{
      background-color: {t['bg']};
      font-family: {t['font_body']};
      overflow: hidden;
      color: {t['text']};
    }}
    .slide {{
      width: 1280px;
      min-height: 720px;
      background-color: {t['bg']};
      display: flex;
      flex-direction: column;
      padding: 60px;
      position: relative;
    }}
    .slide.center {{
      justify-content: center;
      align-items: center;
      text-align: center;
    }}
    h1 {{
      font-family: {t['font_heading']};
      font-size: 64px;
      font-weight: 900;
      color: {t['text']};
      text-transform: {t['heading_transform']};
      letter-spacing: {t['heading_spacing']};
      line-height: 1.1;
    }}
    h2 {{
      font-family: {t['font_heading']};
      font-size: 48px;
      font-weight: 700;
      color: {t['text']};
      line-height: 1.2;
    }}
    .subtitle {{
      font-size: 28px;
      color: {t['muted']};
      font-family: {t['font_mono']};
    }}
    .accent {{ color: {t['accent']}; }}
    .muted {{ color: {t['muted']}; }}
    .accent-line {{
      height: 3px;
      width: 80px;
      background: {t['accent']};
      margin: 20px auto;
    }}
    .header-bar {{
      border-bottom: 2px solid {t['accent']};
      padding-bottom: 20px;
      margin-bottom: 40px;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
    }}
    .body-text {{
      font-size: 32px;
      line-height: 1.6;
      color: {t['muted']};
    }}
    .body-text li {{
      margin-bottom: 12px;
      list-style: none;
      padding-left: 1.5em;
      position: relative;
    }}
    .body-text li::before {{
      content: "▸";
      color: {t['accent']};
      position: absolute;
      left: 0;
    }}
    .card {{
      background: {t['card_bg']};
      border: 1px solid {t['border']};
      border-radius: 8px;
      padding: 30px;
    }}
    @media print {{
      .slide {{ page-break-after: always; }}
      body {{ background: {t['bg']}; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    }}
    """


def terminal_frame(t, terminal_path="~/presentation"):
    """Generate the terminal window wrapper (only for terminal theme)."""
    if not t.get('has_terminal_frame'):
        return "", ""
    
    open_html = f"""
    <div style="width:1000px; border:1px solid {t['border']}; border-radius:8px;
                background:{t['card_bg']}; box-shadow:0 0 30px rgba(0,230,118,0.1); overflow:hidden;">
      <div style="background:#333; padding:10px 15px; display:flex; align-items:center;
                  border-bottom:1px solid {t['border']};">
        <div style="display:flex; gap:8px;">
          <span style="width:12px;height:12px;border-radius:50%;background:#FF5F56;display:inline-block;"></span>
          <span style="width:12px;height:12px;border-radius:50%;background:#FFBD2E;display:inline-block;"></span>
          <span style="width:12px;height:12px;border-radius:50%;background:#27C93F;display:inline-block;"></span>
        </div>
        <span style="margin-left:15px; font-size:14px; color:{t['muted']};
                     font-family:monospace;">user@stage:{escape(terminal_path)}</span>
      </div>
      <div style="padding:50px 40px; text-align:center;">
    """
    close_html = """
      </div>
    </div>
    """
    return open_html, close_html


# ══════════════════════════════════════════════
# SLIDE GENERATORS
# ══════════════════════════════════════════════

def google_font_link(t):
    return f'<link href="https://fonts.googleapis.com/css2?family={t["google_fonts"]}&display=swap" rel="stylesheet">'

def fa_link():
    return '<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css" rel="stylesheet">'

def html_doc(t, body_content, extra_css="", center=False):
    """Wrap content in a full HTML document."""
    cls = "slide center" if center else "slide"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{google_font_link(t)}
{fa_link()}
<style>{base_css(t)}{extra_css}</style>
</head>
<body>
<div class="{cls}">
{body_content}
</div>
</body>
</html>"""


def gen_title(t, title="Title", subtitle="", speaker=""):
    tf_open, tf_close = terminal_frame(t, "~/keynote")
    cursor = '<span style="display:inline-block;width:15px;height:72px;background:%s;animation:blink 1s infinite;vertical-align:bottom;margin-left:10px;"></span>' % t['accent'] if t.get('has_terminal_frame') else ""
    blink_css = "@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0} }" if t.get('has_terminal_frame') else ""
    
    body = f"""
    {tf_open}
    <h1 style="font-size:72px;margin-bottom:20px;">{escape(title)}{cursor}</h1>
    <div class="accent-line"></div>
    <p class="subtitle" style="margin-bottom:40px;">{escape(subtitle)}</p>
    <p class="accent" style="font-size:24px;font-weight:700;{'border-top:1px solid '+t['border']+';padding-top:20px;' if speaker else ''}">{escape(speaker)}</p>
    {tf_close}
    """
    return html_doc(t, body, blink_css, center=True)


def gen_section(t, title="Section", subtitle=""):
    body = f"""
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;">
      <p class="muted subtitle" style="margin-bottom:20px;">{escape(subtitle)}</p>
      <h1 style="font-size:80px;">{escape(title)}</h1>
      <div class="accent-line" style="margin-top:30px;"></div>
    </div>
    """
    return html_doc(t, body)


def gen_text(t, title="Heading", body=""):
    items = [l.strip() for l in body.split('\n') if l.strip()]
    if items:
        list_html = '\n'.join(f'<li>{escape(item.lstrip("- •"))}</li>' for item in items)
        content = f'<ul class="body-text">{list_html}</ul>'
    else:
        content = f'<p class="body-text">{escape(body)}</p>'
    
    body_html = f"""
    <div class="header-bar">
      <h2>{escape(title)}</h2>
    </div>
    <div style="flex:1;display:flex;align-items:center;">
      {content}
    </div>
    """
    return html_doc(t, body_html)


def gen_big_number(t, number="0", label="", context=""):
    body = f"""
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;">
      <p class="muted" style="font-size:28px;margin-bottom:10px;font-family:{t['font_mono']};">{escape(context)}</p>
      <div style="font-size:180px;font-weight:900;color:{t['accent']};font-family:{t['font_mono']};line-height:1;">{escape(str(number))}</div>
      <div style="font-size:40px;color:{t['text']};margin-top:20px;font-weight:700;">{escape(label)}</div>
    </div>
    """
    return html_doc(t, body)


def gen_comparison(t, title="Comparison", left_title="Before", left_items=None, right_title="After", right_items=None):
    left_items = left_items or []
    right_items = right_items or []
    
    def col_html(col_title, items, is_accent=False):
        color = t['accent'] if is_accent else t['muted']
        lis = '\n'.join(f'<li style="margin-bottom:12px;font-size:24px;color:{t["muted"]};">{escape(i)}</li>' for i in items)
        return f"""
        <div class="card" style="flex:1;">
          <h3 style="font-size:32px;color:{color};margin-bottom:20px;text-align:center;font-family:{t['font_heading']};">{escape(col_title)}</h3>
          <ul style="list-style:none;padding-left:1em;">{lis}</ul>
        </div>"""
    
    body = f"""
    <div class="header-bar"><h2>{escape(title)}</h2></div>
    <div style="display:flex;gap:40px;flex:1;align-items:stretch;">
      {col_html(left_title, left_items, False)}
      <div style="width:2px;background:{t['accent']};align-self:stretch;"></div>
      {col_html(right_title, right_items, True)}
    </div>
    """
    return html_doc(t, body)


def gen_screenshot(t, title="Demo", subtitle="", image_path="", caption=""):
    body = f"""
    <div class="header-bar">
      <h2>{escape(title)}</h2>
      <span class="subtitle">{escape(subtitle)}</span>
    </div>
    <div style="flex:1;display:flex;justify-content:center;align-items:center;background:#000;
                border:1px solid {t['border']};border-radius:8px;overflow:hidden;position:relative;">
      <img src="{escape(image_path)}" alt="{escape(caption)}" style="max-width:100%;max-height:450px;object-fit:contain;">
      {'<div style="position:absolute;bottom:20px;right:20px;background:'+t['accent']+';color:'+t['bg']+';padding:10px 20px;font-family:'+t['font_mono']+';font-weight:700;font-size:20px;border-radius:4px;">'+escape(caption)+'</div>' if caption else ''}
    </div>
    """
    return html_doc(t, body)


def gen_quote(t, quote_text="", attribution=""):
    body = f"""
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;max-width:900px;margin:0 auto;">
      <div style="font-size:120px;color:{t['accent']};line-height:0.5;margin-bottom:30px;font-family:serif;">&ldquo;</div>
      <p style="font-size:40px;font-style:italic;line-height:1.5;color:{t['text']};margin-bottom:30px;">{escape(quote_text)}</p>
      <div class="accent-line"></div>
      <p style="font-size:24px;color:{t['muted']};margin-top:20px;">— {escape(attribution)}</p>
    </div>
    """
    return html_doc(t, body)


def gen_timeline(t, title="Timeline", steps=None):
    steps = steps or []
    steps_html = ""
    for i, step in enumerate(steps):
        label = step.get("label", f"Step {i+1}")
        desc = step.get("description", "")
        active = "border-color:" + t['accent'] if i == len(steps) - 1 else ""
        steps_html += f"""
        <div style="flex:1;text-align:center;position:relative;">
          <div style="width:40px;height:40px;border-radius:50%;background:{t['accent'] if i <= len(steps)-1 else t['border']};
                      margin:0 auto 15px;display:flex;align-items:center;justify-content:center;
                      font-weight:700;color:{t['bg']};font-size:18px;">{i+1}</div>
          <div style="font-size:22px;font-weight:700;color:{t['text']};margin-bottom:8px;">{escape(label)}</div>
          <div style="font-size:16px;color:{t['muted']};">{escape(desc)}</div>
        </div>"""
    
    body = f"""
    <div class="header-bar"><h2>{escape(title)}</h2></div>
    <div style="flex:1;display:flex;align-items:center;">
      <div style="display:flex;width:100%;gap:10px;align-items:flex-start;position:relative;">
        <div style="position:absolute;top:20px;left:5%;right:5%;height:2px;background:{t['border']};z-index:0;"></div>
        {steps_html}
      </div>
    </div>
    """
    return html_doc(t, body)


def gen_qr_code(t, title="Scan Me", subtitle="", qr_image_path="", link_text="", cta_text=""):
    body = f"""
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;">
      <h1 style="font-size:72px;margin-bottom:10px;">{escape(title)}</h1>
      <p class="accent" style="font-size:36px;margin-bottom:30px;font-family:{t['font_mono']};">{escape(subtitle)}</p>
      <div style="background:#fff;padding:20px;border-radius:16px;margin-bottom:25px;
                  box-shadow:0 0 40px {'rgba(0,230,118,0.2)' if t.get('has_terminal_frame') else 'rgba(0,0,0,0.1)'};">
        <img src="{escape(qr_image_path)}" alt="QR Code" style="width:280px;height:280px;display:block;">
      </div>
      <div style="background:{'rgba('+t['accent'].lstrip('#')[:2]+','+t['accent'].lstrip('#')[2:4]+','+t['accent'].lstrip('#')[4:]+',0.1)' if len(t['accent'])==7 else t['card_bg']};
                  border:2px solid {t['accent']};padding:15px 30px;border-radius:8px;">
        <span style="font-size:24px;font-family:{t['font_mono']};color:{t['text']};">{escape(link_text)}</span>
      </div>
      <p class="muted" style="margin-top:15px;font-size:22px;"><i class="fas fa-camera"></i>&nbsp; {escape(cta_text)}</p>
    </div>
    """
    return html_doc(t, body)


def gen_closing(t, title="Thank You", cta_text="", links=None, speaker="", contact=""):
    links = links or []
    links_html = '\n'.join(
        f'<a href="{escape(l.get("url","#"))}" style="display:block;color:{t["accent"]};font-size:22px;margin-bottom:8px;text-decoration:none;font-family:{t["font_mono"]};">{escape(l.get("label",""))}</a>'
        for l in links
    )
    
    body = f"""
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;">
      <h1 style="font-size:72px;margin-bottom:15px;">{escape(title)}</h1>
      <div class="accent-line"></div>
      <p style="font-size:32px;color:{t['muted']};margin:20px 0 30px;">{escape(cta_text)}</p>
      <div style="margin-bottom:30px;">{links_html}</div>
      <div style="border-top:1px solid {t['border']};padding-top:20px;">
        <p class="accent" style="font-size:24px;font-weight:700;">{escape(speaker)}</p>
        <p class="muted" style="font-size:18px;margin-top:5px;">{escape(contact)}</p>
      </div>
    </div>
    """
    return html_doc(t, body, center=False)


# ══════════════════════════════════════════════
# CUSTOM STYLE INSTRUCTION SUPPORT
# ══════════════════════════════════════════════

def build_theme_from_instruction(si: dict) -> dict:
    """
    Build a theme dict from a style_instruction object.
    
    style_instruction format (from OpenClaw dev guide):
    {
        "aesthetic_direction": "A stark, high-contrast design for maximum stage presence.",
        "color_palette": "Background: #1A1A1A, Title: #FFFFFF, Body: #B3B3B3, Accent: #00E676",
        "typography": "Font Family: Inter. Headline: 64px, Body: 32px, Caption: 18px."
    }
    """
    import re
    
    # Parse color palette
    palette_str = si.get("color_palette", "")
    colors = {}
    for pair in palette_str.split(","):
        pair = pair.strip()
        match = re.match(r'(\w+)\s*:\s*(#[0-9A-Fa-f]{6})', pair)
        if match:
            colors[match.group(1).lower()] = match.group(2)
    
    bg = colors.get("background", "#1A1A1A")
    title_color = colors.get("title", "#FFFFFF")
    body_color = colors.get("body", "#B3B3B3")
    accent = colors.get("accent", "#00E676")
    
    # Parse typography
    typo_str = si.get("typography", "")
    font_match = re.search(r'Font Family:\s*([^.]+)', typo_str)
    font_family = font_match.group(1).strip() if font_match else "Inter"
    
    # Build google fonts URL-safe name
    gf_name = font_family.replace(" ", "+")
    
    # Determine if dark or light background
    bg_brightness = sum(int(bg.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
    is_dark = bg_brightness < 384
    
    return {
        "name": "Custom",
        "description": si.get("aesthetic_direction", "Custom style"),
        "bg": bg,
        "card_bg": _adjust_brightness(bg, 15 if is_dark else -10),
        "text": title_color,
        "muted": body_color,
        "accent": accent,
        "accent_dark": _adjust_brightness(accent, -20),
        "border": _adjust_brightness(bg, 30 if is_dark else -20),
        "font_heading": f"'{font_family}', sans-serif",
        "font_body": f"'{font_family}', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "google_fonts": f"{gf_name}:wght@400;700;900&family=JetBrains+Mono:wght@400",
        "has_terminal_frame": False,
        "heading_transform": "none",
        "heading_spacing": "-0.01em",
    }


def _adjust_brightness(hex_color: str, amount: int) -> str:
    """Lighten or darken a hex color by amount (positive = lighter)."""
    hex_color = hex_color.lstrip('#')
    if len(hex_color) != 6:
        return "#333333"
    r = max(0, min(255, int(hex_color[0:2], 16) + amount))
    g = max(0, min(255, int(hex_color[2:4], 16) + amount))
    b = max(0, min(255, int(hex_color[4:6], 16) + amount))
    return f"#{r:02x}{g:02x}{b:02x}"


# ══════════════════════════════════════════════
# PLACEHOLDER TEMPLATE SUPPORT
# ══════════════════════════════════════════════

def generate_placeholder_template(slide_type: str, theme_name: str = "terminal") -> str:
    """
    Generate an HTML template with {{PLACEHOLDER}} tokens for a given slide type.
    This follows the OpenClaw dev guide pattern for injectable templates.
    
    Returns HTML with placeholders like {{TITLE}}, {{SUBTITLE}}, {{BODY_TEXT}}, etc.
    that can be replaced via string substitution.
    """
    t = THEMES.get(theme_name, THEMES["terminal"])
    
    placeholder_map = {
        "title": {"title": "{{TITLE}}", "subtitle": "{{SUBTITLE}}", "speaker": "{{SPEAKER}}"},
        "section": {"title": "{{TITLE}}", "subtitle": "{{SUBTITLE}}"},
        "text": {"title": "{{TITLE}}", "body": "{{BODY_TEXT}}"},
        "big_number": {"number": "{{NUMBER}}", "label": "{{LABEL}}", "context": "{{CONTEXT}}"},
        "screenshot": {"title": "{{TITLE}}", "subtitle": "{{SUBTITLE}}", "image_path": "{{IMAGE_SRC}}", "caption": "{{CAPTION}}"},
        "quote": {"quote_text": "{{QUOTE_TEXT}}", "attribution": "{{ATTRIBUTION}}"},
        "qr_code": {"title": "{{TITLE}}", "subtitle": "{{SUBTITLE}}", "qr_image_path": "{{QR_IMAGE_SRC}}", "link_text": "{{LINK_TEXT}}", "cta_text": "{{CTA_TEXT}}"},
        "closing": {"title": "{{TITLE}}", "cta_text": "{{CTA_TEXT}}", "speaker": "{{SPEAKER}}", "contact": "{{CONTACT}}"},
    }
    
    kwargs = placeholder_map.get(slide_type, {})
    kwargs['t'] = t
    
    gen_func = GENERATORS.get(slide_type)
    if gen_func:
        return gen_func(**kwargs)
    return ""


# ══════════════════════════════════════════════
# DISPATCH
# ══════════════════════════════════════════════

GENERATORS = {
    "title": gen_title,
    "section": gen_section,
    "text": gen_text,
    "big_number": gen_big_number,
    "comparison": gen_comparison,
    "screenshot": gen_screenshot,
    "quote": gen_quote,
    "timeline": gen_timeline,
    "qr_code": gen_qr_code,
    "closing": gen_closing,
    "text_and_image": gen_screenshot,  # Alias — uses same layout
}


def main():
    if '--list-themes' in sys.argv:
        print("Available themes:")
        for key, t in THEMES.items():
            print(f"  {key:12s} — {t['description']}")
        return

    if '--list-types' in sys.argv:
        print("Available slide types:")
        for key, s in SLIDE_TYPES.items():
            fields = ', '.join(s['fields'])
            print(f"  {key:18s} — {s['description']}")
            print(f"  {'':18s}   Fields: {fields}")
        return

    # Support --style-instruction JSON for custom themes (handle before argparse)
    cleaned_argv = list(sys.argv[1:])
    if '--style-instruction' in cleaned_argv:
        idx = cleaned_argv.index('--style-instruction')
        if idx + 1 < len(cleaned_argv):
            import json as _json
            try:
                si = _json.loads(cleaned_argv[idx + 1])
                custom = build_theme_from_instruction(si)
                THEMES['custom'] = custom
                print(f"Custom theme loaded: {si.get('aesthetic_direction', 'custom')}")
            except Exception as e:
                print(f"ERROR: Invalid style_instruction JSON: {e}", file=sys.stderr)
                sys.exit(1)
            # Remove from argv so argparse doesn't choke
            del cleaned_argv[idx:idx+2]

    parser = argparse.ArgumentParser(description='Generate themed slide HTML')
    parser.add_argument('--theme', default='terminal', help='Theme name (terminal/executive/spark/clean/custom)')
    parser.add_argument('--type', required=True, choices=list(SLIDE_TYPES.keys()))
    parser.add_argument('--output', default='slide.html')
    parser.add_argument('--placeholder-mode', action='store_true', help='Generate template with {{PLACEHOLDER}} tokens instead of content')
    # Common fields
    parser.add_argument('--title', default='')
    parser.add_argument('--subtitle', default='')
    parser.add_argument('--speaker', default='')
    parser.add_argument('--body', default='')
    parser.add_argument('--number', default='')
    parser.add_argument('--label', default='')
    parser.add_argument('--context', default='')
    parser.add_argument('--image-path', default='')
    parser.add_argument('--caption', default='')
    parser.add_argument('--quote-text', default='')
    parser.add_argument('--attribution', default='')
    parser.add_argument('--link-text', default='')
    parser.add_argument('--cta-text', default='')
    parser.add_argument('--contact', default='')
    
    args = parser.parse_args(cleaned_argv)
    
    if args.theme not in THEMES:
        print(f"ERROR: Unknown theme '{args.theme}'. Available: {', '.join(THEMES.keys())}", file=sys.stderr)
        sys.exit(1)
    
    t = THEMES[args.theme]
    
    # Placeholder mode: generate injectable template
    if args.placeholder_mode:
        html = generate_placeholder_template(args.type, args.theme)
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"✅ {args.output} (PLACEHOLDER TEMPLATE — {THEMES[args.theme]['name']} / {SLIDE_TYPES[args.type]['name']})")
        return
    
    gen_func = GENERATORS.get(args.type)
    if not gen_func:
        print(f"ERROR: Unknown type: {args.type}", file=sys.stderr)
        sys.exit(1)
    
    # Build kwargs based on type
    kwargs = {'t': t}
    if args.title: kwargs['title'] = args.title
    if args.subtitle: kwargs['subtitle'] = args.subtitle
    if args.speaker: kwargs['speaker'] = args.speaker
    if args.body: kwargs['body'] = args.body
    if args.number: kwargs['number'] = args.number
    if args.label: kwargs['label'] = args.label
    if args.context: kwargs['context'] = args.context
    if args.image_path: kwargs['image_path'] = args.image_path
    if args.caption: kwargs['caption'] = args.caption
    if args.quote_text: kwargs['quote_text'] = args.quote_text
    if args.attribution: kwargs['attribution'] = args.attribution
    if args.link_text: kwargs['link_text'] = args.link_text
    if args.cta_text: kwargs['cta_text'] = args.cta_text
    if args.contact: kwargs['contact'] = args.contact
    
    html = gen_func(**kwargs)
    
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"✅ {args.output} ({THEMES[args.theme]['name']} / {SLIDE_TYPES[args.type]['name']})")


if __name__ == '__main__':
    main()
```

