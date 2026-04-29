---
name: prospector
description: |
  This skill should be used when the user wants to find leads, prospects, or contacts matching their ICP (Ideal Customer Profile). It searches for companies via Exa and enriches contacts via Apollo, outputting to CSV and optionally syncing to Attio CRM.

  MANDATORY TRIGGERS: "find leads", "prospecting", "ICP search", "find contacts", "lead generation", "/prospector"
version: 1.0.0
---

# Prospector

Find leads matching your ICP via Exa company search + Apollo contact enrichment.

## Prerequisites

Run `/prospector:setup` first to configure your API keys:
- **Exa** (required): https://exa.ai - company discovery
- **Apollo** (required): https://apollo.io - contact enrichment
- **Attio** (optional): https://attio.com - CRM sync

You can also set keys via environment variables:
- `PROSPECTOR_EXA_API_KEY`
- `PROSPECTOR_APOLLO_API_KEY`
- `PROSPECTOR_ATTIO_API_KEY` (optional)

## Usage

### Setup (one-time)

```
/prospector:setup
```

Collects and validates API keys, stores securely in `~/.config/prospector/config.json`.

### Find Leads

```
/prospector
```

Asks ICP questions, searches Exa, enriches via Apollo, outputs CSV to Desktop.

## Main Command: /prospector

When the user invokes `/prospector`, follow this workflow:

### Step 1: Check Config or Env Vars

First, verify env vars or config exist:

```bash
python3 -c "
import json
import os
from pathlib import Path
config_path = Path.home() / '.config' / 'prospector' / 'config.json'
env_exa = bool(os.getenv('PROSPECTOR_EXA_API_KEY'))
env_apollo = bool(os.getenv('PROSPECTOR_APOLLO_API_KEY'))
env_attio = bool(os.getenv('PROSPECTOR_ATTIO_API_KEY'))
if not config_path.exists():
    print('NOT_FOUND')
else:
    with open(config_path) as f:
        config = json.load(f)
    print('FOUND')
    print(f'exa: {bool(config.get(\"exa_api_key\"))}')
    print(f'apollo: {bool(config.get(\"apollo_api_key\"))}')
    print(f'attio: {bool(config.get(\"attio_api_key\"))}')
print(f'env_exa: {env_exa}')
print(f'env_apollo: {env_apollo}')
print(f'env_attio: {env_attio}')
"
```

If NOT_FOUND and env vars are not set, tell user to run `/prospector:setup` first.

### Step 2: Ask ICP Questions

Use AskUserQuestion to collect ICP criteria in order:

**Question 1: Industry**
```
header: "Industry"
question: "What industry are you targeting?"
options:
  - label: "SaaS"
    description: "Software as a Service companies"
  - label: "Fintech"
    description: "Financial technology companies"
  - label: "Healthcare"
    description: "Healthcare and health tech"
  - label: "E-commerce"
    description: "Online retail and marketplaces"
  - label: "AI/ML"
    description: "Artificial intelligence and machine learning"
  - label: "Any"
    description: "No industry filter"
multiSelect: false
```

**Question 2: Company Size**
```
header: "Size"
question: "What company size are you targeting?"
options:
  - label: "1-10"
    description: "Early stage startups"
  - label: "11-50"
    description: "Seed to Series A"
  - label: "51-200"
    description: "Series A to B"
  - label: "201-500"
    description: "Growth stage"
  - label: "500+"
    description: "Enterprise"
  - label: "Any"
    description: "No size filter"
multiSelect: false
```

**Question 3: Funding Stage**
```
header: "Funding"
question: "What funding stage are you targeting?"
options:
  - label: "Pre-seed"
    description: "Pre-product market fit"
  - label: "Seed"
    description: "Building initial product"
  - label: "Series A"
    description: "Scaling product"
  - label: "Series B+"
    description: "Growth and expansion"
  - label: "Any"
    description: "No funding filter"
multiSelect: false
```

**Question 4: Geography**
```
header: "Geography"
question: "What geography are you targeting?"
options:
  - label: "United States"
    description: "US-based companies"
  - label: "Europe"
    description: "European companies"
  - label: "Global"
    description: "Worldwide"
  - label: "Any"
    description: "No geography filter"
multiSelect: false
```

**Question 5: Keywords (optional)**
```
header: "Keywords"
question: "Any specific keywords that should appear in company descriptions? (optional)"
options:
  - label: "Skip"
    description: "No keyword filter"
  - label: "Enter keywords"
    description: "I'll type specific keywords"
multiSelect: false
```

If "Enter keywords", ask for the text input.

**Question 6: Contact Count**
```
header: "Count"
question: "How many contacts do you want to find?"
options:
  - label: "25"
    description: "Quick search, lower API usage"
  - label: "50"
    description: "Balanced (recommended)"
  - label: "100"
    description: "Larger batch, more API usage"
multiSelect: false
```

### Step 3: Run Search

Execute the Python script with the collected ICP:

```bash
cd [skill_directory]/scripts
python3 -c "
from prospector import run_search, export_csv, Config

icp = {
    'industry': '[INDUSTRY]',
    'company_size': '[SIZE]',
    'funding_stage': '[FUNDING]',
    'geography': '[GEOGRAPHY]',
    'keywords': '[KEYWORDS or empty string]'
}

leads = run_search(icp, num_contacts=[COUNT])
if leads:
    path = export_csv(leads)
    print(f'SUCCESS: {len(leads)} leads saved to {path}')
else:
    print('NO_RESULTS: No leads found matching criteria')
"
```

Replace placeholders with actual values from questions.

### Step 4: Attio Sync (if configured)

If Attio is configured and leads were found, ask:

```
header: "Attio"
question: "Sync leads to Attio CRM?"
options:
  - label: "Yes"
    description: "Sync companies and contacts to Attio"
  - label: "No"
    description: "Just keep the CSV"
multiSelect: false
```

If yes:

```bash
cd [skill_directory]/scripts
python3 -c "
from prospector import sync_to_attio, Config, Lead
import json

# Load leads from the CSV we just created (or pass them directly)
# For simplicity, re-run with sync
leads = [...]  # Pass leads from previous step

companies, people = sync_to_attio(leads)
print(f'SYNCED: {companies} companies, {people} contacts')
"
```

### Step 5: Report Results

Tell the user:
- How many leads were found
- Where the CSV was saved
- If Attio sync was done, how many records were synced

## Error Handling

- **Config not found**: Tell user to run `/prospector:setup`
- **Invalid API key**: Tell user which key failed, suggest re-running setup
- **No results**: Suggest broadening ICP criteria
- **Partial failures**: Report what succeeded, warn about failures

## [Additional Markdown]

### README.md

# Prospector

A Claude Code skill for finding leads matching your ICP (Ideal Customer Profile).

**Workflow:** Define your ICP → Search companies via Exa → Enrich contacts via Apollo → Export to CSV (+ optional Attio sync)

## Installation

1. Clone this repo:
   ```bash
   git clone https://github.com/YOUR_USERNAME/prospector.git ~/.claude/skills/prospector
   ```

2. Install the Python dependency:
   ```bash
   pip install httpx
   ```

3. Get API keys:
   - **Exa** (required): https://exa.ai - Sign up for free tier
   - **Apollo** (required): https://apollo.io - Sign up for API access
   - **Attio** (optional): https://attio.com - If you want CRM sync

## Usage

### First-time Setup

Run the setup command to configure your API keys:

```
/prospector:setup
```

This will:
1. Ask for your Exa API key and validate it
2. Ask for your Apollo API key and validate it
3. Optionally ask for your Attio API key
4. Optionally set environment variables in your shell profile
5. Save keys securely to `~/.config/prospector/config.json` (chmod 600)

### Finding Leads

Run the main command:

```
/prospector
```

You'll be asked:
1. **Industry** - SaaS, Fintech, Healthcare, E-commerce, AI/ML, or Any
2. **Company Size** - 1-10, 11-50, 51-200, 201-500, 500+, or Any
3. **Funding Stage** - Pre-seed, Seed, Series A, Series B+, or Any
4. **Geography** - United States, Europe, Global, or Any
5. **Keywords** (optional) - Specific terms to look for
6. **Contact Count** - 25, 50, or 100

Results are saved to your Desktop as `prospector-leads-YYYY-MM-DD.csv`.

### CSV Output

The CSV includes:
- `company_name` - Company name
- `company_domain` - Company website domain
- `company_size` - Employee count range
- `industry` - Industry vertical
- `location` - Contact's location
- `contact_name` - Full name
- `contact_title` - Job title
- `contact_email` - Email address
- `contact_linkedin` - LinkedIn profile URL
- `source` - Data source (exa+apollo)

### Attio CRM Sync

If you configured Attio during setup, you'll be asked after each search if you want to sync the leads. This will:
- Create/update Companies in Attio (matched by domain to avoid duplicates)
- Create People linked to their companies

## CLI Usage

You can also run the script directly:

```bash
cd ~/.claude/skills/prospector/scripts

python prospector.py \
  --industry "SaaS" \
  --size "51-200" \
  --funding "Series A" \
  --geography "United States" \
  --keywords "AI automation" \
  --count 50 \
  --sync-attio
```

## Configuration

Config is stored at `~/.config/prospector/config.json`:

```json
{
  "exa_api_key": "your-exa-key",
  "apollo_api_key": "your-apollo-key",
  "attio_api_key": "your-attio-key"
}
```

The file is automatically set to `chmod 600` (owner read/write only).

### Environment Variables (Recommended)

You can set keys as environment variables instead of (or in addition to) the config file:

```bash
export PROSPECTOR_EXA_API_KEY="your-exa-key"
export PROSPECTOR_APOLLO_API_KEY="your-apollo-key"
export PROSPECTOR_ATTIO_API_KEY="your-attio-key"  # optional
```

Environment variables take precedence over the config file.

## API Usage

- **Exa**: ~1 API call per search (returns up to 100 companies)
- **Apollo**: ~1 API call per company (returns up to 3 contacts each)
- **Attio**: 1 API call per company + 1 per contact for sync

For 50 contacts, expect roughly:
- 1 Exa call
- 17-25 Apollo calls
- 17-25 Attio company calls + 50 Attio people calls (if syncing)

## Troubleshooting

**"Run /prospector:setup first"**
- You haven't configured API keys yet. Run `/prospector:setup`.

**"Config has insecure permissions"**
- Run `chmod 600 ~/.config/prospector/config.json`

**"Apollo enrichment failed"**
- Apollo may not have data for that company, or you've hit rate limits.
- The skill continues with partial data.

**"No companies found"**
- Try broadening your ICP criteria (use "Any" for some filters).

## License

MIT

### commands/setup.md

---
description: Set up Prospector with API keys for Exa, Apollo, and optionally Attio
allowed-tools:
  - Bash
  - AskUserQuestion
  - Write
  - Read
---

# /prospector:setup

Set up Prospector by collecting and validating API keys.

## Workflow

### Step 1: Check Existing Config or Env Vars

```bash
python3 -c "
import os
from pathlib import Path
config_path = Path.home() / '.config' / 'prospector' / 'config.json'
env_exa = bool(os.getenv('PROSPECTOR_EXA_API_KEY'))
env_apollo = bool(os.getenv('PROSPECTOR_APOLLO_API_KEY'))
env_attio = bool(os.getenv('PROSPECTOR_ATTIO_API_KEY'))
if config_path.exists():
    import json
    with open(config_path) as f:
        config = json.load(f)
    print('EXISTS')
    print(f'exa: {\"***\" + config.get(\"exa_api_key\", \"\")[-4:] if config.get(\"exa_api_key\") else \"not set\"}')
    print(f'apollo: {\"***\" + config.get(\"apollo_api_key\", \"\")[-4:] if config.get(\"apollo_api_key\") else \"not set\"}')
    print(f'attio: {\"***\" + config.get(\"attio_api_key\", \"\")[-4:] if config.get(\"attio_api_key\") else \"not set\"}')
else:
    print('NOT_FOUND')
print(f'env_exa: {env_exa}')
print(f'env_apollo: {env_apollo}')
print(f'env_attio: {env_attio}')
"
```

If EXISTS, ask user:
```
header: "Config"
question: "Existing config found. What would you like to do?"
options:
  - label: "Update all keys"
    description: "Re-enter all API keys"
  - label: "Update specific key"
    description: "Update just one key"
  - label: "Keep existing"
    description: "Cancel setup, keep current config"
multiSelect: false
```

If "Update specific key", ask which one, then only collect that key.

### Step 2: Collect Exa API Key

Tell user:
> **Exa API Key**
> Get yours at: https://exa.ai
> 1. Sign up or log in
> 2. Go to API Keys in dashboard
> 3. Create a new key

Ask for the key (user will paste it as "Other" response):
```
header: "Exa"
question: "Paste your Exa API key:"
options:
  - label: "I have it ready"
    description: "I'll paste the key"
multiSelect: false
```

When user provides key, validate it:

```bash
python3 -c "
import httpx
key = '[USER_PROVIDED_KEY]'
try:
    with httpx.Client(timeout=30) as client:
        resp = client.post(
            'https://api.exa.ai/search',
            headers={'x-api-key': key, 'Content-Type': 'application/json'},
            json={'query': 'test', 'numResults': 1},
        )
        if resp.status_code == 200:
            print('VALID')
        else:
            print(f'INVALID: {resp.status_code}')
except Exception as e:
    print(f'ERROR: {e}')
"
```

If INVALID or ERROR, tell user and ask them to try again.

### Step 3: Collect Apollo API Key

Tell user:
> **Apollo API Key**
> Get yours at: https://app.apollo.io/settings/integrations/api
> 1. Log in to Apollo
> 2. Go to Settings → Integrations → API
> 3. Create a new API key

Ask and validate same pattern as Exa:

```bash
python3 -c "
import httpx
key = '[USER_PROVIDED_KEY]'
try:
    with httpx.Client(timeout=30) as client:
        resp = client.post(
            'https://api.apollo.io/api/v1/mixed_people/search',
            headers={'x-api-key': key, 'Content-Type': 'application/json'},
            json={'per_page': 1},
        )
        if resp.status_code == 200:
            print('VALID')
        else:
            print(f'INVALID: {resp.status_code}')
except Exception as e:
    print(f'ERROR: {e}')
"
```

### Step 4: Collect Attio API Key (Optional)

Ask user:
```
header: "Attio"
question: "Do you want to sync leads to Attio CRM?"
options:
  - label: "Yes"
    description: "I use Attio and want to sync leads there"
  - label: "Skip"
    description: "I don't use Attio or will import CSV manually"
multiSelect: false
```

If Yes:
> **Attio API Key**
> Get yours at: https://app.attio.com/settings/developers
> 1. Log in to Attio
> 2. Go to Settings → Developers → API Keys
> 3. Create a new API key with read/write access

Validate:

```bash
python3 -c "
import httpx
key = '[USER_PROVIDED_KEY]'
try:
    with httpx.Client(timeout=30) as client:
        resp = client.get(
            'https://api.attio.com/v2/self',
            headers={'Authorization': f'Bearer {key}'},
        )
        if resp.status_code == 200:
            print('VALID')
        else:
            print(f'INVALID: {resp.status_code}')
except Exception as e:
    print(f'ERROR: {e}')
"
```

### Step 5: Set Environment Variables (Optional)

Ask user:
```
header: "Env Vars"
question: "Add your API keys to a shell profile as environment variables?"
options:
  - label: "Yes"
    description: "Recommended: avoids putting keys in config files"
  - label: "Skip"
    description: "Use config file only"
multiSelect: false
```

If Yes, ask which profile to update:
```
header: "Shell Profile"
question: "Which shell profile should we update?"
options:
  - label: "~/.zprofile"
    description: "Login shells (recommended for zsh)"
  - label: "~/.zshrc"
    description: "Interactive shells only"
  - label: "~/.bash_profile"
    description: "Login shells (bash)"
  - label: "~/.bashrc"
    description: "Interactive shells only (bash)"
multiSelect: false
```

Then append exports:
```bash
python3 -c "
from pathlib import Path
profile = Path('~/.zprofile').expanduser()
lines = [
    '',
    '# Prospector API keys',
    'export PROSPECTOR_EXA_API_KEY=\"[EXA_KEY]\"',
    'export PROSPECTOR_APOLLO_API_KEY=\"[APOLLO_KEY]\"',
    'export PROSPECTOR_ATTIO_API_KEY=\"[ATTIO_KEY]\"' if '[ATTIO_KEY]' else '',
]
content = '\\n'.join([l for l in lines if l != ''])
profile.parent.mkdir(parents=True, exist_ok=True)
with open(profile, 'a') as f:
    f.write(content + '\\n')
print(f'Updated {profile}')
"
```

### Step 6: Save Config (Optional)

Ask user:
```
header: "Config"
question: "Also save keys to ~/.config/prospector/config.json as a fallback?"
options:
  - label: "Yes"
    description: "Convenient fallback if env vars are missing"
  - label: "No"
    description: "Only use environment variables"
multiSelect: false
```

If Yes, save config:

```bash
python3 -c "
import json
import os
from pathlib import Path

config_path = Path.home() / '.config' / 'prospector' / 'config.json'
config_path.parent.mkdir(parents=True, exist_ok=True)

config = {
    'exa_api_key': '[EXA_KEY]',
    'apollo_api_key': '[APOLLO_KEY]',
    'attio_api_key': '[ATTIO_KEY or null]'
}

with open(config_path, 'w') as f:
    json.dump(config, f, indent=2)

os.chmod(config_path, 0o600)
print(f'Config saved to {config_path}')
print('Permissions set to owner-only (chmod 600)')
"
```

### Step 7: Confirm Success

Tell user:
> Setup complete! Your API keys are saved securely.
>
> Run `/prospector` to find your first leads.

## Notes

- Keys are stored in `~/.config/prospector/config.json`
- File permissions are set to 600 (owner read/write only)
- Environment variables (if set) take precedence over the config file
- Attio is optional - you can always import the CSV manually


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "slempiam",
  "slug": "prospector",
  "displayName": "Prospector",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770253376430,
    "commit": "https://github.com/clawdbot/skills/commit/af9ecef64538f6342ede5e67274d6f7533e558d3"
  },
  "history": []
}
```

### scripts/prospector.py

```python
#!/usr/bin/env python3
"""Prospector: Find leads matching your ICP via Exa + Apollo."""

import csv
import json
import logging
import os
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Optional

import httpx

# ============================================================================
# Configuration
# ============================================================================

CONFIG_PATH = Path.home() / ".config" / "prospector" / "config.json"
DESKTOP_PATH = Path.home() / "Desktop"

# Environment variable overrides (preferred for avoiding plaintext config)
ENV_EXA_KEY = "PROSPECTOR_EXA_API_KEY"
ENV_APOLLO_KEY = "PROSPECTOR_APOLLO_API_KEY"
ENV_ATTIO_KEY = "PROSPECTOR_ATTIO_API_KEY"

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


@dataclass
class Config:
    """Prospector configuration with API keys."""

    exa_api_key: str
    apollo_api_key: str
    attio_api_key: Optional[str] = None

    @classmethod
    def load(cls) -> "Config":
        """Load config from env or disk. Raises if not found or invalid."""
        env_exa = os.getenv(ENV_EXA_KEY)
        env_apollo = os.getenv(ENV_APOLLO_KEY)
        env_attio = os.getenv(ENV_ATTIO_KEY)

        data: Optional[dict] = None
        if CONFIG_PATH.exists():
            # Verify secure permissions (owner-only)
            mode = CONFIG_PATH.stat().st_mode
            if mode & 0o077:
                raise PermissionError(
                    f"Config has insecure permissions. Run: chmod 600 {CONFIG_PATH}"
                )

            with open(CONFIG_PATH) as f:
                data = json.load(f)

        exa_api_key = env_exa or (data.get("exa_api_key") if data else None)
        apollo_api_key = env_apollo or (data.get("apollo_api_key") if data else None)
        attio_api_key = env_attio or (data.get("attio_api_key") if data else None)

        if not exa_api_key or not apollo_api_key:
            raise FileNotFoundError(
                "Run /prospector:setup first or set "
                f"{ENV_EXA_KEY}/{ENV_APOLLO_KEY} environment variables"
            )

        return cls(
            exa_api_key=exa_api_key,
            apollo_api_key=apollo_api_key,
            attio_api_key=attio_api_key,
        )

    def save(self) -> None:
        """Save config to disk with secure permissions."""
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_PATH, "w") as f:
            json.dump(
                {
                    "exa_api_key": self.exa_api_key,
                    "apollo_api_key": self.apollo_api_key,
                    "attio_api_key": self.attio_api_key,
                },
                f,
                indent=2,
            )
        os.chmod(CONFIG_PATH, 0o600)


@dataclass
class Lead:
    """A single lead with company and contact info."""

    company_name: str
    company_domain: str
    company_size: str
    industry: str
    location: str
    contact_name: str
    contact_title: str
    contact_email: str
    contact_linkedin: str
    source: str = "exa+apollo"


# ============================================================================
# API Key Validation
# ============================================================================


def validate_exa_key(api_key: str) -> bool:
    """Validate Exa API key with a minimal search."""
    try:
        with httpx.Client(timeout=30) as client:
            resp = client.post(
                "https://api.exa.ai/search",
                headers={"x-api-key": api_key, "Content-Type": "application/json"},
                json={"query": "test", "numResults": 1},
            )
            return resp.status_code == 200
    except Exception:
        return False


def validate_apollo_key(api_key: str) -> bool:
    """Validate Apollo API key with a minimal search."""
    try:
        with httpx.Client(timeout=30) as client:
            resp = client.post(
                "https://api.apollo.io/api/v1/mixed_people/search",
                headers={"x-api-key": api_key, "Content-Type": "application/json"},
                json={"per_page": 1},
            )
            return resp.status_code == 200
    except Exception:
        return False


def validate_attio_key(api_key: str) -> bool:
    """Validate Attio API key by fetching workspace info."""
    try:
        with httpx.Client(timeout=30) as client:
            resp = client.get(
                "https://api.attio.com/v2/self",
                headers={"Authorization": f"Bearer {api_key}"},
            )
            return resp.status_code == 200
    except Exception:
        return False


# ============================================================================
# API Clients
# ============================================================================


def search_exa(
    query: str,
    num_results: int,
    api_key: str,
    client: httpx.Client,
) -> list[dict]:
    """Search Exa for companies matching query."""
    logger.info(f"Searching Exa for: {query[:60]}...")

    resp = client.post(
        "https://api.exa.ai/search",
        headers={"x-api-key": api_key, "Content-Type": "application/json"},
        json={
            "query": query,
            "category": "company",
            "numResults": num_results,
            "type": "auto",
        },
    )
    resp.raise_for_status()
    results = resp.json().get("results", [])
    logger.info(f"Found {len(results)} companies")
    return results


def enrich_apollo(
    domain: str,
    api_key: str,
    client: httpx.Client,
    per_company: int = 3,
) -> list[dict]:
    """Find contacts at a company via Apollo."""
    resp = client.post(
        "https://api.apollo.io/api/v1/mixed_people/search",
        headers={"x-api-key": api_key, "Content-Type": "application/json"},
        json={
            "q_organization_domains_list[]": [domain],
            "person_seniorities[]": ["c_suite", "vp", "director", "manager"],
            "per_page": per_company,
        },
    )
    if resp.status_code != 200:
        logger.warning(f"Apollo enrichment failed for {domain}: {resp.status_code}")
        return []
    return resp.json().get("people", [])


def sync_attio(
    leads: list[Lead],
    api_key: str,
    client: httpx.Client,
) -> tuple[int, int]:
    """Sync leads to Attio. Returns (companies_synced, people_synced)."""
    companies_synced = 0
    people_synced = 0
    company_ids: dict[str, str] = {}  # domain -> record_id

    # Upsert companies first
    unique_domains = {lead.company_domain for lead in leads}
    logger.info(f"Syncing {len(unique_domains)} companies to Attio...")

    for domain in unique_domains:
        lead = next(l for l in leads if l.company_domain == domain)
        try:
            resp = client.put(
                "https://api.attio.com/v2/objects/companies/records",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                params={"matching_attribute": "domains"},
                json={
                    "data": {
                        "values": {
                            "name": [{"value": lead.company_name}],
                            "domains": [{"domain": domain}],
                        }
                    }
                },
            )
            if resp.status_code == 200:
                record_id = resp.json().get("data", {}).get("id", {}).get("record_id")
                if record_id:
                    company_ids[domain] = record_id
                    companies_synced += 1
        except Exception as e:
            logger.warning(f"Failed to sync company {domain}: {e}")

    # Create people linked to companies
    logger.info(f"Syncing {len(leads)} contacts to Attio...")

    for lead in leads:
        if not lead.contact_email:
            continue
        company_record_id = company_ids.get(lead.company_domain)
        if not company_record_id:
            continue

        names = lead.contact_name.split(" ", 1)
        first_name = names[0]
        last_name = names[1] if len(names) > 1 else ""

        try:
            resp = client.post(
                "https://api.attio.com/v2/objects/people/records",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "data": {
                        "values": {
                            "name": [
                                {
                                    "full_name": lead.contact_name,
                                    "first_name": first_name,
                                    "last_name": last_name,
                                }
                            ],
                            "email_addresses": [{"email_address": lead.contact_email}],
                            "job_title": [{"value": lead.contact_title}],
                            "company": [
                                {
                                    "target_object": "companies",
                                    "target_record_id": company_record_id,
                                }
                            ],
                        }
                    }
                },
            )
            if resp.status_code in (200, 201):
                people_synced += 1
        except Exception as e:
            logger.warning(f"Failed to sync person {lead.contact_email}: {e}")

    return companies_synced, people_synced


# ============================================================================
# Query Building
# ============================================================================


def build_exa_query(icp: dict) -> str:
    """Convert ICP answers to Exa search query."""
    parts = []

    # Industry
    industry = icp.get("industry")
    if industry and industry != "Any":
        parts.append(f"{industry} companies")
    else:
        parts.append("companies")

    # Funding stage
    funding = icp.get("funding_stage")
    if funding and funding != "Any":
        parts.append(f"that have raised {funding} funding")

    # Company size
    size = icp.get("company_size")
    if size and size != "Any":
        size_map = {
            "1-10": "with 1-10 employees",
            "11-50": "with 11-50 employees",
            "51-200": "with 51-200 employees",
            "201-500": "with 201-500 employees",
            "500+": "with over 500 employees",
        }
        size_text = size_map.get(size)
        if size_text:
            parts.append(size_text)

    # Geography
    geo = icp.get("geography")
    if geo and geo != "Any":
        parts.append(f"based in {geo}")

    # Keywords
    keywords = icp.get("keywords")
    if keywords:
        parts.append(f"focused on {keywords}")

    return " ".join(parts)


# ============================================================================
# CSV Export
# ============================================================================


def get_output_path() -> Path:
    """Get CSV output path, handling filename collisions."""
    base = DESKTOP_PATH / f"prospector-leads-{date.today()}.csv"

    if not base.exists():
        return base

    # Handle collisions: -2, -3, etc.
    counter = 2
    while True:
        path = DESKTOP_PATH / f"prospector-leads-{date.today()}-{counter}.csv"
        if not path.exists():
            return path
        counter += 1


def write_csv(leads: list[Lead], path: Path) -> None:
    """Write leads to CSV with UTF-8 BOM for Excel compatibility."""
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "company_name",
                "company_domain",
                "company_size",
                "industry",
                "location",
                "contact_name",
                "contact_title",
                "contact_email",
                "contact_linkedin",
                "source",
            ]
        )
        for lead in leads:
            writer.writerow(
                [
                    lead.company_name,
                    lead.company_domain,
                    lead.company_size,
                    lead.industry,
                    lead.location,
                    lead.contact_name,
                    lead.contact_title,
                    lead.contact_email,
                    lead.contact_linkedin,
                    lead.source,
                ]
            )


# ============================================================================
# Main Entry Points
# ============================================================================


def run_search(icp: dict, num_contacts: int = 50) -> list[Lead]:
    """
    Main search workflow.

    Args:
        icp: Dict with keys: industry, company_size, funding_stage, geography, keywords
        num_contacts: Target number of contacts to find

    Returns:
        List of Lead objects
    """
    config = Config.load()
    leads: list[Lead] = []

    # Build query and search Exa
    query = build_exa_query(icp)

    # Estimate companies needed (3 contacts per company)
    num_companies = max(10, num_contacts // 3)

    with httpx.Client(timeout=60) as client:
        # Search Exa
        companies = search_exa(query, num_companies, config.exa_api_key, client)

        if not companies:
            logger.warning("No companies found matching criteria")
            return []

        # Enrich via Apollo
        logger.info(f"Enriching contacts for {len(companies)} companies...")
        for i, company in enumerate(companies):
            # Extract domain from URL
            url = company.get("url", "")
            domain = url.replace("https://", "").replace("http://", "").split("/")[0]
            if not domain or domain.startswith("linkedin"):
                continue

            contacts = enrich_apollo(domain, config.apollo_api_key, client)

            for contact in contacts:
                leads.append(
                    Lead(
                        company_name=company.get("title", "").split(" - ")[0],
                        company_domain=domain,
                        company_size=icp.get("company_size", ""),
                        industry=icp.get("industry", ""),
                        location=contact.get("city", "") or icp.get("geography", ""),
                        contact_name=f"{contact.get('first_name', '')} {contact.get('last_name', '')}".strip(),
                        contact_title=contact.get("title", ""),
                        contact_email=contact.get("email", ""),
                        contact_linkedin=contact.get("linkedin_url", ""),
                    )
                )

            # Progress
            if (i + 1) % 5 == 0:
                logger.info(
                    f"Processed {i + 1}/{len(companies)} companies, {len(leads)} contacts found"
                )

    logger.info(f"Total: {len(leads)} contacts from {len(companies)} companies")
    return leads


def export_csv(leads: list[Lead]) -> Path:
    """Export leads to CSV on Desktop."""
    path = get_output_path()
    write_csv(leads, path)
    logger.info(f"Saved {len(leads)} leads to {path}")
    return path


def sync_to_attio(leads: list[Lead]) -> tuple[int, int]:
    """Sync leads to Attio CRM."""
    config = Config.load()
    if not config.attio_api_key:
        raise ValueError("Attio not configured. Run /prospector:setup to add Attio key.")

    with httpx.Client(timeout=60) as client:
        return sync_attio(leads, config.attio_api_key, client)


# ============================================================================
# CLI Interface (for direct script usage)
# ============================================================================

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Prospector: Find leads matching your ICP")
    parser.add_argument("--industry", default="Any", help="Target industry")
    parser.add_argument("--size", default="Any", help="Company size")
    parser.add_argument("--funding", default="Any", help="Funding stage")
    parser.add_argument("--geography", default="Any", help="Geography")
    parser.add_argument("--keywords", default="", help="Keywords")
    parser.add_argument("--count", type=int, default=50, help="Number of contacts")
    parser.add_argument("--sync-attio", action="store_true", help="Sync to Attio after search")

    args = parser.parse_args()

    icp = {
        "industry": args.industry,
        "company_size": args.size,
        "funding_stage": args.funding,
        "geography": args.geography,
        "keywords": args.keywords,
    }

    leads = run_search(icp, num_contacts=args.count)

    if leads:
        path = export_csv(leads)
        print(f"\nExported {len(leads)} leads to: {path}")

        if args.sync_attio:
            companies, people = sync_to_attio(leads)
            print(f"Synced to Attio: {companies} companies, {people} contacts")
    else:
        print("\nNo leads found. Try broadening your ICP criteria.")
```

