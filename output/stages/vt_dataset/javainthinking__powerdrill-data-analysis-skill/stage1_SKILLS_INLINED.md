---
name: powerdrill-data-analysis
description: This skill should be used when the user wants to analyze, explore, visualize, or query data using Powerdrill. Covers listing, creating, and deleting datasets; uploading local files as data sources; creating analysis sessions; running natural-language data analysis queries; and retrieving charts, tables, and insights. Triggers on requests like "analyze my data", "query my dataset", "upload this file for analysis", "list my datasets", "create a dataset", "visualize sales trends", "continue my previous analysis", "delete this dataset", or any data exploration task mentioning Powerdrill.
license: MIT
compatibility: claude
metadata:
  audience: human
  workflow: powerdrill
---

# Powerdrill Data Analysis Skill

Analyze data using the Powerdrill API via the Python client at `scripts/powerdrill_client.py`. All operations use the Powerdrill REST API v2 (`https://ai.data.cloud/api`).

## Prerequisites & Setup

Before using any Powerdrill functions, the user must have:

1. **A Powerdrill Teamspace** - Created by following: https://www.youtube.com/watch?v=I-0yGD9HeDw
2. **API Credentials** - Obtained by following: https://www.youtube.com/watch?v=qs-GsUgjb1g

Set these environment variables before running any script:

```bash
export POWERDRILL_USER_ID="your_user_id"
export POWERDRILL_PROJECT_API_KEY="your_project_api_key"
```

The only Python dependency is `requests`. Install with: `pip install requests`

If a call fails with an authentication error, verify the two environment variables are set and the API key is valid.

## How to Use

Import the client module and call functions directly. All functions read credentials from the environment automatically.

```python
import sys
sys.path.insert(0, "/absolute/path/to/scripts")  # adjust to actual location
from powerdrill_client import *
```

Or run via CLI:

```bash
python scripts/powerdrill_client.py <command> [args]
```

## Available Functions

### Datasets

#### `list_datasets(page_number=1, page_size=10, search=None) -> dict`
List datasets in the user's account. Typically the first step in any workflow.

```python
result = list_datasets(search="sales")
for ds in result["data"]["records"]:
    print(ds["id"], ds["name"])
```

#### `create_dataset(name, description="") -> dict`
Create a new empty dataset. Returns `{"data": {"id": "dset-..."}}`.

```python
ds = create_dataset("Q4 Sales Data", "Quarterly sales analysis")
dataset_id = ds["data"]["id"]
```

#### `get_dataset_overview(dataset_id) -> dict`
Get dataset summary, exploration questions, and keywords. Use after data sources are synced.

```python
overview = get_dataset_overview(dataset_id)
print(overview["data"]["summary"])
for q in overview["data"]["exploration_questions"]:
    print(f"  - {q}")
```

#### `get_dataset_status(dataset_id) -> dict`
Check how many data sources are synced/syncing/invalid.

```python
status = get_dataset_status(dataset_id)
# status["data"] = {"synched_count": 3, "synching_count": 0, "invalid_count": 0}
```

#### `delete_dataset(dataset_id) -> dict`
Permanently delete a dataset and all its data sources. **Irreversible** - always confirm with the user first.

### Data Sources

#### `list_data_sources(dataset_id, page_number=1, page_size=10, status=None) -> dict`
List files within a dataset. Filter by status: `synched`, `synching`, `invalid`.

```python
sources = list_data_sources(dataset_id, status="synched")
```

#### `create_data_source(dataset_id, name, *, url=None, file_object_key=None) -> dict`
Create a data source from a public URL or an uploaded file key. Provide exactly one of `url` or `file_object_key`.

```python
# From public URL
ds = create_data_source(dataset_id, "report.pdf", url="https://example.com/report.pdf")

# From uploaded file (see upload_local_file)
ds = create_data_source(dataset_id, "data.csv", file_object_key=key)
```

#### `upload_local_file(file_path) -> str`
Upload a local file via multipart upload. Returns `file_object_key` for use with `create_data_source()`.

Supported formats: `.csv`, `.tsv`, `.md`, `.mdx`, `.json`, `.txt`, `.pdf`, `.pptx`, `.docx`, `.xls`, `.xlsx`

#### `upload_and_create_data_source(dataset_id, file_path) -> dict`
Convenience function: uploads a local file then creates the data source in one call.

```python
result = upload_and_create_data_source(dataset_id, "/path/to/sales.csv")
datasource_id = result["data"]["id"]
```

#### `wait_for_dataset_sync(dataset_id, max_attempts=30, delay_seconds=3.0) -> dict`
Poll until all data sources in the dataset are synced. Raises `RuntimeError` on timeout or if invalid sources are detected.

```python
upload_and_create_data_source(dataset_id, "data.csv")
wait_for_dataset_sync(dataset_id)  # blocks until synced
```

### Sessions

#### `create_session(name, output_language="AUTO", job_mode="AUTO", max_contextual_job_history=10) -> dict`
Create an analysis session. Required before running jobs.

```python
session = create_session("Sales Analysis Session")
session_id = session["data"]["id"]
```

#### `list_sessions(page_number=1, page_size=10, search=None) -> dict`
List existing sessions. Use to find a previous session for resumption.

#### `delete_session(session_id) -> dict`
Delete a session. Use during cleanup after analysis is complete.

### Jobs (Data Analysis)

#### `create_job(session_id, question, dataset_id=None, datasource_ids=None, stream=False, output_language="AUTO", job_mode="AUTO") -> dict`
Run a natural-language analysis query. This is the core analysis function.

**Non-streaming** (default): returns full response with all blocks.

```python
result = create_job(session_id, "What are the top 5 products by revenue?", dataset_id=dataset_id)
for block in result["data"]["blocks"]:
    if block["type"] == "MESSAGE":
        print(block["content"])
    elif block["type"] == "TABLE":
        print(f"Table: {block['content']['url']}")
    elif block["type"] == "IMAGE":
        print(f"Chart: {block['content']['url']}")
```

**Streaming**: returns parsed result with accumulated text and separate blocks.

```python
result = create_job(session_id, "Summarize trends", dataset_id=dataset_id, stream=True)
print(result["text"])        # accumulated MESSAGE text
for b in result["blocks"]:   # TABLE, IMAGE, etc.
    print(b["type"], b["content"])
```

**Response block types:**
- `MESSAGE` - Analytical text
- `CODE` - Code snippets (Markdown)
- `TABLE` - `{name, url, expires_at}` - download before expiration
- `IMAGE` - `{name, url, expires_at}` - download before expiration
- `SOURCES` - Citation references
- `QUESTIONS` - Suggested follow-up questions
- `CHART_INFO` - Chart configuration and data

### Cleanup

#### `cleanup(session_id=None, dataset_id=None) -> None`
Delete session and/or dataset after analysis. Always call this when done.

```python
cleanup(session_id=session_id, dataset_id=dataset_id)
```

#### `cleanup_session(session_id) -> None` / `cleanup_dataset(dataset_id) -> None`
Delete individual resources. Errors are logged but not raised.

## Recommended Workflows

### Full analysis workflow (upload, analyze, cleanup)

```python
from powerdrill_client import *

# 1. Create dataset and upload data
ds = create_dataset("My Analysis")
dataset_id = ds["data"]["id"]

upload_and_create_data_source(dataset_id, "/path/to/data.csv")
wait_for_dataset_sync(dataset_id)

# 2. Create session and run analysis
session = create_session("Analysis Session")
session_id = session["data"]["id"]

result = create_job(session_id, "What are the key trends?", dataset_id=dataset_id)
for block in result["data"]["blocks"]:
    if block["type"] == "MESSAGE":
        print(block["content"])

# 3. Ask follow-up questions (same session for context)
result = create_job(session_id, "Break this down by region", dataset_id=dataset_id)

# 4. Cleanup when done
cleanup(session_id=session_id, dataset_id=dataset_id)
```

### Analyze existing dataset

```python
from powerdrill_client import *

# 1. Find the dataset
datasets = list_datasets(search="sales")
dataset_id = datasets["data"]["records"][0]["id"]

# 2. Explore it
overview = get_dataset_overview(dataset_id)
print(overview["data"]["summary"])

# 3. Create session and analyze
session = create_session("Quick Analysis")
session_id = session["data"]["id"]

result = create_job(session_id, overview["data"]["exploration_questions"][0], dataset_id=dataset_id)

# 4. Cleanup session when done (keep dataset)
cleanup_session(session_id)
```

### CLI usage

```bash
# List datasets
python scripts/powerdrill_client.py list-datasets --search "sales"

# Create dataset + upload file
python scripts/powerdrill_client.py create-dataset "Test Data"
python scripts/powerdrill_client.py upload-file dset-xxx /path/to/file.csv
python scripts/powerdrill_client.py wait-sync dset-xxx

# Create session and run a job
python scripts/powerdrill_client.py create-session "My Session"
python scripts/powerdrill_client.py create-job SESSION_ID "Summarize the data" --dataset-id dset-xxx

# Cleanup
python scripts/powerdrill_client.py cleanup --session-id SESSION_ID --dataset-id dset-xxx
```

## Error Handling

- **Authentication errors:** Verify `POWERDRILL_USER_ID` and `POWERDRILL_PROJECT_API_KEY`. Direct the user to the setup videos above.
- **Dataset not found:** Re-run `list_datasets()` to verify the ID. The dataset may have been deleted.
- **Job execution failure:** Ensure the dataset has at least one synced data source (`wait_for_dataset_sync()`). Retry with a rephrased question.
- **Upload timeout:** `wait_for_dataset_sync()` polls up to 30 attempts (90s). Use `get_dataset_status()` to check manually.
- **Invalid data sources:** Check file format is supported. Re-upload with correct file type.
- **Rate limiting:** Wait before retrying. Space out rapid sequential API calls.

## Important Notes

- Always create a session before running analysis jobs
- Always call `cleanup()` to delete sessions and datasets after analysis is complete
- Sessions maintain conversational context - reuse the same session for related follow-up questions
- TABLE and IMAGE URLs in job responses expire - download or present results promptly
- Call `wait_for_dataset_sync()` after uploading files, before running analysis
- Dataset and session names are limited to 128 characters
- Supported file formats: `.csv`, `.tsv`, `.md`, `.mdx`, `.json`, `.txt`, `.pdf`, `.pptx`, `.docx`, `.xls`, `.xlsx`

## [Additional Markdown]

### README.md

# Powerdrill Data Analysis Skill

A [Claude Code](https://docs.anthropic.com/en/docs/claude-code) skill for AI-powered data analysis using the [Powerdrill](https://chat.powerdrill.ai/) platform. Upload datasets, ask natural-language questions, and get insights with charts, tables, and analytical reports.

## What This Does

This skill enables Claude to analyze data through Powerdrill's API. Given a file or dataset, Claude can:

- Upload local files (CSV, Excel, PDF, etc.) for analysis
- Ask natural-language questions about your data
- Generate charts, tables, and statistical insights
- Manage datasets and analysis sessions
- Automatically clean up resources when done

## Quick Start

### 1. Get Powerdrill Credentials

You need a Powerdrill Teamspace and API key:

1. **Create a Teamspace** - [Watch setup tutorial](https://www.youtube.com/watch?v=I-0yGD9HeDw)
2. **Get your API key** - [Watch API key tutorial](https://www.youtube.com/watch?v=qs-GsUgjb1g)

### 2. Set Environment Variables

```bash
export POWERDRILL_USER_ID="your_user_id"
export POWERDRILL_PROJECT_API_KEY="your_project_api_key"
```

### 3. Install Dependency

```bash
pip install requests
```

### 4. Run

**As a Python library:**

```python
from scripts.powerdrill_client import *

# Create dataset and upload a file
ds = create_dataset("Sales Data")
dataset_id = ds["data"]["id"]

upload_and_create_data_source(dataset_id, "sales.csv")
wait_for_dataset_sync(dataset_id)

# Create session and ask questions
session = create_session("Analysis")
session_id = session["data"]["id"]

result = create_job(session_id, "What are the top 5 products by revenue?", dataset_id=dataset_id)
for block in result["data"]["blocks"]:
    if block["type"] == "MESSAGE":
        print(block["content"])

# Clean up when done
cleanup(session_id=session_id, dataset_id=dataset_id)
```

**As a CLI:**

```bash
python scripts/powerdrill_client.py create-dataset "Sales Data"
python scripts/powerdrill_client.py upload-file dset-xxx sales.csv
python scripts/powerdrill_client.py wait-sync dset-xxx
python scripts/powerdrill_client.py create-session "Analysis"
python scripts/powerdrill_client.py create-job SESSION_ID "What are the top 5 products by revenue?" --dataset-id dset-xxx
python scripts/powerdrill_client.py cleanup --session-id SESSION_ID --dataset-id dset-xxx
```

## Project Structure

```
powerdrill-skills/
  SKILL.md                        # Skill definition (Claude Code reads this)
  README.md                       # This file
  scripts/
    powerdrill_client.py           # Python API client + CLI
  test/
    testdata.csv                   # Sample data for testing (gitignored)
```

## API Coverage

The Python client covers all Powerdrill API v2 endpoints:

| Function | API Endpoint | Description |
|----------|-------------|-------------|
| `list_datasets()` | `GET /v2/team/datasets` | List all datasets |
| `create_dataset()` | `POST /v2/team/datasets` | Create a new dataset |
| `get_dataset_overview()` | `GET /v2/team/datasets/{id}/overview` | Get dataset summary and suggested questions |
| `get_dataset_status()` | `GET /v2/team/datasets/{id}/status` | Check data source sync status |
| `delete_dataset()` | `DELETE /v2/team/datasets/{id}` | Delete a dataset |
| `list_data_sources()` | `GET /v2/team/datasets/{id}/datasources` | List files in a dataset |
| `create_data_source()` | `POST /v2/team/datasets/{id}/datasources` | Add a data source (URL or uploaded file) |
| `upload_local_file()` | `POST /v2/team/file/init-multipart-upload` | Upload a local file via multipart upload |
| `upload_and_create_data_source()` | (composite) | Upload + create data source in one call |
| `wait_for_dataset_sync()` | `GET /v2/team/datasets/{id}/status` | Poll until all sources are synced |
| `list_sessions()` | `GET /v2/team/sessions` | List analysis sessions |
| `create_session()` | `POST /v2/team/sessions` | Create a new session |
| `delete_session()` | `DELETE /v2/team/sessions/{id}` | Delete a session |
| `create_job()` | `POST /v2/team/jobs` | Run a natural-language analysis query |
| `cleanup()` | (composite) | Delete session and dataset |

## Supported File Formats

`.csv`, `.tsv`, `.md`, `.mdx`, `.json`, `.txt`, `.pdf`, `.pptx`, `.docx`, `.xls`, `.xlsx`

## Analysis Response Types

When you run `create_job()`, the response contains blocks of different types:

| Block Type | Content |
|-----------|---------|
| `MESSAGE` | Analytical text and conclusions |
| `CODE` | Python code used for analysis |
| `TABLE` | CSV download URL (expires after ~6 days) |
| `IMAGE` | Chart/visualization PNG URL (expires after ~6 days) |
| `SOURCES` | File citations and references |
| `QUESTIONS` | Suggested follow-up questions |
| `CHART_INFO` | Chart configuration data |

## CLI Reference

```
python scripts/powerdrill_client.py <command> [options]

Datasets:
  list-datasets [--search TEXT] [--page-size N]
  create-dataset NAME [--description TEXT]
  get-dataset-overview DATASET_ID
  delete-dataset DATASET_ID

Data Sources:
  list-data-sources DATASET_ID
  upload-file DATASET_ID FILE_PATH
  wait-sync DATASET_ID

Sessions:
  list-sessions [--search TEXT]
  create-session NAME [--output-language LANG]
  delete-session SESSION_ID

Jobs:
  create-job SESSION_ID QUESTION [--dataset-id ID] [--stream]

Cleanup:
  cleanup [--session-id ID] [--dataset-id ID]
```

## Key Concepts

- **Dataset** - A container that holds one or more data sources (files)
- **Data Source** - An individual file uploaded to a dataset
- **Session** - A conversation context that maintains history across multiple analysis jobs
- **Job** - A single natural-language analysis query against a dataset

### Typical Workflow

```
create_dataset -> upload file -> wait_for_sync -> create_session -> create_job (repeat) -> cleanup
```

Always create a session before running jobs. Always call `cleanup()` after analysis to delete temporary sessions and datasets.

## References

- [Powerdrill API Documentation](https://docs.powerdrill.ai/api-reference/v2)
- [Quick Start Guide](https://docs.powerdrill.ai/developer-guides/quick-start-v2)
- [Streaming Response Handling](https://docs.powerdrill.ai/api-reference/v2/streaming#streaming-response)
- [Checking Data Source Status](https://docs.powerdrill.ai/api-reference/v2/how-to-check-data-sources)
- [Powerdrill MCP Server (Node.js)](https://github.com/powerdrillai/powerdrill-mcp)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "javainthinking",
  "slug": "powerdrill-data-analysis-skill",
  "displayName": "powerdrill-data-analysis",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770474551757,
    "commit": "https://github.com/openclaw/skills/commit/3b0192f06c9adc67c487c605181b7b0a737dafc7"
  },
  "history": []
}
```

### scripts/powerdrill_client.py

```python
"""
Powerdrill API Client

A Python client for the Powerdrill Data Analysis API v2.
All endpoints use the base URL: https://ai.data.cloud/api

Required environment variables:
  POWERDRILL_USER_ID        - Your Powerdrill user ID
  POWERDRILL_PROJECT_API_KEY - Your Powerdrill project API key
"""

import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = "https://ai.data.cloud/api"

# Shared session with automatic retries on transient errors
_session = requests.Session()
_retry = Retry(total=3, backoff_factor=1, status_forcelist=[502, 503, 504])
_session.mount("https://", HTTPAdapter(max_retries=_retry))
_session.mount("http://", HTTPAdapter(max_retries=_retry))


def _get_env():
    """Return (user_id, api_key) from environment, or exit with guidance."""
    user_id = os.environ.get("POWERDRILL_USER_ID", "")
    api_key = os.environ.get("POWERDRILL_PROJECT_API_KEY", "")
    if not user_id or not api_key:
        print(
            "Error: POWERDRILL_USER_ID and POWERDRILL_PROJECT_API_KEY must be set.\n"
            "Setup guide:\n"
            "  1. Create a Teamspace: https://www.youtube.com/watch?v=I-0yGD9HeDw\n"
            "  2. Get API credentials: https://www.youtube.com/watch?v=qs-GsUgjb1g",
            file=sys.stderr,
        )
        sys.exit(1)
    return user_id, api_key


def _headers(api_key: str) -> dict:
    return {
        "x-pd-api-key": api_key,
        "Content-Type": "application/json",
    }


def _check_response(resp: requests.Response) -> dict:
    """Raise on HTTP error, then check Powerdrill code field."""
    resp.raise_for_status()
    data = resp.json()
    if data.get("code") != 0:
        raise RuntimeError(
            f"Powerdrill API error (code={data.get('code')}): "
            f"{data.get('message', json.dumps(data))}"
        )
    return data


# ---------------------------------------------------------------------------
# Datasets
# ---------------------------------------------------------------------------

def list_datasets(
    page_number: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
) -> dict:
    """GET /v2/team/datasets - List datasets."""
    user_id, api_key = _get_env()
    params = {"user_id": user_id, "page_number": page_number, "page_size": page_size}
    if search:
        params["search"] = search
    resp = _session.get(f"{BASE_URL}/v2/team/datasets", headers=_headers(api_key), params=params)
    return _check_response(resp)


def create_dataset(name: str, description: str = "") -> dict:
    """POST /v2/team/datasets - Create a new dataset."""
    user_id, api_key = _get_env()
    payload = {"name": name, "user_id": user_id}
    if description:
        payload["description"] = description
    resp = _session.post(f"{BASE_URL}/v2/team/datasets", headers=_headers(api_key), json=payload)
    return _check_response(resp)


def get_dataset_overview(dataset_id: str) -> dict:
    """GET /v2/team/datasets/{id}/overview - Get dataset overview."""
    user_id, api_key = _get_env()
    resp = _session.get(
        f"{BASE_URL}/v2/team/datasets/{dataset_id}/overview",
        headers=_headers(api_key),
        params={"user_id": user_id},
    )
    return _check_response(resp)


def get_dataset_status(dataset_id: str) -> dict:
    """GET /v2/team/datasets/{id}/status - Check data-source sync status."""
    user_id, api_key = _get_env()
    resp = _session.get(
        f"{BASE_URL}/v2/team/datasets/{dataset_id}/status",
        headers=_headers(api_key),
        params={"user_id": user_id},
    )
    return _check_response(resp)


def delete_dataset(dataset_id: str) -> dict:
    """DELETE /v2/team/datasets/{id} - Delete a dataset."""
    user_id, api_key = _get_env()
    resp = _session.delete(
        f"{BASE_URL}/v2/team/datasets/{dataset_id}",
        headers=_headers(api_key),
        json={"user_id": user_id},
    )
    return _check_response(resp)


# ---------------------------------------------------------------------------
# Data Sources
# ---------------------------------------------------------------------------

def list_data_sources(
    dataset_id: str,
    page_number: int = 1,
    page_size: int = 10,
    status: Optional[str] = None,
) -> dict:
    """GET /v2/team/datasets/{id}/datasources - List data sources in a dataset."""
    user_id, api_key = _get_env()
    params = {"user_id": user_id, "page_number": page_number, "page_size": page_size}
    if status:
        params["status"] = status
    resp = _session.get(
        f"{BASE_URL}/v2/team/datasets/{dataset_id}/datasources",
        headers=_headers(api_key),
        params=params,
    )
    return _check_response(resp)


def create_data_source(
    dataset_id: str,
    name: str,
    *,
    url: Optional[str] = None,
    file_object_key: Optional[str] = None,
) -> dict:
    """POST /v2/team/datasets/{id}/datasources - Create a data source.

    Provide either `url` (public file URL) or `file_object_key` (from upload).
    """
    user_id, api_key = _get_env()
    payload = {"name": name, "type": "FILE", "user_id": user_id}
    if url:
        payload["url"] = url
    elif file_object_key:
        payload["file_object_key"] = file_object_key
    else:
        raise ValueError("Either url or file_object_key must be provided")
    resp = _session.post(
        f"{BASE_URL}/v2/team/datasets/{dataset_id}/datasources",
        headers=_headers(api_key),
        json=payload,
    )
    return _check_response(resp)


# ---------------------------------------------------------------------------
# Local File Upload (multipart)
# ---------------------------------------------------------------------------

def _initiate_multipart_upload(file_name: str, file_size: int) -> dict:
    """POST /v2/team/file/init-multipart-upload"""
    user_id, api_key = _get_env()
    payload = {"file_name": file_name, "file_size": file_size, "user_id": user_id}
    resp = _session.post(
        f"{BASE_URL}/v2/team/file/init-multipart-upload",
        headers=_headers(api_key),
        json=payload,
    )
    return _check_response(resp)


def _complete_multipart_upload(
    file_object_key: str, upload_id: str, part_etags: list
) -> dict:
    """POST /v2/team/file/complete-multipart-upload"""
    user_id, api_key = _get_env()
    payload = {
        "file_object_key": file_object_key,
        "upload_id": upload_id,
        "part_etags": part_etags,
        "user_id": user_id,
    }
    resp = _session.post(
        f"{BASE_URL}/v2/team/file/complete-multipart-upload",
        headers=_headers(api_key),
        json=payload,
    )
    return _check_response(resp)


def upload_local_file(file_path: str) -> str:
    """Upload a local file via multipart upload.

    Returns the file_object_key to be used with create_data_source().
    """
    p = Path(file_path)
    if not p.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    file_size = p.stat().st_size
    file_name = p.name

    # Step 1: Initiate
    init = _initiate_multipart_upload(file_name, file_size)
    upload_id = init["data"]["upload_id"]
    file_object_key = init["data"]["file_object_key"]
    part_items = init["data"]["part_items"]

    # Step 2: Upload each part
    part_etags = []
    with open(p, "rb") as f:
        for part in part_items:
            chunk = f.read(part["size"])
            put_resp = requests.put(
                part["upload_url"],
                data=chunk,
                headers={"Content-Type": "application/octet-stream"},
            )
            put_resp.raise_for_status()
            etag = put_resp.headers.get("ETag", "").strip('"')
            part_etags.append({"number": part["number"], "etag": etag})

    # Step 3: Complete
    _complete_multipart_upload(file_object_key, upload_id, part_etags)
    return file_object_key


def upload_and_create_data_source(dataset_id: str, file_path: str) -> dict:
    """Upload a local file then create a data source in the given dataset.

    Returns the create_data_source response.
    """
    file_object_key = upload_local_file(file_path)
    file_name = Path(file_path).name
    return create_data_source(dataset_id, file_name, file_object_key=file_object_key)


# ---------------------------------------------------------------------------
# Wait for Data Sources to Sync
# ---------------------------------------------------------------------------

def wait_for_dataset_sync(
    dataset_id: str,
    max_attempts: int = 30,
    delay_seconds: float = 3.0,
) -> dict:
    """Poll dataset status until all data sources are synched.

    Returns the final status response.
    Raises RuntimeError on timeout or if invalid sources are detected.
    """
    for attempt in range(1, max_attempts + 1):
        status = get_dataset_status(dataset_id)
        d = status["data"]
        synched = d["synched_count"]
        invalid = d["invalid_count"]
        synching = d["synching_count"]

        if invalid > 0:
            raise RuntimeError(
                f"Dataset {dataset_id} has {invalid} invalid data source(s). "
                "Check file format and re-upload."
            )
        if synching == 0:
            print(f"All {synched} data source(s) synced.", file=sys.stderr)
            return status

        print(
            f"[{attempt}/{max_attempts}] {synching} source(s) still syncing, "
            f"{synched} synced. Waiting {delay_seconds}s...",
            file=sys.stderr,
        )
        time.sleep(delay_seconds)

    raise RuntimeError(
        f"Timed out after {max_attempts} attempts waiting for dataset {dataset_id} to sync."
    )


# ---------------------------------------------------------------------------
# Sessions
# ---------------------------------------------------------------------------

def list_sessions(
    page_number: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
) -> dict:
    """GET /v2/team/sessions - List sessions."""
    user_id, api_key = _get_env()
    params = {"user_id": user_id, "page_number": page_number, "page_size": page_size}
    if search:
        params["search"] = search
    resp = _session.get(f"{BASE_URL}/v2/team/sessions", headers=_headers(api_key), params=params)
    return _check_response(resp)


def create_session(
    name: str,
    output_language: str = "AUTO",
    job_mode: str = "AUTO",
    max_contextual_job_history: int = 10,
) -> dict:
    """POST /v2/team/sessions - Create a new session."""
    user_id, api_key = _get_env()
    payload = {
        "name": name,
        "user_id": user_id,
        "output_language": output_language,
        "job_mode": job_mode,
        "max_contextual_job_history": max_contextual_job_history,
        "agent_id": "DATA_ANALYSIS_AGENT",
    }
    resp = _session.post(f"{BASE_URL}/v2/team/sessions", headers=_headers(api_key), json=payload)
    return _check_response(resp)


def delete_session(session_id: str) -> dict:
    """DELETE /v2/team/sessions/{id} - Delete a session."""
    user_id, api_key = _get_env()
    resp = _session.delete(
        f"{BASE_URL}/v2/team/sessions/{session_id}",
        headers=_headers(api_key),
        json={"user_id": user_id},
    )
    return _check_response(resp)


# ---------------------------------------------------------------------------
# Jobs
# ---------------------------------------------------------------------------

def create_job(
    session_id: str,
    question: str,
    dataset_id: Optional[str] = None,
    datasource_ids: Optional[list] = None,
    stream: bool = False,
    output_language: str = "AUTO",
    job_mode: str = "AUTO",
) -> dict | str:
    """POST /v2/team/jobs - Create an analysis job.

    When stream=False, returns parsed JSON response.
    When stream=True, returns the full streamed text (parsed SSE events).
    """
    user_id, api_key = _get_env()
    payload = {
        "session_id": session_id,
        "user_id": user_id,
        "question": question,
        "stream": stream,
        "output_language": output_language,
        "job_mode": job_mode,
    }
    if dataset_id:
        payload["dataset_id"] = dataset_id
    if datasource_ids:
        payload["datasource_ids"] = datasource_ids

    if not stream:
        resp = _session.post(
            f"{BASE_URL}/v2/team/jobs", headers=_headers(api_key), json=payload
        )
        return _check_response(resp)

    # Streaming mode - parse SSE events
    resp = _session.post(
        f"{BASE_URL}/v2/team/jobs",
        headers=_headers(api_key),
        json=payload,
        stream=True,
    )
    resp.raise_for_status()

    result = _parse_streaming_response(resp)
    return result


def _parse_streaming_response(resp: requests.Response) -> dict:
    """Parse SSE streaming response into a structured result.

    Returns a dict with:
      - job_id: str
      - text: str (accumulated MESSAGE content)
      - blocks: list of non-MESSAGE blocks (TABLE, IMAGE, CODE, etc.)
    """
    job_id = ""
    text_parts = []
    blocks = []
    current_event = None

    for line in resp.iter_lines(decode_unicode=True):
        if not line:
            continue
        if line.startswith(":keep-alive"):
            continue
        if line.startswith("event:"):
            current_event = line[len("event:"):].strip()
            if current_event == "END_MARK":
                break
            continue
        if line.startswith("data:"):
            raw = line[len("data:"):].strip()
            if raw == "[DONE]":
                break
            try:
                event = json.loads(raw)
            except json.JSONDecodeError:
                continue

            if not job_id and event.get("id"):
                job_id = event["id"]

            choices = event.get("choices", [])
            if not choices:
                continue

            content = choices[0].get("delta", {}).get("content", "")
            group_name = event.get("group_name", "")
            stage = event.get("stage", "")

            # Determine block type from group_name or infer from content
            if isinstance(content, str):
                text_parts.append(content)
            elif isinstance(content, dict):
                block_type = "UNKNOWN"
                if "url" in content and "name" in content:
                    ext = content.get("name", "").rsplit(".", 1)[-1].lower()
                    block_type = "TABLE" if ext == "csv" else "IMAGE"
                blocks.append({
                    "type": block_type,
                    "group_name": group_name,
                    "stage": stage,
                    "content": content,
                })

    return {
        "job_id": job_id,
        "text": "".join(text_parts),
        "blocks": blocks,
    }


# ---------------------------------------------------------------------------
# High-Level Convenience: Full Analysis Workflow
# ---------------------------------------------------------------------------

def analyze(
    question: str,
    dataset_id: str,
    session_id: str,
    datasource_ids: Optional[list] = None,
    stream: bool = False,
    output_language: str = "AUTO",
) -> dict | str:
    """Run a single analysis question. Thin wrapper around create_job."""
    return create_job(
        session_id=session_id,
        question=question,
        dataset_id=dataset_id,
        datasource_ids=datasource_ids,
        stream=stream,
        output_language=output_language,
    )


# ---------------------------------------------------------------------------
# Cleanup Helpers
# ---------------------------------------------------------------------------

def cleanup_session(session_id: str) -> None:
    """Delete a session, ignoring errors if already deleted."""
    try:
        delete_session(session_id)
        print(f"Session {session_id} deleted.", file=sys.stderr)
    except Exception as e:
        print(f"Warning: could not delete session {session_id}: {e}", file=sys.stderr)


def cleanup_dataset(dataset_id: str) -> None:
    """Delete a dataset, ignoring errors if already deleted."""
    try:
        delete_dataset(dataset_id)
        print(f"Dataset {dataset_id} deleted.", file=sys.stderr)
    except Exception as e:
        print(f"Warning: could not delete dataset {dataset_id}: {e}", file=sys.stderr)


def cleanup(session_id: Optional[str] = None, dataset_id: Optional[str] = None) -> None:
    """Clean up session and/or dataset after analysis is complete."""
    if session_id:
        cleanup_session(session_id)
    if dataset_id:
        cleanup_dataset(dataset_id)


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def _cli():
    """Minimal CLI for testing individual operations."""
    import argparse

    parser = argparse.ArgumentParser(description="Powerdrill API Client")
    sub = parser.add_subparsers(dest="command", required=True)

    # list-datasets
    p = sub.add_parser("list-datasets")
    p.add_argument("--search", default=None)
    p.add_argument("--page-size", type=int, default=10)

    # create-dataset
    p = sub.add_parser("create-dataset")
    p.add_argument("name")
    p.add_argument("--description", default="")

    # get-dataset-overview
    p = sub.add_parser("get-dataset-overview")
    p.add_argument("dataset_id")

    # delete-dataset
    p = sub.add_parser("delete-dataset")
    p.add_argument("dataset_id")

    # list-data-sources
    p = sub.add_parser("list-data-sources")
    p.add_argument("dataset_id")

    # upload-file
    p = sub.add_parser("upload-file")
    p.add_argument("dataset_id")
    p.add_argument("file_path")

    # wait-sync
    p = sub.add_parser("wait-sync")
    p.add_argument("dataset_id")

    # create-session
    p = sub.add_parser("create-session")
    p.add_argument("name")
    p.add_argument("--output-language", default="AUTO")

    # list-sessions
    p = sub.add_parser("list-sessions")
    p.add_argument("--search", default=None)

    # delete-session
    p = sub.add_parser("delete-session")
    p.add_argument("session_id")

    # create-job
    p = sub.add_parser("create-job")
    p.add_argument("session_id")
    p.add_argument("question")
    p.add_argument("--dataset-id", default=None)
    p.add_argument("--stream", action="store_true")

    # cleanup
    p = sub.add_parser("cleanup")
    p.add_argument("--session-id", default=None)
    p.add_argument("--dataset-id", default=None)

    args = parser.parse_args()

    result = None
    if args.command == "list-datasets":
        result = list_datasets(search=args.search, page_size=args.page_size)
    elif args.command == "create-dataset":
        result = create_dataset(args.name, args.description)
    elif args.command == "get-dataset-overview":
        result = get_dataset_overview(args.dataset_id)
    elif args.command == "delete-dataset":
        result = delete_dataset(args.dataset_id)
    elif args.command == "list-data-sources":
        result = list_data_sources(args.dataset_id)
    elif args.command == "upload-file":
        result = upload_and_create_data_source(args.dataset_id, args.file_path)
    elif args.command == "wait-sync":
        result = wait_for_dataset_sync(args.dataset_id)
    elif args.command == "create-session":
        result = create_session(args.name, output_language=args.output_language)
    elif args.command == "list-sessions":
        result = list_sessions(search=args.search)
    elif args.command == "delete-session":
        result = delete_session(args.session_id)
    elif args.command == "create-job":
        result = create_job(args.session_id, args.question, dataset_id=args.dataset_id, stream=args.stream)
    elif args.command == "cleanup":
        cleanup(session_id=args.session_id, dataset_id=args.dataset_id)
        return

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    _cli()
```

