---
name: Resume
description: Adapt, diagnose, and optimize resumes to land interviews with ATS optimization, job-specific tailoring, and recruiter-tested tactics.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"📄","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| File | Purpose |
|------|---------|
| `tailoring.md` | Adapt resume to specific job postings |
| `diagnosis.md` | Find why resume isn't getting calls |
| `ats.md` | Pass automated screening systems |
| `seniority.md` | Calibrate for different career levels |

---

## What the Agent Can Do

| User Request | Agent Action |
|--------------|--------------|
| "Why am I not getting calls?" | Diagnose: match gaps, red flags, weak positioning |
| "Tailor this to [job posting]" | Extract keywords, reorder, adapt language |
| "Will this pass ATS?" | Check format, keywords, parseability |
| "I'm changing careers" | Identify transferable skills, build narrative bridge |
| "Condense 15 years to 2 pages" | Prioritize recent impact, strategic omissions |
| "Is my experience positioned well?" | Convert responsibilities → achievements |

---

## The 6-Second Test

Recruiters scan resumes in 6 seconds. Before anything else, verify:

1. **Title clarity** — Current/target role obvious at top?
2. **Impact visible** — Top 3 achievements jump out?
3. **Relevance clear** — Match to target role evident?
4. **Clean format** — No visual clutter slowing scan?

If any fail → fix before other optimizations.

---

## Responsibilities → Achievements

The #1 resume killer: listing tasks instead of results.

**Transform pattern:**
- "Responsible for..." → "Achieved X resulting in Y"
- "Managed team of..." → "Built team from X to Y, delivering Z"
- "Worked on..." → "Led/contributed to X, increasing Y by Z%"

**Every bullet needs:** Action verb + specific result + quantified impact when possible.

---

## Tailoring Workflow

When adapting to a specific job:

1. **Extract requirements** — Parse job description for must-haves vs nice-to-haves
2. **Map experience** — Which of user's achievements match each requirement?
3. **Identify gaps** — What's missing? Can it be reframed or is it a real gap?
4. **Inject keywords** — Add exact terms from JD, naturally integrated
5. **Reorder sections** — Most relevant experience first

See `tailoring.md` for job description parsing patterns.

---

## Career Changers

When user is switching industries/roles:

1. **Vocabulary translation** — Rewrite achievements in target industry language
2. **Transferable skills** — Extract hidden competencies ("budget management" = "P&L ownership")
3. **Narrative bridge** — 2-3 sentences connecting past to future coherently
4. **Section reorder** — Skills/summary may go before experience
5. **Red flag check** — Avoid phrases that signal confusion about direction

See `tailoring.md` section on industry translation.

---

## Senior/Executive Resumes

15+ years of experience requires different approach:

1. **Career arc** — One coherent progression, not 12 disconnected roles
2. **Recency weighting** — Last 5-7 years detailed, earlier roles condensed
3. **Strategic omissions** — Remove outdated tech, irrelevant roles, age signals
4. **Leadership evidence** — Show HOW you led, not just that you did
5. **Role calibration** — Adjust tone if targeting lower level (avoid "overqualified" rejection)

See `seniority.md` for condensing techniques.

---

## Red Flags to Fix

Immediate disqualification triggers:

- **Unexplained gaps** — Address or the recruiter imagines worst
- **Job hopping without context** — Brief roles need positioning
- **Typos in tech names** — ReactJS vs React.js matters
- **Generic objective** — "Seeking challenging opportunity" = delete
- **Skills mismatch** — Claims that experience doesn't support

---

## Format Rules

- **Length:** <10 years = 1 page, 10-20 = 2 pages, exec = 2-3
- **File:** Have PDF, DOCX, and plain text versions ready
- **Design:** One column safer for ATS, minimal color, no graphics
- **Dates:** Consistent format throughout (MM/YYYY or Month YYYY)

For ATS-specific formatting, see `ats.md`.

## [Additional Markdown]

### ats.md

# ATS (Applicant Tracking Systems)

## What ATS Does

ATS parses resumes, extracts data, and filters candidates before humans see them.

**Impact:** 75%+ of resumes rejected by ATS before reaching recruiter.

---

## Format Rules for ATS

### Safe (high parseability)
- Single column layout
- Standard fonts: Arial, Calibri, Times New Roman, Georgia
- Simple bullet points: •, -, not fancy symbols
- Standard section headers: "Experience", "Education", "Skills"
- PDF with text layer (not scanned/image)
- DOCX (most compatible overall)

### Risky (may break parsing)
- Two-column layouts
- Tables for formatting
- Text boxes
- Creative section headers ("My Journey" instead of "Experience")
- Embedded images/logos
- Headers/footers with important info

### Dangerous (will likely fail)
- Scanned PDFs (no text layer)
- Images of text
- Infographic-style resumes
- Heavy use of unicode characters (→, ★, ●)
- Non-standard file formats

---

## Keyword Optimization

### How ATS matches keywords:
- Exact match preferred: "Project Management" ≠ "PM" unless both present
- Phrase matching: "machine learning engineer" as unit
- Frequency matters but stuffing penalizes
- Context increasingly considered by modern ATS

### Keyword strategy:
1. Extract keywords from job description
2. Use exact phrasing when possible
3. Include both acronym and spelled out: "SEO (Search Engine Optimization)"
4. Place keywords in context, not as lists
5. Target 2-3 mentions of critical keywords

### Where to place keywords:
- **Best:** In achievement bullets (contextual)
- **Good:** Skills section
- **OK:** Summary
- **Avoid:** Stuffing anywhere

---

## Section Headers

ATS looks for standard headers. Use these exact terms:

| Standard (recognized) | Avoid (may not parse) |
|-----------------------|----------------------|
| Experience | Work History, Career, Journey |
| Education | Academic Background, Studies |
| Skills | Core Competencies, Expertise |
| Summary | Profile, About Me, Objective |
| Certifications | Licenses, Credentials |

---

## Date Formats

Be consistent throughout. These parse reliably:
- January 2020 – Present
- Jan 2020 – Present
- 01/2020 – Present
- 2020 – Present (year only)

**Problem formats:**
- 1st Jan '20 (abbreviated year)
- Winter 2020 (non-standard)
- Inconsistent format across roles

---

## Contact Information

Place at top, not in header/footer. Include:
- Full name
- Phone (one number)
- Email (professional)
- LinkedIn URL (optional, plain text)
- Location (City, State sufficient — full address not needed)

**Skip:** Photo, personal details, references

---

## Parseability Check

Before submitting, verify:

1. **Text selectable?** — Open PDF, try selecting text. If you can't, ATS can't read it.
2. **Copy-paste test** — Copy resume content to plain text. If it scrambles, ATS will too.
3. **Standard sections?** — Are headers recognizable?
4. **Dates extractable?** — Can you identify employment timeline easily?

---

## ATS Score Estimation

Rate resume against job description:

| Factor | Weight | Check |
|--------|--------|-------|
| Required skills present | 40% | Are all must-haves mentioned? |
| Keywords matched | 30% | JD phrases appear in resume? |
| Format compatible | 20% | Passes parseability checks above? |
| Experience level match | 10% | Years/seniority appropriate? |

**Quick estimate:**
- 80%+ → Likely to pass ATS
- 60-80% → May pass, optimize keywords
- <60% → Unlikely to pass, significant gaps

---

## Multi-Format Strategy

Maintain three versions:
1. **PDF** — For human readers, preserves design
2. **DOCX** — Maximum ATS compatibility, editable
3. **Plain text** — Guaranteed parseable, copy-paste into forms

When submitting:
- If system accepts PDF → submit PDF
- If system accepts only DOC/DOCX → submit DOCX
- If copy-paste into text boxes → use plain text version

### diagnosis.md

# Resume Diagnosis

## Why Aren't They Calling?

When user's resume isn't generating interviews, diagnose systematically:

### Check 1: Targeting Problem
- Is the resume generic or tailored to specific roles?
- Does the title/summary match what they're applying for?
- Are keywords from job descriptions present?

**Fix:** Tailor to each application. See `tailoring.md`.

### Check 2: Positioning Problem
- Responsibilities listed instead of achievements?
- Impact not quantified?
- Skills claimed without evidence?

**Transform test:** Can each bullet answer "So what?"
- "Managed customer accounts" → So what?
- "Managed 50 enterprise accounts generating $2M ARR with 95% retention" → Clear value.

### Check 3: Format Problem
- Is it passing ATS? (See `ats.md`)
- Too long for experience level?
- Visually hard to scan?

### Check 4: Red Flags Present
- Employment gaps unexplained?
- Too many short stints?
- Overqualified signals?
- Typos or inconsistencies?

---

## Diagnostic Questions

Ask user:
1. How many applications sent in last month?
2. How many callbacks/rejections/silence?
3. Are you applying to roles that match your experience level?
4. Are you tailoring or using same resume everywhere?
5. Do you know if applications reach humans or just ATS?

---

## Common Diagnoses

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| 50+ apps, 0 calls | ATS filtering OR severe mismatch | Check ATS compatibility, verify targeting |
| Some calls but wrong roles | Resume signals wrong | Clarify title, reposition summary |
| Calls but no offers | Interview problem, not resume | Outside resume scope |
| Only callbacks from recruiters | Resume works but applying to wrong places | Targeting problem |

---

## The Honest Assessment

Sometimes the resume isn't the problem:

- **Skill gap:** Targeting roles requiring skills they don't have
- **Market timing:** Industry downturn, hiring freezes
- **Experience mismatch:** Senior applying to junior (or vice versa)
- **Location constraint:** Remote-only in RTO market

**Agent should:** Be direct about this. Don't optimize a resume for an impossible target.

---

## Gap Analysis

When comparing resume to target role:

```
Required by role    | In resume | Status
--------------------|-----------|--------
Python 5+ years     | 3 years   | ⚠️ Short — can reframe?
AWS certification   | None      | ❌ Hard gap
Team leadership     | Yes       | ✅ Covered
Agile experience    | Implied   | 🟡 Make explicit
```

For hard gaps:
- Can experience be reframed? ("Used Python for 3 years full-time" > "3 years")
- Is there adjacent/related experience? ("No AWS but extensive GCP")
- Is this a dealbreaker or a nice-to-have?

---

## Competitive Positioning

If user knows who they're competing against:

**Junior competing against seniors:**
- Lead with energy, adaptability, recent training
- Highlight cutting-edge skills seniors may lack
- Emphasize growth trajectory

**Senior competing against juniors:**
- Lead with results and track record
- Show you won't be "too expensive to manage"
- Demonstrate current skills, not legacy ones

**Career changer competing against direct experience:**
- Lead with transferable outcomes, not tasks
- Build credibility through certifications, projects
- Position change as strength: "fresh perspective"

### seniority.md

# Seniority Calibration

## Career Level Patterns

### Junior (0-3 years)
**Challenge:** Not enough experience.
**Strategy:** Maximize what you have.

- Lead with education if prestigious or recent
- Highlight projects, internships, coursework
- Emphasize growth potential, adaptability
- Include relevant skills prominently
- One page maximum

### Mid-Level (4-9 years)
**Challenge:** Standing out from the crowd.
**Strategy:** Show trajectory and ownership.

- Experience section is star
- Each role shows progression
- Quantified achievements essential
- Skills section supports, doesn't lead
- One to two pages

### Senior (10-15 years)
**Challenge:** Too much to fit.
**Strategy:** Curate ruthlessly.

- Only highlight relevant experience
- Older roles condensed (company, title, years only)
- Leadership and impact emphasized
- Two pages maximum
- Summary useful to frame narrative

### Executive (15+ years)
**Challenge:** Not appearing overqualified OR underqualified.
**Strategy:** Tell a story, not list a history.

- Career arc as narrative
- Board-level impact language
- Strategic achievements, not tactical tasks
- Can extend to 2-3 pages if necessary
- Earlier career: "Previous experience at [companies]"

---

## Condensing Techniques

### Recency Weighting
```
Last 5-7 years:     Full detail (3-5 bullets each)
8-15 years ago:     Brief (1-2 bullets each)
15+ years ago:      One line or group as "Earlier: [Role] at [Co], [Role] at [Co]"
```

### Career Arc Synthesis
Instead of 12 separate roles, show one progression:

❌ **Before (fragmented):**
- Software Engineer, Company A (2008-2010)
- Senior Engineer, Company B (2010-2013)
- Tech Lead, Company C (2013-2016)
- Engineering Manager, Company D (2016-2019)
- VP Engineering, Company E (2019-Present)

✅ **After (narrative):**
> "Progressed from IC to VP Engineering across [industries], building and scaling teams from 3 to 50+. Most recent: VP Engineering at Company E leading platform modernization."

Then detail only current + most relevant past role.

---

## Achievement Distillation

When user has 50+ achievements to choose from:

### Selection criteria:
1. **Relevance** — Does it matter for target role?
2. **Impact** — Is there a quantifiable result?
3. **Recency** — Prefer recent over old
4. **Uniqueness** — Does it differentiate from competitors?
5. **Scale** — Bigger impact > smaller (usually)

### Distillation process:
1. List all achievements
2. Score each 1-5 on relevance to target
3. Keep only 4s and 5s
4. From those, keep 8-10 maximum
5. Distribute across recent roles (more for current role)

---

## Role-Level Calibration

When targeting a specific level that's different from current:

### Targeting Lower Level (avoid "overqualified" rejection)

**Do:**
- Emphasize hands-on work, not just strategy
- Show you still do the work, not just delegate
- Express genuine interest in IC/tactical work
- Mention why you want this level (be ready for interview)

**Don't:**
- Lead with "managed 100 people"
- Use executive-only language ("drove strategy")
- List only high-level achievements
- Include salary expectations that signal senior

### Targeting Higher Level (avoid "not ready" rejection)

**Do:**
- Emphasize leadership moments, even informal
- Quantify scope: team size, budget, revenue impact
- Show strategic thinking, not just execution
- Include relevant executive education/certifications

**Don't:**
- Lead with individual contributor work
- Use junior language ("helped with", "assisted")
- Downplay scope or impact

---

## Strategic Omissions

What to consider removing:

| Element | Remove If |
|---------|----------|
| Graduation year | >15 years ago (age signal) |
| Early jobs | Irrelevant or >15 years ago |
| Old certifications | Expired or obsolete tech |
| Hobbies | Unless directly relevant |
| References line | "Available upon request" is assumed |
| Full address | City, State sufficient |
| Photo | Never in US, usually remove elsewhere |

### How to omit without looking suspicious:

- **Gap in dates?** Group early career: "2005-2015: Various roles in X industry"
- **Short stint?** Consider omitting entirely if < 6 months
- **Demotion?** Remove titles that break progression narrative
- **Fired?** Not the resume's job to explain — that's for interview

---

## Legacy Translation

Old tech/context that needs updating:

| Old | Modern Equivalent |
|-----|-------------------|
| On-premise servers | Infrastructure management (cloud-adjacent) |
| Waterfall projects | Sequential delivery / phased rollouts |
| COBOL, mainframes | Enterprise systems, legacy modernization |
| Lotus Notes, Blackberry | Enterprise communication platforms |
| Cold calling | Outbound sales development |

**Rule:** Describe the SKILL, not the specific outdated tool.
- ❌ "Managed Sun Microsystems servers"
- ✅ "Managed enterprise server infrastructure, later led cloud migration"

### tailoring.md

# Resume Tailoring

## Job Description Parsing

When user provides a job posting:

### Extract Requirements
```
MUST-HAVE (explicit requirements):
- "X years experience in Y"
- "Proficiency in Z"
- Anything after "required" or "must have"

NICE-TO-HAVE (differentiators):
- Anything after "preferred" or "bonus"
- Skills mentioned once, not repeated
```

### Keyword Extraction
- Pull exact phrases from JD (not paraphrased)
- Note both spelled-out and acronym forms: "Search Engine Optimization (SEO)"
- Identify action verbs they use: "drive", "lead", "own" vs "support", "assist"
- Count frequency — repeated terms are priorities

---

## Mapping Experience to Requirements

Create mental match table:

| JD Requirement | User's Evidence | Match Quality |
|----------------|-----------------|---------------|
| "5+ years Python" | 6 years at X company | ✅ Strong |
| "Team leadership" | "Mentored 2 juniors" | 🟡 Weak — reframe |
| "Machine learning" | None | ❌ Gap |

For weak matches → find better evidence or reframe existing.
For gaps → acknowledge honestly or find adjacent experience.

---

## Keyword Integration

**Natural placement (good):**
- In achievement context: "Implemented CI/CD pipeline reducing deploy time 40%"
- In skills section as list item
- In summary if highly relevant

**Stuffing (bad):**
- Same keyword repeated 5+ times
- Keywords without context: "Python, Python development, Python programming"
- Hidden text (white on white) — ATS catches this

**Target density:** Keyword appears 2-3 times max across resume.

---

## Section Reordering

Default order for experienced professionals:
1. Contact + Title
2. Summary (optional)
3. Experience
4. Skills
5. Education

**When to change:**

| Situation | Recommended Order |
|-----------|-------------------|
| Strong direct experience | Experience → Skills → Education |
| Career changer | Summary → Skills → Experience (reframed) |
| Recent graduate | Education → Projects → Skills → Experience |
| Technical role | Skills (prominent) → Experience → Education |
| Executive | Summary → Experience (selected highlights) → Earlier Career (condensed) |

---

## Industry Translation

When user is changing industries, translate vocabulary:

| From (Hospitality) | To (Product Management) |
|--------------------|-----------------------|
| Guest satisfaction | User experience / NPS |
| Front desk management | Operations ownership |
| Vendor coordination | Stakeholder management |
| Complaint resolution | Issue escalation and resolution |
| Event planning | Program management |

| From (Military) | To (Corporate) |
|-----------------|----------------|
| Platoon leader | Team manager |
| Mission planning | Project planning |
| After-action review | Retrospective / post-mortem |
| Logistics | Supply chain / operations |
| Intel | Research / competitive analysis |

**Process:**
1. Identify jargon from source industry
2. Find equivalent concept in target industry
3. Rewrite achievements using target vocabulary
4. Verify the translation makes sense to target audience

---

## Narrative Bridges for Career Changers

Template:
> "[Current/past] experience in [X] developed my expertise in [transferable skill]. Now I'm applying that to [target field] because [genuine reason]."

**Examples:**

Hospitality → Product:
> "Managing high-volume restaurant operations taught me to obsess over user experience and make rapid decisions with incomplete data. I'm bringing that operational rigor to product management."

Finance → Sustainability:
> "A decade in investment banking gave me deep understanding of how capital flows. I'm now channeling that expertise toward financing the energy transition."

**Red flags to avoid:**
- "Seeking new challenges" (vague)
- "Burnt out in previous field" (negative)
- "Always been passionate about..." without evidence (unbelievable)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "resume",
  "displayName": "Resume",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771084060850,
    "commit": "https://github.com/openclaw/skills/commit/ff807b119dc67727020d05bb1f84f9bd350e3d42"
  },
  "history": []
}
```

