---
name: whoop
description: Access WHOOP fitness tracker data via API, including recovery scores, sleep metrics, workout stats, daily strain, and body measurements. Use when the user asks about their WHOOP data, fitness metrics, recovery status, sleep quality, workout performance, or wants to track health trends.
---

# WHOOP API

Retrieve and analyze fitness data from WHOOP wearables via the official REST API.

## Usage Snippet
```bash
# Install (if using Clawdhub)
clawdhub install whoop-tracker

# From the skill root:
python3 scripts/get_recovery.py --today
python3 scripts/get_sleep.py --last
python3 scripts/get_workouts.py --days 7
python3 scripts/get_profile.py
```

## Prerequisites

- Python 3.7+
- `requests` library: `pip3 install requests`  
  (or run `bash scripts/install.sh`)

## Quick Start

### 1. Register Application
- Go to https://developer.whoop.com
- Create a new app and note your `client_id` and `client_secret`
- Set redirect URI (e.g., `http://localhost:8080/callback`)

### 2. Save Credentials
```bash
mkdir -p ~/.whoop
cat > ~/.whoop/credentials.json <<EOF
{
  "client_id": "YOUR_CLIENT_ID",
  "client_secret": "YOUR_CLIENT_SECRET"
}
EOF
chmod 600 ~/.whoop/credentials.json
```

### 3. Authorize (see [references/oauth.md](references/oauth.md) for full guide)
- Open the authorization URL in browser
- User grants permissions → redirected with code
- Exchange code for tokens via `WhoopClient.authenticate(code, redirect_uri)`

### 4. Fetch Data
All scripts are run from the skill root directory:

```bash
# Today's recovery
python3 scripts/get_recovery.py --today

# Last night's sleep
python3 scripts/get_sleep.py --last

# Recent workouts
python3 scripts/get_workouts.py --days 7

# User profile
python3 scripts/get_profile.py
```

## Core Data Types

### Recovery
- **Recovery Score** (0-100): Readiness for strain
- **HRV (RMSSD)**: Heart rate variability in milliseconds
- **Resting Heart Rate**: Morning baseline HR
- **SPO2**: Blood oxygen percentage
- **Skin Temperature**: Deviation from baseline in °C

### Sleep
- **Performance %**: How well you slept vs. your sleep need
- **Duration**: Total time in bed and per stage (REM, SWS, light, awake)
- **Efficiency %**: Time asleep / time in bed
- **Consistency %**: How consistent your sleep schedule is
- **Respiratory Rate**: Breaths per minute
- **Sleep Needed/Debt**: Baseline need and accumulated debt

### Cycle (Daily Strain)
- **Strain Score**: Cardiovascular load (0-21 scale)
- **Kilojoules**: Energy expenditure
- **Average/Max Heart Rate**: Daily HR metrics

### Workout
- **Strain**: Activity-specific strain score
- **Sport**: Activity type (running, cycling, etc.)
- **Heart Rate Zones**: Time spent in each of 6 zones
- **Distance/Altitude**: GPS metrics (if available)

## API Endpoints

Base URL: `https://api.prod.whoop.com`

See [references/api-reference.md](references/api-reference.md) for full endpoint documentation with response schemas.

**User Profile:**
- `GET /v1/user/profile/basic` — Name, email
- `GET /v1/user/body_measurement` — Height, weight, max HR

**Recovery:**
- `GET /v1/recovery` — All recovery data (paginated)
- `GET /v1/cycle/{cycleId}/recovery` — Recovery for specific cycle

**Sleep:**
- `GET /v1/sleep` — All sleep records (paginated)
- `GET /v1/sleep/{sleepId}` — Specific sleep by ID
- `GET /v1/cycle/{cycleId}/sleep` — Sleep for specific cycle

**Cycle:**
- `GET /v1/cycle` — All physiological cycles (paginated)
- `GET /v1/cycle/{cycleId}` — Specific cycle by ID

**Workout:**
- `GET /v1/workout` — All workouts (paginated)
- `GET /v1/workout/{workoutId}` — Specific workout by ID

All collection endpoints support `start`, `end` (ISO 8601), `limit` (max 25), and `nextToken` (pagination cursor).

## Required OAuth Scopes

- `read:profile` — User name and email
- `read:body_measurement` — Height, weight, max HR
- `read:recovery` — Recovery scores and HRV
- `read:sleep` — Sleep metrics and stages
- `read:cycles` — Daily strain data
- `read:workout` — Activity and workout data

## Scripts

### `scripts/whoop_client.py`
Core API client. Features:
- OAuth token storage and auto-refresh
- Token expiry tracking (proactive refresh)
- Rate limit handling (429 with retry)
- Automatic pagination iterators (`iter_recovery`, `iter_sleep`, `iter_cycles`, `iter_workouts`)

### `scripts/get_recovery.py`
```bash
python3 scripts/get_recovery.py --today              # Today's recovery
python3 scripts/get_recovery.py --days 7             # Past week
python3 scripts/get_recovery.py --start 2026-01-20   # From date
python3 scripts/get_recovery.py --json               # Raw JSON output
```

### `scripts/get_sleep.py`
```bash
python3 scripts/get_sleep.py --last       # Last night
python3 scripts/get_sleep.py --days 7     # Past week
python3 scripts/get_sleep.py --json       # Raw JSON output
```

### `scripts/get_workouts.py`
```bash
python3 scripts/get_workouts.py --days 7             # Past week
python3 scripts/get_workouts.py --sport running       # Filter by sport
python3 scripts/get_workouts.py --json                # Raw JSON output
```

### `scripts/get_profile.py`
```bash
python3 scripts/get_profile.py            # Profile + body measurements
python3 scripts/get_profile.py --json     # Raw JSON output
```

### `scripts/install.sh`
```bash
bash scripts/install.sh                   # Install pip dependencies + setup guide
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'requests'"
Install dependencies: `pip3 install requests` or `bash scripts/install.sh`

### "Credentials not found at ~/.whoop/credentials.json"
Create the file with your OAuth client_id and client_secret (see Quick Start step 2).

### "Not authenticated"
Complete the OAuth authorization flow (see [references/oauth.md](references/oauth.md)).

### "401 Unauthorized" after token refresh fails
Your refresh token has expired. Re-authorize from the authorization URL.

### "429 Too Many Requests"
Rate limit hit. The client automatically retries after the `Retry-After` period.

### Empty results
Check your date range — use `--days 7` or wider range. Ensure your OAuth scopes include the data type you're requesting.

## References

- [references/oauth.md](references/oauth.md) — OAuth setup, token management, authorization flow
- [references/api-reference.md](references/api-reference.md) — Complete API endpoint documentation with response schemas

## [Additional Markdown]

### AUDIT.md

# WHOOP Skill Audit Report
**Auditor:** Eva (Claude Opus 4.5)  
**Date:** 2026-01-27  
**Skill Version:** 1.0 (Initial)

## Executive Summary

The WHOOP skill provides a solid foundation for accessing WHOOP API data, with comprehensive API coverage and well-structured documentation. However, there are **12 critical bugs** and **15 improvement areas** that must be addressed before production use.

**Risk Level:** 🔴 **HIGH** - Multiple bugs will cause immediate failures on first use.

---

## Critical Issues (Must Fix)

### 1. Python Import Bugs ❌ BLOCKER
**Location:** All scripts (`get_*.py`)  
**Issue:** Scripts use `from whoop_client import WhoopClient` without proper module path setup.

**Current:**
```python
from whoop_client import WhoopClient  # Will fail with ModuleNotFoundError
```

**Fix Required:**
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from whoop_client import WhoopClient
```

**Impact:** All CLI scripts will crash immediately with `ModuleNotFoundError`.

---

### 2. Escape Sequence Bugs ❌ BLOCKER
**Location:** 
- `whoop_client.py` line 23
- `get_recovery.py` line 58
- `get_sleep.py` line 76
- Similar issues in other scripts

**Issue:** Using `\\n` instead of `\n` causes literal backslash-n to print.

**Examples:**
```python
# WRONG (line 23 in whoop_client.py)
f"Credentials not found at {CREDENTIALS_PATH}\\n"

# CORRECT
f"Credentials not found at {CREDENTIALS_PATH}\n"
```

**Impact:** Ugly output formatting, unprofessional UX.

---

### 3. Missing `requests` Dependency ❌ BLOCKER
**Location:** `whoop_client.py`  
**Issue:** Uses `requests` library without error handling or installation instructions.

**Required Additions:**
1. Add to SKILL.md:
   ```markdown
   ## Prerequisites
   - Python 3.7+
   - `requests` library: `pip3 install requests`
   ```

2. Add import error handling:
   ```python
   try:
       import requests
   except ImportError:
       print("Error: requests library not found. Install with: pip3 install requests")
       sys.exit(1)
   ```

**Impact:** Scripts will crash with cryptic `ModuleNotFoundError: No module named 'requests'`.

---

### 4. OAuth `redirect_uri` Missing ❌ CRITICAL
**Location:** `whoop_client.py` line 64-71  
**Issue:** OAuth token exchange is missing `redirect_uri` parameter.

**Problem:** OAuth 2.0 spec requires `redirect_uri` in token exchange if it was used in authorization URL. WHOOP API will reject requests without it.

**Fix:**
```python
def authenticate(self, authorization_code: str, redirect_uri: str):
    """
    Exchange authorization code for access token.
    
    Args:
        authorization_code: Code from OAuth redirect
        redirect_uri: Must match the redirect_uri used in authorization URL
    """
    creds = self._load_credentials()
    response = requests.post(
        f"{self.base_url}/oauth/oauth2/token",
        data={
            "grant_type": "authorization_code",
            "code": authorization_code,
            "client_id": creds["client_id"],
            "client_secret": creds["client_secret"],
            "redirect_uri": redirect_uri  # ADD THIS
        }
    )
```

**Impact:** OAuth authentication will fail with 400 Bad Request.

---

### 5. No Error Handling in Scripts ⚠️ HIGH
**Location:** All `get_*.py` scripts  
**Issue:** No try/except blocks for API calls, file I/O, or network errors.

**Example Fix:**
```python
def main():
    try:
        client = WhoopClient()
        response = client.get_recovery_collection(start=start, end=end, limit=args.limit)
        # ... rest of code
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Run setup first. See references/oauth.md")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
```

**Impact:** Users get cryptic stack traces instead of helpful error messages.

---

### 6. Script Path Confusion 🟡 MEDIUM
**Location:** SKILL.md lines 19-21, 126-141  
**Issue:** Script paths are inconsistent and unclear.

**Current (ambiguous):**
```bash
python3 scripts/get_recovery.py --today
```

**Should be:**
```bash
# From skill root:
python3 scripts/get_recovery.py --today

# Or from anywhere:
python3 /path/to/whoop/scripts/get_recovery.py --today
```

**Fix:** Add clarification in SKILL.md Quick Start section.

---

### 7. Missing OAuth Workflow in SKILL.md 🟡 MEDIUM
**Location:** SKILL.md  
**Issue:** Quick Start says "Setup OAuth" but doesn't explain the multi-step process.

**Current (incomplete):**
```markdown
1. **Setup OAuth** (first time only):
   - Register app at https://developer.whoop.com
   - Get client_id and client_secret
   - Store in `~/.whoop/credentials.json`
```

**Should Include:**
```markdown
1. **Register Application**:
   - Go to https://developer.whoop.com
   - Create new app, get `client_id` and `client_secret`
   - Set redirect URI (e.g., `http://localhost:8080/callback`)

2. **Save Credentials**:
   ```bash
   mkdir -p ~/.whoop
   cat > ~/.whoop/credentials.json <<EOF
   {
     "client_id": "YOUR_CLIENT_ID",
     "client_secret": "YOUR_CLIENT_SECRET"
   }
   EOF
   ```

3. **Authorize User** (see references/oauth.md for full guide):
   - Direct user to authorization URL
   - User grants permissions
   - Exchange authorization code for tokens
```

**Impact:** First-time users will be confused and unable to complete setup.

---

## Improvement Areas

### 8. No __init__.py for Package Structure 🟡 MEDIUM
**Location:** `whoop/scripts/`  
**Issue:** Scripts directory is not a proper Python package.

**Recommendation:** Add `scripts/__init__.py` (can be empty) to make imports cleaner.

---

### 9. Token Expiry Not Tracked 🟡 MEDIUM
**Location:** `whoop_client.py`  
**Issue:** Tokens include `expires_in` but it's not stored or checked.

**Enhancement:**
```python
def _save_token(self, access_token: str, refresh_token: Optional[str] = None, expires_in: int = 3600):
    data = {
        "access_token": access_token,
        "refresh_token": refresh_token or self.refresh_token,
        "updated_at": datetime.utcnow().isoformat(),
        "expires_at": (datetime.utcnow() + timedelta(seconds=expires_in)).isoformat()
    }
```

---

### 10. No Pagination Helper 🟡 MEDIUM
**Location:** `whoop_client.py`  
**Issue:** Users have to manually handle `next_token` pagination.

**Enhancement:** Add pagination iterator:
```python
def get_all_recovery(self, start=None, end=None):
    """Generator that automatically handles pagination."""
    next_token = None
    while True:
        response = self.get_recovery_collection(start, end, next_token=next_token)
        for record in response.get("records", []):
            yield record
        next_token = response.get("next_token")
        if not next_token:
            break
```

---

### 11. Missing Type Checking 🟢 LOW
**Location:** All scripts  
**Issue:** No runtime validation of API response structure.

**Enhancement:** Add basic type checks:
```python
if not isinstance(response.get("records"), list):
    raise ValueError("Invalid API response: 'records' missing or not a list")
```

---

### 12. No CLI Install Script 🟢 LOW
**Location:** Skill root  
**Enhancement:** Add `install.sh`:
```bash
#!/bin/bash
pip3 install requests
mkdir -p ~/.whoop
echo "WHOOP skill dependencies installed."
echo "Next: Set up OAuth credentials (see references/oauth.md)"
```

---

### 13. Hard-Coded Timezone Handling 🟢 LOW
**Location:** All scripts  
**Issue:** Uses `datetime.utcnow()` but WHOOP API returns timezone-aware strings.

**Recommendation:** Use `datetime.now(timezone.utc)` or add timezone awareness.

---

### 14. Missing Validation for Required Fields 🟡 MEDIUM
**Location:** `whoop_client.py`  
**Issue:** No validation that credentials.json has required fields.

**Enhancement:**
```python
def _load_credentials(self):
    # ... existing code ...
    creds = json.load(f)
    if "client_id" not in creds or "client_secret" not in creds:
        raise ValueError("credentials.json missing required fields: client_id, client_secret")
    return creds
```

---

### 15. No Rate Limiting Handling 🟡 MEDIUM
**Location:** `whoop_client.py`  
**Issue:** No handling for 429 Too Many Requests.

**Enhancement:**
```python
if response.status_code == 429:
    retry_after = int(response.headers.get("Retry-After", 60))
    print(f"Rate limited. Retrying in {retry_after} seconds...")
    time.sleep(retry_after)
    # Retry the request
```

---

## Documentation Issues

### 16. References Not Linked from Quick Start 🟢 LOW
**Issue:** Quick Start mentions OAuth but doesn't link to `references/oauth.md` until later.

**Fix:** Add link in step 1:
```markdown
1. **Setup OAuth** (see [references/oauth.md](references/oauth.md) for detailed guide):
```

---

### 17. Missing Troubleshooting Section 🟡 MEDIUM
**Location:** SKILL.md  
**Enhancement:** Add common errors and solutions:
```markdown
## Troubleshooting

### "ModuleNotFoundError: No module named 'requests'"
Install dependencies: `pip3 install requests`

### "Credentials not found at ~/.whoop/credentials.json"
Run OAuth setup (see references/oauth.md)

### "401 Unauthorized"
Your token expired. Re-run authorization flow.
```

---

### 18. No Example Output in Scripts Section 🟢 LOW
**Location:** SKILL.md lines 126-141  
**Enhancement:** Show expected output for each script.

---

## Skill Structure Analysis

### ✅ Strengths
1. **Comprehensive API Coverage**: All major endpoints documented
2. **Good Separation**: Scripts, references properly organized
3. **Clear Documentation**: API reference is thorough
4. **Practical Scripts**: CLI tools cover common use cases
5. **OAuth Guide**: Well-structured authentication flow documentation

### ❌ Weaknesses
1. **No Testing**: Scripts haven't been tested end-to-end
2. **Missing Prerequisites**: Python version, dependency installation not documented
3. **No Error Handling**: Will crash on first error
4. **Import Issues**: Scripts won't run without fixes
5. **Incomplete Setup Guide**: OAuth workflow is split across files

---

## Priority Fixes (Ordered by Impact)

### P0 - BLOCKER (Must fix before first use)
1. Fix Python imports in all scripts (#1)
2. Fix escape sequences (#2)
3. Add `requests` dependency documentation (#3)
4. Fix OAuth `redirect_uri` parameter (#4)

### P1 - HIGH (Fix before user-facing release)
5. Add error handling to all scripts (#5)
6. Clarify script paths in SKILL.md (#6)
7. Complete OAuth workflow in Quick Start (#7)
8. Add required field validation (#14)

### P2 - MEDIUM (Quality improvements)
9. Add `__init__.py` for proper package structure (#8)
10. Track token expiry (#9)
11. Add pagination helper (#10)
12. Add Troubleshooting section (#17)
13. Add rate limiting handling (#15)

### P3 - LOW (Nice to have)
14. Add type checking (#11)
15. Add install script (#12)
16. Improve timezone handling (#13)
17. Link references from Quick Start (#16)
18. Add example output to scripts section (#18)

---

## Testing Recommendations

Before marking this skill as production-ready:

1. **Test OAuth Flow End-to-End**:
   - Register test app on WHOOP developer portal
   - Complete authorization flow
   - Verify token refresh works

2. **Test All Scripts**:
   - Run each `get_*.py` script with various arguments
   - Verify output formatting
   - Test error cases (no credentials, invalid token, network error)

3. **Test Edge Cases**:
   - Empty API responses
   - Pagination with large datasets
   - Rate limiting behavior
   - Token expiry and refresh

4. **Validate API Responses**:
   - Confirm actual WHOOP API responses match documented structure
   - Test with real WHOOP account data

---

## Recommended Next Steps

1. **Immediate (Today)**:
   - Fix all P0 blockers (#1-4)
   - Test basic OAuth + data retrieval flow

2. **Short-term (This Week)**:
   - Fix all P1 issues (#5-8)
   - Add error handling and validation
   - Write and test install/setup guide

3. **Medium-term (Next Sprint)**:
   - Implement P2 improvements (#9-13)
   - Add comprehensive error handling
   - Create end-to-end test suite

4. **Long-term (Future Enhancement)**:
   - Add P3 nice-to-haves (#14-18)
   - Consider webhook support for real-time data
   - Add data visualization helpers
   - Create integration examples

---

## Conclusion

The WHOOP skill demonstrates good architecture and comprehensive coverage of the WHOOP API. However, **it cannot be used in its current state** due to critical import and OAuth bugs.

**Estimated fix time:**
- P0 fixes: 1-2 hours
- P1 fixes: 2-3 hours  
- P2 improvements: 4-6 hours
- P3 enhancements: 2-4 hours

**Total: 9-15 hours to production-ready state**

Once P0 and P1 issues are resolved, this will be a high-quality, production-ready skill.

### references/api-reference.md

# WHOOP API Reference

Base URL: `https://api.prod.whoop.com`

All endpoints require an `Authorization: Bearer {access_token}` header.

## User Endpoints

### GET /v1/user/profile/basic
Get basic user profile information.

**Scope**: `read:profile`

**Response**:
```json
{
  "user_id": 10129,
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Smith"
}
```

### GET /v1/user/body_measurement
Get user body measurements.

**Scope**: `read:body_measurement`

**Response**:
```json
{
  "height_meter": 1.8288,
  "weight_kilogram": 90.7185,
  "max_heart_rate": 200
}
```

## Recovery Endpoints

### GET /v1/recovery
Get all recovery records (paginated).

**Scope**: `read:recovery`

**Query Parameters**:
- `start` (string, ISO 8601): Filter by start time (inclusive)
- `end` (string, ISO 8601): Filter by end time (exclusive)
- `limit` (integer, max 25): Records per page
- `nextToken` (string): Pagination cursor

**Response**:
```json
{
  "records": [
    {
      "cycle_id": 93845,
      "sleep_id": "123e4567-e89b-12d3-a456-426614174000",
      "user_id": 10129,
      "created_at": "2022-04-24T11:25:44.774Z",
      "updated_at": "2022-04-24T14:25:44.774Z",
      "score_state": "SCORED",
      "score": {
        "user_calibrating": false,
        "recovery_score": 44,
        "resting_heart_rate": 64,
        "hrv_rmssd_milli": 31.813562,
        "spo2_percentage": 95.6875,
        "skin_temp_celsius": 33.7
      }
    }
  ],
  "next_token": "MTIzOjEyMzEyMw"
}
```

**Score Fields**:
- `recovery_score`: 0-100 readiness score
- `resting_heart_rate`: Morning baseline HR in bpm
- `hrv_rmssd_milli`: Heart rate variability in milliseconds
- `spo2_percentage`: Blood oxygen percentage
- `skin_temp_celsius`: Skin temperature deviation from baseline
- `user_calibrating`: Whether user is in calibration period

### GET /v1/cycle/{cycleId}/recovery
Get recovery for a specific cycle.

**Scope**: `read:recovery`

**Response**: Same as single record from collection endpoint.

## Sleep Endpoints

### GET /v1/sleep
Get all sleep records (paginated).

**Scope**: `read:sleep`

**Query Parameters**: Same as recovery endpoint.

**Response**:
```json
{
  "records": [
    {
      "id": "ecfc6a15-4661-442f-a9a4-f160dd7afae8",
      "cycle_id": 93845,
      "user_id": 10129,
      "created_at": "2022-04-24T11:25:44.774Z",
      "updated_at": "2022-04-24T14:25:44.774Z",
      "start": "2022-04-24T02:25:44.774Z",
      "end": "2022-04-24T10:25:44.774Z",
      "timezone_offset": "-05:00",
      "nap": false,
      "score_state": "SCORED",
      "score": {
        "stage_summary": {
          "total_in_bed_time_milli": 30272735,
          "total_awake_time_milli": 1403507,
          "total_light_sleep_time_milli": 14905851,
          "total_slow_wave_sleep_time_milli": 6630370,
          "total_rem_sleep_time_milli": 5879573,
          "sleep_cycle_count": 3,
          "disturbance_count": 12
        },
        "sleep_needed": {
          "baseline_milli": 27395716,
          "need_from_sleep_debt_milli": 352230,
          "need_from_recent_strain_milli": 208595,
          "need_from_recent_nap_milli": -12312
        },
        "respiratory_rate": 16.11328125,
        "sleep_performance_percentage": 98,
        "sleep_consistency_percentage": 90,
        "sleep_efficiency_percentage": 91.69533848
      }
    }
  ],
  "next_token": "MTIzOjEyMzEyMw"
}
```

**Score Fields**:
- `stage_summary`: Time spent in each sleep stage (milliseconds)
  - `total_in_bed_time_milli`: Total time in bed
  - `total_awake_time_milli`: Time awake
  - `total_light_sleep_time_milli`: Light sleep duration
  - `total_slow_wave_sleep_time_milli`: Deep/SWS duration
  - `total_rem_sleep_time_milli`: REM sleep duration
  - `sleep_cycle_count`: Number of sleep cycles
  - `disturbance_count`: Wake-ups or disturbances
- `sleep_needed`: Sleep debt calculation (milliseconds)
- `respiratory_rate`: Breaths per minute
- `sleep_performance_percentage`: How well you met your sleep need (0-100)
- `sleep_consistency_percentage`: How consistent your sleep schedule is (0-100)
- `sleep_efficiency_percentage`: Time asleep / time in bed (0-100)

### GET /v1/sleep/{sleepId}
Get specific sleep record by ID.

**Scope**: `read:sleep`

**Response**: Same as single record from collection endpoint.

### GET /v1/cycle/{cycleId}/sleep
Get sleep for a specific cycle.

**Scope**: `read:sleep`

**Response**: Same as single record from collection endpoint.

## Cycle Endpoints

### GET /v1/cycle
Get all physiological cycles (paginated).

**Scope**: `read:cycles`

**Query Parameters**: Same as recovery endpoint.

**Response**:
```json
{
  "records": [
    {
      "id": 93845,
      "user_id": 10129,
      "created_at": "2022-04-24T11:25:44.774Z",
      "updated_at": "2022-04-24T14:25:44.774Z",
      "start": "2022-04-24T02:25:44.774Z",
      "end": "2022-04-24T10:25:44.774Z",
      "timezone_offset": "-05:00",
      "score_state": "SCORED",
      "score": {
        "strain": 5.2951527,
        "kilojoule": 8288.297,
        "average_heart_rate": 68,
        "max_heart_rate": 141
      }
    }
  ],
  "next_token": "MTIzOjEyMzEyMw"
}
```

**Score Fields**:
- `strain`: Daily strain score (0-21 scale)
- `kilojoule`: Energy expenditure in kilojoules
- `average_heart_rate`: Average HR during cycle (bpm)
- `max_heart_rate`: Peak HR during cycle (bpm)

**Note**: A "cycle" is WHOOP's physiological day, typically starting when you wake up and ending when you go to sleep.

### GET /v1/cycle/{cycleId}
Get specific cycle by ID.

**Scope**: `read:cycles`

**Response**: Same as single record from collection endpoint.

## Workout Endpoints

### GET /v1/workout
Get all workouts (paginated).

**Scope**: `read:workout`

**Query Parameters**: Same as recovery endpoint.

**Response**:
```json
{
  "records": [
    {
      "id": "ecfc6a15-4661-442f-a9a4-f160dd7afae8",
      "user_id": 9012,
      "created_at": "2022-04-24T11:25:44.774Z",
      "updated_at": "2022-04-24T14:25:44.774Z",
      "start": "2022-04-24T02:25:44.774Z",
      "end": "2022-04-24T10:25:44.774Z",
      "timezone_offset": "-05:00",
      "sport_name": "running",
      "sport_id": 1,
      "score_state": "SCORED",
      "score": {
        "strain": 8.2463,
        "average_heart_rate": 123,
        "max_heart_rate": 146,
        "kilojoule": 1569.34033203125,
        "percent_recorded": 100,
        "distance_meter": 1772.77035916,
        "altitude_gain_meter": 46.64384460449,
        "altitude_change_meter": -0.781372010707855,
        "zone_durations": {
          "zone_zero_milli": 300000,
          "zone_one_milli": 600000,
          "zone_two_milli": 900000,
          "zone_three_milli": 900000,
          "zone_four_milli": 600000,
          "zone_five_milli": 300000
        }
      }
    }
  ],
  "next_token": "MTIzOjEyMzEyMw"
}
```

**Score Fields**:
- `strain`: Activity strain score
- `average_heart_rate`: Average HR during workout (bpm)
- `max_heart_rate`: Peak HR during workout (bpm)
- `kilojoule`: Energy expenditure in kilojoules
- `percent_recorded`: % of workout captured by WHOOP
- `distance_meter`: Distance traveled in meters (GPS activities)
- `altitude_gain_meter`: Elevation gain in meters (GPS activities)
- `zone_durations`: Time in each HR zone (milliseconds)
  - Zone 0: <50% max HR
  - Zone 1: 50-60% max HR
  - Zone 2: 60-70% max HR
  - Zone 3: 70-80% max HR
  - Zone 4: 80-90% max HR
  - Zone 5: 90-100% max HR

### GET /v1/workout/{workoutId}
Get specific workout by ID.

**Scope**: `read:workout`

**Response**: Same as single record from collection endpoint.

## Common Response Fields

### score_state
All scored data includes a `score_state` field:
- `SCORED`: Data has been processed and scored
- `PENDING_SCORE`: Data is being processed
- `UNSCORABLE`: Data cannot be scored

### Pagination
Collection endpoints return:
- `records`: Array of data records
- `next_token`: Cursor for next page (omitted if last page)

To get next page, include `nextToken` query parameter:
```
GET /v1/recovery?limit=25&nextToken=MTIzOjEyMzEyMw
```

### Date Filtering
Use ISO 8601 timestamps:
```
GET /v1/sleep?start=2026-01-20T00:00:00Z&end=2026-01-27T23:59:59Z
```

## Error Responses

### 401 Unauthorized
Access token is invalid or expired. Refresh the token.

### 429 Too Many Requests
Rate limit exceeded. Check `Retry-After` header.

### 400 Bad Request
Invalid parameters or request format.

### 404 Not Found
Resource doesn't exist or user doesn't have access.

### references/oauth.md

# WHOOP OAuth 2.0 Setup

## Quick Setup

1. **Register your application** at https://developer.whoop.com
   - Sign in with your WHOOP account
   - Create a new application
   - Note your `client_id` and `client_secret`
   - Set redirect URI (e.g., `http://localhost:8080/callback`)

2. **Save credentials locally**:
   ```bash
   mkdir -p ~/.whoop
   cat > ~/.whoop/credentials.json <<EOF
   {
     "client_id": "YOUR_CLIENT_ID",
     "client_secret": "YOUR_CLIENT_SECRET"
   }
   EOF
   chmod 600 ~/.whoop/credentials.json
   ```

## Authorization Flow

### Step 1: Direct user to authorization URL

```
https://api.prod.whoop.com/oauth/oauth2/auth?
  client_id=YOUR_CLIENT_ID
  &redirect_uri=YOUR_REDIRECT_URI
  &response_type=code
  &scope=read:recovery read:sleep read:cycles read:workout read:profile read:body_measurement
```

**Available Scopes:**
- `read:recovery` - Recovery scores, HRV, resting HR
- `read:cycles` - Daily strain data
- `read:workout` - Workout and activity data
- `read:sleep` - Sleep metrics and stages
- `read:profile` - User name and email
- `read:body_measurement` - Height, weight, max HR

### Step 2: User authorizes and is redirected

After authorization, WHOOP redirects to your `redirect_uri` with a code:
```
https://yourapp.com/callback?code=AUTHORIZATION_CODE
```

### Step 3: Exchange code for tokens

```python
from whoop_client import WhoopClient

client = WhoopClient()
client.authenticate("AUTHORIZATION_CODE", "YOUR_REDIRECT_URI")
```

This exchanges the code for:
- **Access token**: Used for API requests (expires after ~1 hour)
- **Refresh token**: Used to get new access tokens

Tokens are automatically saved to `~/.whoop/token.json`.

## Token Management

### Automatic Refresh

The `WhoopClient` automatically refreshes expired access tokens using the refresh token when a 401 response is received.

### Manual Refresh

```python
client._refresh_access_token()
```

### Token Storage

Tokens are stored in `~/.whoop/token.json`:
```json
{
  "access_token": "...",
  "refresh_token": "...",
  "updated_at": "2026-01-27T12:00:00"
}
```

## Testing Authorization

After setting up OAuth, test with:

```bash
python3 get_profile.py
```

If successful, you'll see your user profile and body measurements.

## Troubleshooting

### "Credentials not found"
Create `~/.whoop/credentials.json` with your client_id and client_secret.

### "Not authenticated"
Run `client.authenticate(code)` with a valid authorization code first.

### "401 Unauthorized" after token refresh fails
Your refresh token may have expired. Re-authorize from Step 1.

### Rate Limits
WHOOP API has rate limits. If you hit them, the API will return 429 with a `Retry-After` header.

## Security Notes

- Never commit credentials or tokens to version control
- Store credentials with restricted permissions (`chmod 600`)
- Refresh tokens are long-lived but can be revoked by the user
- Access tokens expire after ~1 hour and must be refreshed


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ijaack",
  "slug": "whoop-tracker",
  "displayName": "WHOOP Tracker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769520854250,
    "commit": "https://github.com/clawdbot/skills/commit/737f1548a85aa34f009515d62f93f0583f22e8d8"
  },
  "history": []
}
```

### scripts/get_profile.py

```python
#!/usr/bin/env python3
"""
Get WHOOP user profile and body measurements.

Example:
    python3 get_profile.py
    python3 get_profile.py --json
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from whoop_client import WhoopClient


def main():
    parser = argparse.ArgumentParser(description="Get WHOOP user profile")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    try:
        client = WhoopClient()
        profile = client.get_profile()
        body = client.get_body_measurements()
    except FileNotFoundError as e:
        print(f"Setup error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps({"profile": profile, "body_measurements": body}, indent=2))
        return

    height_m = body.get("height_meter", 0)
    weight_kg = body.get("weight_kilogram", 0)

    print("\nWHOOP User Profile\n")
    print("-" * 50)
    print(f"  Name:     {profile.get('first_name')} {profile.get('last_name')}")
    print(f"  Email:    {profile.get('email')}")
    print(f"  User ID:  {profile.get('user_id')}")
    print()
    print("Body Measurements:")
    print(f"  Height:   {height_m} m  ({round(height_m * 100, 1)} cm)")
    print(f"  Weight:   {weight_kg} kg ({round(weight_kg * 2.20462, 1)} lbs)")
    print(f"  Max HR:   {body.get('max_heart_rate')} bpm")
    print()


if __name__ == "__main__":
    main()
```

### scripts/get_recovery.py

```python
#!/usr/bin/env python3
"""
Get WHOOP recovery data.

Examples:
    python3 get_recovery.py --today
    python3 get_recovery.py --days 7
    python3 get_recovery.py --start 2026-01-20 --end 2026-01-27
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from whoop_client import WhoopClient


def format_recovery(record):
    """Format recovery record for display."""
    score = record.get("score") or {}
    return {
        "date": record.get("created_at", "")[:10],
        "recovery_score": score.get("recovery_score"),
        "hrv_rmssd": round(score.get("hrv_rmssd_milli", 0), 1),
        "resting_hr": score.get("resting_heart_rate"),
        "spo2": round(score.get("spo2_percentage", 0), 1) if score.get("spo2_percentage") else None,
        "skin_temp": round(score.get("skin_temp_celsius", 0), 1) if score.get("skin_temp_celsius") else None,
        "calibrating": score.get("user_calibrating", False),
        "score_state": record.get("score_state", "UNKNOWN"),
    }


def main():
    parser = argparse.ArgumentParser(description="Get WHOOP recovery data")
    parser.add_argument("--today", action="store_true", help="Get today's recovery")
    parser.add_argument("--days", type=int, help="Get recovery for past N days")
    parser.add_argument("--start", help="Start date (YYYY-MM-DD or ISO 8601)")
    parser.add_argument("--end", help="End date (YYYY-MM-DD or ISO 8601)")
    parser.add_argument("--limit", type=int, default=25, help="Max records (default 25, max 25)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    now = datetime.now(timezone.utc)
    start = None
    end = None

    if args.today:
        start = now.replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
        end = now.isoformat()
    elif args.days:
        start = (now - timedelta(days=args.days)).isoformat()
        end = now.isoformat()
    else:
        start = args.start
        end = args.end

    try:
        client = WhoopClient()
        response = client.get_recovery_collection(start=start, end=end, limit=args.limit)
    except FileNotFoundError as e:
        print(f"Setup error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(response, indent=2))
        return

    records = response.get("records", [])
    if not records:
        print("No recovery data found for the specified period.")
        return

    print(f"\nRecovery Data ({len(records)} records)\n")
    print("-" * 70)

    for record in records:
        f = format_recovery(record)
        if f["score_state"] != "SCORED":
            print(f"Date: {f['date']}  [{f['score_state']}]")
            print()
            continue
        print(f"Date: {f['date']}")
        print(f"  Recovery Score: {f['recovery_score']}%")
        print(f"  HRV (RMSSD):   {f['hrv_rmssd']} ms")
        print(f"  Resting HR:    {f['resting_hr']} bpm")
        if f["spo2"]:
            print(f"  SpO2:          {f['spo2']}%")
        if f["skin_temp"]:
            print(f"  Skin Temp:     {f['skin_temp']}°C")
        if f["calibrating"]:
            print("  ⚠️  User is calibrating")
        print()


if __name__ == "__main__":
    main()
```

### scripts/get_sleep.py

```python
#!/usr/bin/env python3
"""
Get WHOOP sleep data.

Examples:
    python3 get_sleep.py --last
    python3 get_sleep.py --days 7
    python3 get_sleep.py --start 2026-01-20 --end 2026-01-27
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from whoop_client import WhoopClient


def ms_to_hm(ms):
    """Convert milliseconds to h:mm string."""
    if not ms:
        return "0:00"
    hours = ms // 3600000
    minutes = (ms % 3600000) // 60000
    return f"{hours}:{minutes:02d}"


def format_sleep(record):
    """Format sleep record for display."""
    score = record.get("score") or {}
    stages = score.get("stage_summary") or {}
    needed = score.get("sleep_needed") or {}

    total_sleep_ms = (
        stages.get("total_light_sleep_time_milli", 0)
        + stages.get("total_slow_wave_sleep_time_milli", 0)
        + stages.get("total_rem_sleep_time_milli", 0)
    )

    return {
        "date": record.get("start", "")[:10],
        "is_nap": record.get("nap", False),
        "score_state": record.get("score_state", "UNKNOWN"),
        "total_sleep": ms_to_hm(total_sleep_ms),
        "in_bed": ms_to_hm(stages.get("total_in_bed_time_milli")),
        "rem": ms_to_hm(stages.get("total_rem_sleep_time_milli")),
        "deep": ms_to_hm(stages.get("total_slow_wave_sleep_time_milli")),
        "light": ms_to_hm(stages.get("total_light_sleep_time_milli")),
        "awake": ms_to_hm(stages.get("total_awake_time_milli")),
        "performance": score.get("sleep_performance_percentage"),
        "efficiency": round(score.get("sleep_efficiency_percentage", 0), 1) if score.get("sleep_efficiency_percentage") else None,
        "consistency": score.get("sleep_consistency_percentage"),
        "respiratory_rate": round(score.get("respiratory_rate", 0), 1) if score.get("respiratory_rate") else None,
        "disturbances": stages.get("disturbance_count"),
        "cycles": stages.get("sleep_cycle_count"),
        "sleep_needed": ms_to_hm(needed.get("baseline_milli")),
        "debt": ms_to_hm(needed.get("need_from_sleep_debt_milli")),
    }


def main():
    parser = argparse.ArgumentParser(description="Get WHOOP sleep data")
    parser.add_argument("--last", action="store_true", help="Get last night's sleep")
    parser.add_argument("--days", type=int, help="Get sleep for past N days")
    parser.add_argument("--start", help="Start date (YYYY-MM-DD or ISO 8601)")
    parser.add_argument("--end", help="End date (YYYY-MM-DD or ISO 8601)")
    parser.add_argument("--limit", type=int, default=25, help="Max records (default 25, max 25)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    now = datetime.now(timezone.utc)
    start = None
    end = None

    if args.last:
        start = (now - timedelta(hours=48)).isoformat()
        end = now.isoformat()
        args.limit = 1
    elif args.days:
        start = (now - timedelta(days=args.days)).isoformat()
        end = now.isoformat()
    else:
        start = args.start
        end = args.end

    try:
        client = WhoopClient()
        response = client.get_sleep_collection(start=start, end=end, limit=args.limit)
    except FileNotFoundError as e:
        print(f"Setup error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(response, indent=2))
        return

    records = response.get("records", [])
    if not records:
        print("No sleep data found for the specified period.")
        return

    print(f"\nSleep Data ({len(records)} records)\n")
    print("-" * 70)

    for record in records:
        f = format_sleep(record)
        nap_tag = " (NAP)" if f["is_nap"] else ""
        if f["score_state"] != "SCORED":
            print(f"Date: {f['date']}{nap_tag}  [{f['score_state']}]")
            print()
            continue
        print(f"Date: {f['date']}{nap_tag}")
        print(f"  Total Sleep:   {f['total_sleep']}  (In bed: {f['in_bed']})")
        print(f"    REM: {f['rem']}  |  Deep: {f['deep']}  |  Light: {f['light']}  |  Awake: {f['awake']}")
        print(f"  Performance:   {f['performance']}%")
        if f["efficiency"]:
            print(f"  Efficiency:    {f['efficiency']}%  |  Consistency: {f['consistency']}%")
        if f["respiratory_rate"]:
            print(f"  Resp. Rate:    {f['respiratory_rate']} bpm")
        print(f"  Disturbances:  {f['disturbances']}  |  Sleep Cycles: {f['cycles']}")
        print(f"  Sleep Needed:  {f['sleep_needed']}  |  Debt: {f['debt']}")
        print()


if __name__ == "__main__":
    main()
```

### scripts/get_workouts.py

```python
#!/usr/bin/env python3
"""
Get WHOOP workout data.

Examples:
    python3 get_workouts.py --days 7
    python3 get_workouts.py --sport running
    python3 get_workouts.py --start 2026-01-20 --end 2026-01-27
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from whoop_client import WhoopClient


def ms_to_min(ms):
    """Convert milliseconds to minutes."""
    return round(ms / 60000, 1) if ms else 0


def pretty_sport_name(raw: str) -> str:
    """Convert WHOOP sport name to human-friendly label."""
    if not raw:
        return "Unknown"
    s = raw.lower()

    # Common WHOOP sport codes
    mappings = {
        "weightlifting_msk": "Strength training (weightlifting)",
        "weightlifting": "Strength training",
        "strength_training": "Strength training",
        "functional_fitness": "Functional fitness",
        "running": "Running",
        "cycling": "Cycling",
        "swimming": "Swimming",
        "walking": "Walking",
        "yoga": "Yoga",
        "pilates": "Pilates",
        "basketball": "Basketball",
        "soccer": "Soccer",
        "tennis": "Tennis",
        "hiking": "Hiking",
        "skiing": "Skiing",
        "snowboarding": "Snowboarding",
        "rowing": "Rowing",
        "crossfit": "CrossFit",
        "boxing": "Boxing",
        "climbing": "Climbing",
        "dance": "Dance",
        "hiit": "HIIT",
    }

    if s in mappings:
        return mappings[s]

    # Default: replace underscores and title-case
    return s.replace("_", " ").title()


def format_workout(record):
    """Format workout record for display."""
    score = record.get("score") or {}
    zones = score.get("zone_durations") or {}

    total_ms = sum(zones.get(f"zone_{z}_milli", 0) for z in ["zero", "one", "two", "three", "four", "five"])

    return {
        "date": record.get("start", "")[:10],
        "sport": pretty_sport_name(record.get("sport_name", "Unknown")),
        "score_state": record.get("score_state", "UNKNOWN"),
        "strain": round(score.get("strain", 0), 1),
        "duration_min": ms_to_min(total_ms),
        "avg_hr": score.get("average_heart_rate"),
        "max_hr": score.get("max_heart_rate"),
        "calories_kcal": round(score.get("kilojoule", 0) * 0.239006) if score.get("kilojoule") else None,
        "distance_km": round(score.get("distance_meter", 0) / 1000, 2) if score.get("distance_meter") else None,
        "altitude_gain_m": round(score.get("altitude_gain_meter", 0)) if score.get("altitude_gain_meter") else None,
        "percent_recorded": score.get("percent_recorded"),
        "zones": {
            f"Z{i}": ms_to_min(zones.get(k))
            for i, k in enumerate(
                ["zone_zero_milli", "zone_one_milli", "zone_two_milli",
                 "zone_three_milli", "zone_four_milli", "zone_five_milli"]
            )
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Get WHOOP workout data")
    parser.add_argument("--days", type=int, help="Get workouts for past N days")
    parser.add_argument("--sport", help="Filter by sport name (case-insensitive)")
    parser.add_argument("--start", help="Start date (YYYY-MM-DD or ISO 8601)")
    parser.add_argument("--end", help="End date (YYYY-MM-DD or ISO 8601)")
    parser.add_argument("--limit", type=int, default=25, help="Max records (default 25, max 25)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")

    args = parser.parse_args()

    now = datetime.now(timezone.utc)
    start = None
    end = None

    if args.days:
        start = (now - timedelta(days=args.days)).isoformat()
        end = now.isoformat()
    else:
        start = args.start
        end = args.end

    try:
        client = WhoopClient()
        response = client.get_workout_collection(start=start, end=end, limit=args.limit)
    except FileNotFoundError as e:
        print(f"Setup error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(response, indent=2))
        return

    records = response.get("records", [])

    # Filter by sport if specified
    if args.sport:
        records = [r for r in records if r.get("sport_name", "").lower() == args.sport.lower()]

    if not records:
        print("No workout data found for the specified period.")
        return

    print(f"\nWorkout Data ({len(records)} records)\n")
    print("-" * 70)

    for record in records:
        f = format_workout(record)
        if f["score_state"] != "SCORED":
            print(f"Date: {f['date']} | Sport: {f['sport']}  [{f['score_state']}]")
            print()
            continue
        print(f"Date: {f['date']} | Sport: {f['sport']}")
        print(f"  Strain:   {f['strain']}")
        print(f"  Duration: {f['duration_min']} min")
        print(f"  HR:       {f['avg_hr']} avg / {f['max_hr']} max bpm")
        if f["calories_kcal"]:
            print(f"  Calories: {f['calories_kcal']} kcal")
        if f["distance_km"]:
            print(f"  Distance: {f['distance_km']} km")
        if f["altitude_gain_m"]:
            print(f"  Elevation: +{f['altitude_gain_m']} m")
        if f["percent_recorded"] is not None:
            print(f"  Recorded: {f['percent_recorded']}%")

        zone_parts = [f"{k}: {v}m" for k, v in f["zones"].items() if v > 0]
        if zone_parts:
            print(f"  HR Zones: {' | '.join(zone_parts)}")
        print()


if __name__ == "__main__":
    main()
```

### scripts/install.sh

```shell
#!/bin/bash
# Install WHOOP skill dependencies
set -e

echo "Installing WHOOP skill dependencies..."
pip3 install requests
echo ""
echo "✅ Dependencies installed."
echo ""
echo "Next steps:"
echo "  1. Register an app at https://developer.whoop.com"
echo "  2. Create credentials file:"
echo "     mkdir -p ~/.whoop"
echo '     echo '"'"'{"client_id": "YOUR_ID", "client_secret": "YOUR_SECRET"}'"'"' > ~/.whoop/credentials.json'
echo "     chmod 600 ~/.whoop/credentials.json"
echo ""
echo "  3. Complete OAuth authorization (see references/oauth.md)"
```

### scripts/whoop_client.py

```python
#!/usr/bin/env python3
"""
WHOOP API Client
Handles authentication and API requests to WHOOP REST API.
"""

import json
import os
import sys
import time
from pathlib import Path
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any, Iterator

try:
    import requests
except ImportError:
    print("Error: 'requests' library not found. Install with: pip3 install requests")
    sys.exit(1)

WHOOP_BASE_URL = "https://api.prod.whoop.com/developer"
CREDENTIALS_PATH = Path.home() / ".whoop" / "credentials.json"
TOKEN_PATH = Path.home() / ".whoop" / "token.json"


class WhoopClient:
    def __init__(self):
        self.base_url = WHOOP_BASE_URL
        self.access_token = None
        self.refresh_token = None
        self.token_expires_at = None
        self._load_token()

    def _load_credentials(self) -> Dict[str, str]:
        """Load client_id and client_secret from credentials file."""
        if not CREDENTIALS_PATH.exists():
            raise FileNotFoundError(
                f"Credentials not found at {CREDENTIALS_PATH}\n"
                'Create the file with: {"client_id": "...", "client_secret": "..."}'
            )
        with open(CREDENTIALS_PATH) as f:
            creds = json.load(f)
        if "client_id" not in creds or "client_secret" not in creds:
            raise ValueError(
                "credentials.json missing required fields: client_id, client_secret"
            )
        return creds

    def _load_token(self):
        """Load access/refresh tokens from token file."""
        if TOKEN_PATH.exists():
            try:
                with open(TOKEN_PATH) as f:
                    data = json.load(f)
                self.access_token = data.get("access_token")
                self.refresh_token = data.get("refresh_token")
                expires_at = data.get("expires_at")
                if expires_at:
                    self.token_expires_at = datetime.fromisoformat(expires_at)
            except (json.JSONDecodeError, KeyError, ValueError):
                # Corrupted token file — ignore and require re-auth
                pass

    def _save_token(
        self,
        access_token: str,
        refresh_token: Optional[str] = None,
        expires_in: int = 3600,
    ):
        """Save tokens to file."""
        TOKEN_PATH.parent.mkdir(parents=True, exist_ok=True)
        now = datetime.now(timezone.utc)
        data = {
            "access_token": access_token,
            "refresh_token": refresh_token or self.refresh_token,
            "updated_at": now.isoformat(),
            "expires_at": (now + timedelta(seconds=expires_in)).isoformat(),
        }
        with open(TOKEN_PATH, "w") as f:
            json.dump(data, f, indent=2)
        os.chmod(TOKEN_PATH, 0o600)
        self.access_token = access_token
        self.token_expires_at = now + timedelta(seconds=expires_in)
        if refresh_token:
            self.refresh_token = refresh_token

    def _is_token_expired(self) -> bool:
        """Check if the access token is expired or about to expire."""
        if not self.token_expires_at:
            return False
        # Treat as expired 60 seconds before actual expiry
        return datetime.now(timezone.utc) >= (
            self.token_expires_at - timedelta(seconds=60)
        )

    def authenticate(self, authorization_code: str, redirect_uri: str):
        """
        Exchange authorization code for access token.

        Args:
            authorization_code: Code from OAuth redirect
            redirect_uri: Must match the redirect_uri used in the authorization URL
        """
        creds = self._load_credentials()
        response = requests.post(
            "https://api.prod.whoop.com/oauth/oauth2/token",
            data={
                "grant_type": "authorization_code",
                "code": authorization_code,
                "client_id": creds["client_id"],
                "client_secret": creds["client_secret"],
                "redirect_uri": redirect_uri,
            },
        )
        response.raise_for_status()
        data = response.json()
        self._save_token(
            data["access_token"],
            data.get("refresh_token"),
            data.get("expires_in", 3600),
        )

    def _refresh_access_token(self):
        """Refresh the access token using refresh token."""
        if not self.refresh_token:
            raise ValueError(
                "No refresh token available. Re-run the authorization flow."
            )

        creds = self._load_credentials()
        response = requests.post(
            "https://api.prod.whoop.com/oauth/oauth2/token",
            data={
                "grant_type": "refresh_token",
                "refresh_token": self.refresh_token,
                "client_id": creds["client_id"],
                "client_secret": creds["client_secret"],
            },
        )
        response.raise_for_status()
        data = response.json()
        self._save_token(
            data["access_token"],
            data.get("refresh_token"),
            data.get("expires_in", 3600),
        )

    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Make authenticated API request with auto-refresh and rate limit handling."""
        if not self.access_token:
            raise ValueError(
                "Not authenticated. Run authenticate() first or obtain a token.\n"
                "See references/oauth.md for setup instructions."
            )

        # Proactively refresh if token is expired
        if self._is_token_expired() and self.refresh_token:
            self._refresh_access_token()

        headers = kwargs.pop("headers", {})
        headers["Authorization"] = f"Bearer {self.access_token}"

        response = requests.request(
            method, f"{self.base_url}{endpoint}", headers=headers, **kwargs
        )

        # Try refreshing token on 401
        if response.status_code == 401 and self.refresh_token:
            self._refresh_access_token()
            headers["Authorization"] = f"Bearer {self.access_token}"
            response = requests.request(
                method, f"{self.base_url}{endpoint}", headers=headers, **kwargs
            )

        # Handle rate limiting with retry
        if response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 60))
            print(f"Rate limited. Retrying in {retry_after} seconds...", file=sys.stderr)
            time.sleep(retry_after)
            response = requests.request(
                method, f"{self.base_url}{endpoint}", headers=headers, **kwargs
            )

        response.raise_for_status()
        return response.json()

    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """GET request."""
        return self._request("GET", endpoint, params=params)

    # --- User endpoints ---

    def get_profile(self) -> Dict[str, Any]:
        """Get user profile (name, email)."""
        return self.get("/v1/user/profile/basic")

    def get_body_measurements(self) -> Dict[str, Any]:
        """Get body measurements (height, weight, max HR)."""
        return self.get("/v1/user/measurement/body")

    # --- Recovery endpoints ---

    def get_recovery_collection(
        self,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: int = 25,
        next_token: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Get recovery records (paginated)."""
        params: Dict[str, Any] = {"limit": limit}
        if start:
            params["start"] = start
        if end:
            params["end"] = end
        if next_token:
            params["nextToken"] = next_token
        return self.get("/v2/recovery", params=params)

    def get_recovery_for_cycle(self, cycle_id: int) -> Dict[str, Any]:
        """Get recovery for specific cycle."""
        return self.get(f"/v2/cycle/{cycle_id}/recovery")

    def iter_recovery(
        self, start: Optional[str] = None, end: Optional[str] = None
    ) -> Iterator[Dict[str, Any]]:
        """Iterate all recovery records with automatic pagination."""
        next_token = None
        while True:
            resp = self.get_recovery_collection(start, end, limit=25, next_token=next_token)
            for record in resp.get("records", []):
                yield record
            next_token = resp.get("next_token")
            if not next_token:
                break

    # --- Sleep endpoints ---

    def get_sleep_collection(
        self,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: int = 25,
        next_token: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Get sleep records (paginated)."""
        params: Dict[str, Any] = {"limit": limit}
        if start:
            params["start"] = start
        if end:
            params["end"] = end
        if next_token:
            params["nextToken"] = next_token
        return self.get("/v2/activity/sleep", params=params)

    def get_sleep_by_id(self, sleep_id: str) -> Dict[str, Any]:
        """Get specific sleep by ID."""
        return self.get(f"/v2/activity/sleep/{sleep_id}")

    def get_sleep_for_cycle(self, cycle_id: int) -> Dict[str, Any]:
        """Get sleep for specific cycle."""
        return self.get(f"/v2/cycle/{cycle_id}/sleep")

    def iter_sleep(
        self, start: Optional[str] = None, end: Optional[str] = None
    ) -> Iterator[Dict[str, Any]]:
        """Iterate all sleep records with automatic pagination."""
        next_token = None
        while True:
            resp = self.get_sleep_collection(start, end, limit=25, next_token=next_token)
            for record in resp.get("records", []):
                yield record
            next_token = resp.get("next_token")
            if not next_token:
                break

    # --- Cycle endpoints ---

    def get_cycle_collection(
        self,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: int = 25,
        next_token: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Get physiological cycles (paginated)."""
        params: Dict[str, Any] = {"limit": limit}
        if start:
            params["start"] = start
        if end:
            params["end"] = end
        if next_token:
            params["nextToken"] = next_token
        return self.get("/v1/cycle", params=params)

    def get_cycle_by_id(self, cycle_id: int) -> Dict[str, Any]:
        """Get specific cycle by ID."""
        return self.get(f"/v1/cycle/{cycle_id}")

    def iter_cycles(
        self, start: Optional[str] = None, end: Optional[str] = None
    ) -> Iterator[Dict[str, Any]]:
        """Iterate all cycles with automatic pagination."""
        next_token = None
        while True:
            resp = self.get_cycle_collection(start, end, limit=25, next_token=next_token)
            for record in resp.get("records", []):
                yield record
            next_token = resp.get("next_token")
            if not next_token:
                break

    # --- Workout endpoints ---

    def get_workout_collection(
        self,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: int = 25,
        next_token: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Get workouts (paginated)."""
        params: Dict[str, Any] = {"limit": limit}
        if start:
            params["start"] = start
        if end:
            params["end"] = end
        if next_token:
            params["nextToken"] = next_token
        return self.get("/v2/activity/workout", params=params)

    def get_workout_by_id(self, workout_id: str) -> Dict[str, Any]:
        """Get specific workout by ID."""
        return self.get(f"/v2/activity/workout/{workout_id}")

    def iter_workouts(
        self, start: Optional[str] = None, end: Optional[str] = None
    ) -> Iterator[Dict[str, Any]]:
        """Iterate all workouts with automatic pagination."""
        next_token = None
        while True:
            resp = self.get_workout_collection(start, end, limit=25, next_token=next_token)
            for record in resp.get("records", []):
                yield record
            next_token = resp.get("next_token")
            if not next_token:
                break
```

