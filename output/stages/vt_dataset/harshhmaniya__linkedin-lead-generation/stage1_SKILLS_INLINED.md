---
name: linkedin-lead-gen
description: Search for, research, and verify non-tech founders on LinkedIn to identify high-value prospects for technology services (Web Dev, ERP, CRM, App Dev, SEO, AI). Generates professional PDF reports. Use when asked to find potential clients or leads.
---

# LinkedIn Lead Generation & Research

This skill provides a structured workflow for identifying and verifying high-quality business leads.

## Workflow

1.  **Target Selection**: Define industries that need digital transformation but aren't tech-native (e.g., Textile, Manufacturing, Real Estate, Healthcare, Energy, D2C Brands).
2.  **LinkedIn Search**:
    -   Use `browser` tool to search LinkedIn: `https://www.linkedin.com/search/results/people/?keywords=founder+CEO+[Industry]+[Location]`
    -   Filter for 2nd-degree connections for easier outreach.
3.  **Strict Filtering**:
    -   EXCLUDE any founder already in the IT, Software, or Digital Marketing space.
    -   EXCLUDE founders whose profiles indicate they already have a strong internal tech team.
4.  **Deep Research**:
    -   Visit each candidate's LinkedIn profile.
    -   Find their company website URL.
    -   Visit the company website using `web_fetch` or `browser`.
5.  **Gap Analysis**:
    -   Analyze the website for: Speed, Mobile Responsiveness, SEO, E-commerce capabilities, and overall modern aesthetic.
    -   Identify specific needs (e.g., "No mobile app", "Outdated UI", "No CRM/ERP integration").
6.  **Reporting**:
    -   Compile a list of 10 qualified prospects.
    -   Include: Name, LinkedIn URL, Company, Website Status, Specific Needs, and a "Pitch Idea".
    -   Generate a professional HTML-based PDF report.

## Tools to Use

-   **browser**: For LinkedIn search and profile viewing.
-   **web_fetch**: For quick website analysis.
-   **write**: To create the HTML template for the PDF.

## PDF Template (HTML Structure)

Use the following CSS principles for a premium feel:
-   LinkedIn Blue (`#0077b5`) for headers.
-   Clean, modern typography (sans-serif).
-   Priority badges (High/Medium/Low).
-   Structured grids for easy scanning.

## Outreach Principles

-   **Personalized**: Reference something specific from their profile or website.
-   **Problem-First**: Focus on the gap identified (e.g., "Your brand is growing on social, but your website is broken").
-   **Local Advantage**: If in the same city (Surat), emphasize face-to-face consultation.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "harshhmaniya",
  "slug": "linkedin-lead-generation",
  "displayName": "Linkedin Lead Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770274861360,
    "commit": "https://github.com/clawdbot/skills/commit/83394e912818dd4b4447d73c8788171f9cd6858c"
  },
  "history": []
}
```

### scripts/generate_report.py

```python
import json
import sys
import os

def generate_html(prospects_json):
    prospects = json.loads(prospects_json)
    
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Qualified LinkedIn Prospects</title>
        <style>
            :root { --primary: #0077b5; --bg: #f3f6f8; --text: #333; }
            body { font-family: 'Segoe UI', sans-serif; background: var(--bg); padding: 40px; color: var(--text); }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 40px; border-radius: 12px; box-shadow: 0 4px 20px rgba(0,0,0,0.1); }
            h1 { color: var(--primary); border-bottom: 2px solid var(--primary); padding-bottom: 10px; text-align: center; }
            .prospect { margin-bottom: 30px; border: 1px solid #eee; padding: 20px; border-radius: 8px; }
            .name { font-size: 1.4em; color: var(--primary); font-weight: bold; }
            .company { font-weight: 600; color: #555; margin-bottom: 10px; }
            .meta { font-size: 0.9em; color: #777; margin-bottom: 15px; }
            .analysis { background: #f9f9f9; padding: 15px; border-radius: 6px; border-left: 4px solid var(--primary); }
            .analysis h4 { margin: 0 0 10px 0; color: var(--primary); }
            .pitch { background: #fff3cd; padding: 10px; border-radius: 4px; margin-top: 15px; font-size: 0.9em; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Qualified Business Prospects</h1>
    """
    
    for p in prospects:
        html += f"""
        <div class="prospect">
            <div class="name">{p['name']}</div>
            <div class="company">{p['position']}</div>
            <div class="meta">
                Location: {p.get('location', 'N/A')} | 
                <a href="{p['linkedin_url']}">LinkedIn Profile</a>
            </div>
            <div class="analysis">
                <h4>Gap Analysis:</h4>
                <ul>
        """
        for need in p.get('needs', []):
            html += f"<li>{need}</li>"
            
        html += f"""
                </ul>
            </div>
            <div class="pitch">
                <strong>Pitch Idea:</strong> {p.get('pitch', 'N/A')}
            </div>
        </div>
        """
        
    html += """
        </div>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    if len(sys.argv) > 1:
        data = sys.stdin.read()
        print(generate_html(data))
```

