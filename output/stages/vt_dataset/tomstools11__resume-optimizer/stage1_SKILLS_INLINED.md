---
name: resume-optimizer
description: Professional resume builder with PDF export, ATS optimization, and analysis capabilities. Use when users need to (1) Create new resumes from scratch, (2) Customize/tailor existing resumes for specific roles, (3) Analyze resumes and provide improvement recommendations, (4) Convert resumes to ATS-friendly PDF format. Supports chronological, functional, and combination resume formats.
---

# Resume Optimizer

Build professional, ATS-optimized resumes with PDF export capabilities.

## Capabilities

1. **Create Resumes** - Build new resumes from user information with professional formatting
2. **Customize Resumes** - Tailor existing resumes for specific roles or per user requests
3. **Analyze Resumes** - Review resumes and provide actionable improvement recommendations
4. **Export to PDF** - Generate downloadable, ATS-friendly PDF documents

## Workflow Decision Tree

### Creating a New Resume
1. Gather user information (experience, education, skills, target role)
2. Select appropriate format (see format selection guide below)
3. Read `references/templates.md` for the chosen template
4. Build resume content following `references/best-practices.md`
5. Generate PDF using `scripts/generate_resume_pdf.py`

### Customizing an Existing Resume
1. Review the provided resume content
2. Understand the target role/changes requested
3. Read `references/ats-optimization.md` for keyword integration
4. Apply modifications following best practices
5. Generate updated PDF

### Analyzing a Resume
1. Parse the resume content
2. Check against criteria in `references/analysis-checklist.md`
3. Identify strengths and improvement areas
4. Provide specific, actionable recommendations
5. Optionally offer to implement changes

## Format Selection Guide

**Chronological (Most Common)**
- Use for: Consistent work history in same field, clear career progression
- Best for: Most professionals staying in their field
- Read: `references/templates.md` → Chronological Template section

**Functional**
- Use for: Career changers, employment gaps, emphasizing transferable skills
- Best for: Returning to workforce, diverse experience across fields
- Read: `references/templates.md` → Functional Template section

**Combination**
- Use for: Mid-career professionals balancing skills and progression
- Best for: Diverse skill sets, career changers with relevant experience
- Read: `references/templates.md` → Combination Template section

## PDF Generation

Use the provided script to create professional PDFs:

```bash
python3 scripts/generate_resume_pdf.py \
  --input resume_content.json \
  --output resume.pdf \
  --format chronological
```

The script uses reportlab to create clean, ATS-compatible PDFs with:
- Professional typography (Helvetica)
- Proper margins and spacing (0.75" all sides)
- Clean section headers
- Bullet point formatting
- Consistent visual hierarchy

## Essential References

Before creating any resume, read:
1. `references/best-practices.md` - Core resume writing principles
2. `references/ats-optimization.md` - ATS compatibility requirements
3. `references/templates.md` - Format-specific templates

Before analyzing a resume, read:
1. `references/analysis-checklist.md` - Evaluation criteria and scoring

## Quick Start Examples

**Creating a resume:**
```
User: "Help me build a resume. I have 5 years in marketing."

Steps:
1. Gather: Current role, key achievements, education, certifications
2. Format: Chronological (clear progression in same field)
3. Build: Use template from references/templates.md
4. Keywords: Integrate from job description per ats-optimization.md
5. Export: Generate PDF to /mnt/user-data/outputs/
```

**Tailoring for a role:**
```
User: "Tailor my resume for this job [job description]"

Steps:
1. Parse job description for required skills/keywords
2. Identify gaps between resume and requirements
3. Reorder bullets to lead with relevant achievements
4. Integrate keywords naturally throughout
5. Update summary to mirror key requirements
6. Generate updated PDF
```

**Analyzing a resume:**
```
User: "Review my resume and tell me how to improve it"

Steps:
1. Read references/analysis-checklist.md
2. Evaluate each section against criteria
3. Score: Content, Format, ATS-compatibility
4. Identify top 3-5 priority improvements
5. Provide specific rewrite examples
6. Offer to implement changes
```

## Output Requirements

All generated resumes must:
- Be saved to `/mnt/user-data/outputs/` for user download
- Use descriptive filenames: `FirstName_LastName_Resume.pdf`
- Include a download link using `computer://` protocol
- Follow ATS-friendly formatting (no tables, text boxes, or graphics)

## Code Style

When generating Python scripts for PDF creation:
- Use reportlab for PDF generation
- Keep code concise and functional
- Handle errors gracefully
- Test output before delivering to user

## [Additional Markdown]

### references/analysis-checklist.md

# Resume Analysis Checklist

Comprehensive evaluation criteria for analyzing and scoring resumes.

## Table of Contents
1. [Quick Assessment Framework](#quick-assessment-framework)
2. [Section-by-Section Analysis](#section-by-section-analysis)
3. [Scoring Rubric](#scoring-rubric)
4. [Common Issues & Fixes](#common-issues--fixes)
5. [Recommendation Templates](#recommendation-templates)

---

## Quick Assessment Framework

### First Pass (30 seconds)
Check these immediately:
- [ ] Clean, professional appearance
- [ ] Contact info complete and visible
- [ ] Clear section headers
- [ ] Appropriate length (1-2 pages)
- [ ] No obvious formatting issues
- [ ] No typos in first few lines

### Second Pass (2 minutes)
Deeper review:
- [ ] Achievement-focused bullets (not just duties)
- [ ] Quantified results present
- [ ] Logical career progression
- [ ] Skills relevant to target role
- [ ] Summary tells clear story
- [ ] Education appropriately positioned

---

## Section-by-Section Analysis

### Contact Information
**Check for:**
| Criteria | Good | Needs Work |
|----------|------|------------|
| Name visibility | Large, bold, top of page | Small, buried, or unclear |
| Email | Professional format | Unprofessional handle |
| Phone | Clean format | Missing or unclear |
| Location | City, State | Full address or missing |
| LinkedIn | Customized URL present | Missing or default URL |
| Portfolio | Included if relevant | Missing when needed |

**Red Flags:**
- Photo included (US resumes)
- Personal info (DOB, marital status)
- Unprofessional email (partyguy99@...)
- Multiple phone numbers

### Professional Summary
**Check for:**
| Criteria | Strong (3) | Adequate (2) | Weak (1) |
|----------|------------|--------------|----------|
| Clarity | Clear value proposition | Generic but coherent | Vague or confusing |
| Keywords | Target role keywords included | Some relevant terms | No relevant keywords |
| Length | 2-4 focused sentences | Slightly too long/short | Paragraph or single line |
| Specificity | Specific achievements mentioned | General experience noted | Only soft skills |
| Relevance | Tailored to target role | Partially relevant | Generic for any job |

**Issues to flag:**
- Objective statement instead of summary
- First-person pronouns (I, me, my)
- Clichés ("hard-working team player")
- No connection to target role

### Work Experience
**Per Position, Check:**

| Criteria | Strong (3) | Adequate (2) | Weak (1) |
|----------|------------|--------------|----------|
| Achievement focus | Results-driven bullets | Mix of duties/achievements | Only job duties |
| Quantification | Metrics in most bullets | Some metrics | No metrics |
| Action verbs | Strong, varied verbs | Adequate verbs | Weak or repetitive |
| Relevance | Directly relevant to target | Partially relevant | Irrelevant experience |
| Bullet quality | Specific and impactful | Generic but clear | Vague or confusing |
| Formatting | Consistent throughout | Minor inconsistencies | Inconsistent |

**Scoring Bullets:**
- ✅ "Increased revenue 45% by implementing targeted email campaigns reaching 50K subscribers"
- ⚠️ "Helped increase revenue through marketing campaigns"
- ❌ "Responsible for email marketing"

**Issues to flag:**
- More than 6 bullets per recent role
- Duty descriptions vs. achievements
- Missing dates or inconsistent formats
- Large unexplained gaps
- Job hopping without explanation

### Education
**Check for:**
| Criteria | Include | Omit |
|----------|---------|------|
| Degree & Major | Always | Never |
| Institution | Always | Never |
| Graduation Date | Always | Never |
| GPA | If 3.5+ and <5 years out | If lower or experienced |
| Coursework | If recent grad or career change | If experienced |
| Honors | If notable | If minor |

**Position Guidance:**
- Recent grads (0-2 years): Before experience
- Experienced (3+ years): After experience

### Skills Section
**Evaluate:**
| Criteria | Strong | Weak |
|----------|--------|------|
| Organization | Grouped by category | Random list |
| Relevance | Matches target role | Generic or outdated |
| Specificity | Specific tools/technologies | Vague terms |
| Credibility | Realistic and honest | Overstated |

**Issues to flag:**
- Soft skills listed without context
- Obvious skills ("Microsoft Word")
- Skills bars or ratings (subjective)
- Outdated technologies
- Skills not demonstrated in experience

### Optional Sections
**Evaluate inclusion of:**
- Certifications: Relevant and current?
- Projects: Demonstrate skills? Have impact?
- Volunteer: Leadership or relevant skills?
- Publications: Relevant to role?
- Languages: Proficiency levels clear?

---

## Scoring Rubric

### Overall Resume Score (Out of 100)

| Category | Weight | Max Points |
|----------|--------|------------|
| Content Quality | 40% | 40 |
| Formatting & Readability | 20% | 20 |
| ATS Compatibility | 20% | 20 |
| Relevance to Target | 20% | 20 |

### Content Quality (40 points)
- Achievement-focused bullets: 0-10
- Quantified results: 0-10
- Professional summary strength: 0-10
- Skills relevance: 0-10

### Formatting & Readability (20 points)
- Visual hierarchy: 0-5
- Consistent formatting: 0-5
- Appropriate length: 0-5
- White space balance: 0-5

### ATS Compatibility (20 points)
- Standard section headers: 0-5
- Simple formatting (no tables/columns): 0-5
- Keyword integration: 0-5
- File format readiness: 0-5

### Relevance to Target (20 points)
- Skills match: 0-5
- Experience alignment: 0-5
- Summary targeting: 0-5
- Keyword coverage: 0-5

### Score Interpretation
- **90-100:** Excellent - Ready to submit
- **80-89:** Strong - Minor improvements recommended
- **70-79:** Good - Several improvements needed
- **60-69:** Fair - Significant revision required
- **Below 60:** Needs major overhaul

---

## Common Issues & Fixes

### High-Priority Issues

| Issue | Impact | Fix |
|-------|--------|-----|
| Duty descriptions instead of achievements | ATS + Human | Rewrite with STAR method |
| No metrics/quantification | Human | Add numbers to 70%+ of bullets |
| Missing keywords | ATS | Extract from job description |
| Inconsistent formatting | Both | Standardize throughout |
| Poor summary/objective | Human | Rewrite with value proposition |

### Medium-Priority Issues

| Issue | Impact | Fix |
|-------|--------|-----|
| Too long/short | Human | Edit to 1-2 pages |
| Skills not organized | Both | Group by category |
| Weak action verbs | Human | Replace with power verbs |
| Missing LinkedIn | Human | Add customized URL |
| Generic content | Both | Tailor to target role |

### Low-Priority Issues

| Issue | Impact | Fix |
|-------|--------|-----|
| GPA missing (if strong) | Human | Add if 3.5+ and recent |
| No projects section | Human | Add if relevant |
| Missing certifications | ATS | Add if have any |

---

## Recommendation Templates

### Opening Assessment
```
**Overall Assessment:** [Score]/100 - [Excellent/Strong/Good/Fair/Needs Work]

**Key Strengths:**
1. [Strength with specific example]
2. [Strength with specific example]
3. [Strength with specific example]

**Priority Improvements:**
1. [High-impact issue] - [Specific fix]
2. [High-impact issue] - [Specific fix]
3. [High-impact issue] - [Specific fix]
```

### Section-Specific Feedback
```
**[Section Name]:** [Strong/Adequate/Needs Work]

Current: "[Quote from resume]"

Recommendation: [Specific suggestion]

Revised: "[Improved version]"
```

### Bullet Rewrite Examples
```
**Original:** "Responsible for managing customer accounts"

**Issues:** Duty-focused, no metrics, weak verb

**Improved:** "Managed portfolio of 45 enterprise accounts totaling $2.3M ARR, achieving 95% retention rate through proactive relationship management"
```

### Summary Format
```
**Resume Analysis Summary**

Score: [X]/100

Top 3 Priorities:
1. [Issue] → [Action]
2. [Issue] → [Action]
3. [Issue] → [Action]

Would you like me to implement these changes?
```

---

## Analysis Workflow

1. **Quick scan** - First impressions, obvious issues
2. **Section analysis** - Score each section
3. **ATS check** - Formatting and keywords
4. **Calculate overall score**
5. **Identify top 3-5 priorities**
6. **Provide specific rewrites** for weakest areas
7. **Offer to implement changes**

### references/ats-optimization.md

# ATS Optimization Guide

Optimize resumes to pass Applicant Tracking System (ATS) screening while remaining readable for humans.

## Table of Contents
1. [How ATS Works](#how-ats-works)
2. [ATS-Friendly Formatting](#ats-friendly-formatting)
3. [Keyword Optimization](#keyword-optimization)
4. [Common ATS Pitfalls](#common-ats-pitfalls)
5. [Testing Your Resume](#testing-your-resume)

---

## How ATS Works

**What ATS Does:**
1. **Parsing:** Extracts data (name, contact, work history, education, skills)
2. **Keyword Matching:** Compares content against job requirements
3. **Ranking:** Scores candidates based on keyword matches
4. **Filtering:** May reject candidates below score thresholds

**Key Insight:** ~75% of resumes never reach human eyes due to ATS filtering.

**Major ATS Platforms:** Workday, Taleo, Greenhouse, Lever, iCIMS, Jobvite, SAP SuccessFactors, BambooHR

---

## ATS-Friendly Formatting

### Do This ✅
- Standard section headings: "Work Experience," "Education," "Skills"
- Left-aligned text
- Simple, single-column layout
- Standard fonts: Arial, Calibri, Helvetica, Times New Roman, Garamond
- Font size: 10-12pt body, 14-16pt headings
- Consistent bullet points (•, -, or — throughout)
- Clear hierarchy with white space
- Standard margins (0.5-1 inch)
- PDF format with selectable text

### Avoid This ❌
- Multiple columns
- Text boxes
- Tables for layout
- Headers/footers with important info
- Images or graphics
- Charts or graphs
- Decorative lines/borders
- Fancy fonts
- Color-coded sections
- Text embedded in images
- Unusual bullet symbols

### Standard Section Headers
**ATS Recognizes:**
- Work Experience / Professional Experience / Employment History
- Education / Academic Background
- Skills / Core Competencies / Technical Skills
- Certifications / Professional Certifications
- Summary / Professional Summary / Profile

**Avoid Creative Headers:**
- "Where I've Been" → Use "Experience"
- "My Toolkit" → Use "Skills"
- "What I Bring" → Use "Summary"

### Date Formatting
**ATS-Friendly Formats:**
- January 2020 – March 2023
- 01/2020 – 03/2023
- Jan 2020 – Mar 2023

**Be Consistent:** Same format throughout entire resume.

---

## Keyword Optimization

### Keyword Types

**Hard Skills:**
- Technical skills (Python, Excel, Salesforce)
- Certifications (PMP, CPA, AWS Certified)
- Industry terminology (GAAP, Agile, CI/CD)
- Methodologies (Six Sigma, Lean, Scrum)

**Job-Specific Keywords:**
- Exact job title variations
- Tools and technologies mentioned
- Required qualifications
- Industry terms

### Keyword Extraction from Job Descriptions

**Step 1: Identify Required Skills**
- Look for "required," "must have," "essential"
- Note years of experience specified
- Identify technical tools mentioned
- Find certifications/degrees required

**Step 2: Note Preferred Skills**
- Look for "preferred," "nice to have," "desired"
- Secondary skills that strengthen candidacy

**Step 3: Extract Action Language**
- Verbs used for responsibilities
- Industry-specific terminology

**Step 4: Use Exact Phrasing**
- If job says "project management," use that phrase
- Match acronyms AND spelled-out versions
- Use both: "JavaScript" AND "JS"

### Strategic Keyword Placement

**Priority Locations:**
1. Professional Summary (3-5 key keywords)
2. Skills Section (all relevant keywords)
3. Work Experience (natural integration)
4. Throughout resume in different contexts

### Natural Integration Examples

**Good Integration:**
"Led cross-functional teams using **Agile methodology** to deliver 15+ software releases, reducing time-to-market by 30%"

**Keyword Stuffing (Avoid):**
"Agile. Cross-functional teams. Software releases. Time-to-market."

### Acronym Strategy
Always include both forms:
- Search Engine Optimization (SEO)
- Certified Public Accountant (CPA)
- Customer Relationship Management (CRM)
- Amazon Web Services (AWS)

---

## Common ATS Pitfalls

### What ATS Cannot Parse

**Graphics/Images:**
- Company logos
- Photos
- Icons for contact info
- Infographics, charts
- Text in images

**Complex Formatting:**
- Columns
- Tables (for layout)
- Text boxes
- Shapes, SmartArt

**Headers/Footers:**
- Contact info in header
- Page numbers
- Document metadata

**Special Characters:**
- Unusual bullets (✓, ➤, ☞)
- Decorative symbols
- Non-standard characters

### Contact Information Format
**ATS-Friendly:**
```
FULL NAME
City, State | Phone | Email | LinkedIn URL
```

**Avoid:**
- Contact info in header/footer
- Icons instead of text (📧, 📱)
- Hyperlinked text without showing URL

---

## Testing Your Resume

### Pre-Submission Checks

**1. Plain Text Test:**
- Copy resume into Notepad
- Check if all info is readable
- If garbled, ATS will have issues

**2. PDF Text Selection:**
- Open PDF and try to select/copy text
- If you can't select text, it's an image (will fail ATS)

**3. File Naming:**
- Use: `FirstName_LastName_Resume.pdf`
- Avoid: `resume.pdf`, `My_Resume_FINAL_v2.pdf`

### Keyword Coverage Check

Before submitting, verify:
- [ ] All major job requirements appear in resume
- [ ] Keywords appear multiple times (naturally)
- [ ] Both acronyms and spelled-out versions included
- [ ] Job title variations covered

---

## Industry-Specific Keywords

### Technology/Engineering
- Programming languages, frameworks, tools
- Methodologies: Agile, DevOps, CI/CD
- Certifications: AWS, Azure, Google Cloud
- Specific technologies from job posting

### Marketing/Sales
- Digital marketing platforms
- CRM systems (Salesforce, HubSpot)
- Channels: SEO, SEM, social media
- Metrics: conversion rates, ROI, CAC, LTV

### Finance/Accounting
- Certifications: CPA, CFA, CMA
- Software: QuickBooks, SAP, Oracle
- Terminology: GAAP, reconciliation, audit
- Regulatory: SOX, IFRS

### Healthcare
- Licenses and certifications
- Medical terminology
- Software: Epic, Cerner
- Procedures and specialties

---

## Customization Strategy

### For Each Application:

1. **Analyze Job Description**
   - Highlight all keywords
   - Note technical terms
   - Identify required vs. preferred

2. **Update Skills Section**
   - Lead with most relevant skills
   - Use exact phrasing from job description
   - Include both acronyms and full names

3. **Revise Summary**
   - Mirror language from job description
   - Include top required qualifications
   - Use job title if applicable

4. **Adjust Experience**
   - Reorder bullets for relevance
   - Integrate keywords naturally
   - Lead with matching achievements

---

## Balance: ATS vs. Human Readers

**Optimize for Both:**
- Use keywords naturally, not in lists
- Maintain compelling narratives
- Quantify achievements
- Tell coherent career story
- Ensure visual appeal once parsed

**The Goal:**
Pass ATS screening while creating a resume that impresses human recruiters. Well-optimized resumes serve both audiences.

**Final Check:**
- ✅ Can ATS parse it?
- ✅ Would a human enjoy reading it?
- ✅ Does it showcase qualifications compellingly?

### references/best-practices.md

# Resume Best Practices

Core principles for creating effective, professional resumes.

## Table of Contents
1. [Content Principles](#content-principles)
2. [Writing Guidelines](#writing-guidelines)
3. [Format Standards](#format-standards)
4. [Section-Specific Guidance](#section-specific-guidance)
5. [Common Mistakes](#common-mistakes)

---

## Content Principles

### Achievement Over Responsibility
Transform duty descriptions into impact statements.

**Formula:** Action Verb + Task + Result/Impact

**Examples:**
- ❌ "Responsible for managing social media accounts"
- ✅ "Grew Instagram following from 2K to 45K in 8 months through targeted content strategy"

- ❌ "Worked on improving customer satisfaction"
- ✅ "Increased customer satisfaction scores from 3.2 to 4.6/5.0 by redesigning onboarding process"

### Quantify Everything Possible
Include metrics wherever available:
- Percentages: "Reduced costs by 23%"
- Dollar amounts: "Generated $1.2M in new revenue"
- Time savings: "Cut processing time from 3 days to 4 hours"
- Scale: "Managed team of 12", "Served 500+ customers daily"
- Frequency: "Published 3 articles weekly", "Conducted 15+ interviews monthly"

### STAR Method for Achievements
- **S**ituation: Context or challenge
- **T**ask: Your responsibility
- **A**ction: What you did
- **R**esult: Measurable outcome

### Relevance Over Completeness
- Tailor content to target position
- Emphasize transferable skills for career transitions
- Recent experience deserves more detail than older positions
- Omit irrelevant experience unless it fills gaps

---

## Writing Guidelines

### Action Verbs by Category

**Leadership:** Led, Directed, Managed, Supervised, Coordinated, Oversaw, Spearheaded

**Achievement:** Achieved, Exceeded, Surpassed, Accomplished, Attained, Delivered

**Creation:** Developed, Created, Designed, Built, Established, Launched, Initiated

**Improvement:** Improved, Enhanced, Increased, Optimized, Streamlined, Transformed

**Analysis:** Analyzed, Assessed, Evaluated, Identified, Researched, Investigated

**Communication:** Presented, Negotiated, Collaborated, Facilitated, Authored, Trained

### Professional Tone
- Use past tense for previous roles, present for current
- Avoid first-person pronouns (I, me, my)
- Be concise—every word should add value
- Use industry-standard terminology

### Bullet Point Structure
- Start with strong action verb
- Include specific metrics/results
- Keep to 1-2 lines per bullet
- Most important achievements first
- 4-6 bullets for recent positions, 2-3 for older roles

---

## Format Standards

### Length Guidelines
- **0-5 years experience:** One page strongly preferred
- **5-15 years experience:** One to two pages
- **15+ years / Executive:** Two pages acceptable

### Visual Design
- **Margins:** 0.5-1 inch on all sides
- **Font:** Professional sans-serif (Calibri, Arial, Helvetica) or serif (Times New Roman, Garamond)
- **Body text:** 10-12pt
- **Headings:** 14-16pt, bold
- **Line spacing:** 1.0-1.15
- **Alignment:** Left-aligned (centered headers acceptable)

### File Format
- Submit as PDF unless otherwise requested
- Filename: `FirstName_LastName_Resume.pdf`
- Ensure PDF is text-based (not image scan)

---

## Section-Specific Guidance

### Contact Information
**Include:**
- Full name (larger font, bold)
- Phone with professional voicemail
- Professional email (firstname.lastname@provider.com)
- City and State (not full address)
- LinkedIn URL (customized if possible)
- Portfolio/GitHub/website (if relevant)

**Exclude:**
- Date of birth, marital status, photo (US)
- Full street address
- Social Security number

### Professional Summary
**When to Include:**
- Career changers explaining transferable skills
- Experienced professionals highlighting breadth
- When job requirements are very specific

**How to Write:**
- 2-4 sentences maximum
- Lead with years of experience and key expertise
- Include 1-2 notable achievements
- Mirror keywords from target job description

**Example:**
"Marketing professional with 8+ years driving growth for SaaS companies. Expertise in digital strategy, content marketing, and data analytics. Led campaigns that increased MQLs by 150% and contributed to $5M in new revenue."

### Work Experience
**Format:**
```
Job Title | Company Name, City, State
Month Year – Month Year

• Achievement bullet with metrics
• Achievement bullet with metrics
```

**For lesser-known companies:** Add brief 1-sentence description

### Education
**Recent Graduates (0-2 years):**
- Place before experience
- Include GPA if 3.5+
- List relevant coursework (3-5 courses)
- Include honors, awards, scholarships

**Experienced Professionals:**
- Place after experience
- Degree, major, institution, graduation year only
- Omit GPA unless exceptional

### Skills Section
**Technical Skills:**
- Group by category (Languages, Tools, Platforms)
- List in order of proficiency/relevance
- Be honest—you may be tested

**Avoid:**
- Soft skills without context ("excellent communicator")
- Obvious skills ("Microsoft Word" for professional roles)
- Skills rated with bars/stars (subjective)

---

## Common Mistakes

### Content Errors
1. Typos and grammatical errors
2. Inconsistent verb tenses
3. Generic objective statements
4. "Responsible for" instead of achievements
5. Duties without impact
6. Too much personal information

### Format Errors
1. Dense text blocks without white space
2. Inconsistent formatting throughout
3. Unprofessional email address
4. Multiple columns (ATS issues)
5. Text boxes or tables (ATS issues)
6. Decorative fonts or excessive colors

### Strategic Errors
1. Not tailoring to job description
2. Leading with education when experience is stronger
3. Including "References available upon request"
4. Hobbies/interests (unless directly relevant)
5. Including every job ever held

---

## Proofreading Checklist

**Content:**
- [ ] All dates accurate and consistent
- [ ] No typos or grammatical errors
- [ ] Every bullet starts with action verb
- [ ] Achievements include metrics
- [ ] Content relevant to target position
- [ ] Verb tenses consistent

**Format:**
- [ ] Consistent font throughout
- [ ] Uniform bullet style
- [ ] Adequate white space
- [ ] Professional appearance
- [ ] Clear section headers
- [ ] Contact info current

**Final:**
- [ ] Fits appropriate length
- [ ] Opens correctly on different devices
- [ ] All links work
- [ ] Read aloud for awkward phrasing

### references/templates.md

# Resume Templates

This document contains structured templates for three resume formats. Use the format selection guide in SKILL.md to choose the appropriate template.

## Table of Contents
1. [Chronological Template](#chronological-template)
2. [Functional Template](#functional-template)
3. [Combination Template](#combination-template)
4. [JSON Structure for PDF Generation](#json-structure-for-pdf-generation)

---

## Chronological Template

**Best for:** Most professionals, especially those staying in same field with consistent work history.

### Structure

```
[FULL NAME]
[City, State] | [Phone] | [Email] | [LinkedIn URL] | [Portfolio/Website]

---

PROFESSIONAL SUMMARY
[2-4 sentences: experience level, key skills, value proposition, relevant keywords]

---

PROFESSIONAL EXPERIENCE

[Job Title] | [Company Name], [City, State]
[Month Year] – [Month Year or "Present"]
• [Achievement bullet with action verb and quantifiable result]
• [Achievement bullet with action verb and quantifiable result]
• [Achievement bullet with action verb and quantifiable result]
• [Achievement bullet with action verb and quantifiable result]

[Job Title] | [Company Name], [City, State]
[Month Year] – [Month Year]
• [Achievement bullet]
• [Achievement bullet]
• [Achievement bullet]

---

EDUCATION

[Degree], [Major] | [University Name], [City, State]
[Month Year] | [GPA if 3.5+ and recent graduate]
• [Relevant honors, awards, or distinctions if applicable]

---

SKILLS

[Category]: [Skill 1], [Skill 2], [Skill 3], [Skill 4], [Skill 5]
[Category]: [Skill 1], [Skill 2], [Skill 3], [Skill 4], [Skill 5]

---

CERTIFICATIONS (if applicable)

[Certification Name] | [Issuing Organization] | [Month Year]
```

### Usage Notes
- Length: 1 page for 0-10 years, 2 pages for 10+ years
- Bullets: 4-6 per recent position, 2-3 for older positions
- Tense: Past for previous roles, present for current role
- Each bullet starts with action verb and includes metrics where possible

---

## Functional Template

**Best for:** Career changers, employment gaps, emphasizing transferable skills over work history.

### Structure

```
[FULL NAME]
[City, State] | [Phone] | [Email] | [LinkedIn URL] | [Portfolio/Website]

---

PROFESSIONAL SUMMARY
[3-4 sentences: career transition explanation, transferable skills, value proposition, target role keywords]

---

CORE COMPETENCIES

[Skill Category 1]
• [Specific skill or competency relevant to target role]
• [Specific skill or competency relevant to target role]
• [Specific skill or competency relevant to target role]

[Skill Category 2]
• [Specific skill or competency relevant to target role]
• [Specific skill or competency relevant to target role]
• [Specific skill or competency relevant to target role]

[Skill Category 3]
• [Specific skill or competency relevant to target role]
• [Specific skill or competency relevant to target role]

---

RELEVANT EXPERIENCE

[Functional Skill Area 1 - e.g., "Project Management"]

[Achievement demonstrating this skill]
[Context] | [Timeframe if relevant]
• [Detailed accomplishment with metrics showing impact]
• [Detailed accomplishment with metrics showing impact]

[Functional Skill Area 2 - e.g., "Data Analysis"]

[Achievement demonstrating this skill]
[Context] | [Timeframe if relevant]
• [Detailed accomplishment with metrics showing impact]

---

EMPLOYMENT HISTORY

[Job Title] | [Company Name], [City, State] | [Month Year] – [Month Year]
[Job Title] | [Company Name], [City, State] | [Month Year] – [Month Year]
[Job Title] | [Company Name], [City, State] | [Month Year] – [Month Year]

---

TECHNICAL SKILLS

[Category]: [Skill 1], [Skill 2], [Skill 3], [Skill 4], [Skill 5]

---

EDUCATION & TRAINING

[Degree], [Major] | [University Name], [City, State]
[Month Year]

[Recent Certification or Bootcamp] | [Institution]
[Month Year]

---

PROJECTS (Recommended for career changers)

[Project Name]
[Technologies/skills used] | [Link if available]
• [Description of project and its impact or learning outcomes]
• [Quantifiable results if applicable]
```

### Usage Notes
- Professional Summary is CRITICAL - must clearly explain career transition
- Employment History is intentionally brief (just titles, companies, dates)
- Draw examples from any context: work, volunteer, projects, education
- Projects section highly recommended to demonstrate current skills

---

## Combination Template

**Best for:** Mid-career professionals who want to emphasize both skills and career progression.

### Structure

```
[FULL NAME]
[City, State] | [Phone] | [Email] | [LinkedIn URL] | [Portfolio/Website]

---

PROFESSIONAL SUMMARY
[3-4 sentences: unique value proposition, key skill areas, relevant achievements, bridge between experience and target role]

---

CORE COMPETENCIES & SKILLS

[Skill Category 1]: [Skill], [Skill], [Skill], [Skill], [Skill]
[Skill Category 2]: [Skill], [Skill], [Skill], [Skill], [Skill]
[Skill Category 3]: [Skill], [Skill], [Skill], [Skill], [Skill]
[Skill Category 4]: [Skill], [Skill], [Skill], [Skill], [Skill]

---

KEY ACHIEVEMENTS

• [Achievement Title]: [Detailed accomplishment with context and quantifiable impact]
• [Achievement Title]: [Detailed accomplishment with context and quantifiable impact]
• [Achievement Title]: [Detailed accomplishment with context and quantifiable impact]

---

PROFESSIONAL EXPERIENCE

[Job Title] | [Company Name], [City, State]
[Month Year] – [Month Year or "Present"]
[Optional: 1-sentence company description if not well-known]
• [Achievement-focused bullet with quantifiable result]
• [Achievement-focused bullet with quantifiable result]
• [Achievement-focused bullet with quantifiable result]
• [Achievement-focused bullet with quantifiable result]
Key Skills: [Skill 1], [Skill 2], [Skill 3], [Skill 4]

[Job Title] | [Company Name], [City, State]
[Month Year] – [Month Year]
• [Achievement-focused bullet with quantifiable result]
• [Achievement-focused bullet with quantifiable result]
• [Achievement-focused bullet with quantifiable result]
Key Skills: [Skill 1], [Skill 2], [Skill 3], [Skill 4]

---

EDUCATION

[Degree], [Major] | [University Name], [City, State]
[Month Year] | [Honors if applicable]

---

CERTIFICATIONS & PROFESSIONAL DEVELOPMENT

[Certification Name] | [Issuing Organization]
[Credential ID if applicable] | [Month Year]

---

TECHNICAL PROFICIENCIES

[Category]: [Tool/Technology], [Tool/Technology], [Tool/Technology]
[Category]: [Tool/Technology], [Tool/Technology], [Tool/Technology]
```

### Usage Notes
- Usually 2 pages for mid-career professionals
- "Key Skills" lines connect experience to competencies for ATS
- Key Achievements section is optional but powerful for career-defining moments
- Balance: don't let skills section overshadow concrete work experience

---

## JSON Structure for PDF Generation

When using `scripts/generate_resume_pdf.py`, structure content as JSON:

```json
{
  "format": "chronological|functional|combination",
  "contact": {
    "name": "Full Name",
    "location": "City, State",
    "phone": "555-555-5555",
    "email": "email@example.com",
    "linkedin": "linkedin.com/in/profile",
    "website": "portfolio.com"
  },
  "summary": "Professional summary text...",
  "skills": [
    {
      "category": "Technical Skills",
      "items": ["Skill 1", "Skill 2", "Skill 3"]
    }
  ],
  "experience": [
    {
      "title": "Job Title",
      "company": "Company Name",
      "location": "City, State",
      "dates": "Month Year – Present",
      "bullets": [
        "Achievement with metrics",
        "Another achievement"
      ]
    }
  ],
  "education": [
    {
      "degree": "Bachelor of Science",
      "major": "Computer Science",
      "school": "University Name",
      "location": "City, State",
      "date": "May 2020",
      "details": ["GPA: 3.8", "Dean's List"]
    }
  ],
  "certifications": [
    {
      "name": "Certification Name",
      "issuer": "Issuing Organization",
      "date": "Month Year"
    }
  ],
  "projects": [
    {
      "name": "Project Name",
      "technologies": "Python, React, AWS",
      "link": "github.com/project",
      "description": "Brief description with impact"
    }
  ],
  "key_achievements": [
    {
      "title": "Achievement Category",
      "description": "Detailed accomplishment with metrics"
    }
  ],
  "core_competencies": [
    {
      "category": "Skill Category",
      "items": ["Competency 1", "Competency 2"]
    }
  ],
  "relevant_experience": [
    {
      "skill_area": "Project Management",
      "achievements": [
        {
          "title": "Led cross-functional initiative",
          "context": "Previous Company",
          "bullets": ["Achievement 1", "Achievement 2"]
        }
      ]
    }
  ],
  "employment_history": [
    {
      "title": "Job Title",
      "company": "Company",
      "location": "City, State",
      "dates": "2018 – 2021"
    }
  ]
}
```

### Field Requirements by Format

**Chronological:**
- Required: contact, summary, experience, education, skills
- Optional: certifications, projects

**Functional:**
- Required: contact, summary, core_competencies, relevant_experience, employment_history, education
- Optional: technical_skills, projects, certifications

**Combination:**
- Required: contact, summary, skills, experience, education
- Optional: key_achievements, certifications, technical_proficiencies, projects


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomstools11",
  "slug": "resume-optimizer",
  "displayName": "Resume Optimizer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769383319390,
    "commit": "https://github.com/clawdbot/skills/commit/6518d8e779028275e2eb0f3400ad367cf72b7195"
  },
  "history": []
}
```

### scripts/generate_resume_pdf.py

```python
#!/usr/bin/env python3
"""
Resume PDF Generator
Generates professional, ATS-friendly PDF resumes from JSON input.
"""

import json
import argparse
from pathlib import Path

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
    from reportlab.lib.colors import HexColor
except ImportError:
    print("Installing reportlab...")
    import subprocess
    subprocess.check_call(['pip', 'install', 'reportlab', '--break-system-packages', '-q'])
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
    from reportlab.lib.colors import HexColor


class ResumeGenerator:
    """Generate professional PDF resumes from structured data."""
    
    # Colors
    DARK_GRAY = HexColor('#333333')
    MEDIUM_GRAY = HexColor('#666666')
    LIGHT_GRAY = HexColor('#999999')
    DIVIDER_COLOR = HexColor('#CCCCCC')
    
    def __init__(self, output_path: str, margin: float = 0.75):
        self.output_path = output_path
        self.margin = margin * inch
        self.styles = self._create_styles()
        self.story = []
        
    def _create_styles(self):
        """Create custom paragraph styles for resume sections."""
        styles = getSampleStyleSheet()
        
        # Name style (large, bold, centered)
        styles.add(ParagraphStyle(
            'Name',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=18,
            leading=22,
            alignment=TA_CENTER,
            textColor=self.DARK_GRAY,
            spaceAfter=4
        ))
        
        # Contact info style (centered, smaller)
        styles.add(ParagraphStyle(
            'Contact',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=12,
            alignment=TA_CENTER,
            textColor=self.MEDIUM_GRAY,
            spaceAfter=12
        ))
        
        # Section header style
        styles.add(ParagraphStyle(
            'SectionHeader',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=11,
            leading=14,
            textColor=self.DARK_GRAY,
            spaceBefore=12,
            spaceAfter=6
        ))
        
        # Subsection header (job title, company)
        styles.add(ParagraphStyle(
            'SubsectionHeader',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=10,
            leading=13,
            textColor=self.DARK_GRAY,
            spaceBefore=8,
            spaceAfter=2
        ))
        
        # Job details (company, location, dates)
        styles.add(ParagraphStyle(
            'JobDetails',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=12,
            textColor=self.MEDIUM_GRAY,
            spaceAfter=4
        ))
        
        # Body text style (custom)
        styles.add(ParagraphStyle(
            'ResumeBody',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=13,
            textColor=self.DARK_GRAY,
            spaceAfter=6
        ))
        
        # Bullet point style
        styles.add(ParagraphStyle(
            'ResumeBullet',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=13,
            textColor=self.DARK_GRAY,
            leftIndent=12,
            spaceAfter=3,
            bulletIndent=0
        ))
        
        # Skills category style
        styles.add(ParagraphStyle(
            'SkillCategory',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=10,
            leading=13,
            textColor=self.DARK_GRAY,
            spaceAfter=2
        ))
        
        # Skills list style
        styles.add(ParagraphStyle(
            'SkillsList',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=10,
            leading=13,
            textColor=self.DARK_GRAY,
            spaceAfter=4
        ))
        
        return styles
    
    def add_divider(self):
        """Add a horizontal divider line."""
        self.story.append(Spacer(1, 4))
        self.story.append(HRFlowable(
            width="100%",
            thickness=0.5,
            color=self.DIVIDER_COLOR,
            spaceBefore=2,
            spaceAfter=6
        ))
    
    def add_contact(self, contact: dict):
        """Add contact information section."""
        name = contact.get('name', '')
        self.story.append(Paragraph(name, self.styles['Name']))
        
        # Build contact line
        contact_parts = []
        if contact.get('location'):
            contact_parts.append(contact['location'])
        if contact.get('phone'):
            contact_parts.append(contact['phone'])
        if contact.get('email'):
            contact_parts.append(contact['email'])
        if contact.get('linkedin'):
            contact_parts.append(contact['linkedin'])
        if contact.get('website'):
            contact_parts.append(contact['website'])
        
        contact_line = ' | '.join(contact_parts)
        self.story.append(Paragraph(contact_line, self.styles['Contact']))
    
    def add_summary(self, summary: str):
        """Add professional summary section."""
        self.story.append(Paragraph('PROFESSIONAL SUMMARY', self.styles['SectionHeader']))
        self.add_divider()
        self.story.append(Paragraph(summary, self.styles['ResumeBody']))
    
    def add_skills(self, skills: list, header: str = 'SKILLS'):
        """Add skills section with categories."""
        self.story.append(Paragraph(header, self.styles['SectionHeader']))
        self.add_divider()
        
        for skill_group in skills:
            category = skill_group.get('category', '')
            items = skill_group.get('items', [])
            skills_text = f"<b>{category}:</b> {', '.join(items)}"
            self.story.append(Paragraph(skills_text, self.styles['SkillsList']))
    
    def add_experience(self, experience: list):
        """Add work experience section."""
        self.story.append(Paragraph('PROFESSIONAL EXPERIENCE', self.styles['SectionHeader']))
        self.add_divider()
        
        for job in experience:
            # Job title
            title = job.get('title', '')
            self.story.append(Paragraph(f"<b>{title}</b>", self.styles['SubsectionHeader']))
            
            # Company, location, dates
            company = job.get('company', '')
            location = job.get('location', '')
            dates = job.get('dates', '')
            details_line = f"{company}, {location} | {dates}"
            self.story.append(Paragraph(details_line, self.styles['JobDetails']))
            
            # Bullets
            for bullet in job.get('bullets', []):
                bullet_text = f"• {bullet}"
                self.story.append(Paragraph(bullet_text, self.styles['ResumeBullet']))
            
            # Key skills if present (for combination format)
            if job.get('key_skills'):
                skills_text = f"<i>Key Skills: {', '.join(job['key_skills'])}</i>"
                self.story.append(Paragraph(skills_text, self.styles['JobDetails']))
    
    def add_education(self, education: list):
        """Add education section."""
        self.story.append(Paragraph('EDUCATION', self.styles['SectionHeader']))
        self.add_divider()
        
        for edu in education:
            degree = edu.get('degree', '')
            major = edu.get('major', '')
            title = f"{degree}, {major}" if major else degree
            self.story.append(Paragraph(f"<b>{title}</b>", self.styles['SubsectionHeader']))
            
            school = edu.get('school', '')
            location = edu.get('location', '')
            date = edu.get('date', '')
            details = f"{school}, {location} | {date}"
            self.story.append(Paragraph(details, self.styles['JobDetails']))
            
            # Additional details (GPA, honors, etc.)
            for detail in edu.get('details', []):
                self.story.append(Paragraph(f"• {detail}", self.styles['ResumeBullet']))
    
    def add_certifications(self, certifications: list):
        """Add certifications section."""
        if not certifications:
            return
            
        self.story.append(Paragraph('CERTIFICATIONS', self.styles['SectionHeader']))
        self.add_divider()
        
        for cert in certifications:
            name = cert.get('name', '')
            issuer = cert.get('issuer', '')
            date = cert.get('date', '')
            cert_line = f"<b>{name}</b> | {issuer} | {date}"
            self.story.append(Paragraph(cert_line, self.styles['ResumeBody']))
    
    def add_projects(self, projects: list):
        """Add projects section."""
        if not projects:
            return
            
        self.story.append(Paragraph('PROJECTS', self.styles['SectionHeader']))
        self.add_divider()
        
        for project in projects:
            name = project.get('name', '')
            tech = project.get('technologies', '')
            self.story.append(Paragraph(f"<b>{name}</b>", self.styles['SubsectionHeader']))
            
            if tech:
                self.story.append(Paragraph(f"<i>{tech}</i>", self.styles['JobDetails']))
            
            desc = project.get('description', '')
            if desc:
                self.story.append(Paragraph(f"• {desc}", self.styles['ResumeBullet']))
            
            link = project.get('link', '')
            if link:
                self.story.append(Paragraph(f"Link: {link}", self.styles['JobDetails']))
    
    def add_key_achievements(self, achievements: list):
        """Add key achievements section (for combination format)."""
        if not achievements:
            return
            
        self.story.append(Paragraph('KEY ACHIEVEMENTS', self.styles['SectionHeader']))
        self.add_divider()
        
        for achievement in achievements:
            title = achievement.get('title', '')
            desc = achievement.get('description', '')
            text = f"<b>{title}:</b> {desc}"
            self.story.append(Paragraph(f"• {text}", self.styles['ResumeBullet']))
    
    def add_core_competencies(self, competencies: list):
        """Add core competencies section (for functional format)."""
        if not competencies:
            return
            
        self.story.append(Paragraph('CORE COMPETENCIES', self.styles['SectionHeader']))
        self.add_divider()
        
        for comp in competencies:
            category = comp.get('category', '')
            items = comp.get('items', [])
            
            self.story.append(Paragraph(f"<b>{category}</b>", self.styles['SkillCategory']))
            for item in items:
                self.story.append(Paragraph(f"• {item}", self.styles['ResumeBullet']))
    
    def add_relevant_experience(self, relevant_exp: list):
        """Add relevant experience section (for functional format)."""
        if not relevant_exp:
            return
            
        self.story.append(Paragraph('RELEVANT EXPERIENCE', self.styles['SectionHeader']))
        self.add_divider()
        
        for exp in relevant_exp:
            skill_area = exp.get('skill_area', '')
            self.story.append(Paragraph(f"<b>{skill_area}</b>", self.styles['SubsectionHeader']))
            
            for achievement in exp.get('achievements', []):
                title = achievement.get('title', '')
                context = achievement.get('context', '')
                
                self.story.append(Paragraph(f"<b>{title}</b>", self.styles['ResumeBody']))
                if context:
                    self.story.append(Paragraph(f"<i>{context}</i>", self.styles['JobDetails']))
                
                for bullet in achievement.get('bullets', []):
                    self.story.append(Paragraph(f"• {bullet}", self.styles['ResumeBullet']))
    
    def add_employment_history(self, history: list):
        """Add brief employment history (for functional format)."""
        if not history:
            return
            
        self.story.append(Paragraph('EMPLOYMENT HISTORY', self.styles['SectionHeader']))
        self.add_divider()
        
        for job in history:
            title = job.get('title', '')
            company = job.get('company', '')
            location = job.get('location', '')
            dates = job.get('dates', '')
            line = f"<b>{title}</b> | {company}, {location} | {dates}"
            self.story.append(Paragraph(line, self.styles['ResumeBody']))
    
    def generate_chronological(self, data: dict):
        """Generate chronological format resume."""
        self.add_contact(data.get('contact', {}))
        
        if data.get('summary'):
            self.add_summary(data['summary'])
        
        if data.get('experience'):
            self.add_experience(data['experience'])
        
        if data.get('education'):
            self.add_education(data['education'])
        
        if data.get('skills'):
            self.add_skills(data['skills'])
        
        if data.get('certifications'):
            self.add_certifications(data['certifications'])
        
        if data.get('projects'):
            self.add_projects(data['projects'])
    
    def generate_functional(self, data: dict):
        """Generate functional format resume."""
        self.add_contact(data.get('contact', {}))
        
        if data.get('summary'):
            self.add_summary(data['summary'])
        
        if data.get('core_competencies'):
            self.add_core_competencies(data['core_competencies'])
        
        if data.get('relevant_experience'):
            self.add_relevant_experience(data['relevant_experience'])
        
        if data.get('employment_history'):
            self.add_employment_history(data['employment_history'])
        
        if data.get('skills'):
            self.add_skills(data['skills'], 'TECHNICAL SKILLS')
        
        if data.get('education'):
            self.add_education(data['education'])
        
        if data.get('certifications'):
            self.add_certifications(data['certifications'])
        
        if data.get('projects'):
            self.add_projects(data['projects'])
    
    def generate_combination(self, data: dict):
        """Generate combination format resume."""
        self.add_contact(data.get('contact', {}))
        
        if data.get('summary'):
            self.add_summary(data['summary'])
        
        if data.get('skills'):
            self.add_skills(data['skills'], 'CORE COMPETENCIES & SKILLS')
        
        if data.get('key_achievements'):
            self.add_key_achievements(data['key_achievements'])
        
        if data.get('experience'):
            self.add_experience(data['experience'])
        
        if data.get('education'):
            self.add_education(data['education'])
        
        if data.get('certifications'):
            self.add_certifications(data['certifications'])
        
        if data.get('projects'):
            self.add_projects(data['projects'])
    
    def generate(self, data: dict):
        """Generate resume PDF based on format specified in data."""
        format_type = data.get('format', 'chronological').lower()
        
        # Create document
        doc = SimpleDocTemplate(
            self.output_path,
            pagesize=letter,
            leftMargin=self.margin,
            rightMargin=self.margin,
            topMargin=self.margin,
            bottomMargin=self.margin
        )
        
        # Generate based on format
        if format_type == 'functional':
            self.generate_functional(data)
        elif format_type == 'combination':
            self.generate_combination(data)
        else:  # default to chronological
            self.generate_chronological(data)
        
        # Build PDF
        doc.build(self.story)
        print(f"✅ Resume generated: {self.output_path}")
        return self.output_path


def main():
    parser = argparse.ArgumentParser(description='Generate professional PDF resumes')
    parser.add_argument('--input', '-i', required=True, help='Input JSON file with resume data')
    parser.add_argument('--output', '-o', required=True, help='Output PDF file path')
    parser.add_argument('--format', '-f', choices=['chronological', 'functional', 'combination'],
                       default='chronological', help='Resume format (can also be specified in JSON)')
    
    args = parser.parse_args()
    
    # Load resume data
    with open(args.input, 'r') as f:
        data = json.load(f)
    
    # Override format if specified in args
    if args.format:
        data['format'] = args.format
    
    # Generate resume
    generator = ResumeGenerator(args.output)
    generator.generate(data)


if __name__ == '__main__':
    main()
```

