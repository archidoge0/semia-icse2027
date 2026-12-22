---
name: auditclaw-idp
description: Identity provider compliance checks for auditclaw-grc. 8 read-only checks across Google Workspace (MFA, admin audit, inactive users, passwords) and Okta (MFA, password policy, inactive users, session policy).
version: 1.0.0
user-invocable: true
homepage: https://www.auditclaw.ai
source: https://github.com/avansaber/auditclaw-idp
metadata: {"openclaw":{"type":"executable","install":{"pip":"scripts/requirements.txt"},"requires":{"bins":["python3"],"env":[],"optionalEnv":["GOOGLE_WORKSPACE_SA_KEY","GOOGLE_WORKSPACE_ADMIN_EMAIL","OKTA_ORG_URL","OKTA_API_TOKEN"]}}}
---
# AuditClaw IDP

Companion skill for auditclaw-grc. Collects compliance evidence from Google Workspace and Okta identity providers using read-only API calls.

**8 checks | Read-only API access | Evidence stored in shared GRC database**

## Security Model
- **Read-only access**: Google Workspace uses `admin.directory.user.readonly` scope only. Okta uses `okta.users.read`, `okta.factors.read`, `okta.policies.read` scopes only. No write/modify permissions.
- **Credentials**: Uses standard env vars for each provider. No credentials stored by this skill.
- **Dependencies**: Google API client + requests (all pinned in requirements.txt)
- **Data flow**: Check results stored as evidence in `~/.openclaw/grc/compliance.sqlite` via auditclaw-grc

## Prerequisites
- **Google Workspace:** Service account JSON with domain-wide delegation, admin email for impersonation
- **Okta:** API token (SSWS) with read-only scopes
- `pip install -r scripts/requirements.txt`
- auditclaw-grc skill installed and initialized

## Environment Variables

### Google Workspace (optional; skip if not configured)
- `GOOGLE_WORKSPACE_SA_KEY`: Path to service account JSON file
- `GOOGLE_WORKSPACE_ADMIN_EMAIL`: Super admin email to impersonate

### Okta (optional; skip if not configured)
- `OKTA_ORG_URL`: Okta organization URL (e.g., https://mycompany.okta.com)
- `OKTA_API_TOKEN`: Okta API token

## Commands
- "Run IDP evidence sweep": Run all checks for configured providers
- "Check Google Workspace MFA": Run Google MFA check
- "Check Okta password policies": Run Okta password policy check
- "Show IDP integration health": Last sync, errors, evidence count

## Usage
All evidence is stored in the shared GRC database at ~/.openclaw/grc/compliance.sqlite
via the auditclaw-grc skill's db_query.py script.

To run a full evidence sweep (all configured providers):
```
python3 scripts/idp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --all
```

To run checks for a specific provider:
```
python3 scripts/idp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --provider google
python3 scripts/idp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --provider okta
```

To run specific checks:
```
python3 scripts/idp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --checks google_mfa,okta_mfa
```

## Check Categories (8)

| Check | Provider | What It Verifies |
|-------|----------|-----------------|
| **google_mfa** | Google Workspace | All active users have 2SV enrolled + enforced |
| **google_admins** | Google Workspace | Super admin count 2-4, all with 2SV |
| **google_inactive** | Google Workspace | No active users with lastLoginTime > 90 days |
| **google_passwords** | Google Workspace | All users have passwordStrength == "STRONG" |
| **okta_mfa** | Okta | All active users have at least 1 MFA factor enrolled |
| **okta_passwords** | Okta | Password policy: minLength>=12, history>=5, maxAttempts<=5, maxAge<=90 |
| **okta_inactive** | Okta | No active users with lastLogin > 90 days |
| **okta_sessions** | Okta | MFA required, session lifetime <= 12h, idle <= 1h |

## Evidence Storage
Each check produces evidence items stored with:
- `source: "idp"`
- `type: "automated"`
- `control_id`: Mapped to relevant SOC2/ISO/NIST/HIPAA controls
- `description`: Human-readable finding summary
- `file_content`: JSON details of the check result

## Setup Guide

AuditClaw supports two identity providers. Configure one or both.

### Google Workspace Setup

**Step 1: Enable Admin SDK API**
Go to Google Cloud Console → APIs & Services → Library → Enable "Admin SDK API"

**Step 2: Create Service Account**
IAM & Admin → Service Accounts → Create. Enable domain-wide delegation.

**Step 3: Grant OAuth Scopes**
In Google Admin → Security → API controls → Domain-wide delegation, add the service account with:
- `https://www.googleapis.com/auth/admin.directory.user.readonly`
- `https://www.googleapis.com/auth/admin.reports.audit.readonly`

**Step 4: Set Environment Variables**
- GOOGLE_WORKSPACE_SA_KEY=/path/to/service-account.json
- GOOGLE_WORKSPACE_ADMIN_EMAIL=admin@yourdomain.com

### Okta Setup

**Step 1: Create API Token**
Okta Admin → Security → API → Tokens → Create Token. Name: auditclaw-scanner

**Step 2: Required Permissions**
The token inherits the creating admin's permissions. Needs read access to: users, factors, policies.
Scopes: `okta.users.read`, `okta.factors.read`, `okta.policies.read`

**Step 3: Set Environment Variables**
- OKTA_ORG_URL=https://mycompany.okta.com
- OKTA_API_TOKEN=your-token-here

### Verify Connection
Run: `python3 {baseDir}/scripts/idp_evidence.py --test-connection`

The exact permissions are documented in `scripts/idp-permissions.json`. Show with:
  python3 {baseDir}/../auditclaw-grc/scripts/db_query.py --action show-policy --provider idp

## [Additional Markdown]

### README.md

# auditclaw-idp

Identity provider compliance checks for [AuditClaw GRC](https://github.com/avansaber/auditclaw-grc). Covers **Google Workspace** and **Okta** in a single skill.

## Quick Start

```bash
pip install -r scripts/requirements.txt

# Google Workspace
export GOOGLE_WORKSPACE_SA_KEY=/path/to/sa-key.json
export GOOGLE_WORKSPACE_ADMIN_EMAIL=admin@yourcompany.example

# Okta
export OKTA_ORG_URL=https://mycompany.okta.com
export OKTA_API_TOKEN=00abc...

# Run all checks for configured providers
python3 scripts/idp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --all
```

## Checks

| # | Check | Provider | Description |
|---|-------|----------|-------------|
| 1 | google_mfa | Google Workspace | MFA enrollment and enforcement for all active users |
| 2 | google_admins | Google Workspace | Super admin count (2-4) and MFA status |
| 3 | google_inactive | Google Workspace | Users inactive > 90 days |
| 4 | google_passwords | Google Workspace | Password strength audit |
| 5 | okta_mfa | Okta | MFA factor enrollment for all active users |
| 6 | okta_passwords | Okta | Password policy compliance (length, history, lockout, age) |
| 7 | okta_inactive | Okta | Users inactive > 90 days |
| 8 | okta_sessions | Okta | Session policy (MFA requirement, lifetime, idle timeout) |

## Testing

```bash
python3 -m pytest tests/ -v
```

All tests use `unittest.mock`; no real API credentials needed.

## License

MIT. See [LICENSE](LICENSE).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mailnike",
  "slug": "auditclaw-idp",
  "displayName": "AuditClaw Idp",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771212583332,
    "commit": "https://github.com/openclaw/skills/commit/3fef6da88a16f99ae74901a7d1edcaa317ad7d92"
  },
  "history": []
}
```

### scripts/checks/__init__.py

```python
"""IDP compliance check modules for auditclaw-grc (Google Workspace + Okta)."""

from .google_mfa import run_google_mfa_checks
from .google_admins import run_google_admin_checks
from .google_inactive import run_google_inactive_checks
from .google_passwords import run_google_password_checks
from .okta_mfa import run_okta_mfa_checks
from .okta_passwords import run_okta_password_checks
from .okta_inactive import run_okta_inactive_checks
from .okta_sessions import run_okta_session_checks

# Provider-specific check sets
GOOGLE_CHECKS = {
    "google_mfa": run_google_mfa_checks,
    "google_admins": run_google_admin_checks,
    "google_inactive": run_google_inactive_checks,
    "google_passwords": run_google_password_checks,
}

OKTA_CHECKS = {
    "okta_mfa": run_okta_mfa_checks,
    "okta_passwords": run_okta_password_checks,
    "okta_inactive": run_okta_inactive_checks,
    "okta_sessions": run_okta_session_checks,
}

# Combined registry
ALL_CHECKS = {**GOOGLE_CHECKS, **OKTA_CHECKS}
```

### scripts/checks/google_admins.py

```python
"""Google Workspace super admin audit check.

Verifies that:
1. Super admin count is between 2 and 4 (inclusive).
2. All super admins have 2SV enrolled and enforced.
"""


def _list_active_users(service):
    """Fetch all active (non-suspended) users from Google Workspace."""
    users = []
    page_token = None
    while True:
        results = service.users().list(
            customer="my_customer", maxResults=500, pageToken=page_token
        ).execute()
        for user in results.get("users", []):
            if not user.get("suspended", False):
                users.append(user)
        page_token = results.get("nextPageToken")
        if not page_token:
            break
    return users


def run_google_admin_checks(service):
    """Audit super admin count and MFA status.

    Args:
        service: Google Admin SDK Directory service (already authenticated).

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    try:
        users = _list_active_users(service)
    except Exception as e:
        return {
            "check": "google_admins",
            "provider": "google_workspace",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "google_workspace/admins/api",
                "status": "fail",
                "detail": f"Failed to list users: {str(e)}",
            }],
        }

    admins = [u for u in users if u.get("isAdmin", False)]
    admin_count = len(admins)

    # Finding 1: Admin count check (should be 2-4)
    if 2 <= admin_count <= 4:
        findings.append({
            "resource": "google_workspace/admins/count",
            "status": "pass",
            "detail": f"Super admin count is {admin_count} (recommended: 2-4)",
        })
    elif admin_count < 2:
        findings.append({
            "resource": "google_workspace/admins/count",
            "status": "fail",
            "detail": f"Only {admin_count} super admin(s): minimum 2 recommended for redundancy",
        })
    else:
        findings.append({
            "resource": "google_workspace/admins/count",
            "status": "fail",
            "detail": f"{admin_count} super admins: maximum 4 recommended to limit blast radius",
        })

    # Finding 2+: Each admin must have 2SV
    for admin in admins:
        email = admin.get("primaryEmail", "unknown")
        enrolled = admin.get("isEnrolledIn2Sv", False)
        enforced = admin.get("isEnforcedIn2Sv", False)

        if enrolled and enforced:
            findings.append({
                "resource": f"google_workspace/admin/{email}/mfa",
                "status": "pass",
                "detail": "Super admin has 2SV enrolled and enforced",
            })
        else:
            findings.append({
                "resource": f"google_workspace/admin/{email}/mfa",
                "status": "fail",
                "detail": f"Super admin missing 2SV (enrolled={enrolled}, enforced={enforced})",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "google_admins",
        "provider": "google_workspace",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/google_inactive.py

```python
"""Google Workspace inactive user detection check.

Verifies that no active (non-suspended) users have a lastLoginTime older
than 90 days.
"""

from datetime import datetime, timezone, timedelta


INACTIVE_THRESHOLD_DAYS = 90


def _list_active_users(service):
    """Fetch all active (non-suspended) users from Google Workspace."""
    users = []
    page_token = None
    while True:
        results = service.users().list(
            customer="my_customer", maxResults=500, pageToken=page_token
        ).execute()
        for user in results.get("users", []):
            if not user.get("suspended", False):
                users.append(user)
        page_token = results.get("nextPageToken")
        if not page_token:
            break
    return users


def _parse_google_datetime(dt_str):
    """Parse Google's ISO 8601 datetime string to timezone-aware datetime."""
    if not dt_str:
        return None
    # Google format: 2024-01-15T10:30:00.000Z
    try:
        return datetime.fromisoformat(dt_str.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        return None


def run_google_inactive_checks(service):
    """Check for active users with no login in > 90 days.

    Args:
        service: Google Admin SDK Directory service (already authenticated).

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    try:
        users = _list_active_users(service)
    except Exception as e:
        return {
            "check": "google_inactive",
            "provider": "google_workspace",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "google_workspace/inactive/api",
                "status": "fail",
                "detail": f"Failed to list users: {str(e)}",
            }],
        }

    if not users:
        return {
            "check": "google_inactive",
            "provider": "google_workspace",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    now = datetime.now(timezone.utc)
    threshold = now - timedelta(days=INACTIVE_THRESHOLD_DAYS)

    for user in users:
        email = user.get("primaryEmail", "unknown")
        last_login_str = user.get("lastLoginTime")
        last_login = _parse_google_datetime(last_login_str)

        if last_login is None:
            findings.append({
                "resource": f"google_workspace/user/{email}/inactive",
                "status": "fail",
                "detail": "No login recorded (never logged in)",
            })
        elif last_login < threshold:
            days_ago = (now - last_login).days
            findings.append({
                "resource": f"google_workspace/user/{email}/inactive",
                "status": "fail",
                "detail": f"Last login {days_ago} days ago (threshold: {INACTIVE_THRESHOLD_DAYS})",
            })
        else:
            days_ago = (now - last_login).days
            findings.append({
                "resource": f"google_workspace/user/{email}/inactive",
                "status": "pass",
                "detail": f"Last login {days_ago} days ago",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "google_inactive",
        "provider": "google_workspace",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/google_mfa.py

```python
"""Google Workspace MFA enforcement check.

Verifies that all active (non-suspended) users have 2-Step Verification
enrolled AND enforced.
"""


def _list_active_users(service):
    """Fetch all active (non-suspended) users from Google Workspace."""
    users = []
    page_token = None
    while True:
        results = service.users().list(
            customer="my_customer", maxResults=500, pageToken=page_token
        ).execute()
        for user in results.get("users", []):
            if not user.get("suspended", False):
                users.append(user)
        page_token = results.get("nextPageToken")
        if not page_token:
            break
    return users


def run_google_mfa_checks(service):
    """Check that all active users have 2SV enrolled and enforced.

    Args:
        service: Google Admin SDK Directory service (already authenticated).

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    try:
        users = _list_active_users(service)
    except Exception as e:
        return {
            "check": "google_mfa",
            "provider": "google_workspace",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "google_workspace/mfa/api",
                "status": "fail",
                "detail": f"Failed to list users: {str(e)}",
            }],
        }

    if not users:
        return {
            "check": "google_mfa",
            "provider": "google_workspace",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    for user in users:
        email = user.get("primaryEmail", "unknown")
        enrolled = user.get("isEnrolledIn2Sv", False)
        enforced = user.get("isEnforcedIn2Sv", False)

        if enrolled and enforced:
            findings.append({
                "resource": f"google_workspace/user/{email}/mfa",
                "status": "pass",
                "detail": "2SV enrolled and enforced",
            })
        elif enrolled and not enforced:
            findings.append({
                "resource": f"google_workspace/user/{email}/mfa",
                "status": "fail",
                "detail": "2SV enrolled but not enforced",
            })
        else:
            findings.append({
                "resource": f"google_workspace/user/{email}/mfa",
                "status": "fail",
                "detail": "2SV not enrolled",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "google_mfa",
        "provider": "google_workspace",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/google_passwords.py

```python
"""Google Workspace password strength check.

Verifies that all active (non-suspended) users have passwordStrength == "STRONG".
"""


def _list_active_users(service):
    """Fetch all active (non-suspended) users from Google Workspace."""
    users = []
    page_token = None
    while True:
        results = service.users().list(
            customer="my_customer", maxResults=500, pageToken=page_token
        ).execute()
        for user in results.get("users", []):
            if not user.get("suspended", False):
                users.append(user)
        page_token = results.get("nextPageToken")
        if not page_token:
            break
    return users


def run_google_password_checks(service):
    """Check that all active users have STRONG password strength.

    Args:
        service: Google Admin SDK Directory service (already authenticated).

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    try:
        users = _list_active_users(service)
    except Exception as e:
        return {
            "check": "google_passwords",
            "provider": "google_workspace",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "google_workspace/passwords/api",
                "status": "fail",
                "detail": f"Failed to list users: {str(e)}",
            }],
        }

    if not users:
        return {
            "check": "google_passwords",
            "provider": "google_workspace",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    for user in users:
        email = user.get("primaryEmail", "unknown")
        strength = user.get("passwordStrength", "UNKNOWN")

        if strength == "STRONG":
            findings.append({
                "resource": f"google_workspace/user/{email}/password",
                "status": "pass",
                "detail": "Password strength is STRONG",
            })
        else:
            findings.append({
                "resource": f"google_workspace/user/{email}/password",
                "status": "fail",
                "detail": f"Password strength is {strength} (expected STRONG)",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "google_passwords",
        "provider": "google_workspace",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/okta_inactive.py

```python
"""Okta inactive/stale user detection check.

Verifies that no active Okta users have a lastLogin older than 90 days.
Uses async Okta SDK v3 with a sync wrapper.
"""

import asyncio
from datetime import datetime, timezone, timedelta

try:
    from okta.client import Client as OktaClient
except ImportError:
    OktaClient = None


INACTIVE_THRESHOLD_DAYS = 90


def run_okta_inactive_checks(okta_config):
    """Sync wrapper around async Okta inactive user checks.

    Args:
        okta_config: dict with orgUrl and token keys.

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    return asyncio.run(_run_okta_inactive_checks_async(okta_config))


def _parse_okta_datetime(dt_str):
    """Parse Okta's ISO 8601 datetime string to timezone-aware datetime."""
    if not dt_str:
        return None
    try:
        return datetime.fromisoformat(str(dt_str).replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        return None


async def _run_okta_inactive_checks_async(okta_config):
    """Check for active Okta users with no login in > 90 days."""
    findings = []
    try:
        client = OktaClient(okta_config)
        users, _, err = await client.list_users({"filter": 'status eq "ACTIVE"'})
        if err:
            raise Exception(str(err))
    except Exception as e:
        return {
            "check": "okta_inactive",
            "provider": "okta",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "okta/inactive/api",
                "status": "fail",
                "detail": f"Failed to list users: {str(e)}",
            }],
        }

    if not users:
        return {
            "check": "okta_inactive",
            "provider": "okta",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    now = datetime.now(timezone.utc)
    threshold = now - timedelta(days=INACTIVE_THRESHOLD_DAYS)

    for user in users:
        email = user.profile.login if user.profile else user.id
        last_login_str = getattr(user, "last_login", None)
        last_login = _parse_okta_datetime(last_login_str)

        if last_login is None:
            findings.append({
                "resource": f"okta/user/{email}/inactive",
                "status": "fail",
                "detail": "No login recorded (never logged in)",
            })
        elif last_login < threshold:
            days_ago = (now - last_login).days
            findings.append({
                "resource": f"okta/user/{email}/inactive",
                "status": "fail",
                "detail": f"Last login {days_ago} days ago (threshold: {INACTIVE_THRESHOLD_DAYS})",
            })
        else:
            days_ago = (now - last_login).days
            findings.append({
                "resource": f"okta/user/{email}/inactive",
                "status": "pass",
                "detail": f"Last login {days_ago} days ago",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "okta_inactive",
        "provider": "okta",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/okta_mfa.py

```python
"""Okta MFA enrollment check.

Verifies that all active Okta users have at least one MFA factor enrolled.
Uses async Okta SDK v3 with a sync wrapper.
"""

import asyncio

try:
    from okta.client import Client as OktaClient
except ImportError:
    OktaClient = None


def run_okta_mfa_checks(okta_config):
    """Sync wrapper around async Okta MFA checks.

    Args:
        okta_config: dict with orgUrl and token keys.

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    return asyncio.run(_run_okta_mfa_checks_async(okta_config))


async def _run_okta_mfa_checks_async(okta_config):
    """Check that all active Okta users have at least 1 MFA factor enrolled."""
    findings = []
    try:
        client = OktaClient(okta_config)
        users, _, err = await client.list_users({"filter": 'status eq "ACTIVE"'})
        if err:
            raise Exception(str(err))
    except Exception as e:
        return {
            "check": "okta_mfa",
            "provider": "okta",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "okta/mfa/api",
                "status": "fail",
                "detail": f"Failed to list users: {str(e)}",
            }],
        }

    if not users:
        return {
            "check": "okta_mfa",
            "provider": "okta",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    for user in users:
        user_id = user.id
        email = user.profile.login if user.profile else user_id
        try:
            factors, _, factor_err = await client.list_factors(user_id)
            if factor_err:
                factors = []
        except Exception:
            factors = []

        active_factors = [f for f in (factors or []) if getattr(f, "status", "") == "ACTIVE"]

        if active_factors:
            findings.append({
                "resource": f"okta/user/{email}/mfa",
                "status": "pass",
                "detail": f"{len(active_factors)} active MFA factor(s) enrolled",
            })
        else:
            findings.append({
                "resource": f"okta/user/{email}/mfa",
                "status": "fail",
                "detail": "No active MFA factors enrolled",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "okta_mfa",
        "provider": "okta",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/okta_passwords.py

```python
"""Okta password policy compliance check.

Verifies that the Okta password policy meets minimum thresholds:
- minLength >= 12
- history >= 5
- maxAttempts <= 5
- maxAgeDays <= 90

Uses async Okta SDK v3 with a sync wrapper.
"""

import asyncio

try:
    from okta.client import Client as OktaClient
except ImportError:
    OktaClient = None


# Compliance thresholds
MIN_PASSWORD_LENGTH = 12
MIN_HISTORY_COUNT = 5
MAX_LOCKOUT_ATTEMPTS = 5
MAX_AGE_DAYS = 90


def run_okta_password_checks(okta_config):
    """Sync wrapper around async Okta password policy checks.

    Args:
        okta_config: dict with orgUrl and token keys.

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    return asyncio.run(_run_okta_password_checks_async(okta_config))


async def _run_okta_password_checks_async(okta_config):
    """Check Okta password policies against compliance thresholds."""
    findings = []
    try:
        client = OktaClient(okta_config)
        policies, _, err = await client.list_policies({"type": "PASSWORD"})
        if err:
            raise Exception(str(err))
    except Exception as e:
        return {
            "check": "okta_passwords",
            "provider": "okta",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "okta/passwords/api",
                "status": "fail",
                "detail": f"Failed to list password policies: {str(e)}",
            }],
        }

    if not policies:
        return {
            "check": "okta_passwords",
            "provider": "okta",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "okta/passwords/policy",
                "status": "fail",
                "detail": "No password policies found",
            }],
        }

    for policy in policies:
        policy_name = getattr(policy, "name", "unknown")
        settings = getattr(policy, "settings", None)
        if not settings:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}",
                "status": "fail",
                "detail": "Password policy has no settings",
            })
            continue

        password_settings = getattr(settings, "password", None)
        if not password_settings:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}",
                "status": "fail",
                "detail": "Password policy has no password settings",
            })
            continue

        complexity = getattr(password_settings, "complexity", None)
        age = getattr(password_settings, "age", None)
        lockout = getattr(password_settings, "lockout", None)

        # Check minLength
        min_length = getattr(complexity, "min_length", 0) if complexity else 0
        if min_length >= MIN_PASSWORD_LENGTH:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/min_length",
                "status": "pass",
                "detail": f"Minimum password length is {min_length} (>= {MIN_PASSWORD_LENGTH})",
            })
        else:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/min_length",
                "status": "fail",
                "detail": f"Minimum password length is {min_length} (required >= {MIN_PASSWORD_LENGTH})",
            })

        # Check history count
        history_count = getattr(age, "history_count", 0) if age else 0
        if history_count >= MIN_HISTORY_COUNT:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/history",
                "status": "pass",
                "detail": f"Password history count is {history_count} (>= {MIN_HISTORY_COUNT})",
            })
        else:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/history",
                "status": "fail",
                "detail": f"Password history count is {history_count} (required >= {MIN_HISTORY_COUNT})",
            })

        # Check max lockout attempts
        max_attempts = getattr(lockout, "max_attempts", 999) if lockout else 999
        if max_attempts <= MAX_LOCKOUT_ATTEMPTS:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/lockout",
                "status": "pass",
                "detail": f"Max lockout attempts is {max_attempts} (<= {MAX_LOCKOUT_ATTEMPTS})",
            })
        else:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/lockout",
                "status": "fail",
                "detail": f"Max lockout attempts is {max_attempts} (required <= {MAX_LOCKOUT_ATTEMPTS})",
            })

        # Check max age days
        max_age_days = getattr(age, "max_age_days", 999) if age else 999
        if max_age_days <= MAX_AGE_DAYS:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/max_age",
                "status": "pass",
                "detail": f"Max password age is {max_age_days} days (<= {MAX_AGE_DAYS})",
            })
        else:
            findings.append({
                "resource": f"okta/password_policy/{policy_name}/max_age",
                "status": "fail",
                "detail": f"Max password age is {max_age_days} days (required <= {MAX_AGE_DAYS})",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "okta_passwords",
        "provider": "okta",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/okta_sessions.py

```python
"""Okta global session policy check.

Verifies that the Okta sign-on policy enforces:
1. MFA is required (useMfaForFactorEnrollment or conditions include MFA).
2. Session lifetime <= 12 hours (720 minutes).
3. Session idle timeout <= 1 hour (60 minutes).

Uses async Okta SDK v3 with a sync wrapper.
"""

import asyncio

try:
    from okta.client import Client as OktaClient
except ImportError:
    OktaClient = None


# Compliance thresholds (in minutes)
MAX_SESSION_LIFETIME_MINUTES = 720   # 12 hours
MAX_SESSION_IDLE_MINUTES = 60        # 1 hour


def run_okta_session_checks(okta_config):
    """Sync wrapper around async Okta session policy checks.

    Args:
        okta_config: dict with orgUrl and token keys.

    Returns:
        dict with check, provider, status, total, passed, failed, findings.
    """
    return asyncio.run(_run_okta_session_checks_async(okta_config))


async def _run_okta_session_checks_async(okta_config):
    """Check Okta sign-on policies for MFA and session bounds."""
    findings = []
    try:
        client = OktaClient(okta_config)
        policies, _, err = await client.list_policies({"type": "OKTA_SIGN_ON"})
        if err:
            raise Exception(str(err))
    except Exception as e:
        return {
            "check": "okta_sessions",
            "provider": "okta",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "okta/sessions/api",
                "status": "fail",
                "detail": f"Failed to list sign-on policies: {str(e)}",
            }],
        }

    if not policies:
        return {
            "check": "okta_sessions",
            "provider": "okta",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "okta/sessions/policy",
                "status": "fail",
                "detail": "No sign-on policies found",
            }],
        }

    for policy in policies:
        policy_name = getattr(policy, "name", "unknown")
        settings = getattr(policy, "settings", None)

        # Check MFA requirement
        # Okta sign-on policies can require MFA via conditions or settings
        conditions = getattr(policy, "conditions", None)
        people = getattr(conditions, "people", None) if conditions else None

        # Check if policy has MFA requirement in settings
        mfa_required = False
        if settings:
            # Some Okta orgs use maxSessionLifetimeMinutes at the settings level
            max_session = getattr(settings, "maxSessionLifetimeMinutes", None)
            max_idle = getattr(settings, "maxSessionIdleMinutes", None)

            # Check for MFA in conditions
            auth_context = getattr(conditions, "authContext", None) if conditions else None
            if auth_context:
                auth_type = getattr(auth_context, "authType", "")
                if auth_type == "ANY" or auth_type == "MFA":
                    mfa_required = True

            # Also check for useMfaForFactorEnrollment
            if getattr(settings, "useMfaForFactorEnrollment", False):
                mfa_required = True
        else:
            max_session = None
            max_idle = None

        # Finding: MFA requirement
        if mfa_required:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/mfa",
                "status": "pass",
                "detail": "MFA is required for sign-on",
            })
        else:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/mfa",
                "status": "fail",
                "detail": "MFA is not required for sign-on",
            })

        # Finding: Session lifetime
        if max_session is not None and max_session <= MAX_SESSION_LIFETIME_MINUTES:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/lifetime",
                "status": "pass",
                "detail": f"Session lifetime is {max_session} min (<= {MAX_SESSION_LIFETIME_MINUTES})",
            })
        elif max_session is not None:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/lifetime",
                "status": "fail",
                "detail": f"Session lifetime is {max_session} min (required <= {MAX_SESSION_LIFETIME_MINUTES})",
            })
        else:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/lifetime",
                "status": "fail",
                "detail": "Session lifetime not configured (unbounded)",
            })

        # Finding: Session idle timeout
        if max_idle is not None and max_idle <= MAX_SESSION_IDLE_MINUTES:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/idle",
                "status": "pass",
                "detail": f"Session idle timeout is {max_idle} min (<= {MAX_SESSION_IDLE_MINUTES})",
            })
        elif max_idle is not None:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/idle",
                "status": "fail",
                "detail": f"Session idle timeout is {max_idle} min (required <= {MAX_SESSION_IDLE_MINUTES})",
            })
        else:
            findings.append({
                "resource": f"okta/session_policy/{policy_name}/idle",
                "status": "fail",
                "detail": "Session idle timeout not configured (unbounded)",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "okta_sessions",
        "provider": "okta",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/idp-permissions.json

```json
{
  "provider": "idp",
  "title": "Identity Provider Permissions",
  "description": "Required permissions for AuditClaw identity provider compliance scanning",
  "providers": {
    "google_workspace": {
      "title": "Google Workspace",
      "authentication": {
        "method": "Service Account with Domain-Wide Delegation",
        "env_vars": {
          "GOOGLE_WORKSPACE_SA_KEY": "Path to service account JSON key file",
          "GOOGLE_WORKSPACE_ADMIN_EMAIL": "Super admin email for impersonation"
        }
      },
      "setup_steps": [
        "Enable Admin SDK API in Google Cloud Console (APIs & Services -> Library)",
        "Create a service account in IAM & Admin -> Service Accounts",
        "Enable domain-wide delegation on the service account",
        "In Google Admin -> Security -> API controls -> Domain-wide delegation, add the service account client ID",
        "Grant these OAuth scopes to the service account"
      ],
      "oauth_scopes": [
        {
          "scope": "https://www.googleapis.com/auth/admin.directory.user.readonly",
          "reason": "Read user directory: MFA status, login times, password strength"
        },
        {
          "scope": "https://www.googleapis.com/auth/admin.reports.audit.readonly",
          "reason": "Read admin audit reports for security event monitoring"
        }
      ],
      "checks_covered": {
        "google_mfa": "All active users have 2-step verification enrolled and enforced",
        "google_admins": "Super admin count is 2-4, all with 2SV enabled",
        "google_inactive": "No active users with last login > 90 days",
        "google_passwords": "All users have password strength rated STRONG"
      }
    },
    "okta": {
      "title": "Okta",
      "authentication": {
        "method": "API Token (SSWS)",
        "env_vars": {
          "OKTA_ORG_URL": "Okta organization URL (e.g., https://mycompany.okta.com)",
          "OKTA_API_TOKEN": "Okta API token (SSWS format)"
        }
      },
      "setup_steps": [
        "Go to Okta Admin Console -> Security -> API -> Tokens",
        "Click 'Create Token'",
        "Name: auditclaw-scanner",
        "Copy the token value (shown only once)"
      ],
      "required_permissions": [
        {
          "permission": "okta.users.read",
          "reason": "Read user profiles, MFA enrollment status, login activity"
        },
        {
          "permission": "okta.factors.read",
          "reason": "Read MFA factor enrollment for each user"
        },
        {
          "permission": "okta.policies.read",
          "reason": "Read password and session policies"
        }
      ],
      "checks_covered": {
        "okta_mfa": "All active users have at least 1 MFA factor enrolled",
        "okta_passwords": "Password policy: minLength>=12, history>=5, maxAttempts<=5, maxAge<=90",
        "okta_inactive": "No active users with last login > 90 days",
        "okta_sessions": "MFA required per session, session lifetime <= 12h, idle timeout <= 1h"
      },
      "note": "Okta API tokens inherit the permissions of the admin who creates them. Use a read-only admin or Super Admin with care."
    }
  }
}
```

### scripts/idp_evidence.py

```python
#!/usr/bin/env python3
"""IDP Evidence Collection Orchestrator for auditclaw-grc.

Runs identity provider compliance checks (Google Workspace + Okta) and stores
results as evidence in the GRC database.

Usage:
    python3 idp_evidence.py --db-path /path/to/compliance.sqlite --all
    python3 idp_evidence.py --db-path /path/to/compliance.sqlite --provider google
    python3 idp_evidence.py --db-path /path/to/compliance.sqlite --provider okta
    python3 idp_evidence.py --db-path /path/to/compliance.sqlite --checks google_mfa,okta_mfa
    python3 idp_evidence.py --list-checks
"""

import argparse
import json
import os
import sqlite3

DEFAULT_DB_PATH = os.path.expanduser("~/.openclaw/grc/compliance.sqlite")
import subprocess
import sys
from datetime import datetime

# Allow running from skill directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from checks import ALL_CHECKS, GOOGLE_CHECKS, OKTA_CHECKS


# Map check names to relevant compliance control IDs
CONTROL_MAPPINGS = {
    "google_mfa": ["CC6.1", "A.9.4.2", "IA-2", "164.312(d)"],
    "google_admins": ["CC6.1", "CC6.3", "A.9.2.3", "164.312(a)(1)"],
    "google_inactive": ["CC6.2", "CC6.3", "A.9.2.6", "164.312(a)(1)"],
    "google_passwords": ["CC6.1", "A.9.4.3", "164.312(d)"],
    "okta_mfa": ["CC6.1", "A.9.4.2", "IA-2", "164.312(d)"],
    "okta_passwords": ["CC6.1", "A.9.4.3", "164.312(d)"],
    "okta_inactive": ["CC6.2", "CC6.3", "A.9.2.6", "164.312(a)(1)"],
    "okta_sessions": ["CC6.1", "CC6.6", "A.9.4.2", "164.312(d)"],
}


def get_db_query_path():
    """Find the db_query.py script from the auditclaw-grc skill."""
    candidates = [
        os.path.expanduser("~/.openclaw/skills/auditclaw-grc/scripts/db_query.py"),
        os.path.join(SCRIPT_DIR, "..", "..", "auditclaw-grc", "scripts", "db_query.py"),
    ]
    for path in candidates:
        if os.path.exists(path):
            return os.path.abspath(path)
    return None


def store_evidence(db_path, check_name, result):
    """Store check results as evidence in the GRC database."""
    db_query = get_db_query_path()
    if not db_query:
        return _store_evidence_direct(db_path, check_name, result)

    controls = CONTROL_MAPPINGS.get(check_name, [])
    control_id = controls[0] if controls else "CC6.1"

    cmd = [
        sys.executable, db_query,
        "--db-path", db_path,
        "--action", "add-evidence",
        "--control-id", control_id,
        "--type", "automated",
        "--source", "idp",
        "--description", f"IDP {check_name} check: {result['passed']}/{result['total']} passed",
        "--file-content", json.dumps(result, default=str),
    ]

    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        return _store_evidence_direct(db_path, check_name, result)

    try:
        return json.loads(proc.stdout)
    except (json.JSONDecodeError, ValueError):
        return {"status": "stored", "method": "db_query"}


def _store_evidence_direct(db_path, check_name, result):
    """Direct DB insert fallback if db_query.py not available."""
    conn = sqlite3.connect(db_path, timeout=10)
    try:
        conn.row_factory = sqlite3.Row
        controls = CONTROL_MAPPINGS.get(check_name, [])
        control_id = controls[0] if controls else "CC6.1"
        title = f"IDP {check_name} check"
        desc = f"IDP {check_name} check: {result['passed']}/{result['total']} passed"
        now = datetime.now().isoformat(timespec="seconds")
        conn.execute(
            """INSERT INTO evidence (title, control_id, type, description, source, file_content, uploaded_at)
               VALUES (?, ?, 'automated', ?, 'idp', ?, ?)""",
            (title, control_id, desc, json.dumps(result, default=str), now)
        )
        conn.commit()
        return {"status": "stored", "method": "direct"}
    finally:
        conn.close()


def update_integration_status(db_path, status, error_msg=None):
    """Update the IDP integration record after a sweep."""
    conn = sqlite3.connect(db_path, timeout=10)
    try:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT id FROM integrations WHERE provider = 'idp' LIMIT 1").fetchone()
        if row:
            now = datetime.now().isoformat(timespec="seconds")
            if error_msg:
                conn.execute(
                    "UPDATE integrations SET status = ?, last_sync = ?, last_error = ?, error_count = error_count + 1, updated_at = ? WHERE id = ?",
                    (status, now, error_msg, now, row["id"])
                )
            else:
                conn.execute(
                    "UPDATE integrations SET status = ?, last_sync = ?, last_error = NULL, updated_at = ? WHERE id = ?",
                    (status, now, now, row["id"])
                )
            conn.commit()
    finally:
        conn.close()


def _google_configured():
    """Check if Google Workspace env vars are set."""
    return bool(
        os.environ.get("GOOGLE_WORKSPACE_SA_KEY")
        and os.environ.get("GOOGLE_WORKSPACE_ADMIN_EMAIL")
    )


def _okta_configured():
    """Check if Okta env vars are set."""
    return bool(
        os.environ.get("OKTA_ORG_URL")
        and os.environ.get("OKTA_API_TOKEN")
    )


def _build_google_service():
    """Build the Google Admin SDK Directory service with delegated credentials."""
    from google.oauth2 import service_account
    from googleapiclient.discovery import build

    SCOPES = ["https://www.googleapis.com/auth/admin.directory.user.readonly"]
    creds = service_account.Credentials.from_service_account_file(
        os.environ["GOOGLE_WORKSPACE_SA_KEY"], scopes=SCOPES
    )
    delegated = creds.with_subject(os.environ["GOOGLE_WORKSPACE_ADMIN_EMAIL"])
    return build("admin", "directory_v1", credentials=delegated)


def _build_okta_config():
    """Build the Okta client configuration dict."""
    return {
        "orgUrl": os.environ["OKTA_ORG_URL"],
        "token": os.environ["OKTA_API_TOKEN"],
    }


def run_sweep(db_path, check_names, provider="all"):
    """Run specified checks and store results."""
    results = []
    total_passed = 0
    total_failed = 0
    errors = []
    skipped = []

    update_integration_status(db_path, "syncing")

    # Build clients only when needed
    google_service = None
    okta_config = None

    google_needed = any(c in GOOGLE_CHECKS for c in check_names)
    okta_needed = any(c in OKTA_CHECKS for c in check_names)

    if google_needed:
        if _google_configured():
            try:
                google_service = _build_google_service()
            except Exception as e:
                errors.append(f"Google Workspace auth failed: {str(e)}")
        else:
            skipped.append("Google Workspace checks skipped (env vars not set)")

    if okta_needed:
        if _okta_configured():
            try:
                okta_config = _build_okta_config()
            except Exception as e:
                errors.append(f"Okta auth failed: {str(e)}")
        else:
            skipped.append("Okta checks skipped (env vars not set)")

    for check_name in check_names:
        if check_name not in ALL_CHECKS:
            errors.append(f"Unknown check: {check_name}")
            continue

        # Skip checks for unconfigured providers
        if check_name in GOOGLE_CHECKS and google_service is None:
            continue
        if check_name in OKTA_CHECKS and okta_config is None:
            continue

        check_fn = ALL_CHECKS[check_name]
        try:
            if check_name in GOOGLE_CHECKS:
                result = check_fn(google_service)
            else:
                result = check_fn(okta_config)

            total_passed += result.get("passed", 0)
            total_failed += result.get("failed", 0)

            # Store as evidence
            store_evidence(db_path, check_name, result)

            results.append({
                "check": check_name,
                "status": result["status"],
                "passed": result.get("passed", 0),
                "failed": result.get("failed", 0),
                "total": result.get("total", 0),
            })
        except Exception as e:
            errors.append(f"{check_name}: {str(e)}")
            results.append({
                "check": check_name,
                "status": "error",
                "error": str(e),
            })

    overall_status = "pass" if total_failed == 0 and not errors else "fail"

    if errors:
        update_integration_status(db_path, "error", "; ".join(errors))
    else:
        update_integration_status(db_path, "active")

    output = {
        "status": "ok",
        "sweep_status": overall_status,
        "checks_run": len(results),
        "total_findings": total_passed + total_failed,
        "total_passed": total_passed,
        "total_failed": total_failed,
        "skipped": skipped,
        "errors": errors,
        "results": results,
    }

    print(json.dumps(output, indent=2, default=str))
    return output


def test_connection():
    """Test identity provider connectivity for configured providers."""
    results = []
    passed = 0
    failed = 0
    providers_tested = []

    # Test Google Workspace
    if _google_configured():
        providers_tested.append("google_workspace")
        try:
            service = _build_google_service()
            # Try listing 1 user to verify access
            resp = service.users().list(domain="primary", maxResults=1).execute()
            user_count = resp.get("totalUsers", "unknown")
            results.append({"service": "Google Workspace Auth", "status": "ok", "detail": "credentials valid"})
            results.append({"service": "Google Admin SDK", "status": "ok", "detail": f"accessible ({user_count} users in directory)"})
            passed += 2
        except Exception as e:
            results.append({"service": "Google Workspace", "status": "error", "detail": str(e)[:200]})
            failed += 1
    else:
        results.append({
            "service": "Google Workspace",
            "status": "not_configured",
            "detail": "Set GOOGLE_WORKSPACE_SA_KEY and GOOGLE_WORKSPACE_ADMIN_EMAIL to enable."
        })

    # Test Okta
    if _okta_configured():
        providers_tested.append("okta")
        try:
            import requests
            org_url = os.environ["OKTA_ORG_URL"].rstrip("/")
            if not org_url.startswith("https://"):
                print(json.dumps({"status": "error", "message": "OKTA_ORG_URL must use HTTPS"}))
                sys.exit(1)
            token = os.environ["OKTA_API_TOKEN"]
            headers = {"Authorization": f"SSWS {token}", "Accept": "application/json"}
            # Test user endpoint
            resp = requests.get(f"{org_url}/api/v1/users?limit=1", headers=headers, timeout=10)
            if resp.status_code == 200:
                results.append({"service": "Okta Auth", "status": "ok", "detail": "credentials valid"})
                results.append({"service": "Okta Users API", "status": "ok", "detail": "accessible"})
                passed += 2
            elif resp.status_code == 401:
                results.append({"service": "Okta", "status": "denied", "detail": "Token invalid or expired"})
                failed += 1
            else:
                results.append({"service": "Okta", "status": "error", "detail": f"HTTP {resp.status_code}: {resp.text[:200]}"})
                failed += 1
        except ImportError:
            results.append({"service": "Okta", "status": "error", "detail": "requests not installed. Run: pip install requests"})
            failed += 1
        except Exception as e:
            results.append({"service": "Okta", "status": "error", "detail": str(e)[:200]})
            failed += 1
    else:
        results.append({
            "service": "Okta",
            "status": "not_configured",
            "detail": "Set OKTA_ORG_URL and OKTA_API_TOKEN to enable."
        })

    output = {
        "status": "ok",
        "provider": "idp",
        "providers_tested": providers_tested,
        "total_checks": len(results),
        "accessible": passed,
        "denied": failed,
        "all_passed": failed == 0,
        "results": results,
    }
    print(json.dumps(output, indent=2, default=str))
    return output


def main():
    parser = argparse.ArgumentParser(description="IDP Evidence Collection for auditclaw-grc")
    parser.add_argument("--db-path", default=DEFAULT_DB_PATH, help="Path to GRC compliance.sqlite database")
    parser.add_argument("--all", action="store_true", help="Run all checks for configured providers")
    parser.add_argument("--checks", help="Comma-separated list of checks to run")
    parser.add_argument("--provider", choices=["google", "okta", "all"], default="all",
                        help="Provider to run checks for (default: all)")
    parser.add_argument("--list-checks", action="store_true", help="List available checks")
    parser.add_argument("--test-connection", action="store_true", help="Test IDP connectivity")

    args = parser.parse_args()

    if args.list_checks:
        print(json.dumps({
            "checks": list(ALL_CHECKS.keys()),
            "google_checks": list(GOOGLE_CHECKS),
            "okta_checks": list(OKTA_CHECKS),
        }))
        return

    if args.test_connection:
        test_connection()
        return

    if args.all:
        if args.provider == "google":
            check_names = list(GOOGLE_CHECKS)
        elif args.provider == "okta":
            check_names = list(OKTA_CHECKS)
        else:
            check_names = list(ALL_CHECKS.keys())
    elif args.checks:
        check_names = [c.strip() for c in args.checks.split(",")]
    else:
        parser.error("Specify --all or --checks <list>")
        return

    run_sweep(args.db_path, check_names, provider=args.provider)


if __name__ == "__main__":
    main()
```

### scripts/requirements.txt

```text
google-api-python-client==2.190.0
google-auth==2.48.0
google-auth-httplib2==0.3.0
requests==2.31.0
```

