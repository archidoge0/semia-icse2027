---
name: job-hunter
description: Comprehensive job search assistant for finding, evaluating, and applying to job opportunities. Use when a user needs help with job hunting, job searching, finding openings, evaluating job fit, preparing applications, writing cover letters, interview preparation, salary research, or tracking applications. Supports multi-source job search across LinkedIn, Indeed, Glassdoor, and more with automated fit scoring against a candidate profile.
---

# Job Hunter

End-to-end job search assistant — from finding opportunities to landing interviews.

## Quick Start

### 1. Set up candidate profile

Create a profile JSON for the user. Use the template at `{baseDir}/references/profile-template.json` as a starting point. Ask the user about:
- Target roles and seniority level
- Key skills and tools
- Location preferences (cities + remote)
- Salary expectations
- Dealbreakers and excluded companies
- Preferred industries/domains

Save as `profile.json` in the workspace.

### 2. Search for jobs

Use the `web_search` tool with multiple queries to cast a wide net:

```
site:linkedin.com/jobs "[role]" "[city]"
site:indeed.com "[role]" "[city]"  
site:glassdoor.com/job "[role]" "[city]"
"[role]" "[city]" hiring 2025 2026
```

Expand keywords — don't just search one title. See `{baseDir}/references/search-strategies.md` for keyword expansion patterns.

Alternative: run the search script if Brave API is available:
```bash
{baseDir}/scripts/search_jobs.sh "CX Manager" --location "Amsterdam" --days 7
```

### 3. Evaluate fit

For each job found, run fit analysis:
```bash
python3 {baseDir}/scripts/analyze_fit.py --profile profile.json --jobs jobs.json --threshold 50
```

Or evaluate manually using this framework:
- **Skill match** (40%): Does user have 60%+ of required skills?
- **Seniority match** (25%): Right level — not over/under qualified?
- **Location match** (15%): Compatible location or remote?
- **Domain match** (10%): Preferred industry/domain?
- **Red flags** (10%): Excluded companies? Dealbreakers?

Score: 🟢 75+ great | 🟡 55-74 good | 🟠 40-54 stretch | 🔴 <40 skip

### 4. Present results

For each job, present:
- **Role & Company** with direct link
- **Fit score** with color indicator
- **Why it's a match** (top 3 skill matches)
- **Gaps to address** (missing skills to highlight as "eager to learn")
- **Salary estimate** if available
- **Recommendation**: Apply / Maybe / Skip

## Application Support

### Cover letters
Read `{baseDir}/references/cover-letter-guide.md` for structure and tone guidelines. Generate tailored cover letters that:
- Reference specific company details (not generic)
- Map user's experience to top 2-3 job requirements
- Include quantified achievements
- Stay under 350 words

### Interview prep
Read `{baseDir}/references/interview-prep.md` for complete preparation framework. Help with:
- Company research summaries
- STAR stories for key requirements
- Tailored "tell me about yourself" script
- Salary negotiation talking points
- Questions to ask the interviewer

### Salary research
```bash
bash {baseDir}/scripts/salary_research.sh "Job Title" "Location"
```
Cross-reference 3+ sources. In the Netherlands: factor in 8% holiday allowance, possible 13th month, pension.

## Daily Brief Format

When running as a scheduled job search brief:

1. **New opportunities** — jobs found in last 24h with fit scores and direct links
2. **Application status** — updates on pending applications
3. **Action items** — what to apply to today, follow-ups due
4. **Market intel** — industry trends, salary movements, hiring patterns

## Tracking

Maintain a job tracker with:
- Company, role, date found, source URL
- Fit score and recommendation
- Status: `new` → `applied` → `screening` → `interview` → `offer`/`rejected`/`ghosted`
- Applied/skipped with reason
- Contact info and follow-up dates

## Tips for Agents

- **Never apply on behalf of the user** — present opportunities, let them decide
- **Don't overwhelm** — 3-5 quality matches beat 20 mediocre ones
- **Track excluded companies** — never suggest the same company twice after rejection
- **Be honest about fit** — stretches are okay to flag, but don't oversell poor matches
- **Respect dealbreakers** — if user said no customer service, don't suggest it even if "it's a great company"
- **Update the profile** — as you learn user preferences, refine the profile
- **Celebrate wins** — applied to a job? Got an interview? Acknowledge it

## [Additional Markdown]

### references/cover-letter-guide.md

# Cover Letter & Application Guide

## Cover Letter Structure (250-350 words)

### Paragraph 1: Hook (2-3 sentences)
- Open with something specific about the company (not generic flattery)
- Connect it to your genuine interest
- Mention the role title

### Paragraph 2: Value Proposition (3-4 sentences)
- Your most relevant achievement (quantified)
- How your experience maps to their top 2-3 requirements
- Show you understand their challenges

### Paragraph 3: Cultural Fit (2-3 sentences)
- Why this company specifically (not just the role)
- Something from their values/culture that resonates
- Brief mention of soft skills relevant to the team

### Paragraph 4: Close (1-2 sentences)
- Express enthusiasm for next steps
- Keep it confident but not arrogant

## Tone Guidelines
- Professional but human — no corporate jargon
- Confident, not desperate
- Specific, not generic (every cover letter should feel unique)
- Show personality — you're a person, not a template

## LinkedIn Application Tips
- "Easy Apply" jobs get 100x more applications — stand out by also messaging the recruiter
- Find the hiring manager on LinkedIn, send a brief note
- Personalize the connection request (mention the role)

## Networking Message Template
"Hi [Name], I came across the [Role] position at [Company] and I'm really interested. I noticed you're on the [team] — would love to learn more about the team culture. Happy to chat briefly if you're open to it!"

## Red Flags in Job Listings
- "Fast-paced environment" = potentially chaotic
- "Wear many hats" = under-resourced
- "Competitive salary" with no range = might lowball
- "Family" culture = potential boundary issues
- Fixed-term < 6 months unless strategic
- Requirements listing 15+ skills = they don't know what they want
- "Must have 10 years in a 5-year-old technology"

### references/interview-prep.md

# Interview Preparation Guide

## Before the Interview

### Company Research Checklist
1. Company mission, values, recent news
2. Product/service — try it yourself if possible
3. Competitors and market position
4. Recent press releases, funding rounds, layoffs
5. Glassdoor reviews (look for patterns, not outliers)
6. LinkedIn: team size, hiring pace, who you'd report to
7. Tech stack / tools they use (from job listing + LinkedIn)

### Prepare Your Stories (STAR Format)
For each key skill in the job listing, prepare a story:
- **S**ituation: Context and background
- **T**ask: Your specific responsibility
- **A**ction: What YOU did (not the team)
- **R**esult: Quantified outcome (%, $, time saved)

### Essential Stories to Have Ready
1. A time you drove measurable growth/improvement
2. A time you handled a difficult stakeholder
3. A time you failed and what you learned
4. A time you worked cross-functionally
5. A time you used data to make a decision
6. Why you left / are leaving your last role (keep positive)

## Common Question Frameworks

### "Tell me about yourself" (2 min max)
Structure: Present → Past → Future
1. Current situation (1 sentence)
2. Relevant experience highlights (3-4 sentences)
3. Why this role excites you (1-2 sentences)

### "Why this company?"
Connect: your values → their mission → specific examples from research

### "What's your salary expectation?"
- Research first (use salary_research.sh)
- Give a range, anchor high
- "Based on my research and experience, I'm looking at €X-Y, but I'm open to discussing the full package"
- Never give a number first if you can avoid it

### "Do you have questions for us?"
Always have 3-5 ready:
1. "What does success look like in the first 90 days?"
2. "What's the biggest challenge the team is facing right now?"
3. "How is performance measured and reviewed?"
4. "What's the team structure and who would I work with most?"
5. "What's something you wish you'd known before joining?"

## After the Interview

### Follow-up Email (within 24h)
- Thank them for their time
- Reference something specific from the conversation
- Briefly reinforce why you're a great fit
- Keep it under 150 words

### Tracking
Log in your job tracker:
- Date, interviewer names, questions asked
- Your gut feeling (1-5)
- Red flags noticed
- Questions still unanswered
- Next steps and timeline they mentioned

### references/search-strategies.md

# Job Search Strategies

## Search Query Patterns

### Multi-source search (cast wide net)
Run these queries to find jobs across platforms:
1. `site:linkedin.com/jobs "[role]" "[city]"` — LinkedIn
2. `site:indeed.com "[role]" "[city]"` — Indeed  
3. `site:glassdoor.com/job "[role]" "[city]"` — Glassdoor
4. `"[role]" "[city]" hiring 2025 2026` — General
5. `"[role]" remote "[industry]" jobs` — Remote-specific

### Keyword expansion
Don't just search the exact title. Expand:
- "CX Manager" → also search "Customer Experience", "CX Specialist", "CX Lead", "Experience Manager"
- "Growth Manager" → also "Growth Marketing", "Growth Lead", "Growth Analyst", "Experimentation"
- "CRO" → also "Conversion Optimization", "Optimization Lead", "A/B Testing", "Experimentation"

### Company-first approach
1. List 20-30 dream companies
2. Check their careers pages directly
3. Set up Google Alerts: `site:company.com/careers "[role keyword]"`
4. Follow them on LinkedIn for job posts

## Evaluation Framework

### Quick Screen (30 seconds)
1. Job title — does it match your level?
2. Company — any red flags? Already applied/excluded?
3. Location — compatible?
4. Posted date — stale listings (>30 days) are risky

### Deep Evaluation (5 minutes)
1. **Skill match** — do you have 60%+ of required skills?
2. **Level match** — not too junior, not too senior?
3. **Growth potential** — will you learn and develop?
4. **Compensation signals** — any salary range posted?
5. **Team/manager** — can you find them on LinkedIn?

### Fit Score Guide
- 🟢 **75-100**: Great fit — apply immediately
- 🟡 **55-74**: Good fit — worth applying, highlight transferable skills
- 🟠 **40-54**: Stretch — only if company/role is exciting
- 🔴 **Below 40**: Skip — save your energy

## Daily Job Search Routine (30-45 min)
1. Check saved searches on LinkedIn/Indeed (5 min)
2. Review new postings from target companies (10 min)
3. Apply to 1-2 strong matches with tailored applications (15-20 min)
4. Send 1-2 networking messages (5 min)
5. Update job tracker (2 min)

## Tracking Best Practices
Track every application with:
- Company, role, date applied, source
- Status: applied → screening → interview → offer/rejected
- Contact person (recruiter/hiring manager)
- Salary range if known
- Notes on fit and interest level
- Follow-up dates

## Networking Events & Job Fairs
- Register early, research companies attending
- Prepare a 30-second elevator pitch
- Bring business cards or have LinkedIn QR ready
- Follow up within 24 hours with a personalized message
- Focus on conversations, not collecting swag


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sharbelayy",
  "slug": "job-hunter",
  "displayName": "Job Hunter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771088600809,
    "commit": "https://github.com/openclaw/skills/commit/6990fb234bb66d6ea20afe752aa33bfca060e277"
  },
  "history": []
}
```

### references/profile-template.json

```json
{
  "name": "",
  "level": "mid",
  "title": "Current or target job title",
  "skills": [
    "Skill 1",
    "Skill 2"
  ],
  "tools": [
    "Tool 1",
    "Tool 2"
  ],
  "years_experience": 5,
  "locations": ["Amsterdam", "Remote"],
  "open_to_remote": true,
  "preferred_domains": [
    "e-commerce",
    "tech",
    "SaaS"
  ],
  "languages": ["English", "Dutch"],
  "salary_range": {
    "min": 4500,
    "max": 7000,
    "currency": "EUR",
    "period": "monthly",
    "note": "gross"
  },
  "dealbreakers": [
    "customer service",
    "cold calling",
    "night shifts"
  ],
  "exclude_companies": [
    "CompanyA",
    "CompanyB"
  ],
  "preferences": {
    "company_size": "any",
    "contract_type": "permanent",
    "min_contract_months": 12,
    "industry_blacklist": [],
    "must_have": [],
    "nice_to_have": []
  },
  "cv_highlights": [
    "Led X initiative resulting in Y% improvement",
    "Managed team of N people across M markets"
  ]
}
```

### scripts/analyze_fit.py

```python
#!/usr/bin/env python3
"""
Job Fit Analyzer — Scores job listings against a candidate profile.

Usage: analyze_fit.py --profile profile.json --jobs jobs.json [--threshold 60]

Input:
  - profile.json: Candidate profile with skills, experience, preferences
  - jobs.json: Array of job listings with title, description, requirements

Output: JSON with scored and ranked jobs, fit analysis, and recommendations.
"""

import json
import sys
import argparse
import re
from collections import Counter

def load_json(path):
    with open(path) as f:
        return json.load(f)

def normalize(text):
    """Lowercase and clean text for matching."""
    return re.sub(r'[^a-z0-9\s+#.]', ' ', text.lower())

def extract_keywords(text):
    """Extract meaningful keywords from text."""
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'been',
        'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
        'could', 'should', 'may', 'might', 'shall', 'can', 'need', 'dare',
        'ought', 'used', 'this', 'that', 'these', 'those', 'i', 'me', 'my',
        'we', 'our', 'you', 'your', 'he', 'she', 'it', 'they', 'them',
        'what', 'which', 'who', 'when', 'where', 'why', 'how', 'all', 'each',
        'every', 'both', 'few', 'more', 'most', 'other', 'some', 'such', 'no',
        'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 'just',
        'about', 'above', 'after', 'again', 'also', 'as', 'because', 'before',
        'between', 'through', 'during', 'if', 'into', 'over', 'then', 'under',
        'while', 'able', 'experience', 'working', 'work', 'team', 'role',
        'looking', 'join', 'company', 'opportunity', 'position', 'based',
        'including', 'across', 'within', 'well', 'new', 'etc', 'strong'
    }
    words = normalize(text).split()
    return [w for w in words if w not in stop_words and len(w) > 2]

def compute_skill_match(profile_skills, job_text):
    """Score how many profile skills appear in the job text."""
    job_normalized = normalize(job_text)
    matches = []
    misses = []
    for skill in profile_skills:
        skill_lower = skill.lower()
        if skill_lower in job_normalized:
            matches.append(skill)
        else:
            # Try partial match for multi-word skills
            words = skill_lower.split()
            if len(words) > 1 and any(w in job_normalized for w in words if len(w) > 3):
                matches.append(skill)
            else:
                misses.append(skill)
    return matches, misses

def compute_seniority_match(profile_level, job_title, job_text):
    """Check if seniority level matches."""
    combined = normalize(job_title + ' ' + job_text)
    
    senior_signals = ['senior', 'sr.', 'lead', 'principal', 'head of', 'director', 'vp', 'manager']
    junior_signals = ['junior', 'jr.', 'entry', 'associate', 'intern', 'trainee', 'graduate']
    mid_signals = ['mid-level', 'mid level', 'specialist', 'analyst', 'coordinator']
    
    job_level = 'mid'
    if any(s in combined for s in senior_signals):
        job_level = 'senior'
    elif any(s in combined for s in junior_signals):
        job_level = 'junior'
    
    level_map = {'junior': 1, 'mid': 2, 'senior': 3}
    profile_num = level_map.get(profile_level.lower(), 2)
    job_num = level_map.get(job_level, 2)
    
    diff = abs(profile_num - job_num)
    if diff == 0:
        return 100, job_level, "Perfect level match"
    elif diff == 1:
        direction = "stretch" if job_num > profile_num else "might be below your level"
        return 60, job_level, f"Close match — {direction}"
    else:
        return 20, job_level, "Significant level mismatch"

def compute_location_match(profile_locations, profile_remote, job_text, job_title):
    """Score location compatibility."""
    combined = normalize(job_text + ' ' + job_title)
    
    if 'remote' in combined or 'work from home' in combined or 'wfh' in combined:
        if profile_remote:
            return 100, "Remote — perfect match"
        return 80, "Remote available"
    
    if 'hybrid' in combined:
        for loc in profile_locations:
            if loc.lower() in combined:
                return 90, f"Hybrid in {loc}"
        return 50, "Hybrid — check location"
    
    for loc in profile_locations:
        if loc.lower() in combined:
            return 100, f"On-site in {loc} — matches your location"
    
    return 30, "Location may not match — check listing"

def analyze_job(profile, job):
    """Full fit analysis for a single job."""
    title = job.get('title', '')
    description = job.get('description', '')
    combined_text = f"{title} {description}"
    
    # 1. Skill match (40% weight)
    all_skills = profile.get('skills', []) + profile.get('tools', [])
    matched_skills, missing_skills = compute_skill_match(all_skills, combined_text)
    skill_score = min(100, (len(matched_skills) / max(len(all_skills), 1)) * 150)  # Boost: don't need ALL skills
    
    # 2. Seniority match (25% weight)
    seniority_score, job_level, seniority_note = compute_seniority_match(
        profile.get('level', 'mid'), title, description
    )
    
    # 3. Location match (15% weight)
    location_score, location_note = compute_location_match(
        profile.get('locations', []),
        profile.get('open_to_remote', True),
        combined_text, title
    )
    
    # 4. Industry/domain match (10% weight)
    domain_keywords = profile.get('preferred_domains', [])
    domain_matches = [d for d in domain_keywords if d.lower() in normalize(combined_text)]
    domain_score = min(100, (len(domain_matches) / max(len(domain_keywords), 1)) * 200) if domain_keywords else 70
    
    # 5. Red flags (10% weight)
    red_flag_score = 100
    red_flags = []
    exclude = [x.lower() for x in profile.get('exclude_companies', [])]
    
    # Check excluded companies
    for company in exclude:
        if company in normalize(combined_text):
            red_flag_score = 0
            red_flags.append(f"Excluded company: {company}")
    
    # Check deal-breakers
    dealbreakers = [x.lower() for x in profile.get('dealbreakers', [])]
    for db in dealbreakers:
        if db in normalize(combined_text):
            red_flag_score = max(0, red_flag_score - 50)
            red_flags.append(f"Dealbreaker: {db}")
    
    # Weighted total
    total = (
        skill_score * 0.40 +
        seniority_score * 0.25 +
        location_score * 0.15 +
        domain_score * 0.10 +
        red_flag_score * 0.10
    )
    
    return {
        'job': job,
        'score': round(total),
        'breakdown': {
            'skills': {'score': round(skill_score), 'matched': matched_skills, 'missing': missing_skills[:5]},
            'seniority': {'score': seniority_score, 'detected_level': job_level, 'note': seniority_note},
            'location': {'score': location_score, 'note': location_note},
            'domain': {'score': round(domain_score), 'matched': domain_matches},
            'red_flags': {'score': red_flag_score, 'flags': red_flags}
        },
        'verdict': 'great_fit' if total >= 75 else 'good_fit' if total >= 55 else 'stretch' if total >= 40 else 'skip'
    }

def main():
    parser = argparse.ArgumentParser(description='Analyze job fit against candidate profile')
    parser.add_argument('--profile', required=True, help='Path to candidate profile JSON')
    parser.add_argument('--jobs', required=True, help='Path to jobs JSON array')
    parser.add_argument('--threshold', type=int, default=0, help='Minimum score to include (0-100)')
    args = parser.parse_args()
    
    profile = load_json(args.profile)
    jobs = load_json(args.jobs)
    
    results = [analyze_job(profile, job) for job in jobs]
    results.sort(key=lambda x: x['score'], reverse=True)
    
    if args.threshold > 0:
        results = [r for r in results if r['score'] >= args.threshold]
    
    output = {
        'total_analyzed': len(jobs),
        'total_passing': len(results),
        'results': results,
        'summary': {
            'great_fit': len([r for r in results if r['verdict'] == 'great_fit']),
            'good_fit': len([r for r in results if r['verdict'] == 'good_fit']),
            'stretch': len([r for r in results if r['verdict'] == 'stretch']),
            'skip': len([r for r in results if r['verdict'] == 'skip'])
        }
    }
    
    print(json.dumps(output, indent=2))

if __name__ == '__main__':
    main()
```

### scripts/salary_research.sh

```shell
#!/usr/bin/env bash
# Salary Research — Search for salary data for a given role and location
# Usage: salary_research.sh "job title" "location"
#
# Outputs search queries for the agent to use with web_search/web_fetch tools.
# Sources: Glassdoor, LinkedIn Salary, levels.fyi, Payscale, Indeed

set -euo pipefail

ROLE="${1:?Usage: salary_research.sh \"job title\" \"location\"}"
LOCATION="${2:-}"

cat << EOF
{
  "role": "${ROLE}",
  "location": "${LOCATION}",
  "search_queries": [
    "${ROLE} salary ${LOCATION} glassdoor 2025 2026",
    "${ROLE} salary range ${LOCATION} linkedin",
    "${ROLE} compensation ${LOCATION} levels.fyi",
    "${ROLE} salary ${LOCATION} payscale",
    "${ROLE} salary netherlands europe indeed"
  ],
  "fetch_urls": [
    "https://www.glassdoor.com/Salaries/${ROLE// /-}-salary-SRCH_KO0,${#ROLE}.htm",
    "https://www.levels.fyi/t/${ROLE// /-}"
  ],
  "tips": [
    "Cross-reference at least 3 sources for accuracy",
    "Check if salary is gross or net, monthly or annual",
    "Factor in benefits: pension, holiday allowance (8% in NL), 13th month",
    "In the Netherlands, use the 'Loonwijzer' tool for local benchmarks",
    "Consider total compensation: base + bonus + equity + benefits"
  ]
}
EOF
```

### scripts/search_jobs.sh

```shell
#!/usr/bin/env bash
# Job Hunter — Multi-source job search aggregator
# Usage: search_jobs.sh "role keywords" [--location "city"] [--remote] [--days 7] [--limit 20]
#
# Searches multiple job boards via web scraping and returns structured results.
# Sources: LinkedIn, Indeed, Glassdoor (via Google site: search)
#
# Output: JSON array of job objects to stdout
# Requires: curl, python3

set -euo pipefail

QUERY="${1:?Usage: search_jobs.sh \"role keywords\" [--location city] [--remote] [--days 7] [--limit 20]}"
LOCATION=""
REMOTE=false
DAYS=7
LIMIT=20

shift
while [[ $# -gt 0 ]]; do
    case "$1" in
        --location) LOCATION="$2"; shift 2 ;;
        --remote) REMOTE=true; shift ;;
        --days) DAYS="$2"; shift 2 ;;
        --limit) LIMIT="$2"; shift 2 ;;
        *) shift ;;
    esac
done

# Build search queries for multiple sources
ENCODED_QUERY=$(python3 -c "import urllib.parse; print(urllib.parse.quote('$QUERY'))")
ENCODED_LOCATION=$(python3 -c "import urllib.parse; print(urllib.parse.quote('${LOCATION:-}'))")

LOCATION_PART=""
if [[ -n "$LOCATION" ]]; then
    LOCATION_PART="+${ENCODED_LOCATION}"
fi

REMOTE_PART=""
if [[ "$REMOTE" == "true" ]]; then
    REMOTE_PART="+remote"
fi

FRESHNESS="pw"
if [[ "$DAYS" -le 1 ]]; then
    FRESHNESS="pd"
elif [[ "$DAYS" -le 7 ]]; then
    FRESHNESS="pw"
elif [[ "$DAYS" -le 30 ]]; then
    FRESHNESS="pm"
else
    FRESHNESS="py"
fi

# Search via Brave API if available, otherwise output search URLs for manual use
if [[ -n "${BRAVE_API_KEY:-}" ]]; then
    SEARCH_QUERIES=(
        "site:linkedin.com/jobs ${QUERY} ${LOCATION:-} ${REMOTE:+remote}"
        "site:indeed.com ${QUERY} ${LOCATION:-} ${REMOTE:+remote}"
        "site:glassdoor.com/job ${QUERY} ${LOCATION:-} ${REMOTE:+remote}"
        "${QUERY} jobs ${LOCATION:-} ${REMOTE:+remote} hiring"
    )
    
    ALL_RESULTS="[]"
    
    for sq in "${SEARCH_QUERIES[@]}"; do
        ENCODED_SQ=$(python3 -c "import urllib.parse; print(urllib.parse.quote('$sq'))")
        RESPONSE=$(curl -s "https://api.search.brave.com/res/v1/web/search?q=${ENCODED_SQ}&count=10&freshness=${FRESHNESS}" \
            -H "Accept: application/json" \
            -H "X-Subscription-Token: ${BRAVE_API_KEY}" 2>/dev/null || echo '{}')
        
        PARSED=$(echo "$RESPONSE" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    results = data.get('web', {}).get('results', [])
    jobs = []
    for r in results[:5]:
        jobs.append({
            'title': r.get('title', ''),
            'url': r.get('url', ''),
            'description': r.get('description', ''),
            'source': r.get('url', '').split('/')[2] if '/' in r.get('url', '') else 'unknown',
            'date': r.get('page_age', r.get('published', ''))
        })
    print(json.dumps(jobs))
except:
    print('[]')
" 2>/dev/null || echo '[]')
        
        ALL_RESULTS=$(python3 -c "
import json, sys
a = json.loads('$ALL_RESULTS')
b = json.loads(sys.stdin.read())
seen = set(x['url'] for x in a)
for item in b:
    if item['url'] not in seen:
        a.append(item)
        seen.add(item['url'])
print(json.dumps(a))
" <<< "$PARSED" 2>/dev/null || echo "$ALL_RESULTS")
    done
    
    # Trim to limit
    echo "$ALL_RESULTS" | python3 -c "
import json, sys
results = json.load(sys.stdin)[:${LIMIT}]
print(json.dumps(results, indent=2))
"
else
    # No API key — output search URLs for the agent to use with web_search tool
    cat << URLS
{
  "mode": "manual",
  "message": "No BRAVE_API_KEY found. Use these search queries with the web_search tool:",
  "queries": [
    "site:linkedin.com/jobs ${QUERY} ${LOCATION:-} ${REMOTE:+remote}",
    "site:indeed.com ${QUERY} ${LOCATION:-} ${REMOTE:+remote}",
    "site:glassdoor.com/job ${QUERY} ${LOCATION:-} ${REMOTE:+remote}",
    "${QUERY} jobs ${LOCATION:-} ${REMOTE:+remote} hiring 2024 2025 2026"
  ],
  "freshness": "${FRESHNESS}"
}
URLS
fi
```

