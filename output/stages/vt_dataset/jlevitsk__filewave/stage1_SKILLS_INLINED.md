# FileWave UEM API Skill

Query and manage FileWave UEM device inventory via REST API.

> **⚠️ Disclaimer:** This skill is a **technology demonstration** of Agentic Endpoint Management (AEM) — the concept of AI agents interacting directly with UEM platforms to assist IT administrators. It is provided as-is for educational purposes to explore what's possible when AI meets endpoint management. Neither the author nor FileWave accepts any liability for the use, misuse, or consequences of running this skill against production or any other environment. **Use at your own risk.** Always test in a lab environment first and review any actions before applying them to production systems.

## Overview

FileWave is a unified endpoint management platform for macOS, Windows, ChromeOS, Android, tvOS, iPadOS, and iOS. This skill provides programmatic access to device inventory and status information.

### Licensing

FileWave ( https://www.filewave.com ) offers flexible deployment options:

- **Community Edition** — Free, manages up to **15 computers + 15 mobile devices**
  - Good for testing and small deployments
  - All API capabilities available
  - No advanced features (deployments, policies, MDM commands)

- **Commercial License** — More than 15 devices with advanced features
  - TeamViewer Remote Control
  - Deployment management, policy enforcement, MDM commands
  - Technical support

This skill works with both licensing models.

## Setup

### Prerequisites

- FileWave server hostname/DNS
- FileWave API token (from FileWave Central → Manage Administrators → API Token)

### Configuration

Setup is interactive via `filewave setup`:

```bash
filewave setup
```

This creates `~/.filewave/config` with your server profiles. Credentials are stored securely (chmod 600, never hardcoded in scripts).

For **CI/CD environments**, use environment variables:

```bash
export FILEWAVE_SERVER="filewave.company.com"
export FILEWAVE_TOKEN="your_api_token_here"
```

Never hardcode tokens in scripts or documentation.

## Usage

### Basic Commands

```bash
# Setup profiles (first time)
filewave setup

# List configured servers
filewave profiles

# Query inventory
filewave query --query-id 1

# Query with filter
filewave query --query-id 1 --filter "last_seen > 30 days"

# Search for devices (now returns multiple matches)
filewave device-search "iPad"

# Find all devices by product type (authoritative hardware lookup)
filewave find-devices iPad
filewave find-devices iPhone

# View device hierarchy and groups
filewave hierarchy 123

# Trigger a Model Update
filewave update-model

# Fleet analytics
filewave insights --type platform
filewave insights --type stale --days 30

# Cache management
filewave warm-cache
filewave cache-status

# Bulk device updates (school workflow)
filewave bulk-template --output ~/devices.csv
filewave bulk-update --csv ~/devices.csv

# Session comparison
filewave query --query-id 1 --reference lab
filewave query --query-id 1 --profile production --reference prod
filewave compare lab prod
```

## API Architecture

**Multi-Server Support:** Configure multiple FileWave servers (lab, production, test) with named profiles.

### Key Endpoints Used

- `GET /api/inv/api/v1/query_result/{query_id}` — Query device inventory
- `GET /filewave/api/devices/v1/devices/{id}` — Device details
- `GET /filewave/api/devices/internal/devices/{id}/groups` — Device group memberships
- `PATCH /filewave/api/devices/v1/devices/{id}` — Update device (name, auth user)
- `POST /filewave/api/fwserver/update_model` — Refresh model after bulk updates

### Available Device Fields (per Inventory Query)

You configure which fields to include in your Inventory Query:
- Device name, model, serial number, UDID/IMEI
- OS name, version, build
- Last checkin timestamp
- Enrollment date, user assignment
- Device group, management status, compliance state
- And 50+ more fields (configurable)

### Platforms Supported
- macOS
- Windows
- ChromeOS
- Android
- iOS
- iPadOS
- tvOS

## Example Queries

```bash
# Query from Inventory Query (returns all devices)
filewave query --query-id 1

# Filter devices not seen in 30+ days
filewave query --query-id 1 --filter "last_seen > 30 days"

# Get JSON format for scripting
filewave query --query-id 1 --format json

# Multiple filters (AND logic)
filewave query --query-id 1 \
  --filter "last_seen > 30 days" \
  --filter "platform = iOS"

# Compare lab vs production
filewave query --query-id 1 --profile lab --reference lab_inventory
filewave query --query-id 1 --profile prod --reference prod_inventory
filewave compare lab_inventory prod_inventory
```

## Authentication

FileWave API uses Bearer token authentication:

```
Authorization: Bearer <token>
```

## Response Format

FileWave Inventory Queries return column-oriented data:

```json
{
  "offset": 0,
  "fields": [
    "Client_device_name",
    "OperatingSystem_name",
    "OperatingSystem_version",
    "Client_last_connected_to_fwxserver"
  ],
  "values": [
    ["MacBook-Pro-John", "macOS 15 Sequoia", "15.1.0", "2026-02-12T14:30:00Z"],
    ["iPad-Student-001", "iPadOS", "17.3", "2026-02-10T10:22:00Z"]
  ],
  "filter_results": 2,
  "total_results": 2,
  "version": 7
}
```

The CLI converts this to device objects automatically.

## Current Features

- ✅ Multi-server profile support
- ✅ Inventory Query integration
- ✅ Natural language filtering (last_seen > 30 days)
- ✅ Device hierarchy analysis (original vs. clones)
- ✅ Bulk device updates (school deployment workflow)
- ✅ Fleet analytics: platform breakdown, stale device reports, field summaries
- ✅ Session tracking and server comparison
- ✅ JSON export for scripting
- ✅ 7-day device cache for performance

## Documentation

- **README.md** — Overview and quick start
- **CLI_REFERENCE.md** — Complete command reference (includes fleet analytics, cache commands)
- **BULK_UPDATE.md** — School district workflow
- **API_CAPABILITIES.md** — API reference and analytics module
- **CREDENTIAL_ARCHITECTURE.md** — Security design
- **SESSION_DATA_MANAGER.md** — Session tracking internals
- **ONBOARDING.md** — Setup wizard details

## [Additional Markdown]

### docs/API_CAPABILITIES.md

# API Capabilities & Endpoints

This document maps documented CLI features to their corresponding FileWave API endpoints.

## Core API Endpoints

- `GET /api/inv/api/v1/query_result/{query_id}` — Inventory Query (Main data source for large fleet lists)
- `GET /filewave/api/devices/v1/devices/{id}` — Device details (Original records)
- `PATCH /filewave/api/devices/v1/devices/{id}` — Update device metadata (Name, Auth Username)
- `GET /filewave/api/devices/internal/devices` — Hierarchical listing and recursive search
- `GET /filewave/api/devices/internal/devices/{id}/groups` — Group membership lookup
- `GET /filewave/api/devices/internal/devices/{id}/details/hardware/fields` — Hardware-level identification
- `POST /filewave/api/fwserver/update_model` — Refresh model

## Discovery & Discovery Logic

The skill uses the internal Discovery API (same as Web Admin) for comprehensive fleet searches and "type-aware" counting.

### Authoritative Hardware Identification

When querying for specific types (e.g., "Find all iPads"), the skill does not rely solely on name matches. It queries the internal devices endpoint with specific `search_fields` to retrieve:

`invf_Client_device_product_name`

**Example mappings:**
- Returns "iPad" → Classified as **iPad**
- Returns "iPhone" → Classified as **iPhone**
- Returns "MacBookPro18,3" → Classified as **Mac**

### Recursive Traversal

For servers where "Smart Groups" (like "All iOS") have not yet been created, the skill performs a depth-limited recursive traversal:

1. List root-level groups via `/filewave/api/devices/internal/devices`
2. Iterate through groups with `has_children: true`
3. Identify devices vs. sub-groups
4. Flatten the hierarchy into a unified list of unique device records

## Bulk Operations

### Model Refresh
After any `PATCH` operation to device metadata, a `POST` to `/filewave/api/fwserver/update_model` is required for the changes to take effect in the FileWave database and push to clients.

## Fleet Analytics

### Module: `lib/device_analytics.py`

Provides fleet-wide analytics by processing Inventory Query results. All operations are read-only.

| Class | Purpose |
|-------|---------|
| `PlatformBreakdown` | Aggregates devices by OS platform and version. Classifies using `OperatingSystem_name` and extracts macOS codenames (Sonoma, Sequoia, Tahoe, etc.) |
| `StaleDeviceReport` | Identifies devices not seen in N days via `Client_last_connected_to_fwxserver`. Handles ISO 8601 timestamps with timezone awareness. Configurable threshold (default: 30 days) |
| `DeviceInsights` | High-level runner. Accepts raw API response or pre-parsed dicts. Methods: `.platform_breakdown()`, `.stale_report(threshold_days)`, `.field_summary(field)` |

### Helper Functions

- `classify_platform(os_name)` — Maps OS name string to canonical platform
- `parse_os_version(os_name, os_version)` — Extracts human-friendly version label
- `rows_to_dicts(fields, values)` — Converts FileWave column-oriented response to list of dicts

## Performance & Caching

The skill implements a multi-layer caching and optimization strategy:

- **7-Day TTL Cache:** Stores `Device ID`, `Serial Number`, `Device UID`, and `Group` mappings.
- **Dual-Index Caching:** Caches are keyed by both `Device Name` and `Numeric ID` for instant lookups regardless of source.
- **Parallel Fetching:** Search operations use `ThreadPoolExecutor` to fetch device details concurrently, reducing the N+1 query penalty by up to 2x.
- **Proactive Cache Warming:** The `warm-cache` command leverages platform smart groups to index the entire fleet in parallel typically in < 5 seconds.
- **Self-Healing:** Cache automatically clears on API errors to prevent stale data.

### docs/BULK_UPDATE.md

# Phase 4.1: Bulk Device Update (School District Workflow)

## Overview

Bulk Device Update is an automated action for school districts that need to rename devices and assign enrollment users (auth users) in batches. This is a common summer workflow for K-12 and higher ed institutions that are distributing new devices (iPads, Chromebooks, etc.) to students and teachers.

**Use Case:**
- Receive new shipment of 500 iPads with serial numbers
- Have a roster file with student names and email addresses
- Need to assign each iPad to a student with naming convention: `Grade-Name-Device`
- Update the "Enrollment User" (auth_username) field in FileWave to match the roster

## Discovery: Finding Your Device Queries

**Important:** Every FileWave server has different Inventory Queries (reports) with different IDs. You must discover YOUR server's queries first.

Before running bulk updates, list all available queries on your server:

```bash
# List all queries/reports on YOUR server
curl -H "Authorization: Bearer YOUR_TOKEN" \
  "https://your-filewave-server/filewave/api/reports/v1/reports?limit=50"

# Response includes query IDs and names unique to your server
# Example (your server will be different):
# - Query 1: "All macOS"
# - Query 19: "All iOS"
# - Query 34: "All Mobile"
# - Query 50: "iPad Devices" (or similar)
```

**Find your iPad/device query ID**, then verify it before creating your CSV:

```bash
# Use YOUR query ID to list devices
filewave query --query-id <YOUR_ID> --profile <YOUR_PROFILE>

# Example (yours will be different):
filewave query --query-id 19 --profile lab
```

Once you see the devices match what you expect, you're ready to create your bulk update CSV.

## Quick Start

### 1. Generate CSV Template

```bash
filewave bulk-template --output ~/Desktop/devices.csv
```

This creates a CSV template with three required columns:
- `SerialNumber` — Device serial number (primary lookup key)
- `DeviceName` — New device name to set
- `EnrollmentUser` — Enrollment user email/username

**Example template:**
```csv
SerialNumber,DeviceName,EnrollmentUser
DMPPT57WHP50,Student-iPad-001,student@district.edu
F9FYD15YLMX0,Teacher-iPad-001,teacher@district.edu
```

### 2. Fill in Your Data

Edit the CSV file with your device information. Each row must have all three fields.

**Naming conventions** (examples):
- `HS-Grade10-Alice-001` (high school, grade, name, instance)
- `ES-K-Bob-iPad` (elementary school, kindergarten, name, device type)
- `Faculty-Charlie-MacBook` (faculty, name, device type)

### 3. Run Bulk Update

```bash
filewave bulk-update --csv ~/Desktop/devices.csv
```

The CLI will:
1. ✓ Validate CSV structure and content
2. ✓ Show a summary and ask for confirmation
3. → Look up each device by serial number
4. → PATCH device name
5. → PATCH enrollment user
6. → Refresh FileWave model
7. ✓ Report results (successes/failures)

## Command Reference

### `filewave bulk-template`

Generate a CSV template for bulk updates.

```bash
filewave bulk-template [--output PATH]
```

**Options:**
- `--output PATH` — Output file path (default: `~/Desktop/bulk_update_template.csv`)

**Example:**
```bash
filewave bulk-template --output ~/Documents/summer_ipads.csv
```

### `filewave bulk-update`

Execute bulk device updates from a CSV file.

```bash
filewave bulk-update --csv FILE [--profile PROFILE] [--confirm] [--format FORMAT]
```

**Options:**
- `--csv FILE` — Path to CSV file (required)
- `--profile PROFILE` — Profile name (uses default if not specified)
- `--confirm` — Skip confirmation prompt
- `--format {text|json}` — Output format (default: text)

**Example:**
```bash
# Interactive confirmation
filewave bulk-update --csv ~/Desktop/devices.csv

# Auto-confirm (use with caution)
filewave bulk-update --csv ~/Desktop/devices.csv --confirm

# JSON output for scripting
filewave bulk-update --csv ~/Desktop/devices.csv --format json
```

## Workflow Details

### 1. CSV Validation

Before any updates run, the CSV is validated:
- File exists
- Contains required columns: `SerialNumber`, `DeviceName`, `EnrollmentUser`
- All rows have values in all three columns
- No empty/missing fields

**Example validation errors:**
```
✗ CSV file not found: /tmp/devices.csv
✗ Missing required columns: DeviceName
✗ Row 3: SerialNumber is empty
```

### 2. Device Lookup

Each device is looked up by serial number using `/api/search/v1/global`:

```
Serial: DMPPT57WHP50
  → Looking up device... Found (ID: 11341, name: C02PN3G1FVH8 - JoshL)
```

**If device not found:**
- Device marked as failed
- Processing continues for next device
- Details included in final report

### 3. Device Updates

Each device receives two separate PATCH requests:

1. **PATCH name:**
   ```
   PATCH /filewave/api/devices/v1/devices/{id}
   {"name": "Student-iPad-001"}
   ```

2. **PATCH auth_username:**
   ```
   PATCH /filewave/api/devices/v1/devices/{id}
   {"auth_username": "student@district.edu"}
   ```

### 4. Backoff & Retry

If the FileWave server is busy, the tool implements **exponential backoff**:
- Initial delay: 100ms
- Double on each retry: 200ms, 400ms, 800ms, 1600ms
- Max delay: 2000ms (2 seconds)
- Overall timeout: 2 minutes per device

**Example backoff:**
```
  → Updating name to: Student-iPad-001
    Server busy (HTTP 429), backing off 0.10s...
    Server busy (HTTP 429), backing off 0.20s...
    Server busy (HTTP 429), backing off 0.40s...
    Server busy (HTTP 429), backing off 0.80s...
    [success]
```

### 5. Model Refresh

After all devices are updated, FileWave's internal model is refreshed:

```
POST /filewave/api/fwserver/update_model
```

This ensures the web console and mobile apps see the updated device names and auth users immediately.

## Results & Output

### Text Output (default)

```
============================================================
Results Summary
============================================================

Successful: 500/500
Failed: 0
Model Refresh: success

(no failures)
```

### JSON Output

```bash
filewave bulk-update --csv ~/Desktop/devices.csv --format json
```

Returns:
```json
{
  "total": 500,
  "successful": 500,
  "failed": 0,
  "timestamp": "2026-02-12T16:30:00.000000",
  "model_refresh": "success",
  "details": [
    {
      "serial": "DMPPT57WHP50",
      "name": "Student-iPad-001",
      "user": "student@district.edu",
      "success": true,
      "messages": [
        "Name update: Name updated",
        "Auth user update: Auth user updated"
      ]
    },
    ...
  ]
}
```

## Troubleshooting

### CSV Column Order Doesn't Matter

FileWave uses DictReader, so columns can be in any order. These are equivalent:

```csv
SerialNumber,DeviceName,EnrollmentUser
DMPPT57WHP50,Student-001,student@edu

DeviceName,EnrollmentUser,SerialNumber
Student-001,student@edu,DMPPT57WHP50
```

### Device Not Found by Serial

**Causes:**
- Serial number typo or incorrect format
- Device not yet imported into FileWave
- Serial number is for a different asset type (computer vs. mobile)

**Fix:**
1. Verify serial number in FileWave directly
2. Use `filewave device-search --query <serial>` to test lookup
3. Check if device is in a special group or archived state

### Server Rejected Updates (HTTP 429, 503)

**Cause:** FileWave server is overloaded

**The tool automatically retries with exponential backoff** — no action needed. If timeout occurs after 2 minutes:
1. Check FileWave server status
2. Reduce batch size (split CSV into smaller files)
3. Try again later during off-peak hours

### Auth User Not Updating

**Possible causes:**
- Email format invalid for your LDAP/SSO system
- User doesn't exist in directory
- FileWave has different auth_username field requirements

**Check:** View device details to confirm auth_username was set:
```bash
filewave device-details "Student-iPad-001"
```

## Session Tracking

Bulk updates are recorded in your FileWave session:

```bash
filewave summary
```

Shows:
```
Bulk Updates:
  2026-02-12T16:30:00: production (500/500)
```

Export full session:
```bash
filewave session-log --server <server>
```

## CSV Template Examples

### School District Example

```csv
SerialNumber,DeviceName,EnrollmentUser
DMPPT57WHP50,Grade5-Alice-001,alice.smith@district.edu
F9FYD15YLMX0,Grade5-Bob-001,bob.jones@district.edu
ABC123DEF456,Grade6-Charlie-001,charlie.brown@district.edu
XYZ789UVW012,Faculty-Diana-MacBook,diana.miller@district.edu
```

### Corporate Example

```csv
SerialNumber,DeviceName,EnrollmentUser
ABC001,SALES-Alice-MacBook,alice@company.com
ABC002,SALES-Bob-iPad,bob@company.com
ABC003,ENG-Charlie-MacBook,charlie@company.com
ABC004,IT-Diana-DevMachine,diana@company.com
```

### Higher Ed Example

```csv
SerialNumber,DeviceName,EnrollmentUser
XYZ001,CS101-Student-001,jsmith123@university.edu
XYZ002,CS101-Student-002,bjones456@university.edu
XYZ003,Library-Laptop-01,library.kiosk@university.edu
```

## Performance Notes

- **Typical speed:** 10–20 devices per minute (depending on network and server load)
- **For 500 devices:** Expect 25–50 minutes
- **For 1000+ devices:** Consider splitting into multiple CSVs and batching overnight

Each device update includes:
1. Serial lookup (API call)
2. Device name PATCH (API call)
3. Auth username PATCH (API call)
4. Potential retries on server busy

Plus one final model refresh POST.

## Security Notes

- CSV file is processed in memory (not cached on disk after processing)
- Auth credentials come from `~/.filewave/config` (chmod 600)
- API token is from your FileWave profile configuration
- No data is logged or stored beyond the session

## Next Steps

- [Phase 4.2] Device hierarchy analysis (clone detection, group relationships)
- [Phase 4.3] CSV export with hierarchy structure for device relationships
- [Phase 4.4] Bulk group operations (add/remove devices from groups)

### docs/CLI_REFERENCE.md

# CLI Command Reference

The `filewave` CLI provides a powerful interface for querying and managing your FileWave UEM environment.

## General Options

| Option | Description |
| :--- | :--- |
| `--profile` | Profile name (uses default if not specified) |
| `-h, --help` | Show help message and exit |

---

## Device Discovery & Search

### `filewave device-search`

Search for devices by name or serial number across the global API.

**Note:** Returns ALL matching results (partial matches allowed).

```bash
filewave device-search "iPad"
```

### `filewave find-devices`

Find all devices of a specific hardware product type. This uses a recursive search and type-identification logic (not just name matching).

**Supported Types:** `iPad`, `iPhone`, `iOS`, `Mac`, `Windows`, `Android`, `Chromebook`.

```bash
filewave find-devices iPad
filewave find-devices --format json iPhone
```

### `filewave device-details`

Show full device info including groups, clone status, and hardware summaries.

```bash
filewave device-details 34486
```

---

## Inventory Queries

### `filewave query`

Execute an Inventory Query and parse results into manageable objects.

```bash
# Basic query
filewave query --query-id 1

# Filter by last check-in (supports relative time)
filewave query --query-id 1 --filter "last_seen > 30 days"

# Export to JSON
filewave query --query-id 1 --format json --reference lab_data
```

---

## Fleet Management

### `filewave update-model`

Manually trigger a Model Update on the FileWave server to push pending changes to clients.

```bash
filewave update-model
```

### `filewave bulk-update`

Perform mass updates of device names and enrollment users (Auth Username) via CSV.

```bash
filewave bulk-update --csv ~/school_students.csv
```

### `filewave hierarchy`

Analyze a device's relationships, identifying its original record and all clone memberships across the group tree.

```bash
filewave hierarchy 213
```

---

## Setup & Maintenance

### `filewave setup`

Interactive onboarding for configuring server profiles and API tokens.

### `filewave insights`

Fleet-wide analytics including platform breakdown, stale device reports, and arbitrary field summaries. All operations are **read-only** and **non-destructive**.

```bash
# Basic platform breakdown
filewave insights

# Include stale device report (>30 days)
filewave insights --stale-days 30

# Group by any field
filewave insights --group-by OperatingSystem_edition

# Summary only (no version details)
filewave insights --summary-only

# JSON output
filewave insights --format json

# Use specific query and profile
filewave insights --query-id 2 --profile production
```

| Flag | Description | Default |
|------|-------------|---------|
| `--query-id` | Inventory Query ID | 1 |
| `--profile` | Server profile name | default |
| `--stale-days` | Include stale report (N days threshold) | disabled |
| `--group-by` | Count devices by any field | disabled |
| `--summary-only` | Platform totals only, skip versions | false |
| `--format` | `text` or `json` | text |

**Example Output:**

```
============================================================
Fleet Insights — [lab]
Server: support2.filewave.net
Query ID: 1
============================================================

Fleet Summary: 5 device(s)

  macOS: 5 (100%)
    • 26.3.0 (Tahoe): 2
    • 12.7.6 (Monterey): 1
    • 14.5 (Sonoma): 1
    • 15.1.0 (Sequoia): 1

────────────────────────────────────────────────────────────

Stale Device Report (>30 days)

  Active:  1
  Stale:   2
  Unknown: 2
  Total:   5

  Stale Devices:
    • C02PN3G1FVH8 - JoshL (last seen: 2025-12-27T05:12:02Z)
    • Josh Mac Studio 2022 (last seen: 2025-07-25T18:17:28Z)
```

**Supported Platforms:** macOS, iOS, iPadOS, Windows, Android, ChromeOS, tvOS, watchOS, Linux.

### `filewave cache-status`

View the status of the local device cache (used to speed up ID-to-serial lookups).

### `filewave warm-cache`

Pre-fetch all devices from the server into the local cache. This makes subsequent searches and lookups instant.

```bash
filewave warm-cache
# (Optional) fetch sequentially instead of parallel
filewave warm-cache --serial
```

### docs/CREDENTIAL_ARCHITECTURE.md

# FileWave Credential & Multi-Server Architecture

## Problem Statement

1. **Security:** Server DNS and API tokens should NOT be stored in the skill code
2. **Multi-Server:** Users may have multiple FileWave servers (production, lab, test)
3. **Data Isolation:** Know which data came from which server (prevent confusion)
4. **Flexibility:** Support 1 server or many servers easily

## Proposed Solution: Profile-Based Config

### Architecture

Store credentials in **config file** with **named profiles** (similar to AWS CLI):

```
~/.filewave/config
```

**Format:**
```ini
[default]
profile = lab

[lab]
server = filewave.company.com
token = your_api_token_here

[production]
server = filewave.company.com
token = (production-token-here)

[test]
server = filewave-test.company.com
token = (test-token-here)
```

### Security Properties

✅ **Not in skill code** — All credentials in external config file  
✅ **Not in environment** — Avoids shell history exposure  
✅ **File permissions** — Can `chmod 600 ~/.filewave/config` (read-only by user)  
✅ **Per-machine** — Different tokens on dev vs prod machines  
✅ **Still supportable by env vars** — For CI/CD pipelines (override)  

### CLI Usage

**Default server (profile: lab):**
```bash
./filewave query devices --query-id 1
# Uses [lab] profile automatically
```

**Specific server:**
```bash
./filewave query devices --query-id 1 --profile production
# Uses [production] profile
```

**List available profiles:**
```bash
./filewave --list-profiles
# Output:
#   default → lab
#   lab
#   production
#   test
```

**Environment variable override (for CI/CD):**
```bash
export FILEWAVE_PROFILE="production"
./filewave query devices --query-id 1
# Override default profile
```

Or:
```bash
export FILEWAVE_SERVER="ci.filewave.net"
export FILEWAVE_TOKEN="ci-token"
./filewave query devices --query-id 1
# Uses env vars directly (skips config file)
```

## Data Isolation

### Response Format

Every response includes **server context**:

```json
{
  "server": "lab",
  "server_url": "https://filewave.company.com",
  "timestamp": "2026-02-12T14:07:00Z",
  "query_id": 1,
  "device_count": 5,
  "devices": [...]
}
```

Or in text output:

```
Server: lab (filewave.company.com)
Query: Inventory Query #1
Retrieved: 2026-02-12 14:07:00 UTC

Found 5 devices:
  • Device1
  • Device2
  ...
```

### Prevent Confusion

1. **Output includes server name** — Always clear which server data came from
2. **Multiple queries** — Can query different servers and compare:
   ```bash
   ./filewave query devices --query-id 1 --profile lab > lab-devices.json
   ./filewave query devices --query-id 1 --profile production > prod-devices.json
   # Compare with: diff lab-devices.json prod-devices.json
   ```

3. **JSON aggregation** — Script can merge data and track source:
   ```python
   [
     {"server": "lab", "device_name": "Device1", ...},
     {"server": "production", "device_name": "Device2", ...}
   ]
   ```

## Implementation Plan

### Phase 1: Config File Support
- [ ] Add `config_manager.py` module
  - Read/write `~/.filewave/config`
  - Parse INI format
  - Validate profiles
  - Cache in memory

- [ ] Update CLI:
  - Add `--profile` argument
  - Add `--list-profiles` command
  - Load credentials from config file

- [ ] Update FileWaveClient:
  - Include `server` and `profile_name` in responses
  - Add server context to all output

### Phase 2: Env Var Override
- [ ] Support `FILEWAVE_PROFILE` env var
- [ ] Support `FILEWAVE_SERVER` + `FILEWAVE_TOKEN` for direct override
- [ ] Priority: CLI args > env vars > config file

### Phase 3: Setup Wizard
- [ ] `./filewave setup` command
  - Interactive profile creation
  - Validate server connectivity
  - Save to config file with proper permissions (600)

## Config File Management

### Initial Setup

Manual creation:
```bash
mkdir -p ~/.filewave
touch ~/.filewave/config
chmod 600 ~/.filewave/config

# Edit with: nano ~/.filewave/config
```

Or with setup wizard (future):
```bash
./filewave setup
# Interactive prompts for server/token
```

### Example Config

```ini
# Default profile to use if --profile not specified
[default]
profile = lab

# Lab server (filewave.company.com)
[lab]
server = filewave.company.com
token = your_api_token_here

# Production server
[production]
server = filewave.company.com
token = (your-production-token)
description = Production FileWave instance

# Test server
[test]
server = filewave-test.company.com
token = (your-test-token)
description = Testing environment
```

### Permissions

```bash
ls -la ~/.filewave/config
# -rw------- 1 user group 2048 Feb 12 10:07 /Users/user/.filewave/config

# Only owner can read/write (no group/other access)
chmod 600 ~/.filewave/config
```

## Decision Matrix

| Aspect | Config File | Env Vars | Keychain |
|--------|-------------|----------|----------|
| **Persistent** | ✅ Yes | ❌ No | ✅ Yes |
| **Secure** | ✅ (chmod 600) | ⚠️ Shell history | ✅✅ Best |
| **Multi-server** | ✅ Profiles | ⚠️ Complex | ✅ Possible |
| **CI/CD compatible** | ✅ + env override | ✅ Yes | ❌ Not ideal |
| **UX familiar** | ✅ (AWS CLI style) | ✅ Simple | ❌ Less common |
| **Complexity** | 🟡 Medium | ✅ Low | 🔴 High |

**Recommendation:** Config file (INI format with profiles) + env var override for CI/CD

## Data Isolation Example

```bash
# Query lab server
./filewave query devices --query-id 1 --profile lab --format json > lab.json

# Query production server
./filewave query devices --query-id 1 --profile production --format json > prod.json

# Compare
jq '.server' lab.json         # Output: "lab"
jq '.server' prod.json        # Output: "production"

# Merge with server context preserved
jq -s 'add' lab.json prod.json | jq '.[] | {server, device_name}' | sort
```

Output:
```json
{"server": "lab", "device_name": "Device1"}
{"server": "lab", "device_name": "Device2"}
{"server": "production", "device_name": "Device3"}
{"server": "production", "device_name": "Device4"}
```

## What Doesn't Go in the Skill

❌ Hardcoded server/token  
❌ Server/token in README examples  
❌ Default tokens in config files (must be set by user)  
❌ Storing tokens in script/query history  

## What Goes in the Skill

✅ Config file path logic (`~/.filewave/config`)  
✅ Profile management code  
✅ Credential loading from file  
✅ Env var override logic  
✅ Server context in responses  
✅ Documentation on setup  

## Migration Path

**Current (v1):**
```bash
export FILEWAVE_SERVER="filewave.company.com"
export FILEWAVE_API_TOKEN="token"
./filewave query devices
```

**After Phase 1:**
```bash
# First time setup
mkdir -p ~/.filewave
cat > ~/.filewave/config << EOF
[lab]
server = filewave.company.com
token = token
EOF

# Usage
./filewave query devices              # Uses [lab] (or default)
./filewave query devices --profile lab
```

**Still works via env:**
```bash
export FILEWAVE_SERVER="filewave.company.com"
export FILEWAVE_API_TOKEN="token"
./filewave query devices              # Still works, env var override
```

## Summary

This architecture provides:

1. ✅ **Security** — Credentials outside skill, file-permission protected
2. ✅ **Multi-server** — Profiles for managing multiple servers
3. ✅ **Clarity** — Response includes server name/context
4. ✅ **Flexibility** — Config file + env var override + CLI args
5. ✅ **Familiarity** — Profile-based pattern like AWS CLI
6. ✅ **Backwards compatible** — Env var support for existing scripts

Ready to implement in Phase 1.

### docs/ONBOARDING.md

# FileWave Skill — Onboarding & Installation

## The Key Point: Onboarding Runs AUTOMATICALLY During Installation

When a user installs the FileWave skill via clayhub, they do **not** need to manually run onboarding. It happens automatically as part of installation.

---

## User Experience Flow

### Scenario: First-Time Installation

```
$ clawhub install filewave

[Installation starting...]

============================================================================
✓ FileWave Skill Installed Successfully
============================================================================

The FileWave UEM API skill lets you query device inventory across
multiple FileWave servers...

Profile name (e.g., 'lab'): 
> lab

Server hostname/URL (e.g., 'filewave.company.com'):
> filewave.company.com

API Token (from FileWave Admin Console):
> (paste token)

Description (optional):
> Lab environment

✓ Profile 'lab' created and set as default
✓ Config saved to: ~/.filewave/config

============================================================================
✓ FileWave Skill is Ready!
============================================================================

Next steps:
  filewave profiles
  filewave query --query-id 1

$ filewave query --query-id 1
[Works immediately - no additional setup needed]
```

---

## Installation Steps

### Via clayhub (Recommended)
```bash
clayhub install filewave
```

**What happens automatically:**
1. FileWave skill is downloaded
2. **Onboarding wizard runs in the same terminal**
3. You're prompted to add your first server (name, URL, token)
4. Config file is created at `~/.filewave/config`
5. Skill is ready to use immediately

Then you can immediately use:
```bash
filewave query --query-id 1
```

### Manual Installation (Advanced)

If installing manually without clayhub:

```bash
# 1. Clone or copy skill to ~/.openclaw/workspace/skills/filewave/
# 2. Run onboarding:
python3 ~/.openclaw/workspace/skills/filewave/lib/onboarding.py

# 3. Test:
filewave profiles
```

---

## What If They Skip or Interrupt?

**User presses Ctrl+C during onboarding:**
```
Setup cancelled by user.

You can configure later with:
  filewave setup
```

**User tries to use skill without config:**
```
$ filewave query --query-id 1

⚠️  No FileWave servers configured yet.

Quick setup:
  filewave setup

Or for guided installation:
  clayhub install filewave (includes automatic onboarding)
```

The skill **checks for config** and guides them to setup if missing.

---

## Behind the Scenes: How It Works

### manifest.json Integration

```json
{
  "installation": {
    "onInstall": "python3 lib/onboarding.py",
    "onUpgrade": "echo 'FileWave skill updated'",
    "postInstallMessage": "Run 'filewave setup' to add more servers"
  }
}
```

**What clayhub does:**
1. Downloads FileWave skill
2. Extracts to `~/.openclaw/workspace/skills/filewave/`
3. Reads `manifest.json`
4. Sees `onInstall` field
5. **Automatically runs:** `python3 lib/onboarding.py` in the same terminal session
6. Waits for completion
7. Reports installation success

### onboarding.py (Post-Install Hook)

Located at: `lib/onboarding.py`

**What it does:**
1. Check if config already exists
2. If missing: run interactive setup wizard
3. Collect server details (name, hostname, token)
4. Create `~/.filewave/config` with secure permissions (chmod 600)
5. Print ready-to-use message
6. Exit

**Code flow:**
```python
def run_onboarding():
    config = FileWaveConfig()
    profiles = config.list_profiles()
    
    if profiles:
        # Already configured - ask if adding another
        response = input("Add another server? (yes/no): ")
        if response != "yes":
            return True
    
    # Run setup wizard
    setup_wizard()
    print_ready_message()
    return True
```

---

## Configuration Management

### Config File Location
```
~/.filewave/config
```

### Format (INI)
```ini
[default]
profile = lab

[lab]
server = filewave.company.com
token = your_api_token_here
description = Lab environment

[production]
server = filewave.company.com
token = production_token_here
description = Production
```

### Permissions
Config file is automatically created with secure permissions:
```
chmod 600 ~/.filewave/config
```

Only your user can read/write. No other users can access your API tokens.

---

## Adding More Servers After Installation

Once installed, add servers anytime with:

```bash
filewave setup
```

This will:
1. Show existing profiles
2. Ask if you want to add another
3. Prompt for new server details
4. Save to config

---

## Using Environment Variables (CI/CD)

For automated/script environments, override config with env vars:

```bash
export FILEWAVE_SERVER="https://filewave.company.com"
export FILEWAVE_TOKEN="your_token_here"
filewave query --query-id 1
```

The CLI will use env vars instead of reading config file.

---

## First-Use Safety

The skill has a safety net for users who run it without config:

```python
# In filewave CLI
if args.command == "query":
    config = FileWaveConfig()
    profile = config.get_profile(args.profile)
    
    if not profile:
        print("⚠️  No FileWave servers configured yet.")
        print("\nQuick setup:")
        print("  filewave setup")
        sys.exit(1)
```

This prevents silent failures and guides users to setup.

---

## Success Criteria

After onboarding, user should be able to:

- ✅ See configured servers: `filewave profiles`
- ✅ Query device inventory: `filewave query --query-id 1`
- ✅ Add more servers: `filewave setup`
- ✅ See all commands: `filewave --help`
- ✅ View documentation: `README.md`, `BULK_UPDATE.md`, etc.

---

## Troubleshooting

### "No profiles configured"
**Solution:** Run `filewave setup` or reinstall with onboarding

### "Failed to authenticate"
**Causes:**
- Token is expired or invalid
- Server hostname is incorrect
- Network connectivity issue

**Solution:**
- Get fresh token from FileWave Admin Console
- Verify server hostname
- Check network access

### "Permission denied on config"
**Solution:** Manually fix permissions
```bash
chmod 600 ~/.filewave/config
```

### "Want to reinstall without onboarding?"
```bash
# Remove config (starts fresh)
rm ~/.filewave/config

# Reinstall
clayhub install filewave
```

---

## For Developers: Extending the Skill

The onboarding flow is designed to be:
- **Extensible** — Add fields via `setup_wizard()` in `config_manager.py`
- **Reusable** — Users can run onboarding anytime with `filewave setup`
- **Safe** — Validates input before saving config
- **Clear** — Helpful prompts and error messages

To customize onboarding, edit:
- `lib/config_manager.py` — `setup_wizard()` function
- `lib/onboarding.py` — Post-install hook

---

## Next Steps

1. **After installation:** `filewave profiles` (verify config)
2. **First query:** `filewave query --query-id 1`
3. **Add servers:** `filewave setup`
4. **Full reference:** `filewave --help` or `CLI_REFERENCE.md`
5. **Bulk updates:** `BULK_UPDATE.md`

### docs/README.md

# FileWave UEM API Skill

Connect to FileWave UEM servers and query device inventory across all supported platforms (macOS, Windows, iOS, iPadOS, Android, ChromeOS, tvOS).

## Purpose

FileWave is a unified endpoint management platform supporting:
- **Computers:** macOS, Windows, ChromeOS
- **Mobile:** iOS, iPadOS, Android
- **Other:** tvOS, and more

This skill enables programmatic access to device inventory, allowing you to:

- Query device status and details across all platforms
- Generate inventory reports
- Identify devices with specific characteristics (e.g., not seen in 30+ days)
- Answer complex inventory questions with intelligent filtering
- Track device health, compliance, and fleet demographics

### Licensing

Works with:
- **Community Edition** — Free (15 computers + 15 mobile devices)
- **Commercial License** — Unlimited devices

## Installation

### Via clawhub (Recommended)
```bash
clawhub install filewave
```

**What happens automatically:**
1. FileWave skill is downloaded
2. **Onboarding wizard runs in the same terminal**
3. You're prompted to add your first server (name, URL, token)
4. Config file is created at `~/.filewave/config`
5. Skill is ready to use immediately

You'll see:
```
Profile name (e.g., 'lab'): lab
Server hostname: filewave.company.com
API Token: (paste)
✓ Profile created
```

Then you can immediately use:
```bash
filewave query --query-id 1
```

**No additional steps needed — setup is part of installation.**

See [ONBOARDING.md](./ONBOARDING.md) for detailed setup guide.

## Features

✅ **Multi-Server Support** — Manage lab, production, and test servers  
✅ **Device Lookup** — Search devices, view groups, identify original vs. clones  
✅ **Inventory Queries** — Query pre-configured Inventory Queries  
✅ **Intelligent Caching** — 7-day device cache for fast lookups  
✅ **Natural Language Filters** — "last_seen > 30 days", "platform = iOS"  
✅ **Session Tracking** — Compare servers with named query references  
✅ **Secure Credentials** — Config file, chmod 600, no hardcoded tokens  
✅ **JSON Export** — Export results for scripting  
✅ **Bulk Device Updates** — Rename devices and update enrollment users in batches (school district workflow)  

## Quick Start

### Prerequisites

Before using the skill, you must create an **Inventory Query** in FileWave:
1. FileWave Admin Console → **Inventory → Queries**
2. Create a new query (select device type, choose fields)
3. Save and note the **Query ID** (numeric)

The skill uses existing Inventory Queries to fetch device data.

### Setup Profiles

The skill uses a configuration file (~/.filewave/config) with server profiles.

**First time:**
```bash
filewave setup
# Interactive wizard → adds first server
```

**Add more servers:**
```bash
filewave setup
# Adds to existing config
```

### Try It

```bash
# List your configured servers
filewave profiles

# === Query Inventory ===

# Query from default server
filewave query --query-id 1

# Query specific server
filewave query --query-id 1 --profile production

# With reference name (for comparison)
filewave query --query-id 1 --reference lab_devices

# With filter
filewave query --query-id 1 --filter "last_seen > 30 days"

# JSON output
filewave query --query-id 1 --format json

# === Device Details & Groups ===

# Search for a device
filewave device-search "device-name"

# Show device info + all groups (identify original vs. clones)
filewave device-details "device-name"

# View device lookup cache status
filewave cache-status

# === Compare Servers ===

filewave query --query-id 1 --profile lab --reference lab_devices
filewave query --query-id 1 --profile production --reference prod_devices
filewave compare lab_devices prod_devices

# === Bulk Device Updates (School District Workflow) ===

# Generate CSV template
filewave bulk-template --output ~/devices.csv

# Edit the CSV file with device data...

# Execute bulk update
filewave bulk-update --csv ~/devices.csv
```

## Core Concepts

### Platforms

FileWave manages these device types:
- **macOS** — Apple computers
- **Windows** — Microsoft PCs
- **iOS** — iPhones
- **iPadOS** — iPads
- **Android** — Android devices
- **ChromeOS** — Chromebooks
- **tvOS** — Apple TVs

### Device Properties

Every device has:
- **Identity**: name, serial, UDID/IMEI
- **OS**: platform, version, build
- **Hardware**: model, processor, RAM, storage
- **Status**: active/inactive, last seen, enrollment date
- **Management**: group, user, compliance, pending updates

See [API_CAPABILITIES.md](./API_CAPABILITIES.md) for complete field reference.

## Usage Examples

### List All Devices

```bash
filewave query --query-id 1
filewave query --query-id 1 --format json
```

### Filter by Platform

```bash
filewave query --query-id 1 --filter "platform = iOS"
filewave query --query-id 1 --filter "platform = macOS"
```

### Find Stale Devices

```bash
filewave query --query-id 1 --filter "last_seen > 30 days"
```

### Fleet Analytics

```bash
filewave insights --query-id 1
filewave insights --query-id 1 --stale-days 30
filewave insights --query-id 1 --group-by OperatingSystem_name
```

### Search for Device

```bash
filewave device-search "MacBook"
filewave device-search "ABC123"  # Serial number
```

### Device Details & Groups

```bash
filewave device-details "device-name"
filewave hierarchy 213
```

## Bulk Device Updates

The skill supports **batch rename and enrollment user assignment** — commonly needed in school districts when deploying new device shipments.

**Workflow:**
1. Generate CSV template: `filewave bulk-template --output ~/devices.csv`
2. Fill in device serial numbers, new names, and enrollment users
3. Execute: `filewave bulk-update --csv ~/devices.csv`
4. Tool automatically:
   - Validates CSV structure
   - Looks up each device by serial number
   - Updates device name and auth user
   - Handles server busy/timeout with backoff retry
   - Refreshes FileWave model

**Typical use case:**
- Summer: New iPad shipment arrives with 500 devices
- Have student roster with email addresses
- Rename iPads to match roster (`Grade5-Alice-001`, etc.)
- Set auth_username to student email for auto-enrollment

See [BULK_UPDATE.md](./BULK_UPDATE.md) for complete guide including backoff strategy, performance tips, and examples.

## Intelligent Inventory Questions (Future)

The skill is designed to eventually answer questions like:

- "How many iPads have not been seen online in more than 30 days?"
- "Show me all Windows machines needing security updates"
- "How many macOS machines are on Sonoma?"
- "List iOS devices not compliant with policy"
- "Summarize device inventory by platform and status"

See [API_CAPABILITIES.md](./API_CAPABILITIES.md) for details on how these queries work.

## Configuration

### Environment Variables

- `FILEWAVE_SERVER` — Server hostname (e.g., `filewave.company.com`)
- `FILEWAVE_TOKEN` — API token from Admin Console

### Command-Line Options

```
--profile NAME      Select server profile
--format [text|json] Output format (default: text)
```

## API Reference

The skill wraps the FileWave REST API.

**Swagger/OpenAPI docs:** `https://your-server/filewave/api/doc/`

### Endpoints Used

- `GET /api/inv/api/v1/query_result/{query_id}` — Inventory Query results
- `GET /api/devices/v1/devices/{id}` — Device details
- `GET /api/devices/internal/devices/{id}/groups` — Device group memberships
- `GET /api/search/v1/global?query={term}&limit={n}` — Global device search
- `PATCH /api/devices/v1/devices/{id}` — Update device (name, auth_username)
- `POST /filewave/api/fwserver/update_model` — Refresh model after changes

## Current Scope

**v1.1 features (complete):**
- ✅ Device listing with natural language filters
- ✅ Device search and detail lookup
- ✅ Device hierarchy and clone analysis
- ✅ Fleet analytics (platform breakdown, stale devices)
- ✅ Bulk device updates (school district workflow)
- ✅ Multi-server comparison
- ✅ Session tracking with named references

**Future (v2+):** Management operations, deployments, policies, MDM commands.

## Troubleshooting

### 404 Not Found on API Calls

→ Verify Inventory Query ID exists in FileWave Admin Console

### 401/403 Authorization

```
ERROR: 401 Unauthorized
```

→ Check API token validity and ensure account has API permissions.

### No Data Returned

→ Verify Inventory Query is configured and contains devices

## Files

- `filewave` — Main CLI script (Python 3)
- `SKILL.md` — Skill description (OpenClaw requirement)
- `manifest.json` — Clawhub manifest
- `lib/` — Python modules (api_utils, config_manager, query_parser, device_cache, bulk_update_handler, device_hierarchy, device_analytics, session_data_manager, onboarding)
- `docs/` — Documentation (README, CLI_REFERENCE, BULK_UPDATE, API_CAPABILITIES, CREDENTIAL_ARCHITECTURE, SESSION_DATA_MANAGER, ONBOARDING)
- `development/` — Internal development notes and phase history

### docs/SESSION_DATA_MANAGER.md

# Session Data Segregation Strategy

## Problem

In conversational use, when querying multiple FileWave servers in the same session:

```
Me: "Show me all macOS devices"
Kit: [queries lab server, returns 5 devices]

Me: "Compare that to production"
Kit: [queries production server, returns 12 devices]

Me: "Which server has more?"
Kit: ??? [at risk of mixing data]
```

Without explicit segregation, I (Kit) could:
- Forget which data came from which server
- Accidentally compare data from wrong servers
- Return incorrect aggregations

## Solution: Session Data Registry

Keep an **in-session data registry** that tracks:
1. Every query executed
2. Source server for each result
3. Timestamp of each query
4. Query ID used
5. Device count
6. Named references for cross-server comparison

### Data Structure

```python
session_data = {
    "queries": [
        {
            "id": 1,
            "timestamp": "2026-02-12T10:15:00Z",
            "server": "lab",
            "profile": "lab",
            "query_id": 1,
            "device_count": 5,
            "devices": [...],
            "reference": "lab_macos"  # User-friendly name
        },
        {
            "id": 2,
            "timestamp": "2026-02-12T10:16:00Z",
            "server": "production",
            "profile": "production",
            "query_id": 1,
            "device_count": 12,
            "devices": [...],
            "reference": "prod_macos"  # User-friendly name
        }
    ]
}
```

### Session Manager Implementation

```python
class SessionDataManager:
    def __init__(self):
        self.queries = []
        self.result_index = {}  # Reference → query data
    
    def record_query(self, server, profile, query_id, devices, reference=None):
        """Record a query result with full context."""
        query_result = {
            "id": len(self.queries) + 1,
            "timestamp": datetime.utcnow().isoformat(),
            "server": server,
            "profile": profile,
            "query_id": query_id,
            "device_count": len(devices),
            "devices": devices,
            "reference": reference or f"query_{len(self.queries)+1}"
        }
        self.queries.append(query_result)
        self.result_index[query_result["reference"]] = query_result
        return query_result
    
    def get_reference(self, ref):
        """Retrieve data by reference name."""
        return self.result_index.get(ref)
    
    def list_queries(self):
        """Show all queries in this session."""
        for q in self.queries:
            print(f"[{q['id']}] {q['reference']}: {q['device_count']} devices from {q['server']}")
    
    def compare(self, ref1, ref2):
        """Compare two result sets with source context."""
        q1 = self.result_index.get(ref1)
        q2 = self.result_index.get(ref2)
        
        if not (q1 and q2):
            return None
        
        return {
            "query1": {"reference": ref1, "server": q1["server"], "count": q1["device_count"]},
            "query2": {"reference": ref2, "server": q2["server"], "count": q2["device_count"]},
            "difference": q2["device_count"] - q1["device_count"]
        }
```

## Response Format with Server Context

### Single Server Query

```
Query: [lab] Inventory Query #1
Timestamp: 2026-02-12 10:15:00 UTC
Result Reference: lab_query

Found 5 devices (from lab):
  • Device1
  • Device2
  ...
```

### Multi-Server Comparison

```
Comparing production vs lab:

Lab [lab_query]:
  - Query ID: 1
  - Devices: 5
  - Last updated: 2026-02-12 10:15:00 UTC

Production [prod_query]:
  - Query ID: 1
  - Devices: 12
  - Last updated: 2026-02-12 10:16:00 UTC

Difference: Production has 7 more devices than lab
```

## Conversation Flow Example

**With explicit data segregation:**

```
Me: "Show macOS devices from lab"

Kit: Recording query [lab_macos]
     Querying lab server...
     
     ✓ Lab Inventory (lab_macos): 5 macOS devices
       • Device1 (Monterey)
       • Device2 (Sonoma)
       • Device3 (Sequoia)
       • Device4 (Tahoe)
       • Device5 (Monterey)

Me: "Now check production"

Kit: Recording query [prod_macos]
     Querying production server...
     
     ✓ Production Inventory (prod_macos): 12 macOS devices
       • DeviceA (Sonoma)
       • DeviceB (Sequoia)
       ... (10 more)

Me: "Which server has more devices?"

Kit: Comparing [lab_macos] vs [prod_macos]
     
     Lab:        5 devices
     Production: 12 devices
     
     Production has 7 more macOS devices.
     
     (Using explicitly tracked data from queries recorded above)

Me: "Show me stale devices (not seen in 30 days) from both"

Kit: Querying both servers...
     
     Lab stale (30+ days) [lab_stale]:
       • OldDevice1 (last seen 45 days ago)
       • OldDevice2 (last seen 60 days ago)
     
     Production stale (30+ days) [prod_stale]:
       • OldProdDevice1 (last seen 50 days ago)
       • OldProdDevice2 (last seen 35 days ago)
       • OldProdDevice3 (last seen 90 days ago)
     
     Stale device summary:
       Lab:        2 stale devices
       Production: 3 stale devices
       
       (Tracked via [lab_stale] and [prod_stale])
```

## Visual Segregation in Chat

### Color/Badge Approach (if supported)

```
🏷️ [lab] macOS inventory
   Devices: 5
   • Device1 (Monterey)
   • Device2 (Sonoma)

🏷️ [production] macOS inventory
   Devices: 12
   • DeviceA (Sonoma)
   • DeviceB (Sequoia)

⚖️ Comparison: Production has 7 more
```

### Plain Text Approach (Signal safe)

```
=== Lab Server (lab_macos) ===
Devices: 5
• Device1 (Monterey)
• Device2 (Sonoma)

=== Production Server (prod_macos) ===
Devices: 12
• DeviceA (Sonoma)
• DeviceB (Sequoia)

--- Comparison ---
Production: +7 devices
```

## Query Reference Naming

Automatic generation helps track queries:

```
[lab_macos]
[prod_macos]
[lab_stale_30days]
[prod_stale_30days]
[lab_vs_prod_compliance]
```

Or user-provided names:

```
Me: "Check iOS devices on lab (call it lab_ios_fleet)"

Kit: Recording query [lab_ios_fleet]
     ...
```

## Preventing Confusion

### Explicit Query Log

At any point, I can show what's been tracked:

```
Me: "What have we queried so far?"

Kit: Session Query Log:
     [1] lab_macos        → Lab, 5 devices (2026-02-12 10:15:00)
     [2] prod_macos       → Production, 12 devices (2026-02-12 10:16:00)
     [3] lab_stale_30days → Lab, 2 devices (2026-02-12 10:17:00)
```

### Validation Before Cross-Server Operations

Before comparing or aggregating:

```
# Pseudocode in Python
def compare_results(ref1, ref2):
    q1 = session.get_reference(ref1)
    q2 = session.get_reference(ref2)
    
    # Validation
    if q1["server"] == q2["server"]:
        print(f"Warning: Both queries from {q1['server']}")
        print("Comparing data from same server. Did you mean different servers?")
    
    # Proceed with explicit source tracking
    return {
        "source1": q1["server"],
        "source2": q2["server"],
        "comparison": ...
    }
```

## Implementation Plan

### Phase 1: Session Registry
- [ ] SessionDataManager class
- [ ] Record all queries with metadata
- [ ] Provide query history
- [ ] Reference tracking

### Phase 2: Response Formatting
- [ ] Include server context in all responses
- [ ] Named references for queries
- [ ] Visual separation in chat

### Phase 3: Cross-Server Operations
- [ ] Compare function with validation
- [ ] Aggregation across servers (with source tracking)
- [ ] Safe multi-server analysis

## Benefits

✅ **No confusion** — Always know which server data came from  
✅ **Traceable** — Full history of queries in session  
✅ **Safe comparisons** — Validate before cross-server operations  
✅ **Referenceable** — Can refer back to earlier queries  
✅ **Explicit** — User and Kit both see server context  
✅ **Scalable** — Works with 1 server or 10 servers  

## Example Session Log

```
Session: 2026-02-12_10-15-00
User: Josh Levitsky
Server Profiles Available: [lab, production, test]

Query #1 [lab_macos]
  Time: 10:15:00
  Server: lab
  QueryID: 1
  Result: 5 devices
  
Query #2 [prod_macos]
  Time: 10:16:00
  Server: production
  QueryID: 1
  Result: 12 devices

Comparison #1 [lab_vs_prod_macos]
  Query1: [lab_macos] (lab, 5)
  Query2: [prod_macos] (production, 12)
  Result: Production +7 devices

Query #3 [lab_stale]
  Time: 10:17:00
  Server: lab
  QueryID: 2
  Filter: last_seen > 30 days
  Result: 2 devices

Summary:
  Total queries: 3
  Servers queried: lab (2), production (1)
  Data operations: 1 comparison
```

## Notes

- **Not a database** — Session data lives in memory, cleared when session ends
- **For conversation** — Designed for interactive Q&A with Kit
- **Prevents accidents** — Explicit tracking prevents mixing data
- **Audit trail** — Full history in session for verification


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jlevitsk",
  "slug": "filewave",
  "displayName": "Filewave",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771283187542,
    "commit": "https://github.com/openclaw/skills/commit/95d742ea1653f862adb177fd65b403ced9600c27"
  },
  "history": []
}
```

### lib/api_utils.py

```python
#!/usr/bin/env python3
"""
Shared API utilities for FileWave skill.

Consolidates common patterns:
- URL normalization
- Session creation with auth headers
- Safe API requests with error handling
- Exponential backoff retry logic
"""

import time
import requests
import sys
from typing import Callable, Tuple, Optional, Any


def normalize_server_url(server: str) -> str:
    """
    Ensure server URL has https:// prefix and no trailing slash.
    
    Args:
        server: Server hostname or URL (e.g., "filewave.company.com" or "https://filewave.company.com/")
    
    Returns:
        Normalized URL (e.g., "https://filewave.company.com")
    """
    if not server.startswith(("http://", "https://")):
        server = f"https://{server}"
    return server.rstrip("/")


def create_filewave_session(token: str) -> requests.Session:
    """
    Create requests session with FileWave API headers.
    
    Args:
        token: FileWave API token (Bearer token)
    
    Returns:
        Configured requests.Session with auth headers
    """
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    })
    return session


def safe_api_request(
    session: requests.Session,
    method: str,
    url: str,
    on_error_callback: Optional[Callable] = None,
    **kwargs
) -> Tuple[bool, Optional[Any]]:
    """
    Execute API request with consistent error handling.
    
    Args:
        session: requests.Session configured with auth headers
        method: HTTP method ("get", "post", "patch", etc.)
        url: Full URL to request
        on_error_callback: Optional function to call on error (e.g., cache clearing)
        **kwargs: Additional args to pass to requests (json, params, etc.)
    
    Returns:
        Tuple of (success: bool, response_data: dict or None)
        - success=True, response_data=parsed JSON
        - success=False, response_data=None
    """
    try:
        # Route to correct HTTP method
        if method.lower() == "get":
            resp = session.get(url, timeout=10, **kwargs)
        elif method.lower() == "post":
            resp = session.post(url, timeout=10, **kwargs)
        elif method.lower() == "patch":
            resp = session.patch(url, timeout=10, **kwargs)
        elif method.lower() == "delete":
            resp = session.delete(url, timeout=10, **kwargs)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")
        
        # Raise for HTTP errors
        resp.raise_for_status()
        
        # Return JSON response
        try:
            return True, resp.json()
        except ValueError:
            # Some responses may be empty
            return True, None
    
    except requests.exceptions.Timeout:
        print(f"API timeout ({method} {url})", file=sys.stderr)
        if on_error_callback:
            on_error_callback()
        return False, None
    
    except requests.exceptions.HTTPError as e:
        print(f"API HTTP error ({method} {url}): {e.response.status_code}", file=sys.stderr)
        if on_error_callback:
            on_error_callback()
        return False, None
    
    except requests.exceptions.RequestException as e:
        print(f"API request error ({method} {url}): {e}", file=sys.stderr)
        if on_error_callback:
            on_error_callback()
        return False, None


def api_call_with_backoff(
    func: Callable[[], Tuple[Optional[bool], Optional[str]]],
    initial_backoff_ms: int = 100,
    max_backoff_ms: int = 2000,
    timeout_seconds: int = 120,
    verbose: bool = True
) -> Tuple[bool, str]:
    """
    Execute callable with exponential backoff retry logic.
    
    Designed for API calls that may be throttled (HTTP 429, 503, 504).
    Retries with exponential backoff until timeout or success.
    
    Args:
        func: Callable that returns (success: bool|None, message: str)
              - Returns (True, msg) → success, return immediately
              - Returns (False, msg) → permanent failure, return immediately
              - Returns (None, None) → retry signal, continue backoff
        initial_backoff_ms: Starting backoff delay (100ms default)
        max_backoff_ms: Maximum backoff delay (2000ms default)
        timeout_seconds: Overall timeout (120s default = 2 minutes)
        verbose: Print backoff messages to stderr
    
    Returns:
        Tuple of (success: bool, message: str)
    
    Example:
        def patch_device():
            resp = session.patch(url, json={"name": "New Name"})
            if resp.status_code == 200:
                return True, "Updated"
            elif resp.status_code in [429, 503, 504]:
                return None, None  # Retry signal
            else:
                return False, f"HTTP {resp.status_code}"
        
        success, msg = api_call_with_backoff(patch_device)
    """
    start_time = time.time()
    attempt = 0
    
    while True:
        elapsed = time.time() - start_time
        if elapsed > timeout_seconds:
            return False, f"Timeout after {timeout_seconds}s"
        
        # Call the function
        result = func()
        
        if result is None:
            return False, "Function returned None (expected tuple)"
        
        success, message = result
        
        # Success: return immediately
        if success is True:
            return True, message
        
        # Permanent failure: return immediately
        if success is False:
            return False, message
        
        # Retry signal (success is None): backoff and try again
        if success is None:
            delay_ms = min(initial_backoff_ms * (2 ** attempt), max_backoff_ms)
            delay_s = delay_ms / 1000.0
            
            if verbose:
                print(f"    Retrying with backoff {delay_s:.2f}s...", file=sys.stderr)
            
            time.sleep(delay_s)
            attempt += 1
            continue


# Example usage patterns (for development docs):

"""
Pattern 1: URL normalization
    server = normalize_server_url("filewave.company.com")
    # Result: "https://filewave.company.com"

Pattern 2: Session creation
    session = create_filewave_session(token)
    # Session now has Authorization header set

Pattern 3: Safe API request
    success, data = safe_api_request(
        session,
        "get",
        "https://filewave.company.com/api/devices/v1/devices/123"
    )
    if success:
        print(data["name"])

Pattern 4: Backoff retry
    def update_device():
        resp = session.patch(url, json={"name": "New"})
        if resp.status_code == 200:
            return True, "Success"
        elif resp.status_code in [429, 503, 504]:
            return None, None  # Retry
        else:
            return False, f"HTTP {resp.status_code}"
    
    success, msg = api_call_with_backoff(update_device)
"""
```

### lib/bulk_update_handler.py

```python
#!/usr/bin/env python3
"""
Bulk Device Update Handler for FileWave Skill

Handles school district summer workflows:
- CSV input: SerialNumber, DeviceName, EnrollmentUser
- Device lookup by serial number
- Bulk PATCH operations with backoff/retry
- Model refresh after completion
"""

import csv
import json
import sys
import time
import requests
from pathlib import Path
from typing import Optional, Dict, List, Tuple, Any
from datetime import datetime, timezone

from device_cache import DeviceCache, DeviceLookup
from api_utils import normalize_server_url, create_filewave_session, api_call_with_backoff


class BulkUpdateValidator:
    """Validate CSV structure and content."""
    
    REQUIRED_COLUMNS = ["SerialNumber", "DeviceName", "EnrollmentUser"]
    
    @staticmethod
    def validate_csv_file(csv_path: Path) -> Tuple[bool, str]:
        """
        Validate CSV file structure.
        
        Returns: (is_valid, error_message)
        """
        if not csv_path.exists():
            return False, f"CSV file not found: {csv_path}"
        
        try:
            with open(csv_path, "r") as f:
                reader = csv.DictReader(f)
                
                if not reader.fieldnames:
                    return False, "CSV file is empty"
                
                # Check required columns
                fieldnames = reader.fieldnames
                missing = set(BulkUpdateValidator.REQUIRED_COLUMNS) - set(fieldnames)
                if missing:
                    return False, f"Missing required columns: {', '.join(missing)}"
                
                # Check for data rows
                rows = list(reader)
                if not rows:
                    return False, "CSV file has no data rows"
                
                # Validate each row
                for i, row in enumerate(rows, start=2):  # Start at 2 (header is row 1)
                    serial = (row.get("SerialNumber") or "").strip()
                    name = (row.get("DeviceName") or "").strip()
                    user = (row.get("EnrollmentUser") or "").strip()
                    
                    if not serial:
                        return False, f"Row {i}: SerialNumber is empty"
                    if not name:
                        return False, f"Row {i}: DeviceName is empty"
                    if not user:
                        return False, f"Row {i}: EnrollmentUser is empty"
                
                return True, f"Valid CSV with {len(rows)} device(s)"
        
        except csv.Error as e:
            return False, f"CSV parsing error: {e}"
        except Exception as e:
            return False, f"Validation error: {e}"
    
    @staticmethod
    def load_csv(csv_path: Path) -> Optional[List[Dict[str, str]]]:
        """Load and parse CSV file."""
        try:
            rows = []
            with open(csv_path, "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    rows.append({
                        "serial": (row.get("SerialNumber") or "").strip(),
                        "name": (row.get("DeviceName") or "").strip(),
                        "user": (row.get("EnrollmentUser") or "").strip(),
                    })
            return rows
        except Exception as e:
            print(f"Error loading CSV: {e}", file=sys.stderr)
            return None


class BulkUpdateExecutor:
    """Execute bulk device updates with retry logic."""
    
    def __init__(self, server: str, token: str, cache: Optional[DeviceCache] = None):
        self.server = normalize_server_url(server)
        self.token = token
        self.cache = cache or DeviceCache()
        self.lookup = DeviceLookup(self.server, self.token, self.cache)
        self.session = create_filewave_session(token)
    
    def _update_device_name(self, device_id: int, new_name: str) -> Tuple[bool, str]:
        """
        PATCH device name with backoff/retry.
        
        Returns: (success, message)
        """
        url = f"{self.server}/filewave/api/devices/v1/devices/{device_id}"
        payload = {"name": new_name}
        
        def patch_name():
            try:
                resp = self.session.patch(url, json=payload, timeout=10)
                if resp.status_code == 200:
                    return True, "Name updated"
                elif resp.status_code in [429, 503, 504]:
                    return None, None  # Retry signal
                else:
                    return False, f"HTTP {resp.status_code}: {resp.text[:100]}"
            except requests.exceptions.RequestException as e:
                return False, f"Request error: {str(e)[:100]}"
        
        return api_call_with_backoff(patch_name)
    
    def _update_device_auth_user(self, device_id: int, auth_user: str) -> Tuple[bool, str]:
        """
        PATCH device auth_username with backoff/retry.
        
        Returns: (success, message)
        """
        url = f"{self.server}/filewave/api/devices/v1/devices/{device_id}"
        payload = {"auth_username": auth_user}
        
        def patch_auth():
            try:
                resp = self.session.patch(url, json=payload, timeout=10)
                if resp.status_code == 200:
                    return True, "Auth user updated"
                elif resp.status_code in [429, 503, 504]:
                    return None, None  # Retry signal
                else:
                    return False, f"HTTP {resp.status_code}: {resp.text[:100]}"
            except requests.exceptions.RequestException as e:
                return False, f"Request error: {str(e)[:100]}"
        
        return api_call_with_backoff(patch_auth)
    
    def _refresh_model(self) -> Tuple[bool, str]:
        """
        POST to /filewave/api/fwserver/update_model with backoff/retry.
        
        Returns: (success, message)
        """
        url = f"{self.server}/filewave/api/fwserver/update_model"
        
        def refresh():
            try:
                resp = self.session.post(url, json={}, timeout=10)
                if resp.status_code in [200, 204]:
                    return True, "Model refreshed"
                elif resp.status_code in [429, 503, 504]:
                    return None, None  # Retry signal
                else:
                    return False, f"HTTP {resp.status_code}: {resp.text[:100]}"
            except requests.exceptions.RequestException as e:
                return False, f"Request error: {str(e)[:100]}"
        
        return api_call_with_backoff(refresh)
    
    def execute(self, devices: List[Dict[str, str]]) -> Dict[str, Any]:
        """
        Execute bulk update.
        
        Args:
            devices: List of {serial, name, user} dicts
        
        Returns: Results summary
        """
        results = {
            "total": len(devices),
            "successful": 0,
            "failed": 0,
            "details": [],
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        
        print(f"\nProcessing {len(devices)} device(s)...\n", file=sys.stderr)
        
        for i, device in enumerate(devices, start=1):
            serial = device["serial"]
            name = device["name"]
            user = device["user"]
            
            print(f"[{i}/{len(devices)}] Serial: {serial}", file=sys.stderr)
            device_result = {
                "serial": serial,
                "name": name,
                "user": user,
                "success": False,
                "messages": []
            }
            
            # Step 1: Lookup device by serial
            print(f"  → Looking up device...", file=sys.stderr, end="")
            lookup_result = self.lookup.search_device(serial)
            
            if not lookup_result:
                device_result["messages"].append("Device not found (serial lookup failed)")
                results["details"].append(device_result)
                results["failed"] += 1
                print(" FAILED", file=sys.stderr)
                continue
            
            device_id = lookup_result["id"]
            device_name = lookup_result.get("name", "unknown")
            print(f" Found (ID: {device_id}, name: {device_name})", file=sys.stderr)
            
            # Step 2: Update device name
            print(f"  → Updating name to: {name}", file=sys.stderr, end="")
            success, msg = self._update_device_name(device_id, name)
            device_result["messages"].append(f"Name update: {msg}")
            if not success:
                print(f" FAILED: {msg}", file=sys.stderr)
                results["details"].append(device_result)
                results["failed"] += 1
                continue
            print(" OK", file=sys.stderr)
            
            # Step 3: Update auth username
            print(f"  → Updating auth user to: {user}", file=sys.stderr, end="")
            success, msg = self._update_device_auth_user(device_id, user)
            device_result["messages"].append(f"Auth user update: {msg}")
            if not success:
                print(f" FAILED: {msg}", file=sys.stderr)
                results["details"].append(device_result)
                results["failed"] += 1
                continue
            print(" OK", file=sys.stderr)
            
            # Mark as successful
            device_result["success"] = True
            results["successful"] += 1
            results["details"].append(device_result)
        
        # Step 4: Refresh model
        print(f"\nRefreshing model...", file=sys.stderr, end="")
        success, msg = self._refresh_model()
        if success:
            print(" OK", file=sys.stderr)
            results["model_refresh"] = "success"
        else:
            print(f" WARNING: {msg}", file=sys.stderr)
            results["model_refresh"] = f"warning: {msg}"
        
        print(f"\nResults: {results['successful']}/{results['total']} successful, {results['failed']} failed\n", 
              file=sys.stderr)
        
        return results


def generate_csv_template(output_path: Path) -> bool:
    """
    Generate a CSV template for bulk device update.
    
    Returns: True if successful
    """
    try:
        with open(output_path, "w", newline="") as f:
            writer = csv.writer(f)
            
            # Header
            writer.writerow([
                "SerialNumber",
                "DeviceName",
                "EnrollmentUser"
            ])
            
            # Example rows
            writer.writerow([
                "DMPPT57WHP50",
                "Student-iPad-001",
                "student@district.edu"
            ])
            writer.writerow([
                "F9FYD15YLMX0",
                "Teacher-iPad-001",
                "teacher@district.edu"
            ])
        
        print(f"CSV template generated: {output_path}", file=sys.stderr)
        return True
    except Exception as e:
        print(f"Error generating template: {e}", file=sys.stderr)
        return False


# Example usage
if __name__ == "__main__":
    # Generate template
    template_path = Path.home() / "Desktop" / "bulk_update_template.csv"
    generate_csv_template(template_path)
    print(f"Template saved to: {template_path}")
```

### lib/config_manager.py

```python
#!/usr/bin/env python3
"""
Configuration manager for FileWave profiles.

Handles reading/writing ~/.filewave/config with multiple server profiles.
Supports environment variable overrides for CI/CD.
"""

import os
import sys
import json
from pathlib import Path
from typing import Optional, Dict, List
import configparser


class FileWaveConfig:
    """Manage FileWave server profiles."""
    
    CONFIG_DIR = Path.home() / ".filewave"
    CONFIG_FILE = CONFIG_DIR / "config"
    DEFAULT_SECTION = "default"
    
    def __init__(self):
        self.config = configparser.ConfigParser()
        self.loaded = False
        self._load_config()
    
    def _load_config(self):
        """Load config file if it exists."""
        if self.CONFIG_FILE.exists():
            try:
                self.config.read(self.CONFIG_FILE)
                self.loaded = True
            except Exception as e:
                print(f"Error reading config file: {e}", file=sys.stderr)
                self.loaded = False
    
    def get_profile(self, profile_name: Optional[str] = None) -> Optional[Dict[str, str]]:
        """Get profile by name, or default if not specified.
        
        Priority:
        1. profile_name parameter
        2. FILEWAVE_PROFILE env var
        3. [default] profile = ... in config
        4. First profile found
        """
        # Use provided profile name
        if profile_name:
            return self._get_profile_by_name(profile_name)
        
        # Check env var override
        if os.getenv("FILEWAVE_PROFILE"):
            return self._get_profile_by_name(os.getenv("FILEWAVE_PROFILE"))
        
        # Check config file default
        if self.config.has_section(self.DEFAULT_SECTION):
            default_name = self.config.get(self.DEFAULT_SECTION, "profile", fallback=None)
            if default_name:
                return self._get_profile_by_name(default_name)
        
        # Fall back to first profile
        profiles = self.list_profiles()
        if profiles:
            return self._get_profile_by_name(profiles[0])
        
        return None
    
    def _get_profile_by_name(self, profile_name: str) -> Optional[Dict[str, str]]:
        """Get specific profile from config."""
        # Check env var override first (FILEWAVE_SERVER + FILEWAVE_TOKEN)
        if os.getenv("FILEWAVE_SERVER") and os.getenv("FILEWAVE_TOKEN"):
            return {
                "server": os.getenv("FILEWAVE_SERVER"),
                "token": os.getenv("FILEWAVE_TOKEN"),
                "profile": "(env override)",
                "from_env": True,
            }
        
        # Check config file
        if not self.config.has_section(profile_name):
            print(f"ERROR: Profile '{profile_name}' not found in {self.CONFIG_FILE}", file=sys.stderr)
            return None
        
        server = self.config.get(profile_name, "server", fallback=None)
        token = self.config.get(profile_name, "token", fallback=None)
        
        if not server or not token:
            print(f"ERROR: Profile '{profile_name}' missing server or token", file=sys.stderr)
            return None
        
        return {
            "profile": profile_name,
            "server": server,
            "token": token,
            "description": self.config.get(profile_name, "description", fallback=""),
            "from_env": False,
        }
    
    def list_profiles(self) -> List[str]:
        """List all available profiles (exclude [default] section)."""
        profiles = []
        for section in self.config.sections():
            if section != self.DEFAULT_SECTION:
                profiles.append(section)
        return sorted(profiles)
    
    def get_default_profile(self) -> Optional[str]:
        """Get default profile name."""
        if self.config.has_section(self.DEFAULT_SECTION):
            return self.config.get(self.DEFAULT_SECTION, "profile", fallback=None)
        return None
    
    def add_profile(self, name: str, server: str, token: str, description: str = ""):
        """Add or update a profile."""
        if not self.config.has_section(name):
            self.config.add_section(name)
        
        self.config.set(name, "server", server)
        self.config.set(name, "token", token)
        if description:
            self.config.set(name, "description", description)
        
        self._save_config()
    
    def set_default_profile(self, name: str):
        """Set default profile."""
        if not self.config.has_section(self.DEFAULT_SECTION):
            self.config.add_section(self.DEFAULT_SECTION)
        
        self.config.set(self.DEFAULT_SECTION, "profile", name)
        self._save_config()
    
    def delete_profile(self, name: str):
        """Remove a profile."""
        if self.config.has_section(name):
            self.config.remove_section(name)
            self._save_config()
    
    def _save_config(self):
        """Save config to file with proper permissions."""
        self.CONFIG_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
        
        with open(self.CONFIG_FILE, "w") as f:
            self.config.write(f)
        
        # Set permissions to 600 (user read/write only)
        os.chmod(self.CONFIG_FILE, 0o600)
    
    def print_profiles(self):
        """Print all profiles in readable format."""
        default = self.get_default_profile()
        profiles = self.list_profiles()
        
        if not profiles:
            print("No profiles configured.")
            print(f"\nCreate one at: {self.CONFIG_FILE}")
            print("""
Example:
[lab]
server = filewave.company.com
token = your_token_here

[production]
server = filewave.company.com
token = production_token_here
""")
            return
        
        print(f"Configured profiles:\n")
        for profile in profiles:
            profile_data = self._get_profile_by_name(profile)
            is_default = " (default)" if profile == default else ""
            description = f" — {profile_data['description']}" if profile_data.get('description') else ""
            print(f"  {profile}{is_default}{description}")
            print(f"    Server: {profile_data['server']}")
            print(f"    Token:  {profile_data['token'][:10]}..." if len(profile_data['token']) > 10 else f"    Token:  {profile_data['token']}")
            print()


def setup_wizard():
    """Interactive setup for creating a profile."""
    config = FileWaveConfig()
    
    print("FileWave Profile Setup\n")
    print(f"Config file: {config.CONFIG_FILE}\n")
    
    profile_name = input("Profile name (e.g., 'lab', 'production'): ").strip()
    if not profile_name:
        print("Profile name required.")
        return
    
    server = input("Server URL (e.g., 'filewave.company.com'): ").strip()
    if not server:
        print("Server URL required.")
        return
    
    # Normalize server URL
    if not server.startswith("http"):
        server = f"https://{server}"
    
    token = input("API Token (from FileWave Admin Console): ").strip()
    if not token:
        print("API Token required.")
        return
    
    description = input("Description (optional): ").strip()
    
    # Add profile
    config.add_profile(profile_name, server, token, description)
    
    # Set as default if first profile
    if not config.get_default_profile():
        config.set_default_profile(profile_name)
        print(f"\nProfile '{profile_name}' created and set as default.")
    else:
        print(f"\nProfile '{profile_name}' created.")
    
    print(f"Config saved to: {config.CONFIG_FILE}")
    print(f"Permissions: 600 (user read/write only)")


# Example usage
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "setup":
        setup_wizard()
    else:
        config = FileWaveConfig()
        config.print_profiles()
```

### lib/device_analytics.py

```python
#!/usr/bin/env python3
"""
Device analytics module for FileWave skill — Phase 5: Intelligence & Analytics.

Provides aggregation, grouping, and insight generation from inventory query data.
All operations are read-only and non-destructive.

Features:
- OS platform breakdown (macOS, Windows, iOS, Android, ChromeOS, etc.)
- OS version distribution within each platform
- Stale device detection (not seen in N days)
- Fleet summary statistics
"""

import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Tuple


# ── OS Platform Classification ──────────────────────────────────────────────

# Map OperatingSystem_name prefixes to canonical platform names
PLATFORM_PATTERNS = [
    (re.compile(r"^macOS", re.IGNORECASE), "macOS"),
    (re.compile(r"^iOS", re.IGNORECASE), "iOS"),
    (re.compile(r"^iPadOS", re.IGNORECASE), "iPadOS"),
    (re.compile(r"^Windows", re.IGNORECASE), "Windows"),
    (re.compile(r"^Android", re.IGNORECASE), "Android"),
    (re.compile(r"^Chrome\s*OS", re.IGNORECASE), "ChromeOS"),
    (re.compile(r"^tvOS", re.IGNORECASE), "tvOS"),
    (re.compile(r"^watchOS", re.IGNORECASE), "watchOS"),
    (re.compile(r"^Linux", re.IGNORECASE), "Linux"),
]


def classify_platform(os_name: str) -> str:
    """Classify an OperatingSystem_name into a canonical platform.

    Args:
        os_name: Raw OS name from FileWave (e.g., "macOS 14 Sonoma")

    Returns:
        Canonical platform string (e.g., "macOS") or "Unknown"
    """
    if not os_name:
        return "Unknown"
    for pattern, platform in PLATFORM_PATTERNS:
        if pattern.search(os_name):
            return platform
    return "Unknown"


def parse_os_version(os_name: str, os_version: Optional[str] = None) -> str:
    """Extract a human-friendly OS version label.

    Prefers OperatingSystem_version when available, falls back to parsing
    the full OperatingSystem_name.

    Examples:
        ("macOS 14 Sonoma", "14.5")      → "14.5 (Sonoma)"
        ("macOS 15 Sequoia", "15.1.0")   → "15.1.0 (Sequoia)"
        ("Windows 10 Pro", None)          → "Windows 10 Pro"
        ("iOS", "17.2.1")                 → "17.2.1"
    """
    # macOS has nice codenames embedded in the name field
    codename_match = re.search(
        r"macOS\s+\d+\s+(\w+)", os_name or "", re.IGNORECASE
    )
    codename = codename_match.group(1) if codename_match else None

    if os_version:
        if codename:
            return f"{os_version} ({codename})"
        return os_version

    # Fallback: use the raw name
    return os_name or "Unknown"


# ── Device Row Helpers ──────────────────────────────────────────────────────

def rows_to_dicts(fields: List[str], values: List[List[Any]]) -> List[Dict[str, Any]]:
    """Convert FileWave column-oriented response to list of dicts."""
    return [
        {fields[i]: (row[i] if i < len(row) else None) for i in range(len(fields))}
        for row in values
    ]


def _get_field(device: Dict[str, Any], *candidates: str) -> Optional[str]:
    """Return the first non-None value from candidate field names."""
    for key in candidates:
        val = device.get(key)
        if val is not None:
            return str(val)
    return None


# ── Analytics Classes ───────────────────────────────────────────────────────

class PlatformBreakdown:
    """Aggregated platform/version counts."""

    def __init__(self):
        # platform → {version_label → count}
        self.platforms: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
        self.total = 0

    def add_device(self, device: Dict[str, Any]):
        os_name = _get_field(device, "OperatingSystem_name", "os_name")
        os_version = _get_field(device, "OperatingSystem_version", "os_version")

        platform = classify_platform(os_name)
        version_label = parse_os_version(os_name, os_version)

        self.platforms[platform][version_label] += 1
        self.total += 1

    def platform_totals(self) -> List[Tuple[str, int]]:
        """Return [(platform, count)] sorted by count descending."""
        totals = [(p, sum(vers.values())) for p, vers in self.platforms.items()]
        return sorted(totals, key=lambda x: -x[1])

    def version_breakdown(self, platform: str) -> List[Tuple[str, int]]:
        """Return [(version_label, count)] for a platform, sorted by count desc."""
        vers = self.platforms.get(platform, {})
        return sorted(vers.items(), key=lambda x: -x[1])

    def format_text(self, *, show_versions: bool = True, indent: int = 2) -> str:
        """Pretty-print the breakdown."""
        pad = " " * indent
        lines = [f"Fleet Summary: {self.total} device(s)\n"]

        for platform, count in self.platform_totals():
            pct = (count / self.total * 100) if self.total else 0
            lines.append(f"{pad}{platform}: {count} ({pct:.0f}%)")

            if show_versions:
                for ver, vcount in self.version_breakdown(platform):
                    lines.append(f"{pad}  • {ver}: {vcount}")

        return "\n".join(lines)

    def to_dict(self) -> Dict[str, Any]:
        """Serializable dict for JSON output."""
        result = {"total": self.total, "platforms": {}}
        for platform, count in self.platform_totals():
            result["platforms"][platform] = {
                "count": count,
                "versions": dict(self.version_breakdown(platform)),
            }
        return result


class StaleDeviceReport:
    """Find devices not seen in N days."""

    def __init__(self, threshold_days: int = 30):
        self.threshold_days = threshold_days
        self.stale: List[Dict[str, Any]] = []
        self.active: List[Dict[str, Any]] = []
        self.unknown: List[Dict[str, Any]] = []  # no last-seen data

    def analyze(self, devices: List[Dict[str, Any]]):
        now = datetime.now(timezone.utc)
        cutoff = now - timedelta(days=self.threshold_days)

        for device in devices:
            last_seen_raw = _get_field(
                device,
                "Client_last_connected_to_fwxserver",
                "last_connected",
                "last_seen",
            )
            if not last_seen_raw:
                self.unknown.append(device)
                continue

            try:
                # ISO 8601 parse (handles 'Z' suffix and +00:00)
                last_seen_str = last_seen_raw.replace("Z", "+00:00")
                last_seen = datetime.fromisoformat(last_seen_str)
                if last_seen.tzinfo is None:
                    last_seen = last_seen.replace(tzinfo=timezone.utc)
            except (ValueError, TypeError):
                self.unknown.append(device)
                continue

            if last_seen < cutoff:
                self.stale.append(device)
            else:
                self.active.append(device)

    def format_text(self, indent: int = 2) -> str:
        pad = " " * indent
        total = len(self.stale) + len(self.active) + len(self.unknown)
        lines = [
            f"Stale Device Report (>{self.threshold_days} days)\n",
            f"{pad}Active:  {len(self.active)}",
            f"{pad}Stale:   {len(self.stale)}",
            f"{pad}Unknown: {len(self.unknown)}",
            f"{pad}Total:   {total}",
        ]

        if self.stale:
            lines.append(f"\n{pad}Stale Devices:")
            for device in self.stale[:20]:
                name = _get_field(device, "Client_device_name", "name") or "?"
                last_seen = _get_field(
                    device,
                    "Client_last_connected_to_fwxserver",
                    "last_connected",
                )
                lines.append(f"{pad}  • {name} (last seen: {last_seen})")
            if len(self.stale) > 20:
                lines.append(f"{pad}  ... and {len(self.stale) - 20} more")

        return "\n".join(lines)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "threshold_days": self.threshold_days,
            "active": len(self.active),
            "stale": len(self.stale),
            "unknown": len(self.unknown),
            "stale_devices": [
                {
                    "name": _get_field(d, "Client_device_name", "name"),
                    "last_seen": _get_field(
                        d, "Client_last_connected_to_fwxserver", "last_connected"
                    ),
                }
                for d in self.stale
            ],
        }


class DeviceInsights:
    """High-level analytics runner: call with raw API response data."""

    def __init__(self, fields: List[str], values: List[List[Any]]):
        self.devices = rows_to_dicts(fields, values)
        self.fields = fields

    @classmethod
    def from_device_dicts(cls, devices: List[Dict[str, Any]]):
        """Create from pre-parsed device dicts (e.g., from FileWaveClient.query_inventory)."""
        instance = cls.__new__(cls)
        instance.devices = devices
        instance.fields = list(devices[0].keys()) if devices else []
        return instance

    def platform_breakdown(self) -> PlatformBreakdown:
        breakdown = PlatformBreakdown()
        for device in self.devices:
            breakdown.add_device(device)
        return breakdown

    def stale_report(self, threshold_days: int = 30) -> StaleDeviceReport:
        report = StaleDeviceReport(threshold_days)
        report.analyze(self.devices)
        return report

    def field_summary(self, field: str) -> Dict[str, int]:
        """Generic count-by for any field."""
        counts: Dict[str, int] = defaultdict(int)
        for device in self.devices:
            val = device.get(field, "Unknown")
            counts[str(val) if val is not None else "Unknown"] += 1
        return dict(sorted(counts.items(), key=lambda x: -x[1]))


# ── Standalone test ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Quick self-test with sample data
    sample_fields = [
        "Client_device_name",
        "OperatingSystem_name",
        "OperatingSystem_version",
        "Client_last_connected_to_fwxserver",
    ]
    sample_values = [
        ["MacBook-1", "macOS 14 Sonoma", "14.5", "2026-02-12T14:00:00Z"],
        ["MacBook-2", "macOS 15 Sequoia", "15.1.0", "2026-02-10T10:00:00Z"],
        ["iPhone-1", "iOS", "17.2.1", "2026-01-01T00:00:00Z"],
        ["iPad-1", "iPadOS", "17.3", "2025-12-01T00:00:00Z"],
        ["Win-PC-1", "Windows 11 Pro", "23H2", "2026-02-12T12:00:00Z"],
    ]

    insights = DeviceInsights(sample_fields, sample_values)

    print("=" * 60)
    print("PLATFORM BREAKDOWN")
    print("=" * 60)
    breakdown = insights.platform_breakdown()
    print(breakdown.format_text())

    print()
    print("=" * 60)
    print("STALE DEVICE REPORT")
    print("=" * 60)
    report = insights.stale_report(threshold_days=30)
    print(report.format_text())
```

### lib/device_cache.py

```python
#!/usr/bin/env python3
"""
Device ID/Details Cache for FileWave Skill

Maps device names → id → device_id for efficient lookups.
Caches are time-limited (1 week) and cleared on errors.

Optimization history:
- v1.0: Name-based cache only (server:name → device info)
- v1.1: Added ID-based secondary index (server:id:NNN → same entry)
        Added parallel detail lookups via ThreadPoolExecutor
        Added preload_devices() to warm cache from smart groups
"""

import json
import os
import requests
import sys
from pathlib import Path
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any, List
from concurrent.futures import ThreadPoolExecutor, as_completed

from api_utils import normalize_server_url, create_filewave_session, safe_api_request


class DeviceCache:
    """In-memory cache of device relationships."""
    
    def __init__(self, cache_dir: Optional[Path] = None):
        self.cache_dir = cache_dir or Path.home() / ".filewave" / "cache"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
        self.cache_file = self.cache_dir / "device_relationships.json"
        self.max_age_days = 7
        
        self.cache = self._load_cache()
    
    def _load_cache(self) -> Dict[str, Any]:
        """Load cache from disk, clearing if expired."""
        if not self.cache_file.exists():
            return {"entries": {}, "created": datetime.now(timezone.utc).isoformat()}
        
        try:
            with open(self.cache_file, "r") as f:
                data = json.load(f)
            
            # Check age
            created = datetime.fromisoformat(data.get("created", "2000-01-01"))
            age = datetime.now(timezone.utc) - created
            
            if age > timedelta(days=self.max_age_days):
                print(f"Cache expired ({age.days} days old), clearing", file=sys.stderr)
                return {"entries": {}, "created": datetime.now(timezone.utc).isoformat()}
            
            return data
        except Exception as e:
            print(f"Cache load error: {e}, starting fresh", file=sys.stderr)
            return {"entries": {}, "created": datetime.now(timezone.utc).isoformat()}
    
    def _save_cache(self):
        """Save cache to disk with secure permissions."""
        try:
            with open(self.cache_file, "w") as f:
                json.dump(self.cache, f, indent=2)
            # Set secure permissions (user read/write only)
            os.chmod(self.cache_file, 0o600)
        except Exception as e:
            print(f"Cache save error: {e}", file=sys.stderr)
    
    def get_device_id_by_name(self, device_name: str, server: str) -> Optional[str]:
        """Get device_id for a device by name."""
        key = f"{server}:{device_name}"
        entry = self.cache["entries"].get(key)
        
        if entry:
            return entry.get("device_id")
        
        return None
    
    def get_device_by_id(self, device_id: int, server: str) -> Optional[Dict]:
        """Get cached device info by its numeric ID."""
        key = f"{server}:id:{device_id}"
        return self.cache["entries"].get(key)

    def add_device(self, server: str, device_name: str, device_id: int, device_uid: str, info: Dict = None):
        """
        Add device mapping to cache.
        
        Args:
            server: Server URL or hostname
            device_name: Device name
            device_id: Numeric ID from /api/devices/v1/devices/{id} 
            device_uid: UUID device_id (for API calls)
            info: Optional dict with additional info (groups, is_clone, etc.)
        """
        # Maintain two entries for each device: one by name (human UX), one by ID (API calls)
        entry = {
            "id": device_id,
            "device_id": device_uid,
            "name": device_name,
            "server": server,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "info": info or {}
        }
        
        # Primary key: name (server:name)
        self.cache["entries"][f"{server}:{device_name}"] = entry
        
        # Secondary index: ID (server:id:123)
        self.cache["entries"][f"{server}:id:{device_id}"] = entry
        
        self._save_cache()
    
    def get_device_info(self, server: str, device_name: str) -> Optional[Dict]:
        """Get cached device info (groups, is_clone, etc.)"""
        key = f"{server}:{device_name}"
        entry = self.cache["entries"].get(key)
        
        if entry:
            return entry.get("info", {})
        
        return None
    
    def clear_on_error(self):
        """Clear cache if API errors detected."""
        print("Clearing device cache due to API error", file=sys.stderr)
        self.cache = {"entries": {}, "created": datetime.now(timezone.utc).isoformat()}
        self._save_cache()
    
    def list_cached_devices(self, server: Optional[str] = None) -> Dict[str, Dict]:
        """List all cached devices, optionally filtered by server."""
        result = {}
        
        for key, entry in self.cache["entries"].items():
            if server and not key.startswith(f"{server}:"):
                continue
            result[key] = entry
        
        return result
    
    def stats(self) -> Dict[str, Any]:
        """Cache statistics."""
        created = datetime.fromisoformat(self.cache.get("created", "2000-01-01"))
        age = datetime.now(timezone.utc) - created
        
        return {
            "entries": len(self.cache["entries"]),
            "created": created.isoformat(),
            "age_days": age.days,
            "max_age_days": self.max_age_days,
            "expired": age > timedelta(days=self.max_age_days)
        }


class DeviceLookup:
    """Lookup device info from FileWave API, using cache for speed."""
    
    def __init__(self, server: str, token: str, cache: Optional[DeviceCache] = None):
        self.server = normalize_server_url(server)
        self.token = token
        self.cache = cache or DeviceCache()
        self.session = create_filewave_session(token)
    
    def search_device(self, search_term: str) -> Optional[Dict[str, Any]]:
        """
        Search for device using cache or /api/search/v1/global
        """
        # 1. Try cache by name
        key_name = f"{self.server}:{search_term}"
        if key_name in self.cache.cache["entries"]:
            entry = self.cache.cache["entries"][key_name]
            return self._format_search_entry(entry, True)
            
        # 2. Try cache by numeric ID (if search term is numeric)
        if search_term.isdigit():
            key_id = f"{self.server}:id:{search_term}"
            if key_id in self.cache.cache["entries"]:
                entry = self.cache.cache["entries"][key_id]
                return self._format_search_entry(entry, True)
        
        # 3. Fallback: API Search
        url = f"{self.server}/api/search/v1/global"
        params = {"query": search_term, "limit": 12}
        
        success, data = safe_api_request(
            self.session, "get", url,
            on_error_callback=self.cache.clear_on_error,
            params=params
        )
        
        if not success or not data: return None
        
        if data and len(data) > 0:
            result_group = data[0]
            entries = result_group.get("entries", [])
            
            if entries:
                device = entries[0]
                device_id = device.get("id")
                
                # Check cache by ID first (avoids detail lookup)
                cached_id = self.cache.get_device_by_id(device_id, self.server)
                if cached_id:
                    return self._format_search_entry(cached_id, True)

                details = self._get_device_details(device_id)
                if details:
                    # Cache it
                    self.cache.add_device(
                        self.server,
                        device.get("name", search_term),
                        device_id,
                        details.get("device_id"),
                        {"is_clone": details.get("is_clone", False)}
                    )
                    
                    return {
                        "id": device_id,
                        "device_id": details.get("device_id"),
                        "name": device.get("name", search_term),
                        "is_clone": details.get("is_clone", False),
                        "from_cache": False
                    }
        return None

    def _format_search_entry(self, entry: Dict, from_cache: bool = True) -> Dict:
        """Helper to format a cache entry for the search return type."""
        return {
            "id": entry["id"],
            "device_id": entry["device_id"],
            "name": entry["name"],
            "is_clone": entry["info"].get("is_clone", False),
            "is_online": None,
            "from_cache": from_cache
        }

    
    def _get_device_details(self, device_id: int) -> Optional[Dict[str, Any]]:
        """Get full device details from /api/devices/v1/devices/{id}"""
        url = f"{self.server}/api/devices/v1/devices/{device_id}"
        success, data = safe_api_request(
            self.session,
            "get",
            url,
            on_error_callback=self.cache.clear_on_error
        )
        return data if success else None
    
    def search_devices(self, search_term: str, limit: int = 50) -> list:
        """
        Search for ALL matching devices using /api/search/v1/global.
        
        Optimized v1.1: Uses ThreadPoolExecutor to parallelize detail lookups
        and checks ID-based cache to avoid redundant API calls.
        """
        url = f"{self.server}/api/search/v1/global"
        params = {"query": search_term, "limit": limit}
        
        success, data = safe_api_request(
            self.session, "get", url,
            on_error_callback=self.cache.clear_on_error,
            params=params
        )
        
        if not success or not data: return []
        
        ids_to_fetch = []
        results = []
        
        # 1. Gather device IDs from search results
        for result_group in data:
            if result_group.get("type") != "client":
                continue
            for device in result_group.get("entries", []):
                device_id = device.get("id")
                # Check cache by ID first
                cached = self.cache.get_device_by_id(device_id, self.server)
                if cached:
                    results.append({
                        "id": device_id,
                        "device_id": cached["device_id"],
                        "name": cached["name"],
                        "client_type": cached["info"].get("client_type"),
                        "is_clone": cached["info"].get("is_clone", False),
                        "serial": cached["info"].get("serial"),
                        "last_connected": cached["info"].get("last_connected"),
                        "from_cache": True
                    })
                else:
                    ids_to_fetch.append(device_id)
        
        # 2. Parallel fetch for missing detail lookups
        if ids_to_fetch:
            # Use max 8 workers to avoid slamming the server too hard
            with ThreadPoolExecutor(max_workers=8) as executor:
                future_to_id = {executor.submit(self._get_device_details, did): did for did in ids_to_fetch}
                for future in as_completed(future_to_id):
                    did = future_to_id[future]
                    details = future.result()
                    if details:
                        entry = {
                            "id": did,
                            "device_id": details.get("device_id"),
                            "name": details.get("name", ""),
                            "client_type": details.get("client_type"),
                            "is_clone": details.get("is_clone", False),
                            "serial": details.get("serial_or_mac"),
                            "last_connected": details.get("last_connected"),
                            "from_cache": False
                        }
                        results.append(entry)
                        # Warm the cache
                        self.cache.add_device(
                            self.server, entry["name"], did, entry["device_id"],
                            {"is_clone": entry["is_clone"], "serial": entry["serial"], 
                             "client_type": entry["client_type"], "last_connected": entry["last_connected"]}
                        )
        
        return results

    
    def get_device_hardware(self, device_id: int) -> Dict[str, Any]:
        """
        Get hardware details for a device.
        
        Returns dict with device_product_name, product, model, etc.
        Uses /api/devices/internal/devices/{id}/details/hardware/fields
        """
        url = f"{self.server}/api/devices/internal/devices/{device_id}/details/hardware/fields"
        success, data = safe_api_request(
            self.session,
            "get",
            url,
            on_error_callback=self.cache.clear_on_error
        )
        
        if not success or not data:
            return {}
        
        hw = {}
        for field_group in data.get("fields", []):
            for f in field_group:
                name = f.get("name", "")
                value = f.get("value")
                if name in ("device_product_name", "product", "product_name", "model",
                            "cpu_type", "ram_size", "total_disk_space", "free_disk_space"):
                    hw[name] = value
                    if f.get("display_value"):
                        hw[f"{name}_display"] = f["display_value"]
        
        return hw
    
    # ── Internal Devices API ──────────────────────────────────────────
    # Uses /filewave/api/devices/internal/devices (same as FileWave Anywhere web admin).
    # Returns rich field data via search_fields parameter.
    # Requires parent_id to drill into groups; without it returns root groups.
    # Pagination: limit (max 1000) + offset.

    # Default fields to request from the internal devices API
    INTERNAL_SEARCH_FIELDS = (
        "name,serial_or_mac_address,os_name,model_version,"
        "invf_Client_device_product_name,invf_Client_device_name,"
        "invf_Client_current_ip_address,invf_Client_last_check_in,"
        "invf_Client_serial_number,invf_Client_free_disk_space,"
        "invf_Client_total_disk_space,invf_Client_auth_username"
    )

    def _internal_devices_list(self, parent_id: Optional[int] = None,
                                search_fields: Optional[str] = None,
                                limit: int = 1000, offset: int = 0) -> Optional[Dict]:
        """
        Query /filewave/api/devices/internal/devices with optional parent_id.
        
        Returns raw API response dict with 'count', 'next', 'previous', 'results'.
        Results include both groups (is_group=True) and devices (is_group=False).
        """
        url = f"{self.server}/filewave/api/devices/internal/devices"
        params = {
            "limit": min(limit, 1000),
            "offset": offset,
            "search_fields": search_fields or self.INTERNAL_SEARCH_FIELDS,
        }
        if parent_id is not None:
            params["parent_id"] = parent_id
        
        success, data = safe_api_request(
            self.session, "get", url,
            on_error_callback=self.cache.clear_on_error,
            params=params
        )
        return data if success else None

    def _get_root_groups(self) -> List[Dict]:
        """Get all root-level groups with metadata."""
        data = self._internal_devices_list()
        if not data:
            return []
        
        groups = []
        for item in data.get("results", []):
            if not item.get("is_group"):
                continue
            name_obj = item.get("name", {})
            groups.append({
                "id": item["id"],
                "name": name_obj.get("value", "") if isinstance(name_obj, dict) else str(name_obj),
                "group_type": name_obj.get("group_type", "") if isinstance(name_obj, dict) else "",
                "has_children": item.get("has_children", False),
            })
        return groups

    def _find_smart_group(self, target_names: List[str]) -> Optional[int]:
        """
        Find a smart group by name from root groups.
        
        Args:
            target_names: List of acceptable group names (e.g., ["All iOS"])
        
        Returns:
            Group ID if found, None otherwise.
        """
        for group in self._get_root_groups():
            if group["group_type"] == "smart" and group["name"] in target_names and group["has_children"]:
                return group["id"]
        return None

    def _collect_devices_from_group(self, group_id: int,
                                     search_fields: Optional[str] = None) -> List[Dict]:
        """
        Get all devices from a group using the internal devices API.
        Handles pagination (limit 1000 per page).
        Returns only non-group items (actual devices).
        """
        devices = []
        offset = 0
        
        while True:
            data = self._internal_devices_list(
                parent_id=group_id,
                search_fields=search_fields,
                offset=offset
            )
            if not data:
                break
            
            results = data.get("results", [])
            for item in results:
                if not item.get("is_group"):
                    devices.append(self._normalize_internal_device(item))
            
            # Check pagination
            if data.get("next"):
                offset += len(results)
            else:
                break
        
        return devices

    def _collect_devices_recursive(self, parent_id: Optional[int] = None,
                                    max_depth: int = 5, _depth: int = 0) -> List[Dict]:
        """
        Recursively collect all devices from a group hierarchy.
        
        Used as fallback when smart groups don't exist (fresh servers).
        Depth-limited to prevent runaway on very deep hierarchies.
        """
        if _depth >= max_depth:
            print(f"Warning: max depth {max_depth} reached, stopping recursion", file=sys.stderr)
            return []
        
        data = self._internal_devices_list(parent_id=parent_id)
        if not data:
            return []
        
        devices = []
        for item in data.get("results", []):
            if item.get("is_group"):
                if item.get("has_children"):
                    # Recurse into subgroups
                    sub_devices = self._collect_devices_recursive(
                        parent_id=item["id"],
                        max_depth=max_depth,
                        _depth=_depth + 1
                    )
                    devices.extend(sub_devices)
            else:
                devices.append(self._normalize_internal_device(item))
        
        return devices

    @staticmethod
    def _normalize_internal_device(item: Dict) -> Dict:
        """Normalize a device record from the internal devices API into a clean dict."""
        name_obj = item.get("name", {})
        os_obj = item.get("os_name", {})
        
        return {
            "id": item.get("id"),
            "device_id": item.get("device_id", ""),  # UUID for API calls
            "name": name_obj.get("value", "") if isinstance(name_obj, dict) else str(name_obj),
            "clone_id": item.get("clone_id"),
            "serial": item.get("serial_or_mac_address", ""),
            "is_clone": item.get("clone_id") is not None,
            "os_name": os_obj.get("display_value", "") if isinstance(os_obj, dict) else str(os_obj),
            "os_type": os_obj.get("os_type", "") if isinstance(os_obj, dict) else "",
            "product_name": item.get("invf_Client_device_product_name", ""),
            "device_name": item.get("invf_Client_device_name", ""),
            "model_version": item.get("model_version", ""),
            "ip_address": item.get("invf_Client_current_ip_address", ""),
            "last_check_in": item.get("invf_Client_last_check_in", ""),
            "last_connected": item.get("last_connected", ""),
            "serial_number": item.get("invf_Client_serial_number", ""),
            "free_disk_space": item.get("invf_Client_free_disk_space", ""),
            "total_disk_space": item.get("invf_Client_total_disk_space", ""),
            "auth_username": item.get("invf_Client_auth_username", ""),
            "groups": item.get("groups", ""),
        }

    # ── Device Type Mapping ─────────────────────────────────────────
    # Maps device type queries to the smart groups most likely to contain them.
    DEVICE_TYPE_SMART_GROUPS = {
        "ipad":    ["All iOS"],
        "iphone":  ["All iOS"],
        "ipod":    ["All iOS"],
        "ios":     ["All iOS"],
        "mac":     ["All macOS"],
        "macbook": ["All macOS"],
        "imac":    ["All macOS"],
        "windows": ["All Windows"],
        "android": ["All Android"],
        "chromebook": ["Chromebooks"],
    }

    def find_devices_by_type(self, device_type: str) -> List[Dict]:
        """
        Find all devices matching a product type (iPad, iPhone, Mac, etc.).
        
        Strategy (two-pass, works on any server):
          1. FAST PATH: Look for known smart groups (e.g., "All iOS" for iPad).
             If found, query that group — returns all matching devices in 1-2 API calls.
          2. FALLBACK: If no smart group exists (fresh server), recursively traverse
             all groups from root, collecting every device, then filter by product_name.
        
        Deduplicates by device ID. Filtering uses invf_Client_device_product_name
        which is the authoritative hardware identifier (e.g., "iPad", "iPhone", "Mac13,1").
        
        Args:
            device_type: Product type to search for (e.g., "iPad", "iPhone", "Mac")
        
        Returns:
            List of device dicts with full details from internal API.
        """
        device_type_lower = device_type.lower()
        seen_ids = set()
        results = []
        
        def _matches_type(product_name: str) -> bool:
            """Check if a device's product_name matches the requested type."""
            pn = (product_name or "").lower()
            if not pn:
                return False
            # Exact match for specific types
            if device_type_lower in ("ipad", "iphone", "ipod"):
                return pn == device_type_lower
            # Prefix match for broader types (e.g., "mac" matches "Mac13,1", "MacBookPro12,1")
            if device_type_lower in ("mac", "macbook", "imac"):
                return pn.startswith(device_type_lower)
            # For "ios", "android", "windows" — match by os_type instead
            if device_type_lower in ("ios", "android", "windows", "chromebook"):
                return True  # Already filtered by smart group
            # Generic: substring match
            return device_type_lower in pn
        
        def _add_device(dev: Dict):
            """Add device to results if it matches and hasn't been seen."""
            dev_id = dev.get("id")
            if dev_id in seen_ids:
                return
            seen_ids.add(dev_id)
            
            # For OS-type queries (ios, android, windows), don't filter by product_name
            if device_type_lower in ("ios", "android", "windows", "chromebook"):
                results.append(dev)
            elif _matches_type(dev.get("product_name", "")):
                results.append(dev)
        
        # ── Fast path: Smart group lookup ──
        target_groups = self.DEVICE_TYPE_SMART_GROUPS.get(device_type_lower, [])
        group_id = self._find_smart_group(target_groups) if target_groups else None
        
        if group_id:
            print(f"Using smart group (id={group_id}) for fast lookup...", file=sys.stderr)
            devices = self._collect_devices_from_group(group_id)
            for dev in devices:
                _add_device(dev)
        
        # ── Fallback: Recursive traversal from root ──
        if not results and not group_id:
            print("No smart group found. Scanning all groups (this may take a moment)...", file=sys.stderr)
            all_devices = self._collect_devices_recursive()
            for dev in all_devices:
                _add_device(dev)
        
        # ── Supplement: Global search by name (catches edge cases) ──
        name_results = self.search_devices(device_type, limit=50)
        for dev in name_results:
            if dev["id"] not in seen_ids:
                # Need to get internal details for this device
                hw = self.get_device_hardware(dev["id"])
                product_name = hw.get("device_product_name", "")
                if _matches_type(product_name):
                    dev["product_name"] = product_name
                    dev["product_model"] = hw.get("product", "")
                    dev["hardware"] = hw
                    seen_ids.add(dev["id"])
                    results.append(dev)
        
        return results
    
    def preload_devices(self, parallel: bool = True) -> int:
        """
        Warms the cache by fetching all devices from known smart groups.
        Uses ThreadPoolExecutor to fetch platforms in parallel.
        
        Returns count of devices cached.
        """
        platform_groups = [
            ["All macOS"], ["All iOS"], ["All Windows"], 
            ["All Android"], ["Chromebooks"]
        ]
        
        # 1. Discover group IDs
        print(f"Discovering smart groups on {self.server}...", file=sys.stderr)
        group_ids = []
        for targets in platform_groups:
            gid = self._find_smart_group(targets)
            if gid:
                group_ids.append((gid, targets[0]))
        
        if not group_ids:
            print("No smart groups found, falling back to full scan...", file=sys.stderr)
            all_devs = self._collect_devices_recursive()
            for dev in all_devs:
                self.cache.add_device(self.server, dev["name"], dev["id"], dev["device_id"], dev)
            return len(all_devs)

        # 2. Fetch group contents (in parallel)
        print(f"Fetching devices from {len(group_ids)} groups...", file=sys.stderr)
        all_fetched = []
        
        def fetch_worker(gid, gname):
            return self._collect_devices_from_group(gid)

        if parallel:
            with ThreadPoolExecutor(max_workers=5) as executor:
                futures = {executor.submit(fetch_worker, gid, name): name for gid, name in group_ids}
                for future in as_completed(futures):
                    all_fetched.extend(future.result())
        else:
            for gid, name in group_ids:
                all_fetched.extend(fetch_worker(gid, name))
        
        # 3. Cache results
        for dev in all_fetched:
            self.cache.add_device(self.server, dev["name"], dev["id"], dev["device_id"], dev)
            
        return len(all_fetched)

    def get_device_groups(self, device_id: int) -> Optional[Dict[str, Any]]:
        """Get groups for a device from /api/devices/internal/devices/{id}/groups"""
        url = f"{self.server}/api/devices/internal/devices/{device_id}/groups"
        success, data = safe_api_request(
            self.session,
            "get",
            url,
            on_error_callback=self.cache.clear_on_error
        )
        return data if success else None


# Example usage
if __name__ == "__main__":
    cache = DeviceCache()
    
    print("Device Cache Stats:")
    print(json.dumps(cache.stats(), indent=2))
    print()
    
    print("Cached Devices:")
    devices = cache.list_cached_devices()
    if devices:
        for key, entry in list(devices.items())[:5]:
            print(f"  {key}: id={entry.get('id')}, device_id={entry.get('device_id')}")
    else:
        print("  (none yet)")
```

### lib/device_hierarchy.py

```python
#!/usr/bin/env python3
"""
Device Hierarchy Module - Phase 4.2

Analyzes device clone relationships and group memberships to understand
device hierarchy, clone chains, and organizational structure.

Key Concepts:
- Device can be is_clone=True/False at device level
- Each group membership has per-group is_clone flag
- parent_id links device to parent group or device
- Hierarchy visualization shows clone relationships
"""

import requests
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict

from api_utils import normalize_server_url, create_filewave_session, safe_api_request


@dataclass
class GroupInfo:
    """Represents a device's membership in a group"""
    id: int
    name: str
    group_type: str  # "Smart Group", "Standard Group", etc.
    is_clone: bool
    is_original: bool  # True if this is the original/master group


@dataclass
class DeviceHierarchyInfo:
    """Represents device hierarchy and clone information"""
    device_id: int
    device_name: str
    device_type: str
    is_clone_device_level: bool
    parent_id: Optional[int]
    groups: List[GroupInfo]
    
    def get_original_group(self) -> Optional[GroupInfo]:
        """Return the original/master group"""
        for group in self.groups:
            if group.is_original:
                return group
        return None
    
    def get_clone_groups(self) -> List[GroupInfo]:
        """Return all groups where device is marked as clone"""
        return [g for g in self.groups if g.is_clone]
    
    def hierarchy_depth(self) -> int:
        """Calculate clone hierarchy depth"""
        # If is_clone_device_level is True, depth is 1+
        # If parent_id points to another device, follow chain
        if self.is_clone_device_level:
            return 1
        return 0


class DeviceHierarchyAnalyzer:
    """Analyzes and visualizes device hierarchy"""
    
    def __init__(self, server: str, token: str):
        self.server = normalize_server_url(server)
        self.token = token
        self.session = create_filewave_session(token)
        self._device_cache: Dict[int, Dict] = {}
    
    def get_device_hierarchy(self, device_id: int) -> Optional[DeviceHierarchyInfo]:
        """Fetch complete hierarchy info for a device"""
        try:
            # Get device details
            device = self._get_device(device_id)
            if not device:
                return None
            
            # Get group memberships
            groups = self._get_device_groups(device_id)
            
            # Convert to GroupInfo objects
            group_infos = []
            for group in groups:
                is_original_dict = group.get('is_original', {})
                is_clone = is_original_dict.get('is_clone', False) if isinstance(is_original_dict, dict) else False
                is_original = not is_clone
                
                group_name_dict = group.get('name', {})
                if isinstance(group_name_dict, dict):
                    group_name = group_name_dict.get('csv_export_value', str(group_name_dict.get('value', '')))
                else:
                    group_name = str(group_name_dict)
                
                group_infos.append(GroupInfo(
                    id=group.get('id'),
                    name=group_name,
                    group_type=group.get('type', 'Unknown'),
                    is_clone=is_clone,
                    is_original=is_original
                ))
            
            return DeviceHierarchyInfo(
                device_id=device.get('id'),
                device_name=device.get('name'),
                device_type=device.get('client_type'),
                is_clone_device_level=device.get('is_clone', False),
                parent_id=device.get('parent_id'),
                groups=group_infos
            )
        except Exception as e:
            print(f"Error analyzing device {device_id}: {e}")
            return None
    
    def _get_device(self, device_id: int) -> Optional[Dict]:
        """Get device details"""
        if device_id in self._device_cache:
            return self._device_cache[device_id]
        
        url = f"{self.server}/filewave/api/devices/v1/devices/{device_id}"
        success, data = safe_api_request(self.session, "get", url)
        
        if success and data:
            self._device_cache[device_id] = data
            return data
        
        return None
    
    def _get_device_groups(self, device_id: int) -> List[Dict]:
        """Get device's group memberships"""
        url = f"{self.server}/filewave/api/devices/internal/devices/{device_id}/groups"
        success, data = safe_api_request(self.session, "get", url)
        
        if success and data:
            return data.get('results', [])
        
        return []
    
    def visualize_hierarchy(self, hierarchy: DeviceHierarchyInfo) -> str:
        """Generate ASCII visualization of device hierarchy"""
        lines = []
        
        # Header
        lines.append("=" * 70)
        lines.append(f"Device Hierarchy: {hierarchy.device_name} (ID: {hierarchy.device_id})")
        lines.append("=" * 70)
        
        # Device info
        lines.append(f"\nDevice Details:")
        lines.append(f"  Type: {hierarchy.device_type}")
        lines.append(f"  is_clone (device level): {hierarchy.is_clone_device_level}")
        lines.append(f"  parent_id: {hierarchy.parent_id}")
        
        # Groups
        lines.append(f"\nGroup Memberships ({len(hierarchy.groups)} total):")
        
        original = hierarchy.get_original_group()
        if original:
            lines.append(f"\n  [ORIGINAL/MASTER]")
            lines.append(f"    Group: {original.name} (ID: {original.id})")
            lines.append(f"    Type: {original.group_type}")
        
        clones = hierarchy.get_clone_groups()
        if clones:
            lines.append(f"\n  [CLONES] ({len(clones)} groups):")
            for group in clones:
                lines.append(f"    ├─ {group.name} (ID: {group.id})")
                lines.append(f"    │  Type: {group.group_type}")
        
        # Hierarchy summary
        lines.append(f"\nHierarchy Summary:")
        lines.append(f"  Original group: {original.name if original else 'Not found'}")
        lines.append(f"  Clone groups: {len(clones)}")
        if hierarchy.parent_id:
            lines.append(f"  Parent reference: {hierarchy.parent_id}")
        
        lines.append("\n" + "=" * 70)
        
        return "\n".join(lines)


def main():
    """Test the hierarchy analyzer (requires profile config)"""
    import sys
    sys.path.insert(0, str(Path(__file__).parent))
    from config_manager import FileWaveConfig
    
    config = FileWaveConfig()
    profile = config.get_profile()
    if not profile:
        print("ERROR: No profile configured. Run: filewave setup")
        sys.exit(1)
    
    server = profile["server"]
    token = profile["token"]
    
    device_id = 213
    if len(sys.argv) > 1:
        device_id = int(sys.argv[1])
    
    analyzer = DeviceHierarchyAnalyzer(server, token)
    hierarchy = analyzer.get_device_hierarchy(device_id)
    
    if hierarchy:
        print(analyzer.visualize_hierarchy(hierarchy))
    else:
        print(f"Could not analyze device {device_id}")


if __name__ == "__main__":
    main()
```

### lib/device_hierarchy_analysis.py

```python
#!/usr/bin/env python3
"""
Advanced Device Hierarchy Analysis - Phase 4.2

Performs system-wide analysis of device clone patterns and generates
optimization recommendations.
"""

import requests
import json
from typing import Dict, List, Optional
from device_hierarchy import DeviceHierarchyAnalyzer, DeviceHierarchyInfo
from api_utils import normalize_server_url, create_filewave_session, safe_api_request


class ClonePatternAnalyzer:
    """Analyzes clone patterns across multiple devices"""
    
    def __init__(self, server: str, token: str):
        self.server = normalize_server_url(server)
        self.token = token
        self.analyzer = DeviceHierarchyAnalyzer(server, token)
        self.session = create_filewave_session(token)
    
    def scan_devices_for_clones(self, limit: int = 50) -> List[DeviceHierarchyInfo]:
        """Scan devices and find those with clone relationships"""
        results = []
        
        url = f"{self.server}/filewave/api/devices/v1/devices"
        success, data = safe_api_request(
            self.session, "get", url, params={"limit": limit}
        )
        
        if success and data:
            # Handle paginated response format
            results_data = data.get('results', {})
            if isinstance(results_data, dict) and 'rows' in results_data:
                devices = results_data['rows']
            elif isinstance(results_data, list):
                devices = results_data
            else:
                devices = []
            
            for device in devices[:limit]:
                device_id = device.get('id')
                if device_id:
                    hierarchy = self.analyzer.get_device_hierarchy(device_id)
                    if hierarchy and len(hierarchy.groups) > 0:
                        results.append(hierarchy)
        
        return results
    
    def analyze_patterns(self, hierarchies: List[DeviceHierarchyInfo]) -> Dict:
        """Analyze patterns across multiple device hierarchies"""
        
        devices_with_clones = []
        devices_original_only = []
        clone_group_distribution = {}
        original_groups_used = {}
        
        for h in hierarchies:
            clones = h.get_clone_groups()
            if clones:
                devices_with_clones.append({
                    'device_id': h.device_id,
                    'name': h.device_name,
                    'type': h.device_type,
                    'clone_group_count': len(clones),
                    'clone_groups': [g.name for g in clones]
                })
                
                # Track distribution
                count = len(clones)
                clone_group_distribution[count] = clone_group_distribution.get(count, 0) + 1
            else:
                devices_original_only.append({
                    'device_id': h.device_id,
                    'name': h.device_name,
                    'type': h.device_type
                })
            
            # Track which original groups are used most
            original = h.get_original_group()
            if original:
                key = f"{original.id}:{original.name}"
                original_groups_used[key] = original_groups_used.get(key, 0) + 1
        
        return {
            'total_devices_analyzed': len(hierarchies),
            'devices_with_clones': devices_with_clones,
            'devices_original_only': devices_original_only,
            'clone_group_distribution': clone_group_distribution,
            'original_groups_used': original_groups_used,
            'summary': {
                'total_with_clones': len(devices_with_clones),
                'total_original_only': len(devices_original_only),
                'avg_clone_groups': sum(len(h.get_clone_groups()) for h in hierarchies) / len(hierarchies) if hierarchies else 0
            }
        }
    
    def report_analysis(self, analysis: Dict) -> str:
        """Generate human-readable report"""
        lines = []
        
        lines.append("=" * 80)
        lines.append("DEVICE HIERARCHY ANALYSIS REPORT")
        lines.append("=" * 80)
        
        summary = analysis['summary']
        lines.append(f"\nSummary:")
        lines.append(f"  Total devices analyzed: {analysis['total_devices_analyzed']}")
        lines.append(f"  Devices with clone memberships: {summary['total_with_clones']}")
        lines.append(f"  Devices with original-only groups: {summary['total_original_only']}")
        lines.append(f"  Average clone groups per device: {summary['avg_clone_groups']:.1f}")
        
        lines.append(f"\nClone Group Distribution:")
        distribution = analysis['clone_group_distribution']
        for count in sorted(distribution.keys()):
            lines.append(f"  {count} clone groups: {distribution[count]} devices")
        
        lines.append(f"\nMost-Used Original Groups:")
        top_groups = sorted(
            analysis['original_groups_used'].items(),
            key=lambda x: x[1],
            reverse=True
        )[:5]
        for group_info, count in top_groups:
            group_name = group_info.split(":", 1)[1]
            lines.append(f"  • {group_name}: {count} devices")
        
        if analysis['devices_with_clones']:
            lines.append(f"\nDevices with Multiple Clone Groups:")
            multi_clone = [d for d in analysis['devices_with_clones'] if d['clone_group_count'] >= 2]
            for device in multi_clone[:10]:
                lines.append(f"  • {device['name']} ({device['clone_group_count']} clone groups)")
        
        lines.append("\n" + "=" * 80)
        return "\n".join(lines)


def main():
    """Test clone pattern analysis (requires profile config)"""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent))
    from config_manager import FileWaveConfig
    
    config = FileWaveConfig()
    profile = config.get_profile()
    if not profile:
        print("ERROR: No profile configured. Run: filewave setup")
        sys.exit(1)
    
    server = profile["server"]
    token = profile["token"]
    
    analyzer = ClonePatternAnalyzer(server, token)
    print("Scanning devices for clone patterns...")
    hierarchies = analyzer.scan_devices_for_clones(limit=30)
    
    if hierarchies:
        analysis = analyzer.analyze_patterns(hierarchies)
        print(analyzer.report_analysis(analysis))
    else:
        print("No hierarchies found to analyze")


if __name__ == "__main__":
    main()
```

### lib/onboarding.py

```python
#!/usr/bin/env python3
"""
Post-installation onboarding for FileWave skill.

Called by OpenClaw/clawhub after skill installation.
Guides user through initial server configuration.
"""

import sys
from pathlib import Path

# Add skill directory to path
skill_dir = Path(__file__).parent
sys.path.insert(0, str(skill_dir))

from config_manager import FileWaveConfig, setup_wizard


def run_onboarding():
    """Run onboarding flow for first-time setup.
    
    Called automatically during installation.
    User configures first server and can immediately use the skill.
    """
    
    print("\n" + "="*70)
    print("  ✓ FileWave Skill Installed Successfully")
    print("="*70)
    print()
    print("The FileWave UEM API skill lets you query device inventory across")
    print("multiple FileWave servers with intelligent filtering and multi-server")
    print("support.")
    print()
    print("This installer will guide you through adding your first FileWave server.")
    print("After this, you can immediately start querying devices.")
    print()
    
    config = FileWaveConfig()
    profiles = config.list_profiles()
    
    # Check if already configured
    if profiles:
        print(f"Existing profiles found: {', '.join(profiles)}")
        print()
        response = input("Would you like to add another server? (yes/no): ").strip().lower()
        if response not in ("yes", "y"):
            print_ready_message(profiles)
            return True
    
    # Get first server setup
    print("\n" + "-"*70)
    print("  Server Configuration")
    print("-"*70)
    print()
    print("You'll need:")
    print("  1. Profile name (e.g., 'lab', 'production')")
    print("  2. FileWave server hostname (e.g., 'filewave.company.com')")
    print("  3. API token from FileWave Admin Console")
    print()
    
    try:
        # Interactive setup
        profile_name = input("Profile name (e.g., 'lab'): ").strip()
        if not profile_name:
            print("\n✗ Profile name required. Skipping setup.")
            return False
        
        print()
        server = input("Server hostname/URL (e.g., 'filewave.company.com'): ").strip()
        if not server:
            print("\n✗ Server required. Skipping setup.")
            return False
        
        # Normalize server URL
        if not server.startswith("http"):
            server = f"https://{server}"
        
        print()
        print("To get your API token:")
        print("  1. Log in to FileWave Admin Console")
        print("  2. Go to Settings → API")
        print("  3. Click 'Generate Token'")
        print("  4. Copy and paste below")
        print()
        
        token = input("API Token: ").strip()
        if not token:
            print("\n✗ Token required. Skipping setup.")
            return False
        
        print()
        description = input("Description (optional, e.g., 'Lab environment'): ").strip()
        
        # Save profile
        config.add_profile(profile_name, server, token, description)
        
        # Set as default if first profile
        if not config.get_default_profile():
            config.set_default_profile(profile_name)
            print(f"\n✓ Profile '{profile_name}' created and set as default")
        else:
            print(f"\n✓ Profile '{profile_name}' created")
        
        print(f"✓ Config saved to: ~/.filewave/config")
        print(f"✓ Permissions: 600 (secure, user only)\n")
        
        # Show ready message
        print_ready_message([profile_name])
        return True
        
    except KeyboardInterrupt:
        print("\n\n✗ Setup cancelled by user")
        print("\nYou can configure later with:")
        print("  filewave setup")
        return False
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nYou can try again with:")
        print("  filewave setup")
        return False


def print_ready_message(profiles):
    """Print ready-to-use message with examples and next steps."""
    
    print("\n" + "="*70)
    print("  ✓ FileWave Skill is Ready!")
    print("="*70)
    print()
    
    if profiles:
        print(f"Configured profiles: {', '.join(profiles)}")
        print()
    
    print("---")
    print("  QUICK START EXAMPLES")
    print("---\n")
    
    print("1. List your configured servers:")
    print("   $ filewave profiles\n")
    
    print("2. Query all devices from your default server:")
    print("   $ filewave query --query-id 1\n")
    
    print("3. Query with a custom name (for comparison later):")
    print("   $ filewave query --query-id 1 --reference my_devices\n")
    
    print("4. Filter devices (natural language):")
    print("   $ filewave query --query-id 1 --filter 'last_seen > 30 days'\n")
    
    print("5. Get JSON output for scripting:")
    print("   $ filewave query --query-id 1 --format json\n")
    
    print("---")
    print("  WHAT YOU CAN DO")
    print("---\n")
    
    print("✓ Query device inventory across multiple FileWave servers")
    print("✓ Filter devices by OS, status, last seen, and more")
    print("✓ Find stale devices (not checked in for 30+ days)")
    print("✓ Compare device counts across servers")
    print("✓ Track queries in a session with named references")
    print("✓ Export data as JSON for analysis")
    print("✓ Add more servers anytime with: filewave setup\n")
    
    print("---")
    print("  NEXT STEPS")
    print("---\n")
    
    print("Try your first query:")
    print("  $ filewave query --query-id 1\n")
    
    print("For more examples and options:")
    print("  $ filewave --help\n")
    
    print("Full documentation:")
    print("  ~/.openclaw/workspace/skills/filewave/README.md")
    print("  ~/.openclaw/workspace/skills/filewave/CLI_REFERENCE.md\n")


if __name__ == "__main__":
    success = run_onboarding()
    sys.exit(0 if success else 1)
```

### lib/query_parser.py

```python
#!/usr/bin/env python3
"""
Query parser for natural language filter expressions.

Converts user queries like "last_seen > 30 days" or "os_version = 14.%"
into client-side filter functions that operate on device data.
"""

import re
from typing import Callable, Any, List, Dict
from datetime import datetime, timedelta, timezone

class QueryFilter:
    """Represents a single filter condition."""
    
    def __init__(self, field: str, operator: str, value: Any):
        self.field = field
        self.operator = operator
        self.value = value
    
    def matches(self, device: Dict[str, Any]) -> bool:
        """Check if device matches this filter."""
        if self.field not in device:
            return False
        
        device_value = device[self.field]
        
        if self.operator == "=":
            return device_value == self.value
        elif self.operator == "!=":
            return device_value != self.value
        elif self.operator == ">":
            return self._compare(device_value, self.value, lambda a, b: a > b)
        elif self.operator == "<":
            return self._compare(device_value, self.value, lambda a, b: a < b)
        elif self.operator == ">=":
            return self._compare(device_value, self.value, lambda a, b: a >= b)
        elif self.operator == "<=":
            return self._compare(device_value, self.value, lambda a, b: a <= b)
        elif self.operator == "contains":
            return str(self.value).lower() in str(device_value).lower()
        elif self.operator == "like":
            # Simple glob pattern matching
            pattern = self.value.replace("%", ".*").replace("?", ".")
            return re.match(f"^{pattern}$", str(device_value)) is not None
        else:
            return False
    
    def _compare(self, val1: Any, val2: Any, op: Callable) -> bool:
        """Numeric or date comparison."""
        try:
            if isinstance(val1, (int, float)) and isinstance(val2, (int, float)):
                return op(val1, val2)
            # Try numeric conversion
            return op(float(val1), float(val2))
        except (ValueError, TypeError):
            return False
    
    def __repr__(self):
        return f"QueryFilter({self.field} {self.operator} {self.value})"


class QueryParser:
    """Parse natural language query expressions."""
    
    # Time unit multipliers (in days)
    TIME_UNITS = {
        "day": 1,
        "days": 1,
        "week": 7,
        "weeks": 7,
        "month": 30,
        "months": 30,
        "year": 365,
        "years": 365,
    }
    
    def parse(self, expression: str) -> List[QueryFilter]:
        """Parse a filter expression into QueryFilter objects.
        
        Examples:
            "os_version = 14.5" → [QueryFilter('os_version', '=', '14.5')]
            "last_seen > 30 days" → [QueryFilter('last_seen', '>', <30_days_ago>)]
            "platform = macOS AND status = active" → Multiple filters
        """
        filters = []
        
        # Split on AND/OR (for now, treat as AND)
        conditions = re.split(r'\s+(AND|OR)\s+', expression, flags=re.IGNORECASE)
        
        for i, condition in enumerate(conditions):
            if condition.upper() in ('AND', 'OR'):
                continue
            
            condition = condition.strip()
            if not condition:
                continue
            
            filter_obj = self._parse_condition(condition)
            if filter_obj:
                filters.append(filter_obj)
        
        return filters
    
    def _parse_condition(self, condition: str) -> QueryFilter:
        """Parse a single condition: field operator value"""
        
        # Try various operator patterns
        patterns = [
            (r"(\w+)\s*(>=|<=|!=|=|>|<)\s*(.+)", self._parse_comparison),
            (r"(\w+)\s+contains\s+(.+)", lambda m: QueryFilter(m.group(1), "contains", m.group(2))),
            (r"(\w+)\s+like\s+(.+)", lambda m: QueryFilter(m.group(1), "like", m.group(2))),
        ]
        
        for pattern, handler in patterns:
            match = re.match(pattern, condition, re.IGNORECASE)
            if match:
                if handler == self._parse_comparison:
                    return handler(match)
                else:
                    return handler(match)
        
        return None
    
    def _parse_comparison(self, match) -> QueryFilter:
        """Parse comparison with potential unit conversion."""
        field = match.group(1)
        operator = match.group(2)
        value_str = match.group(3).strip()
        
        # Try to parse time-based values
        value = self._parse_value(value_str, field)
        
        return QueryFilter(field, operator, value)
    
    def _parse_value(self, value_str: str, field: str) -> Any:
        """Convert value string to appropriate type.
        
        Handles:
        - "30 days" → datetime 30 days ago
        - "14.5" → "14.5" (string)
        - "true/false" → boolean
        """
        value_str = value_str.strip().lower()
        
        # Check for time-based values (for last_seen, enrolled_date, etc.)
        if "day" in value_str or "week" in value_str or "month" in value_str or "year" in value_str:
            return self._parse_time_offset(value_str)
        
        # Boolean
        if value_str in ('true', 'false'):
            return value_str == 'true'
        
        # Try numeric
        try:
            if '.' in value_str:
                return float(value_str)
            return int(value_str)
        except ValueError:
            pass
        
        # Return as string
        return value_str
    
    def _parse_time_offset(self, time_str: str) -> datetime:
        """Parse 'N days/weeks/months/years' into a datetime N units ago.
        
        Example: "30 days" → datetime 30 days in the past
        """
        match = re.match(r"(\d+)\s+(\w+)", time_str)
        if not match:
            return None
        
        count = int(match.group(1))
        unit = match.group(2).lower()
        
        if unit not in self.TIME_UNITS:
            return None
        
        days = count * self.TIME_UNITS[unit]
        return datetime.now(timezone.utc) - timedelta(days=days)


class DeviceFilter:
    """Apply filters to a list of devices."""
    
    def __init__(self, filters: List[QueryFilter]):
        self.filters = filters
    
    def filter_devices(self, devices: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Return devices matching all filters."""
        result = []
        for device in devices:
            if all(f.matches(device) for f in self.filters):
                result.append(device)
        return result
    
    def group_by(self, field: str, devices: List[Dict[str, Any]]) -> Dict[str, List[Dict]]:
        """Group devices by a field value."""
        groups = {}
        for device in devices:
            key = device.get(field, "unknown")
            if key not in groups:
                groups[key] = []
            groups[key].append(device)
        return groups
    
    def count_by(self, field: str, devices: List[Dict[str, Any]]) -> Dict[str, int]:
        """Count devices grouped by a field."""
        counts = {}
        for device in devices:
            key = device.get(field, "unknown")
            counts[key] = counts.get(key, 0) + 1
        return counts


# Example usage
if __name__ == "__main__":
    parser = QueryParser()
    
    # Test parsing
    tests = [
        "os_version = 14.5",
        "last_seen > 30 days",
        "platform = macOS AND status = active",
        "device_name contains MacBook",
    ]
    
    for test in tests:
        print(f"\nParsing: {test}")
        filters = parser.parse(test)
        for f in filters:
            print(f"  → {f}")
    
    # Test filtering
    print("\n\nTesting with sample devices:")
    devices = [
        {"device_name": "MacBook-1", "os_version": "14.5", "status": "active"},
        {"device_name": "iPhone-1", "os_version": "17.2", "status": "active"},
        {"device_name": "MacBook-2", "os_version": "13.6", "status": "inactive"},
    ]
    
    device_filter = DeviceFilter(parser.parse("device_name contains MacBook"))
    result = device_filter.filter_devices(devices)
    print(f"Devices matching 'device_name contains MacBook': {len(result)}")
    for d in result:
        print(f"  • {d['device_name']}")
```

### lib/session_data_manager.py

```python
#!/usr/bin/env python3
"""
Session data manager for FileWave skill.

Tracks all queries executed in a session with full server context to prevent
data confusion when working with multiple FileWave servers.
"""

import json
from typing import Dict, List, Optional, Any
from datetime import datetime, timezone
from dataclasses import dataclass, field, asdict


@dataclass
class QueryResult:
    """Represents a single query execution."""
    
    id: int
    timestamp: str
    server: str
    profile: str
    query_id: int
    device_count: int
    devices: List[Dict[str, Any]] = field(default_factory=list)
    reference: str = ""
    filter_description: str = ""  # e.g., "last_seen > 30 days"
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return asdict(self)
    
    def __str__(self):
        return f"[{self.reference}] {self.server}: {self.device_count} devices"


@dataclass
class ComparisonResult:
    """Result of comparing two query result sets."""
    
    query1_ref: str
    query2_ref: str
    query1_count: int
    query2_count: int
    difference: int
    comparison_timestamp: str
    
    def __str__(self):
        q1_desc = f"{self.query1_ref} ({self.query1_count})"
        q2_desc = f"{self.query2_ref} ({self.query2_count})"
        
        if self.difference > 0:
            return f"{q2_desc} has {abs(self.difference)} more than {q1_desc}"
        elif self.difference < 0:
            return f"{q1_desc} has {abs(self.difference)} more than {q2_desc}"
        else:
            return f"{q1_desc} and {q2_desc} are equal"


class SessionDataManager:
    """Manage query data across a session with server context tracking."""
    
    def __init__(self):
        self.queries: List[QueryResult] = []
        self.result_index: Dict[str, QueryResult] = {}
        self.comparisons: List[ComparisonResult] = []
        self.bulk_updates: List[Dict[str, Any]] = []
        self.session_start = datetime.now(timezone.utc).isoformat()
    
    def record_query(
        self,
        server: str,
        profile: str,
        query_id: int,
        devices: List[Dict[str, Any]],
        reference: Optional[str] = None,
        filter_description: str = ""
    ) -> QueryResult:
        """Record a query result with full context.
        
        Args:
            server: Server URL or hostname
            profile: Profile name used (lab, production, test, etc.)
            query_id: FileWave Inventory Query ID
            devices: List of device objects returned
            reference: User-friendly reference name (auto-generated if not provided)
            filter_description: Description of any filters applied
        
        Returns:
            QueryResult object
        """
        query_num = len(self.queries) + 1
        
        # Generate reference if not provided
        if not reference:
            reference = f"query_{query_num}_{profile}"
        
        result = QueryResult(
            id=query_num,
            timestamp=datetime.now(timezone.utc).isoformat(),
            server=server,
            profile=profile,
            query_id=query_id,
            device_count=len(devices),
            devices=devices,
            reference=reference,
            filter_description=filter_description
        )
        
        self.queries.append(result)
        self.result_index[reference] = result
        
        return result
    
    def get_reference(self, ref: str) -> Optional[QueryResult]:
        """Retrieve query result by reference name."""
        return self.result_index.get(ref)
    
    def list_references(self) -> List[str]:
        """List all recorded reference names."""
        return list(self.result_index.keys())
    
    def list_queries(self, server: Optional[str] = None) -> List[QueryResult]:
        """List all queries in session, optionally filtered by server."""
        if server:
            return [q for q in self.queries if q.server == server or q.profile == server]
        return self.queries
    
    def print_query_log(self, server: Optional[str] = None):
        """Print formatted query log."""
        queries = self.list_queries(server)
        
        if not queries:
            print("No queries recorded in session.")
            return
        
        print("\n=== Session Query Log ===\n")
        for q in queries:
            filter_info = f" (filter: {q.filter_description})" if q.filter_description else ""
            print(f"[{q.reference}]")
            print(f"  Server: {q.server} (profile: {q.profile})")
            print(f"  Query ID: {q.query_id}")
            print(f"  Devices: {q.device_count}{filter_info}")
            print(f"  Time: {q.timestamp}")
            print()
    
    def compare(self, ref1: str, ref2: str) -> Optional[ComparisonResult]:
        """Compare two result sets with full context.
        
        Returns ComparisonResult or None if references not found.
        """
        q1 = self.result_index.get(ref1)
        q2 = self.result_index.get(ref2)
        
        if not (q1 and q2):
            missing = []
            if not q1:
                missing.append(ref1)
            if not q2:
                missing.append(ref2)
            print(f"ERROR: Reference(s) not found: {', '.join(missing)}")
            return None
        
        # Warn if comparing same server
        if q1.server == q2.server:
            print(f"⚠️  Warning: Both queries from {q1.server}")
            print(f"   Comparing [{ref1}] vs [{ref2}] from same server")
        
        result = ComparisonResult(
            query1_ref=ref1,
            query2_ref=ref2,
            query1_count=q1.device_count,
            query2_count=q2.device_count,
            difference=q2.device_count - q1.device_count,
            comparison_timestamp=datetime.now(timezone.utc).isoformat()
        )
        
        self.comparisons.append(result)
        return result
    
    def get_servers(self) -> List[str]:
        """Get list of unique servers queried in session."""
        return sorted(set(q.server for q in self.queries))
    
    def get_profiles(self) -> List[str]:
        """Get list of unique profiles used in session."""
        return sorted(set(q.profile for q in self.queries))
    
    def record_bulk_update(
        self,
        server: str,
        profile: str,
        csv_file: str,
        device_count: int,
        successful: int,
        failed: int
    ):
        """Record a bulk device update operation."""
        update_record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "server": server,
            "profile": profile,
            "csv_file": csv_file,
            "device_count": device_count,
            "successful": successful,
            "failed": failed
        }
        self.bulk_updates.append(update_record)
    
    def aggregate_by_server(self) -> Dict[str, Dict[str, Any]]:
        """Aggregate query statistics by server."""
        stats = {}
        
        for query in self.queries:
            if query.server not in stats:
                stats[query.server] = {
                    "server": query.server,
                    "profiles": set(),
                    "total_devices": 0,
                    "query_count": 0,
                    "queries": []
                }
            
            stats[query.server]["profiles"].add(query.profile)
            stats[query.server]["total_devices"] += query.device_count
            stats[query.server]["query_count"] += 1
            stats[query.server]["queries"].append(query.reference)
        
        # Convert sets to lists for JSON serialization
        for server in stats:
            stats[server]["profiles"] = sorted(stats[server]["profiles"])
        
        return stats
    
    def export_session(self) -> Dict[str, Any]:
        """Export session data as dictionary (for JSON serialization)."""
        return {
            "session_start": self.session_start,
            "queries": [q.to_dict() for q in self.queries],
            "comparisons": [asdict(c) for c in self.comparisons],
            "bulk_updates": self.bulk_updates,
            "servers": self.get_servers(),
            "profiles": self.get_profiles(),
            "summary": self.aggregate_by_server()
        }
    
    def export_json(self, filepath: str):
        """Export session data to JSON file."""
        with open(filepath, "w") as f:
            json.dump(self.export_session(), f, indent=2)
        print(f"Session exported to: {filepath}")
    
    def print_summary(self):
        """Print session summary."""
        print("\n=== Session Summary ===\n")
        print(f"Start time: {self.session_start}")
        print(f"Total queries: {len(self.queries)}")
        print(f"Total comparisons: {len(self.comparisons)}")
        print(f"Bulk updates: {len(self.bulk_updates)}")
        print(f"Servers queried: {', '.join(self.get_servers())}")
        print(f"Profiles used: {', '.join(self.get_profiles())}")
        print()
        
        # Per-server stats
        stats = self.aggregate_by_server()
        for server, data in stats.items():
            print(f"{server}:")
            print(f"  Profiles: {', '.join(data['profiles'])}")
            print(f"  Queries: {data['query_count']}")
            print(f"  Total devices: {data['total_devices']}")
        
        # Bulk updates summary
        if self.bulk_updates:
            print("\nBulk Updates:")
            for update in self.bulk_updates:
                print(f"  {update['timestamp']}: {update['profile']} ({update['successful']}/{update['device_count']})")


# Example usage
if __name__ == "__main__":
    mgr = SessionDataManager()
    
    # Simulate queries
    lab_devices = [
        {"name": "Device1", "os": "macOS"},
        {"name": "Device2", "os": "macOS"},
        {"name": "Device3", "os": "iOS"}
    ]
    
    prod_devices = [
        {"name": "ProdDevice1", "os": "macOS"},
        {"name": "ProdDevice2", "os": "macOS"},
        {"name": "ProdDevice3", "os": "macOS"},
        {"name": "ProdDevice4", "os": "iOS"},
        {"name": "ProdDevice5", "os": "iOS"}
    ]
    
    # Record queries
    lab_result = mgr.record_query(
        server="filewave.company.com",
        profile="lab",
        query_id=1,
        devices=lab_devices,
        reference="lab_macos"
    )
    
    prod_result = mgr.record_query(
        server="filewave.company.com",
        profile="production",
        query_id=1,
        devices=prod_devices,
        reference="prod_macos"
    )
    
    print("Recorded queries:")
    print(f"  {lab_result}")
    print(f"  {prod_result}")
    
    # Compare
    comparison = mgr.compare("lab_macos", "prod_macos")
    print(f"\nComparison: {comparison}")
    
    # Print logs
    mgr.print_query_log()
    mgr.print_summary()
```

### manifest.json

```json
{
  "name": "filewave",
  "version": "1.3.0",
  "displayName": "FileWave UEM API",
  "description": "Query FileWave device inventory with multi-server support, intelligent filtering, and session-level data segregation",
  "keywords": [
    "filewave",
    "uem",
    "endpoint management",
    "inventory",
    "devices",
    "multi-server",
    "mdm"
  ],
  "author": "Joshua Levitsky (@jlevitsk)",
  "license": "MIT",
  "repository": "https://github.com/jlevitsk/filewave-skill",
  "bugs": "https://github.com/jlevitsk/filewave-skill/issues",
  "homepage": "https://clawhub.com/skills/filewave",
  
  "requires": {
    "python": "3.7+",
    "packages": ["requests"]
  },
  
  "installation": {
    "onInstall": "python3 lib/onboarding.py",
    "onUpgrade": "echo 'FileWave skill updated'",
    "postInstallMessage": "Run 'filewave setup' to add more servers or 'filewave --help' for commands"
  },
  
  "files": {
    "executable": "./filewave",
    "modules": [
      "lib/api_utils.py",
      "lib/config_manager.py",
      "lib/query_parser.py",
      "lib/session_data_manager.py",
      "lib/device_cache.py",
      "lib/bulk_update_handler.py",
      "lib/device_hierarchy.py",
      "lib/device_hierarchy_analysis.py",
      "lib/device_analytics.py",
      "lib/onboarding.py"
    ],
    "documentation": [
      "docs/README.md",
      "docs/CLI_REFERENCE.md",
      "docs/BULK_UPDATE.md",
      "docs/ONBOARDING.md",
      "docs/API_CAPABILITIES.md",
      "docs/CREDENTIAL_ARCHITECTURE.md",
      "docs/SESSION_DATA_MANAGER.md"
    ],
    "configuration": {
      "path": "~/.filewave/config",
      "format": "ini",
      "userCreated": true
    }
  },
  
  "commands": [
    {
      "name": "filewave",
      "description": "FileWave UEM device inventory queries",
      "usage": "filewave [command] [options]",
      "subcommands": [
        {
          "name": "setup",
          "description": "Interactive server configuration"
        },
        {
          "name": "profiles",
          "description": "List configured servers"
        },
        {
          "name": "query",
          "description": "Query device inventory",
          "options": [
            "--query-id ID (required) Inventory Query ID",
            "--profile NAME (optional) Server profile to use",
            "--filter EXPR (optional) Filter expression (repeatable)",
            "--reference NAME (optional) Name for this query result",
            "--format [text|json] (default: text)"
          ]
        },
        {
          "name": "compare",
          "description": "Compare two query results",
          "args": "REF1 REF2"
        },
        {
          "name": "session-log",
          "description": "Show queries in current session",
          "options": [
            "--server HOSTNAME (optional) Filter by server"
          ]
        },
        {
          "name": "summary",
          "description": "Session statistics and summary"
        },
        {
          "name": "device-details",
          "description": "Show full device info (groups, clone status)"
        },
        {
          "name": "device-search",
          "description": "Search for device by name or serial"
        },
        {
          "name": "cache-status",
          "description": "Show device lookup cache status"
        },
        {
          "name": "bulk-template",
          "description": "Generate CSV template for bulk updates"
        },
        {
          "name": "bulk-update",
          "description": "Execute bulk device update from CSV"
        },
        {
          "name": "hierarchy",
          "description": "Analyze device clone relationships"
        },
        {
          "name": "hierarchy-batch",
          "description": "Batch analyze device hierarchies"
        },
        {
          "name": "find-devices",
          "description": "Find all devices by product type (iPad, iPhone, Mac, etc.)"
        },
        {
          "name": "update-model",
          "description": "Trigger a Model Update to commit pending changes"
        },
        {
          "name": "insights",
          "description": "Fleet analytics and reporting"
        },
        {
          "name": "warm-cache",
          "description": "Preload device cache from smart groups"
        }
      ]
    }
  ],
  
  "capabilities": [
    "Multi-server support with profiles",
    "Natural language filter expressions",
    "Session-level data segregation",
    "Cross-server comparison with validation",
    "Secure credential storage (chmod 600)",
    "JSON and text output formats",
    "Interactive setup wizard",
    "Device inventory querying"
  ],
  
  "supportedPlatforms": [
    "macOS",
    "Linux"
  ],
  
  "fileWaveCompatibility": {
    "versionMin": "15.0.0",
    "versionMax": null,
    "notes": "Designed for FileWave 15.5.0+ (Inventory Query API)"
  },
  
  "changelog": {
    "1.3.0": {
      "date": "2026-02-16",
      "changes": [
        "New: warm-cache command (preload device cache from smart groups)",
        "New: cache-status command (inspect cache state)",
        "Improved: Parallel device detail lookups via ThreadPoolExecutor",
        "Improved: Dual-index cache (name + ID keys) for faster lookups",
        "Performance: 60ms cached / 257ms warm / 565ms cold (from 909ms baseline)"
      ]
    },
    "1.2.0": {
      "date": "2026-02-13",
      "changes": [
        "New: find-devices command (type-aware device discovery via internal API)",
        "New: update-model command (trigger Model Update to commit changes)",
        "Improved: device-search now returns ALL matches (was first-only)",
        "Added: Internal devices API integration (/filewave/api/devices/internal/devices)",
        "Added: Hardware identification via invf_Client_device_product_name",
        "Added: Smart group fast-path with recursive fallback for fresh servers"
      ]
    },
    "1.1.0": {
      "date": "2026-02-13",
      "changes": [
        "Code audit: removed hardcoded credentials, unified API patterns",
        "Deprecated datetime.utcnow() calls",
        "Documentation accuracy fixes across all docs",
        "Manifest updated with all modules and subcommands"
      ]
    },
    "1.0.0": {
      "date": "2026-02-12",
      "changes": [
        "Initial release",
        "Multi-server profile support",
        "Natural language filtering",
        "Session data segregation",
        "Cross-server comparison",
        "Comprehensive documentation"
      ]
    }
  },
  
  "dependencies": [],
  
  "testing": {
    "tested_against": "filewave.company.com (FileWave lab server)",
    "test_query_id": 1,
    "verified_commands": [
      "filewave profiles",
      "filewave query --query-id 1",
      "filewave session-log",
      "filewave summary",
      "filewave find-devices iPad",
      "filewave device-search iPad",
      "filewave device-details 213",
      "filewave warm-cache",
      "filewave cache-status"
    ]
  },
  
  "security": {
    "credentialStorage": "~/.filewave/config (INI file, chmod 600)",
    "tokenHandling": "Never logged or transmitted outside API calls",
    "envVarOverride": "FILEWAVE_SERVER and FILEWAVE_TOKEN supported for CI/CD"
  },
  
  "examples": [
    {
      "description": "List configured servers",
      "command": "filewave profiles"
    },
    {
      "description": "Query device inventory",
      "command": "filewave query --query-id 1 --reference lab_macos"
    },
    {
      "description": "Query with filter",
      "command": "filewave query --query-id 1 --filter 'last_seen > 30 days'"
    },
    {
      "description": "Compare two servers",
      "command": "filewave query --query-id 1 --profile lab --reference lab\nfilewave query --query-id 1 --profile production --reference prod\nfilewave compare lab prod"
    },
    {
      "description": "JSON export",
      "command": "filewave query --query-id 1 --format json > devices.json"
    }
  ],
  
  "support": {
    "author": "Joshua Levitsky",
    "email": "josh.levitsky@filewave.com",
    "github": "https://github.com/jlevitsk",
    "documentation": "https://github.com/jlevitsk/filewave-skill",
    "issues": "https://github.com/jlevitsk/filewave-skill/issues",
    "discussions": "https://discord.gg/clawd"
  }
}
```

