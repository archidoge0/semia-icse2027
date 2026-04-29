---
name: zededa
description: Complete ZEDEDA edge management API client — 473 endpoints across 11 service domains for edge node, application, cluster, storage, network, Kubernetes, diagnostics, and user management.
author: Kristopher Clark
version: 1.0.0
homepage: https://github.com/krisclarkdev/zededa
license: MIT
files: ["scripts/*"]
metadata:
  clawdbot:
    requires:
      env:
        - ZEDEDA_API_TOKEN
    optional_env:
      - ZEDEDA_BASE_URL
      - ZEDEDA_LOG_LEVEL
---

# ZEDEDA Skill

Complete API client for the ZEDEDA edge computing management platform. Implements **473 endpoints** across 11 service domains with Bearer token authentication, custom error types, structured logging, and retry logic.

**Author:** Kristopher Clark  
**License:** MIT  
**Version:** 1.0.0

## Setup

```bash
export ZEDEDA_API_TOKEN="your_api_token_here"

# Optional overrides:
export ZEDEDA_BASE_URL="https://zedcontrol.zededa.net/api"   # default
export ZEDEDA_LOG_LEVEL="INFO"                                # DEBUG | INFO | WARNING | ERROR
```

The primary tool is `scripts/zededa.py`. Run any command via:

```bash
python3 -m scripts.zededa <service> <command> [--id ID] [--name NAME] [--body '{}'] [--body-file path.json]
```

## Services & Commands

### Node Service (`node`) — 91 endpoints

Manage edge nodes, hardware models, projects, brands, and PCR templates.

```bash
python3 -m scripts.zededa node list-devices
python3 -m scripts.zededa node get-device --id <device_id>
python3 -m scripts.zededa node get-device-by-serial --serial <serial>
python3 -m scripts.zededa node device-status --id <device_id>
python3 -m scripts.zededa node reboot-device --id <device_id>
python3 -m scripts.zededa node list-models
python3 -m scripts.zededa node list-projects
```

### App Service (`app`) — 123 endpoints

Manage application bundles, instances (v1+v2), images, artifacts, datastores, volumes, and patch envelopes.

```bash
python3 -m scripts.zededa app list-bundles
python3 -m scripts.zededa app list-instances
python3 -m scripts.zededa app activate-instance --id <inst_id>
python3 -m scripts.zededa app instance-logs --id <inst_id>
python3 -m scripts.zededa app list-images
python3 -m scripts.zededa app list-datastores
python3 -m scripts.zededa app list-volumes
```

### User Service (`user`) — 67 endpoints

IAM: users, roles, realms, enterprises, sessions, login, credentials, reports.

```bash
python3 -m scripts.zededa user whoami
python3 -m scripts.zededa user list-users
python3 -m scripts.zededa user list-roles
python3 -m scripts.zededa user enterprise-self
python3 -m scripts.zededa user list-sessions
```

### Storage Service (`storage`) — 33 endpoints

Patch envelopes, attestation policies, and deployment policies.

```bash
python3 -m scripts.zededa storage list-patches
python3 -m scripts.zededa storage list-attestation
python3 -m scripts.zededa storage list-deployment-policies
```

### Orchestration Service (`orchestration`) — 37 endpoints

Cluster instances, data streams, plugins, Azure deployments, API usage.

```bash
python3 -m scripts.zededa orchestration list-clusters
python3 -m scripts.zededa orchestration list-plugins
python3 -m scripts.zededa orchestration api-usage
```

### Kubernetes Service (`k8s`) — 36 endpoints

Deployments, GitOps, Helm charts/repos, secrets, ZKS clusters.

```bash
python3 -m scripts.zededa k8s list-deployments
python3 -m scripts.zededa k8s list-helm-charts
python3 -m scripts.zededa k8s list-zks
```

### Diagnostics Service (`diag`) — 21 endpoints

Device twin config, events, metrics, cloud health.

```bash
python3 -m scripts.zededa diag device-config --id <device_id>
python3 -m scripts.zededa diag events
python3 -m scripts.zededa diag health
```

### App Profile Service (`app-profile`) — 19 endpoints

Application policies and their status.

```bash
python3 -m scripts.zededa app-profile list-policies
```

### Network Service (`network`) — 16 endpoints

Network configurations and status.

```bash
python3 -m scripts.zededa network list-networks
```

### Job Service (`job`) — 17 endpoints

Bulk operations for devices, applications, and hardware models.

```bash
python3 -m scripts.zededa job list-jobs
python3 -m scripts.zededa job create-job --body '{"name":"upgrade-all","type":"BASEOS_UPGRADE"}'
```

### Edge Node Cluster Service (`cluster`) — 13 endpoints

Edge node cluster configuration and status.

```bash
python3 -m scripts.zededa cluster list-clusters
```

## Programmatic Usage

All 473 endpoints are accessible via the Python service classes:

```python
from scripts.client import ZededaClient
from scripts.node_service import NodeService
from scripts.app_service import AppService
from scripts.errors import ZededaAuthError

client = ZededaClient(token="your_token")
nodes = NodeService(client)

# List all devices
devices = nodes.query_edge_nodes()

# Get by serial
device = nodes.get_edge_node_by_serial("1234567890")

# Error handling
try:
    nodes.delete_edge_node("nonexistent")
except ZededaAuthError as e:
    print(f"Auth failed: {e}")
```

## Security & Privacy

### External Endpoints

| URL | Data Sent | Purpose |
|:----|:----------|:--------|
| `https://zedcontrol.zededa.net/api` (configurable) | API Token, request payloads | ZEDEDA API operations |

### Data Handling

Only data provided as arguments and the `ZEDEDA_API_TOKEN` env var are sent to the ZEDEDA API. The token is sanitised in all log output. No local files are read or written unless `--body-file` is used.

### Model Invocation Note

This skill is designed to be autonomously invoked by the OpenClaw agent. You can opt-out by disabling this skill.

### Trust Statement

By using this skill, data sent is limited to the arguments provided and sent directly to ZEDEDA. Only install this skill if you trust ZEDEDA with the information you provide.

## Author Verification

This skill is authored by Kristopher Clark. Identity verified via [Keybase](https://keybase.io/krisclarkdev).

<details>
<summary>Signed Proof (Keybase Saltpack)</summary>

```
BEGIN KEYBASE SALTPACK SIGNED MESSAGE. kXR7VktZdyH7rvq v5weRa0zkEnlTg9 7yljWmR5TurQlor ZjIVwF7oYGpzraX 38PX2G5XcuQ22d6 ja45ksU1WM3A9Bv UKMgb92s3JRaWg5 d6TsXlHuiZ5ALHT w0K8psUX0w9L63Z zQJMoNyTNwZDvXh Kz0a39QK3NslDMf Tr0kSja6eH0ydSq OHsUMC1ikOHG7Jo RaeFSBz5AnKZPaP DhT0VR85z64bQsk qA4R3n2sQwUmIxZ 4tHmaSRJ1KjBFAi KIeOkpHLzCtG8au 7esD10Mlhxt0xH9 xSq6jXUCDjtwYLi 8QfFjYvRv0DLNpm vgjAuWlnPRedo9i yVWeeQRl0bZfDYO 2g1liT1mUlWymvK YjV4fmOPjnFzt0Y Hj6ldtNcr3Ls1PV xop8sB9nO3Qnb53 pnGCWx1wghTuDAg QMx4. END KEYBASE SALTPACK SIGNED MESSAGE.
```

Verify with `keybase verify` or at [keybase.io/verify](https://keybase.io/verify).

</details>

## [Additional Markdown]

### README.md

<p align="center">
  <h1 align="center">⚡ ZEDEDA</h1>
  <p align="center">
    <strong>Complete API client for the ZEDEDA edge computing management platform</strong>
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/version-1.0.0-blue?style=flat-square" alt="Version">
    <img src="https://img.shields.io/badge/endpoints-473-blue?style=flat-square" alt="Endpoints">
    <img src="https://img.shields.io/badge/services-11-green?style=flat-square" alt="Services">
    <img src="https://img.shields.io/badge/tests-638-brightgreen?style=flat-square" alt="Tests">
    <img src="https://img.shields.io/badge/python-3.10%2B-yellow?style=flat-square" alt="Python">
    <img src="https://img.shields.io/badge/dependencies-zero-orange?style=flat-square" alt="Zero Dependencies">
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT License">
  </p>
</p>

---

An [OpenClaw](https://github.com/openclaw) skill that provides **473 methods** across **11 service domains** for the ZEDEDA REST API. Built entirely on Python's standard library — no third-party dependencies required.

**Author:** Kristopher Clark ([@krisclarkdev](https://github.com/krisclarkdev))  
**License:** MIT

## Table of Contents

- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [Services](#services)
- [CLI Reference](#cli-reference)
- [Programmatic Usage](#programmatic-usage)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Security & Privacy](#security--privacy)
- [License](#license)

## Quick Start

### 1. Set your API token

```bash
export ZEDEDA_API_TOKEN="your_api_token_here"
```

### 2. Run a command

```bash
# List all edge nodes
python3 -m scripts.zededa node list-devices

# Get your identity
python3 -m scripts.zededa user whoami

# Check cloud health
python3 -m scripts.zededa diag health
```

### 3. Run the tests

```bash
ZEDEDA_API_TOKEN=test python3 -m unittest discover -s tests
```

## Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                     CLI Entrypoint                           │
│                     (zededa.py)                              │
│                  argparse routing                            │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │   Node   │  │   App    │  │   User   │  │ Storage  │      │
│  │ Service  │  │ Service  │  │ Service  │  │ Service  │      │
│  │  (91)    │  │  (123)   │  │  (67)    │  │  (33)    │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │  Orch.   │  │   K8s    │  │   Diag   │  │App Prof. │      │
│  │ Service  │  │ Service  │  │ Service  │  │ Service  │      │
│  │  (37)    │  │  (36)    │  │  (21)    │  │  (19)    │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                    │
│  │ Network  │  │   Job    │  │ Cluster  │                    │
│  │ Service  │  │ Service  │  │ Service  │                    │
│  │  (16)    │  │  (17)    │  │  (13)    │                    │
│  └──────────┘  └──────────┘  └──────────┘                    │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│              Shared HTTP Client (client.py)                  │
│    Bearer auth · retry · logging · token redaction           │
├──────────────────────────────────────────────────────────────┤
│              Error Hierarchy (errors.py)                     │
│    6 HTTP errors + 11 per-service error classes              │
└──────────────────────────────────────────────────────────────┘
```

## Services

| Service | Methods | CLI Name | Covers |
|---------|---------|----------|--------|
| **Node** | 91 | `node` | Edge nodes, brands, hardware models, projects (v1+v2), PCR templates |
| **App** | 123 | `app` | Bundles, instances (v1+v2), images, artifacts, datastores, volumes, patch envelopes |
| **User / IAM** | 67 | `user` | Users, roles, realms, enterprises, sessions, auth profiles, credentials, reports |
| **Orchestration** | 37 | `orchestration` | Cluster instances, data streams, plugins, Azure deployments, API usage |
| **Kubernetes** | 36 | `k8s` | K8s deployments, GitOps repos, Helm charts/repos, secrets, ZKS clusters |
| **Storage** | 33 | `storage` | Patch envelopes, attestation policies, deployment policies |
| **Diagnostics** | 21 | `diag` | Device twin config, events timeline, resource metrics, cloud health |
| **App Profile** | 19 | `app-profile` | Application policies CRUD, status, events, metrics |
| **Job** | 17 | `job` | Bulk operations — app import/create/refresh, OS upgrades, tag updates |
| **Network** | 16 | `network` | Network configs, status, events, metrics, tags |
| **Node Cluster** | 13 | `cluster` | Edge node cluster CRUD, status, events, tags |

## CLI Reference

### General Syntax

```bash
python3 -m scripts.zededa <service> <command> [--id ID] [--name NAME] [--body '{}'] [--body-file path.json]
```

### Common Operations

```bash
# ── Edge Nodes ──────────────────────────────────────────────
python3 -m scripts.zededa node list-devices
python3 -m scripts.zededa node get-device --id <device_id>
python3 -m scripts.zededa node get-device-by-name --name <name>
python3 -m scripts.zededa node get-device-by-serial --serial <serial>
python3 -m scripts.zededa node device-status --id <device_id>
python3 -m scripts.zededa node reboot-device --id <device_id>
python3 -m scripts.zededa node create-device --body '{"name":"new-node"}'

# ── Applications ────────────────────────────────────────────
python3 -m scripts.zededa app list-bundles
python3 -m scripts.zededa app list-instances
python3 -m scripts.zededa app activate-instance --id <instance_id>
python3 -m scripts.zededa app deactivate-instance --id <instance_id>
python3 -m scripts.zededa app restart-instance --id <instance_id>
python3 -m scripts.zededa app instance-logs --id <instance_id>

# ── Users & IAM ─────────────────────────────────────────────
python3 -m scripts.zededa user whoami
python3 -m scripts.zededa user list-users
python3 -m scripts.zededa user list-roles
python3 -m scripts.zededa user enterprise-self

# ── Infrastructure ──────────────────────────────────────────
python3 -m scripts.zededa k8s list-deployments
python3 -m scripts.zededa orchestration list-clusters
python3 -m scripts.zededa network list-networks
python3 -m scripts.zededa storage list-patches
python3 -m scripts.zededa cluster list-clusters

# ── Diagnostics ─────────────────────────────────────────────
python3 -m scripts.zededa diag health
python3 -m scripts.zededa diag events
python3 -m scripts.zededa diag device-config --id <device_id>

# ── Jobs / Bulk ─────────────────────────────────────────────
python3 -m scripts.zededa job list-jobs
python3 -m scripts.zededa job create-job --body-file upgrade_spec.json
```

### Using JSON Body

Pass a request body inline or from a file:

```bash
# Inline JSON
python3 -m scripts.zededa node create-device --body '{"name":"edge-01","title":"Edge Node 01"}'

# From file
python3 -m scripts.zededa app create-bundle --body-file ./my-app-bundle.json
```

## Programmatic Usage

All 473 endpoints are accessible directly via the Python service classes:

```python
from scripts.client import ZededaClient
from scripts.node_service import NodeService
from scripts.app_service import AppService
from scripts.user_service import UserService
from scripts.errors import ZededaAuthError, ZededaNotFoundError

# Initialize client (reads ZEDEDA_API_TOKEN from env)
client = ZededaClient()

# ── Node operations ─────────────────────────────────────────
nodes = NodeService(client)
all_devices = nodes.query_edge_nodes(next_pageSize=50)
device = nodes.get_edge_node_by_serial("SN-12345")
nodes.reboot_edge_node(device["id"])

# ── App lifecycle ───────────────────────────────────────────
apps = AppService(client)
instances = apps.query_edge_application_instances()
apps.activate_edge_application_instance("instance-uuid")
logs = apps.get_edge_application_instance_logs("instance-uuid")

# ── User management ─────────────────────────────────────────
users = UserService(client)
me = users.get_user_self()
print(f"Logged in as: {me.get('name')}")

# ── Error handling ──────────────────────────────────────────
try:
    nodes.get_edge_node("nonexistent-id")
except ZededaNotFoundError as e:
    print(f"Device not found: {e}")
    print(f"Details: {e.to_dict()}")
except ZededaAuthError as e:
    print(f"Authentication failed: {e}")
```

### Custom Base URL

```python
client = ZededaClient(
    token="my-token",
    base_url="https://my-zedcontrol.example.com/api"
)
```

## Testing

### Run All Tests

```bash
ZEDEDA_API_TOKEN=test python3 -m unittest discover -s tests -v
```

### Test Suite Breakdown

| File | Tests | Covers |
|------|-------|--------|
| `test_errors.py` | 20 | Error hierarchy, field storage, `to_dict()`, HTTP status mapping |
| `test_client.py` | 18 | Init/auth validation, URL building, token sanitisation, retry logic, convenience wrappers |
| `test_services.py` | 105 | All 11 services — correct HTTP method, URL path, method count assertions |
| `test_cli.py` | 11 | JSON body loading, output formatting, help flags, command dispatch |
| **+ exhaustive per-method tests** | | **484** |
| **Grand Total** | | **638** |

All tests use `unittest.mock` to avoid real HTTP calls — no network or credentials needed.

## Project Structure

```
zededa/
├── SKILL.md                         # OpenClaw skill manifest & documentation
├── README.md                        # This file
├── LICENSE                          # MIT License
├── .gitignore
├── scripts/
│   ├── __init__.py                  # Package init
│   ├── client.py                    # Shared HTTP client (auth, retry, logging)
│   ├── errors.py                    # Custom error hierarchy (17 classes)
│   ├── zededa.py                    # CLI entrypoint (argparse)
│   ├── node_service.py              # Edge Node Service (91 methods)
│   ├── app_service.py               # Edge Application Service (123 methods)
│   ├── user_service.py              # User / IAM Service (67 methods)
│   ├── orchestration_service.py     # Orchestration Service (37 methods)
│   ├── kubernetes_service.py        # Kubernetes Service (36 methods)
│   ├── storage_service.py           # Storage Service (33 methods)
│   ├── diag_service.py              # Diagnostics Service (21 methods)
│   ├── app_profile_service.py       # App Profile Service (19 methods)
│   ├── job_service.py               # Job / Bulk Operations Service (17 methods)
│   ├── network_service.py           # Network Service (16 methods)
│   └── node_cluster_service.py      # Node Cluster Service (13 methods)
├── specs/                           # Downloaded ZEDEDA Swagger/OpenAPI specs
│   ├── zedge_node_service.swagger.json
│   ├── zedge_app_service.swagger.json
│   ├── zedge_user_service.swagger.json
│   └── ... (11 spec files)
└── tests/
    ├── __init__.py
    ├── test_errors.py               # Error hierarchy tests
    ├── test_client.py               # HTTP client tests
    ├── test_services.py             # All 11 service module tests
    └── test_cli.py                  # CLI entrypoint tests
```

## Configuration

| Environment Variable | Required | Default | Description |
|---------------------|----------|---------|-------------|
| `ZEDEDA_API_TOKEN` | **Yes** | — | Bearer token for API authentication |
| `ZEDEDA_BASE_URL` | No | `https://zedcontrol.zededa.net/api` | API base URL |
| `ZEDEDA_LOG_LEVEL` | No | `INFO` | Log verbosity: `DEBUG`, `INFO`, `WARNING`, `ERROR` |

### Getting an API Token

1. Log in to your ZEDEDA console at [zedcontrol.zededa.net](https://zedcontrol.zededa.net)
2. Navigate to **Administration → API Tokens**
3. Generate a new token with the appropriate scope
4. Export it: `export ZEDEDA_API_TOKEN="your-token"`

## Error Handling

The skill provides a structured error hierarchy for precise exception handling:

```
ZededaError (base)
├── ZededaAuthError          # 401 / 403
├── ZededaValidationError    # 400
├── ZededaNotFoundError      # 404
├── ZededaConflictError      # 409
├── ZededaRateLimitError     # 429
├── ZededaServerError        # 5xx
├── NodeServiceError
├── AppServiceError
├── UserServiceError
├── StorageServiceError
├── OrchestrationServiceError
├── KubernetesServiceError
├── DiagServiceError
├── AppProfileServiceError
├── NetworkServiceError
├── JobServiceError
└── NodeClusterServiceError
```

Every error includes:
- `message` — human-readable description
- `endpoint` — API path that failed
- `method` — HTTP method used
- `status_code` — HTTP status code
- `response_body` — raw API response
- `timestamp` — ISO 8601 timestamp
- `to_dict()` — serializable summary

## Key Features

- **Zero dependencies** — stdlib only (`urllib`, `json`, `argparse`)
- **Bearer token authentication** with automatic header injection
- **Retry logic** — automatic retries on 429 / 5xx with exponential backoff
- **Token redaction** — sensitive data is sanitised in all log output
- **Structured logging** — configurable with `ZEDEDA_LOG_LEVEL`
- **Full v1 + v2 API coverage** — includes beta and v2 app instance endpoints
- **154 unit tests** — complete test suite with zero network dependencies

## Security & Privacy

| URL | Data Sent | Purpose |
|-----|-----------|---------|
| `https://zedcontrol.zededa.net/api` (configurable) | API token + request payloads | ZEDEDA API operations |

- Only data provided as arguments and the `ZEDEDA_API_TOKEN` env var are transmitted
- The bearer token is redacted in all log output
- No local files are read unless `--body-file` is explicitly used
- No telemetry, analytics, or data collection of any kind

## Author Verification

This skill is authored by Kristopher Clark. Identity verified via [Keybase](https://keybase.io/krisclarkdev).

<details>
<summary>Signed Proof (Keybase Saltpack)</summary>

```
BEGIN KEYBASE SALTPACK SIGNED MESSAGE. kXR7VktZdyH7rvq v5weRa0zkEnlTg9 7yljWmR5TurQlor ZjIVwF7oYGpzraX 38PX2G5XcuQ22d6 ja45ksU1WM3A9Bv UKMgb92s3JRaWg5 d6TsXlHuiZ5ALHT w0K8psUX0w9L63Z zQJMoNyTNwZDvXh Kz0a39QK3NslDMf Tr0kSja6eH0ydSq OHsUMC1ikOHG7Jo RaeFSBz5AnKZPaP DhT0VR85z64bQsk qA4R3n2sQwUmIxZ 4tHmaSRJ1KjBFAi KIeOkpHLzCtG8au 7esD10Mlhxt0xH9 xSq6jXUCDjtwYLi 8QfFjYvRv0DLNpm vgjAuWlnPRedo9i yVWeeQRl0bZfDYO 2g1liT1mUlWymvK YjV4fmOPjnFzt0Y Hj6ldtNcr3Ls1PV xop8sB9nO3Qnb53 pnGCWx1wghTuDAg QMx4. END KEYBASE SALTPACK SIGNED MESSAGE.
```

Verify with `keybase verify` or at [keybase.io/verify](https://keybase.io/verify).

</details>

## License

MIT License — Copyright (c) 2026 Kristopher Clark

See [LICENSE](LICENSE) for full text.


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 Kristopher Clark

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "krisclarkdev",
  "slug": "zededa",
  "displayName": "ZEDEDA",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1771781421634,
    "commit": "https://github.com/openclaw/skills/commit/14312ce54be9aa8f401b0bdbaf4bcb6d2c2e9f17"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771697840385,
      "commit": "https://github.com/openclaw/skills/commit/0c5d39511cf8cb336b745f55e0887eb7e1b47706"
    }
  ]
}
```

### scripts/__init__.py

```python
# ZEDEDA OpenClaw Skill - API Client Package
```

### scripts/app_profile_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA App Profile Service — 21 endpoints

Covers application policy CRUD (by id/name), status queries,
events, and resource metrics.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import AppProfileServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class AppProfileService:
    """App Profile / Policy Service."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # APPLICATION POLICY CONFIGURATION
    # ======================================================================

    def query_app_policies(self, **kw: Any) -> Any:
        """GET /v1/apps/policies"""
        return self.c.get("/v1/apps/policies", query=_qp(kw))

    def create_app_policy(self, body: dict) -> Any:
        """POST /v1/apps/policies"""
        return self.c.post("/v1/apps/policies", body=body)

    def get_app_policy(self, id: str) -> Any:
        """GET /v1/apps/policies/id/{id}"""
        return self.c.get(f"/v1/apps/policies/id/{id}")

    def update_app_policy(self, id: str, body: dict) -> Any:
        """PUT /v1/apps/policies/id/{id}"""
        return self.c.put(f"/v1/apps/policies/id/{id}", body=body)

    def delete_app_policy(self, id: str) -> Any:
        """DELETE /v1/apps/policies/id/{id}"""
        return self.c.delete(f"/v1/apps/policies/id/{id}")

    def get_app_policy_by_name(self, name: str) -> Any:
        """GET /v1/apps/policies/name/{name}"""
        return self.c.get(f"/v1/apps/policies/name/{name}")

    # ======================================================================
    # APPLICATION POLICY STATUS
    # ======================================================================

    def query_app_policy_status(self, **kw: Any) -> Any:
        """GET /v1/apps/policies/status"""
        return self.c.get("/v1/apps/policies/status", query=_qp(kw))

    def query_app_policy_status_config(self, **kw: Any) -> Any:
        """GET /v1/apps/policies/status-config"""
        return self.c.get("/v1/apps/policies/status-config", query=_qp(kw))

    def get_app_policy_status(self, id: str) -> Any:
        """GET /v1/apps/policies/id/{id}/status"""
        return self.c.get(f"/v1/apps/policies/id/{id}/status")

    def get_app_policy_status_by_name(self, name: str) -> Any:
        """GET /v1/apps/policies/name/{name}/status"""
        return self.c.get(f"/v1/apps/policies/name/{name}/status")

    # ======================================================================
    # APPLICATION POLICY EVENTS
    # ======================================================================

    def get_app_policy_events(self, objid: str, **kw: Any) -> Any:
        """GET /v1/apps/policies/id/{objid}/events"""
        return self.c.get(f"/v1/apps/policies/id/{objid}/events", query=_qp(kw))

    def get_app_policy_events_by_name(self, objname: str, **kw: Any) -> Any:
        """GET /v1/apps/policies/name/{objname}/events"""
        return self.c.get(f"/v1/apps/policies/name/{objname}/events", query=_qp(kw))

    # ======================================================================
    # APPLICATION POLICY RESOURCE METRICS
    # ======================================================================

    def get_app_policy_resource_metrics_by_id(self, objid: str, mType: str,
                                               **kw: Any) -> Any:
        """GET /v1/apps/policies/id/{objid}/timeSeries/{mType}"""
        return self.c.get(f"/v1/apps/policies/id/{objid}/timeSeries/{mType}", query=_qp(kw))

    def get_app_policy_resource_metrics_by_name(self, objname: str, mType: str,
                                                 **kw: Any) -> Any:
        """GET /v1/apps/policies/name/{objname}/timeSeries/{mType}"""
        return self.c.get(f"/v1/apps/policies/name/{objname}/timeSeries/{mType}", query=_qp(kw))

    # ======================================================================
    # APPLICATION POLICY GLOBAL
    # ======================================================================

    def query_global_app_policies(self, **kw: Any) -> Any:
        """GET /v1/apps/policies/global"""
        return self.c.get("/v1/apps/policies/global", query=_qp(kw))

    def get_global_app_policy(self, id: str) -> Any:
        """GET /v1/apps/policies/global/id/{id}"""
        return self.c.get(f"/v1/apps/policies/global/id/{id}")

    def get_global_app_policy_by_name(self, name: str) -> Any:
        """GET /v1/apps/policies/global/name/{name}"""
        return self.c.get(f"/v1/apps/policies/global/name/{name}")

    # ======================================================================
    # APP POLICY IMPORT
    # ======================================================================

    def import_app_policy(self, id: str) -> Any:
        """PUT /v1/apps/policies/id/{id}/import"""
        return self.c.put(f"/v1/apps/policies/id/{id}/import")

    def get_app_policy_tags(self) -> Any:
        """GET /v1/apps/policies/tags"""
        return self.c.get("/v1/apps/policies/tags")
```

### scripts/app_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Edge Application Service — 80 endpoints

Covers edge application bundles, app instances (CRUD, lifecycle),
image management (upload, chunked, baseos), artifacts, datastores,
and volume instances.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import AppServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class AppService:
    """Edge Application Service — bundles, instances, images, artifacts,
    datastores, and volume instances."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # EDGE APPLICATION BUNDLES
    # ======================================================================

    # GET /v1/apps
    def query_edge_application_bundles(self, **kw: Any) -> Any:
        """Query edge application bundles."""
        return self.c.get("/v1/apps", query=_qp(kw))

    # POST /v1/apps
    def create_edge_application_bundle(self, body: dict) -> Any:
        """Create an edge application bundle."""
        return self.c.post("/v1/apps", body=body)

    # GET /v1/apps/id/{id}
    def get_edge_application_bundle(self, id: str) -> Any:
        """Get application bundle by ID."""
        return self.c.get(f"/v1/apps/id/{id}")

    # PUT /v1/apps/id/{id}
    def update_edge_application_bundle(self, id: str, body: dict) -> Any:
        """Update an application bundle."""
        return self.c.put(f"/v1/apps/id/{id}", body=body)

    # DELETE /v1/apps/id/{id}
    def delete_edge_application_bundle(self, id: str) -> Any:
        """Delete an application bundle."""
        return self.c.delete(f"/v1/apps/id/{id}")

    # GET /v1/apps/name/{name}
    def get_edge_application_bundle_by_name(self, name: str) -> Any:
        """Get application bundle by name."""
        return self.c.get(f"/v1/apps/name/{name}")

    # GET /v1/apps/global
    def query_global_edge_application_bundles(self, **kw: Any) -> Any:
        """Query global edge application bundles."""
        return self.c.get("/v1/apps/global", query=_qp(kw))

    # GET /v1/apps/global/id/{id}
    def get_global_edge_application_bundle(self, id: str) -> Any:
        """Get a global edge application bundle by ID."""
        return self.c.get(f"/v1/apps/global/id/{id}")

    # GET /v1/apps/global/name/{name}
    def get_global_edge_application_bundle_by_name(self, name: str) -> Any:
        """Get global application bundle by name."""
        return self.c.get(f"/v1/apps/global/name/{name}")

    # ======================================================================
    # EDGE APPLICATION INSTANCES
    # ======================================================================

    # GET /v1/apps/instances
    def query_edge_application_instances(self, **kw: Any) -> Any:
        """Query edge application instances."""
        return self.c.get("/v1/apps/instances", query=_qp(kw))

    # POST /v1/apps/instances
    def create_edge_application_instance(self, body: dict) -> Any:
        """Create an edge application instance."""
        return self.c.post("/v1/apps/instances", body=body)

    # GET /v1/apps/instances/id/{id}
    def get_edge_application_instance(self, id: str) -> Any:
        """Get application instance by ID."""
        return self.c.get(f"/v1/apps/instances/id/{id}")

    # PUT /v1/apps/instances/id/{id}
    def update_edge_application_instance(self, id: str, body: dict) -> Any:
        """Update an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}", body=body)

    # DELETE /v1/apps/instances/id/{id}
    def delete_edge_application_instance(self, id: str) -> Any:
        """Delete an application instance."""
        return self.c.delete(f"/v1/apps/instances/id/{id}")

    # PUT /v1/apps/instances/id/{id}/activate
    def activate_edge_application_instance(self, id: str) -> Any:
        """Activate an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/activate")

    # PUT /v1/apps/instances/id/{id}/deactivate
    def deactivate_edge_application_instance(self, id: str) -> Any:
        """Deactivate an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/deactivate")

    # PUT /v1/apps/instances/id/{id}/edgeview
    def start_edge_application_instance_debug(self, id: str, body: dict) -> Any:
        """Start edge-view debug for an app instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/edgeview", body=body)

    # PUT /v1/apps/instances/id/{id}/edgeview/stop
    def stop_edge_application_instance_debug(self, id: str) -> Any:
        """Stop edge-view debug for an app instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/edgeview/stop")

    # PUT /v1/apps/instances/id/{id}/publish
    def publish_edge_application_instance(self, id: str, body: dict) -> Any:
        """Publish an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/publish", body=body)

    # PUT /v1/apps/instances/id/{id}/refresh
    def refresh_edge_application_instance(self, id: str) -> Any:
        """Refresh an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/refresh")

    # PUT /v1/apps/instances/id/{id}/refresh/purge
    def refresh_purge_edge_application_instance(self, id: str) -> Any:
        """Refresh and purge an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/refresh/purge")

    # PUT /v1/apps/instances/id/{id}/restart
    def restart_edge_application_instance(self, id: str) -> Any:
        """Restart an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/restart")

    # PUT /v1/apps/instances/id/{id}/unpublish
    def unpublish_edge_application_instance(self, id: str) -> Any:
        """Unpublish an application instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/unpublish")

    # GET /v1/apps/instances/name/{name}
    def get_edge_application_instance_by_name(self, name: str) -> Any:
        """Get application instance by name."""
        return self.c.get(f"/v1/apps/instances/name/{name}")

    # -- App instance status ------------------------------------------------

    # GET /v1/apps/instances/status
    def query_edge_application_instance_status(self, **kw: Any) -> Any:
        """Query application instance status list."""
        return self.c.get("/v1/apps/instances/status", query=_qp(kw))

    # GET /v1/apps/instances/status-config
    def query_edge_application_instance_status_config(self, **kw: Any) -> Any:
        """Query application instance status with config."""
        return self.c.get("/v1/apps/instances/status-config", query=_qp(kw))

    # GET /v1/apps/instances/id/{id}/status
    def get_edge_application_instance_status(self, id: str) -> Any:
        """Get application instance status by ID."""
        return self.c.get(f"/v1/apps/instances/id/{id}/status")

    # GET /v1/apps/instances/name/{name}/status
    def get_edge_application_instance_status_by_name(self, name: str) -> Any:
        """Get application instance status by name."""
        return self.c.get(f"/v1/apps/instances/name/{name}/status")

    # -- App instance events & metrics --------------------------------------

    # GET /v1/apps/instances/id/{objid}/events
    def get_edge_application_instance_events(self, objid: str, **kw: Any) -> Any:
        """Get events for an app instance by ID."""
        return self.c.get(f"/v1/apps/instances/id/{objid}/events", query=_qp(kw))

    # GET /v1/apps/instances/name/{objname}/events
    def get_edge_application_instance_events_by_name(self, objname: str, **kw: Any) -> Any:
        """Get events for an app instance by name."""
        return self.c.get(f"/v1/apps/instances/name/{objname}/events", query=_qp(kw))

    # GET /v1/apps/instances/id/{objid}/timeSeries/{mType}
    def get_edge_application_instance_resource_metrics_by_id(self, objid: str, mType: str, **kw: Any) -> Any:
        """Get resource metrics for an app instance by ID."""
        return self.c.get(f"/v1/apps/instances/id/{objid}/timeSeries/{mType}", query=_qp(kw))

    # GET /v1/apps/instances/name/{objname}/timeSeries/{mType}
    def get_edge_application_instance_resource_metrics_by_name(self, objname: str, mType: str, **kw: Any) -> Any:
        """Get resource metrics for an app instance by name."""
        return self.c.get(f"/v1/apps/instances/name/{objname}/timeSeries/{mType}", query=_qp(kw))

    # -- App instance logs --------------------------------------------------

    # GET /v1/apps/instances/id/{id}/logs
    def get_edge_application_instance_logs(self, id: str, **kw: Any) -> Any:
        """Get logs for an application instance by ID."""
        return self.c.get(f"/v1/apps/instances/id/{id}/logs", query=_qp(kw))

    # ======================================================================
    # IMAGE CONFIGURATION
    # ======================================================================

    # GET /v1/apps/images
    def query_images(self, **kw: Any) -> Any:
        """Query application images."""
        return self.c.get("/v1/apps/images", query=_qp(kw))

    # POST /v1/apps/images
    def create_image(self, body: dict) -> Any:
        """Create an image configuration."""
        return self.c.post("/v1/apps/images", body=body)

    # GET /v1/apps/images/id/{id}
    def get_image(self, id: str) -> Any:
        """Get image by ID."""
        return self.c.get(f"/v1/apps/images/id/{id}")

    # PUT /v1/apps/images/id/{id}
    def update_image(self, id: str, body: dict) -> Any:
        """Update an image configuration."""
        return self.c.put(f"/v1/apps/images/id/{id}", body=body)

    # DELETE /v1/apps/images/id/{id}
    def delete_image(self, id: str) -> Any:
        """Delete an image."""
        return self.c.delete(f"/v1/apps/images/id/{id}")

    # PUT /v1/apps/images/id/{id}/uplink
    def uplink_image(self, id: str) -> Any:
        """Uplink an image."""
        return self.c.put(f"/v1/apps/images/id/{id}/uplink")

    # GET /v1/apps/images/name/{name}
    def get_image_by_name(self, name: str) -> Any:
        """Get image by name."""
        return self.c.get(f"/v1/apps/images/name/{name}")

    # PUT /v1/apps/images/name/{name}/upload/chunked
    def upload_image_chunked(self, name: str, body: dict) -> Any:
        """Upload an image using chunked upload."""
        return self.c.put(f"/v1/apps/images/name/{name}/upload/chunked", body=body)

    # PUT /v1/apps/images/name/{name}/upload/file
    def upload_image_file(self, name: str, body: dict) -> Any:
        """Upload an image file."""
        return self.c.put(f"/v1/apps/images/name/{name}/upload/file", body=body)

    # GET /v1/apps/images/projects
    def query_image_project_list(self, **kw: Any) -> Any:
        """Query image project list."""
        return self.c.get("/v1/apps/images/projects", query=_qp(kw))

    # -- Base OS images -----------------------------------------------------

    # GET /v1/apps/images/baseos
    def query_baseos_images(self, **kw: Any) -> Any:
        """Query base-OS images."""
        return self.c.get("/v1/apps/images/baseos", query=_qp(kw))

    # PUT /v1/apps/images/baseos/latest
    def mark_eve_image_latest(self, body: dict) -> Any:
        """Mark an EVE image as latest."""
        return self.c.put("/v1/apps/images/baseos/latest", body=body)

    # GET /v1/apps/images/baseos/latest/hwclass/{imageArch}
    def get_latest_image_version(self, imageArch: str) -> Any:
        """Get latest image version for a hardware architecture."""
        return self.c.get(f"/v1/apps/images/baseos/latest/hwclass/{imageArch}")

    # PUT /v1/apps/images/baseos/latest/hwclass/{imageArch}
    def mark_eve_image_latest_by_arch(self, imageArch: str, body: dict) -> Any:
        """Mark an EVE image as latest for a specific architecture."""
        return self.c.put(f"/v1/apps/images/baseos/latest/hwclass/{imageArch}", body=body)

    # ======================================================================
    # ARTIFACT MANAGER
    # ======================================================================

    # GET /v1/artifacts
    def query_artifacts(self, **kw: Any) -> Any:
        """Query artifacts."""
        return self.c.get("/v1/artifacts", query=_qp(kw))

    # POST /v1/artifacts
    def create_artifact(self, body: dict) -> Any:
        """Create an artifact."""
        return self.c.post("/v1/artifacts", body=body)

    # GET /v1/artifacts/id/{id}
    def get_artifact_stream(self, id: str) -> Any:
        """Get artifact stream by ID."""
        return self.c.get(f"/v1/artifacts/id/{id}")

    # DELETE /v1/artifacts/id/{id}
    def delete_artifact(self, id: str) -> Any:
        """Delete an artifact."""
        return self.c.delete(f"/v1/artifacts/id/{id}")

    # PUT /v1/artifacts/id/{id}/upload/chunked
    def upload_artifact(self, id: str, body: dict) -> Any:
        """Upload an artifact using chunked upload."""
        return self.c.put(f"/v1/artifacts/id/{id}/upload/chunked", body=body)

    # GET /v1/artifacts/id/{id}/url
    def get_artifact_signed_url(self, id: str) -> Any:
        """Get artifact signed download URL."""
        return self.c.get(f"/v1/artifacts/id/{id}/url")

    # ======================================================================
    # DATASTORE CONFIGURATION
    # ======================================================================

    # GET /v1/datastores
    def query_datastores(self, **kw: Any) -> Any:
        """Query datastores."""
        return self.c.get("/v1/datastores", query=_qp(kw))

    # POST /v1/datastores
    def create_datastore(self, body: dict) -> Any:
        """Create a datastore."""
        return self.c.post("/v1/datastores", body=body)

    # GET /v1/datastores/id/{id}
    def get_datastore(self, id: str) -> Any:
        """Get datastore by ID."""
        return self.c.get(f"/v1/datastores/id/{id}")

    # PUT /v1/datastores/id/{id}
    def update_datastore(self, id: str, body: dict) -> Any:
        """Update a datastore."""
        return self.c.put(f"/v1/datastores/id/{id}", body=body)

    # DELETE /v1/datastores/id/{id}
    def delete_datastore(self, id: str) -> Any:
        """Delete a datastore."""
        return self.c.delete(f"/v1/datastores/id/{id}")

    # GET /v1/datastores/name/{name}
    def get_datastore_by_name(self, name: str) -> Any:
        """Get datastore by name."""
        return self.c.get(f"/v1/datastores/name/{name}")

    # GET /v1/datastores/projects
    def query_datastore_project_list(self, **kw: Any) -> Any:
        """Query datastore project list."""
        return self.c.get("/v1/datastores/projects", query=_qp(kw))

    # ======================================================================
    # VOLUME INSTANCE CONFIGURATION
    # ======================================================================

    # GET /v1/volumes/instances
    def query_volume_instances(self, **kw: Any) -> Any:
        """Query volume instances."""
        return self.c.get("/v1/volumes/instances", query=_qp(kw))

    # POST /v1/volumes/instances
    def create_volume_instance(self, body: dict) -> Any:
        """Create a volume instance."""
        return self.c.post("/v1/volumes/instances", body=body)

    # GET /v1/volumes/instances/id/{id}
    def get_volume_instance(self, id: str) -> Any:
        """Get volume instance by ID."""
        return self.c.get(f"/v1/volumes/instances/id/{id}")

    # PUT /v1/volumes/instances/id/{id}
    def update_volume_instance(self, id: str, body: dict) -> Any:
        """Update a volume instance."""
        return self.c.put(f"/v1/volumes/instances/id/{id}", body=body)

    # DELETE /v1/volumes/instances/id/{id}
    def delete_volume_instance(self, id: str) -> Any:
        """Delete a volume instance."""
        return self.c.delete(f"/v1/volumes/instances/id/{id}")

    # GET /v1/volumes/instances/name/{name}
    def get_volume_instance_by_name(self, name: str) -> Any:
        """Get volume instance by name."""
        return self.c.get(f"/v1/volumes/instances/name/{name}")

    # -- Volume instance status ---------------------------------------------

    # GET /v1/volumes/instances/status
    def query_volume_instance_status(self, **kw: Any) -> Any:
        """Query volume instance status list."""
        return self.c.get("/v1/volumes/instances/status", query=_qp(kw))

    # GET /v1/volumes/instances/status-config
    def query_volume_instance_status_config(self, **kw: Any) -> Any:
        """Query volume instance status with config."""
        return self.c.get("/v1/volumes/instances/status-config", query=_qp(kw))

    # GET /v1/volumes/instances/id/{id}/status
    def get_volume_instance_status(self, id: str) -> Any:
        """Get volume instance status by ID."""
        return self.c.get(f"/v1/volumes/instances/id/{id}/status")

    # GET /v1/volumes/instances/name/{name}/status
    def get_volume_instance_status_by_name(self, name: str) -> Any:
        """Get volume instance status by name."""
        return self.c.get(f"/v1/volumes/instances/name/{name}/status")

    # -- Volume instance events ---------------------------------------------

    # GET /v1/volumes/instances/id/{objid}/events
    def get_volume_instance_events(self, objid: str, **kw: Any) -> Any:
        """Get events for a volume instance by ID."""
        return self.c.get(f"/v1/volumes/instances/id/{objid}/events", query=_qp(kw))

    # GET /v1/volumes/instances/name/{objname}/events
    def get_volume_instance_events_by_name(self, objname: str, **kw: Any) -> Any:
        """Get events for a volume instance by name."""
        return self.c.get(f"/v1/volumes/instances/name/{objname}/events", query=_qp(kw))

    # ======================================================================
    # ADDITIONAL APP BUNDLE ENDPOINTS
    # ======================================================================

    # GET /beta/apps
    def query_edge_application_bundles_beta(self, **kw: Any) -> Any:
        """Query edge application bundles (beta)."""
        return self.c.get("/beta/apps", query=_qp(kw))

    # GET /v1/apps/id/{id}/projects
    def get_edge_application_bundle_projects(self, id: str) -> Any:
        """Get projects for an app bundle."""
        return self.c.get(f"/v1/apps/id/{id}/projects")

    # ======================================================================
    # ADDITIONAL APP INSTANCE ENDPOINTS
    # ======================================================================

    # PUT /v1/apps/instances/id/{id}/console/remote
    def connect_to_edge_application_instance(self, id: str) -> Any:
        """Connect to remote console of app instance."""
        return self.c.put(f"/v1/apps/instances/id/{id}/console/remote")

    # GET /v1/apps/instances/id/{id}/flowlog/classification
    def get_edge_application_instance_traffic_flows(self, id: str, **kw: Any) -> Any:
        """Get traffic flow classification for app instance by ID."""
        return self.c.get(f"/v1/apps/instances/id/{id}/flowlog/classification", query=_qp(kw))

    # GET /v1/apps/instances/id/{id}/flowlog/toptalkers
    def get_edge_application_instance_top_talkers(self, id: str, **kw: Any) -> Any:
        """Get top talkers for app instance by ID."""
        return self.c.get(f"/v1/apps/instances/id/{id}/flowlog/toptalkers", query=_qp(kw))

    # GET /v1/apps/instances/id/{id}/opaque-status
    def get_edge_application_instance_opaque_status(self, id: str) -> Any:
        """Get opaque status for app instance by ID."""
        return self.c.get(f"/v1/apps/instances/id/{id}/opaque-status")

    # GET /v1/apps/instances/id/{id}/snapshots
    def get_app_instance_snapshots(self, id: str) -> Any:
        """Get snapshots for an app instance."""
        return self.c.get(f"/v1/apps/instances/id/{id}/snapshots")

    # GET /v1/apps/instances/id/{appInstanceId}/snapshot/name/{name}
    def get_app_instance_snapshot(self, appInstanceId: str, name: str) -> Any:
        """Get a specific snapshot by name."""
        return self.c.get(f"/v1/apps/instances/id/{appInstanceId}/snapshot/name/{name}")

    # DELETE /v1/apps/instances/id/{appInstanceId}/snapshot/name/{name}
    def delete_app_instance_snapshot(self, appInstanceId: str, name: str) -> Any:
        """Delete a specific snapshot by name."""
        return self.c.delete(f"/v1/apps/instances/id/{appInstanceId}/snapshot/name/{name}")

    # GET /v1/apps/instances/snapshot/id/{id}
    def get_app_instance_snapshot_by_id(self, id: str) -> Any:
        """Get a snapshot by its own ID."""
        return self.c.get(f"/v1/apps/instances/snapshot/id/{id}")

    # GET /v1/apps/instances/snapshot/id/{id}/state
    def get_app_instance_snapshot_state(self, id: str) -> Any:
        """Get snapshot state by ID."""
        return self.c.get(f"/v1/apps/instances/snapshot/id/{id}/state")

    # GET /v1/apps/instances/name/{name}/flowlog/classification
    def get_edge_application_instance_traffic_flows_by_name(self, name: str, **kw: Any) -> Any:
        """Get traffic flow classification by name."""
        return self.c.get(f"/v1/apps/instances/name/{name}/flowlog/classification", query=_qp(kw))

    # GET /v1/apps/instances/name/{name}/flowlog/toptalkers
    def get_edge_application_instance_top_talkers_by_name(self, name: str, **kw: Any) -> Any:
        """Get top talkers by name."""
        return self.c.get(f"/v1/apps/instances/name/{name}/flowlog/toptalkers", query=_qp(kw))

    # GET /v1/apps/instances/name/{name}/opaque-status
    def get_edge_application_instance_opaque_status_by_name(self, name: str) -> Any:
        """Get opaque status for app instance by name."""
        return self.c.get(f"/v1/apps/instances/name/{name}/opaque-status")

    # POST /v1/apps/instances/patch-reference-update
    def update_patch_envelope_reference(self, body: dict) -> Any:
        """Update patch envelope reference for app instance."""
        return self.c.post("/v1/apps/instances/patch-reference-update", body=body)

    # GET /v1/apps/instances/tags
    def get_application_interface_tags(self) -> Any:
        """Get application interface tags."""
        return self.c.get("/v1/apps/instances/tags")

    # ======================================================================
    # PATCH ENVELOPE (App-level)
    # ======================================================================

    # GET /v1/patch-envelope
    def query_patch_envelopes_v1(self, **kw: Any) -> Any:
        """GET /v1/patch-envelope — Query patch envelopes."""
        return self.c.get("/v1/patch-envelope", query=_qp(kw))

    # POST /v1/patch-envelope
    def create_patch_envelope_v1(self, body: dict) -> Any:
        """POST /v1/patch-envelope — Create patch envelope."""
        return self.c.post("/v1/patch-envelope", body=body)

    # GET /v1/patch-envelope/id/{id}
    def get_patch_envelope_v1(self, id: str) -> Any:
        """GET /v1/patch-envelope/id/{id}"""
        return self.c.get(f"/v1/patch-envelope/id/{id}")

    # PUT /v1/patch-envelope/id/{id}
    def update_patch_envelope_v1(self, id: str, body: dict) -> Any:
        """PUT /v1/patch-envelope/id/{id}"""
        return self.c.put(f"/v1/patch-envelope/id/{id}", body=body)

    # DELETE /v1/patch-envelope/id/{id}
    def delete_patch_envelope_v1(self, id: str) -> Any:
        """DELETE /v1/patch-envelope/id/{id}"""
        return self.c.delete(f"/v1/patch-envelope/id/{id}")

    # GET /v1/patch-envelope/name/{name}
    def get_patch_envelope_by_name_v1(self, name: str) -> Any:
        """GET /v1/patch-envelope/name/{name}"""
        return self.c.get(f"/v1/patch-envelope/name/{name}")

    # GET /v1/patch-envelope/status
    def get_patch_envelope_status_v1(self, **kw: Any) -> Any:
        """GET /v1/patch-envelope/status"""
        return self.c.get("/v1/patch-envelope/status", query=_qp(kw))

    # ======================================================================
    # V2 APP INSTANCES
    # ======================================================================

    # GET /v2/apps/instances
    def query_edge_application_instances_v2(self, **kw: Any) -> Any:
        """Query app instances (v2)."""
        return self.c.get("/v2/apps/instances", query=_qp(kw))

    # POST /v2/apps/instances
    def create_edge_application_instance_v2(self, body: dict) -> Any:
        """Create app instance (v2)."""
        return self.c.post("/v2/apps/instances", body=body)

    # GET /v2/apps/instances/id/{id}
    def get_edge_application_instance_v2(self, id: str) -> Any:
        """Get app instance by ID (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{id}")

    # PUT /v2/apps/instances/id/{id}
    def update_edge_application_instance_v2(self, id: str, body: dict) -> Any:
        """Update app instance (v2)."""
        return self.c.put(f"/v2/apps/instances/id/{id}", body=body)

    # DELETE /v2/apps/instances/id/{id}
    def delete_edge_application_instance_v2(self, id: str) -> Any:
        """Delete app instance (v2)."""
        return self.c.delete(f"/v2/apps/instances/id/{id}")

    # PUT /v2/apps/instances/id/{id}/activate
    def activate_edge_application_instance_v2(self, id: str) -> Any:
        """Activate app instance (v2)."""
        return self.c.put(f"/v2/apps/instances/id/{id}/activate")

    # PUT /v2/apps/instances/id/{id}/deactivate
    def deactivate_edge_application_instance_v2(self, id: str) -> Any:
        """Deactivate app instance (v2)."""
        return self.c.put(f"/v2/apps/instances/id/{id}/deactivate")

    # PUT /v2/apps/instances/id/{id}/console/remote
    def connect_to_edge_application_instance_v2(self, id: str) -> Any:
        """Remote console (v2)."""
        return self.c.put(f"/v2/apps/instances/id/{id}/console/remote")

    # PUT /v2/apps/instances/id/{id}/refresh
    def refresh_edge_application_instance_v2(self, id: str) -> Any:
        """Refresh app instance (v2)."""
        return self.c.put(f"/v2/apps/instances/id/{id}/refresh")

    # PUT /v2/apps/instances/id/{id}/refresh/purge
    def refresh_purge_edge_application_instance_v2(self, id: str) -> Any:
        """Refresh and purge app instance (v2)."""
        return self.c.put(f"/v2/apps/instances/id/{id}/refresh/purge")

    # PUT /v2/apps/instances/id/{id}/restart
    def restart_edge_application_instance_v2(self, id: str) -> Any:
        """Restart app instance (v2)."""
        return self.c.put(f"/v2/apps/instances/id/{id}/restart")

    # GET /v2/apps/instances/id/{id}/status
    def get_edge_application_instance_status_v2(self, id: str) -> Any:
        """Get app instance status (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{id}/status")

    # GET /v2/apps/instances/id/{id}/flowlog/classification
    def get_edge_application_instance_traffic_flows_v2(self, id: str, **kw: Any) -> Any:
        """Get traffic flows (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{id}/flowlog/classification", query=_qp(kw))

    # GET /v2/apps/instances/id/{id}/flowlog/toptalkers
    def get_edge_application_instance_top_talkers_v2(self, id: str, **kw: Any) -> Any:
        """Get top talkers (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{id}/flowlog/toptalkers", query=_qp(kw))

    # GET /v2/apps/instances/id/{id}/logs
    def get_edge_application_instance_logs_v2(self, id: str, **kw: Any) -> Any:
        """Get logs (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{id}/logs", query=_qp(kw))

    # GET /v2/apps/instances/id/{id}/opaque-status
    def get_edge_application_instance_opaque_status_v2(self, id: str) -> Any:
        """Get opaque status (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{id}/opaque-status")

    # GET /v2/apps/instances/id/{objid}/events
    def get_edge_application_instance_events_v2(self, objid: str, **kw: Any) -> Any:
        """Get events (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{objid}/events", query=_qp(kw))

    # GET /v2/apps/instances/id/{objid}/timeSeries/{mType}
    def get_edge_application_instance_resource_metrics_by_id_v2(self, objid: str, mType: str, **kw: Any) -> Any:
        """Get resource metrics (v2)."""
        return self.c.get(f"/v2/apps/instances/id/{objid}/timeSeries/{mType}", query=_qp(kw))

    # GET /v2/apps/instances/name/{name}
    def get_edge_application_instance_by_name_v2(self, name: str) -> Any:
        """Get app instance by name (v2)."""
        return self.c.get(f"/v2/apps/instances/name/{name}")

    # GET /v2/apps/instances/name/{name}/flowlog/classification
    def get_edge_application_instance_traffic_flows_by_name_v2(self, name: str, **kw: Any) -> Any:
        """Get traffic flows by name (v2)."""
        return self.c.get(f"/v2/apps/instances/name/{name}/flowlog/classification", query=_qp(kw))

    # GET /v2/apps/instances/name/{name}/flowlog/toptalkers
    def get_edge_application_instance_top_talkers_by_name_v2(self, name: str, **kw: Any) -> Any:
        """Get top talkers by name (v2)."""
        return self.c.get(f"/v2/apps/instances/name/{name}/flowlog/toptalkers", query=_qp(kw))

    # GET /v2/apps/instances/name/{name}/opaque-status
    def get_edge_application_instance_opaque_status_by_name_v2(self, name: str) -> Any:
        """Get opaque status by name (v2)."""
        return self.c.get(f"/v2/apps/instances/name/{name}/opaque-status")

    # GET /v2/apps/instances/name/{name}/status
    def get_edge_application_instance_status_by_name_v2(self, name: str) -> Any:
        """Get app instance status by name (v2)."""
        return self.c.get(f"/v2/apps/instances/name/{name}/status")

    # GET /v2/apps/instances/name/{objname}/events
    def get_edge_application_instance_events_by_name_v2(self, objname: str, **kw: Any) -> Any:
        """Get events by name (v2)."""
        return self.c.get(f"/v2/apps/instances/name/{objname}/events", query=_qp(kw))

    # GET /v2/apps/instances/name/{objname}/timeSeries/{mType}
    def get_edge_application_instance_resource_metrics_by_name_v2(self, objname: str, mType: str, **kw: Any) -> Any:
        """Get resource metrics by name (v2)."""
        return self.c.get(f"/v2/apps/instances/name/{objname}/timeSeries/{mType}", query=_qp(kw))

    # POST /v2/apps/instances/patch-reference-update
    def update_patch_envelope_reference_v2(self, body: dict) -> Any:
        """Update patch envelope reference (v2)."""
        return self.c.post("/v2/apps/instances/patch-reference-update", body=body)

    # GET /v2/apps/instances/status
    def query_edge_application_instance_status_v2(self, **kw: Any) -> Any:
        """Query app instance status (v2)."""
        return self.c.get("/v2/apps/instances/status", query=_qp(kw))

    # GET /v2/apps/instances/status-config
    def query_edge_application_instance_status_config_v2(self, **kw: Any) -> Any:
        """Query app instance status config (v2)."""
        return self.c.get("/v2/apps/instances/status-config", query=_qp(kw))

```

### scripts/client.py

```python
#!/usr/bin/env python3
"""
ZEDEDA API HTTP Client

Shared HTTP transport used by every service module.  Handles Bearer-token
authentication, structured logging, token sanitisation, retry logic, and
consistent error mapping.

Environment variables
---------------------
ZEDEDA_API_TOKEN  – Required. Bearer token for the ZEDEDA API.
ZEDEDA_BASE_URL   – Optional. Override the default base URL.
ZEDEDA_LOG_LEVEL  – Optional. DEBUG | INFO (default) | WARNING | ERROR.
"""

# SECURITY MANIFEST:
# Environment variables accessed: ZEDEDA_API_TOKEN, ZEDEDA_BASE_URL, ZEDEDA_LOG_LEVEL
# External endpoints called: https://zedcontrol.zededa.net/api (default, configurable)
# Local files read: none
# Local files written: none

from __future__ import annotations

import json
import logging
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from .errors import ZededaAuthError, ZededaError, error_for_status

# ---------------------------------------------------------------------------
# Logging configuration
# ---------------------------------------------------------------------------

_LOG_LEVELS = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
}

_log_level_name = os.environ.get("ZEDEDA_LOG_LEVEL", "INFO").upper()
_log_level = _LOG_LEVELS.get(_log_level_name, logging.INFO)

# Scope logging to the "zededa" namespace only — avoids polluting global config.
logger = logging.getLogger("zededa.client")
if not logger.handlers:
    _handler = logging.StreamHandler(sys.stderr)
    _handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"))
    logger.addHandler(_handler)
logger.setLevel(_log_level)
logger.propagate = False

DEFAULT_BASE_URL = "https://zedcontrol.zededa.net/api"
MAX_RETRIES = 2
RETRY_BACKOFF = 1.0  # seconds


# ---------------------------------------------------------------------------
# Client
# ---------------------------------------------------------------------------

class ZededaClient:
    """Low-level HTTP client for the ZEDEDA REST API."""

    def __init__(self, token: str | None = None, base_url: str | None = None):
        self.token = token or os.environ.get("ZEDEDA_API_TOKEN", "")
        self.base_url = (base_url or os.environ.get("ZEDEDA_BASE_URL", DEFAULT_BASE_URL)).rstrip("/")
        if not self.token:
            raise ZededaAuthError(
                "ZEDEDA_API_TOKEN environment variable is not set.",
                endpoint="<init>", method="INIT", status_code=0,
            )

    # -- internal helpers ---------------------------------------------------

    @staticmethod
    def _sanitise(text: str, token: str) -> str:
        """Replace the bearer token in *text* with a redacted placeholder."""
        if token:
            text = text.replace(token, "***REDACTED***")
        return text

    def _build_url(self, path: str, query: dict[str, Any] | None = None) -> str:
        url = f"{self.base_url}/{path.lstrip('/')}"
        if query:
            # Drop keys whose value is None
            filtered = {k: v for k, v in query.items() if v is not None}
            if filtered:
                url += ("&" if "?" in url else "?") + urllib.parse.urlencode(filtered, doseq=True)
        return url

    # -- public request methods ---------------------------------------------

    def request(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, Any] | None = None,
        body: Any | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> Any:
        """Execute an HTTP request against the ZEDEDA API.

        Parameters
        ----------
        method : str
            HTTP verb (GET, POST, PUT, DELETE, PATCH).
        path : str
            API path *after* the base URL, e.g. ``/v1/devices``.
        query : dict, optional
            Query-string parameters.
        body : Any, optional
            JSON-serialisable request body.
        extra_headers : dict, optional
            Additional headers merged into the default set.

        Returns
        -------
        dict | list | str
            Parsed JSON response or raw text.
        """
        url = self._build_url(path, query)
        headers: dict[str, str] = {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/json",
        }
        if extra_headers:
            headers.update(extra_headers)

        encoded_body: bytes | None = None
        if body is not None:
            encoded_body = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"

        safe_url = self._sanitise(url, self.token)
        logger.debug(">>> %s %s", method, safe_url)
        if encoded_body:
            logger.debug("    body: %s", self._sanitise(encoded_body.decode()[:500], self.token))

        last_exc: Exception | None = None
        for attempt in range(1, MAX_RETRIES + 2):  # attempt 1 .. MAX_RETRIES+1
            t0 = time.monotonic()
            try:
                req = urllib.request.Request(url, data=encoded_body, headers=headers, method=method.upper())
                with urllib.request.urlopen(req) as resp:
                    elapsed = time.monotonic() - t0
                    raw = resp.read().decode("utf-8")
                    logger.info("<<< %s %s → %s (%.3fs)", method, safe_url, resp.status, elapsed)
                    if not raw.strip():
                        return {}
                    try:
                        return json.loads(raw)
                    except json.JSONDecodeError:
                        return {"raw": raw}

            except urllib.error.HTTPError as exc:
                elapsed = time.monotonic() - t0
                err_body = exc.read().decode("utf-8", errors="replace")
                safe_body = self._sanitise(err_body, self.token)
                logger.warning(
                    "<<< %s %s → HTTP %s (%.3fs) — %s",
                    method, safe_url, exc.code, elapsed, safe_body[:300],
                )
                # Retry on 429 / 5xx
                if exc.code in (429, 500, 502, 503, 504) and attempt <= MAX_RETRIES:
                    wait = RETRY_BACKOFF * attempt
                    logger.info("    retrying in %.1fs (attempt %d/%d)", wait, attempt, MAX_RETRIES)
                    time.sleep(wait)
                    last_exc = exc
                    continue

                raise error_for_status(
                    exc.code,
                    message=f"HTTP {exc.code} on {method} {path}: {safe_body[:200]}",
                    endpoint=path,
                    method=method,
                    response_body=safe_body,
                )
            except Exception as exc:
                elapsed = time.monotonic() - t0
                msg = self._sanitise(str(exc), self.token)
                logger.error("<<< %s %s → ERROR (%.3fs) — %s", method, safe_url, elapsed, msg)
                raise ZededaError(
                    message=msg,
                    endpoint=path,
                    method=method,
                )

        # Should not be reached, but just in case:
        if last_exc:
            raise last_exc  # pragma: no cover

    # -- convenience wrappers -----------------------------------------------

    def get(self, path: str, *, query: dict[str, Any] | None = None, **kw: Any) -> Any:
        return self.request("GET", path, query=query, **kw)

    def post(self, path: str, *, body: Any | None = None, query: dict[str, Any] | None = None, **kw: Any) -> Any:
        return self.request("POST", path, body=body, query=query, **kw)

    def put(self, path: str, *, body: Any | None = None, query: dict[str, Any] | None = None, **kw: Any) -> Any:
        return self.request("PUT", path, body=body, query=query, **kw)

    def delete(self, path: str, *, query: dict[str, Any] | None = None, **kw: Any) -> Any:
        return self.request("DELETE", path, query=query, **kw)

    def patch(self, path: str, *, body: Any | None = None, query: dict[str, Any] | None = None, **kw: Any) -> Any:
        return self.request("PATCH", path, body=body, query=query, **kw)
```

### scripts/diag_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Diagnostics Service — 23 endpoints

Covers device twin configuration (current, bootstrap, next, offline),
events timeline, resource metrics, top users, and cloud health checks.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import DiagServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class DiagService:
    """Diagnostics Service — device twin config, events, metrics, health."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # DEVICE TWIN CONFIG — by ID
    # ======================================================================

    def get_device_twin_config(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/config — Current twin config."""
        return self.c.get(f"/v1/devices/id/{id}/config")

    def regen_device_config(self, id: str) -> Any:
        """PUT /v1/devices/id/{id}/config — Regenerate config."""
        return self.c.put(f"/v1/devices/id/{id}/config")

    def get_device_twin_bootstrap_config(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/config/bootstrap"""
        return self.c.get(f"/v1/devices/id/{id}/config/bootstrap")

    def get_device_twin_next_config(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/config/next"""
        return self.c.get(f"/v1/devices/id/{id}/config/next")

    def get_device_twin_offline_next_config(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/config/offline"""
        return self.c.get(f"/v1/devices/id/{id}/config/offline")

    # ======================================================================
    # DEVICE TWIN CONFIG — by Name
    # ======================================================================

    def get_device_twin_config_by_name(self, name: str) -> Any:
        """GET /v1/devices/name/{name}/config"""
        return self.c.get(f"/v1/devices/name/{name}/config")

    def get_device_twin_bootstrap_config_by_name(self, name: str) -> Any:
        """GET /v1/devices/name/{name}/config/bootstrap"""
        return self.c.get(f"/v1/devices/name/{name}/config/bootstrap")

    def get_device_twin_next_config_by_name(self, name: str) -> Any:
        """GET /v1/devices/name/{name}/config/next"""
        return self.c.get(f"/v1/devices/name/{name}/config/next")

    def get_device_twin_offline_config_by_name(self, name: str) -> Any:
        """GET /v1/devices/name/{name}/config/offline"""
        return self.c.get(f"/v1/devices/name/{name}/config/offline")

    # ======================================================================
    # CLOUD DIAGNOSTICS
    # ======================================================================

    def check_cloud_health(self, *, version: str | None = None) -> Any:
        """GET /v1/cloud/health/version/{version} — Cloud health check."""
        path = f"/v1/cloud/health/version/{version}" if version else "/v1/cloud/health"
        return self.c.get(path)

    def check_microservice_health(self, body: dict) -> Any:
        """POST /v1/hello — Check microservice health."""
        return self.c.post("/v1/hello", body=body)

    def get_cloud_status(self) -> Any:
        """GET /v1/cloud/status"""
        return self.c.get("/v1/cloud/status")

    def get_cloud_audit_log(self, **kw: Any) -> Any:
        """GET /v1/cloud/audit"""
        return self.c.get("/v1/cloud/audit", query=_qp(kw))

    # ======================================================================
    # EVENTS TIMELINE
    # ======================================================================

    def get_events_timeline(self, *, objname: str | None = None,
                            objid: str | None = None,
                            objtype: str | None = None,
                            **kw: Any) -> Any:
        """GET /v1/events — Query events timeline."""
        q = {"objname": objname, "objid": objid, "objtype": objtype, **kw}
        return self.c.get("/v1/events", query=_qp(q))

    def get_events_top_users(self) -> Any:
        """GET /v1/events/topUsers — Top API users."""
        return self.c.get("/v1/events/topUsers")

    # ======================================================================
    # RESOURCE METRICS
    # ======================================================================

    def get_resource_metrics_timeline(self, mType: str, *,
                                      objtype: str | None = None,
                                      objname: str | None = None,
                                      startTime: str | None = None,
                                      endTime: str | None = None,
                                      **kw: Any) -> Any:
        """GET /v1/events/timeSeries/{mType}"""
        q = {"objtype": objtype, "objname": objname,
             "startTime": startTime, "endTime": endTime, **kw}
        return self.c.get(f"/v1/events/timeSeries/{mType}", query=_qp(q))

    def get_resource_metrics_timeline_v2(self, mType: str, *,
                                          objtype: str | None = None,
                                          objname: str | None = None,
                                          startTime: str | None = None,
                                          endTime: str | None = None,
                                          **kw: Any) -> Any:
        """GET /v1/timeSeries/{mType}"""
        q = {"objtype": objtype, "objname": objname,
             "startTime": startTime, "endTime": endTime, **kw}
        return self.c.get(f"/v1/timeSeries/{mType}", query=_qp(q))

    # ======================================================================
    # DEVICE STATUS FIELDS (diag-specific)
    # ======================================================================

    def get_device_status_summary(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/status/summary — Device status summary."""
        return self.c.get(f"/v1/devices/id/{id}/status/summary")

    def get_device_app_instances_summary(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/apps/summary — App instances summary."""
        return self.c.get(f"/v1/devices/id/{id}/apps/summary")

    def get_device_network_details(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/network — Network details for a device."""
        return self.c.get(f"/v1/devices/id/{id}/network")

    def get_device_volume_details(self, id: str) -> Any:
        """GET /v1/devices/id/{id}/volumes — Volume details for a device."""
        return self.c.get(f"/v1/devices/id/{id}/volumes")
```

### scripts/errors.py

```python
#!/usr/bin/env python3
"""
ZEDEDA API Custom Error Hierarchy

Provides structured error types for every service domain, enabling precise
error handling, detailed logging, and actionable troubleshooting context.
"""

import datetime


# ---------------------------------------------------------------------------
# Base Error Classes
# ---------------------------------------------------------------------------

class ZededaError(Exception):
    """Base exception for all ZEDEDA API errors."""

    def __init__(self, message: str, *, endpoint: str = "", method: str = "",
                 status_code: int = 0, response_body: str = "",
                 request_params: dict | None = None):
        self.endpoint = endpoint
        self.method = method
        self.status_code = status_code
        self.response_body = response_body
        self.request_params = request_params or {}
        self.timestamp = datetime.datetime.utcnow().isoformat() + "Z"
        super().__init__(message)

    def to_dict(self) -> dict:
        return {
            "error_type": self.__class__.__name__,
            "message": str(self),
            "endpoint": self.endpoint,
            "method": self.method,
            "status_code": self.status_code,
            "timestamp": self.timestamp,
        }


class ZededaAuthError(ZededaError):
    """Authentication or authorization failure (401/403)."""


class ZededaValidationError(ZededaError):
    """Request validation failure (400)."""


class ZededaNotFoundError(ZededaError):
    """Requested resource not found (404)."""


class ZededaConflictError(ZededaError):
    """Resource conflict (409)."""


class ZededaRateLimitError(ZededaError):
    """API rate limit exceeded (429)."""


class ZededaServerError(ZededaError):
    """Server-side error (5xx)."""


# ---------------------------------------------------------------------------
# Per-Service Error Classes
# ---------------------------------------------------------------------------

class NodeServiceError(ZededaError):
    """Error originating from the Edge Node Service."""


class NodeClusterServiceError(ZededaError):
    """Error originating from the Edge Node Cluster Service."""


class AppServiceError(ZededaError):
    """Error originating from the Edge Application Service."""


class AppProfileServiceError(ZededaError):
    """Error originating from the App Profile / Policy Service."""


class StorageServiceError(ZededaError):
    """Error originating from the Storage Service."""


class NetworkServiceError(ZededaError):
    """Error originating from the Network Service."""


class OrchestrationServiceError(ZededaError):
    """Error originating from the Orchestration Service."""


class KubernetesServiceError(ZededaError):
    """Error originating from the Kubernetes Service."""


class DiagServiceError(ZededaError):
    """Error originating from the Diagnostics Service."""


class JobServiceError(ZededaError):
    """Error originating from the Job / Bulk Operations Service."""


class UserServiceError(ZededaError):
    """Error originating from the User / IAM Service."""


# ---------------------------------------------------------------------------
# Mapping helpers
# ---------------------------------------------------------------------------

STATUS_ERROR_MAP: dict[int, type[ZededaError]] = {
    400: ZededaValidationError,
    401: ZededaAuthError,
    403: ZededaAuthError,
    404: ZededaNotFoundError,
    409: ZededaConflictError,
    429: ZededaRateLimitError,
}


def error_for_status(status_code: int, **kwargs) -> ZededaError:
    """Return the most specific error class for a given HTTP status code."""
    if status_code >= 500:
        return ZededaServerError(**kwargs)
    cls = STATUS_ERROR_MAP.get(status_code, ZededaError)
    return cls(**kwargs)
```

### scripts/job_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Job Service — 17 endpoints

Covers bulk job operations: create/query/update/delete jobs, bulk import
apps & hardware models, bulk update edge node base OS, deployment tags,
and project targets.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import JobServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class JobService:
    """Job / Bulk Operations Service."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # JOB CRUD
    # ======================================================================

    def query_jobs(self, **kw: Any) -> Any:
        """GET /v1/jobs — Query jobs."""
        return self.c.get("/v1/jobs", query=_qp(kw))

    def create_job(self, body: dict) -> Any:
        """POST /v1/jobs — Create a job."""
        return self.c.post("/v1/jobs", body=body)

    def get_job_by_id(self, id: str) -> Any:
        """GET /v1/jobs/id/{id} — Get job (simple)."""
        return self.c.get(f"/v1/jobs/id/{id}")

    def update_job(self, id: str, body: dict) -> Any:
        """PUT /v1/jobs/id/{id} — Update a job."""
        return self.c.put(f"/v1/jobs/id/{id}", body=body)

    def get_job(self, id: str, objectType: str) -> Any:
        """GET /v1/jobs/id/{id}/objectType/{objectType}"""
        return self.c.get(f"/v1/jobs/id/{id}/objectType/{objectType}")

    def delete_job(self, id: str, objectType: str) -> Any:
        """DELETE /v1/jobs/id/{id}/objectType/{objectType}"""
        return self.c.delete(f"/v1/jobs/id/{id}/objectType/{objectType}")

    def get_job_by_name(self, name: str, objectType: str) -> Any:
        """GET /v1/jobs/name/{name}/objectType/{objectType}"""
        return self.c.get(f"/v1/jobs/name/{name}/objectType/{objectType}")

    # ======================================================================
    # BULK APPLICATION OPERATIONS
    # ======================================================================

    def bulk_import_edge_applications(self, body: dict) -> Any:
        """PUT /v1/jobs/apps/bundles/import — Bulk import edge applications."""
        return self.c.put("/v1/jobs/apps/bundles/import", body=body)

    def bulk_create_edge_application_instances(self, body: dict) -> Any:
        """PUT /v1/jobs/apps/instances/create — Bulk create app instances."""
        return self.c.put("/v1/jobs/apps/instances/create", body=body)

    def bulk_refresh_edge_application_instances(self, body: dict) -> Any:
        """PUT /v1/jobs/apps/instances/refresh — Bulk refresh app instances."""
        return self.c.put("/v1/jobs/apps/instances/refresh", body=body)

    def bulk_refresh_and_purge_edge_application_instances(self, body: dict) -> Any:
        """PUT /v1/jobs/apps/instances/refresh/purge — Bulk refresh+purge."""
        return self.c.put("/v1/jobs/apps/instances/refresh/purge", body=body)

    # ======================================================================
    # BULK DEVICE OPERATIONS
    # ======================================================================

    def bulk_update_edge_node_base_os(self, body: dict) -> Any:
        """PUT /v1/jobs/devices/baseos/upgrade — Bulk base-OS upgrade."""
        return self.c.put("/v1/jobs/devices/baseos/upgrade", body=body)

    def bulk_update_edge_node_base_os_retry(self, body: dict) -> Any:
        """PUT /v1/jobs/devices/baseos/upgrade/retry — Retry bulk upgrade."""
        return self.c.put("/v1/jobs/devices/baseos/upgrade/retry", body=body)

    def bulk_update_edge_node_deployment_tag(self, body: dict) -> Any:
        """PUT /v1/jobs/devices/deployment/tags — Bulk update deployment tags."""
        return self.c.put("/v1/jobs/devices/deployment/tags", body=body)

    def bulk_update_edge_node_project(self, body: dict) -> Any:
        """PUT /v1/jobs/devices/project/target — Bulk update project target."""
        return self.c.put("/v1/jobs/devices/project/target", body=body)

    def bulk_update_edge_node_tags(self, body: dict) -> Any:
        """PUT /v1/jobs/devices/tags — Bulk update device tags."""
        return self.c.put("/v1/jobs/devices/tags", body=body)

    # ======================================================================
    # BULK HARDWARE MODEL OPERATIONS
    # ======================================================================

    def bulk_import_hardware_models(self, body: dict) -> Any:
        """PUT /v1/jobs/models/import — Bulk import hardware models."""
        return self.c.put("/v1/jobs/models/import", body=body)
```

### scripts/kubernetes_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Kubernetes Service — 36 endpoints

Covers Kubernetes deployments, GitOps repos, Helm charts & private repos,
Kubernetes secrets, ZKS cluster instances, and cluster groups.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import KubernetesServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class KubernetesService:
    """Kubernetes Service — deployments, GitOps, Helm, secrets, ZKS, groups."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # KUBERNETES DEPLOYMENTS
    # ======================================================================

    def list_deployments(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances/kubernetes/deployments"""
        return self.c.get("/v1/cluster/instances/kubernetes/deployments", query=_qp(kw))

    def create_deployment(self, body: dict) -> Any:
        """POST /v1/cluster/instances/kubernetes/deployments"""
        return self.c.post("/v1/cluster/instances/kubernetes/deployments", body=body)

    def get_deployment(self, deploymentId: str) -> Any:
        """GET /v1/cluster/instances/kubernetes/deployments/id/{deploymentId}"""
        return self.c.get(f"/v1/cluster/instances/kubernetes/deployments/id/{deploymentId}")

    def update_deployment(self, deploymentId: str, body: dict) -> Any:
        """PUT /v1/cluster/instances/kubernetes/deployments/id/{deploymentId}"""
        return self.c.put(f"/v1/cluster/instances/kubernetes/deployments/id/{deploymentId}", body=body)

    def delete_deployment(self, deploymentId: str) -> Any:
        """DELETE /v1/cluster/instances/kubernetes/deployments/id/{deploymentId}"""
        return self.c.delete(f"/v1/cluster/instances/kubernetes/deployments/id/{deploymentId}")

    # ======================================================================
    # GIT REPOS (GitOps)
    # ======================================================================

    def list_git_repos(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances/kubernetes/gitrepos"""
        return self.c.get("/v1/cluster/instances/kubernetes/gitrepos", query=_qp(kw))

    def create_git_repo(self, body: dict) -> Any:
        """POST /v1/cluster/instances/kubernetes/gitrepos"""
        return self.c.post("/v1/cluster/instances/kubernetes/gitrepos", body=body)

    def get_git_repo(self, gitrepoId: str) -> Any:
        """GET /v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}"""
        return self.c.get(f"/v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}")

    def update_git_repo(self, gitrepoId: str, body: dict) -> Any:
        """PUT /v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}"""
        return self.c.put(f"/v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}", body=body)

    def delete_git_repo(self, gitrepoId: str) -> Any:
        """DELETE /v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}"""
        return self.c.delete(f"/v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}")

    # ======================================================================
    # HELM CHARTS
    # ======================================================================

    def list_helm_charts(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances/kubernetes/helm/charts"""
        return self.c.get("/v1/cluster/instances/kubernetes/helm/charts", query=_qp(kw))

    def create_helm_chart(self) -> Any:
        """POST /v1/cluster/instances/kubernetes/helm/charts"""
        return self.c.post("/v1/cluster/instances/kubernetes/helm/charts")

    def get_helm_chart(self, chartName: str, chartVersion: str,
                       *, repoIdentifier: str | None = None) -> Any:
        """GET /v1/cluster/instances/kubernetes/helm/charts/name/{chartName}/version/{chartVersion}"""
        q = {"repoIdentifier": repoIdentifier}
        return self.c.get(
            f"/v1/cluster/instances/kubernetes/helm/charts/name/{chartName}/version/{chartVersion}",
            query=_qp(q),
        )

    def update_helm_chart(self, chartName: str, chartVersion: str, body: dict | None = None) -> Any:
        """PUT /v1/cluster/instances/kubernetes/helm/charts/name/{chartName}/version/{chartVersion}"""
        return self.c.put(
            f"/v1/cluster/instances/kubernetes/helm/charts/name/{chartName}/version/{chartVersion}",
            body=body,
        )

    def delete_helm_chart(self, chartName: str) -> Any:
        """DELETE /v1/cluster/instances/kubernetes/helm/charts/name/{chartName}"""
        return self.c.delete(f"/v1/cluster/instances/kubernetes/helm/charts/name/{chartName}")

    # ======================================================================
    # PRIVATE HELM REPOSITORIES
    # ======================================================================

    def list_private_repos(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances/kubernetes/helm/repository"""
        return self.c.get("/v1/cluster/instances/kubernetes/helm/repository", query=_qp(kw))

    def create_private_repo(self, body: dict) -> Any:
        """POST /v1/cluster/instances/kubernetes/helm/repository"""
        return self.c.post("/v1/cluster/instances/kubernetes/helm/repository", body=body)

    def get_private_repo(self, privateRepoId: str) -> Any:
        """GET /v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}"""
        return self.c.get(f"/v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}")

    def update_private_repo(self, id: str, body: dict) -> Any:
        """PUT /v1/cluster/instances/kubernetes/helm/repository/id/{id}"""
        return self.c.put(f"/v1/cluster/instances/kubernetes/helm/repository/id/{id}", body=body)

    def delete_private_repo(self, privateRepoId: str) -> Any:
        """DELETE /v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}"""
        return self.c.delete(f"/v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}")

    def get_private_repo_charts(self, privateRepoId: str) -> Any:
        """GET /v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}/charts"""
        return self.c.get(f"/v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}/charts")

    # ======================================================================
    # KUBERNETES SECRETS
    # ======================================================================

    def list_secrets(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances/kubernetes/secrets"""
        return self.c.get("/v1/cluster/instances/kubernetes/secrets", query=_qp(kw))

    def create_secret(self, body: dict) -> Any:
        """POST /v1/cluster/instances/kubernetes/secrets"""
        return self.c.post("/v1/cluster/instances/kubernetes/secrets", body=body)

    def get_secret(self, secretId: str) -> Any:
        """GET /v1/cluster/instances/kubernetes/secrets/id/{secretId}"""
        return self.c.get(f"/v1/cluster/instances/kubernetes/secrets/id/{secretId}")

    # ======================================================================
    # ZKS CLUSTER INSTANCES
    # ======================================================================

    def list_zks_instances(self, **kw: Any) -> Any:
        """GET /v1/zks/instances"""
        return self.c.get("/v1/zks/instances", query=_qp(kw))

    def create_zks_instance(self, body: dict) -> Any:
        """POST /v1/zks/instances"""
        return self.c.post("/v1/zks/instances", body=body)

    def get_zks_instance(self, zksId: str) -> Any:
        """GET /v1/zks/instances/id/{zksId}"""
        return self.c.get(f"/v1/zks/instances/id/{zksId}")

    def delete_zks_instance(self, zksId: str) -> Any:
        """DELETE /v1/zks/instances/id/{zksId}"""
        return self.c.delete(f"/v1/zks/instances/id/{zksId}")

    def update_zks_instance_nodes(self, zksId: str, body: dict) -> Any:
        """PUT /v1/zks/instances/id/{zksId}/nodes"""
        return self.c.put(f"/v1/zks/instances/id/{zksId}/nodes", body=body)

    def upgrade_zks_instance(self, zksId: str, body: dict) -> Any:
        """PUT /v1/zks/instances/id/{zksId}/upgrade"""
        return self.c.put(f"/v1/zks/instances/id/{zksId}/upgrade", body=body)

    def get_zks_instance_by_name(self, zksName: str) -> Any:
        """GET /v1/zks/instances/name/{zksName}"""
        return self.c.get(f"/v1/zks/instances/name/{zksName}")

    def get_zks_instances_status(self, **kw: Any) -> Any:
        """GET /v1/zks/instances/status"""
        return self.c.get("/v1/zks/instances/status", query=_qp(kw))

    # ======================================================================
    # CLUSTER GROUPS
    # ======================================================================

    def create_cluster_group(self, body: dict) -> Any:
        """POST /v1/zks/cluster/groups"""
        return self.c.post("/v1/zks/cluster/groups", body=body)

    def delete_cluster_group(self, clusterGroupId: str) -> Any:
        """DELETE /v1/zks/cluster/groups/id/{clusterGroupId}"""
        return self.c.delete(f"/v1/zks/cluster/groups/id/{clusterGroupId}")

    def get_cluster_group_manifest(self, **kw: Any) -> Any:
        """GET /v1/zks/cluster/groups/manifest"""
        return self.c.get("/v1/zks/cluster/groups/manifest", query=_qp(kw))

    def get_cluster_groups_status(self, **kw: Any) -> Any:
        """GET /v1/zks/cluster/groups/status"""
        return self.c.get("/v1/zks/cluster/groups/status", query=_qp(kw))
```

### scripts/network_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Network Service — 18 endpoints

Covers network configuration CRUD (by id/name), network status queries,
events, and resource metrics.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import NetworkServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class NetworkService:
    """Network Service — network configs, status, events, metrics."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # NETWORK CONFIGURATION
    # ======================================================================

    def query_networks(self, **kw: Any) -> Any:
        """GET /v1/networks"""
        return self.c.get("/v1/networks", query=_qp(kw))

    def create_network(self, body: dict) -> Any:
        """POST /v1/networks"""
        return self.c.post("/v1/networks", body=body)

    def get_network(self, id: str) -> Any:
        """GET /v1/networks/id/{id}"""
        return self.c.get(f"/v1/networks/id/{id}")

    def update_network(self, id: str, body: dict) -> Any:
        """PUT /v1/networks/id/{id}"""
        return self.c.put(f"/v1/networks/id/{id}", body=body)

    def delete_network(self, id: str) -> Any:
        """DELETE /v1/networks/id/{id}"""
        return self.c.delete(f"/v1/networks/id/{id}")

    def get_network_by_name(self, name: str) -> Any:
        """GET /v1/networks/name/{name}"""
        return self.c.get(f"/v1/networks/name/{name}")

    # ======================================================================
    # NETWORK STATUS
    # ======================================================================

    def query_network_status(self, **kw: Any) -> Any:
        """GET /v1/networks/status"""
        return self.c.get("/v1/networks/status", query=_qp(kw))

    def query_network_status_config(self, **kw: Any) -> Any:
        """GET /v1/networks/status-config"""
        return self.c.get("/v1/networks/status-config", query=_qp(kw))

    def get_network_status(self, id: str) -> Any:
        """GET /v1/networks/id/{id}/status"""
        return self.c.get(f"/v1/networks/id/{id}/status")

    def get_network_status_by_name(self, name: str) -> Any:
        """GET /v1/networks/name/{name}/status"""
        return self.c.get(f"/v1/networks/name/{name}/status")

    # ======================================================================
    # NETWORK EVENTS
    # ======================================================================

    def get_network_events(self, objid: str, **kw: Any) -> Any:
        """GET /v1/networks/id/{objid}/events"""
        return self.c.get(f"/v1/networks/id/{objid}/events", query=_qp(kw))

    def get_network_events_by_name(self, objname: str, **kw: Any) -> Any:
        """GET /v1/networks/name/{objname}/events"""
        return self.c.get(f"/v1/networks/name/{objname}/events", query=_qp(kw))

    # ======================================================================
    # NETWORK RESOURCE METRICS
    # ======================================================================

    def get_network_resource_metrics_by_id(self, objid: str, mType: str,
                                            **kw: Any) -> Any:
        """GET /v1/networks/id/{objid}/timeSeries/{mType}"""
        return self.c.get(f"/v1/networks/id/{objid}/timeSeries/{mType}", query=_qp(kw))

    def get_network_resource_metrics_by_name(self, objname: str, mType: str,
                                              **kw: Any) -> Any:
        """GET /v1/networks/name/{objname}/timeSeries/{mType}"""
        return self.c.get(f"/v1/networks/name/{objname}/timeSeries/{mType}", query=_qp(kw))

    # ======================================================================
    # NETWORK TAGS & PROJECTS
    # ======================================================================

    def get_network_tags(self) -> Any:
        """GET /v1/networks/tags"""
        return self.c.get("/v1/networks/tags")

    def query_network_projects(self, **kw: Any) -> Any:
        """GET /v1/networks/projects"""
        return self.c.get("/v1/networks/projects", query=_qp(kw))
```

### scripts/node_cluster_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Edge Node Cluster Service — 13 endpoints

Covers edge node cluster configuration CRUD (by id/name), cluster status,
and cluster events.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import NodeClusterServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class NodeClusterService:
    """Edge Node Cluster Service — cluster configs, status, events."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # CLUSTER CONFIGURATION
    # ======================================================================

    def query_edge_node_clusters(self, **kw: Any) -> Any:
        """GET /v1/cluster/policies — Query edge node clusters."""
        return self.c.get("/v1/cluster/policies", query=_qp(kw))

    def create_edge_node_cluster(self, body: dict) -> Any:
        """POST /v1/cluster/policies — Create edge node cluster."""
        return self.c.post("/v1/cluster/policies", body=body)

    def get_edge_node_cluster(self, id: str) -> Any:
        """GET /v1/cluster/policies/id/{id}"""
        return self.c.get(f"/v1/cluster/policies/id/{id}")

    def update_edge_node_cluster(self, id: str, body: dict) -> Any:
        """PUT /v1/cluster/policies/id/{id}"""
        return self.c.put(f"/v1/cluster/policies/id/{id}", body=body)

    def delete_edge_node_cluster(self, id: str) -> Any:
        """DELETE /v1/cluster/policies/id/{id}"""
        return self.c.delete(f"/v1/cluster/policies/id/{id}")

    def get_edge_node_cluster_by_name(self, name: str) -> Any:
        """GET /v1/cluster/policies/name/{name}"""
        return self.c.get(f"/v1/cluster/policies/name/{name}")

    # ======================================================================
    # CLUSTER STATUS
    # ======================================================================

    def query_edge_node_cluster_status(self, **kw: Any) -> Any:
        """GET /v1/cluster/policies/status"""
        return self.c.get("/v1/cluster/policies/status", query=_qp(kw))

    def query_edge_node_cluster_status_config(self, **kw: Any) -> Any:
        """GET /v1/cluster/policies/status-config"""
        return self.c.get("/v1/cluster/policies/status-config", query=_qp(kw))

    def get_edge_node_cluster_status(self, id: str) -> Any:
        """GET /v1/cluster/policies/id/{id}/status"""
        return self.c.get(f"/v1/cluster/policies/id/{id}/status")

    def get_edge_node_cluster_status_by_name(self, name: str) -> Any:
        """GET /v1/cluster/policies/name/{name}/status"""
        return self.c.get(f"/v1/cluster/policies/name/{name}/status")

    # ======================================================================
    # CLUSTER EVENTS
    # ======================================================================

    def get_edge_node_cluster_events(self, objid: str, **kw: Any) -> Any:
        """GET /v1/cluster/policies/id/{objid}/events"""
        return self.c.get(f"/v1/cluster/policies/id/{objid}/events", query=_qp(kw))

    def get_edge_node_cluster_events_by_name(self, objname: str, **kw: Any) -> Any:
        """GET /v1/cluster/policies/name/{objname}/events"""
        return self.c.get(f"/v1/cluster/policies/name/{objname}/events", query=_qp(kw))

    def get_edge_node_cluster_tags(self) -> Any:
        """GET /v1/cluster/policies/tags"""
        return self.c.get("/v1/cluster/policies/tags")
```

### scripts/node_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Edge Node Service — 90 endpoints

Covers edge node CRUD, status, events, metrics, attestation, base OS
management, hardware models (system models), projects / resource groups
(v1 + v2 deployments), PCR templates, and device interface tags.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import NodeServiceError

# ── Standard pagination / filter query helpers ────────────────────────────

_STD_LIST = (
    "summary", "namePattern", "next.pageToken", "next.orderBy",
    "next.pageNum", "next.pageSize", "next.totalPages",
)

def _qp(local: dict[str, Any], *extra_keys: str) -> dict[str, Any]:
    """Build a query-param dict, dropping None values."""
    return {k: v for k, v in local.items() if v is not None and k != "self"}


class NodeService:
    """Edge Node Service – devices, hardware models, projects, brands."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # BRANDS
    # ======================================================================

    # GET /v1/brands
    def query_brands(self, **kw: Any) -> Any:
        """Query all brands."""
        return self.c.get("/v1/brands", query=_qp(kw))

    # POST /v1/brands
    def create_brand(self, body: dict) -> Any:
        """Create a brand."""
        return self.c.post("/v1/brands", body=body)

    # GET /v1/brands/id/{id}
    def get_brand(self, id: str) -> Any:
        """Get brand by ID."""
        return self.c.get(f"/v1/brands/id/{id}")

    # PUT /v1/brands/id/{id}
    def update_brand(self, id: str, body: dict) -> Any:
        """Update a brand."""
        return self.c.put(f"/v1/brands/id/{id}", body=body)

    # DELETE /v1/brands/id/{id}
    def delete_brand(self, id: str) -> Any:
        """Delete a brand."""
        return self.c.delete(f"/v1/brands/id/{id}")

    # GET /v1/brands/name/{name}
    def get_brand_by_name(self, name: str) -> Any:
        """Get brand by name."""
        return self.c.get(f"/v1/brands/name/{name}")

    # GET /v1/brands/global
    def query_global_brands(self, **kw: Any) -> Any:
        """Query global brands."""
        return self.c.get("/v1/brands/global", query=_qp(kw))

    # GET /v1/brands/global/id/{id}
    def get_global_brand(self, id: str) -> Any:
        """Get a global brand by ID."""
        return self.c.get(f"/v1/brands/global/id/{id}")

    # GET /v1/brands/global/name/{name}
    def get_global_brand_by_name(self, name: str) -> Any:
        """Get a global brand by name."""
        return self.c.get(f"/v1/brands/global/name/{name}")

    # ======================================================================
    # EDGE NODE CONFIGURATION
    # ======================================================================

    # GET /v1/devices
    def query_edge_nodes(self, *, summary: bool | None = None,
                         namePattern: str | None = None,
                         next_pageToken: str | None = None,
                         next_orderBy: str | None = None,
                         next_pageNum: int | None = None,
                         next_pageSize: int | None = None,
                         next_totalPages: int | None = None,
                         **kw: Any) -> Any:
        """Query all edge node configurations."""
        q = {"summary": summary, "namePattern": namePattern,
             "next.pageToken": next_pageToken, "next.orderBy": next_orderBy,
             "next.pageNum": next_pageNum, "next.pageSize": next_pageSize,
             "next.totalPages": next_totalPages}
        return self.c.get("/v1/devices", query=_qp(q))

    # POST /v1/devices
    def create_edge_node(self, body: dict) -> Any:
        """Create a new edge node configuration."""
        return self.c.post("/v1/devices", body=body)

    # GET /v1/devices/id/{id}
    def get_edge_node(self, id: str) -> Any:
        """Get edge node configuration by ID."""
        return self.c.get(f"/v1/devices/id/{id}")

    # PUT /v1/devices/id/{id}
    def update_edge_node(self, id: str, body: dict) -> Any:
        """Update an edge node configuration."""
        return self.c.put(f"/v1/devices/id/{id}", body=body)

    # DELETE /v1/devices/id/{id}
    def delete_edge_node(self, id: str) -> Any:
        """Delete an edge node."""
        return self.c.delete(f"/v1/devices/id/{id}")

    # PUT /v1/devices/id/{id}/attest
    def attest_edge_node(self, id: str) -> Any:
        """Attest an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/attest")

    # PUT /v1/devices/id/{id}/activate
    def activate_edge_node(self, id: str) -> Any:
        """Activate an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/activate")

    # PUT /v1/devices/id/{id}/apply
    def apply_edge_node_config(self, id: str) -> Any:
        """Apply configuration to an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/apply")

    # GET /v1/devices/id/{id}/attestation
    def get_edge_node_attestation(self, id: str) -> Any:
        """Get attestation status for an edge node."""
        return self.c.get(f"/v1/devices/id/{id}/attestation")

    # PUT /v1/devices/id/{id}/baseos/upgrade/retry
    def update_edge_node_base_os_retry(self, id: str, body: dict) -> Any:
        """Retry base-OS update on an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/baseos/upgrade/retry", body=body)

    # PUT /v1/devices/id/{id}/deactivate
    def deactivate_edge_node(self, id: str) -> Any:
        """Deactivate / offboard an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/deactivate")

    # PUT /v1/devices/id/{id}/debug/enable
    def enable_edge_node_debug(self, id: str) -> Any:
        """Enable debug mode on an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/debug/enable")

    # PUT /v1/devices/id/{id}/debug/disable
    def disable_edge_node_debug(self, id: str) -> Any:
        """Disable debug mode on an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/debug/disable")

    # PUT /v1/devices/id/{id}/edgeview/enable
    def enable_edge_node_edgeview(self, id: str, body: dict | None = None) -> Any:
        """Enable edge-view on an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/edgeview/enable", body=body)

    # PUT /v1/devices/id/{id}/edgeview/disable
    def disable_edge_node_edgeview(self, id: str) -> Any:
        """Disable edge-view on an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/edgeview/disable")

    # GET /v1/devices/id/{id}/edgeview/clientscript
    def get_edge_node_edgeview_clientscript(self, id: str) -> Any:
        """Get edge-view client script for a node."""
        return self.c.get(f"/v1/devices/id/{id}/edgeview/clientscript")

    # PUT /v1/devices/id/{id}/offboard
    def offboard_edge_node(self, id: str) -> Any:
        """Offboard an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/offboard")

    # GET /v1/devices/id/{id}/onboarding
    def get_edge_node_onboarding(self, id: str) -> Any:
        """Get onboarding status for an edge node."""
        return self.c.get(f"/v1/devices/id/{id}/onboarding")

    # PUT /v1/devices/id/{id}/preparepoweroff
    def prepare_edge_node_poweroff(self, id: str) -> Any:
        """Prepare an edge node for power off."""
        return self.c.put(f"/v1/devices/id/{id}/preparepoweroff")

    # PUT /v1/devices/id/{id}/publish
    def publish_edge_node(self, id: str, body: dict) -> Any:
        """Publish an edge node base OS (UpdateEdgeNodeBaseOS4)."""
        return self.c.put(f"/v1/devices/id/{id}/publish", body=body)

    # PUT /v1/devices/id/{id}/reboot
    def reboot_edge_node(self, id: str) -> Any:
        """Reboot an edge node."""
        return self.c.put(f"/v1/devices/id/{id}/reboot")

    # GET /v1/devices/id/{id}/suimage
    def get_edge_node_single_use_eve_image(self, id: str) -> Any:
        """Get single-use EVE image details for an edge node."""
        return self.c.get(f"/v1/devices/id/{id}/suimage")

    # POST /v1/devices/id/{id}/suimage
    def create_edge_node_single_use_eve_image(self, id: str, body: dict) -> Any:
        """Create a single-use EVE image for an edge node."""
        return self.c.post(f"/v1/devices/id/{id}/suimage", body=body)

    # GET /v1/devices/id/{id}/suimage/link
    def get_edge_node_single_use_eve_image_download_link(self, id: str) -> Any:
        """Get download link for single-use EVE image."""
        return self.c.get(f"/v1/devices/id/{id}/suimage/link")

    # PUT /v1/devices/id/{id}/unpublish
    def unpublish_edge_node(self, id: str) -> Any:
        """Unpublish edge node base OS (UpdateEdgeNodeBaseOS3)."""
        return self.c.put(f"/v1/devices/id/{id}/unpublish")

    # GET /v1/devices/name/{name}
    def get_edge_node_by_name(self, name: str) -> Any:
        """Get edge node configuration by name."""
        return self.c.get(f"/v1/devices/name/{name}")

    # GET /v1/devices/serial/{serialno}
    def get_edge_node_by_serial(self, serialno: str) -> Any:
        """Get edge node configuration by serial number."""
        return self.c.get(f"/v1/devices/serial/{serialno}")

    # GET /v1/devices/interfaces/tags
    def get_device_interface_tags(self) -> Any:
        """Get all device interface tags."""
        return self.c.get("/v1/devices/interfaces/tags")

    # GET /v1/devices/tags
    def get_device_tags(self) -> Any:
        """Get all device tags."""
        return self.c.get("/v1/devices/tags")

    # ======================================================================
    # EDGE NODE STATUS
    # ======================================================================

    # GET /v1/devices/status
    def query_edge_node_status(self, *, summary: bool | None = None,
                                namePattern: str | None = None,
                                projectName: str | None = None,
                                projectNamePattern: str | None = None,
                                fields: str | None = None,
                                next_pageToken: str | None = None,
                                next_orderBy: str | None = None,
                                next_pageNum: int | None = None,
                                next_pageSize: int | None = None,
                                next_totalPages: int | None = None,
                                runState: str | None = None,
                                clusterName: str | None = None,
                                load: str | None = None,
                                **kw: Any) -> Any:
        """Query edge node status list."""
        q = {"summary": summary, "namePattern": namePattern,
             "projectName": projectName, "projectNamePattern": projectNamePattern,
             "fields": fields, "next.pageToken": next_pageToken,
             "next.orderBy": next_orderBy, "next.pageNum": next_pageNum,
             "next.pageSize": next_pageSize, "next.totalPages": next_totalPages,
             "runState": runState, "clusterName": clusterName, "load": load}
        return self.c.get("/v1/devices/status", query=_qp(q))

    # GET /v1/devices/status-config
    def get_device_status_config(self, **kw: Any) -> Any:
        """Query edge node status with config."""
        return self.c.get("/v1/devices/status-config", query=_qp(kw))

    # GET /v1/devices/status/locations
    def get_device_status_location(self, **kw: Any) -> Any:
        """Get device status locations."""
        return self.c.get("/v1/devices/status/locations", query=_qp(kw))

    # GET /v1/devices/id/{id}/status
    def get_edge_node_status(self, id: str) -> Any:
        """Get edge node status by ID."""
        return self.c.get(f"/v1/devices/id/{id}/status")

    # GET /v1/devices/id/{id}/status/edgeview
    def get_edge_node_edgeview_status(self, id: str) -> Any:
        """Get edge-view status for a node by ID."""
        return self.c.get(f"/v1/devices/id/{id}/status/edgeview")

    # GET /v1/devices/id/{id}/status/info
    def get_edge_node_info(self, id: str) -> Any:
        """Get edge node hardware/software info by ID."""
        return self.c.get(f"/v1/devices/id/{id}/status/info")

    # GET /v1/devices/id/{id}/status/metrics/raw
    def get_edge_node_raw_status(self, id: str) -> Any:
        """Get raw metrics status for a node by ID."""
        return self.c.get(f"/v1/devices/id/{id}/status/metrics/raw")

    # GET /v1/devices/name/{name}/status
    def get_edge_node_status_by_name(self, name: str) -> Any:
        """Get edge node status by name."""
        return self.c.get(f"/v1/devices/name/{name}/status")

    # GET /v1/devices/name/{name}/status/edgeview
    def get_edge_node_edgeview_status_by_name(self, name: str) -> Any:
        """Get edge-view status for a node by name."""
        return self.c.get(f"/v1/devices/name/{name}/status/edgeview")

    # GET /v1/devices/name/{name}/status/info
    def get_edge_node_info_by_name(self, name: str) -> Any:
        """Get edge node info by name."""
        return self.c.get(f"/v1/devices/name/{name}/status/info")

    # GET /v1/devices/name/{name}/status/metrics/raw
    def get_edge_node_raw_status_by_name(self, name: str) -> Any:
        """Get raw metrics for a node by name."""
        return self.c.get(f"/v1/devices/name/{name}/status/metrics/raw")

    # ======================================================================
    # EDGE NODE EVENTS & METRICS
    # ======================================================================

    # GET /v1/devices/id/{objid}/events
    def get_edge_node_events(self, objid: str, **kw: Any) -> Any:
        """Get events for an edge node by ID."""
        return self.c.get(f"/v1/devices/id/{objid}/events", query=_qp(kw))

    # GET /v1/devices/name/{objname}/events
    def get_edge_node_events_by_name(self, objname: str, **kw: Any) -> Any:
        """Get events for an edge node by name."""
        return self.c.get(f"/v1/devices/name/{objname}/events", query=_qp(kw))

    # GET /v1/devices/id/{objid}/timeSeries/{mType}
    def get_edge_node_resource_metrics_by_id(self, objid: str, mType: str,
                                              **kw: Any) -> Any:
        """Get resource metrics time-series for a node by ID."""
        return self.c.get(f"/v1/devices/id/{objid}/timeSeries/{mType}", query=_qp(kw))

    # GET /v1/devices/name/{objname}/timeSeries/{mType}
    def get_edge_node_resource_metrics_by_name(self, objname: str, mType: str,
                                                **kw: Any) -> Any:
        """Get resource metrics time-series for a node by name."""
        return self.c.get(f"/v1/devices/name/{objname}/timeSeries/{mType}", query=_qp(kw))

    # ======================================================================
    # HARDWARE MODELS (SYS MODELS)
    # ======================================================================

    # GET /v1/sysmodels
    def query_hardware_models(self, **kw: Any) -> Any:
        """Query all hardware models."""
        return self.c.get("/v1/sysmodels", query=_qp(kw))

    # POST /v1/sysmodels
    def create_hardware_model(self, body: dict) -> Any:
        """Create a hardware model."""
        return self.c.post("/v1/sysmodels", body=body)

    # GET /v1/sysmodels/id/{id}
    def get_hardware_model(self, id: str) -> Any:
        """Get hardware model by ID."""
        return self.c.get(f"/v1/sysmodels/id/{id}")

    # PUT /v1/sysmodels/id/{id}
    def update_hardware_model(self, id: str, body: dict) -> Any:
        """Update a hardware model."""
        return self.c.put(f"/v1/sysmodels/id/{id}", body=body)

    # DELETE /v1/sysmodels/id/{id}
    def delete_hardware_model(self, id: str) -> Any:
        """Delete a hardware model."""
        return self.c.delete(f"/v1/sysmodels/id/{id}")

    # PUT /v1/sysmodels/id/{id}/import
    def import_hardware_model(self, id: str) -> Any:
        """Import a global hardware model into the enterprise."""
        return self.c.put(f"/v1/sysmodels/id/{id}/import")

    # GET /v1/sysmodels/name/{name}
    def get_hardware_model_by_name(self, name: str) -> Any:
        """Get hardware model by name."""
        return self.c.get(f"/v1/sysmodels/name/{name}")

    # GET /v1/sysmodels/global
    def query_global_hardware_models(self, **kw: Any) -> Any:
        """Query global (shared) hardware models."""
        return self.c.get("/v1/sysmodels/global", query=_qp(kw))

    # GET /v1/sysmodels/global/id/{id}
    def get_global_hardware_model(self, id: str) -> Any:
        """Get a global hardware model by ID."""
        return self.c.get(f"/v1/sysmodels/global/id/{id}")

    # GET /v1/sysmodels/global/name/{name}
    def get_global_hardware_model_by_name(self, name: str) -> Any:
        """Get a global hardware model by name."""
        return self.c.get(f"/v1/sysmodels/global/name/{name}")

    # ======================================================================
    # PCR TEMPLATES
    # ======================================================================

    # GET /v1/sysmodels/id/{id}/pcrtemplates
    def get_pcr_templates(self, id: str) -> Any:
        """Get PCR templates for a hardware model."""
        return self.c.get(f"/v1/sysmodels/id/{id}/pcrtemplates")

    # POST /v1/sysmodels/id/{id}/pcrtemplates
    def create_pcr_templates(self, id: str, body: dict) -> Any:
        """Create PCR templates for a hardware model."""
        return self.c.post(f"/v1/sysmodels/id/{id}/pcrtemplates", body=body)

    # GET /v1/sysmodels/id/{modelId}/pcrtemplates/name/{name}
    def get_pcr_template_by_name(self, modelId: str, name: str) -> Any:
        """Get a specific PCR template by model ID and name."""
        return self.c.get(f"/v1/sysmodels/id/{modelId}/pcrtemplates/name/{name}")

    # PUT /v1/pcrtemplate/id/{id}
    def update_pcr_template(self, id: str, body: dict) -> Any:
        """Update a PCR template."""
        return self.c.put(f"/v1/pcrtemplate/id/{id}", body=body)

    # GET /v1/pcrtemplates/id/{id}
    def get_pcr_template_by_id(self, id: str) -> Any:
        """Get a PCR template by its own ID."""
        return self.c.get(f"/v1/pcrtemplates/id/{id}")

    # DELETE /v1/pcrtemplates/id/{id}
    def delete_pcr_template(self, id: str) -> Any:
        """Delete a PCR template (HardwareModel_DeleteEdgeNode)."""
        return self.c.delete(f"/v1/pcrtemplates/id/{id}")

    # ======================================================================
    # PROJECTS / RESOURCE GROUPS
    # ======================================================================

    # GET /v1/projects
    def query_projects(self, **kw: Any) -> Any:
        """Query all projects / resource groups."""
        return self.c.get("/v1/projects", query=_qp(kw))

    # POST /v1/projects
    def create_project(self, body: dict) -> Any:
        """Create a new project / resource group."""
        return self.c.post("/v1/projects", body=body)

    # GET /v1/projects/id/{id}
    def get_project(self, id: str) -> Any:
        """Get project by ID."""
        return self.c.get(f"/v1/projects/id/{id}")

    # PUT /v1/projects/id/{id}
    def update_project(self, id: str, body: dict) -> Any:
        """Update a project."""
        return self.c.put(f"/v1/projects/id/{id}", body=body)

    # DELETE /v1/projects/id/{id}
    def delete_project(self, id: str) -> Any:
        """Delete a project."""
        return self.c.delete(f"/v1/projects/id/{id}")

    # GET /v1/projects/name/{name}
    def get_project_by_name(self, name: str) -> Any:
        """Get project by name."""
        return self.c.get(f"/v1/projects/name/{name}")

    # GET /v1/projects/tags
    def get_project_tags(self) -> Any:
        """Get all project tags."""
        return self.c.get("/v1/projects/tags")

    # -- Project status -----------------------------------------------------

    # GET /v1/projects/status
    def query_project_status(self, **kw: Any) -> Any:
        """Query project status list."""
        return self.c.get("/v1/projects/status", query=_qp(kw))

    # GET /v1/projects/status-config
    def query_project_status_config(self, **kw: Any) -> Any:
        """Query project status with config."""
        return self.c.get("/v1/projects/status-config", query=_qp(kw))

    # GET /v1/projects/id/{id}/status
    def get_project_status_by_id(self, id: str) -> Any:
        """Get project status by ID."""
        return self.c.get(f"/v1/projects/id/{id}/status")

    # GET /v1/projects/name/{name}/status
    def get_project_status_by_name(self, name: str) -> Any:
        """Get project status by name."""
        return self.c.get(f"/v1/projects/name/{name}/status")

    # -- Project events & metrics -------------------------------------------

    # GET /v1/projects/id/{objid}/events
    def get_project_events(self, objid: str, **kw: Any) -> Any:
        """Get events for a project by ID."""
        return self.c.get(f"/v1/projects/id/{objid}/events", query=_qp(kw))

    # GET /v1/projects/name/{objname}/events
    def get_project_events_by_name(self, objname: str, **kw: Any) -> Any:
        """Get events for a project by name."""
        return self.c.get(f"/v1/projects/name/{objname}/events", query=_qp(kw))

    # GET /v1/projects/id/{objid}/timeSeries/{mType}
    def get_project_resource_metrics_by_id(self, objid: str, mType: str,
                                            **kw: Any) -> Any:
        """Get resource metrics for a project by ID."""
        return self.c.get(f"/v1/projects/id/{objid}/timeSeries/{mType}", query=_qp(kw))

    # GET /v1/projects/name/{objname}/timeSeries/{mType}
    def get_project_resource_metrics_by_name(self, objname: str, mType: str,
                                              **kw: Any) -> Any:
        """Get resource metrics for a project by name."""
        return self.c.get(f"/v1/projects/name/{objname}/timeSeries/{mType}", query=_qp(kw))

    # ======================================================================
    # PROJECTS V2 (Resource Group V2 / Deployments)
    # ======================================================================

    # POST /v2/projects
    def create_project_v2(self, body: dict) -> Any:
        """Create a project using V2 API."""
        return self.c.post("/v2/projects", body=body)

    # GET /v2/projects/id/{projectId}/deployments
    def get_deployments_by_project_id(self, projectId: str) -> Any:
        """List deployments for a project (v2)."""
        return self.c.get(f"/v2/projects/id/{projectId}/deployments")

    # POST /v2/projects/id/{projectId}/deployments
    def create_deployment(self, projectId: str, body: dict) -> Any:
        """Create a deployment in a project (v2)."""
        return self.c.post(f"/v2/projects/id/{projectId}/deployments", body=body)

    # DELETE /v2/projects/id/{projectId}/deployments
    def delete_all_deployments(self, projectId: str) -> Any:
        """Delete all deployments for a project (v2)."""
        return self.c.delete(f"/v2/projects/id/{projectId}/deployments")

    # GET /v2/projects/id/{projectId}/deployments/id/{id}
    def get_deployment_by_id(self, projectId: str, id: str) -> Any:
        """Get a specific deployment by project and deployment ID (v2)."""
        return self.c.get(f"/v2/projects/id/{projectId}/deployments/id/{id}")

    # PUT /v2/projects/id/{projectId}/deployments/id/{id}
    def update_deployment(self, projectId: str, id: str, body: dict) -> Any:
        """Update a deployment (v2)."""
        return self.c.put(f"/v2/projects/id/{projectId}/deployments/id/{id}", body=body)

    # DELETE /v2/projects/id/{projectId}/deployments/id/{id}
    def delete_deployment(self, projectId: str, id: str) -> Any:
        """Delete a specific deployment (v2)."""
        return self.c.delete(f"/v2/projects/id/{projectId}/deployments/id/{id}")
```

### scripts/orchestration_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Orchestration Service — 37 endpoints

Covers cluster instances (CRUD, lifecycle, kubeconfig), data streams,
third-party plugins, Azure deployments, and API usage tracking.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import OrchestrationServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class OrchestrationService:
    """Orchestration Service — cluster instances, data streams, plugins."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # CLUSTER INSTANCES
    # ======================================================================

    def query_cluster_instances(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances"""
        return self.c.get("/v1/cluster/instances", query=_qp(kw))

    def create_cluster_instance(self, body: dict) -> Any:
        """POST /v1/cluster/instances"""
        return self.c.post("/v1/cluster/instances", body=body)

    def get_cluster_instance(self, id: str) -> Any:
        """GET /v1/cluster/instances/id/{id}"""
        return self.c.get(f"/v1/cluster/instances/id/{id}")

    def update_cluster_instance(self, id: str, body: dict) -> Any:
        """PUT /v1/cluster/instances/id/{id}"""
        return self.c.put(f"/v1/cluster/instances/id/{id}", body=body)

    def delete_cluster_instance(self, id: str) -> Any:
        """DELETE /v1/cluster/instances/id/{id}"""
        return self.c.delete(f"/v1/cluster/instances/id/{id}")

    def activate_cluster_instance(self, id: str) -> Any:
        """PUT /v1/cluster/instances/id/{id}/activate"""
        return self.c.put(f"/v1/cluster/instances/id/{id}/activate")

    def deactivate_cluster_instance(self, id: str) -> Any:
        """PUT /v1/cluster/instances/id/{id}/deactivate"""
        return self.c.put(f"/v1/cluster/instances/id/{id}/deactivate")

    def refresh_cluster_instance(self, id: str) -> Any:
        """PUT /v1/cluster/instances/id/{id}/refresh"""
        return self.c.put(f"/v1/cluster/instances/id/{id}/refresh")

    def refresh_purge_cluster_instance(self, id: str) -> Any:
        """PUT /v1/cluster/instances/id/{id}/refresh/purge"""
        return self.c.put(f"/v1/cluster/instances/id/{id}/refresh/purge")

    def restart_cluster_instance(self, id: str) -> Any:
        """PUT /v1/cluster/instances/id/{id}/restart"""
        return self.c.put(f"/v1/cluster/instances/id/{id}/restart")

    def get_cluster_instance_by_name(self, name: str) -> Any:
        """GET /v1/cluster/instances/name/{name}"""
        return self.c.get(f"/v1/cluster/instances/name/{name}")

    # -- Cluster instance status --------------------------------------------

    def query_cluster_instance_status(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances/status"""
        return self.c.get("/v1/cluster/instances/status", query=_qp(kw))

    def query_cluster_instance_status_config(self, **kw: Any) -> Any:
        """GET /v1/cluster/instances/status-config"""
        return self.c.get("/v1/cluster/instances/status-config", query=_qp(kw))

    def get_cluster_instance_status(self, id: str) -> Any:
        """GET /v1/cluster/instances/id/{id}/status"""
        return self.c.get(f"/v1/cluster/instances/id/{id}/status")

    def get_cluster_instance_status_by_name(self, name: str) -> Any:
        """GET /v1/cluster/instances/name/{name}/status"""
        return self.c.get(f"/v1/cluster/instances/name/{name}/status")

    # -- Cluster instance kubeconfig ----------------------------------------

    def get_cluster_instance_kubeconfig_by_id(self, id: str) -> Any:
        """GET /v1/cluster/instances/id/{id}/status/kubeconfig"""
        return self.c.get(f"/v1/cluster/instances/id/{id}/status/kubeconfig")

    def download_cluster_instance_kubeconfig_by_id(self, id: str) -> Any:
        """GET /v1/cluster/instances/id/{id}/status/kubeconfig/download"""
        return self.c.get(f"/v1/cluster/instances/id/{id}/status/kubeconfig/download")

    def get_cluster_instance_kubeconfig_by_name(self, name: str) -> Any:
        """GET /v1/cluster/instances/name/{name}/status/kubeconfig"""
        return self.c.get(f"/v1/cluster/instances/name/{name}/status/kubeconfig")

    def download_cluster_instance_kubeconfig_by_name(self, name: str) -> Any:
        """GET /v1/cluster/instances/name/{name}/status/kubeconfig/download"""
        return self.c.get(f"/v1/cluster/instances/name/{name}/status/kubeconfig/download")

    # -- Cluster instance events & tags -------------------------------------

    def get_cluster_instance_events(self, objid: str, **kw: Any) -> Any:
        """GET /v1/cluster/instances/id/{objid}/events"""
        return self.c.get(f"/v1/cluster/instances/id/{objid}/events", query=_qp(kw))

    def get_cluster_instance_events_by_name(self, objname: str, **kw: Any) -> Any:
        """GET /v1/cluster/instances/name/{objname}/events"""
        return self.c.get(f"/v1/cluster/instances/name/{objname}/events", query=_qp(kw))

    def get_cluster_instance_tags(self) -> Any:
        """GET /v1/cluster/instances/tags"""
        return self.c.get("/v1/cluster/instances/tags")

    # ======================================================================
    # DATA STREAMS
    # ======================================================================

    def query_data_streams(self, **kw: Any) -> Any:
        """GET /v1/datastreams"""
        return self.c.get("/v1/datastreams", query=_qp(kw))

    def create_data_stream(self, body: dict) -> Any:
        """POST /v1/datastreams"""
        return self.c.post("/v1/datastreams", body=body)

    def get_data_stream_by_id(self, id: str) -> Any:
        """GET /v1/datastreams/id/{id}"""
        return self.c.get(f"/v1/datastreams/id/{id}")

    def update_data_stream(self, id: str, body: dict) -> Any:
        """PUT /v1/datastreams/id/{id}"""
        return self.c.put(f"/v1/datastreams/id/{id}", body=body)

    def delete_data_stream(self, id: str) -> Any:
        """DELETE /v1/datastreams/id/{id}"""
        return self.c.delete(f"/v1/datastreams/id/{id}")

    def get_data_stream_by_name(self, name: str) -> Any:
        """GET /v1/datastreams/name/{name}"""
        return self.c.get(f"/v1/datastreams/name/{name}")

    # ======================================================================
    # THIRD-PARTY PLUGINS
    # ======================================================================

    def query_plugins(self, **kw: Any) -> Any:
        """GET /v1/plugins"""
        return self.c.get("/v1/plugins", query=_qp(kw))

    def create_plugin(self, body: dict) -> Any:
        """POST /v1/plugins"""
        return self.c.post("/v1/plugins", body=body)

    def get_plugin_by_id(self, id: str) -> Any:
        """GET /v1/plugins/id/{id}"""
        return self.c.get(f"/v1/plugins/id/{id}")

    def update_plugin(self, id: str, body: dict) -> Any:
        """PUT /v1/plugins/id/{id}"""
        return self.c.put(f"/v1/plugins/id/{id}", body=body)

    def delete_plugin(self, id: str) -> Any:
        """DELETE /v1/plugins/id/{id}"""
        return self.c.delete(f"/v1/plugins/id/{id}")

    def get_plugin_by_name(self, name: str) -> Any:
        """GET /v1/plugins/name/{name}"""
        return self.c.get(f"/v1/plugins/name/{name}")

    # ======================================================================
    # AZURE DEPLOYMENTS
    # ======================================================================

    def delete_azure_deployment_policy(self, policyId: str) -> Any:
        """DELETE /v1/azure/deployment/policyid/{policyId}"""
        return self.c.delete(f"/v1/azure/deployment/policyid/{policyId}")

    def get_azure_module_policy(self, modulePolicyId: str) -> Any:
        """GET /v1/azure/edgedevice/modulepolicyid/{modulePolicyId}"""
        return self.c.get(f"/v1/azure/edgedevice/modulepolicyid/{modulePolicyId}")

    # ======================================================================
    # API USAGE TRACKING
    # ======================================================================

    def query_api_usage(self, **kw: Any) -> Any:
        """GET /v1/apiusage"""
        return self.c.get("/v1/apiusage", query=_qp(kw))
```

### scripts/storage_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA Storage Service — 40 endpoints

Covers patch envelopes, deployment attestation policies, and deployment
policies (CRUD, status, runtime config).
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import StorageServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class StorageService:
    """Storage Service — patch envelopes, attestation, deployment policies."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # PATCH ENVELOPES
    # ======================================================================

    # GET /v1/patches
    def query_patch_envelopes(self, **kw: Any) -> Any:
        """Query patch envelopes."""
        return self.c.get("/v1/patches", query=_qp(kw))

    # POST /v1/patches
    def create_patch_envelope(self, body: dict) -> Any:
        """Create a patch envelope."""
        return self.c.post("/v1/patches", body=body)

    # GET /v1/patches/id/{id}
    def get_patch_envelope(self, id: str) -> Any:
        """Get patch envelope by ID."""
        return self.c.get(f"/v1/patches/id/{id}")

    # PUT /v1/patches/id/{id}
    def update_patch_envelope(self, id: str, body: dict) -> Any:
        """Update a patch envelope."""
        return self.c.put(f"/v1/patches/id/{id}", body=body)

    # DELETE /v1/patches/id/{id}
    def delete_patch_envelope(self, id: str) -> Any:
        """Delete a patch envelope."""
        return self.c.delete(f"/v1/patches/id/{id}")

    # GET /v1/patches/name/{name}
    def get_patch_envelope_by_name(self, name: str) -> Any:
        """Get patch envelope by name."""
        return self.c.get(f"/v1/patches/name/{name}")

    # -- Patch envelope status ----------------------------------------------

    # GET /v1/patches/status
    def query_patch_envelope_status(self, **kw: Any) -> Any:
        """Query patch envelope status list."""
        return self.c.get("/v1/patches/status", query=_qp(kw))

    # GET /v1/patches/status-config
    def query_patch_envelope_status_config(self, **kw: Any) -> Any:
        """Query patch envelope status with config."""
        return self.c.get("/v1/patches/status-config", query=_qp(kw))

    # GET /v1/patches/id/{id}/status
    def get_patch_envelope_status(self, id: str) -> Any:
        """Get patch envelope status by ID."""
        return self.c.get(f"/v1/patches/id/{id}/status")

    # GET /v1/patches/name/{name}/status
    def get_patch_envelope_status_by_name(self, name: str) -> Any:
        """Get patch envelope status by name."""
        return self.c.get(f"/v1/patches/name/{name}/status")

    # -- Patch envelope events & policies -----------------------------------

    # GET /v1/patches/id/{objid}/events
    def get_patch_envelope_events(self, objid: str, **kw: Any) -> Any:
        """Get events for a patch envelope by ID."""
        return self.c.get(f"/v1/patches/id/{objid}/events", query=_qp(kw))

    # GET /v1/patches/name/{objname}/events
    def get_patch_envelope_events_by_name(self, objname: str, **kw: Any) -> Any:
        """Get events for a patch envelope by name."""
        return self.c.get(f"/v1/patches/name/{objname}/events", query=_qp(kw))

    # GET /v1/patches/referenceupdate/id/{referenceUpdateId}
    def get_patch_reference_update(self, referenceUpdateId: str) -> Any:
        """Get patch reference update by ID."""
        return self.c.get(f"/v1/patches/referenceupdate/id/{referenceUpdateId}")

    # ======================================================================
    # DEPLOYMENT ATTESTATION POLICIES
    # ======================================================================

    # GET /v1/attestation/policies
    def query_attestation_policies(self, **kw: Any) -> Any:
        """Query deployment attestation policies."""
        return self.c.get("/v1/attestation/policies", query=_qp(kw))

    # POST /v1/attestation/policies
    def create_attestation_policy(self, body: dict) -> Any:
        """Create a deployment attestation policy."""
        return self.c.post("/v1/attestation/policies", body=body)

    # GET /v1/attestation/policies/id/{id}
    def get_attestation_policy(self, id: str) -> Any:
        """Get attestation policy by ID."""
        return self.c.get(f"/v1/attestation/policies/id/{id}")

    # PUT /v1/attestation/policies/id/{id}
    def update_attestation_policy(self, id: str, body: dict) -> Any:
        """Update an attestation policy."""
        return self.c.put(f"/v1/attestation/policies/id/{id}", body=body)

    # DELETE /v1/attestation/policies/id/{id}
    def delete_attestation_policy(self, id: str) -> Any:
        """Delete an attestation policy."""
        return self.c.delete(f"/v1/attestation/policies/id/{id}")

    # GET /v1/attestation/policies/name/{name}
    def get_attestation_policy_by_name(self, name: str) -> Any:
        """Get attestation policy by name."""
        return self.c.get(f"/v1/attestation/policies/name/{name}")

    # -- Attestation policy status ------------------------------------------

    # GET /v1/attestation/policies/status
    def query_attestation_policy_status(self, **kw: Any) -> Any:
        """Query attestation policy status list."""
        return self.c.get("/v1/attestation/policies/status", query=_qp(kw))

    # GET /v1/attestation/policies/status-config
    def query_attestation_policy_status_config(self, **kw: Any) -> Any:
        """Query attestation policy status with config."""
        return self.c.get("/v1/attestation/policies/status-config", query=_qp(kw))

    # GET /v1/attestation/policies/id/{id}/status
    def get_attestation_policy_status(self, id: str) -> Any:
        """Get attestation policy status by ID."""
        return self.c.get(f"/v1/attestation/policies/id/{id}/status")

    # GET /v1/attestation/policies/name/{name}/status
    def get_attestation_policy_status_by_name(self, name: str) -> Any:
        """Get attestation policy status by name."""
        return self.c.get(f"/v1/attestation/policies/name/{name}/status")

    # ======================================================================
    # DEPLOYMENT POLICIES
    # ======================================================================

    # GET /v1/deployment/policies
    def query_deployment_policies(self, **kw: Any) -> Any:
        """Query deployment policies."""
        return self.c.get("/v1/deployment/policies", query=_qp(kw))

    # POST /v1/deployment/policies
    def create_deployment_policy(self, body: dict) -> Any:
        """Create a deployment policy."""
        return self.c.post("/v1/deployment/policies", body=body)

    # GET /v1/deployment/policies/id/{id}
    def get_deployment_policy(self, id: str) -> Any:
        """Get deployment policy by ID."""
        return self.c.get(f"/v1/deployment/policies/id/{id}")

    # PUT /v1/deployment/policies/id/{id}
    def update_deployment_policy(self, id: str, body: dict) -> Any:
        """Update a deployment policy."""
        return self.c.put(f"/v1/deployment/policies/id/{id}", body=body)

    # DELETE /v1/deployment/policies/id/{id}
    def delete_deployment_policy(self, id: str) -> Any:
        """Delete a deployment policy."""
        return self.c.delete(f"/v1/deployment/policies/id/{id}")

    # GET /v1/deployment/policies/name/{name}
    def get_deployment_policy_by_name(self, name: str) -> Any:
        """Get deployment policy by name."""
        return self.c.get(f"/v1/deployment/policies/name/{name}")

    # -- Deployment policy status -------------------------------------------

    # GET /v1/deployment/policies/status
    def query_deployment_policy_status(self, **kw: Any) -> Any:
        """Query deployment policy status list."""
        return self.c.get("/v1/deployment/policies/status", query=_qp(kw))

    # GET /v1/deployment/policies/status-config
    def query_deployment_policy_status_config(self, **kw: Any) -> Any:
        """Query deployment policy status with config."""
        return self.c.get("/v1/deployment/policies/status-config", query=_qp(kw))

    # GET /v1/deployment/policies/id/{id}/status
    def get_deployment_policy_status(self, id: str) -> Any:
        """Get deployment policy status by ID."""
        return self.c.get(f"/v1/deployment/policies/id/{id}/status")

    # GET /v1/deployment/policies/name/{name}/status
    def get_deployment_policy_status_by_name(self, name: str) -> Any:
        """Get deployment policy status by name."""
        return self.c.get(f"/v1/deployment/policies/name/{name}/status")
```

### scripts/user_service.py

```python
#!/usr/bin/env python3
"""
ZEDEDA User / IAM Service — 67 endpoints

Covers identity and access management: users, roles, realms, auth profiles,
credentials, enterprises, sessions/tokens, login/logout flows, entitlements,
cloud policies, and enterprise reports.
"""

from __future__ import annotations
from typing import Any
from .client import ZededaClient
from .errors import UserServiceError


def _qp(d: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in d.items() if v is not None and k != "self"}


class UserService:
    """User / IAM Service."""

    def __init__(self, client: ZededaClient):
        self.c = client

    # ======================================================================
    # AUTH PROFILES
    # ======================================================================

    def query_auth_profiles(self, **kw: Any) -> Any:
        """GET /v1/authorization/profiles — Query auth profiles."""
        return self.c.get("/v1/authorization/profiles", query=_qp(kw))

    def create_auth_profile(self, body: dict) -> Any:
        """POST /v1/authorization/profiles — Create auth profile."""
        return self.c.post("/v1/authorization/profiles", body=body)

    def get_auth_profile(self, id: str) -> Any:
        """GET /v1/authorization/profiles/id/{id}"""
        return self.c.get(f"/v1/authorization/profiles/id/{id}")

    def update_auth_profile(self, id: str, body: dict) -> Any:
        """PUT /v1/authorization/profiles/id/{id}"""
        return self.c.put(f"/v1/authorization/profiles/id/{id}", body=body)

    def delete_auth_profile(self, id: str) -> Any:
        """DELETE /v1/authorization/profiles/id/{id}"""
        return self.c.delete(f"/v1/authorization/profiles/id/{id}")

    def get_auth_profile_by_name(self, name: str) -> Any:
        """GET /v1/authorization/profiles/name/{name}"""
        return self.c.get(f"/v1/authorization/profiles/name/{name}")

    # ======================================================================
    # CLOUD POLICIES
    # ======================================================================

    def query_doc_policies(self, **kw: Any) -> Any:
        """GET /v1/cloud/policies — Query document policies."""
        return self.c.get("/v1/cloud/policies", query=_qp(kw))

    def create_doc_policy(self, body: dict) -> Any:
        """POST /v1/cloud/policies — Create document policy."""
        return self.c.post("/v1/cloud/policies", body=body)

    def get_doc_policy(self, id: str) -> Any:
        """GET /v1/cloud/policies/id/{id}"""
        return self.c.get(f"/v1/cloud/policies/id/{id}")

    def delete_doc_policy(self, id: str) -> Any:
        """DELETE /v1/cloud/policies/id/{id}"""
        return self.c.delete(f"/v1/cloud/policies/id/{id}")

    def update_doc_policy_latest(self, body: dict) -> Any:
        """PUT /v1/cloud/policies/latest — Update latest document policy."""
        return self.c.put("/v1/cloud/policies/latest", body=body)

    # ======================================================================
    # CREDENTIALS
    # ======================================================================

    def create_credential(self, body: dict) -> Any:
        """POST /v1/credentials — Create credential."""
        return self.c.post("/v1/credentials", body=body)

    def update_credential(self, body: dict) -> Any:
        """PUT /v1/credentials — Update credential."""
        return self.c.put("/v1/credentials", body=body)

    def delete_credential(self, id: str) -> Any:
        """DELETE /v1/credentials/id/{id}"""
        return self.c.delete(f"/v1/credentials/id/{id}")

    def update_credential_self(self, body: dict) -> Any:
        """PUT /v1/credentials/self — Update own credential."""
        return self.c.put("/v1/credentials/self", body=body)

    # ======================================================================
    # ENTERPRISES
    # ======================================================================

    def query_enterprises(self, **kw: Any) -> Any:
        """GET /v1/enterprises — Query enterprises."""
        return self.c.get("/v1/enterprises", query=_qp(kw))

    def create_enterprise(self, body: dict) -> Any:
        """POST /v1/enterprises — Create enterprise."""
        return self.c.post("/v1/enterprises", body=body)

    def get_enterprise(self, id: str) -> Any:
        """GET /v1/enterprises/id/{id}"""
        return self.c.get(f"/v1/enterprises/id/{id}")

    def update_enterprise_by_id(self, id: str, body: dict) -> Any:
        """PUT /v1/enterprises/id/{id} (UpdateEnterprise2)"""
        return self.c.put(f"/v1/enterprises/id/{id}", body=body)

    def delete_enterprise(self, id: str) -> Any:
        """DELETE /v1/enterprises/id/{id}"""
        return self.c.delete(f"/v1/enterprises/id/{id}")

    def get_enterprise_by_name(self, name: str) -> Any:
        """GET /v1/enterprises/name/{name}"""
        return self.c.get(f"/v1/enterprises/name/{name}")

    def get_enterprise_self(self) -> Any:
        """GET /v1/enterprises/self — Get own enterprise."""
        return self.c.get("/v1/enterprises/self")

    def update_enterprise_self(self, body: dict) -> Any:
        """PUT /v1/enterprises/self — Update own enterprise."""
        return self.c.put("/v1/enterprises/self", body=body)

    # ======================================================================
    # ENTITLEMENTS
    # ======================================================================

    def get_enterprise_entitlement_data(self, *, tenantId: str | None = None) -> Any:
        """GET /v1/entitlements"""
        q = {"tenantId": tenantId}
        return self.c.get("/v1/entitlements", query=_qp(q))

    def create_enterprise_entitlement_data(self, body: dict) -> Any:
        """PUT /v1/entitlements"""
        return self.c.put("/v1/entitlements", body=body)

    def get_allowed_enterprises_for_entitlements(self, **kw: Any) -> Any:
        """GET /v1/entitlements/allowedenterprises"""
        return self.c.get("/v1/entitlements/allowedenterprises", query=_qp(kw))

    # ======================================================================
    # LOGIN / LOGOUT
    # ======================================================================

    def login(self, body: dict) -> Any:
        """POST /v1/login — Authenticate user."""
        return self.c.post("/v1/login", body=body)

    def login_external(self, body: dict) -> Any:
        """POST /v1/login/external — External login."""
        return self.c.post("/v1/login/external", body=body)

    def login_forgot_password(self, body: dict) -> Any:
        """POST /v1/login/forgot — Forgot password flow."""
        return self.c.post("/v1/login/forgot", body=body)

    def login_mode(self, body: dict) -> Any:
        """POST /v1/login/mode — Get login mode."""
        return self.c.post("/v1/login/mode", body=body)

    def login_external_oauth2_callback(self, body: dict) -> Any:
        """POST /v1/login/oauth/callback — OAuth2 callback."""
        return self.c.post("/v1/login/oauth/callback", body=body)

    def signup_enterprise(self, body: dict) -> Any:
        """POST /v1/login/signup/enterprise — Sign up enterprise."""
        return self.c.post("/v1/login/signup/enterprise", body=body)

    def signup_user(self, body: dict) -> Any:
        """POST /v1/login/signup/user — Sign up user."""
        return self.c.post("/v1/login/signup/user", body=body)

    def logout(self, body: dict | None = None) -> Any:
        """POST /v1/logout — Logout."""
        return self.c.post("/v1/logout", body=body or {})

    # ======================================================================
    # REALMS
    # ======================================================================

    def query_realms(self, **kw: Any) -> Any:
        """GET /v1/realms — Query realms."""
        return self.c.get("/v1/realms", query=_qp(kw))

    def create_realm(self, body: dict) -> Any:
        """POST /v1/realms — Create realm."""
        return self.c.post("/v1/realms", body=body)

    def get_realm(self, id: str) -> Any:
        """GET /v1/realms/id/{id}"""
        return self.c.get(f"/v1/realms/id/{id}")

    def update_realm(self, id: str, body: dict) -> Any:
        """PUT /v1/realms/id/{id}"""
        return self.c.put(f"/v1/realms/id/{id}", body=body)

    def delete_realm(self, id: str) -> Any:
        """DELETE /v1/realms/id/{id}"""
        return self.c.delete(f"/v1/realms/id/{id}")

    def get_realm_by_name(self, name: str) -> Any:
        """GET /v1/realms/name/{name}"""
        return self.c.get(f"/v1/realms/name/{name}")

    # ======================================================================
    # REPORTS
    # ======================================================================

    def get_allowed_enterprises(self, **kw: Any) -> Any:
        """GET /v1/reports/allowedenterprises"""
        return self.c.get("/v1/reports/allowedenterprises", query=_qp(kw))

    def get_app_instance_report(self, *, tenantId: str | None = None) -> Any:
        """GET /v1/reports/apps/instance"""
        q = {"tenantId": tenantId}
        return self.c.get("/v1/reports/apps/instance", query=_qp(q))

    def get_device_report(self, *, tenantId: str | None = None) -> Any:
        """GET /v1/reports/device"""
        q = {"tenantId": tenantId}
        return self.c.get("/v1/reports/device", query=_qp(q))

    def get_plugin_report(self, *, tenantId: str | None = None) -> Any:
        """GET /v1/reports/plugin"""
        q = {"tenantId": tenantId}
        return self.c.get("/v1/reports/plugin", query=_qp(q))

    def get_project_report(self, *, tenantId: str | None = None) -> Any:
        """GET /v1/reports/project"""
        q = {"tenantId": tenantId}
        return self.c.get("/v1/reports/project", query=_qp(q))

    def get_user_report(self, *, tenantId: str | None = None) -> Any:
        """GET /v1/reports/user"""
        q = {"tenantId": tenantId}
        return self.c.get("/v1/reports/user", query=_qp(q))

    # ======================================================================
    # ROLES
    # ======================================================================

    def query_roles(self, **kw: Any) -> Any:
        """GET /v1/roles — Query roles."""
        return self.c.get("/v1/roles", query=_qp(kw))

    def create_role(self, body: dict) -> Any:
        """POST /v1/roles — Create role."""
        return self.c.post("/v1/roles", body=body)

    def get_role(self, id: str) -> Any:
        """GET /v1/roles/id/{id}"""
        return self.c.get(f"/v1/roles/id/{id}")

    def update_role(self, id: str, body: dict) -> Any:
        """PUT /v1/roles/id/{id}"""
        return self.c.put(f"/v1/roles/id/{id}", body=body)

    def delete_role(self, id: str) -> Any:
        """DELETE /v1/roles/id/{id}"""
        return self.c.delete(f"/v1/roles/id/{id}")

    def get_role_by_name(self, name: str) -> Any:
        """GET /v1/roles/name/{name}"""
        return self.c.get(f"/v1/roles/name/{name}")

    def get_role_self(self) -> Any:
        """GET /v1/roles/self — Get own role."""
        return self.c.get("/v1/roles/self")

    # ======================================================================
    # SESSIONS / TOKENS
    # ======================================================================

    def query_user_sessions(self) -> Any:
        """GET /v1/sessions — Query user sessions."""
        return self.c.get("/v1/sessions")

    def refresh_user_session(self) -> Any:
        """PUT /v1/sessions/refresh — Refresh session."""
        return self.c.put("/v1/sessions/refresh")

    def get_user_session_self(self) -> Any:
        """GET /v1/sessions/self — Get own session."""
        return self.c.get("/v1/sessions/self")

    def get_user_session_by_query_token(self, *, session_token_base64: str | None = None) -> Any:
        """GET /v1/sessions/token — Get session via query param."""
        q = {"sessionToken.base64": session_token_base64}
        return self.c.get("/v1/sessions/token", query=_qp(q))

    def create_user_session_self(self) -> Any:
        """POST /v1/sessions/token/self — Create own session token."""
        return self.c.post("/v1/sessions/token/self")

    def get_user_session(self, session_token_base64: str) -> Any:
        """GET /v1/sessions/token/{sessionToken.base64}"""
        return self.c.get(f"/v1/sessions/token/{session_token_base64}")

    # ======================================================================
    # USERS
    # ======================================================================

    def query_users(self, **kw: Any) -> Any:
        """GET /v1/users — Query users."""
        return self.c.get("/v1/users", query=_qp(kw))

    def create_user(self, body: dict) -> Any:
        """POST /v1/users — Create user."""
        return self.c.post("/v1/users", body=body)

    def get_user(self, id: str) -> Any:
        """GET /v1/users/id/{id}"""
        return self.c.get(f"/v1/users/id/{id}")

    def update_user_by_id(self, id: str, body: dict) -> Any:
        """PUT /v1/users/id/{id} (UpdateUser2)"""
        return self.c.put(f"/v1/users/id/{id}", body=body)

    def delete_user(self, id: str) -> Any:
        """DELETE /v1/users/id/{id}"""
        return self.c.delete(f"/v1/users/id/{id}")

    def get_user_by_name(self, name: str) -> Any:
        """GET /v1/users/name/{name}"""
        return self.c.get(f"/v1/users/name/{name}")

    def get_user_self(self) -> Any:
        """GET /v1/users/self — Get own user profile."""
        return self.c.get("/v1/users/self")

    def update_user_self(self, body: dict) -> Any:
        """PUT /v1/users/self — Update own user profile."""
        return self.c.put("/v1/users/self", body=body)
```

### scripts/zededa.py

```python
#!/usr/bin/env python3
"""
ZEDEDA OpenClaw Skill — CLI Entrypoint

Usage:
    python3 scripts/zededa.py <service> <command> [arguments...]

Examples:
    python3 scripts/zededa.py node list-devices
    python3 scripts/zededa.py app get-bundle --id abc123
    python3 scripts/zededa.py user list-users
"""

# SECURITY MANIFEST:
# Environment variables accessed: ZEDEDA_API_TOKEN, ZEDEDA_BASE_URL, ZEDEDA_LOG_LEVEL
# External endpoints called: https://zedcontrol.zededa.net/api (default, configurable)
# Local files read: none (unless --body-file is used)
# Local files written: none

from __future__ import annotations

import argparse
import json
import sys

from .client import ZededaClient
from .node_service import NodeService
from .node_cluster_service import NodeClusterService
from .app_service import AppService
from .app_profile_service import AppProfileService
from .storage_service import StorageService
from .network_service import NetworkService
from .orchestration_service import OrchestrationService
from .kubernetes_service import KubernetesService
from .diag_service import DiagService
from .job_service import JobService
from .user_service import UserService
from .errors import ZededaError


def _out(data):
    """Pretty-print JSON response to stdout."""
    print(json.dumps(data, indent=2))


def _load_body(args) -> dict | None:
    """Load JSON body from --body or --body-file."""
    if hasattr(args, "body") and args.body:
        return json.loads(args.body)
    if hasattr(args, "body_file") and args.body_file:
        with open(args.body_file) as f:
            return json.load(f)
    return None


def _add_body_args(parser: argparse.ArgumentParser) -> None:
    grp = parser.add_mutually_exclusive_group()
    grp.add_argument("--body", help="JSON body as string")
    grp.add_argument("--body-file", help="Path to JSON body file")


def _add_id(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--id", required=True, help="Resource ID")


def _add_name(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--name", required=True, help="Resource name")


# ──────────────────────────────────────────────────────────────────────────
# NODE SERVICE
# ──────────────────────────────────────────────────────────────────────────

def _register_node(sub):
    svc = sub.add_parser("node", help="Edge Node Service")
    cmds = svc.add_subparsers(dest="command", required=True)

    cmds.add_parser("list-devices", help="List edge nodes")
    p = cmds.add_parser("get-device", help="Get edge node by ID"); _add_id(p)
    p = cmds.add_parser("get-device-by-name", help="Get edge node by name"); _add_name(p)
    p = cmds.add_parser("get-device-by-serial", help="Get edge node by serial"); p.add_argument("--serial", required=True)
    p = cmds.add_parser("create-device", help="Create edge node"); _add_body_args(p)
    p = cmds.add_parser("update-device", help="Update edge node"); _add_id(p); _add_body_args(p)
    p = cmds.add_parser("delete-device", help="Delete edge node"); _add_id(p)
    p = cmds.add_parser("reboot-device", help="Reboot edge node"); _add_id(p)
    p = cmds.add_parser("deactivate-device", help="Deactivate edge node"); _add_id(p)
    p = cmds.add_parser("offboard-device", help="Offboard edge node"); _add_id(p)
    p = cmds.add_parser("attest-device", help="Attest edge node"); _add_id(p)
    p = cmds.add_parser("device-status", help="Get edge node status"); _add_id(p)
    p = cmds.add_parser("device-events", help="Get edge node events"); _add_id(p)
    cmds.add_parser("list-status", help="List all edge node statuses")
    cmds.add_parser("list-models", help="List hardware models")
    p = cmds.add_parser("get-model", help="Get hardware model by ID"); _add_id(p)
    p = cmds.add_parser("create-model", help="Create hardware model"); _add_body_args(p)
    cmds.add_parser("list-projects", help="List projects")
    p = cmds.add_parser("get-project", help="Get project by ID"); _add_id(p)
    p = cmds.add_parser("create-project", help="Create project"); _add_body_args(p)


def _run_node(args, client):
    svc = NodeService(client)
    cmd = args.command
    if cmd == "list-devices": return svc.query_edge_nodes()
    if cmd == "get-device": return svc.get_edge_node(args.id)
    if cmd == "get-device-by-name": return svc.get_edge_node_by_name(args.name)
    if cmd == "get-device-by-serial": return svc.get_edge_node_by_serial(args.serial)
    if cmd == "create-device": return svc.create_edge_node(_load_body(args) or {})
    if cmd == "update-device": return svc.update_edge_node(args.id, _load_body(args) or {})
    if cmd == "delete-device": return svc.delete_edge_node(args.id)
    if cmd == "reboot-device": return svc.reboot_edge_node(args.id)
    if cmd == "deactivate-device": return svc.deactivate_edge_node(args.id)
    if cmd == "offboard-device": return svc.offboard_edge_node(args.id)
    if cmd == "attest-device": return svc.attest_edge_node(args.id)
    if cmd == "device-status": return svc.get_edge_node_status(args.id)
    if cmd == "device-events": return svc.get_edge_node_events(args.id)
    if cmd == "list-status": return svc.query_edge_node_status()
    if cmd == "list-models": return svc.query_hardware_models()
    if cmd == "get-model": return svc.get_hardware_model(args.id)
    if cmd == "create-model": return svc.create_hardware_model(_load_body(args) or {})
    if cmd == "list-projects": return svc.query_projects()
    if cmd == "get-project": return svc.get_project(args.id)
    if cmd == "create-project": return svc.create_project(_load_body(args) or {})


# ──────────────────────────────────────────────────────────────────────────
# APP SERVICE
# ──────────────────────────────────────────────────────────────────────────

def _register_app(sub):
    svc = sub.add_parser("app", help="Edge Application Service")
    cmds = svc.add_subparsers(dest="command", required=True)

    cmds.add_parser("list-bundles", help="List app bundles")
    p = cmds.add_parser("get-bundle", help="Get app bundle"); _add_id(p)
    p = cmds.add_parser("create-bundle", help="Create app bundle"); _add_body_args(p)
    p = cmds.add_parser("delete-bundle", help="Delete app bundle"); _add_id(p)
    cmds.add_parser("list-instances", help="List app instances")
    p = cmds.add_parser("get-instance", help="Get instance"); _add_id(p)
    p = cmds.add_parser("create-instance", help="Create instance"); _add_body_args(p)
    p = cmds.add_parser("delete-instance", help="Delete instance"); _add_id(p)
    p = cmds.add_parser("activate-instance", help="Activate instance"); _add_id(p)
    p = cmds.add_parser("deactivate-instance", help="Deactivate instance"); _add_id(p)
    p = cmds.add_parser("restart-instance", help="Restart instance"); _add_id(p)
    p = cmds.add_parser("refresh-instance", help="Refresh instance"); _add_id(p)
    p = cmds.add_parser("instance-status", help="Instance status"); _add_id(p)
    p = cmds.add_parser("instance-logs", help="Instance logs"); _add_id(p)
    cmds.add_parser("list-images", help="List images")
    p = cmds.add_parser("get-image", help="Get image"); _add_id(p)
    p = cmds.add_parser("create-image", help="Create image"); _add_body_args(p)
    cmds.add_parser("list-datastores", help="List datastores")
    cmds.add_parser("list-volumes", help="List volume instances")


def _run_app(args, client):
    svc = AppService(client)
    cmd = args.command
    if cmd == "list-bundles": return svc.query_edge_application_bundles()
    if cmd == "get-bundle": return svc.get_edge_application_bundle(args.id)
    if cmd == "create-bundle": return svc.create_edge_application_bundle(_load_body(args) or {})
    if cmd == "delete-bundle": return svc.delete_edge_application_bundle(args.id)
    if cmd == "list-instances": return svc.query_edge_application_instances()
    if cmd == "get-instance": return svc.get_edge_application_instance(args.id)
    if cmd == "create-instance": return svc.create_edge_application_instance(_load_body(args) or {})
    if cmd == "delete-instance": return svc.delete_edge_application_instance(args.id)
    if cmd == "activate-instance": return svc.activate_edge_application_instance(args.id)
    if cmd == "deactivate-instance": return svc.deactivate_edge_application_instance(args.id)
    if cmd == "restart-instance": return svc.restart_edge_application_instance(args.id)
    if cmd == "refresh-instance": return svc.refresh_edge_application_instance(args.id)
    if cmd == "instance-status": return svc.get_edge_application_instance_status(args.id)
    if cmd == "instance-logs": return svc.get_edge_application_instance_logs(args.id)
    if cmd == "list-images": return svc.query_images()
    if cmd == "get-image": return svc.get_image(args.id)
    if cmd == "create-image": return svc.create_image(_load_body(args) or {})
    if cmd == "list-datastores": return svc.query_datastores()
    if cmd == "list-volumes": return svc.query_volume_instances()


# ──────────────────────────────────────────────────────────────────────────
# USER SERVICE
# ──────────────────────────────────────────────────────────────────────────

def _register_user(sub):
    svc = sub.add_parser("user", help="User / IAM Service")
    cmds = svc.add_subparsers(dest="command", required=True)

    cmds.add_parser("list-users", help="List users")
    p = cmds.add_parser("get-user", help="Get user"); _add_id(p)
    p = cmds.add_parser("create-user", help="Create user"); _add_body_args(p)
    p = cmds.add_parser("delete-user", help="Delete user"); _add_id(p)
    cmds.add_parser("whoami", help="Get current user")
    cmds.add_parser("list-roles", help="List roles")
    cmds.add_parser("list-enterprises", help="List enterprises")
    cmds.add_parser("enterprise-self", help="Get own enterprise")
    cmds.add_parser("list-realms", help="List realms")
    cmds.add_parser("list-sessions", help="List sessions")
    cmds.add_parser("refresh-session", help="Refresh session")


def _run_user(args, client):
    svc = UserService(client)
    cmd = args.command
    if cmd == "list-users": return svc.query_users()
    if cmd == "get-user": return svc.get_user(args.id)
    if cmd == "create-user": return svc.create_user(_load_body(args) or {})
    if cmd == "delete-user": return svc.delete_user(args.id)
    if cmd == "whoami": return svc.get_user_self()
    if cmd == "list-roles": return svc.query_roles()
    if cmd == "list-enterprises": return svc.query_enterprises()
    if cmd == "enterprise-self": return svc.get_enterprise_self()
    if cmd == "list-realms": return svc.query_realms()
    if cmd == "list-sessions": return svc.query_user_sessions()
    if cmd == "refresh-session": return svc.refresh_user_session()


# ──────────────────────────────────────────────────────────────────────────
# REMAINING SERVICES (compact registration)
# ──────────────────────────────────────────────────────────────────────────

def _register_storage(sub):
    svc = sub.add_parser("storage", help="Storage Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    cmds.add_parser("list-patches", help="List patch envelopes")
    p = cmds.add_parser("get-patch", help="Get patch envelope"); _add_id(p)
    p = cmds.add_parser("create-patch", help="Create patch"); _add_body_args(p)
    cmds.add_parser("list-attestation", help="List attestation policies")
    cmds.add_parser("list-deployment-policies", help="List deployment policies")

def _run_storage(args, client):
    svc = StorageService(client)
    cmd = args.command
    if cmd == "list-patches": return svc.query_patch_envelopes()
    if cmd == "get-patch": return svc.get_patch_envelope(args.id)
    if cmd == "create-patch": return svc.create_patch_envelope(_load_body(args) or {})
    if cmd == "list-attestation": return svc.query_attestation_policies()
    if cmd == "list-deployment-policies": return svc.query_deployment_policies()


def _register_orchestration(sub):
    svc = sub.add_parser("orchestration", help="Orchestration Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    cmds.add_parser("list-clusters", help="List cluster instances")
    p = cmds.add_parser("get-cluster", help="Get cluster"); _add_id(p)
    p = cmds.add_parser("create-cluster", help="Create cluster"); _add_body_args(p)
    cmds.add_parser("list-datastreams", help="List data streams")
    cmds.add_parser("list-plugins", help="List plugins")
    cmds.add_parser("api-usage", help="API usage tracking")

def _run_orchestration(args, client):
    svc = OrchestrationService(client)
    cmd = args.command
    if cmd == "list-clusters": return svc.query_cluster_instances()
    if cmd == "get-cluster": return svc.get_cluster_instance(args.id)
    if cmd == "create-cluster": return svc.create_cluster_instance(_load_body(args) or {})
    if cmd == "list-datastreams": return svc.query_data_streams()
    if cmd == "list-plugins": return svc.query_plugins()
    if cmd == "api-usage": return svc.query_api_usage()


def _register_kubernetes(sub):
    svc = sub.add_parser("k8s", help="Kubernetes Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    cmds.add_parser("list-deployments", help="List K8s deployments")
    cmds.add_parser("list-gitrepos", help="List GitOps repos")
    cmds.add_parser("list-helm-charts", help="List Helm charts")
    cmds.add_parser("list-helm-repos", help="List private Helm repos")
    cmds.add_parser("list-secrets", help="List K8s secrets")
    cmds.add_parser("list-zks", help="List ZKS instances")

def _run_kubernetes(args, client):
    svc = KubernetesService(client)
    cmd = args.command
    if cmd == "list-deployments": return svc.list_deployments()
    if cmd == "list-gitrepos": return svc.list_git_repos()
    if cmd == "list-helm-charts": return svc.list_helm_charts()
    if cmd == "list-helm-repos": return svc.list_private_repos()
    if cmd == "list-secrets": return svc.list_secrets()
    if cmd == "list-zks": return svc.list_zks_instances()


def _register_diag(sub):
    svc = sub.add_parser("diag", help="Diagnostics Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    p = cmds.add_parser("device-config", help="Get device twin config"); _add_id(p)
    p = cmds.add_parser("device-bootstrap", help="Get bootstrap config"); _add_id(p)
    p = cmds.add_parser("device-next-config", help="Get next config"); _add_id(p)
    cmds.add_parser("events", help="Events timeline")
    cmds.add_parser("health", help="Cloud health check")

def _run_diag(args, client):
    svc = DiagService(client)
    cmd = args.command
    if cmd == "device-config": return svc.get_device_twin_config(args.id)
    if cmd == "device-bootstrap": return svc.get_device_twin_bootstrap_config(args.id)
    if cmd == "device-next-config": return svc.get_device_twin_next_config(args.id)
    if cmd == "events": return svc.get_events_timeline()
    if cmd == "health": return svc.check_cloud_health()


def _register_network(sub):
    svc = sub.add_parser("network", help="Network Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    cmds.add_parser("list-networks", help="List networks")
    p = cmds.add_parser("get-network", help="Get network"); _add_id(p)
    p = cmds.add_parser("create-network", help="Create network"); _add_body_args(p)

def _run_network(args, client):
    svc = NetworkService(client)
    cmd = args.command
    if cmd == "list-networks": return svc.query_networks()
    if cmd == "get-network": return svc.get_network(args.id)
    if cmd == "create-network": return svc.create_network(_load_body(args) or {})


def _register_job(sub):
    svc = sub.add_parser("job", help="Job / Bulk Operations Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    cmds.add_parser("list-jobs", help="List jobs")
    p = cmds.add_parser("get-job", help="Get job"); _add_id(p)
    p = cmds.add_parser("create-job", help="Create job"); _add_body_args(p)

def _run_job(args, client):
    svc = JobService(client)
    cmd = args.command
    if cmd == "list-jobs": return svc.query_jobs()
    if cmd == "get-job": return svc.get_job_by_id(args.id)
    if cmd == "create-job": return svc.create_job(_load_body(args) or {})


def _register_cluster(sub):
    svc = sub.add_parser("cluster", help="Edge Node Cluster Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    cmds.add_parser("list-clusters", help="List edge node clusters")
    p = cmds.add_parser("get-cluster", help="Get cluster"); _add_id(p)
    p = cmds.add_parser("create-cluster", help="Create cluster"); _add_body_args(p)

def _run_cluster(args, client):
    svc = NodeClusterService(client)
    cmd = args.command
    if cmd == "list-clusters": return svc.query_edge_node_clusters()
    if cmd == "get-cluster": return svc.get_edge_node_cluster(args.id)
    if cmd == "create-cluster": return svc.create_edge_node_cluster(_load_body(args) or {})


def _register_app_profile(sub):
    svc = sub.add_parser("app-profile", help="App Profile / Policy Service")
    cmds = svc.add_subparsers(dest="command", required=True)
    cmds.add_parser("list-policies", help="List app policies")
    p = cmds.add_parser("get-policy", help="Get policy"); _add_id(p)
    p = cmds.add_parser("create-policy", help="Create policy"); _add_body_args(p)

def _run_app_profile(args, client):
    svc = AppProfileService(client)
    cmd = args.command
    if cmd == "list-policies": return svc.query_app_policies()
    if cmd == "get-policy": return svc.get_app_policy(args.id)
    if cmd == "create-policy": return svc.create_app_policy(_load_body(args) or {})


# ──────────────────────────────────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────────────────────────────────

SERVICE_REGISTRY = {
    "node": _run_node,
    "app": _run_app,
    "user": _run_user,
    "storage": _run_storage,
    "orchestration": _run_orchestration,
    "k8s": _run_kubernetes,
    "diag": _run_diag,
    "network": _run_network,
    "job": _run_job,
    "cluster": _run_cluster,
    "app-profile": _run_app_profile,
}


def main():
    parser = argparse.ArgumentParser(
        prog="zededa",
        description="ZEDEDA API CLI — Complete edge management skill",
    )
    sub = parser.add_subparsers(dest="service", required=True)

    _register_node(sub)
    _register_app(sub)
    _register_user(sub)
    _register_storage(sub)
    _register_orchestration(sub)
    _register_kubernetes(sub)
    _register_diag(sub)
    _register_network(sub)
    _register_job(sub)
    _register_cluster(sub)
    _register_app_profile(sub)

    args = parser.parse_args()

    try:
        client = ZededaClient()
        runner = SERVICE_REGISTRY[args.service]
        result = runner(args, client)
        if result is not None:
            _out(result)
    except ZededaError as exc:
        print(json.dumps(exc.to_dict(), indent=2), file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### tests/__init__.py

```python
# ZEDEDA Skill — Test package
```

### tests/test_app_profile_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in AppProfileService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.app_profile_service import AppProfileService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestAppProfileService(unittest.TestCase):
    """One test per method in AppProfileService (19 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = AppProfileService(self.mc)

    def test_create_app_policy(self):
        """create_app_policy -> POST /v1/apps/policies"""
        self.svc.create_app_policy(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/apps/policies", args[0][0])

    def test_delete_app_policy(self):
        """delete_app_policy -> DELETE /v1/apps/policies/id/{id}"""
        self.svc.delete_app_policy(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/apps/policies/id/test-id", args[0][0])

    def test_get_app_policy(self):
        """get_app_policy -> GET /v1/apps/policies/id/{id}"""
        self.svc.get_app_policy(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/id/test-id", args[0][0])

    def test_get_app_policy_by_name(self):
        """get_app_policy_by_name -> GET /v1/apps/policies/name/{name}"""
        self.svc.get_app_policy_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/name/test-name", args[0][0])

    def test_get_app_policy_events(self):
        """get_app_policy_events -> GET /v1/apps/policies/id/{objid}/events"""
        self.svc.get_app_policy_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/id/test-objid/events", args[0][0])

    def test_get_app_policy_events_by_name(self):
        """get_app_policy_events_by_name -> GET /v1/apps/policies/name/{objname}/events"""
        self.svc.get_app_policy_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/name/test-objname/events", args[0][0])

    def test_get_app_policy_resource_metrics_by_id(self):
        """get_app_policy_resource_metrics_by_id -> GET /v1/apps/policies/id/{objid}/timeSeries/{mType}"""
        self.svc.get_app_policy_resource_metrics_by_id(objid="test-objid", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/id/test-objid/timeSeries/test-mType", args[0][0])

    def test_get_app_policy_resource_metrics_by_name(self):
        """get_app_policy_resource_metrics_by_name -> GET /v1/apps/policies/name/{objname}/timeSeries/{mType}"""
        self.svc.get_app_policy_resource_metrics_by_name(objname="test-objname", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/name/test-objname/timeSeries/test-mType", args[0][0])

    def test_get_app_policy_status(self):
        """get_app_policy_status -> GET /v1/apps/policies/id/{id}/status"""
        self.svc.get_app_policy_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/id/test-id/status", args[0][0])

    def test_get_app_policy_status_by_name(self):
        """get_app_policy_status_by_name -> GET /v1/apps/policies/name/{name}/status"""
        self.svc.get_app_policy_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/name/test-name/status", args[0][0])

    def test_get_app_policy_tags(self):
        """get_app_policy_tags -> GET /v1/apps/policies/tags"""
        self.svc.get_app_policy_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/tags", args[0][0])

    def test_get_global_app_policy(self):
        """get_global_app_policy -> GET /v1/apps/policies/global/id/{id}"""
        self.svc.get_global_app_policy(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/global/id/test-id", args[0][0])

    def test_get_global_app_policy_by_name(self):
        """get_global_app_policy_by_name -> GET /v1/apps/policies/global/name/{name}"""
        self.svc.get_global_app_policy_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/global/name/test-name", args[0][0])

    def test_import_app_policy(self):
        """import_app_policy -> PUT /v1/apps/policies/id/{id}/import"""
        self.svc.import_app_policy(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/policies/id/test-id/import", args[0][0])

    def test_query_app_policies(self):
        """query_app_policies -> GET /v1/apps/policies"""
        self.svc.query_app_policies()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies", args[0][0])

    def test_query_app_policy_status(self):
        """query_app_policy_status -> GET /v1/apps/policies/status"""
        self.svc.query_app_policy_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/status", args[0][0])

    def test_query_app_policy_status_config(self):
        """query_app_policy_status_config -> GET /v1/apps/policies/status-config"""
        self.svc.query_app_policy_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/status-config", args[0][0])

    def test_query_global_app_policies(self):
        """query_global_app_policies -> GET /v1/apps/policies/global"""
        self.svc.query_global_app_policies()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/policies/global", args[0][0])

    def test_update_app_policy(self):
        """update_app_policy -> PUT /v1/apps/policies/id/{id}"""
        self.svc.update_app_policy(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/policies/id/test-id", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 19)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_app_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in AppService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.app_service import AppService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestAppService(unittest.TestCase):
    """One test per method in AppService (123 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = AppService(self.mc)

    def test_activate_edge_application_instance(self):
        """activate_edge_application_instance -> PUT /v1/apps/instances/id/{id}/activate"""
        self.svc.activate_edge_application_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/activate", args[0][0])

    def test_activate_edge_application_instance_v2(self):
        """activate_edge_application_instance_v2 -> PUT /v2/apps/instances/id/{id}/activate"""
        self.svc.activate_edge_application_instance_v2(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/apps/instances/id/test-id/activate", args[0][0])

    def test_connect_to_edge_application_instance(self):
        """connect_to_edge_application_instance -> PUT /v1/apps/instances/id/{id}/console/remote"""
        self.svc.connect_to_edge_application_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/console/remote", args[0][0])

    def test_connect_to_edge_application_instance_v2(self):
        """connect_to_edge_application_instance_v2 -> PUT /v2/apps/instances/id/{id}/console/remote"""
        self.svc.connect_to_edge_application_instance_v2(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/apps/instances/id/test-id/console/remote", args[0][0])

    def test_create_artifact(self):
        """create_artifact -> POST /v1/artifacts"""
        self.svc.create_artifact(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/artifacts", args[0][0])

    def test_create_datastore(self):
        """create_datastore -> POST /v1/datastores"""
        self.svc.create_datastore(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/datastores", args[0][0])

    def test_create_edge_application_bundle(self):
        """create_edge_application_bundle -> POST /v1/apps"""
        self.svc.create_edge_application_bundle(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/apps", args[0][0])

    def test_create_edge_application_instance(self):
        """create_edge_application_instance -> POST /v1/apps/instances"""
        self.svc.create_edge_application_instance(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/apps/instances", args[0][0])

    def test_create_edge_application_instance_v2(self):
        """create_edge_application_instance_v2 -> POST /v2/apps/instances"""
        self.svc.create_edge_application_instance_v2(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v2/apps/instances", args[0][0])

    def test_create_image(self):
        """create_image -> POST /v1/apps/images"""
        self.svc.create_image(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/apps/images", args[0][0])

    def test_create_patch_envelope_v1(self):
        """create_patch_envelope_v1 -> POST /v1/patch-envelope"""
        self.svc.create_patch_envelope_v1(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/patch-envelope", args[0][0])

    def test_create_volume_instance(self):
        """create_volume_instance -> POST /v1/volumes/instances"""
        self.svc.create_volume_instance(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/volumes/instances", args[0][0])

    def test_deactivate_edge_application_instance(self):
        """deactivate_edge_application_instance -> PUT /v1/apps/instances/id/{id}/deactivate"""
        self.svc.deactivate_edge_application_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/deactivate", args[0][0])

    def test_deactivate_edge_application_instance_v2(self):
        """deactivate_edge_application_instance_v2 -> PUT /v2/apps/instances/id/{id}/deactivate"""
        self.svc.deactivate_edge_application_instance_v2(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/apps/instances/id/test-id/deactivate", args[0][0])

    def test_delete_app_instance_snapshot(self):
        """delete_app_instance_snapshot -> DELETE /v1/apps/instances/id/{appInstanceId}/snapshot/name/{name}"""
        self.svc.delete_app_instance_snapshot(appInstanceId="test-appInstanceId", name="test-name")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/apps/instances/id/test-appInstanceId/snapshot/name/test-name", args[0][0])

    def test_delete_artifact(self):
        """delete_artifact -> DELETE /v1/artifacts/id/{id}"""
        self.svc.delete_artifact(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/artifacts/id/test-id", args[0][0])

    def test_delete_datastore(self):
        """delete_datastore -> DELETE /v1/datastores/id/{id}"""
        self.svc.delete_datastore(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/datastores/id/test-id", args[0][0])

    def test_delete_edge_application_bundle(self):
        """delete_edge_application_bundle -> DELETE /v1/apps/id/{id}"""
        self.svc.delete_edge_application_bundle(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/apps/id/test-id", args[0][0])

    def test_delete_edge_application_instance(self):
        """delete_edge_application_instance -> DELETE /v1/apps/instances/id/{id}"""
        self.svc.delete_edge_application_instance(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/apps/instances/id/test-id", args[0][0])

    def test_delete_edge_application_instance_v2(self):
        """delete_edge_application_instance_v2 -> DELETE /v2/apps/instances/id/{id}"""
        self.svc.delete_edge_application_instance_v2(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v2/apps/instances/id/test-id", args[0][0])

    def test_delete_image(self):
        """delete_image -> DELETE /v1/apps/images/id/{id}"""
        self.svc.delete_image(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/apps/images/id/test-id", args[0][0])

    def test_delete_patch_envelope_v1(self):
        """delete_patch_envelope_v1 -> DELETE /v1/patch-envelope/id/{id}"""
        self.svc.delete_patch_envelope_v1(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/patch-envelope/id/test-id", args[0][0])

    def test_delete_volume_instance(self):
        """delete_volume_instance -> DELETE /v1/volumes/instances/id/{id}"""
        self.svc.delete_volume_instance(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/volumes/instances/id/test-id", args[0][0])

    def test_get_app_instance_snapshot(self):
        """get_app_instance_snapshot -> GET /v1/apps/instances/id/{appInstanceId}/snapshot/name/{name}"""
        self.svc.get_app_instance_snapshot(appInstanceId="test-appInstanceId", name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-appInstanceId/snapshot/name/test-name", args[0][0])

    def test_get_app_instance_snapshot_by_id(self):
        """get_app_instance_snapshot_by_id -> GET /v1/apps/instances/snapshot/id/{id}"""
        self.svc.get_app_instance_snapshot_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/snapshot/id/test-id", args[0][0])

    def test_get_app_instance_snapshot_state(self):
        """get_app_instance_snapshot_state -> GET /v1/apps/instances/snapshot/id/{id}/state"""
        self.svc.get_app_instance_snapshot_state(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/snapshot/id/test-id/state", args[0][0])

    def test_get_app_instance_snapshots(self):
        """get_app_instance_snapshots -> GET /v1/apps/instances/id/{id}/snapshots"""
        self.svc.get_app_instance_snapshots(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-id/snapshots", args[0][0])

    def test_get_application_interface_tags(self):
        """get_application_interface_tags -> GET /v1/apps/instances/tags"""
        self.svc.get_application_interface_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/tags", args[0][0])

    def test_get_artifact_signed_url(self):
        """get_artifact_signed_url -> GET /v1/artifacts/id/{id}/url"""
        self.svc.get_artifact_signed_url(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/artifacts/id/test-id/url", args[0][0])

    def test_get_artifact_stream(self):
        """get_artifact_stream -> GET /v1/artifacts/id/{id}"""
        self.svc.get_artifact_stream(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/artifacts/id/test-id", args[0][0])

    def test_get_datastore(self):
        """get_datastore -> GET /v1/datastores/id/{id}"""
        self.svc.get_datastore(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/datastores/id/test-id", args[0][0])

    def test_get_datastore_by_name(self):
        """get_datastore_by_name -> GET /v1/datastores/name/{name}"""
        self.svc.get_datastore_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/datastores/name/test-name", args[0][0])

    def test_get_edge_application_bundle(self):
        """get_edge_application_bundle -> GET /v1/apps/id/{id}"""
        self.svc.get_edge_application_bundle(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/id/test-id", args[0][0])

    def test_get_edge_application_bundle_by_name(self):
        """get_edge_application_bundle_by_name -> GET /v1/apps/name/{name}"""
        self.svc.get_edge_application_bundle_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/name/test-name", args[0][0])

    def test_get_edge_application_bundle_projects(self):
        """get_edge_application_bundle_projects -> GET /v1/apps/id/{id}/projects"""
        self.svc.get_edge_application_bundle_projects(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/id/test-id/projects", args[0][0])

    def test_get_edge_application_instance(self):
        """get_edge_application_instance -> GET /v1/apps/instances/id/{id}"""
        self.svc.get_edge_application_instance(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-id", args[0][0])

    def test_get_edge_application_instance_by_name(self):
        """get_edge_application_instance_by_name -> GET /v1/apps/instances/name/{name}"""
        self.svc.get_edge_application_instance_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/name/test-name", args[0][0])

    def test_get_edge_application_instance_by_name_v2(self):
        """get_edge_application_instance_by_name_v2 -> GET /v2/apps/instances/name/{name}"""
        self.svc.get_edge_application_instance_by_name_v2(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/name/test-name", args[0][0])

    def test_get_edge_application_instance_events(self):
        """get_edge_application_instance_events -> GET /v1/apps/instances/id/{objid}/events"""
        self.svc.get_edge_application_instance_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-objid/events", args[0][0])

    def test_get_edge_application_instance_events_by_name(self):
        """get_edge_application_instance_events_by_name -> GET /v1/apps/instances/name/{objname}/events"""
        self.svc.get_edge_application_instance_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/name/test-objname/events", args[0][0])

    def test_get_edge_application_instance_events_by_name_v2(self):
        """get_edge_application_instance_events_by_name_v2 -> GET /v2/apps/instances/name/{objname}/events"""
        self.svc.get_edge_application_instance_events_by_name_v2(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/name/test-objname/events", args[0][0])

    def test_get_edge_application_instance_events_v2(self):
        """get_edge_application_instance_events_v2 -> GET /v2/apps/instances/id/{objid}/events"""
        self.svc.get_edge_application_instance_events_v2(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-objid/events", args[0][0])

    def test_get_edge_application_instance_logs(self):
        """get_edge_application_instance_logs -> GET /v1/apps/instances/id/{id}/logs"""
        self.svc.get_edge_application_instance_logs(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-id/logs", args[0][0])

    def test_get_edge_application_instance_logs_v2(self):
        """get_edge_application_instance_logs_v2 -> GET /v2/apps/instances/id/{id}/logs"""
        self.svc.get_edge_application_instance_logs_v2(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-id/logs", args[0][0])

    def test_get_edge_application_instance_opaque_status(self):
        """get_edge_application_instance_opaque_status -> GET /v1/apps/instances/id/{id}/opaque-status"""
        self.svc.get_edge_application_instance_opaque_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-id/opaque-status", args[0][0])

    def test_get_edge_application_instance_opaque_status_by_name(self):
        """get_edge_application_instance_opaque_status_by_name -> GET /v1/apps/instances/name/{name}/opaque-status"""
        self.svc.get_edge_application_instance_opaque_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/name/test-name/opaque-status", args[0][0])

    def test_get_edge_application_instance_opaque_status_by_name_v2(self):
        """get_edge_application_instance_opaque_status_by_name_v2 -> GET /v2/apps/instances/name/{name}/opaque-status"""
        self.svc.get_edge_application_instance_opaque_status_by_name_v2(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/name/test-name/opaque-status", args[0][0])

    def test_get_edge_application_instance_opaque_status_v2(self):
        """get_edge_application_instance_opaque_status_v2 -> GET /v2/apps/instances/id/{id}/opaque-status"""
        self.svc.get_edge_application_instance_opaque_status_v2(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-id/opaque-status", args[0][0])

    def test_get_edge_application_instance_resource_metrics_by_id(self):
        """get_edge_application_instance_resource_metrics_by_id -> GET /v1/apps/instances/id/{objid}/timeSeries/{mType}"""
        self.svc.get_edge_application_instance_resource_metrics_by_id(objid="test-objid", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-objid/timeSeries/test-mType", args[0][0])

    def test_get_edge_application_instance_resource_metrics_by_id_v2(self):
        """get_edge_application_instance_resource_metrics_by_id_v2 -> GET /v2/apps/instances/id/{objid}/timeSeries/{mType}"""
        self.svc.get_edge_application_instance_resource_metrics_by_id_v2(objid="test-objid", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-objid/timeSeries/test-mType", args[0][0])

    def test_get_edge_application_instance_resource_metrics_by_name(self):
        """get_edge_application_instance_resource_metrics_by_name -> GET /v1/apps/instances/name/{objname}/timeSeries/{mType}"""
        self.svc.get_edge_application_instance_resource_metrics_by_name(objname="test-objname", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/name/test-objname/timeSeries/test-mType", args[0][0])

    def test_get_edge_application_instance_resource_metrics_by_name_v2(self):
        """get_edge_application_instance_resource_metrics_by_name_v2 -> GET /v2/apps/instances/name/{objname}/timeSeries/{mType}"""
        self.svc.get_edge_application_instance_resource_metrics_by_name_v2(objname="test-objname", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/name/test-objname/timeSeries/test-mType", args[0][0])

    def test_get_edge_application_instance_status(self):
        """get_edge_application_instance_status -> GET /v1/apps/instances/id/{id}/status"""
        self.svc.get_edge_application_instance_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-id/status", args[0][0])

    def test_get_edge_application_instance_status_by_name(self):
        """get_edge_application_instance_status_by_name -> GET /v1/apps/instances/name/{name}/status"""
        self.svc.get_edge_application_instance_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/name/test-name/status", args[0][0])

    def test_get_edge_application_instance_status_by_name_v2(self):
        """get_edge_application_instance_status_by_name_v2 -> GET /v2/apps/instances/name/{name}/status"""
        self.svc.get_edge_application_instance_status_by_name_v2(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/name/test-name/status", args[0][0])

    def test_get_edge_application_instance_status_v2(self):
        """get_edge_application_instance_status_v2 -> GET /v2/apps/instances/id/{id}/status"""
        self.svc.get_edge_application_instance_status_v2(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-id/status", args[0][0])

    def test_get_edge_application_instance_top_talkers(self):
        """get_edge_application_instance_top_talkers -> GET /v1/apps/instances/id/{id}/flowlog/toptalkers"""
        self.svc.get_edge_application_instance_top_talkers(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-id/flowlog/toptalkers", args[0][0])

    def test_get_edge_application_instance_top_talkers_by_name(self):
        """get_edge_application_instance_top_talkers_by_name -> GET /v1/apps/instances/name/{name}/flowlog/toptalkers"""
        self.svc.get_edge_application_instance_top_talkers_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/name/test-name/flowlog/toptalkers", args[0][0])

    def test_get_edge_application_instance_top_talkers_by_name_v2(self):
        """get_edge_application_instance_top_talkers_by_name_v2 -> GET /v2/apps/instances/name/{name}/flowlog/toptalkers"""
        self.svc.get_edge_application_instance_top_talkers_by_name_v2(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/name/test-name/flowlog/toptalkers", args[0][0])

    def test_get_edge_application_instance_top_talkers_v2(self):
        """get_edge_application_instance_top_talkers_v2 -> GET /v2/apps/instances/id/{id}/flowlog/toptalkers"""
        self.svc.get_edge_application_instance_top_talkers_v2(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-id/flowlog/toptalkers", args[0][0])

    def test_get_edge_application_instance_traffic_flows(self):
        """get_edge_application_instance_traffic_flows -> GET /v1/apps/instances/id/{id}/flowlog/classification"""
        self.svc.get_edge_application_instance_traffic_flows(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/id/test-id/flowlog/classification", args[0][0])

    def test_get_edge_application_instance_traffic_flows_by_name(self):
        """get_edge_application_instance_traffic_flows_by_name -> GET /v1/apps/instances/name/{name}/flowlog/classification"""
        self.svc.get_edge_application_instance_traffic_flows_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/name/test-name/flowlog/classification", args[0][0])

    def test_get_edge_application_instance_traffic_flows_by_name_v2(self):
        """get_edge_application_instance_traffic_flows_by_name_v2 -> GET /v2/apps/instances/name/{name}/flowlog/classification"""
        self.svc.get_edge_application_instance_traffic_flows_by_name_v2(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/name/test-name/flowlog/classification", args[0][0])

    def test_get_edge_application_instance_traffic_flows_v2(self):
        """get_edge_application_instance_traffic_flows_v2 -> GET /v2/apps/instances/id/{id}/flowlog/classification"""
        self.svc.get_edge_application_instance_traffic_flows_v2(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-id/flowlog/classification", args[0][0])

    def test_get_edge_application_instance_v2(self):
        """get_edge_application_instance_v2 -> GET /v2/apps/instances/id/{id}"""
        self.svc.get_edge_application_instance_v2(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/id/test-id", args[0][0])

    def test_get_global_edge_application_bundle(self):
        """get_global_edge_application_bundle -> GET /v1/apps/global/id/{id}"""
        self.svc.get_global_edge_application_bundle(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/global/id/test-id", args[0][0])

    def test_get_global_edge_application_bundle_by_name(self):
        """get_global_edge_application_bundle_by_name -> GET /v1/apps/global/name/{name}"""
        self.svc.get_global_edge_application_bundle_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/global/name/test-name", args[0][0])

    def test_get_image(self):
        """get_image -> GET /v1/apps/images/id/{id}"""
        self.svc.get_image(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/images/id/test-id", args[0][0])

    def test_get_image_by_name(self):
        """get_image_by_name -> GET /v1/apps/images/name/{name}"""
        self.svc.get_image_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/images/name/test-name", args[0][0])

    def test_get_latest_image_version(self):
        """get_latest_image_version -> GET /v1/apps/images/baseos/latest/hwclass/{imageArch}"""
        self.svc.get_latest_image_version(imageArch="test-imageArch")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/images/baseos/latest/hwclass/test-imageArch", args[0][0])

    def test_get_patch_envelope_by_name_v1(self):
        """get_patch_envelope_by_name_v1 -> GET /v1/patch-envelope/name/{name}"""
        self.svc.get_patch_envelope_by_name_v1(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patch-envelope/name/test-name", args[0][0])

    def test_get_patch_envelope_status_v1(self):
        """get_patch_envelope_status_v1 -> GET /v1/patch-envelope/status"""
        self.svc.get_patch_envelope_status_v1()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patch-envelope/status", args[0][0])

    def test_get_patch_envelope_v1(self):
        """get_patch_envelope_v1 -> GET /v1/patch-envelope/id/{id}"""
        self.svc.get_patch_envelope_v1(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patch-envelope/id/test-id", args[0][0])

    def test_get_volume_instance(self):
        """get_volume_instance -> GET /v1/volumes/instances/id/{id}"""
        self.svc.get_volume_instance(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/id/test-id", args[0][0])

    def test_get_volume_instance_by_name(self):
        """get_volume_instance_by_name -> GET /v1/volumes/instances/name/{name}"""
        self.svc.get_volume_instance_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/name/test-name", args[0][0])

    def test_get_volume_instance_events(self):
        """get_volume_instance_events -> GET /v1/volumes/instances/id/{objid}/events"""
        self.svc.get_volume_instance_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/id/test-objid/events", args[0][0])

    def test_get_volume_instance_events_by_name(self):
        """get_volume_instance_events_by_name -> GET /v1/volumes/instances/name/{objname}/events"""
        self.svc.get_volume_instance_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/name/test-objname/events", args[0][0])

    def test_get_volume_instance_status(self):
        """get_volume_instance_status -> GET /v1/volumes/instances/id/{id}/status"""
        self.svc.get_volume_instance_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/id/test-id/status", args[0][0])

    def test_get_volume_instance_status_by_name(self):
        """get_volume_instance_status_by_name -> GET /v1/volumes/instances/name/{name}/status"""
        self.svc.get_volume_instance_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/name/test-name/status", args[0][0])

    def test_mark_eve_image_latest(self):
        """mark_eve_image_latest -> PUT /v1/apps/images/baseos/latest"""
        self.svc.mark_eve_image_latest(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/images/baseos/latest", args[0][0])

    def test_mark_eve_image_latest_by_arch(self):
        """mark_eve_image_latest_by_arch -> PUT /v1/apps/images/baseos/latest/hwclass/{imageArch}"""
        self.svc.mark_eve_image_latest_by_arch(imageArch="test-imageArch", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/images/baseos/latest/hwclass/test-imageArch", args[0][0])

    def test_publish_edge_application_instance(self):
        """publish_edge_application_instance -> PUT /v1/apps/instances/id/{id}/publish"""
        self.svc.publish_edge_application_instance(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/publish", args[0][0])

    def test_query_artifacts(self):
        """query_artifacts -> GET /v1/artifacts"""
        self.svc.query_artifacts()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/artifacts", args[0][0])

    def test_query_baseos_images(self):
        """query_baseos_images -> GET /v1/apps/images/baseos"""
        self.svc.query_baseos_images()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/images/baseos", args[0][0])

    def test_query_datastore_project_list(self):
        """query_datastore_project_list -> GET /v1/datastores/projects"""
        self.svc.query_datastore_project_list()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/datastores/projects", args[0][0])

    def test_query_datastores(self):
        """query_datastores -> GET /v1/datastores"""
        self.svc.query_datastores()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/datastores", args[0][0])

    def test_query_edge_application_bundles(self):
        """query_edge_application_bundles -> GET /v1/apps"""
        self.svc.query_edge_application_bundles()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps", args[0][0])

    def test_query_edge_application_bundles_beta(self):
        """query_edge_application_bundles_beta -> GET /beta/apps"""
        self.svc.query_edge_application_bundles_beta()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/beta/apps", args[0][0])

    def test_query_edge_application_instance_status(self):
        """query_edge_application_instance_status -> GET /v1/apps/instances/status"""
        self.svc.query_edge_application_instance_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/status", args[0][0])

    def test_query_edge_application_instance_status_config(self):
        """query_edge_application_instance_status_config -> GET /v1/apps/instances/status-config"""
        self.svc.query_edge_application_instance_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances/status-config", args[0][0])

    def test_query_edge_application_instance_status_config_v2(self):
        """query_edge_application_instance_status_config_v2 -> GET /v2/apps/instances/status-config"""
        self.svc.query_edge_application_instance_status_config_v2()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/status-config", args[0][0])

    def test_query_edge_application_instance_status_v2(self):
        """query_edge_application_instance_status_v2 -> GET /v2/apps/instances/status"""
        self.svc.query_edge_application_instance_status_v2()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances/status", args[0][0])

    def test_query_edge_application_instances(self):
        """query_edge_application_instances -> GET /v1/apps/instances"""
        self.svc.query_edge_application_instances()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/instances", args[0][0])

    def test_query_edge_application_instances_v2(self):
        """query_edge_application_instances_v2 -> GET /v2/apps/instances"""
        self.svc.query_edge_application_instances_v2()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/apps/instances", args[0][0])

    def test_query_global_edge_application_bundles(self):
        """query_global_edge_application_bundles -> GET /v1/apps/global"""
        self.svc.query_global_edge_application_bundles()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/global", args[0][0])

    def test_query_image_project_list(self):
        """query_image_project_list -> GET /v1/apps/images/projects"""
        self.svc.query_image_project_list()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/images/projects", args[0][0])

    def test_query_images(self):
        """query_images -> GET /v1/apps/images"""
        self.svc.query_images()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apps/images", args[0][0])

    def test_query_patch_envelopes_v1(self):
        """query_patch_envelopes_v1 -> GET /v1/patch-envelope"""
        self.svc.query_patch_envelopes_v1()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patch-envelope", args[0][0])

    def test_query_volume_instance_status(self):
        """query_volume_instance_status -> GET /v1/volumes/instances/status"""
        self.svc.query_volume_instance_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/status", args[0][0])

    def test_query_volume_instance_status_config(self):
        """query_volume_instance_status_config -> GET /v1/volumes/instances/status-config"""
        self.svc.query_volume_instance_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances/status-config", args[0][0])

    def test_query_volume_instances(self):
        """query_volume_instances -> GET /v1/volumes/instances"""
        self.svc.query_volume_instances()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/volumes/instances", args[0][0])

    def test_refresh_edge_application_instance(self):
        """refresh_edge_application_instance -> PUT /v1/apps/instances/id/{id}/refresh"""
        self.svc.refresh_edge_application_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/refresh", args[0][0])

    def test_refresh_edge_application_instance_v2(self):
        """refresh_edge_application_instance_v2 -> PUT /v2/apps/instances/id/{id}/refresh"""
        self.svc.refresh_edge_application_instance_v2(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/apps/instances/id/test-id/refresh", args[0][0])

    def test_refresh_purge_edge_application_instance(self):
        """refresh_purge_edge_application_instance -> PUT /v1/apps/instances/id/{id}/refresh/purge"""
        self.svc.refresh_purge_edge_application_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/refresh/purge", args[0][0])

    def test_refresh_purge_edge_application_instance_v2(self):
        """refresh_purge_edge_application_instance_v2 -> PUT /v2/apps/instances/id/{id}/refresh/purge"""
        self.svc.refresh_purge_edge_application_instance_v2(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/apps/instances/id/test-id/refresh/purge", args[0][0])

    def test_restart_edge_application_instance(self):
        """restart_edge_application_instance -> PUT /v1/apps/instances/id/{id}/restart"""
        self.svc.restart_edge_application_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/restart", args[0][0])

    def test_restart_edge_application_instance_v2(self):
        """restart_edge_application_instance_v2 -> PUT /v2/apps/instances/id/{id}/restart"""
        self.svc.restart_edge_application_instance_v2(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/apps/instances/id/test-id/restart", args[0][0])

    def test_start_edge_application_instance_debug(self):
        """start_edge_application_instance_debug -> PUT /v1/apps/instances/id/{id}/edgeview"""
        self.svc.start_edge_application_instance_debug(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/edgeview", args[0][0])

    def test_stop_edge_application_instance_debug(self):
        """stop_edge_application_instance_debug -> PUT /v1/apps/instances/id/{id}/edgeview/stop"""
        self.svc.stop_edge_application_instance_debug(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/edgeview/stop", args[0][0])

    def test_unpublish_edge_application_instance(self):
        """unpublish_edge_application_instance -> PUT /v1/apps/instances/id/{id}/unpublish"""
        self.svc.unpublish_edge_application_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id/unpublish", args[0][0])

    def test_update_datastore(self):
        """update_datastore -> PUT /v1/datastores/id/{id}"""
        self.svc.update_datastore(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/datastores/id/test-id", args[0][0])

    def test_update_edge_application_bundle(self):
        """update_edge_application_bundle -> PUT /v1/apps/id/{id}"""
        self.svc.update_edge_application_bundle(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/id/test-id", args[0][0])

    def test_update_edge_application_instance(self):
        """update_edge_application_instance -> PUT /v1/apps/instances/id/{id}"""
        self.svc.update_edge_application_instance(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/instances/id/test-id", args[0][0])

    def test_update_edge_application_instance_v2(self):
        """update_edge_application_instance_v2 -> PUT /v2/apps/instances/id/{id}"""
        self.svc.update_edge_application_instance_v2(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/apps/instances/id/test-id", args[0][0])

    def test_update_image(self):
        """update_image -> PUT /v1/apps/images/id/{id}"""
        self.svc.update_image(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/images/id/test-id", args[0][0])

    def test_update_patch_envelope_reference(self):
        """update_patch_envelope_reference -> POST /v1/apps/instances/patch-reference-update"""
        self.svc.update_patch_envelope_reference(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/apps/instances/patch-reference-update", args[0][0])

    def test_update_patch_envelope_reference_v2(self):
        """update_patch_envelope_reference_v2 -> POST /v2/apps/instances/patch-reference-update"""
        self.svc.update_patch_envelope_reference_v2(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v2/apps/instances/patch-reference-update", args[0][0])

    def test_update_patch_envelope_v1(self):
        """update_patch_envelope_v1 -> PUT /v1/patch-envelope/id/{id}"""
        self.svc.update_patch_envelope_v1(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/patch-envelope/id/test-id", args[0][0])

    def test_update_volume_instance(self):
        """update_volume_instance -> PUT /v1/volumes/instances/id/{id}"""
        self.svc.update_volume_instance(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/volumes/instances/id/test-id", args[0][0])

    def test_uplink_image(self):
        """uplink_image -> PUT /v1/apps/images/id/{id}/uplink"""
        self.svc.uplink_image(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/images/id/test-id/uplink", args[0][0])

    def test_upload_artifact(self):
        """upload_artifact -> PUT /v1/artifacts/id/{id}/upload/chunked"""
        self.svc.upload_artifact(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/artifacts/id/test-id/upload/chunked", args[0][0])

    def test_upload_image_chunked(self):
        """upload_image_chunked -> PUT /v1/apps/images/name/{name}/upload/chunked"""
        self.svc.upload_image_chunked(name="test-name", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/images/name/test-name/upload/chunked", args[0][0])

    def test_upload_image_file(self):
        """upload_image_file -> PUT /v1/apps/images/name/{name}/upload/file"""
        self.svc.upload_image_file(name="test-name", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/apps/images/name/test-name/upload/file", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 123)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_cli.py

```python
#!/usr/bin/env python3
"""Unit tests for scripts/zededa.py — CLI entrypoint."""

import json
import os
import sys
import unittest
from unittest.mock import patch, MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.zededa import main, _load_body, _out


class TestLoadBody(unittest.TestCase):
    """JSON body loading from --body and --body-file."""

    def test_body_string(self):
        args = MagicMock()
        args.body = '{"name": "test"}'
        args.body_file = None
        result = _load_body(args)
        self.assertEqual(result, {"name": "test"})

    def test_body_file(self):
        import tempfile
        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump({"key": "value"}, f)
            f.flush()
            args = MagicMock()
            args.body = None
            args.body_file = f.name
            result = _load_body(args)
            self.assertEqual(result, {"key": "value"})
        os.unlink(f.name)

    def test_neither(self):
        args = MagicMock()
        args.body = None
        args.body_file = None
        result = _load_body(args)
        self.assertIsNone(result)


class TestOut(unittest.TestCase):
    """Pretty-print JSON output."""

    @patch("builtins.print")
    def test_out_prints_json(self, mock_print):
        _out({"status": "ok"})
        mock_print.assert_called_once()
        output = mock_print.call_args[0][0]
        parsed = json.loads(output)
        self.assertEqual(parsed["status"], "ok")


class TestCLIHelp(unittest.TestCase):
    """CLI argument parsing."""

    def test_help_exits_cleanly(self):
        with patch("sys.argv", ["zededa", "--help"]):
            with self.assertRaises(SystemExit) as ctx:
                main()
            self.assertEqual(ctx.exception.code, 0)

    def test_node_help(self):
        with patch("sys.argv", ["zededa", "node", "--help"]):
            with self.assertRaises(SystemExit) as ctx:
                main()
            self.assertEqual(ctx.exception.code, 0)

    def test_app_help(self):
        with patch("sys.argv", ["zededa", "app", "--help"]):
            with self.assertRaises(SystemExit) as ctx:
                main()
            self.assertEqual(ctx.exception.code, 0)

    def test_no_service_shows_error(self):
        with patch("sys.argv", ["zededa"]):
            with self.assertRaises(SystemExit) as ctx:
                main()
            self.assertNotEqual(ctx.exception.code, 0)


class TestCLIDispatch(unittest.TestCase):
    """CLI dispatches to correct service method."""

    @patch("scripts.zededa.NodeService")
    @patch("scripts.zededa.ZededaClient")
    def test_node_list_devices(self, MockClient, MockNode):
        mock_svc = MagicMock()
        mock_svc.query_edge_nodes.return_value = {"list": []}
        MockNode.return_value = mock_svc

        with patch("sys.argv", ["zededa", "node", "list-devices"]):
            with patch("builtins.print"):
                main()
        mock_svc.query_edge_nodes.assert_called_once()

    @patch("scripts.zededa.UserService")
    @patch("scripts.zededa.ZededaClient")
    def test_user_whoami(self, MockClient, MockUser):
        mock_svc = MagicMock()
        mock_svc.get_user_self.return_value = {"name": "me"}
        MockUser.return_value = mock_svc

        with patch("sys.argv", ["zededa", "user", "whoami"]):
            with patch("builtins.print"):
                main()
        mock_svc.get_user_self.assert_called_once()


if __name__ == "__main__":
    unittest.main()
```

### tests/test_client.py

```python
#!/usr/bin/env python3
"""Unit tests for scripts/client.py — HTTP client, auth, URL building, retry."""

import io
import json
import os
import unittest
from unittest.mock import patch, MagicMock

# Ensure token is set before importing client
os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token-for-unit-tests")

from scripts.client import ZededaClient, DEFAULT_BASE_URL, MAX_RETRIES
from scripts.errors import (
    ZededaAuthError,
    ZededaError,
    ZededaNotFoundError,
    ZededaServerError,
    ZededaValidationError,
)


class TestClientInit(unittest.TestCase):
    """Client initialization and auth validation."""

    def test_init_with_explicit_token(self):
        c = ZededaClient(token="my-token")
        self.assertEqual(c.token, "my-token")
        self.assertEqual(c.base_url, DEFAULT_BASE_URL)

    def test_init_with_env_token(self):
        with patch.dict(os.environ, {"ZEDEDA_API_TOKEN": "env-tok"}):
            c = ZededaClient()
            self.assertEqual(c.token, "env-tok")

    def test_init_with_custom_base_url(self):
        c = ZededaClient(token="t", base_url="https://custom.local/api/")
        self.assertEqual(c.base_url, "https://custom.local/api")  # trailing / stripped

    def test_init_raises_without_token(self):
        with patch.dict(os.environ, {}, clear=True):
            os.environ.pop("ZEDEDA_API_TOKEN", None)
            with self.assertRaises(ZededaAuthError):
                ZededaClient(token="")


class TestBuildUrl(unittest.TestCase):
    """URL construction."""

    def setUp(self):
        self.c = ZededaClient(token="tok")

    def test_simple_path(self):
        url = self.c._build_url("/v1/devices")
        self.assertEqual(url, f"{DEFAULT_BASE_URL}/v1/devices")

    def test_path_without_leading_slash(self):
        url = self.c._build_url("v1/devices")
        self.assertEqual(url, f"{DEFAULT_BASE_URL}/v1/devices")

    def test_query_params(self):
        url = self.c._build_url("/v1/devices", query={"summary": True, "pageSize": 10})
        self.assertIn("summary=True", url)
        self.assertIn("pageSize=10", url)
        self.assertIn("?", url)

    def test_none_query_values_dropped(self):
        url = self.c._build_url("/v1/devices", query={"keep": "yes", "drop": None})
        self.assertIn("keep=yes", url)
        self.assertNotIn("drop", url)

    def test_empty_query(self):
        url = self.c._build_url("/v1/devices", query={})
        self.assertNotIn("?", url)


class TestSanitise(unittest.TestCase):
    """Token redaction in log output."""

    def test_token_is_redacted(self):
        result = ZededaClient._sanitise("Bearer secret123 in url", "secret123")
        self.assertNotIn("secret123", result)
        self.assertIn("***REDACTED***", result)

    def test_empty_token_no_change(self):
        result = ZededaClient._sanitise("no token here", "")
        self.assertEqual(result, "no token here")

    def test_multiple_occurrences(self):
        result = ZededaClient._sanitise("tok tok tok", "tok")
        self.assertEqual(result.count("***REDACTED***"), 3)


class TestConvenienceWrappers(unittest.TestCase):
    """GET/POST/PUT/DELETE/PATCH delegate to request()."""

    def setUp(self):
        self.c = ZededaClient(token="tok")
        self.c.request = MagicMock(return_value={"ok": True})

    def test_get(self):
        self.c.get("/v1/devices", query={"x": 1})
        self.c.request.assert_called_once_with("GET", "/v1/devices", query={"x": 1})

    def test_post(self):
        self.c.post("/v1/devices", body={"name": "d1"})
        self.c.request.assert_called_once_with("POST", "/v1/devices", body={"name": "d1"}, query=None)

    def test_put(self):
        self.c.put("/v1/devices/id/abc", body={"a": 1})
        self.c.request.assert_called_once_with("PUT", "/v1/devices/id/abc", body={"a": 1}, query=None)

    def test_delete(self):
        self.c.delete("/v1/devices/id/abc")
        self.c.request.assert_called_once_with("DELETE", "/v1/devices/id/abc", query=None)

    def test_patch(self):
        self.c.patch("/v1/devices/id/abc", body={"b": 2})
        self.c.request.assert_called_once_with("PATCH", "/v1/devices/id/abc", body={"b": 2}, query=None)


class TestRequest(unittest.TestCase):
    """HTTP request execution, JSON parsing, and error handling."""

    def setUp(self):
        self.c = ZededaClient(token="tok")

    def _mock_urlopen(self, body: str = '{"ok":true}', status: int = 200):
        """Create a mock context manager for urllib.request.urlopen."""
        mock_resp = MagicMock()
        mock_resp.read.return_value = body.encode("utf-8")
        mock_resp.status = status
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)
        return mock_resp

    @patch("scripts.client.urllib.request.urlopen")
    def test_successful_get(self, mock_urlopen):
        mock_urlopen.return_value = self._mock_urlopen('{"items": []}')
        result = self.c.request("GET", "/v1/devices")
        self.assertEqual(result, {"items": []})

    @patch("scripts.client.urllib.request.urlopen")
    def test_empty_response_returns_empty_dict(self, mock_urlopen):
        mock_urlopen.return_value = self._mock_urlopen("  ")
        result = self.c.request("GET", "/v1/ping")
        self.assertEqual(result, {})

    @patch("scripts.client.urllib.request.urlopen")
    def test_non_json_returns_raw(self, mock_urlopen):
        mock_urlopen.return_value = self._mock_urlopen("<html>ok</html>")
        result = self.c.request("GET", "/health")
        self.assertIn("raw", result)

    @patch("scripts.client.urllib.request.urlopen")
    def test_post_with_body(self, mock_urlopen):
        mock_urlopen.return_value = self._mock_urlopen('{"id":"new"}')
        result = self.c.request("POST", "/v1/devices", body={"name": "test"})
        self.assertEqual(result, {"id": "new"})
        call_args = mock_urlopen.call_args[0][0]
        self.assertEqual(call_args.method, "POST")
        self.assertIsNotNone(call_args.data)

    @patch("scripts.client.urllib.request.urlopen")
    def test_404_raises_not_found(self, mock_urlopen):
        import urllib.error
        err_resp = io.BytesIO(b'{"error":"not found"}')
        mock_urlopen.side_effect = urllib.error.HTTPError(
            url="http://test", code=404, msg="Not Found",
            hdrs={}, fp=err_resp
        )
        with self.assertRaises(ZededaNotFoundError):
            self.c.request("GET", "/v1/devices/id/bad")

    @patch("scripts.client.urllib.request.urlopen")
    def test_400_raises_validation(self, mock_urlopen):
        import urllib.error
        err_resp = io.BytesIO(b'{"error":"bad request"}')
        mock_urlopen.side_effect = urllib.error.HTTPError(
            url="http://test", code=400, msg="Bad Request",
            hdrs={}, fp=err_resp
        )
        with self.assertRaises(ZededaValidationError):
            self.c.request("POST", "/v1/devices", body={})

    @patch("scripts.client.urllib.request.urlopen")
    @patch("scripts.client.time.sleep")  # don't actually sleep
    def test_500_retries_then_raises(self, mock_sleep, mock_urlopen):
        import urllib.error
        err_resp = io.BytesIO(b'{"error":"internal"}')
        mock_urlopen.side_effect = urllib.error.HTTPError(
            url="http://test", code=500, msg="Internal",
            hdrs={}, fp=err_resp
        )
        with self.assertRaises(ZededaServerError):
            self.c.request("GET", "/v1/devices")
        # Should have retried MAX_RETRIES times + 1 original = MAX_RETRIES + 1 calls
        self.assertEqual(mock_urlopen.call_count, MAX_RETRIES + 1)

    @patch("scripts.client.urllib.request.urlopen")
    @patch("scripts.client.time.sleep")
    def test_429_retries(self, mock_sleep, mock_urlopen):
        import urllib.error
        # First two calls fail with 429, then succeed
        err_resp1 = io.BytesIO(b'{"error":"rate limit"}')
        err_resp2 = io.BytesIO(b'{"error":"rate limit"}')
        mock_urlopen.side_effect = [
            urllib.error.HTTPError(url="", code=429, msg="Rate Limit", hdrs={}, fp=err_resp1),
            urllib.error.HTTPError(url="", code=429, msg="Rate Limit", hdrs={}, fp=err_resp2),
            self._mock_urlopen('{"ok":true}'),
        ]
        result = self.c.request("GET", "/v1/devices")
        self.assertEqual(result, {"ok": True})
        self.assertEqual(mock_urlopen.call_count, 3)

    @patch("scripts.client.urllib.request.urlopen")
    def test_auth_header_included(self, mock_urlopen):
        mock_urlopen.return_value = self._mock_urlopen("{}")
        self.c.request("GET", "/v1/devices")
        req_obj = mock_urlopen.call_args[0][0]
        self.assertEqual(req_obj.get_header("Authorization"), "Bearer tok")

    @patch("scripts.client.urllib.request.urlopen")
    def test_generic_exception_raises_zededa_error(self, mock_urlopen):
        mock_urlopen.side_effect = ConnectionError("connection reset")
        with self.assertRaises(ZededaError):
            self.c.request("GET", "/v1/devices")


if __name__ == "__main__":
    unittest.main()
```

### tests/test_diag_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in DiagService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.diag_service import DiagService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestDiagService(unittest.TestCase):
    """One test per method in DiagService (21 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = DiagService(self.mc)

    def test_check_cloud_health(self):
        """check_cloud_health -> GET ?"""
        self.svc.check_cloud_health(version="test-version")
        self.mc.get.assert_called()

    def test_check_microservice_health(self):
        """check_microservice_health -> POST /v1/hello"""
        self.svc.check_microservice_health(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/hello", args[0][0])

    def test_get_cloud_audit_log(self):
        """get_cloud_audit_log -> GET /v1/cloud/audit"""
        self.svc.get_cloud_audit_log()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cloud/audit", args[0][0])

    def test_get_cloud_status(self):
        """get_cloud_status -> GET /v1/cloud/status"""
        self.svc.get_cloud_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cloud/status", args[0][0])

    def test_get_device_app_instances_summary(self):
        """get_device_app_instances_summary -> GET /v1/devices/id/{id}/apps/summary"""
        self.svc.get_device_app_instances_summary(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/apps/summary", args[0][0])

    def test_get_device_network_details(self):
        """get_device_network_details -> GET /v1/devices/id/{id}/network"""
        self.svc.get_device_network_details(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/network", args[0][0])

    def test_get_device_status_summary(self):
        """get_device_status_summary -> GET /v1/devices/id/{id}/status/summary"""
        self.svc.get_device_status_summary(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/status/summary", args[0][0])

    def test_get_device_twin_bootstrap_config(self):
        """get_device_twin_bootstrap_config -> GET /v1/devices/id/{id}/config/bootstrap"""
        self.svc.get_device_twin_bootstrap_config(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/config/bootstrap", args[0][0])

    def test_get_device_twin_bootstrap_config_by_name(self):
        """get_device_twin_bootstrap_config_by_name -> GET /v1/devices/name/{name}/config/bootstrap"""
        self.svc.get_device_twin_bootstrap_config_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/config/bootstrap", args[0][0])

    def test_get_device_twin_config(self):
        """get_device_twin_config -> GET /v1/devices/id/{id}/config"""
        self.svc.get_device_twin_config(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/config", args[0][0])

    def test_get_device_twin_config_by_name(self):
        """get_device_twin_config_by_name -> GET /v1/devices/name/{name}/config"""
        self.svc.get_device_twin_config_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/config", args[0][0])

    def test_get_device_twin_next_config(self):
        """get_device_twin_next_config -> GET /v1/devices/id/{id}/config/next"""
        self.svc.get_device_twin_next_config(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/config/next", args[0][0])

    def test_get_device_twin_next_config_by_name(self):
        """get_device_twin_next_config_by_name -> GET /v1/devices/name/{name}/config/next"""
        self.svc.get_device_twin_next_config_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/config/next", args[0][0])

    def test_get_device_twin_offline_config_by_name(self):
        """get_device_twin_offline_config_by_name -> GET /v1/devices/name/{name}/config/offline"""
        self.svc.get_device_twin_offline_config_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/config/offline", args[0][0])

    def test_get_device_twin_offline_next_config(self):
        """get_device_twin_offline_next_config -> GET /v1/devices/id/{id}/config/offline"""
        self.svc.get_device_twin_offline_next_config(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/config/offline", args[0][0])

    def test_get_device_volume_details(self):
        """get_device_volume_details -> GET /v1/devices/id/{id}/volumes"""
        self.svc.get_device_volume_details(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/volumes", args[0][0])

    def test_get_events_timeline(self):
        """get_events_timeline -> GET /v1/events"""
        self.svc.get_events_timeline(objname="test-objname", objid="test-objid", objtype="test-objtype")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/events", args[0][0])

    def test_get_events_top_users(self):
        """get_events_top_users -> GET /v1/events/topUsers"""
        self.svc.get_events_top_users()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/events/topUsers", args[0][0])

    def test_get_resource_metrics_timeline(self):
        """get_resource_metrics_timeline -> GET /v1/events/timeSeries/{mType}"""
        self.svc.get_resource_metrics_timeline(mType="test-mType", objtype="test-objtype", objname="test-objname", startTime="test-startTime", endTime="test-endTime")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/events/timeSeries/test-mType", args[0][0])

    def test_get_resource_metrics_timeline_v2(self):
        """get_resource_metrics_timeline_v2 -> GET /v1/timeSeries/{mType}"""
        self.svc.get_resource_metrics_timeline_v2(mType="test-mType", objtype="test-objtype", objname="test-objname", startTime="test-startTime", endTime="test-endTime")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/timeSeries/test-mType", args[0][0])

    def test_regen_device_config(self):
        """regen_device_config -> PUT /v1/devices/id/{id}/config"""
        self.svc.regen_device_config(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/config", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 21)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_errors.py

```python
#!/usr/bin/env python3
"""Unit tests for scripts/errors.py — error hierarchy and status mapping."""

import unittest

from scripts.errors import (
    ZededaError,
    ZededaAuthError,
    ZededaValidationError,
    ZededaNotFoundError,
    ZededaConflictError,
    ZededaRateLimitError,
    ZededaServerError,
    NodeServiceError,
    NodeClusterServiceError,
    AppServiceError,
    AppProfileServiceError,
    StorageServiceError,
    NetworkServiceError,
    OrchestrationServiceError,
    KubernetesServiceError,
    DiagServiceError,
    JobServiceError,
    UserServiceError,
    error_for_status,
    STATUS_ERROR_MAP,
)


class TestErrorHierarchy(unittest.TestCase):
    """All custom errors descend from ZededaError."""

    def test_base_error_is_exception(self):
        self.assertTrue(issubclass(ZededaError, Exception))

    def test_http_errors_inherit_base(self):
        for cls in (ZededaAuthError, ZededaValidationError,
                    ZededaNotFoundError, ZededaConflictError,
                    ZededaRateLimitError, ZededaServerError):
            with self.subTest(cls=cls.__name__):
                self.assertTrue(issubclass(cls, ZededaError))

    def test_service_errors_inherit_base(self):
        service_errors = (
            NodeServiceError, NodeClusterServiceError, AppServiceError,
            AppProfileServiceError, StorageServiceError, NetworkServiceError,
            OrchestrationServiceError, KubernetesServiceError,
            DiagServiceError, JobServiceError, UserServiceError,
        )
        for cls in service_errors:
            with self.subTest(cls=cls.__name__):
                self.assertTrue(issubclass(cls, ZededaError))


class TestZededaErrorFields(unittest.TestCase):
    """ZededaError captures rich context."""

    def test_fields_are_stored(self):
        err = ZededaError(
            "something failed",
            endpoint="/v1/devices",
            method="GET",
            status_code=500,
            response_body='{"error":"bad"}',
            request_params={"id": "abc"},
        )
        self.assertEqual(str(err), "something failed")
        self.assertEqual(err.endpoint, "/v1/devices")
        self.assertEqual(err.method, "GET")
        self.assertEqual(err.status_code, 500)
        self.assertEqual(err.response_body, '{"error":"bad"}')
        self.assertEqual(err.request_params, {"id": "abc"})
        self.assertIn("Z", err.timestamp)

    def test_to_dict(self):
        err = ZededaError("msg", endpoint="/v1/foo", method="POST", status_code=400)
        d = err.to_dict()
        self.assertEqual(d["error_type"], "ZededaError")
        self.assertEqual(d["message"], "msg")
        self.assertEqual(d["endpoint"], "/v1/foo")
        self.assertEqual(d["method"], "POST")
        self.assertEqual(d["status_code"], 400)
        self.assertIn("timestamp", d)

    def test_defaults(self):
        err = ZededaError("x")
        self.assertEqual(err.endpoint, "")
        self.assertEqual(err.method, "")
        self.assertEqual(err.status_code, 0)
        self.assertEqual(err.response_body, "")
        self.assertEqual(err.request_params, {})


class TestErrorForStatus(unittest.TestCase):
    """error_for_status maps HTTP codes to error classes."""

    def test_400_validation(self):
        err = error_for_status(400, message="bad request")
        self.assertIsInstance(err, ZededaValidationError)

    def test_401_auth(self):
        err = error_for_status(401, message="unauthorized")
        self.assertIsInstance(err, ZededaAuthError)

    def test_403_auth(self):
        err = error_for_status(403, message="forbidden")
        self.assertIsInstance(err, ZededaAuthError)

    def test_404_not_found(self):
        err = error_for_status(404, message="not found")
        self.assertIsInstance(err, ZededaNotFoundError)

    def test_409_conflict(self):
        err = error_for_status(409, message="conflict")
        self.assertIsInstance(err, ZededaConflictError)

    def test_429_rate_limit(self):
        err = error_for_status(429, message="rate limit")
        self.assertIsInstance(err, ZededaRateLimitError)

    def test_500_server(self):
        err = error_for_status(500, message="server error")
        self.assertIsInstance(err, ZededaServerError)

    def test_502_server(self):
        err = error_for_status(502, message="bad gateway")
        self.assertIsInstance(err, ZededaServerError)

    def test_503_server(self):
        err = error_for_status(503, message="unavailable")
        self.assertIsInstance(err, ZededaServerError)

    def test_unknown_code_falls_back_to_base(self):
        err = error_for_status(418, message="teapot")
        self.assertIsInstance(err, ZededaError)
        self.assertNotIsInstance(err, ZededaServerError)

    def test_status_error_map_keys(self):
        self.assertIn(400, STATUS_ERROR_MAP)
        self.assertIn(401, STATUS_ERROR_MAP)
        self.assertIn(403, STATUS_ERROR_MAP)
        self.assertIn(404, STATUS_ERROR_MAP)
        self.assertIn(409, STATUS_ERROR_MAP)
        self.assertIn(429, STATUS_ERROR_MAP)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_job_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in JobService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.job_service import JobService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestJobService(unittest.TestCase):
    """One test per method in JobService (17 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = JobService(self.mc)

    def test_bulk_create_edge_application_instances(self):
        """bulk_create_edge_application_instances -> PUT /v1/jobs/apps/instances/create"""
        self.svc.bulk_create_edge_application_instances(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/apps/instances/create", args[0][0])

    def test_bulk_import_edge_applications(self):
        """bulk_import_edge_applications -> PUT /v1/jobs/apps/bundles/import"""
        self.svc.bulk_import_edge_applications(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/apps/bundles/import", args[0][0])

    def test_bulk_import_hardware_models(self):
        """bulk_import_hardware_models -> PUT /v1/jobs/models/import"""
        self.svc.bulk_import_hardware_models(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/models/import", args[0][0])

    def test_bulk_refresh_and_purge_edge_application_instances(self):
        """bulk_refresh_and_purge_edge_application_instances -> PUT /v1/jobs/apps/instances/refresh/purge"""
        self.svc.bulk_refresh_and_purge_edge_application_instances(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/apps/instances/refresh/purge", args[0][0])

    def test_bulk_refresh_edge_application_instances(self):
        """bulk_refresh_edge_application_instances -> PUT /v1/jobs/apps/instances/refresh"""
        self.svc.bulk_refresh_edge_application_instances(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/apps/instances/refresh", args[0][0])

    def test_bulk_update_edge_node_base_os(self):
        """bulk_update_edge_node_base_os -> PUT /v1/jobs/devices/baseos/upgrade"""
        self.svc.bulk_update_edge_node_base_os(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/devices/baseos/upgrade", args[0][0])

    def test_bulk_update_edge_node_base_os_retry(self):
        """bulk_update_edge_node_base_os_retry -> PUT /v1/jobs/devices/baseos/upgrade/retry"""
        self.svc.bulk_update_edge_node_base_os_retry(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/devices/baseos/upgrade/retry", args[0][0])

    def test_bulk_update_edge_node_deployment_tag(self):
        """bulk_update_edge_node_deployment_tag -> PUT /v1/jobs/devices/deployment/tags"""
        self.svc.bulk_update_edge_node_deployment_tag(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/devices/deployment/tags", args[0][0])

    def test_bulk_update_edge_node_project(self):
        """bulk_update_edge_node_project -> PUT /v1/jobs/devices/project/target"""
        self.svc.bulk_update_edge_node_project(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/devices/project/target", args[0][0])

    def test_bulk_update_edge_node_tags(self):
        """bulk_update_edge_node_tags -> PUT /v1/jobs/devices/tags"""
        self.svc.bulk_update_edge_node_tags(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/devices/tags", args[0][0])

    def test_create_job(self):
        """create_job -> POST /v1/jobs"""
        self.svc.create_job(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/jobs", args[0][0])

    def test_delete_job(self):
        """delete_job -> DELETE /v1/jobs/id/{id}/objectType/{objectType}"""
        self.svc.delete_job(id="test-id", objectType="test-objectType")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/jobs/id/test-id/objectType/test-objectType", args[0][0])

    def test_get_job(self):
        """get_job -> GET /v1/jobs/id/{id}/objectType/{objectType}"""
        self.svc.get_job(id="test-id", objectType="test-objectType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/jobs/id/test-id/objectType/test-objectType", args[0][0])

    def test_get_job_by_id(self):
        """get_job_by_id -> GET /v1/jobs/id/{id}"""
        self.svc.get_job_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/jobs/id/test-id", args[0][0])

    def test_get_job_by_name(self):
        """get_job_by_name -> GET /v1/jobs/name/{name}/objectType/{objectType}"""
        self.svc.get_job_by_name(name="test-name", objectType="test-objectType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/jobs/name/test-name/objectType/test-objectType", args[0][0])

    def test_query_jobs(self):
        """query_jobs -> GET /v1/jobs"""
        self.svc.query_jobs()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/jobs", args[0][0])

    def test_update_job(self):
        """update_job -> PUT /v1/jobs/id/{id}"""
        self.svc.update_job(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/jobs/id/test-id", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 17)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_kubernetes_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in KubernetesService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.kubernetes_service import KubernetesService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestKubernetesService(unittest.TestCase):
    """One test per method in KubernetesService (36 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = KubernetesService(self.mc)

    def test_create_cluster_group(self):
        """create_cluster_group -> POST /v1/zks/cluster/groups"""
        self.svc.create_cluster_group(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/zks/cluster/groups", args[0][0])

    def test_create_deployment(self):
        """create_deployment -> POST /v1/cluster/instances/kubernetes/deployments"""
        self.svc.create_deployment(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/deployments", args[0][0])

    def test_create_git_repo(self):
        """create_git_repo -> POST /v1/cluster/instances/kubernetes/gitrepos"""
        self.svc.create_git_repo(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/gitrepos", args[0][0])

    def test_create_helm_chart(self):
        """create_helm_chart -> POST /v1/cluster/instances/kubernetes/helm/charts"""
        self.svc.create_helm_chart()
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/charts", args[0][0])

    def test_create_private_repo(self):
        """create_private_repo -> POST /v1/cluster/instances/kubernetes/helm/repository"""
        self.svc.create_private_repo(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/repository", args[0][0])

    def test_create_secret(self):
        """create_secret -> POST /v1/cluster/instances/kubernetes/secrets"""
        self.svc.create_secret(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/secrets", args[0][0])

    def test_create_zks_instance(self):
        """create_zks_instance -> POST /v1/zks/instances"""
        self.svc.create_zks_instance(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/zks/instances", args[0][0])

    def test_delete_cluster_group(self):
        """delete_cluster_group -> DELETE /v1/zks/cluster/groups/id/{clusterGroupId}"""
        self.svc.delete_cluster_group(clusterGroupId="test-clusterGroupId")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/zks/cluster/groups/id/test-clusterGroupId", args[0][0])

    def test_delete_deployment(self):
        """delete_deployment -> DELETE /v1/cluster/instances/kubernetes/deployments/id/{deploymentId}"""
        self.svc.delete_deployment(deploymentId="test-deploymentId")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/deployments/id/test-deploymentId", args[0][0])

    def test_delete_git_repo(self):
        """delete_git_repo -> DELETE /v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}"""
        self.svc.delete_git_repo(gitrepoId="test-gitrepoId")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/gitrepos/id/test-gitrepoId", args[0][0])

    def test_delete_helm_chart(self):
        """delete_helm_chart -> DELETE /v1/cluster/instances/kubernetes/helm/charts/name/{chartName}"""
        self.svc.delete_helm_chart(chartName="test-chartName")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/charts/name/test-chartName", args[0][0])

    def test_delete_private_repo(self):
        """delete_private_repo -> DELETE /v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}"""
        self.svc.delete_private_repo(privateRepoId="test-privateRepoId")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/repository/id/test-privateRepoId", args[0][0])

    def test_delete_zks_instance(self):
        """delete_zks_instance -> DELETE /v1/zks/instances/id/{zksId}"""
        self.svc.delete_zks_instance(zksId="test-zksId")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/zks/instances/id/test-zksId", args[0][0])

    def test_get_cluster_group_manifest(self):
        """get_cluster_group_manifest -> GET /v1/zks/cluster/groups/manifest"""
        self.svc.get_cluster_group_manifest()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/zks/cluster/groups/manifest", args[0][0])

    def test_get_cluster_groups_status(self):
        """get_cluster_groups_status -> GET /v1/zks/cluster/groups/status"""
        self.svc.get_cluster_groups_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/zks/cluster/groups/status", args[0][0])

    def test_get_deployment(self):
        """get_deployment -> GET /v1/cluster/instances/kubernetes/deployments/id/{deploymentId}"""
        self.svc.get_deployment(deploymentId="test-deploymentId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/deployments/id/test-deploymentId", args[0][0])

    def test_get_git_repo(self):
        """get_git_repo -> GET /v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}"""
        self.svc.get_git_repo(gitrepoId="test-gitrepoId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/gitrepos/id/test-gitrepoId", args[0][0])

    def test_get_helm_chart(self):
        """get_helm_chart -> GET ?"""
        self.svc.get_helm_chart(chartName="test-chartName", chartVersion="test-chartVersion", repoIdentifier="test-repoIdentifier")
        self.mc.get.assert_called()

    def test_get_private_repo(self):
        """get_private_repo -> GET /v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}"""
        self.svc.get_private_repo(privateRepoId="test-privateRepoId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/repository/id/test-privateRepoId", args[0][0])

    def test_get_private_repo_charts(self):
        """get_private_repo_charts -> GET /v1/cluster/instances/kubernetes/helm/repository/id/{privateRepoId}/charts"""
        self.svc.get_private_repo_charts(privateRepoId="test-privateRepoId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/repository/id/test-privateRepoId/charts", args[0][0])

    def test_get_secret(self):
        """get_secret -> GET /v1/cluster/instances/kubernetes/secrets/id/{secretId}"""
        self.svc.get_secret(secretId="test-secretId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/secrets/id/test-secretId", args[0][0])

    def test_get_zks_instance(self):
        """get_zks_instance -> GET /v1/zks/instances/id/{zksId}"""
        self.svc.get_zks_instance(zksId="test-zksId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/zks/instances/id/test-zksId", args[0][0])

    def test_get_zks_instance_by_name(self):
        """get_zks_instance_by_name -> GET /v1/zks/instances/name/{zksName}"""
        self.svc.get_zks_instance_by_name(zksName="test-zksName")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/zks/instances/name/test-zksName", args[0][0])

    def test_get_zks_instances_status(self):
        """get_zks_instances_status -> GET /v1/zks/instances/status"""
        self.svc.get_zks_instances_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/zks/instances/status", args[0][0])

    def test_list_deployments(self):
        """list_deployments -> GET /v1/cluster/instances/kubernetes/deployments"""
        self.svc.list_deployments()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/deployments", args[0][0])

    def test_list_git_repos(self):
        """list_git_repos -> GET /v1/cluster/instances/kubernetes/gitrepos"""
        self.svc.list_git_repos()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/gitrepos", args[0][0])

    def test_list_helm_charts(self):
        """list_helm_charts -> GET /v1/cluster/instances/kubernetes/helm/charts"""
        self.svc.list_helm_charts()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/charts", args[0][0])

    def test_list_private_repos(self):
        """list_private_repos -> GET /v1/cluster/instances/kubernetes/helm/repository"""
        self.svc.list_private_repos()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/repository", args[0][0])

    def test_list_secrets(self):
        """list_secrets -> GET /v1/cluster/instances/kubernetes/secrets"""
        self.svc.list_secrets()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/secrets", args[0][0])

    def test_list_zks_instances(self):
        """list_zks_instances -> GET /v1/zks/instances"""
        self.svc.list_zks_instances()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/zks/instances", args[0][0])

    def test_update_deployment(self):
        """update_deployment -> PUT /v1/cluster/instances/kubernetes/deployments/id/{deploymentId}"""
        self.svc.update_deployment(deploymentId="test-deploymentId", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/deployments/id/test-deploymentId", args[0][0])

    def test_update_git_repo(self):
        """update_git_repo -> PUT /v1/cluster/instances/kubernetes/gitrepos/id/{gitrepoId}"""
        self.svc.update_git_repo(gitrepoId="test-gitrepoId", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/gitrepos/id/test-gitrepoId", args[0][0])

    def test_update_helm_chart(self):
        """update_helm_chart -> PUT ?"""
        self.svc.update_helm_chart(chartName="test-chartName", chartVersion="test-chartVersion", body={"test": True})
        self.mc.put.assert_called()

    def test_update_private_repo(self):
        """update_private_repo -> PUT /v1/cluster/instances/kubernetes/helm/repository/id/{id}"""
        self.svc.update_private_repo(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/kubernetes/helm/repository/id/test-id", args[0][0])

    def test_update_zks_instance_nodes(self):
        """update_zks_instance_nodes -> PUT /v1/zks/instances/id/{zksId}/nodes"""
        self.svc.update_zks_instance_nodes(zksId="test-zksId", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/zks/instances/id/test-zksId/nodes", args[0][0])

    def test_upgrade_zks_instance(self):
        """upgrade_zks_instance -> PUT /v1/zks/instances/id/{zksId}/upgrade"""
        self.svc.upgrade_zks_instance(zksId="test-zksId", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/zks/instances/id/test-zksId/upgrade", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 36)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_network_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in NetworkService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.network_service import NetworkService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestNetworkService(unittest.TestCase):
    """One test per method in NetworkService (16 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = NetworkService(self.mc)

    def test_create_network(self):
        """create_network -> POST /v1/networks"""
        self.svc.create_network(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/networks", args[0][0])

    def test_delete_network(self):
        """delete_network -> DELETE /v1/networks/id/{id}"""
        self.svc.delete_network(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/networks/id/test-id", args[0][0])

    def test_get_network(self):
        """get_network -> GET /v1/networks/id/{id}"""
        self.svc.get_network(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/id/test-id", args[0][0])

    def test_get_network_by_name(self):
        """get_network_by_name -> GET /v1/networks/name/{name}"""
        self.svc.get_network_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/name/test-name", args[0][0])

    def test_get_network_events(self):
        """get_network_events -> GET /v1/networks/id/{objid}/events"""
        self.svc.get_network_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/id/test-objid/events", args[0][0])

    def test_get_network_events_by_name(self):
        """get_network_events_by_name -> GET /v1/networks/name/{objname}/events"""
        self.svc.get_network_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/name/test-objname/events", args[0][0])

    def test_get_network_resource_metrics_by_id(self):
        """get_network_resource_metrics_by_id -> GET /v1/networks/id/{objid}/timeSeries/{mType}"""
        self.svc.get_network_resource_metrics_by_id(objid="test-objid", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/id/test-objid/timeSeries/test-mType", args[0][0])

    def test_get_network_resource_metrics_by_name(self):
        """get_network_resource_metrics_by_name -> GET /v1/networks/name/{objname}/timeSeries/{mType}"""
        self.svc.get_network_resource_metrics_by_name(objname="test-objname", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/name/test-objname/timeSeries/test-mType", args[0][0])

    def test_get_network_status(self):
        """get_network_status -> GET /v1/networks/id/{id}/status"""
        self.svc.get_network_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/id/test-id/status", args[0][0])

    def test_get_network_status_by_name(self):
        """get_network_status_by_name -> GET /v1/networks/name/{name}/status"""
        self.svc.get_network_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/name/test-name/status", args[0][0])

    def test_get_network_tags(self):
        """get_network_tags -> GET /v1/networks/tags"""
        self.svc.get_network_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/tags", args[0][0])

    def test_query_network_projects(self):
        """query_network_projects -> GET /v1/networks/projects"""
        self.svc.query_network_projects()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/projects", args[0][0])

    def test_query_network_status(self):
        """query_network_status -> GET /v1/networks/status"""
        self.svc.query_network_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/status", args[0][0])

    def test_query_network_status_config(self):
        """query_network_status_config -> GET /v1/networks/status-config"""
        self.svc.query_network_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks/status-config", args[0][0])

    def test_query_networks(self):
        """query_networks -> GET /v1/networks"""
        self.svc.query_networks()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/networks", args[0][0])

    def test_update_network(self):
        """update_network -> PUT /v1/networks/id/{id}"""
        self.svc.update_network(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/networks/id/test-id", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 16)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_node_cluster_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in NodeClusterService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.node_cluster_service import NodeClusterService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestNodeClusterService(unittest.TestCase):
    """One test per method in NodeClusterService (13 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = NodeClusterService(self.mc)

    def test_create_edge_node_cluster(self):
        """create_edge_node_cluster -> POST /v1/cluster/policies"""
        self.svc.create_edge_node_cluster(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cluster/policies", args[0][0])

    def test_delete_edge_node_cluster(self):
        """delete_edge_node_cluster -> DELETE /v1/cluster/policies/id/{id}"""
        self.svc.delete_edge_node_cluster(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/cluster/policies/id/test-id", args[0][0])

    def test_get_edge_node_cluster(self):
        """get_edge_node_cluster -> GET /v1/cluster/policies/id/{id}"""
        self.svc.get_edge_node_cluster(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/id/test-id", args[0][0])

    def test_get_edge_node_cluster_by_name(self):
        """get_edge_node_cluster_by_name -> GET /v1/cluster/policies/name/{name}"""
        self.svc.get_edge_node_cluster_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/name/test-name", args[0][0])

    def test_get_edge_node_cluster_events(self):
        """get_edge_node_cluster_events -> GET /v1/cluster/policies/id/{objid}/events"""
        self.svc.get_edge_node_cluster_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/id/test-objid/events", args[0][0])

    def test_get_edge_node_cluster_events_by_name(self):
        """get_edge_node_cluster_events_by_name -> GET /v1/cluster/policies/name/{objname}/events"""
        self.svc.get_edge_node_cluster_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/name/test-objname/events", args[0][0])

    def test_get_edge_node_cluster_status(self):
        """get_edge_node_cluster_status -> GET /v1/cluster/policies/id/{id}/status"""
        self.svc.get_edge_node_cluster_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/id/test-id/status", args[0][0])

    def test_get_edge_node_cluster_status_by_name(self):
        """get_edge_node_cluster_status_by_name -> GET /v1/cluster/policies/name/{name}/status"""
        self.svc.get_edge_node_cluster_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/name/test-name/status", args[0][0])

    def test_get_edge_node_cluster_tags(self):
        """get_edge_node_cluster_tags -> GET /v1/cluster/policies/tags"""
        self.svc.get_edge_node_cluster_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/tags", args[0][0])

    def test_query_edge_node_cluster_status(self):
        """query_edge_node_cluster_status -> GET /v1/cluster/policies/status"""
        self.svc.query_edge_node_cluster_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/status", args[0][0])

    def test_query_edge_node_cluster_status_config(self):
        """query_edge_node_cluster_status_config -> GET /v1/cluster/policies/status-config"""
        self.svc.query_edge_node_cluster_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies/status-config", args[0][0])

    def test_query_edge_node_clusters(self):
        """query_edge_node_clusters -> GET /v1/cluster/policies"""
        self.svc.query_edge_node_clusters()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/policies", args[0][0])

    def test_update_edge_node_cluster(self):
        """update_edge_node_cluster -> PUT /v1/cluster/policies/id/{id}"""
        self.svc.update_edge_node_cluster(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/policies/id/test-id", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 13)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_node_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in NodeService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.node_service import NodeService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestNodeService(unittest.TestCase):
    """One test per method in NodeService (91 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = NodeService(self.mc)

    def test_activate_edge_node(self):
        """activate_edge_node -> PUT /v1/devices/id/{id}/activate"""
        self.svc.activate_edge_node(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/activate", args[0][0])

    def test_apply_edge_node_config(self):
        """apply_edge_node_config -> PUT /v1/devices/id/{id}/apply"""
        self.svc.apply_edge_node_config(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/apply", args[0][0])

    def test_attest_edge_node(self):
        """attest_edge_node -> PUT /v1/devices/id/{id}/attest"""
        self.svc.attest_edge_node(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/attest", args[0][0])

    def test_create_brand(self):
        """create_brand -> POST /v1/brands"""
        self.svc.create_brand(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/brands", args[0][0])

    def test_create_deployment(self):
        """create_deployment -> POST /v2/projects/id/{projectId}/deployments"""
        self.svc.create_deployment(projectId="test-projectId", body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v2/projects/id/test-projectId/deployments", args[0][0])

    def test_create_edge_node(self):
        """create_edge_node -> POST /v1/devices"""
        self.svc.create_edge_node(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/devices", args[0][0])

    def test_create_edge_node_single_use_eve_image(self):
        """create_edge_node_single_use_eve_image -> POST /v1/devices/id/{id}/suimage"""
        self.svc.create_edge_node_single_use_eve_image(id="test-id", body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/devices/id/test-id/suimage", args[0][0])

    def test_create_hardware_model(self):
        """create_hardware_model -> POST /v1/sysmodels"""
        self.svc.create_hardware_model(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/sysmodels", args[0][0])

    def test_create_pcr_templates(self):
        """create_pcr_templates -> POST /v1/sysmodels/id/{id}/pcrtemplates"""
        self.svc.create_pcr_templates(id="test-id", body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/sysmodels/id/test-id/pcrtemplates", args[0][0])

    def test_create_project(self):
        """create_project -> POST /v1/projects"""
        self.svc.create_project(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/projects", args[0][0])

    def test_create_project_v2(self):
        """create_project_v2 -> POST /v2/projects"""
        self.svc.create_project_v2(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v2/projects", args[0][0])

    def test_deactivate_edge_node(self):
        """deactivate_edge_node -> PUT /v1/devices/id/{id}/deactivate"""
        self.svc.deactivate_edge_node(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/deactivate", args[0][0])

    def test_delete_all_deployments(self):
        """delete_all_deployments -> DELETE /v2/projects/id/{projectId}/deployments"""
        self.svc.delete_all_deployments(projectId="test-projectId")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v2/projects/id/test-projectId/deployments", args[0][0])

    def test_delete_brand(self):
        """delete_brand -> DELETE /v1/brands/id/{id}"""
        self.svc.delete_brand(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/brands/id/test-id", args[0][0])

    def test_delete_deployment(self):
        """delete_deployment -> DELETE /v2/projects/id/{projectId}/deployments/id/{id}"""
        self.svc.delete_deployment(projectId="test-projectId", id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v2/projects/id/test-projectId/deployments/id/test-id", args[0][0])

    def test_delete_edge_node(self):
        """delete_edge_node -> DELETE /v1/devices/id/{id}"""
        self.svc.delete_edge_node(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/devices/id/test-id", args[0][0])

    def test_delete_hardware_model(self):
        """delete_hardware_model -> DELETE /v1/sysmodels/id/{id}"""
        self.svc.delete_hardware_model(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/sysmodels/id/test-id", args[0][0])

    def test_delete_pcr_template(self):
        """delete_pcr_template -> DELETE /v1/pcrtemplates/id/{id}"""
        self.svc.delete_pcr_template(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/pcrtemplates/id/test-id", args[0][0])

    def test_delete_project(self):
        """delete_project -> DELETE /v1/projects/id/{id}"""
        self.svc.delete_project(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/projects/id/test-id", args[0][0])

    def test_disable_edge_node_debug(self):
        """disable_edge_node_debug -> PUT /v1/devices/id/{id}/debug/disable"""
        self.svc.disable_edge_node_debug(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/debug/disable", args[0][0])

    def test_disable_edge_node_edgeview(self):
        """disable_edge_node_edgeview -> PUT /v1/devices/id/{id}/edgeview/disable"""
        self.svc.disable_edge_node_edgeview(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/edgeview/disable", args[0][0])

    def test_enable_edge_node_debug(self):
        """enable_edge_node_debug -> PUT /v1/devices/id/{id}/debug/enable"""
        self.svc.enable_edge_node_debug(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/debug/enable", args[0][0])

    def test_enable_edge_node_edgeview(self):
        """enable_edge_node_edgeview -> PUT /v1/devices/id/{id}/edgeview/enable"""
        self.svc.enable_edge_node_edgeview(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/edgeview/enable", args[0][0])

    def test_get_brand(self):
        """get_brand -> GET /v1/brands/id/{id}"""
        self.svc.get_brand(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/brands/id/test-id", args[0][0])

    def test_get_brand_by_name(self):
        """get_brand_by_name -> GET /v1/brands/name/{name}"""
        self.svc.get_brand_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/brands/name/test-name", args[0][0])

    def test_get_deployment_by_id(self):
        """get_deployment_by_id -> GET /v2/projects/id/{projectId}/deployments/id/{id}"""
        self.svc.get_deployment_by_id(projectId="test-projectId", id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/projects/id/test-projectId/deployments/id/test-id", args[0][0])

    def test_get_deployments_by_project_id(self):
        """get_deployments_by_project_id -> GET /v2/projects/id/{projectId}/deployments"""
        self.svc.get_deployments_by_project_id(projectId="test-projectId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v2/projects/id/test-projectId/deployments", args[0][0])

    def test_get_device_interface_tags(self):
        """get_device_interface_tags -> GET /v1/devices/interfaces/tags"""
        self.svc.get_device_interface_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/interfaces/tags", args[0][0])

    def test_get_device_status_config(self):
        """get_device_status_config -> GET /v1/devices/status-config"""
        self.svc.get_device_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/status-config", args[0][0])

    def test_get_device_status_location(self):
        """get_device_status_location -> GET /v1/devices/status/locations"""
        self.svc.get_device_status_location()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/status/locations", args[0][0])

    def test_get_device_tags(self):
        """get_device_tags -> GET /v1/devices/tags"""
        self.svc.get_device_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/tags", args[0][0])

    def test_get_edge_node(self):
        """get_edge_node -> GET /v1/devices/id/{id}"""
        self.svc.get_edge_node(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id", args[0][0])

    def test_get_edge_node_attestation(self):
        """get_edge_node_attestation -> GET /v1/devices/id/{id}/attestation"""
        self.svc.get_edge_node_attestation(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/attestation", args[0][0])

    def test_get_edge_node_by_name(self):
        """get_edge_node_by_name -> GET /v1/devices/name/{name}"""
        self.svc.get_edge_node_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name", args[0][0])

    def test_get_edge_node_by_serial(self):
        """get_edge_node_by_serial -> GET /v1/devices/serial/{serialno}"""
        self.svc.get_edge_node_by_serial(serialno="test-serialno")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/serial/test-serialno", args[0][0])

    def test_get_edge_node_edgeview_clientscript(self):
        """get_edge_node_edgeview_clientscript -> GET /v1/devices/id/{id}/edgeview/clientscript"""
        self.svc.get_edge_node_edgeview_clientscript(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/edgeview/clientscript", args[0][0])

    def test_get_edge_node_edgeview_status(self):
        """get_edge_node_edgeview_status -> GET /v1/devices/id/{id}/status/edgeview"""
        self.svc.get_edge_node_edgeview_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/status/edgeview", args[0][0])

    def test_get_edge_node_edgeview_status_by_name(self):
        """get_edge_node_edgeview_status_by_name -> GET /v1/devices/name/{name}/status/edgeview"""
        self.svc.get_edge_node_edgeview_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/status/edgeview", args[0][0])

    def test_get_edge_node_events(self):
        """get_edge_node_events -> GET /v1/devices/id/{objid}/events"""
        self.svc.get_edge_node_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-objid/events", args[0][0])

    def test_get_edge_node_events_by_name(self):
        """get_edge_node_events_by_name -> GET /v1/devices/name/{objname}/events"""
        self.svc.get_edge_node_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-objname/events", args[0][0])

    def test_get_edge_node_info(self):
        """get_edge_node_info -> GET /v1/devices/id/{id}/status/info"""
        self.svc.get_edge_node_info(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/status/info", args[0][0])

    def test_get_edge_node_info_by_name(self):
        """get_edge_node_info_by_name -> GET /v1/devices/name/{name}/status/info"""
        self.svc.get_edge_node_info_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/status/info", args[0][0])

    def test_get_edge_node_onboarding(self):
        """get_edge_node_onboarding -> GET /v1/devices/id/{id}/onboarding"""
        self.svc.get_edge_node_onboarding(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/onboarding", args[0][0])

    def test_get_edge_node_raw_status(self):
        """get_edge_node_raw_status -> GET /v1/devices/id/{id}/status/metrics/raw"""
        self.svc.get_edge_node_raw_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/status/metrics/raw", args[0][0])

    def test_get_edge_node_raw_status_by_name(self):
        """get_edge_node_raw_status_by_name -> GET /v1/devices/name/{name}/status/metrics/raw"""
        self.svc.get_edge_node_raw_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/status/metrics/raw", args[0][0])

    def test_get_edge_node_resource_metrics_by_id(self):
        """get_edge_node_resource_metrics_by_id -> GET /v1/devices/id/{objid}/timeSeries/{mType}"""
        self.svc.get_edge_node_resource_metrics_by_id(objid="test-objid", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-objid/timeSeries/test-mType", args[0][0])

    def test_get_edge_node_resource_metrics_by_name(self):
        """get_edge_node_resource_metrics_by_name -> GET /v1/devices/name/{objname}/timeSeries/{mType}"""
        self.svc.get_edge_node_resource_metrics_by_name(objname="test-objname", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-objname/timeSeries/test-mType", args[0][0])

    def test_get_edge_node_single_use_eve_image(self):
        """get_edge_node_single_use_eve_image -> GET /v1/devices/id/{id}/suimage"""
        self.svc.get_edge_node_single_use_eve_image(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/suimage", args[0][0])

    def test_get_edge_node_single_use_eve_image_download_link(self):
        """get_edge_node_single_use_eve_image_download_link -> GET /v1/devices/id/{id}/suimage/link"""
        self.svc.get_edge_node_single_use_eve_image_download_link(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/suimage/link", args[0][0])

    def test_get_edge_node_status(self):
        """get_edge_node_status -> GET /v1/devices/id/{id}/status"""
        self.svc.get_edge_node_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/id/test-id/status", args[0][0])

    def test_get_edge_node_status_by_name(self):
        """get_edge_node_status_by_name -> GET /v1/devices/name/{name}/status"""
        self.svc.get_edge_node_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/name/test-name/status", args[0][0])

    def test_get_global_brand(self):
        """get_global_brand -> GET /v1/brands/global/id/{id}"""
        self.svc.get_global_brand(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/brands/global/id/test-id", args[0][0])

    def test_get_global_brand_by_name(self):
        """get_global_brand_by_name -> GET /v1/brands/global/name/{name}"""
        self.svc.get_global_brand_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/brands/global/name/test-name", args[0][0])

    def test_get_global_hardware_model(self):
        """get_global_hardware_model -> GET /v1/sysmodels/global/id/{id}"""
        self.svc.get_global_hardware_model(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels/global/id/test-id", args[0][0])

    def test_get_global_hardware_model_by_name(self):
        """get_global_hardware_model_by_name -> GET /v1/sysmodels/global/name/{name}"""
        self.svc.get_global_hardware_model_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels/global/name/test-name", args[0][0])

    def test_get_hardware_model(self):
        """get_hardware_model -> GET /v1/sysmodels/id/{id}"""
        self.svc.get_hardware_model(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels/id/test-id", args[0][0])

    def test_get_hardware_model_by_name(self):
        """get_hardware_model_by_name -> GET /v1/sysmodels/name/{name}"""
        self.svc.get_hardware_model_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels/name/test-name", args[0][0])

    def test_get_pcr_template_by_id(self):
        """get_pcr_template_by_id -> GET /v1/pcrtemplates/id/{id}"""
        self.svc.get_pcr_template_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/pcrtemplates/id/test-id", args[0][0])

    def test_get_pcr_template_by_name(self):
        """get_pcr_template_by_name -> GET /v1/sysmodels/id/{modelId}/pcrtemplates/name/{name}"""
        self.svc.get_pcr_template_by_name(modelId="test-modelId", name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels/id/test-modelId/pcrtemplates/name/test-name", args[0][0])

    def test_get_pcr_templates(self):
        """get_pcr_templates -> GET /v1/sysmodels/id/{id}/pcrtemplates"""
        self.svc.get_pcr_templates(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels/id/test-id/pcrtemplates", args[0][0])

    def test_get_project(self):
        """get_project -> GET /v1/projects/id/{id}"""
        self.svc.get_project(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/id/test-id", args[0][0])

    def test_get_project_by_name(self):
        """get_project_by_name -> GET /v1/projects/name/{name}"""
        self.svc.get_project_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/name/test-name", args[0][0])

    def test_get_project_events(self):
        """get_project_events -> GET /v1/projects/id/{objid}/events"""
        self.svc.get_project_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/id/test-objid/events", args[0][0])

    def test_get_project_events_by_name(self):
        """get_project_events_by_name -> GET /v1/projects/name/{objname}/events"""
        self.svc.get_project_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/name/test-objname/events", args[0][0])

    def test_get_project_resource_metrics_by_id(self):
        """get_project_resource_metrics_by_id -> GET /v1/projects/id/{objid}/timeSeries/{mType}"""
        self.svc.get_project_resource_metrics_by_id(objid="test-objid", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/id/test-objid/timeSeries/test-mType", args[0][0])

    def test_get_project_resource_metrics_by_name(self):
        """get_project_resource_metrics_by_name -> GET /v1/projects/name/{objname}/timeSeries/{mType}"""
        self.svc.get_project_resource_metrics_by_name(objname="test-objname", mType="test-mType")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/name/test-objname/timeSeries/test-mType", args[0][0])

    def test_get_project_status_by_id(self):
        """get_project_status_by_id -> GET /v1/projects/id/{id}/status"""
        self.svc.get_project_status_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/id/test-id/status", args[0][0])

    def test_get_project_status_by_name(self):
        """get_project_status_by_name -> GET /v1/projects/name/{name}/status"""
        self.svc.get_project_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/name/test-name/status", args[0][0])

    def test_get_project_tags(self):
        """get_project_tags -> GET /v1/projects/tags"""
        self.svc.get_project_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/tags", args[0][0])

    def test_import_hardware_model(self):
        """import_hardware_model -> PUT /v1/sysmodels/id/{id}/import"""
        self.svc.import_hardware_model(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/sysmodels/id/test-id/import", args[0][0])

    def test_offboard_edge_node(self):
        """offboard_edge_node -> PUT /v1/devices/id/{id}/offboard"""
        self.svc.offboard_edge_node(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/offboard", args[0][0])

    def test_prepare_edge_node_poweroff(self):
        """prepare_edge_node_poweroff -> PUT /v1/devices/id/{id}/preparepoweroff"""
        self.svc.prepare_edge_node_poweroff(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/preparepoweroff", args[0][0])

    def test_publish_edge_node(self):
        """publish_edge_node -> PUT /v1/devices/id/{id}/publish"""
        self.svc.publish_edge_node(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/publish", args[0][0])

    def test_query_brands(self):
        """query_brands -> GET /v1/brands"""
        self.svc.query_brands()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/brands", args[0][0])

    def test_query_edge_node_status(self):
        """query_edge_node_status -> GET /v1/devices/status"""
        self.svc.query_edge_node_status(namePattern="test-namePattern", projectName="test-projectName", projectNamePattern="test-projectNamePattern", fields="test-fields", next_pageToken="test-next_pageToken", next_orderBy="test-next_orderBy", next_pageNum="test-next_pageNum", next_pageSize="test-next_pageSize", next_totalPages="test-next_totalPages", runState="test-runState", clusterName="test-clusterName", load="test-load")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices/status", args[0][0])

    def test_query_edge_nodes(self):
        """query_edge_nodes -> GET /v1/devices"""
        self.svc.query_edge_nodes(namePattern="test-namePattern", next_pageToken="test-next_pageToken", next_orderBy="test-next_orderBy", next_pageNum="test-next_pageNum", next_pageSize="test-next_pageSize", next_totalPages="test-next_totalPages")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices", args[0][0])

    def test_query_global_brands(self):
        """query_global_brands -> GET /v1/brands/global"""
        self.svc.query_global_brands()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/brands/global", args[0][0])

    def test_query_global_hardware_models(self):
        """query_global_hardware_models -> GET /v1/sysmodels/global"""
        self.svc.query_global_hardware_models()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels/global", args[0][0])

    def test_query_hardware_models(self):
        """query_hardware_models -> GET /v1/sysmodels"""
        self.svc.query_hardware_models()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sysmodels", args[0][0])

    def test_query_project_status(self):
        """query_project_status -> GET /v1/projects/status"""
        self.svc.query_project_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/status", args[0][0])

    def test_query_project_status_config(self):
        """query_project_status_config -> GET /v1/projects/status-config"""
        self.svc.query_project_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects/status-config", args[0][0])

    def test_query_projects(self):
        """query_projects -> GET /v1/projects"""
        self.svc.query_projects()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/projects", args[0][0])

    def test_reboot_edge_node(self):
        """reboot_edge_node -> PUT /v1/devices/id/{id}/reboot"""
        self.svc.reboot_edge_node(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/reboot", args[0][0])

    def test_unpublish_edge_node(self):
        """unpublish_edge_node -> PUT /v1/devices/id/{id}/unpublish"""
        self.svc.unpublish_edge_node(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/unpublish", args[0][0])

    def test_update_brand(self):
        """update_brand -> PUT /v1/brands/id/{id}"""
        self.svc.update_brand(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/brands/id/test-id", args[0][0])

    def test_update_deployment(self):
        """update_deployment -> PUT /v2/projects/id/{projectId}/deployments/id/{id}"""
        self.svc.update_deployment(projectId="test-projectId", id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v2/projects/id/test-projectId/deployments/id/test-id", args[0][0])

    def test_update_edge_node(self):
        """update_edge_node -> PUT /v1/devices/id/{id}"""
        self.svc.update_edge_node(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id", args[0][0])

    def test_update_edge_node_base_os_retry(self):
        """update_edge_node_base_os_retry -> PUT /v1/devices/id/{id}/baseos/upgrade/retry"""
        self.svc.update_edge_node_base_os_retry(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/devices/id/test-id/baseos/upgrade/retry", args[0][0])

    def test_update_hardware_model(self):
        """update_hardware_model -> PUT /v1/sysmodels/id/{id}"""
        self.svc.update_hardware_model(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/sysmodels/id/test-id", args[0][0])

    def test_update_pcr_template(self):
        """update_pcr_template -> PUT /v1/pcrtemplate/id/{id}"""
        self.svc.update_pcr_template(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/pcrtemplate/id/test-id", args[0][0])

    def test_update_project(self):
        """update_project -> PUT /v1/projects/id/{id}"""
        self.svc.update_project(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/projects/id/test-id", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 91)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_orchestration_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in OrchestrationService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.orchestration_service import OrchestrationService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestOrchestrationService(unittest.TestCase):
    """One test per method in OrchestrationService (37 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = OrchestrationService(self.mc)

    def test_activate_cluster_instance(self):
        """activate_cluster_instance -> PUT /v1/cluster/instances/id/{id}/activate"""
        self.svc.activate_cluster_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/activate", args[0][0])

    def test_create_cluster_instance(self):
        """create_cluster_instance -> POST /v1/cluster/instances"""
        self.svc.create_cluster_instance(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cluster/instances", args[0][0])

    def test_create_data_stream(self):
        """create_data_stream -> POST /v1/datastreams"""
        self.svc.create_data_stream(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/datastreams", args[0][0])

    def test_create_plugin(self):
        """create_plugin -> POST /v1/plugins"""
        self.svc.create_plugin(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/plugins", args[0][0])

    def test_deactivate_cluster_instance(self):
        """deactivate_cluster_instance -> PUT /v1/cluster/instances/id/{id}/deactivate"""
        self.svc.deactivate_cluster_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/deactivate", args[0][0])

    def test_delete_azure_deployment_policy(self):
        """delete_azure_deployment_policy -> DELETE /v1/azure/deployment/policyid/{policyId}"""
        self.svc.delete_azure_deployment_policy(policyId="test-policyId")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/azure/deployment/policyid/test-policyId", args[0][0])

    def test_delete_cluster_instance(self):
        """delete_cluster_instance -> DELETE /v1/cluster/instances/id/{id}"""
        self.svc.delete_cluster_instance(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/cluster/instances/id/test-id", args[0][0])

    def test_delete_data_stream(self):
        """delete_data_stream -> DELETE /v1/datastreams/id/{id}"""
        self.svc.delete_data_stream(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/datastreams/id/test-id", args[0][0])

    def test_delete_plugin(self):
        """delete_plugin -> DELETE /v1/plugins/id/{id}"""
        self.svc.delete_plugin(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/plugins/id/test-id", args[0][0])

    def test_download_cluster_instance_kubeconfig_by_id(self):
        """download_cluster_instance_kubeconfig_by_id -> GET /v1/cluster/instances/id/{id}/status/kubeconfig/download"""
        self.svc.download_cluster_instance_kubeconfig_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/status/kubeconfig/download", args[0][0])

    def test_download_cluster_instance_kubeconfig_by_name(self):
        """download_cluster_instance_kubeconfig_by_name -> GET /v1/cluster/instances/name/{name}/status/kubeconfig/download"""
        self.svc.download_cluster_instance_kubeconfig_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/name/test-name/status/kubeconfig/download", args[0][0])

    def test_get_azure_module_policy(self):
        """get_azure_module_policy -> GET /v1/azure/edgedevice/modulepolicyid/{modulePolicyId}"""
        self.svc.get_azure_module_policy(modulePolicyId="test-modulePolicyId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/azure/edgedevice/modulepolicyid/test-modulePolicyId", args[0][0])

    def test_get_cluster_instance(self):
        """get_cluster_instance -> GET /v1/cluster/instances/id/{id}"""
        self.svc.get_cluster_instance(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/id/test-id", args[0][0])

    def test_get_cluster_instance_by_name(self):
        """get_cluster_instance_by_name -> GET /v1/cluster/instances/name/{name}"""
        self.svc.get_cluster_instance_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/name/test-name", args[0][0])

    def test_get_cluster_instance_events(self):
        """get_cluster_instance_events -> GET /v1/cluster/instances/id/{objid}/events"""
        self.svc.get_cluster_instance_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/id/test-objid/events", args[0][0])

    def test_get_cluster_instance_events_by_name(self):
        """get_cluster_instance_events_by_name -> GET /v1/cluster/instances/name/{objname}/events"""
        self.svc.get_cluster_instance_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/name/test-objname/events", args[0][0])

    def test_get_cluster_instance_kubeconfig_by_id(self):
        """get_cluster_instance_kubeconfig_by_id -> GET /v1/cluster/instances/id/{id}/status/kubeconfig"""
        self.svc.get_cluster_instance_kubeconfig_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/status/kubeconfig", args[0][0])

    def test_get_cluster_instance_kubeconfig_by_name(self):
        """get_cluster_instance_kubeconfig_by_name -> GET /v1/cluster/instances/name/{name}/status/kubeconfig"""
        self.svc.get_cluster_instance_kubeconfig_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/name/test-name/status/kubeconfig", args[0][0])

    def test_get_cluster_instance_status(self):
        """get_cluster_instance_status -> GET /v1/cluster/instances/id/{id}/status"""
        self.svc.get_cluster_instance_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/status", args[0][0])

    def test_get_cluster_instance_status_by_name(self):
        """get_cluster_instance_status_by_name -> GET /v1/cluster/instances/name/{name}/status"""
        self.svc.get_cluster_instance_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/name/test-name/status", args[0][0])

    def test_get_cluster_instance_tags(self):
        """get_cluster_instance_tags -> GET /v1/cluster/instances/tags"""
        self.svc.get_cluster_instance_tags()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/tags", args[0][0])

    def test_get_data_stream_by_id(self):
        """get_data_stream_by_id -> GET /v1/datastreams/id/{id}"""
        self.svc.get_data_stream_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/datastreams/id/test-id", args[0][0])

    def test_get_data_stream_by_name(self):
        """get_data_stream_by_name -> GET /v1/datastreams/name/{name}"""
        self.svc.get_data_stream_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/datastreams/name/test-name", args[0][0])

    def test_get_plugin_by_id(self):
        """get_plugin_by_id -> GET /v1/plugins/id/{id}"""
        self.svc.get_plugin_by_id(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/plugins/id/test-id", args[0][0])

    def test_get_plugin_by_name(self):
        """get_plugin_by_name -> GET /v1/plugins/name/{name}"""
        self.svc.get_plugin_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/plugins/name/test-name", args[0][0])

    def test_query_api_usage(self):
        """query_api_usage -> GET /v1/apiusage"""
        self.svc.query_api_usage()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/apiusage", args[0][0])

    def test_query_cluster_instance_status(self):
        """query_cluster_instance_status -> GET /v1/cluster/instances/status"""
        self.svc.query_cluster_instance_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/status", args[0][0])

    def test_query_cluster_instance_status_config(self):
        """query_cluster_instance_status_config -> GET /v1/cluster/instances/status-config"""
        self.svc.query_cluster_instance_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances/status-config", args[0][0])

    def test_query_cluster_instances(self):
        """query_cluster_instances -> GET /v1/cluster/instances"""
        self.svc.query_cluster_instances()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cluster/instances", args[0][0])

    def test_query_data_streams(self):
        """query_data_streams -> GET /v1/datastreams"""
        self.svc.query_data_streams()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/datastreams", args[0][0])

    def test_query_plugins(self):
        """query_plugins -> GET /v1/plugins"""
        self.svc.query_plugins()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/plugins", args[0][0])

    def test_refresh_cluster_instance(self):
        """refresh_cluster_instance -> PUT /v1/cluster/instances/id/{id}/refresh"""
        self.svc.refresh_cluster_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/refresh", args[0][0])

    def test_refresh_purge_cluster_instance(self):
        """refresh_purge_cluster_instance -> PUT /v1/cluster/instances/id/{id}/refresh/purge"""
        self.svc.refresh_purge_cluster_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/refresh/purge", args[0][0])

    def test_restart_cluster_instance(self):
        """restart_cluster_instance -> PUT /v1/cluster/instances/id/{id}/restart"""
        self.svc.restart_cluster_instance(id="test-id")
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/id/test-id/restart", args[0][0])

    def test_update_cluster_instance(self):
        """update_cluster_instance -> PUT /v1/cluster/instances/id/{id}"""
        self.svc.update_cluster_instance(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cluster/instances/id/test-id", args[0][0])

    def test_update_data_stream(self):
        """update_data_stream -> PUT /v1/datastreams/id/{id}"""
        self.svc.update_data_stream(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/datastreams/id/test-id", args[0][0])

    def test_update_plugin(self):
        """update_plugin -> PUT /v1/plugins/id/{id}"""
        self.svc.update_plugin(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/plugins/id/test-id", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 37)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_services.py

```python
#!/usr/bin/env python3
"""Unit tests for all 11 ZEDEDA service modules.

Tests verify that each service method:
  1. Calls the correct HTTP method (GET/POST/PUT/DELETE/PATCH)
  2. Targets the correct API path
  3. Passes body/query parameters correctly

Uses a mock client to capture calls without making real HTTP requests.
"""

import os
import unittest
from unittest.mock import MagicMock, call

# Ensure token is set before importing
os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.node_service import NodeService
from scripts.node_cluster_service import NodeClusterService
from scripts.app_service import AppService
from scripts.app_profile_service import AppProfileService
from scripts.storage_service import StorageService
from scripts.network_service import NetworkService
from scripts.orchestration_service import OrchestrationService
from scripts.kubernetes_service import KubernetesService
from scripts.diag_service import DiagService
from scripts.job_service import JobService
from scripts.user_service import UserService


def make_mock_client():
    """Create a mock ZededaClient that records all HTTP calls."""
    client = MagicMock()
    client.get.return_value = {"list": []}
    client.post.return_value = {"id": "new-id"}
    client.put.return_value = {"ok": True}
    client.delete.return_value = {"ok": True}
    client.patch.return_value = {"ok": True}
    return client


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# NODE SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestNodeService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = NodeService(self.mc)

    # -- Brands --
    def test_query_brands(self):
        self.svc.query_brands()
        self.mc.get.assert_called()
        self.assertIn("/v1/brands", self.mc.get.call_args[0][0])

    def test_create_brand(self):
        self.svc.create_brand({"name": "test"})
        self.mc.post.assert_called_once()
        self.assertIn("/v1/brands", self.mc.post.call_args[0][0])

    def test_get_brand(self):
        self.svc.get_brand("b-id")
        self.mc.get.assert_called()
        self.assertIn("/v1/brands/id/b-id", self.mc.get.call_args[0][0])

    def test_delete_brand(self):
        self.svc.delete_brand("b-id")
        self.mc.delete.assert_called_once()
        self.assertIn("/v1/brands/id/b-id", self.mc.delete.call_args[0][0])

    # -- Devices --
    def test_query_edge_nodes(self):
        self.svc.query_edge_nodes()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/devices", args[0][0])

    def test_create_edge_node(self):
        self.svc.create_edge_node({"name": "dev1"})
        self.mc.post.assert_called()
        self.assertIn("/v1/devices", self.mc.post.call_args[0][0])

    def test_get_edge_node(self):
        self.svc.get_edge_node("abc")
        self.mc.get.assert_called()
        self.assertIn("/v1/devices/id/abc", self.mc.get.call_args[0][0])

    def test_update_edge_node(self):
        self.svc.update_edge_node("abc", {"name": "changed"})
        self.mc.put.assert_called()
        self.assertIn("/v1/devices/id/abc", self.mc.put.call_args[0][0])

    def test_delete_edge_node(self):
        self.svc.delete_edge_node("abc")
        self.mc.delete.assert_called()
        self.assertIn("/v1/devices/id/abc", self.mc.delete.call_args[0][0])

    def test_get_by_name(self):
        self.svc.get_edge_node_by_name("mydev")
        self.mc.get.assert_called()
        self.assertIn("/v1/devices/name/mydev", self.mc.get.call_args[0][0])

    def test_get_by_serial(self):
        self.svc.get_edge_node_by_serial("SN123")
        self.mc.get.assert_called()
        self.assertIn("/v1/devices/serial/SN123", self.mc.get.call_args[0][0])

    def test_reboot_device(self):
        self.svc.reboot_edge_node("abc")
        self.mc.put.assert_called()
        self.assertIn("/v1/devices/id/abc/reboot", self.mc.put.call_args[0][0])

    def test_activate_device(self):
        self.svc.activate_edge_node("abc")
        self.mc.put.assert_called()
        self.assertIn("/v1/devices/id/abc/activate", self.mc.put.call_args[0][0])

    def test_deactivate_device(self):
        self.svc.deactivate_edge_node("abc")
        self.mc.put.assert_called()
        self.assertIn("/v1/devices/id/abc/deactivate", self.mc.put.call_args[0][0])

    def test_offboard_device(self):
        self.svc.offboard_edge_node("abc")
        self.mc.put.assert_called()
        self.assertIn("/v1/devices/id/abc/offboard", self.mc.put.call_args[0][0])

    def test_enable_debug(self):
        self.svc.enable_edge_node_debug("abc")
        self.mc.put.assert_called()
        self.assertIn("/v1/devices/id/abc/debug/enable", self.mc.put.call_args[0][0])

    def test_get_status(self):
        self.svc.get_edge_node_status("abc")
        self.mc.get.assert_called()
        self.assertIn("/v1/devices/id/abc/status", self.mc.get.call_args[0][0])

    def test_get_events(self):
        self.svc.get_edge_node_events("abc")
        self.mc.get.assert_called()
        self.assertIn("/v1/devices/id/abc/events", self.mc.get.call_args[0][0])

    # -- Hardware Models --
    def test_query_models(self):
        self.svc.query_hardware_models()
        self.mc.get.assert_called()
        self.assertIn("/v1/sysmodels", self.mc.get.call_args[0][0])

    def test_create_model(self):
        self.svc.create_hardware_model({"name": "m1"})
        self.mc.post.assert_called()
        self.assertIn("/v1/sysmodels", self.mc.post.call_args[0][0])

    def test_import_model(self):
        self.svc.import_hardware_model("m1")
        self.mc.put.assert_called()
        self.assertIn("/v1/sysmodels/id/m1/import", self.mc.put.call_args[0][0])

    # -- Projects --
    def test_query_projects(self):
        self.svc.query_projects()
        self.mc.get.assert_called()
        self.assertIn("/v1/projects", self.mc.get.call_args[0][0])

    def test_create_project_v2(self):
        self.svc.create_project_v2({"name": "p1"})
        self.mc.post.assert_called()
        self.assertIn("/v2/projects", self.mc.post.call_args[0][0])

    def test_get_deployment(self):
        self.svc.get_deployment_by_id("proj1", "dep1")
        self.mc.get.assert_called()
        self.assertIn("/v2/projects/id/proj1/deployments/id/dep1", self.mc.get.call_args[0][0])

    # -- Total method count --
    def test_method_count_at_least_90(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 90)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# APP SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestAppService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = AppService(self.mc)

    def test_query_bundles(self):
        self.svc.query_edge_application_bundles()
        self.mc.get.assert_called()
        self.assertIn("/v1/apps", self.mc.get.call_args[0][0])

    def test_create_bundle(self):
        self.svc.create_edge_application_bundle({"name": "app1"})
        self.mc.post.assert_called()

    def test_get_bundle(self):
        self.svc.get_edge_application_bundle("a1")
        self.mc.get.assert_called()
        self.assertIn("/v1/apps/id/a1", self.mc.get.call_args[0][0])

    def test_delete_bundle(self):
        self.svc.delete_edge_application_bundle("a1")
        self.mc.delete.assert_called()

    def test_create_instance(self):
        self.svc.create_edge_application_instance({"name": "i1"})
        self.mc.post.assert_called()
        self.assertIn("/v1/apps/instances", self.mc.post.call_args[0][0])

    def test_activate_instance(self):
        self.svc.activate_edge_application_instance("i1")
        self.mc.put.assert_called()
        self.assertIn("/v1/apps/instances/id/i1/activate", self.mc.put.call_args[0][0])

    def test_deactivate_instance(self):
        self.svc.deactivate_edge_application_instance("i1")
        self.mc.put.assert_called()
        self.assertIn("/v1/apps/instances/id/i1/deactivate", self.mc.put.call_args[0][0])

    def test_restart_instance(self):
        self.svc.restart_edge_application_instance("i1")
        self.mc.put.assert_called()
        self.assertIn("/v1/apps/instances/id/i1/restart", self.mc.put.call_args[0][0])

    def test_refresh_instance(self):
        self.svc.refresh_edge_application_instance("i1")
        self.mc.put.assert_called()

    def test_instance_status(self):
        self.svc.get_edge_application_instance_status("i1")
        self.mc.get.assert_called()
        self.assertIn("/v1/apps/instances/id/i1/status", self.mc.get.call_args[0][0])

    def test_instance_logs(self):
        self.svc.get_edge_application_instance_logs("i1")
        self.mc.get.assert_called()
        self.assertIn("/v1/apps/instances/id/i1/logs", self.mc.get.call_args[0][0])

    def test_remote_console(self):
        self.svc.connect_to_edge_application_instance("i1")
        self.mc.put.assert_called()
        self.assertIn("/v1/apps/instances/id/i1/console/remote", self.mc.put.call_args[0][0])

    def test_traffic_flows(self):
        self.svc.get_edge_application_instance_traffic_flows("i1")
        self.mc.get.assert_called()
        self.assertIn("flowlog/classification", self.mc.get.call_args[0][0])

    def test_snapshots(self):
        self.svc.get_app_instance_snapshots("i1")
        self.mc.get.assert_called()
        self.assertIn("snapshots", self.mc.get.call_args[0][0])

    # -- Images --
    def test_query_images(self):
        self.svc.query_images()
        self.mc.get.assert_called()
        self.assertIn("/v1/apps/images", self.mc.get.call_args[0][0])

    # -- Datastores --
    def test_query_datastores(self):
        self.svc.query_datastores()
        self.mc.get.assert_called()
        self.assertIn("/v1/datastores", self.mc.get.call_args[0][0])

    # -- Volumes --
    def test_query_volumes(self):
        self.svc.query_volume_instances()
        self.mc.get.assert_called()
        self.assertIn("/v1/volumes/instances", self.mc.get.call_args[0][0])

    # -- V2 instances --
    def test_v2_create_instance(self):
        self.svc.create_edge_application_instance_v2({"name": "v2i"})
        self.mc.post.assert_called()
        self.assertIn("/v2/apps/instances", self.mc.post.call_args[0][0])

    def test_v2_activate_instance(self):
        self.svc.activate_edge_application_instance_v2("i1")
        self.mc.put.assert_called()
        self.assertIn("/v2/apps/instances/id/i1/activate", self.mc.put.call_args[0][0])

    # -- Patch Envelopes --
    def test_patch_envelopes(self):
        self.svc.query_patch_envelopes_v1()
        self.mc.get.assert_called()
        self.assertIn("/v1/patch-envelope", self.mc.get.call_args[0][0])

    # -- Beta --
    def test_beta_apps(self):
        self.svc.query_edge_application_bundles_beta()
        self.mc.get.assert_called()
        self.assertIn("/beta/apps", self.mc.get.call_args[0][0])

    # -- Method count --
    def test_method_count_at_least_80(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 80)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# USER SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestUserService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = UserService(self.mc)

    def test_query_users(self):
        self.svc.query_users()
        self.mc.get.assert_called()

    def test_get_user(self):
        self.svc.get_user("u1")
        self.mc.get.assert_called()
        self.assertIn("/v1/users/id/u1", self.mc.get.call_args[0][0])

    def test_create_user(self):
        self.svc.create_user({"username": "test"})
        self.mc.post.assert_called()

    def test_delete_user(self):
        self.svc.delete_user("u1")
        self.mc.delete.assert_called()

    def test_get_user_self(self):
        self.svc.get_user_self()
        self.mc.get.assert_called()
        self.assertIn("/v1/users/self", self.mc.get.call_args[0][0])

    def test_query_roles(self):
        self.svc.query_roles()
        self.mc.get.assert_called()
        self.assertIn("/v1/roles", self.mc.get.call_args[0][0])

    def test_query_enterprises(self):
        self.svc.query_enterprises()
        self.mc.get.assert_called()
        self.assertIn("/v1/enterprises", self.mc.get.call_args[0][0])

    def test_enterprise_self(self):
        self.svc.get_enterprise_self()
        self.mc.get.assert_called()
        self.assertIn("/v1/enterprises/self", self.mc.get.call_args[0][0])

    def test_query_sessions(self):
        self.svc.query_user_sessions()
        self.mc.get.assert_called()

    def test_query_realms(self):
        self.svc.query_realms()
        self.mc.get.assert_called()
        self.assertIn("/v1/realms", self.mc.get.call_args[0][0])

    def test_method_count_67(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 67)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STORAGE SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestStorageService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = StorageService(self.mc)

    def test_query_patch_envelopes(self):
        self.svc.query_patch_envelopes()
        self.mc.get.assert_called()

    def test_get_patch_envelope(self):
        self.svc.get_patch_envelope("pe1")
        self.mc.get.assert_called()

    def test_create_patch_envelope(self):
        self.svc.create_patch_envelope({"name": "pe"})
        self.mc.post.assert_called()

    def test_query_attestation(self):
        self.svc.query_attestation_policies()
        self.mc.get.assert_called()

    def test_query_deployment_policies(self):
        self.svc.query_deployment_policies()
        self.mc.get.assert_called()

    def test_method_count(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 30)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ORCHESTRATION SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestOrchestrationService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = OrchestrationService(self.mc)

    def test_query_clusters(self):
        self.svc.query_cluster_instances()
        self.mc.get.assert_called()

    def test_get_cluster(self):
        self.svc.get_cluster_instance("c1")
        self.mc.get.assert_called()

    def test_create_cluster(self):
        self.svc.create_cluster_instance({"name": "c1"})
        self.mc.post.assert_called()

    def test_query_datastreams(self):
        self.svc.query_data_streams()
        self.mc.get.assert_called()

    def test_query_plugins(self):
        self.svc.query_plugins()
        self.mc.get.assert_called()

    def test_api_usage(self):
        self.svc.query_api_usage()
        self.mc.get.assert_called()

    def test_method_count_37(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 37)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# KUBERNETES SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestKubernetesService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = KubernetesService(self.mc)

    def test_list_deployments(self):
        self.svc.list_deployments()
        self.mc.get.assert_called()

    def test_list_git_repos(self):
        self.svc.list_git_repos()
        self.mc.get.assert_called()

    def test_list_helm_charts(self):
        self.svc.list_helm_charts()
        self.mc.get.assert_called()

    def test_list_secrets(self):
        self.svc.list_secrets()
        self.mc.get.assert_called()

    def test_list_zks(self):
        self.svc.list_zks_instances()
        self.mc.get.assert_called()

    def test_list_private_repos(self):
        self.svc.list_private_repos()
        self.mc.get.assert_called()

    def test_method_count_36(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 36)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DIAGNOSTICS SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestDiagService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = DiagService(self.mc)

    def test_device_twin_config(self):
        self.svc.get_device_twin_config("d1")
        self.mc.get.assert_called()

    def test_events_timeline(self):
        self.svc.get_events_timeline()
        self.mc.get.assert_called()

    def test_cloud_health(self):
        self.svc.check_cloud_health()
        self.mc.get.assert_called()

    def test_bootstrap_config(self):
        self.svc.get_device_twin_bootstrap_config("d1")
        self.mc.get.assert_called()

    def test_method_count(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 20)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# APP PROFILE SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestAppProfileService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = AppProfileService(self.mc)

    def test_query_policies(self):
        self.svc.query_app_policies()
        self.mc.get.assert_called()

    def test_get_policy(self):
        self.svc.get_app_policy("p1")
        self.mc.get.assert_called()

    def test_create_policy(self):
        self.svc.create_app_policy({"name": "pol"})
        self.mc.post.assert_called()

    def test_method_count(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 19)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# NETWORK SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestNetworkService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = NetworkService(self.mc)

    def test_query_networks(self):
        self.svc.query_networks()
        self.mc.get.assert_called()

    def test_get_network(self):
        self.svc.get_network("n1")
        self.mc.get.assert_called()

    def test_create_network(self):
        self.svc.create_network({"name": "net"})
        self.mc.post.assert_called()

    def test_method_count(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 16)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# JOB SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestJobService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = JobService(self.mc)

    def test_query_jobs(self):
        self.svc.query_jobs()
        self.mc.get.assert_called()

    def test_get_job(self):
        self.svc.get_job_by_id("j1")
        self.mc.get.assert_called()

    def test_create_job(self):
        self.svc.create_job({"name": "j1"})
        self.mc.post.assert_called()

    def test_method_count_17(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 17)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# NODE CLUSTER SERVICE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestNodeClusterService(unittest.TestCase):
    def setUp(self):
        self.mc = make_mock_client()
        self.svc = NodeClusterService(self.mc)

    def test_query_clusters(self):
        self.svc.query_edge_node_clusters()
        self.mc.get.assert_called()

    def test_get_cluster(self):
        self.svc.get_edge_node_cluster("nc1")
        self.mc.get.assert_called()

    def test_create_cluster(self):
        self.svc.create_edge_node_cluster({"name": "nc"})
        self.mc.post.assert_called()

    def test_method_count_13(self):
        methods = [m for m in dir(self.svc) if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 13)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# AGGREGATE COVERAGE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class TestAggregateCoverage(unittest.TestCase):
    """Verify total endpoint count across all services."""

    def test_total_method_count_exceeds_442(self):
        services = [
            NodeService(make_mock_client()),
            AppService(make_mock_client()),
            UserService(make_mock_client()),
            StorageService(make_mock_client()),
            OrchestrationService(make_mock_client()),
            KubernetesService(make_mock_client()),
            DiagService(make_mock_client()),
            AppProfileService(make_mock_client()),
            NetworkService(make_mock_client()),
            JobService(make_mock_client()),
            NodeClusterService(make_mock_client()),
        ]
        total = 0
        for svc in services:
            methods = [m for m in dir(svc) if not m.startswith("_") and callable(getattr(svc, m))]
            total += len(methods)
        self.assertGreaterEqual(total, 442,
                                f"Total methods ({total}) should be >= 442 endpoints")


if __name__ == "__main__":
    unittest.main()
```

### tests/test_storage_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in StorageService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.storage_service import StorageService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestStorageService(unittest.TestCase):
    """One test per method in StorageService (33 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = StorageService(self.mc)

    def test_create_attestation_policy(self):
        """create_attestation_policy -> POST /v1/attestation/policies"""
        self.svc.create_attestation_policy(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/attestation/policies", args[0][0])

    def test_create_deployment_policy(self):
        """create_deployment_policy -> POST /v1/deployment/policies"""
        self.svc.create_deployment_policy(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/deployment/policies", args[0][0])

    def test_create_patch_envelope(self):
        """create_patch_envelope -> POST /v1/patches"""
        self.svc.create_patch_envelope(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/patches", args[0][0])

    def test_delete_attestation_policy(self):
        """delete_attestation_policy -> DELETE /v1/attestation/policies/id/{id}"""
        self.svc.delete_attestation_policy(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/attestation/policies/id/test-id", args[0][0])

    def test_delete_deployment_policy(self):
        """delete_deployment_policy -> DELETE /v1/deployment/policies/id/{id}"""
        self.svc.delete_deployment_policy(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/deployment/policies/id/test-id", args[0][0])

    def test_delete_patch_envelope(self):
        """delete_patch_envelope -> DELETE /v1/patches/id/{id}"""
        self.svc.delete_patch_envelope(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/patches/id/test-id", args[0][0])

    def test_get_attestation_policy(self):
        """get_attestation_policy -> GET /v1/attestation/policies/id/{id}"""
        self.svc.get_attestation_policy(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/attestation/policies/id/test-id", args[0][0])

    def test_get_attestation_policy_by_name(self):
        """get_attestation_policy_by_name -> GET /v1/attestation/policies/name/{name}"""
        self.svc.get_attestation_policy_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/attestation/policies/name/test-name", args[0][0])

    def test_get_attestation_policy_status(self):
        """get_attestation_policy_status -> GET /v1/attestation/policies/id/{id}/status"""
        self.svc.get_attestation_policy_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/attestation/policies/id/test-id/status", args[0][0])

    def test_get_attestation_policy_status_by_name(self):
        """get_attestation_policy_status_by_name -> GET /v1/attestation/policies/name/{name}/status"""
        self.svc.get_attestation_policy_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/attestation/policies/name/test-name/status", args[0][0])

    def test_get_deployment_policy(self):
        """get_deployment_policy -> GET /v1/deployment/policies/id/{id}"""
        self.svc.get_deployment_policy(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/deployment/policies/id/test-id", args[0][0])

    def test_get_deployment_policy_by_name(self):
        """get_deployment_policy_by_name -> GET /v1/deployment/policies/name/{name}"""
        self.svc.get_deployment_policy_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/deployment/policies/name/test-name", args[0][0])

    def test_get_deployment_policy_status(self):
        """get_deployment_policy_status -> GET /v1/deployment/policies/id/{id}/status"""
        self.svc.get_deployment_policy_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/deployment/policies/id/test-id/status", args[0][0])

    def test_get_deployment_policy_status_by_name(self):
        """get_deployment_policy_status_by_name -> GET /v1/deployment/policies/name/{name}/status"""
        self.svc.get_deployment_policy_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/deployment/policies/name/test-name/status", args[0][0])

    def test_get_patch_envelope(self):
        """get_patch_envelope -> GET /v1/patches/id/{id}"""
        self.svc.get_patch_envelope(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/id/test-id", args[0][0])

    def test_get_patch_envelope_by_name(self):
        """get_patch_envelope_by_name -> GET /v1/patches/name/{name}"""
        self.svc.get_patch_envelope_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/name/test-name", args[0][0])

    def test_get_patch_envelope_events(self):
        """get_patch_envelope_events -> GET /v1/patches/id/{objid}/events"""
        self.svc.get_patch_envelope_events(objid="test-objid")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/id/test-objid/events", args[0][0])

    def test_get_patch_envelope_events_by_name(self):
        """get_patch_envelope_events_by_name -> GET /v1/patches/name/{objname}/events"""
        self.svc.get_patch_envelope_events_by_name(objname="test-objname")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/name/test-objname/events", args[0][0])

    def test_get_patch_envelope_status(self):
        """get_patch_envelope_status -> GET /v1/patches/id/{id}/status"""
        self.svc.get_patch_envelope_status(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/id/test-id/status", args[0][0])

    def test_get_patch_envelope_status_by_name(self):
        """get_patch_envelope_status_by_name -> GET /v1/patches/name/{name}/status"""
        self.svc.get_patch_envelope_status_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/name/test-name/status", args[0][0])

    def test_get_patch_reference_update(self):
        """get_patch_reference_update -> GET /v1/patches/referenceupdate/id/{referenceUpdateId}"""
        self.svc.get_patch_reference_update(referenceUpdateId="test-referenceUpdateId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/referenceupdate/id/test-referenceUpdateId", args[0][0])

    def test_query_attestation_policies(self):
        """query_attestation_policies -> GET /v1/attestation/policies"""
        self.svc.query_attestation_policies()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/attestation/policies", args[0][0])

    def test_query_attestation_policy_status(self):
        """query_attestation_policy_status -> GET /v1/attestation/policies/status"""
        self.svc.query_attestation_policy_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/attestation/policies/status", args[0][0])

    def test_query_attestation_policy_status_config(self):
        """query_attestation_policy_status_config -> GET /v1/attestation/policies/status-config"""
        self.svc.query_attestation_policy_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/attestation/policies/status-config", args[0][0])

    def test_query_deployment_policies(self):
        """query_deployment_policies -> GET /v1/deployment/policies"""
        self.svc.query_deployment_policies()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/deployment/policies", args[0][0])

    def test_query_deployment_policy_status(self):
        """query_deployment_policy_status -> GET /v1/deployment/policies/status"""
        self.svc.query_deployment_policy_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/deployment/policies/status", args[0][0])

    def test_query_deployment_policy_status_config(self):
        """query_deployment_policy_status_config -> GET /v1/deployment/policies/status-config"""
        self.svc.query_deployment_policy_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/deployment/policies/status-config", args[0][0])

    def test_query_patch_envelope_status(self):
        """query_patch_envelope_status -> GET /v1/patches/status"""
        self.svc.query_patch_envelope_status()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/status", args[0][0])

    def test_query_patch_envelope_status_config(self):
        """query_patch_envelope_status_config -> GET /v1/patches/status-config"""
        self.svc.query_patch_envelope_status_config()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches/status-config", args[0][0])

    def test_query_patch_envelopes(self):
        """query_patch_envelopes -> GET /v1/patches"""
        self.svc.query_patch_envelopes()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/patches", args[0][0])

    def test_update_attestation_policy(self):
        """update_attestation_policy -> PUT /v1/attestation/policies/id/{id}"""
        self.svc.update_attestation_policy(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/attestation/policies/id/test-id", args[0][0])

    def test_update_deployment_policy(self):
        """update_deployment_policy -> PUT /v1/deployment/policies/id/{id}"""
        self.svc.update_deployment_policy(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/deployment/policies/id/test-id", args[0][0])

    def test_update_patch_envelope(self):
        """update_patch_envelope -> PUT /v1/patches/id/{id}"""
        self.svc.update_patch_envelope(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/patches/id/test-id", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 33)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_user_service_exhaustive.py

```python
#!/usr/bin/env python3
"""Exhaustive unit tests for every method in UserService."""

import os
import unittest
from unittest.mock import MagicMock

os.environ.setdefault("ZEDEDA_API_TOKEN", "test-token")

from scripts.user_service import UserService


def _mock_client():
    c = MagicMock()
    c.get.return_value = {"list": []}
    c.post.return_value = {"id": "new"}
    c.put.return_value = {"ok": True}
    c.delete.return_value = {"ok": True}
    c.patch.return_value = {"ok": True}
    return c


class TestUserService(unittest.TestCase):
    """One test per method in UserService (67 methods)."""

    def setUp(self):
        self.mc = _mock_client()
        self.svc = UserService(self.mc)

    def test_create_auth_profile(self):
        """create_auth_profile -> POST /v1/authorization/profiles"""
        self.svc.create_auth_profile(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/authorization/profiles", args[0][0])

    def test_create_credential(self):
        """create_credential -> POST /v1/credentials"""
        self.svc.create_credential(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/credentials", args[0][0])

    def test_create_doc_policy(self):
        """create_doc_policy -> POST /v1/cloud/policies"""
        self.svc.create_doc_policy(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/cloud/policies", args[0][0])

    def test_create_enterprise(self):
        """create_enterprise -> POST /v1/enterprises"""
        self.svc.create_enterprise(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/enterprises", args[0][0])

    def test_create_enterprise_entitlement_data(self):
        """create_enterprise_entitlement_data -> PUT /v1/entitlements"""
        self.svc.create_enterprise_entitlement_data(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/entitlements", args[0][0])

    def test_create_realm(self):
        """create_realm -> POST /v1/realms"""
        self.svc.create_realm(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/realms", args[0][0])

    def test_create_role(self):
        """create_role -> POST /v1/roles"""
        self.svc.create_role(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/roles", args[0][0])

    def test_create_user(self):
        """create_user -> POST /v1/users"""
        self.svc.create_user(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/users", args[0][0])

    def test_create_user_session_self(self):
        """create_user_session_self -> POST /v1/sessions/token/self"""
        self.svc.create_user_session_self()
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/sessions/token/self", args[0][0])

    def test_delete_auth_profile(self):
        """delete_auth_profile -> DELETE /v1/authorization/profiles/id/{id}"""
        self.svc.delete_auth_profile(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/authorization/profiles/id/test-id", args[0][0])

    def test_delete_credential(self):
        """delete_credential -> DELETE /v1/credentials/id/{id}"""
        self.svc.delete_credential(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/credentials/id/test-id", args[0][0])

    def test_delete_doc_policy(self):
        """delete_doc_policy -> DELETE /v1/cloud/policies/id/{id}"""
        self.svc.delete_doc_policy(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/cloud/policies/id/test-id", args[0][0])

    def test_delete_enterprise(self):
        """delete_enterprise -> DELETE /v1/enterprises/id/{id}"""
        self.svc.delete_enterprise(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/enterprises/id/test-id", args[0][0])

    def test_delete_realm(self):
        """delete_realm -> DELETE /v1/realms/id/{id}"""
        self.svc.delete_realm(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/realms/id/test-id", args[0][0])

    def test_delete_role(self):
        """delete_role -> DELETE /v1/roles/id/{id}"""
        self.svc.delete_role(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/roles/id/test-id", args[0][0])

    def test_delete_user(self):
        """delete_user -> DELETE /v1/users/id/{id}"""
        self.svc.delete_user(id="test-id")
        self.mc.delete.assert_called()
        args = self.mc.delete.call_args
        self.assertIn("/v1/users/id/test-id", args[0][0])

    def test_get_allowed_enterprises(self):
        """get_allowed_enterprises -> GET /v1/reports/allowedenterprises"""
        self.svc.get_allowed_enterprises()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/reports/allowedenterprises", args[0][0])

    def test_get_allowed_enterprises_for_entitlements(self):
        """get_allowed_enterprises_for_entitlements -> GET /v1/entitlements/allowedenterprises"""
        self.svc.get_allowed_enterprises_for_entitlements()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/entitlements/allowedenterprises", args[0][0])

    def test_get_app_instance_report(self):
        """get_app_instance_report -> GET /v1/reports/apps/instance"""
        self.svc.get_app_instance_report(tenantId="test-tenantId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/reports/apps/instance", args[0][0])

    def test_get_auth_profile(self):
        """get_auth_profile -> GET /v1/authorization/profiles/id/{id}"""
        self.svc.get_auth_profile(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/authorization/profiles/id/test-id", args[0][0])

    def test_get_auth_profile_by_name(self):
        """get_auth_profile_by_name -> GET /v1/authorization/profiles/name/{name}"""
        self.svc.get_auth_profile_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/authorization/profiles/name/test-name", args[0][0])

    def test_get_device_report(self):
        """get_device_report -> GET /v1/reports/device"""
        self.svc.get_device_report(tenantId="test-tenantId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/reports/device", args[0][0])

    def test_get_doc_policy(self):
        """get_doc_policy -> GET /v1/cloud/policies/id/{id}"""
        self.svc.get_doc_policy(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cloud/policies/id/test-id", args[0][0])

    def test_get_enterprise(self):
        """get_enterprise -> GET /v1/enterprises/id/{id}"""
        self.svc.get_enterprise(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/enterprises/id/test-id", args[0][0])

    def test_get_enterprise_by_name(self):
        """get_enterprise_by_name -> GET /v1/enterprises/name/{name}"""
        self.svc.get_enterprise_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/enterprises/name/test-name", args[0][0])

    def test_get_enterprise_entitlement_data(self):
        """get_enterprise_entitlement_data -> GET /v1/entitlements"""
        self.svc.get_enterprise_entitlement_data(tenantId="test-tenantId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/entitlements", args[0][0])

    def test_get_enterprise_self(self):
        """get_enterprise_self -> GET /v1/enterprises/self"""
        self.svc.get_enterprise_self()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/enterprises/self", args[0][0])

    def test_get_plugin_report(self):
        """get_plugin_report -> GET /v1/reports/plugin"""
        self.svc.get_plugin_report(tenantId="test-tenantId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/reports/plugin", args[0][0])

    def test_get_project_report(self):
        """get_project_report -> GET /v1/reports/project"""
        self.svc.get_project_report(tenantId="test-tenantId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/reports/project", args[0][0])

    def test_get_realm(self):
        """get_realm -> GET /v1/realms/id/{id}"""
        self.svc.get_realm(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/realms/id/test-id", args[0][0])

    def test_get_realm_by_name(self):
        """get_realm_by_name -> GET /v1/realms/name/{name}"""
        self.svc.get_realm_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/realms/name/test-name", args[0][0])

    def test_get_role(self):
        """get_role -> GET /v1/roles/id/{id}"""
        self.svc.get_role(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/roles/id/test-id", args[0][0])

    def test_get_role_by_name(self):
        """get_role_by_name -> GET /v1/roles/name/{name}"""
        self.svc.get_role_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/roles/name/test-name", args[0][0])

    def test_get_role_self(self):
        """get_role_self -> GET /v1/roles/self"""
        self.svc.get_role_self()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/roles/self", args[0][0])

    def test_get_user(self):
        """get_user -> GET /v1/users/id/{id}"""
        self.svc.get_user(id="test-id")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/users/id/test-id", args[0][0])

    def test_get_user_by_name(self):
        """get_user_by_name -> GET /v1/users/name/{name}"""
        self.svc.get_user_by_name(name="test-name")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/users/name/test-name", args[0][0])

    def test_get_user_report(self):
        """get_user_report -> GET /v1/reports/user"""
        self.svc.get_user_report(tenantId="test-tenantId")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/reports/user", args[0][0])

    def test_get_user_self(self):
        """get_user_self -> GET /v1/users/self"""
        self.svc.get_user_self()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/users/self", args[0][0])

    def test_get_user_session(self):
        """get_user_session -> GET /v1/sessions/token/{session_token_base64}"""
        self.svc.get_user_session(session_token_base64="test-session_token_base64")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sessions/token/test-session_token_base64", args[0][0])

    def test_get_user_session_by_query_token(self):
        """get_user_session_by_query_token -> GET /v1/sessions/token"""
        self.svc.get_user_session_by_query_token(session_token_base64="test-session_token_base64")
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sessions/token", args[0][0])

    def test_get_user_session_self(self):
        """get_user_session_self -> GET /v1/sessions/self"""
        self.svc.get_user_session_self()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sessions/self", args[0][0])

    def test_login(self):
        """login -> POST /v1/login"""
        self.svc.login(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/login", args[0][0])

    def test_login_external(self):
        """login_external -> POST /v1/login/external"""
        self.svc.login_external(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/login/external", args[0][0])

    def test_login_external_oauth2_callback(self):
        """login_external_oauth2_callback -> POST /v1/login/oauth/callback"""
        self.svc.login_external_oauth2_callback(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/login/oauth/callback", args[0][0])

    def test_login_forgot_password(self):
        """login_forgot_password -> POST /v1/login/forgot"""
        self.svc.login_forgot_password(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/login/forgot", args[0][0])

    def test_login_mode(self):
        """login_mode -> POST /v1/login/mode"""
        self.svc.login_mode(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/login/mode", args[0][0])

    def test_logout(self):
        """logout -> POST /v1/logout"""
        self.svc.logout(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/logout", args[0][0])

    def test_query_auth_profiles(self):
        """query_auth_profiles -> GET /v1/authorization/profiles"""
        self.svc.query_auth_profiles()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/authorization/profiles", args[0][0])

    def test_query_doc_policies(self):
        """query_doc_policies -> GET /v1/cloud/policies"""
        self.svc.query_doc_policies()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/cloud/policies", args[0][0])

    def test_query_enterprises(self):
        """query_enterprises -> GET /v1/enterprises"""
        self.svc.query_enterprises()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/enterprises", args[0][0])

    def test_query_realms(self):
        """query_realms -> GET /v1/realms"""
        self.svc.query_realms()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/realms", args[0][0])

    def test_query_roles(self):
        """query_roles -> GET /v1/roles"""
        self.svc.query_roles()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/roles", args[0][0])

    def test_query_user_sessions(self):
        """query_user_sessions -> GET /v1/sessions"""
        self.svc.query_user_sessions()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/sessions", args[0][0])

    def test_query_users(self):
        """query_users -> GET /v1/users"""
        self.svc.query_users()
        self.mc.get.assert_called()
        args = self.mc.get.call_args
        self.assertIn("/v1/users", args[0][0])

    def test_refresh_user_session(self):
        """refresh_user_session -> PUT /v1/sessions/refresh"""
        self.svc.refresh_user_session()
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/sessions/refresh", args[0][0])

    def test_signup_enterprise(self):
        """signup_enterprise -> POST /v1/login/signup/enterprise"""
        self.svc.signup_enterprise(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/login/signup/enterprise", args[0][0])

    def test_signup_user(self):
        """signup_user -> POST /v1/login/signup/user"""
        self.svc.signup_user(body={"test": True})
        self.mc.post.assert_called()
        args = self.mc.post.call_args
        self.assertIn("/v1/login/signup/user", args[0][0])

    def test_update_auth_profile(self):
        """update_auth_profile -> PUT /v1/authorization/profiles/id/{id}"""
        self.svc.update_auth_profile(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/authorization/profiles/id/test-id", args[0][0])

    def test_update_credential(self):
        """update_credential -> PUT /v1/credentials"""
        self.svc.update_credential(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/credentials", args[0][0])

    def test_update_credential_self(self):
        """update_credential_self -> PUT /v1/credentials/self"""
        self.svc.update_credential_self(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/credentials/self", args[0][0])

    def test_update_doc_policy_latest(self):
        """update_doc_policy_latest -> PUT /v1/cloud/policies/latest"""
        self.svc.update_doc_policy_latest(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/cloud/policies/latest", args[0][0])

    def test_update_enterprise_by_id(self):
        """update_enterprise_by_id -> PUT /v1/enterprises/id/{id}"""
        self.svc.update_enterprise_by_id(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/enterprises/id/test-id", args[0][0])

    def test_update_enterprise_self(self):
        """update_enterprise_self -> PUT /v1/enterprises/self"""
        self.svc.update_enterprise_self(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/enterprises/self", args[0][0])

    def test_update_realm(self):
        """update_realm -> PUT /v1/realms/id/{id}"""
        self.svc.update_realm(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/realms/id/test-id", args[0][0])

    def test_update_role(self):
        """update_role -> PUT /v1/roles/id/{id}"""
        self.svc.update_role(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/roles/id/test-id", args[0][0])

    def test_update_user_by_id(self):
        """update_user_by_id -> PUT /v1/users/id/{id}"""
        self.svc.update_user_by_id(id="test-id", body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/users/id/test-id", args[0][0])

    def test_update_user_self(self):
        """update_user_self -> PUT /v1/users/self"""
        self.svc.update_user_self(body={"test": True})
        self.mc.put.assert_called()
        args = self.mc.put.call_args
        self.assertIn("/v1/users/self", args[0][0])

    def test_method_count(self):
        """Verify expected method count."""
        methods = [m for m in dir(self.svc)
                   if not m.startswith("_") and callable(getattr(self.svc, m))]
        self.assertGreaterEqual(len(methods), 67)


if __name__ == "__main__":
    unittest.main()
```

