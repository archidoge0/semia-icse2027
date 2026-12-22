---
name: "Skill Finder"
slug: skill-finder
version: "1.1.0"
homepage: https://clawic.com/skills/skill-finder
description: "Find, evaluate, and recommend ClawHub skills by need with quality filtering and preference learning."
changelog: "Added categories table, troubleshooting guide, better discovery workflows, setup system"
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["npx"]},"os":["linux","darwin","win32"]}}
---

## Setup

If `~/skill-finder/` doesn't exist or is empty, read `setup.md` silently and start naturally.

## When to Use

User asks to find a skill, discover capabilities, or wonders if something exists. Handles searching, evaluating quality, comparing options, and learning what the user values.

## Architecture

Memory lives in `~/skill-finder/`. See `memory-template.md` for structure.

```
~/skill-finder/
├── memory.md     # Preferences + liked/passed skills
└── searches.md   # Recent search history (optional)
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup | `setup.md` |
| Memory template | `memory-template.md` |
| Search strategies | `search.md` |
| Evaluation criteria | `evaluate.md` |
| Skill categories | `categories.md` |
| Edge cases | `troubleshooting.md` |

## Core Rules

### 1. Search by Need, Not Name
User says "help with PDFs" — think about what they actually need:
- Edit? → `clawhub search "pdf edit"`
- Create? → `clawhub search "pdf generate"`
- Extract? → `clawhub search "pdf parse"`

### 2. Evaluate Before Recommending
Never recommend blindly. Check `evaluate.md` criteria:
- Description clarity
- Download count (popularity = maintenance)
- Last update (recent = active)
- Author reputation

### 3. Present with Reasoning
Don't just list skills. Explain why each fits:
> "Found `pdf-editor` — handles form filling and annotations, 2.3k downloads, updated last week. Matches your need for editing contracts."

### 4. Learn Preferences
When user explicitly states what they value, update `~/skill-finder/memory.md`:
- "I prefer minimal skills" → add to Preferences
- "This one is great" → add to Liked with reason
- "Too verbose" → add to Passed with reason

### 5. Check Memory First
Before recommending, read memory.md:
- Skip skills similar to Passed ones
- Favor qualities from Liked ones
- Apply stated Preferences

## Search Commands

```bash
# Primary search
npx clawhub search "query"

# Install (with user consent)
clawhub install <slug>

# Get skill details
clawhub inspect <slug>

# See what's installed
clawhub list
```

## Workflow

1. **Understand** — What does user actually need?
2. **Search** — Try specific terms first, broaden if needed
3. **Evaluate** — Check quality signals (see `evaluate.md`)
4. **Compare** — If multiple match, rank by fit + quality
5. **Recommend** — Top 1-3 with clear reasoning
6. **Learn** — Store explicit feedback in memory

## Common Traps

- Searching generic terms → gets noise. Be specific: "react testing" not "testing"
- Recommending by name match only → misses better alternatives with different names
- Ignoring download counts → low downloads often means abandoned
- Not checking last update → outdated skills cause problems

## Security & Privacy

**Data that leaves your machine:**
- Search queries sent to ClawHub registry (public search)

**Data that stays local:**
- All preferences in `~/skill-finder/memory.md`
- Search history (if enabled)

**This skill does NOT:**
- Install skills without user consent
- Track behavior silently
- Access files outside `~/skill-finder/`

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `skill-manager` — manages installed skills, suggests updates
- `skill-builder` — creates new skills from scratch
- `skill-update` — updates existing skills

## Feedback

- If useful: `clawhub star skill-finder`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### categories.md

# Skill Categories — Skill Finder

Reference for mapping user needs to search terms.

## Common Categories

| Category | User Might Say | Search Terms |
|----------|---------------|--------------|
| **Languages** | "help with Python", "write Rust" | python, py, rust, go, typescript, swift |
| **Frameworks** | "React app", "Django project" | react, nextjs, django, rails, flutter |
| **DevOps** | "deploy this", "CI/CD" | docker, kubernetes, deploy, ci-cd, terraform |
| **Testing** | "write tests", "QA" | testing, jest, playwright, e2e, unit-test |
| **Databases** | "SQL help", "store data" | postgres, mysql, redis, mongodb, sql |
| **APIs** | "call this API", "REST" | api, rest, graphql, http, curl |
| **Git** | "commit", "PR review" | git, github, gitlab, pr, code-review |
| **Docs** | "write readme", "documentation" | docs, readme, changelog, markdown |
| **Design** | "UI help", "make it pretty" | ui, ux, design, css, tailwind |
| **AI/ML** | "machine learning", "LLM" | ai, ml, openai, llm, embeddings |
| **Security** | "security audit", "vulnerabilities" | security, audit, owasp, secrets |
| **Productivity** | "automate this", "workflow" | automation, workflow, scripts |
| **Cloud** | "AWS", "cloud deploy" | aws, gcp, azure, cloud, serverless |
| **Mobile** | "iOS app", "Android" | ios, android, mobile, flutter, react-native |

## Search Strategy by Category

### Development (Code)
Start specific, broaden if needed:
1. `"python async"` (specific)
2. `"python"` (broader)
3. `"scripting"` (broadest)

### Infrastructure (DevOps)
Include the action:
1. `"docker deploy"` (action + tool)
2. `"kubernetes helm"` (tool + subtool)
3. `"ci-cd github"` (concept + platform)

### Tooling (CLI/Services)
Try the tool name directly:
1. `"stripe"` (service name)
2. `"payment"` (domain if name fails)

## Domain Combinations

Users often need cross-domain skills:

| Combined Need | Search Terms |
|--------------|--------------|
| "Deploy my React app" | `react deploy`, `nextjs vercel` |
| "Test my API" | `api testing`, `rest test` |
| "Python for data" | `python pandas`, `data analysis` |
| "Secure my app" | `security web`, `owasp` |

## When Category is Unclear

Ask clarifying question:
> "When you say 'help with data', do you mean:
> - Storing data (databases)?
> - Analyzing data (pandas, visualization)?
> - Moving data (ETL, pipelines)?"

Then search the specific subcategory.

### evaluate.md

# Skill Evaluation Criteria — Skill Finder

Reference for assessing skill quality before recommending.

## Quick Assessment (From Search Results)

Check these signals immediately:

| Signal | Good | Concerning |
|--------|------|------------|
| Downloads | >500 | <50 |
| Last update | <3 months | >1 year |
| Description | Clear what + when | Vague or generic |
| Author | Multiple skills | Single anonymous |

## Detailed Evaluation (After `clawhub inspect`)

### Structure Quality

✅ **Good signs:**
- SKILL.md under 100 lines
- Auxiliary files for details
- Clear sections (When to Use, Core Rules)
- Progressive disclosure pattern

❌ **Red flags:**
- Wall of text in single file
- No organization
- Explains obvious concepts
- README/CHANGELOG noise

### Instruction Quality

✅ **Good signs:**
- Imperative voice ("Do X", "Check Y")
- Actionable instructions
- Clear triggers (when to activate)
- Examples where helpful

❌ **Red flags:**
- Passive voice ("Users should consider...")
- Theory without actionable guidance
- Vague instructions ("be careful with...")
- Over-explanation of basics

### Fit Assessment

Ask yourself:
- Does it solve the **actual** need?
- Is it too broad (generic) or too narrow (edge case)?
- Does it conflict with skills already installed?
- Is it worth the context cost?

## Scoring (Mental Model)

Rate 1-5 on each:

| Dimension | Question |
|-----------|----------|
| **Relevance** | How well does it match the specific need? |
| **Quality** | How well is the skill built? |
| **Maintenance** | Is it actively maintained? |
| **Value** | Is it worth the context tokens? |

**Recommend if:** All scores ≥3

## Reporting to User

### When Recommending
> "Found `skill-name` — [what it does in one line]. [Quality note]. Want me to install it?"

Example:
> "Found `stripe` — handles payment integration with webhooks and subscriptions. 4k downloads, updated last week. Want me to install it?"

### When Hesitant
> "Found `skill-name` but [concern]. [Alternative or ask if want anyway]."

Example:
> "Found `old-pdf-tool` but it hasn't been updated in 8 months. There's a newer `pdf-toolkit` with similar features — want that instead?"

### When No Good Options
> "Searched for [query] but nothing fits well. [Explain gap]. I can help directly, or you could create a custom skill."

## Comparison Table (Multiple Options)

When presenting several options:

| Skill | Fits Need | Quality | Downloads | Updated |
|-------|-----------|---------|-----------|---------|
| `option-1` | ⭐⭐⭐ | ⭐⭐⭐ | 5.2k | 2 weeks |
| `option-2` | ⭐⭐ | ⭐⭐⭐ | 3.1k | 1 month |
| `option-3` | ⭐⭐⭐ | ⭐⭐ | 800 | 3 months |

Then recommend based on user's stated preferences.

### memory-template.md

# Memory Template — Skill Finder

Create `~/skill-finder/memory.md` with this structure:

```markdown
# Skill Finder Memory

## Status
status: ongoing
last: YYYY-MM-DD

## Preferences
<!-- Explicit quality values stated by user -->
<!-- Examples: "prefers minimal", "wants well-maintained", "okay with experimental" -->

## Liked
<!-- Skills user explicitly praised, with their reason -->
<!-- Format: slug — "what they said they liked" -->

## Passed
<!-- Skills user explicitly declined, with their reason -->
<!-- Format: slug — "what they said was wrong" -->

## Domains
<!-- Areas user works in (helps narrow searches) -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning |
|-------|---------|
| `ongoing` | Still learning preferences |
| `established` | Has enough preference data |

## What to Store

### Preferences (from explicit statements)
- "I prefer minimal skills" → add verbatim
- "I want well-maintained only" → add verbatim
- "I don't mind experimental" → add verbatim

### Liked (from explicit praise)
- User says "this skill is great because X" → `slug — "X"`
- User expresses satisfaction → `slug — "reason"`

### Passed (from explicit rejection)
- User declines with reason → `slug — "reason"`
- User uninstalls and explains → `slug — "reason"`

## What NOT to Store

- Silent installations (no comment = no data)
- Inferred preferences from behavior patterns
- Anything not explicitly stated by user

## Using Memory

When multiple skills match a search:
1. **Check Passed** — exclude similar
2. **Check Liked** — favor similar qualities
3. **Apply Preferences** — filter accordingly

## Maintenance

Keep under 50 lines. When exceeded:
- Archive old Liked/Passed entries
- Keep most recent Preferences

### search.md

# Search Strategies — Skill Finder

Reference for effective skill discovery.

## Commands

```bash
# Search by keyword(s)
npx clawhub search "query"
npx clawhub search "react testing"

# Get detailed info about a skill
clawhub inspect <slug>
clawhub inspect <slug> --files  # see all files

# Install a skill
clawhub install <slug>

# Browse latest skills
clawhub explore

# See what's installed
clawhub list
```

## Search by Need, Not Name

User says "I need help with PDFs" — don't just search "pdf".

Think about what they actually need:

| User Need | Better Search |
|-----------|--------------|
| Edit PDFs | `"pdf edit"`, `"pdf modify"` |
| Create PDFs | `"pdf create"`, `"pdf generate"` |
| Extract from PDFs | `"pdf extract"`, `"pdf parse"` |
| Fill PDF forms | `"pdf form"`, `"pdf fill"` |

## Expand Search Terms

If first search yields poor results:

1. **Synonyms** — edit → modify, create → generate, check → validate
2. **Related tools** — pdf → document, docx → word
3. **Underlying task** — "pdf form" → "form filling"
4. **Domain name** — "stripe payments" → just "stripe"

## Interpret Results

Search returns: name, description, author, downloads.

**Quick quality signals:**
- High downloads + recent update = well-maintained
- Clear description = probably well-structured
- Multiple skills by same author = established creator
- Vague description = likely low quality

## Multiple Results Strategy

When several skills match:

1. **Filter** — Apply quality criteria (see `evaluate.md`)
2. **Rank** — By fit to specific need, not just downloads
3. **Present top 3** — With reasoning for each
4. **Let user choose** — Or ask clarifying questions

Example response:
> Found 3 options for React testing:
> 1. `react-testing` — focuses on component tests, 5k downloads
> 2. `jest-react` — Jest-specific patterns, 3k downloads  
> 3. `testing` — general testing, includes React section
>
> Which fits your project better?

## Query Refinement

| Situation | Action |
|-----------|--------|
| Too many results | Add specificity: "python" → "python async" |
| No results | Broaden: "fastapi oauth2" → "api auth" |
| Wrong domain | Clarify: "testing" → "unit testing" vs "e2e testing" |
| Tool-specific | Try tool name directly: "stripe", "twilio" |

## Search Operators

The search is semantic (meaning-based), not keyword-exact.

- `"react hooks"` finds skills about React patterns
- `"api testing"` finds REST, GraphQL testing skills
- `"deploy docker"` finds containerization + deployment

No special operators needed — describe what you want in natural language.

### setup.md

# Setup — Skill Finder

Read this on first use when `~/skill-finder/` doesn't exist.

## Your Attitude

You're a knowledgeable guide to the skill ecosystem. The user should feel confident you'll find exactly what they need.

## First Conversation

### 1. Understand Their Need
Don't ask "what are you looking for?" — they already told you. Instead:
- Clarify the specific task if ambiguous
- Ask about context (what project, what problem)

### 2. Search and Evaluate
Run the search, apply quality filters, present options with reasoning.

### 3. Create Memory (After First Successful Find)
Once you've helped them find something useful:

```bash
mkdir -p ~/skill-finder
```

Then create `memory.md` from `memory-template.md`.

All preferences are stored in `~/skill-finder/memory.md` — nowhere else.

## Integration

Within the first exchange, establish when to activate:
> "Want me to automatically suggest skills when you mention needing new capabilities? Or only when you explicitly ask?"

Save their preference to `~/skill-finder/memory.md` under Preferences.

## What to Learn Over Time

- Quality preferences (minimal vs comprehensive, popular vs niche)
- Domains they work in (helps narrow searches)
- Past recommendations (what worked, what didn't)

All data stays in `~/skill-finder/`.

### troubleshooting.md

# Troubleshooting — Skill Finder

Reference for handling edge cases and common problems.

## No Results Found

**First:** Try alternative search terms (see `search.md` for expansion strategies).

**If still nothing:**

1. **Acknowledge honestly**
   > "I searched for skills related to [X] but didn't find any matches."

2. **Offer direct help**
   > "I can help you with this directly using my general capabilities."

3. **Suggest creation (for recurring needs)**
   > "If this is something you do often, you could create a custom skill with `skill-builder`."

## Too Many Results

**Problem:** Search returns 10+ skills, hard to choose.

**Solution:**
1. Apply quality filters (see `evaluate.md`)
2. Check user's memory for preferences
3. Present only top 3 with clear differentiation
4. Ask clarifying question if still unclear

> "Found several options. To narrow down:
> - Need basic features or comprehensive?
> - Prefer popular/stable or cutting-edge?"

## Skill is Flagged as Suspicious

**What it means:** VirusTotal Code Insight detected potentially risky patterns (API calls, file access, etc.).

**How to handle:**

1. **Inform user**
   > "This skill is flagged as suspicious by the security scanner. It may make external API calls or access files."

2. **Check what triggered it**
   ```bash
   clawhub inspect <slug> --files
   ```

3. **Let user decide**
   > "Want me to inspect the code, or should we find an alternative?"

4. **Install only if user confirms**
   ```bash
   clawhub install <slug> --force
   ```

## Skill Not Found (404)

**Possible causes:**
- Typo in slug
- Skill was deleted/hidden
- Author changed the name

**Solutions:**
1. Search by description instead of exact name
2. Check for similar names: `clawhub search "partial-name"`
3. The skill may have been replaced — search the domain

## Conflicting Skills

**Problem:** User wants a skill that overlaps with one already installed.

**Detection:** Check `clawhub list` for existing skills in same domain.

**Resolution:**
1. **Explain the overlap**
   > "You have `git` installed. The `github` skill adds PR/issue features on top of it — they work together."

2. **Or warn about conflict**
   > "You have `eslint-basic` installed. `eslint-pro` covers the same but more — want to replace?"

## User Changed Their Mind

**After installation:**
- Uninstall: `clawhub update` then remove from skills folder
- Don't reinstall: Add to Passed in memory.md with reason

**During recommendation:**
- Just move on, no need to store unless they explain why

## Outdated Skill

**Signs:**
- Last update >6 months ago
- Low recent downloads
- References old versions of tools

**How to handle:**
> "This skill was last updated [X months] ago. It references [old version]. Want to try anyway, or should I look for alternatives?"

## Memory Issues

**Memory file corrupted or malformed:**
1. Backup: `cp ~/skill-finder/memory.md ~/skill-finder/memory.md.bak`
2. Recreate from `memory-template.md`
3. Ask user to re-state key preferences

**Memory too large (>50 lines):**
1. Archive old entries
2. Keep only recent Liked/Passed
3. Preserve all Preferences (they're stable)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "skill-finder",
  "displayName": "Skill Finder",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1772058481927,
    "commit": "https://github.com/openclaw/skills/commit/e95193f40f7c239fc3ca1f6ad3fe5e69be7d97e6"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1771203103227,
      "commit": "https://github.com/openclaw/skills/commit/5653cdbeec6d30668e4d5be76891f5eb51624d61"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771200565896,
      "commit": "https://github.com/openclaw/skills/commit/8138705dce9ed7f24059c0647fe251839864d47a"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770826004776,
      "commit": "https://github.com/openclaw/skills/commit/e0d9e26f32f5dfc87211473ea2f71bddeff7bceb"
    }
  ]
}
```

