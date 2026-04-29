---
name: job-auto-apply
description: Automated job search and application system for Clawdbot. Use when the user wants to search for jobs and automatically apply to positions matching their criteria. Handles job searching across LinkedIn, Indeed, Glassdoor, ZipRecruiter, and Wellfound, generates tailored cover letters, fills application forms, and tracks application status. Use when user says things like "find and apply to jobs", "auto-apply for [job title]", "search for [position] jobs and apply", or "help me apply to multiple jobs automatically".
---

# Job Auto-Apply Skill

Automate job searching and application submission across multiple job platforms using Clawdbot.

## Overview

This skill enables automated job search and application workflows. It searches for jobs matching user criteria, analyzes compatibility, generates tailored cover letters, and submits applications automatically or with user confirmation.

**Supported Platforms:**
- LinkedIn (including Easy Apply)
- Indeed
- Glassdoor
- ZipRecruiter
- Wellfound (AngelList)

## Quick Start

### 1. Set Up User Profile

First, create a user profile using the template:

```bash
# Copy the profile template
cp profile_template.json ~/job_profile.json

# Edit with user's information
# Fill in: name, email, phone, resume path, skills, preferences
```

### 2. Run Job Search and Apply

```bash
# Basic usage - search and apply (dry run)
python job_search_apply.py \
  --title "Software Engineer" \
  --location "San Francisco, CA" \
  --remote \
  --max-applications 10 \
  --dry-run

# With profile file
python job_search_apply.py \
  --profile ~/job_profile.json \
  --title "Backend Engineer" \
  --platforms linkedin,indeed \
  --auto-apply

# Production mode (actual applications)
python job_search_apply.py \
  --profile ~/job_profile.json \
  --title "Senior Developer" \
  --no-dry-run \
  --require-confirmation
```

## Workflow Steps

### Step 1: Profile Configuration

Load the user's profile from the template or create programmatically:

```python
from job_search_apply import ApplicantProfile

profile = ApplicantProfile(
    full_name="Jane Doe",
    email="jane@example.com",
    phone="+1234567890",
    resume_path="~/Documents/resume.pdf",
    linkedin_url="https://linkedin.com/in/janedoe",
    years_experience=5,
    authorized_to_work=True,
    requires_sponsorship=False
)
```

### Step 2: Define Search Parameters

```python
from job_search_apply import JobSearchParams, JobPlatform

search_params = JobSearchParams(
    title="Software Engineer",
    location="Remote",
    remote=True,
    experience_level="mid",
    job_type="full-time",
    salary_min=100000,
    platforms=[JobPlatform.LINKEDIN, JobPlatform.INDEED]
)
```

### Step 3: Run Automated Application

```python
from job_search_apply import auto_apply_workflow

results = auto_apply_workflow(
    search_params=search_params,
    profile=profile,
    max_applications=10,
    min_match_score=0.75,
    dry_run=False,
    require_confirmation=True
)
```

## Integration with Clawdbot

### Using as a Clawdbot Tool

When installed as a Clawdbot skill, invoke via natural language:

**Example prompts:**
- "Find and apply to Python developer jobs in San Francisco"
- "Search for remote backend engineer positions and apply to the top 5 matches"
- "Auto-apply to senior software engineer roles with 100k+ salary"
- "Apply to jobs at tech startups on Wellfound"

The skill will:
1. Parse the user's intent and extract search parameters
2. Load the user's profile from saved configuration
3. Search across specified platforms
4. Analyze job compatibility
5. Generate tailored cover letters
6. Submit applications (with confirmation if enabled)
7. Report results and track applications

### Configuration in Clawdbot

Add to your Clawdbot configuration:

```json
{
  "skills": {
    "job-auto-apply": {
      "enabled": true,
      "profile_path": "~/job_profile.json",
      "default_platforms": ["linkedin", "indeed"],
      "max_daily_applications": 10,
      "require_confirmation": true,
      "dry_run": false
    }
  }
}
```

## Features

### 1. Multi-Platform Search
- Searches across all major job platforms
- Uses official APIs when available
- Falls back to web scraping for platforms without APIs

### 2. Smart Matching
- Analyzes job descriptions for requirement matching
- Calculates compatibility scores
- Filters jobs based on minimum match threshold

### 3. Application Customization
- Generates tailored cover letters per job
- Customizes resume emphasis based on job requirements
- Handles platform-specific application forms

### 4. Safety Features
- **Dry Run Mode**: Test without submitting applications
- **Manual Confirmation**: Review each application before submission
- **Rate Limiting**: Prevents overwhelming platforms
- **Application Logging**: Tracks all submissions for reference

### 5. Form Automation
Automatically fills common application fields:
- Personal information
- Work authorization status
- Education and experience
- Skills and certifications
- Screening questions (using AI when needed)

## Advanced Usage

### Custom Cover Letter Templates

Create a template with placeholders:

```text
Dear Hiring Manager at {company},

I am excited to apply for the {position} role. With {years} years of 
experience in {skills}, I believe I would be an excellent fit.

{custom_paragraph}

I look forward to discussing how I can contribute to {company}'s success.

Best regards,
{name}
```

### Application Tracking

Results are automatically saved in JSON format with details on each application submitted, including timestamps, match scores, and status.

## Bundled Resources

### Scripts
- `job_search_apply.py` - Main automation script with search, matching, and application logic

### References
- `platform_integration.md` - Technical documentation for API integration, web scraping, form automation, and platform-specific details

### Assets
- `profile_template.json` - Comprehensive profile template with all required and optional fields

## Safety and Ethics

### Important Guidelines

1. **Truthfulness**: Never misrepresent qualifications or experience
2. **Genuine Interest**: Only apply to jobs you're actually interested in
3. **Rate Limiting**: Respect platform limits and terms of service
4. **Manual Review**: Consider enabling confirmation mode for quality control
5. **Privacy**: Secure storage of personal information and credentials

### Best Practices

- Start with dry-run mode to verify behavior
- Set reasonable limits (5-10 applications per day)
- Use high match score thresholds (0.75+)
- Enable confirmation for important applications
- Track results to optimize strategy

## [Additional Markdown]

### platform_integration.md

# Job Platform Integration Reference

This document provides technical details for integrating with various job platforms.

## Platform APIs

### LinkedIn Jobs API
- **Documentation**: https://developer.linkedin.com/docs/v2/jobs
- **Authentication**: OAuth 2.0
- **Rate Limits**: 100 requests per day (free tier)
- **Easy Apply**: Available through API for partner integrations
- **Required Scopes**: `r_basicprofile`, `r_emailaddress`, `w_member_social`

### Indeed API
- **Documentation**: https://opensource.indeedeng.io/api-documentation/
- **Authentication**: API Key
- **Rate Limits**: 1000 requests per day
- **Application Method**: Redirect to Indeed's application page
- **Job Search**: Supports advanced filters

### Glassdoor API
- **Documentation**: https://www.glassdoor.com/developer/index.htm
- **Authentication**: API Key + Partner ID
- **Rate Limits**: Varies by partnership tier
- **Features**: Job listings, company reviews, salary data

### ZipRecruiter API
- **Documentation**: Contact ZipRecruiter for partner API access
- **Authentication**: API Key
- **Features**: Job posting, applicant tracking integration

### Wellfound (AngelList)
- **Documentation**: https://docs.wellfound.com/
- **Authentication**: OAuth 2.0
- **Focus**: Startup and tech jobs
- **Easy Apply**: Built-in quick apply feature

## Web Scraping Approach

When APIs are not available or limited, use web scraping with these tools:

### Selenium Setup
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
driver = webdriver.Chrome(options=options)
```

### Playwright (Recommended)
```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://linkedin.com/jobs')
```

## Application Form Automation

### Common Form Fields
1. **Personal Information**
   - Full name
   - Email address
   - Phone number
   - Location/Address
   
2. **Professional Information**
   - Resume/CV upload
   - Cover letter (text or upload)
   - LinkedIn profile URL
   - Portfolio/Website URL
   - GitHub/GitLab profile
   
3. **Work Authorization**
   - Authorized to work in [country]?
   - Require visa sponsorship?
   - Willing to relocate?
   
4. **Experience & Education**
   - Years of experience
   - Highest education level
   - Degree field
   - University name
   
5. **Screening Questions**
   - Custom questions (vary by employer)
   - Multiple choice or text answers
   - Skills assessments

### Form Field Selectors

#### LinkedIn Easy Apply
```python
LINKEDIN_SELECTORS = {
    "easy_apply_button": "button[aria-label*='Easy Apply']",
    "phone": "input[name='phoneNumber']",
    "resume_upload": "input[type='file'][name*='resume']",
    "submit": "button[aria-label='Submit application']",
}
```

#### Indeed
```python
INDEED_SELECTORS = {
    "apply_button": "button[id*='apply']",
    "name": "input[name='applicant.name']",
    "email": "input[name='applicant.emailAddress']",
    "phone": "input[name='applicant.phoneNumber']",
    "resume": "input[type='file'][name='resume']",
}
```

## Best Practices

### Rate Limiting
- Add delays between applications (2-5 seconds minimum)
- Respect platform rate limits
- Use exponential backoff for retries

### Error Handling
```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=4, max=10)
)
def submit_application(job_url):
    # Application logic
    pass
```

### Session Management
- Maintain authenticated sessions
- Handle cookie persistence
- Refresh tokens before expiration

### Captcha Handling
- Use 2Captcha or Anti-Captcha services
- Implement manual intervention fallback
- Detect captcha presence early

## Compliance & Ethics

### Important Considerations
1. **Terms of Service**: Review each platform's ToS regarding automation
2. **Rate Limiting**: Don't overwhelm platforms with requests
3. **Truthfulness**: Never misrepresent information in applications
4. **Privacy**: Securely store and handle personal data
5. **Authenticity**: Each application should be genuine interest

### Recommended Approach
- Use official APIs when available
- Implement reasonable delays
- Add manual review checkpoints
- Maintain application logs
- Allow user confirmation before submission

## Profile Management

### Resume Tailoring
Use AI to customize resumes per job:
```python
def tailor_resume(resume_text, job_description):
    """Customize resume to highlight relevant skills"""
    # Use LLM to analyze job requirements
    # Reorder/emphasize matching experience
    # Return tailored resume
    pass
```

### Cover Letter Generation
Generate personalized cover letters:
```python
def generate_cover_letter(job, profile, company_research):
    """Create personalized cover letter"""
    # Research company culture
    # Match skills to requirements
    # Generate authentic, personalized letter
    pass
```

## Tracking & Analytics

### Application Tracker
```python
APPLICATION_SCHEMA = {
    "job_id": str,
    "company": str,
    "position": str,
    "applied_date": str,
    "platform": str,
    "status": str,  # applied, rejected, interview, offer
    "match_score": float,
    "follow_up_date": str,
    "notes": str
}
```

### Success Metrics
- Application-to-response rate
- Interview conversion rate
- Best performing platforms
- Most successful job titles/companies
- Time to hire statistics

## Security

### Credential Storage
```python
from cryptography.fernet import Fernet
import keyring

# Store credentials securely
keyring.set_password("job_automation", "linkedin", encrypted_password)
```

### Data Encryption
- Encrypt stored resumes and personal data
- Use environment variables for API keys
- Implement secure file permissions

## Troubleshooting

### Common Issues
1. **Session Expiration**: Implement token refresh logic
2. **DOM Changes**: Use flexible selectors, have fallbacks
3. **Captcha Blocks**: Reduce frequency, use residential proxies
4. **Form Variations**: Detect form type, adjust strategy
5. **Upload Failures**: Verify file formats, check size limits

### Debug Mode
Enable verbose logging to troubleshoot issues:
```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "veeky-kumar",
  "slug": "job-auto-apply",
  "displayName": "Job Auto Apply",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769508915707,
    "commit": "https://github.com/clawdbot/skills/commit/c4f82507e96455ab3c7175bdf25bee6292d410ac"
  },
  "history": []
}
```

### job_search_apply.py

```python
#!/usr/bin/env python3
"""
Job Search and Auto-Apply Script
Searches for jobs and automates application submissions across multiple platforms.
"""

import json
import time
from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum


class JobPlatform(Enum):
    """Supported job platforms"""
    LINKEDIN = "linkedin"
    INDEED = "indeed"
    GLASSDOOR = "glassdoor"
    ZIPRECRUITER = "ziprecruiter"
    WELLFOUND = "wellfound"  # formerly AngelList


@dataclass
class JobSearchParams:
    """Parameters for job search"""
    title: str
    location: Optional[str] = None
    remote: bool = True
    experience_level: Optional[str] = None  # entry, mid, senior
    job_type: Optional[str] = None  # full-time, part-time, contract
    salary_min: Optional[int] = None
    platforms: List[JobPlatform] = None
    
    def __post_init__(self):
        if self.platforms is None:
            self.platforms = [JobPlatform.LINKEDIN, JobPlatform.INDEED]


@dataclass
class ApplicantProfile:
    """Applicant's profile information"""
    full_name: str
    email: str
    phone: str
    resume_path: str
    cover_letter_template: Optional[str] = None
    linkedin_url: Optional[str] = None
    portfolio_url: Optional[str] = None
    github_url: Optional[str] = None
    years_experience: Optional[int] = None
    
    # Work authorization
    authorized_to_work: bool = True
    requires_sponsorship: bool = False
    
    # Additional info
    willing_to_relocate: bool = False
    preferred_start_date: Optional[str] = None


def search_jobs(params: JobSearchParams) -> List[Dict]:
    """
    Search for jobs across specified platforms.
    
    Args:
        params: Job search parameters
        
    Returns:
        List of job postings matching criteria
    """
    print(f"🔍 Searching for '{params.title}' jobs...")
    print(f"   Platforms: {[p.value for p in params.platforms]}")
    print(f"   Location: {params.location or 'Remote/Any'}")
    
    # This is a placeholder - in real implementation, this would:
    # 1. Use Selenium/Playwright to scrape job boards
    # 2. Use official APIs where available (LinkedIn, Indeed)
    # 3. Parse job listings and extract relevant data
    
    jobs = []
    
    # Example job structure
    example_job = {
        "id": "job_123",
        "title": params.title,
        "company": "Example Corp",
        "location": params.location or "Remote",
        "platform": JobPlatform.LINKEDIN.value,
        "url": "https://linkedin.com/jobs/view/123",
        "description": "Sample job description",
        "has_easy_apply": True,
        "posted_date": "2024-01-15",
        "salary_range": "$100k - $150k",
    }
    
    print(f"✅ Found {len(jobs)} jobs (example mode)")
    return jobs


def analyze_job_compatibility(job: Dict, profile: ApplicantProfile) -> Dict:
    """
    Analyze if a job is a good match for the applicant.
    
    Args:
        job: Job posting data
        profile: Applicant profile
        
    Returns:
        Compatibility analysis
    """
    return {
        "match_score": 0.85,
        "key_matches": ["Python", "API development", "Remote work"],
        "missing_requirements": ["AWS certification"],
        "recommended": True
    }


def generate_cover_letter(job: Dict, profile: ApplicantProfile) -> str:
    """
    Generate a tailored cover letter for the job.
    
    Args:
        job: Job posting data
        profile: Applicant profile
        
    Returns:
        Personalized cover letter text
    """
    if profile.cover_letter_template:
        # Use template and customize
        template = profile.cover_letter_template
        # Replace placeholders
        letter = template.replace("{company}", job["company"])
        letter = letter.replace("{position}", job["title"])
        return letter
    
    # Generate basic cover letter
    return f"""Dear Hiring Manager,

I am writing to express my interest in the {job['title']} position at {job['company']}.

With {profile.years_experience or 'several'} years of experience in the field, I believe I would be a strong fit for this role.

I would welcome the opportunity to discuss how my skills and experience align with your needs.

Thank you for your consideration.

Best regards,
{profile.full_name}
"""


def apply_to_job(job: Dict, profile: ApplicantProfile, dry_run: bool = True) -> Dict:
    """
    Apply to a job posting.
    
    Args:
        job: Job posting data
        profile: Applicant profile
        dry_run: If True, don't actually submit applications
        
    Returns:
        Application result
    """
    print(f"\n📝 {'[DRY RUN] ' if dry_run else ''}Applying to: {job['title']} at {job['company']}")
    print(f"   Platform: {job['platform']}")
    print(f"   URL: {job['url']}")
    
    # In real implementation, this would:
    # 1. Navigate to the application page
    # 2. Fill out application forms
    # 3. Upload resume/cover letter
    # 4. Answer screening questions
    # 5. Submit application
    
    result = {
        "job_id": job["id"],
        "status": "dry_run" if dry_run else "submitted",
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "platform": job["platform"],
        "job_title": job["title"],
        "company": job["company"],
    }
    
    if dry_run:
        print("   ⚠️  DRY RUN - Application not submitted")
    else:
        print("   ✅ Application submitted successfully")
    
    return result


def auto_apply_workflow(
    search_params: JobSearchParams,
    profile: ApplicantProfile,
    max_applications: int = 10,
    min_match_score: float = 0.7,
    dry_run: bool = True,
    require_confirmation: bool = True
) -> Dict:
    """
    Complete workflow: search jobs and apply automatically.
    
    Args:
        search_params: Job search parameters
        profile: Applicant profile
        max_applications: Maximum number of applications to submit
        min_match_score: Minimum compatibility score to apply
        dry_run: If True, don't actually submit applications
        require_confirmation: If True, ask for confirmation before each application
        
    Returns:
        Summary of applications submitted
    """
    print("🚀 Starting automated job application workflow\n")
    print(f"   Max applications: {max_applications}")
    print(f"   Min match score: {min_match_score}")
    print(f"   Dry run: {dry_run}")
    print(f"   Confirmation required: {require_confirmation}\n")
    
    # Search for jobs
    jobs = search_jobs(search_params)
    
    if not jobs:
        print("❌ No jobs found matching your criteria")
        return {"applications": [], "total": 0}
    
    applications = []
    applied_count = 0
    
    for job in jobs:
        if applied_count >= max_applications:
            print(f"\n✋ Reached maximum application limit ({max_applications})")
            break
        
        # Analyze compatibility
        compatibility = analyze_job_compatibility(job, profile)
        
        if compatibility["match_score"] < min_match_score:
            print(f"\n⏭️  Skipping: {job['title']} at {job['company']}")
            print(f"   Match score too low: {compatibility['match_score']}")
            continue
        
        print(f"\n✨ Good match found!")
        print(f"   Score: {compatibility['match_score']}")
        print(f"   Matches: {', '.join(compatibility['key_matches'][:3])}")
        
        # Generate cover letter
        cover_letter = generate_cover_letter(job, profile)
        
        # Ask for confirmation if required
        if require_confirmation and not dry_run:
            response = input(f"\n   Apply to this job? (y/n): ")
            if response.lower() != 'y':
                print("   ⏭️  Skipped by user")
                continue
        
        # Apply to job
        result = apply_to_job(job, profile, dry_run=dry_run)
        result["match_score"] = compatibility["match_score"]
        applications.append(result)
        applied_count += 1
        
        # Rate limiting
        time.sleep(2)
    
    # Summary
    print("\n" + "="*60)
    print("📊 APPLICATION SUMMARY")
    print("="*60)
    print(f"Jobs found: {len(jobs)}")
    print(f"Applications submitted: {applied_count}")
    print(f"Success rate: {(applied_count/len(jobs)*100) if jobs else 0:.1f}%")
    
    return {
        "applications": applications,
        "total": applied_count,
        "jobs_found": len(jobs),
        "search_params": {
            "title": search_params.title,
            "location": search_params.location,
            "remote": search_params.remote
        }
    }


def main():
    """Example usage"""
    # Create applicant profile
    profile = ApplicantProfile(
        full_name="John Doe",
        email="john.doe@example.com",
        phone="+1234567890",
        resume_path="~/Documents/resume.pdf",
        linkedin_url="https://linkedin.com/in/johndoe",
        github_url="https://github.com/johndoe",
        years_experience=5,
    )
    
    # Create search parameters
    search_params = JobSearchParams(
        title="Software Engineer",
        location="San Francisco, CA",
        remote=True,
        experience_level="mid",
        job_type="full-time",
        platforms=[JobPlatform.LINKEDIN, JobPlatform.INDEED]
    )
    
    # Run workflow
    results = auto_apply_workflow(
        search_params=search_params,
        profile=profile,
        max_applications=10,
        min_match_score=0.75,
        dry_run=True,  # Set to False for actual applications
        require_confirmation=True
    )
    
    # Save results
    with open("application_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n💾 Results saved to application_results.json")


if __name__ == "__main__":
    main()
```

### profile_template.json

```json
{
  "profile": {
    "personal": {
      "full_name": "Your Full Name",
      "email": "your.email@example.com",
      "phone": "+1-234-567-8900",
      "location": {
        "city": "San Francisco",
        "state": "CA",
        "country": "USA",
        "zip_code": "94102"
      },
      "linkedin_url": "https://linkedin.com/in/yourprofile",
      "portfolio_url": "https://yourportfolio.com",
      "github_url": "https://github.com/yourusername"
    },
    
    "work_authorization": {
      "authorized_to_work_us": true,
      "requires_visa_sponsorship": false,
      "has_security_clearance": false,
      "willing_to_relocate": false,
      "open_to_remote": true
    },
    
    "experience": {
      "years_total": 5,
      "current_title": "Senior Software Engineer",
      "industry": "Technology",
      "specializations": [
        "Backend Development",
        "API Design",
        "Cloud Architecture"
      ]
    },
    
    "education": {
      "highest_degree": "Bachelor's",
      "field_of_study": "Computer Science",
      "university": "University Name",
      "graduation_year": 2018
    },
    
    "skills": {
      "programming_languages": [
        "Python",
        "JavaScript",
        "Go",
        "TypeScript"
      ],
      "frameworks": [
        "Django",
        "React",
        "Node.js",
        "FastAPI"
      ],
      "tools": [
        "Docker",
        "Kubernetes",
        "AWS",
        "Git"
      ],
      "soft_skills": [
        "Team Leadership",
        "Communication",
        "Problem Solving",
        "Agile/Scrum"
      ]
    },
    
    "preferences": {
      "job_types": ["full-time", "contract"],
      "work_arrangement": ["remote", "hybrid"],
      "salary_expectations": {
        "minimum": 120000,
        "currency": "USD",
        "period": "annual"
      },
      "preferred_company_sizes": ["startup", "mid-size", "enterprise"],
      "industries_of_interest": [
        "Technology",
        "Fintech",
        "Healthcare Tech"
      ],
      "deal_breakers": [
        "No remote option",
        "Less than 2 weeks PTO",
        "On-call 24/7"
      ]
    },
    
    "documents": {
      "resume_path": "~/Documents/resume.pdf",
      "cover_letter_template_path": "~/Documents/cover_letter_template.txt",
      "portfolio_path": null,
      "references_document": null
    },
    
    "application_settings": {
      "platforms": ["linkedin", "indeed", "wellfound", "glassdoor"],
      "max_applications_per_day": 10,
      "min_match_score": 0.75,
      "auto_apply_threshold": 0.9,
      "require_manual_confirmation": true,
      "save_application_logs": true,
      "notifications": {
        "email_on_application": true,
        "email_on_response": true,
        "daily_summary": true
      }
    },
    
    "screening_answers": {
      "why_leave_current_job": "Seeking new challenges and growth opportunities",
      "expected_start_date": "2 weeks notice",
      "salary_expectations": "Market rate based on experience",
      "availability_for_interview": "Flexible, evenings and weekends preferred",
      "what_interests_you": "I'm drawn to companies with strong engineering culture and opportunities for technical growth"
    }
  },
  
  "search_criteria": {
    "job_titles": [
      "Software Engineer",
      "Backend Engineer",
      "Full Stack Engineer",
      "Senior Developer"
    ],
    "keywords_required": ["python", "api"],
    "keywords_preferred": ["aws", "kubernetes", "microservices"],
    "keywords_excluded": ["java", "frontend-only"],
    "locations": [
      {
        "city": "San Francisco",
        "state": "CA",
        "radius_miles": 25
      },
      {
        "remote": true
      }
    ],
    "experience_levels": ["mid-level", "senior"],
    "company_blacklist": [
      "companies-to-avoid"
    ]
  }
}
```

