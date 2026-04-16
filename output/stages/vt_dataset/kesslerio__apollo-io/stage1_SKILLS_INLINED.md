---
name: apollo-io
description: Apollo.io sales intelligence integration for lead discovery, contact enrichment, and company research. Search 210M+ contacts and 35M+ companies. Use when finding prospects, enriching contact data, or researching companies. Keywords: apollo, sales intelligence, lead gen, prospecting, contact enrichment, email finder, company search.
homepage: https://github.com/artopenclaw/skills/apollo-io
metadata:
  openclaw:
    emoji: 🎯
    requires:
      env:
        - APOLLO_API_KEY
    install: []
---

# Apollo.io Skill

Sales intelligence and lead discovery via Apollo.io's REST API.

## Setup

1. Get your API key from [Apollo Settings → API](https://apollo.io/settings/api)
2. Set environment variable: `export APOLLO_API_KEY=your_key_here`

## Capabilities

### People Search
Find prospects by job title, location, company, and more.

```bash
python <skill>/scripts/search_people.py --title "VP Engineering" --company Stripe
```

### Person Enrichment
Enrich a person's data from email or LinkedIn URL.

```bash
python <skill>/scripts/enrich_person.py --email john@example.com
python <skill>/scripts/enrich_person.py --linkedin https://linkedin.com/in/johndoe
```

### Company Search
Find companies by industry, size, location.

```bash
python <skill>/scripts/search_companies.py --industry "Software" --size "50-200"
```

### Company Enrichment
Enrich company data by domain or name.

```bash
python <skill>/scripts/enrich_company.py --domain stripe.com
```

## Usage

The agent will use these scripts automatically when you ask about:
- Finding contacts at specific companies
- Looking up email addresses or phone numbers
- Researching company details
- Prospecting by job title/industry

## API Reference

- [Apollo API Docs](https://docs.apollo.io/)
- Base URL: `https://api.apollo.io/v1`
- Auth: `X-Api-Key` header

## [Additional Markdown]

### README.md

# Apollo.io Skill for OpenClaw

Sales intelligence and lead discovery via [Apollo.io](https://apollo.io)'s REST API. Search 210M+ contacts and 35M+ companies directly from your OpenClaw workspace.

## Features

- 🔍 **People Search** — Find prospects by job title, company, keywords
- 👤 **Person Enrichment** — Get contact details from email or LinkedIn URL
- 🏢 **Company Search** — Discover companies by industry, size, location
- 📊 **Company Enrichment** — Get company intel from domain or name

## Installation

1. Clone/copy this skill to your OpenClaw `skills/` directory
2. Get your API key from [Apollo Settings → API](https://apollo.io/settings/api)
3. Set the environment variable:
   ```bash
   export APOLLO_API_KEY=your_key_here
   ```

## Usage

### Command Line

```bash
# Search for VP Engineering at Stripe
python scripts/search_people.py --title "VP Engineering" --company Stripe

# Enrich a contact from email
python scripts/enrich_person.py --email john@example.com

# Search for healthcare companies
python scripts/search_companies.py --industry "Healthcare" --size "51-200"

# Enrich company from domain
python scripts/enrich_company.py --domain stripe.com
```

### In OpenClaw

Once installed, just ask naturally:

- "Find me VP Engineering contacts at Stripe"
- "Enrich this email: john@example.com"
- "Look up company info for stripe.com"
- "Search for healthcare companies with 50-200 employees"

## API Reference

- [Apollo API Documentation](https://docs.apollo.io/)
- Base URL: `https://api.apollo.io/v1`
- Auth: `X-Api-Key` header

## Requirements

- Python 3.8+
- `requests` library
- Apollo.io API key (paid plan required for API access)

## License

Apache 2.0 — see [LICENSE](LICENSE)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "apollo-io",
  "displayName": "Apollo.io Sales Intelligence",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838115255,
    "commit": "https://github.com/clawdbot/skills/commit/55a526f2f88a84a5702fd7883fd620d4732594bb"
  },
  "history": []
}
```

### apollo.py

```python
#!/usr/bin/env python3
"""
Apollo.io API client wrapper.
"""

import os
import sys
import requests
from typing import Optional, Dict, Any, List

BASE_URL = "https://api.apollo.io/v1"


class ApolloClient:
    """Simple Apollo.io API client."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("APOLLO_API_KEY")
        if not self.api_key:
            raise ValueError(
                "Apollo API key required. Set APOLLO_API_KEY environment variable."
            )
        self.session = requests.Session()
        self.session.headers.update({
            "X-Api-Key": self.api_key,
            "Content-Type": "application/json",
            "Cache-Control": "no-cache",
        })
    
    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        """Make GET request to Apollo API."""
        url = f"{BASE_URL}/{endpoint}"
        response = self.session.get(url, params=params or {})
        response.raise_for_status()
        return response.json()
    
    def _post(self, endpoint: str, data: Optional[Dict] = None) -> Dict:
        """Make POST request to Apollo API."""
        url = f"{BASE_URL}/{endpoint}"
        response = self.session.post(url, json=data or {})
        response.raise_for_status()
        return response.json()
    
    def search_people(
        self,
        q_keywords: Optional[str] = None,
        person_titles: Optional[List[str]] = None,
        organization_ids: Optional[List[str]] = None,
        organization_names: Optional[List[str]] = None,
        per_page: int = 25,
        page: int = 1,
    ) -> Dict[str, Any]:
        """
        Search for people in Apollo's database.
        
        Args:
            q_keywords: General search keywords
            person_titles: List of job titles to match
            organization_ids: Apollo organization IDs
            organization_names: Company names to match
            per_page: Results per page (max 100)
            page: Page number
        """
        data = {"per_page": per_page, "page": page}
        
        if q_keywords:
            data["q_keywords"] = q_keywords
        if person_titles:
            data["person_titles"] = person_titles
        if organization_ids:
            data["organization_ids"] = organization_ids
        if organization_names:
            data["organization_names"] = organization_names
            
        return self._post("mixed_people/search", data)
    
    def enrich_person(
        self,
        email: Optional[str] = None,
        linkedin_url: Optional[str] = None,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        organization_name: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Enrich person data from email or LinkedIn URL.
        
        Provide either email OR linkedin_url for best results.
        """
        data = {}
        if email:
            data["email"] = email
        if linkedin_url:
            data["linkedin_url"] = linkedin_url
        if first_name:
            data["first_name"] = first_name
        if last_name:
            data["last_name"] = last_name
        if organization_name:
            data["organization_name"] = organization_name
            
        if not data:
            raise ValueError("Must provide email, linkedin_url, or name + company")
            
        return self._post("people/match", data)
    
    def search_companies(
        self,
        q_keywords: Optional[str] = None,
        organization_industry_tag_ids: Optional[List[str]] = None,
        organization_num_employees_range: Optional[str] = None,
        organization_locations: Optional[List[str]] = None,
        per_page: int = 25,
        page: int = 1,
    ) -> Dict[str, Any]:
        """
        Search for companies in Apollo's database.
        
        Args:
            q_keywords: General search keywords
            organization_industry_tag_ids: Industry tag IDs
            organization_num_employees_range: e.g. "1-10", "11-50", "51-200", etc.
            organization_locations: City/country locations
            per_page: Results per page (max 100)
            page: Page number
        """
        data = {"per_page": per_page, "page": page}
        
        if q_keywords:
            data["q_keywords"] = q_keywords
        if organization_industry_tag_ids:
            data["organization_industry_tag_ids"] = organization_industry_tag_ids
        if organization_num_employees_range:
            data["organization_num_employees_range"] = organization_num_employees_range
        if organization_locations:
            data["organization_locations"] = organization_locations
            
        return self._post("mixed_companies/search", data)
    
    def enrich_company(
        self,
        domain: Optional[str] = None,
        name: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Enrich company data from domain or name.
        
        Provide either domain OR name for best results.
        """
        data = {}
        if domain:
            data["domain"] = domain
        if name:
            data["name"] = name
            
        if not data:
            raise ValueError("Must provide domain or name")
            
        return self._post("organizations/enrich", data)


if __name__ == "__main__":
    # Simple test
    client = ApolloClient()
    print("Apollo client initialized successfully")
```

### scripts/enrich_company.py

```python
#!/usr/bin/env python3
"""
Enrich company data from Apollo.io using domain or name.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from apollo import ApolloClient


def format_company(company: dict) -> str:
    """Format enriched company data for display."""
    lines = []
    
    name = company.get("name", "N/A")
    lines.append(f"🏢 {name}")
    
    # Domain/website
    domain = company.get("primary_domain")
    if domain:
        lines.append(f"   Domain: {domain}")
    
    website = company.get("website_url")
    if website:
        lines.append(f"   Website: {website}")
    
    # Industry
    industry = company.get("industry")
    if industry:
        lines.append(f"   Industry: {industry}")
    
    # Size
    size = company.get("estimated_num_employees")
    if size:
        lines.append(f"   Employees: ~{size}")
    
    # Revenue
    revenue = company.get("annual_revenue")
    if revenue:
        lines.append(f"   Annual Revenue: ${revenue:,.0f}")
    
    # Location
    location = company.get("location")
    if location:
        lines.append(f"   Location: {location}")
    
    # Social
    linkedin = company.get("linkedin_url")
    if linkedin:
        lines.append(f"   LinkedIn: {linkedin}")
    
    twitter = company.get("twitter_url")
    if twitter:
        lines.append(f"   Twitter: {twitter}")
    
    facebook = company.get("facebook_url")
    if facebook:
        lines.append(f"   Facebook: {facebook}")
    
    # Tech stack
    tech = company.get("technologies", [])
    if tech:
        tech_str = ", ".join(tech[:10])
        if len(tech) > 10:
            tech_str += f" (+{len(tech) - 10} more)"
        lines.append(f"   Tech Stack: {tech_str}")
    
    # Description
    description = company.get("short_description") or company.get("description")
    if description:
        lines.append(f"\n   About: {description}")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Enrich company data from Apollo.io")
    parser.add_argument("--domain", help="Company domain (e.g., stripe.com)")
    parser.add_argument("--name", help="Company name")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    
    if not args.domain and not args.name:
        parser.error("Must provide --domain or --name")
    
    client = ApolloClient()
    
    try:
        result = client.enrich_company(
            domain=args.domain,
            name=args.name,
        )
        
        if args.json:
            print(json.dumps(result, indent=2))
            return
        
        company = result.get("organization", {})
        
        if not company:
            print("No match found.")
            return
        
        print(format_company(company))
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/enrich_person.py

```python
#!/usr/bin/env python3
"""
Enrich a person's data from Apollo.io using email or LinkedIn URL.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from apollo import ApolloClient


def format_person(person: dict) -> str:
    """Format enriched person data for display."""
    lines = []
    
    # Basic info
    name = person.get("name", "N/A")
    title = person.get("title", "N/A")
    
    lines.append(f"👤 {name}")
    lines.append(f"   Title: {title}")
    
    # Organization
    org = person.get("organization", {})
    if isinstance(org, dict):
        org_name = org.get("name")
        if org_name:
            lines.append(f"   Company: {org_name}")
        org_domain = org.get("primary_domain")
        if org_domain:
            lines.append(f"   Domain: {org_domain}")
    
    # Contact
    email = person.get("email")
    if email:
        lines.append(f"   Email: {email}")
    
    phone = person.get("phone")
    if phone:
        lines.append(f"   Phone: {phone}")
    
    mobile = person.get("mobile_phone")
    if mobile:
        lines.append(f"   Mobile: {mobile}")
    
    linkedin = person.get("linkedin_url")
    if linkedin:
        lines.append(f"   LinkedIn: {linkedin}")
    
    twitter = person.get("twitter_url")
    if twitter:
        lines.append(f"   Twitter: {twitter}")
    
    # Location
    location = person.get("location")
    if location:
        lines.append(f"   Location: {location}")
    
    # Seniority/department
    seniority = person.get("seniority")
    if seniority:
        lines.append(f"   Seniority: {seniority}")
    
    department = person.get("department")
    if department:
        lines.append(f"   Department: {department}")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Enrich person data from Apollo.io")
    parser.add_argument("--email", help="Email address")
    parser.add_argument("--linkedin", help="LinkedIn profile URL")
    parser.add_argument("--first-name", help="First name (with last-name + org)")
    parser.add_argument("--last-name", help="Last name")
    parser.add_argument("--organization", help="Organization name")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    
    if not any([args.email, args.linkedin, (args.first_name and args.last_name)]):
        parser.error("Must provide --email, --linkedin, or --first-name + --last-name")
    
    client = ApolloClient()
    
    try:
        result = client.enrich_person(
            email=args.email,
            linkedin_url=args.linkedin,
            first_name=args.first_name,
            last_name=args.last_name,
            organization_name=args.organization,
        )
        
        if args.json:
            print(json.dumps(result, indent=2))
            return
        
        person = result.get("person", {})
        
        if not person:
            print("No match found.")
            return
        
        print(format_person(person))
        
        # Show confidence/credits info if available
        if "confidence_score" in result:
            print(f"\n   Confidence: {result['confidence_score']}")
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/search_companies.py

```python
#!/usr/bin/env python3
"""
Search for companies in Apollo.io.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from apollo import ApolloClient


def format_company(company: dict) -> str:
    """Format a company record for display."""
    lines = []
    
    name = company.get("name", "N/A")
    lines.append(f"🏢 {name}")
    
    # Domain/website
    domain = company.get("primary_domain")
    if domain:
        lines.append(f"   Domain: {domain}")
    
    website = company.get("website_url")
    if website:
        lines.append(f"   Website: {website}")
    
    # Industry
    industry = company.get("industry")
    if industry:
        lines.append(f"   Industry: {industry}")
    
    # Size
    size = company.get("estimated_num_employees")
    if size:
        lines.append(f"   Employees: ~{size}")
    
    # Location
    location = company.get("location")
    if location:
        lines.append(f"   Location: {location}")
    
    # LinkedIn
    linkedin = company.get("linkedin_url")
    if linkedin:
        lines.append(f"   LinkedIn: {linkedin}")
    
    # Description (truncated)
    description = company.get("short_description") or company.get("description")
    if description:
        desc = description[:150] + "..." if len(description) > 150 else description
        lines.append(f"   About: {desc}")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Search for companies on Apollo.io")
    parser.add_argument("--keywords", help="Company name or keywords")
    parser.add_argument("--industry", help="Industry name")
    parser.add_argument("--size", help="Employee range (e.g., '1-10', '11-50', '51-200', '201-500', '501-1000', '1001-5000', '5001-10000', '10001+')")
    parser.add_argument("--location", help="Location (city/country)")
    parser.add_argument("--per-page", type=int, default=10, help="Results per page")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    
    client = ApolloClient()
    
    locations = [args.location] if args.location else None
    
    try:
        result = client.search_companies(
            q_keywords=args.keywords,
            organization_num_employees_range=args.size,
            organization_locations=locations,
            per_page=args.per_page,
        )
        
        if args.json:
            print(json.dumps(result, indent=2))
            return
        
        companies = result.get("organizations", [])
        pagination = result.get("pagination", {})
        
        if not companies:
            print("No results found.")
            return
        
        print(f"Found {len(companies)} companies (page {pagination.get('page', 1)} of {pagination.get('total_pages', 1)}):\n")
        
        for company in companies:
            print(format_company(company))
            print()
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/search_people.py

```python
#!/usr/bin/env python3
"""
Search for people/prospects in Apollo.io.
"""

import argparse
import json
import sys
from pathlib import Path

# Add parent dir to path for apollo import
sys.path.insert(0, str(Path(__file__).parent.parent))

from apollo import ApolloClient


def format_person(person: dict) -> str:
    """Format a person record for display."""
    lines = []
    name = person.get("name", "N/A")
    title = person.get("title", "N/A")
    
    org = person.get("organization", {})
    org_name = org.get("name", "N/A") if isinstance(org, dict) else "N/A"
    
    lines.append(f"• {name} — {title} @ {org_name}")
    
    # Contact info
    email = person.get("email")
    if email:
        lines.append(f"  Email: {email}")
    
    phone = person.get("phone")
    if phone:
        lines.append(f"  Phone: {phone}")
    
    linkedin = person.get("linkedin_url")
    if linkedin:
        lines.append(f"  LinkedIn: {linkedin}")
    
    # Location
    location = person.get("location")
    if location:
        lines.append(f"  Location: {location}")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Search for people on Apollo.io")
    parser.add_argument("--title", help="Job title to search for")
    parser.add_argument("--company", help="Company name")
    parser.add_argument("--keywords", help="General search keywords")
    parser.add_argument("--per-page", type=int, default=10, help="Results per page (max 100)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    
    client = ApolloClient()
    
    person_titles = [args.title] if args.title else None
    organization_names = [args.company] if args.company else None
    
    try:
        result = client.search_people(
            q_keywords=args.keywords,
            person_titles=person_titles,
            organization_names=organization_names,
            per_page=args.per_page,
        )
        
        if args.json:
            print(json.dumps(result, indent=2))
            return
        
        people = result.get("people", [])
        pagination = result.get("pagination", {})
        
        if not people:
            print("No results found.")
            return
        
        print(f"Found {len(people)} people (page {pagination.get('page', 1)} of {pagination.get('total_pages', 1)}):\n")
        
        for person in people:
            print(format_person(person))
            print()
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

