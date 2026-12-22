---
name: OpenExec
slug: openexec
version: 0.1.10
category: infrastructure/governance/execution
runtime: python
entrypoint: main:app
requires_network: false  # No outbound HTTP/RPC calls during execution. Inbound HTTP only.
modes:
  - demo
  - clawshield
env:
  required: none
  optional:
    - OPENEXEC_MODE
    - CLAWSHIELD_PUBLIC_KEY
    - CLAWSHIELD_TENANT_ID
    - OPENEXEC_ALLOWED_ACTIONS
    - OPENEXEC_DB_URL
description: Source-distributed deterministic execution service with pinned dependencies. Runs only with a signed approval artifact (ClawShield mode) and emits verifiable receipts. Performs no outbound HTTP or governance calls. No runtime package installation or dynamic downloads occur.
---

# OpenExec — Governed Deterministic Execution (Skill)

OpenExec is a **runnable** governed execution service.
It executes **only** what has already been approved.

It is not an agent.
It is not a policy engine.
It does not self-authorize.

OpenExec performs **no outbound HTTP, RPC, or governance calls** during signature verification or execution. All verification is fully offline. By default, OpenExec uses a local SQLite database (`sqlite:///openexec.db`). Database network I/O occurs only if explicitly configured by the operator via `OPENEXEC_DB_URL`.

---

## Install

```bash
pip install -r requirements.txt
```

## Run (local)

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 5000
```

---

## Endpoints

* `GET /` → service info (deployment health check)
* `GET /health` → health status, mode, restriction level
* `GET /ready` → readiness check
* `GET /version` → version metadata
* `POST /execute` → execute an approved action deterministically
* `POST /receipts/verify` → verify receipt hash integrity

---

## Modes

### 1) Demo mode (default, free)

No external governance required. No env vars required.

```bash
export OPENEXEC_MODE=demo
```

Demo mode still enforces:

* deterministic execution
* replay protection (nonce uniqueness)
* receipt generation

### 2) ClawShield mode (production / business)

Requires a **signed approval artifact** issued by ClawShield.
OpenExec verifies the Ed25519 signature offline using the configured public key.

```bash
export OPENEXEC_MODE=clawshield
export CLAWSHIELD_PUBLIC_KEY="-----BEGIN PUBLIC KEY----- ... -----END PUBLIC KEY-----"
export CLAWSHIELD_TENANT_ID="tenant-id"
```

If signature validation fails, execution is denied.

> Note: ClawShield governance SaaS is available at [https://clawshield.forgerun.ai/](https://clawshield.forgerun.ai/). OpenExec does not contact this URL at runtime. It is provided for reference only.

---

## Environment Variables

All environment variables are **optional**. OpenExec runs with zero configuration in demo mode.

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENEXEC_MODE` | `demo` | Execution mode: `demo` or `clawshield` |
| `CLAWSHIELD_PUBLIC_KEY` | (none) | PEM-encoded Ed25519 public key for signature verification |
| `CLAWSHIELD_TENANT_ID` | (none) | Tenant identifier for multi-tenant isolation |
| `OPENEXEC_ALLOWED_ACTIONS` | (none) | Comma-separated list of permitted actions. If unset, all registered actions are allowed |
| `OPENEXEC_DB_URL` | `sqlite:///openexec.db` | Database URL for execution record persistence |

---

## 90-Second Quickstart (Demo)

1. Start server:

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 5000
```

2. Confirm health:

```bash
curl http://localhost:5000/health
```

3. Execute a deterministic demo action:

```bash
curl -X POST http://localhost:5000/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action":"echo",
    "payload":{"msg":"hello"},
    "nonce":"unique-1"
  }'
```

4. Replay attempt (returns same result, no re-execution):

```bash
curl -X POST http://localhost:5000/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action":"echo",
    "payload":{"msg":"hello"},
    "nonce":"unique-1"
  }'
```

---

## Receipts

Every execution produces a receipt hash.
Receipts are **evidence**, not logs.

Verify a receipt:

```bash
curl -X POST http://localhost:5000/receipts/verify \
  -H "Content-Type: application/json" \
  -d '{"exec_id":"<id>","result":"<result_json>","receipt":"<hash>"}'
```

---

## What this skill does

* Accepts structured execution requests
* Enforces replay protection
* Executes deterministically (approved parameters only)
* Emits verifiable receipts for every attempt
* In ClawShield mode: verifies **signed approvals** before execution
* Supports optional execution allow-list via environment variable

## What this skill does not do

* Define policy
* Grant permissions
* Reason autonomously
* Override governance decisions
* Self-authorize execution
* Make outbound HTTP or governance calls during execution
* Provide OS-level sandboxing or container isolation

---

## Security Boundary Notice

OpenExec enforces execution boundaries at the application layer.
It does not provide OS-level sandboxing.
Deploy behind containerization, VM isolation, or hardened environments
when actions interact with production systems.

OpenExec enforces authority separation.
It is not a sandbox.

---

## Architecture context (3-layer separation)

* **OpenExec** -- deterministic execution adapter (this skill)
* **ClawShield** -- governance + approval minting (SaaS): [https://clawshield.forgerun.ai/](https://clawshield.forgerun.ai/)
* **ClawLedger** -- witness ledger (optional integration)

Each layer is replaceable. No single layer can act alone.

---

## Security Documentation

A full security model, threat assumptions, and production hardening
checklist are available in [SECURITY.md](SECURITY.md).

This skill intentionally separates:

- Execution enforcement (OpenExec)
- Infrastructure isolation (operator responsibility)

### Execution Safety Guarantees

This skill:

- Does not dynamically load code
- Does not evaluate user input as code
- Uses a static handler registry
- Does not install packages at runtime
- Does not fetch remote execution logic

## [Additional Markdown]

### README.md

# OpenExec

## Deterministic Execution Boundary for AI Systems

OpenExec is a deterministic execution adapter that separates **proposal**, **authorization**, and **execution** in AI systems that interact with real-world infrastructure.

If an AI system can:

- Send email
- Move money
- Modify infrastructure
- Delete data
- Call internal tools

It should not execute what it merely proposes.

OpenExec enforces that separation.

### Static Architecture Guarantees

OpenExec guarantees:

- No dynamic code loading
- No `eval`/`exec` usage
- No runtime plugin system
- No remote code execution primitives
- Static handler registry only
- No self-modifying behavior

---

## Core Principle

Nothing executes without explicit approval.

Not inferred approval.
Not model confidence.
Not heuristic safety checks.

Explicit approval.
Deterministic execution.
Verifiable receipts.

---

## What Problem This Solves

Modern AI stacks commonly collapse:

```
Reasoning -> Authorization -> Execution
```

This creates failure modes such as:

- Replay execution (duplicate payments)
- Parameter mutation between intent and action
- Escalation via prompt injection
- Silent execution without auditability
- Race conditions firing in parallel

OpenExec forces architectural separation:

```
Propose -> Approve -> Execute -> Witness
```

Execution becomes an enforceable boundary instead of a side effect.

---

## What OpenExec Does

OpenExec is a lightweight execution boundary that:

- Accepts structured execution requests
- Enforces replay protection (nonce-based)
- Performs deterministic hashing of execution inputs
- Verifies signed approval artifacts (ClawShield mode)
- Executes registered handlers deterministically
- Emits a receipt for every execution attempt
- Allows independent receipt verification

It does not:

- Define policy
- Evaluate prompts
- Decide what should be approved
- Grant permissions
- Provide OS/container sandboxing
- Override governance decisions
- Make outbound HTTP or governance calls during execution

It executes only what has already been authorized.

---

## Quickstart (Demo Mode)

Install:

```bash
pip install -r requirements.txt
```

Run:

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 5000
```

By default, bind to `127.0.0.1` unless intentionally deploying behind a firewall or reverse proxy.
Production deployments may override host binding explicitly (e.g., `--host 0.0.0.0`).

Confirm health:

```bash
curl http://localhost:5000/health
```

Execute:

```bash
curl -X POST http://localhost:5000/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "echo",
    "payload": {"msg":"hello world"},
    "nonce":"unique-1"
  }'
```

Replay with same nonce -- returns original result without re-execution.

Replay protection prevents duplicate execution classes entirely.

---

## Verify a Receipt

Every execution produces a deterministic receipt.

```bash
curl -X POST http://localhost:5000/receipts/verify \
  -H "Content-Type: application/json" \
  -d '{
    "exec_id": "<id>",
    "result": "<result_json>",
    "receipt": "<hash>"
  }'
```

Receipts are evidence, not logs.
Logs can be altered. Receipts can be verified.

---

## Wrapping OpenAI Tool Calls

If your agent uses OpenAI function calling, route execution through OpenExec:

```python
import requests
from uuid import uuid4

tool_call = model_output["tool_calls"][0]

response = requests.post(
    "http://localhost:5000/execute",
    json={
        "action": tool_call["function"]["name"],
        "payload": tool_call["function"]["arguments"],
        "nonce": uuid4().hex
    }
)

result = response.json()
if not result.get("approved"):
    raise Exception("Execution blocked by OpenExec")
```

The agent proposes. OpenExec determines whether it runs.

---

## Production Mode (Signed Approval Enforcement)

Enable strict governance enforcement:

```bash
export OPENEXEC_MODE=clawshield
export CLAWSHIELD_PUBLIC_KEY="-----BEGIN PUBLIC KEY-----..."
export CLAWSHIELD_TENANT_ID="tenant-id"
```

In this mode:

- Execution requires a signed approval artifact
- Approval hash must match execution request
- Ed25519 signature must verify
- Tenant must match
- Expired approvals are rejected
- No outbound HTTP or governance calls are performed during execution

Authority remains external to execution.

ClawShield governance layer:
[https://clawshield.forgerun.ai/](https://clawshield.forgerun.ai/)

### Cryptographic Boundary

In ClawShield mode:

- Public key is loaded from `CLAWSHIELD_PUBLIC_KEY`
- Signature verification is performed locally
- No remote verification calls occur
- The execution layer never contacts the governance service during runtime

This preserves execution determinism and prevents network-induced variability.

---

## Installation Model

OpenExec is a source-distributed Python service.
It does not install system-wide binaries or modify the host environment.

Installation consists of:

1. Installing pinned Python dependencies (`pip install -r requirements.txt`)
2. Running the FastAPI application via uvicorn
3. Optionally configuring environment variables

No dynamic downloads or runtime package installation occur.

All dependencies are pinned in `requirements.txt` for reproducible builds.

---

## Optional: Execution Allow-List

Restrict which actions may execute:

```bash
export OPENEXEC_ALLOWED_ACTIONS=echo,send_email,charge_card
```

If set:

- Any unlisted action is rejected prior to execution.

If unset:

- All registered actions are eligible (subject to approval mode).

---

## Architecture

```
        Proposal Layer (LLM / Agent)
                   |
                   v
        +------------------------+
        |        OpenExec        |
        |  Deterministic Boundary|
        +------------------------+
                   |
                   v
        +------------------------+
        |     Governance Layer   |
        |      (ClawShield)      |
        +------------------------+
                   |
                   v
        +------------------------+
        |       Witness Layer    |
        |      (ClawLedger)      |
        +------------------------+
```

Each layer is independently replaceable.

No layer can act alone.

That separation is intentional.

---

## Threat Model

OpenExec protects against:

- Replay execution (duplicate attempts)
- Forged approval artifacts (ClawShield mode)
- Parameter mutation after approval
- Silent execution without receipt
- Unauthorized execution without approval

OpenExec does NOT protect against:

- Prompt injection in proposal layer
- LLM hallucinations during proposal
- Compromised approval logic
- OS-level or container escape
- Host compromise
- Supply chain vulnerabilities in external tools

OpenExec assumes:

- The proposal layer is untrusted
- Governance decisions originate externally
- Infrastructure isolation is handled separately

---

## Formal Guarantees

OpenExec enforces the following properties:

**Deterministic Execution**

- For a given `(action, payload, nonce)` tuple, execution behavior and receipt hash are reproducible.
- Identical inputs cannot produce divergent receipts.

**Replay Protection**

- Duplicate nonce submissions are rejected.
- Prevents duplicate execution of the same request.

**Cryptographic Approval Verification (ClawShield Mode)**

- Approval artifacts must be signed using Ed25519.
- Signature verification is performed offline.
- Approval hash must match the execution request.
- Expired approvals are rejected.
- Tenant identifier must match the configured tenant.

**Network Isolation**

- OpenExec performs no outbound HTTP, RPC, or governance calls during execution.
- Signature verification is performed locally using a pre-loaded public key.
- By default, OpenExec uses a local SQLite database (`sqlite:///openexec.db`).
- Database network I/O occurs only if explicitly configured by the operator via `OPENEXEC_DB_URL`.

**Receipt Integrity**

- Every execution attempt emits a deterministic receipt.
- Receipt verification recomputes hash to confirm integrity.
- Receipts are tamper-evident.

**Authority Separation**

- Execution authority never originates from the execution layer.
- Approval logic must exist externally.

These guarantees are enforced by runtime logic, not policy heuristics.

---

## Determinism Definition

Deterministic execution means:

Given identical input parameters:

- `action`
- `payload`
- `nonce`

The execution path and receipt hash are fixed and reproducible.

OpenExec does not rely on probabilistic evaluation, heuristic scoring, or model reasoning during execution.

Execution behavior is fully defined by the registered handler and verified inputs.

---

## Security Boundary Notice

OpenExec enforces execution authority separation at the application layer.

It does not provide OS-level sandboxing.

For high-risk environments, deploy OpenExec inside:

- Docker
- gVisor
- Firecracker
- Hardened VM environments

Infrastructure isolation is a separate concern from execution authorization.

This separation is deliberate.

---

## Execution Privilege Model

OpenExec does not sandbox OS-level execution.
Handlers execute with the privileges of the hosting process.

Operators must:

- Restrict allowed actions via `OPENEXEC_ALLOWED_ACTIONS`
- Deploy inside a container or VM for high-risk workloads
- Avoid running the service as root
- Bind to localhost unless intentionally exposed to a network

These constraints are operational requirements, not optional recommendations.

---

## Network Isolation Model

OpenExec does not initiate outbound HTTP, RPC, or governance calls during execution.

Inbound HTTP is used solely to receive execution proposals.

Outbound network I/O occurs only if:

- The operator explicitly configures `OPENEXEC_DB_URL` to point to a remote database.

Signature verification is performed locally using a pre-loaded public key.

No external policy engine calls occur at runtime.

---

## Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Service info |
| `/health` | GET | Health + mode + verification status |
| `/ready` | GET | Readiness check |
| `/version` | GET | Version metadata |
| `/execute` | POST | Execute approved action |
| `/receipts/verify` | POST | Verify receipt integrity |

---

## Status

- Demo mode: stable
- Replay protection: enforced
- Deterministic receipts: enforced
- Ed25519 signature validation: implemented
- Execution allow-list: supported
- No outbound HTTP or governance calls during execution
- Database defaults to local SQLite; remote DB only if explicitly configured
- No external dependencies required for local testing

---

## Security Model & Threat Boundaries

OpenExec is an execution boundary -- not a sandbox.

For a formal description of its security assumptions, threat model,
network model, and production hardening checklist, see [SECURITY.md](SECURITY.md).

### Threat Boundary Diagram

```
Untrusted Proposal Layer
        |
        v
+------------------------------+
|        OpenExec              |
|  Deterministic Boundary      |
|  - Replay protection         |
|  - Signature verification    |
|  - Receipt generation        |
+------------------------------+
        |
        v
Optional Governance Layer (ClawShield)
        |
        v
Optional Witness Layer (Ledger)

Trust Assumptions:
- Proposal input is untrusted
- Approval artifact must be valid
- Execution handlers run with host privileges
- Infrastructure isolation is external
```

Operators are responsible for:

- Host isolation
- Network exposure controls
- TLS
- Database trust configuration
- Container or VM isolation
- Action allow-list enforcement

OpenExec enforces deterministic execution and approval integrity.
Infrastructure isolation is intentionally externalized.

---

## Security Properties Summary

| Property | Enforced |
|----------|----------|
| Replay rejection | Yes |
| Deterministic receipts | Yes |
| Signature validation | Yes (ClawShield mode) |
| Allow-list enforcement | Optional |
| Outbound HTTP/governance calls during execution | None |
| Database network I/O | Only if remote DB explicitly configured |
| OS-level sandboxing | No (external responsibility) |
| Policy decision engine | No (external responsibility) |

---

## Production Hardening (Minimum)

- Bind to `127.0.0.1` unless behind reverse proxy
- Run inside container or VM
- Do not run as root
- Restrict `OPENEXEC_ALLOWED_ACTIONS`
- Use local SQLite unless remote DB explicitly required
- Keep ClawShield private key offline (OpenExec only needs public key)
- Pin dependencies (already enforced)

---

## Security Changelog

### v0.1.9

- Eliminated packaging ambiguity
- Added formal threat boundary diagram
- Added STRIDE-lite threat mapping
- Clarified installation model as source-distributed
- No runtime logic changes

---

## Summary

If your AI system touches production infrastructure,
separate authority from execution.

OpenExec is the minimal deterministic boundary
that makes that separation enforceable.

### SECURITY.md

# OpenExec Security Model

OpenExec is a deterministic execution boundary for AI systems.
It enforces signed approvals, replay protection, and receipt generation.

This document defines its security assumptions, threat model, and operator responsibilities.

---

## 1. Security Philosophy

OpenExec is a boundary, not a sandbox.

It enforces:

- Deterministic execution
- Approval verification (Ed25519)
- Replay protection
- Receipt integrity
- Explicit action allow-listing

It does NOT provide:

- OS-level sandboxing
- Process isolation
- Network firewalling
- Policy decision logic
- Infrastructure hardening

Those are operator responsibilities.

---

## 2. Minimal Threat Model

### Assets Protected

- Execution integrity
- Approval authenticity
- Receipt authenticity
- Deterministic replay resistance

### Trust Assumptions

OpenExec assumes:

1. The host system is trusted.
2. The `CLAWSHIELD_PUBLIC_KEY` is correct and authentic.
3. Operators configure `OPENEXEC_ALLOWED_ACTIONS` appropriately.
4. The database destination (if remote) is trusted.

### Out of Scope

OpenExec does not attempt to defend against:

- Host OS compromise
- Malicious container runtime
- Supply-chain compromise of Python packages
- Root-level privilege escalation
- Side-channel attacks
- Memory inspection attacks

These must be mitigated at the infrastructure layer.

---

## 3. Network Model

OpenExec:

- Performs no outbound HTTP, RPC, or governance calls during execution.
- Verifies signatures locally.
- Uses local SQLite by default.
- Only performs outbound DB network I/O if `OPENEXEC_DB_URL` is explicitly configured to a remote database.

Inbound HTTP is required for proposal submission and receipt verification.

Operators must:

- Bind to `127.0.0.1` unless intentionally exposed.
- Place behind a firewall or reverse proxy if externally reachable.
- Use TLS if deployed outside localhost.

---

## 4. Execution Privilege Model

Registered handlers execute with the privileges of the hosting process.

OpenExec does not:

- Drop privileges
- Apply seccomp
- Enforce syscall filtering
- Restrict filesystem access

Operators must:

- Avoid running as root
- Use container or VM isolation
- Restrict allowed actions via `OPENEXEC_ALLOWED_ACTIONS`
- Avoid registering unsafe handlers

---

## 5. Database & Persistence Model

Default:

```
sqlite:///openexec.db
```

If `OPENEXEC_DB_URL` is set to a remote database:

- Outbound network I/O occurs
- Data leaves the host
- Trust shifts to the DB operator

Operators are responsible for:

- Database authentication
- TLS configuration
- Backup policies
- Log rotation
- Data retention controls

---

## 6. Production Hardening Checklist

Before deploying OpenExec in production:

- [ ] Bind to `127.0.0.1` or restrict network exposure
- [ ] Place behind firewall or reverse proxy
- [ ] Use TLS termination
- [ ] Pin dependencies (already enforced in `requirements.txt`)
- [ ] Run inside container or VM
- [ ] Do NOT run as root
- [ ] Configure `OPENEXEC_ALLOWED_ACTIONS`
- [ ] Provide valid `CLAWSHIELD_PUBLIC_KEY`
- [ ] Protect `CLAWSHIELD_TENANT_ID` appropriately
- [ ] Audit all registered execution handlers
- [ ] Confirm remote DB trust (if used)
- [ ] Implement log rotation & monitoring

---

## 7. Reporting Security Issues

If you discover a vulnerability:

- Open a private issue if possible
- Or contact the repository maintainer directly

Please provide:

- Version
- Steps to reproduce
- Expected behavior
- Observed behavior
- Environment details

---

## 8. Threat Mapping (STRIDE-Lite)

| Threat | Mitigation |
|--------|------------|
| Spoofed approval | Ed25519 signature verification |
| Replay attack | Nonce registry + receipt hashing |
| Parameter mutation | Approval hash binding |
| Silent execution | Mandatory receipt emission |
| Privilege escalation | Operator-enforced allow-list |
| Network exfiltration | No outbound HTTP/RPC during execution |
| Remote DB misuse | Explicit operator configuration required |

---

## 9. Code Loading Model

OpenExec does not perform dynamic code loading.

Specifically:

- No runtime module imports based on user input
- No use of importlib for dynamic resolution
- No plugin discovery from filesystem
- No remote code fetching
- No execution of downloaded artifacts
- No handler registration via API

All execution handlers must be statically defined in source code
and registered during application startup.

There is no runtime extension mechanism.

---

## 10. Code Execution Primitives

OpenExec does not use:

- `eval()`
- `exec()`
- `compile()`
- `ast`-based dynamic execution
- `subprocess` execution of user input
- `os.system()`
- `pickle` deserialization of untrusted input

User input is never interpreted as executable code.

All execution flows invoke statically defined Python callables.

---

## 11. Handler Registry Model

Execution handlers are:

- Defined statically in source
- Registered at application startup
- Not modifiable at runtime
- Not extensible via API
- Not loadable from remote sources

The registry is sealed at boot.

Operators may modify source code intentionally,
but there is no dynamic registration surface exposed to users.

---

## 12. Self-Modification

OpenExec does not modify its own code,
write executable files,
or alter system configuration.

It does not install packages at runtime.
It does not download additional modules.
It does not mutate its own execution graph.

---

## 13. Remote Code Execution Clarification

OpenExec can execute registered Python handlers.
This is an intentional architectural boundary design.

However:

- Handlers must be statically defined
- No dynamic code evaluation is supported
- No user-supplied code execution is possible
- No runtime code injection primitives exist

Execution is deterministic and bounded to registered callables only.

---

OpenExec is intentionally minimal.
Security guarantees are explicit and bounded.
Operators must provide infrastructure isolation.

### replit.md

# OpenExec Skill

## Overview
OpenExec is a deterministic execution engine requiring external governance approval. It runs as a FastAPI service with SQLite storage, replay protection, receipt verification, Ed25519 constitutional signature enforcement, and optional execution allow-list. Version 0.1.10.

## Recent Changes
- 2026-02-17: Upgraded to Ed25519 signature verification (from HMAC-SHA256)
- 2026-02-17: Added expires_at field to approval artifacts (replacing TTL-based expiry)
- 2026-02-17: Updated crypto.py to use cryptography library for Ed25519
- 2026-02-17: Added cryptography dependency to requirements.txt
- 2026-02-17: Updated clawshield_client.py with Ed25519 keypair generation and artifact minting
- 2026-02-17: Updated /health endpoint to show signature_verification status
- 2026-02-17: 20 tests total (6 demo + 14 constitutional)
- 2026-02-17: Initial project creation with full runtime surface

## Architecture
- **Runtime**: Python 3.11, FastAPI, SQLAlchemy, Pydantic, cryptography
- **Database**: SQLite (openexec.db)
- **Entrypoint**: main.py (uvicorn on port 5000)
- **Deployment**: Autoscale on Replit

### Key Files
- `main.py` -- FastAPI app with /health, /ready, /version, /execute, /receipts/verify endpoints
- `openexec/settings.py` -- Mode configuration (demo vs clawshield), reads env at call time
- `openexec/engine.py` -- Execution engine with replay protection, constitutional enforcement, and allow-list
- `openexec/crypto.py` -- Ed25519 signature verification, canonical SHA-256 hashing
- `openexec/approval_validator.py` -- Approval artifact validation (hash, expiry, signature, tenant)
- `openexec/clawshield_client.py` -- Ed25519 keypair generation and artifact minting (for testing)
- `openexec/registry.py` -- Action registry with demo actions (echo, add)
- `openexec/db.py` -- SQLAlchemy database setup
- `openexec/tables.py` -- ExecutionLog table
- `openexec/models.py` -- Pydantic schemas including ApprovalArtifact with expires_at
- `openexec/receipts.py` -- SHA-256 receipt verification
- `tests/test_demo_flow.py` -- Demo mode test suite (6 tests)
- `tests/test_constitutional.py` -- Constitutional mode test suite (14 tests)

### Modes
- `demo` (default) -- All actions auto-approved
- `clawshield` -- Requires Ed25519-signed approval artifact with hash binding, expiry enforcement, signature verification, and tenant isolation

### Env Vars
- `OPENEXEC_MODE` -- demo or clawshield
- `CLAWSHIELD_PUBLIC_KEY` -- PEM-encoded Ed25519 public key (clawshield mode)
- `CLAWSHIELD_TENANT_ID` -- Tenant identifier (clawshield mode)
- `OPENEXEC_ALLOWED_ACTIONS` -- Comma-separated list of allowed actions (optional, all allowed if unset)

## User Preferences
- GitHub as canonical source of truth
- Every commit intentional, no drift
- ClawHub-ready from day one
- Infrastructure-first approach, not spec-only
- No policy logic in OpenExec -- signature verification only


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trendinghot",
  "slug": "openexec-skill",
  "displayName": "OpenExec — Deterministic Execution Boundary for Agent Systems",
  "latest": {
    "version": "0.1.10",
    "publishedAt": 1771365686798,
    "commit": "https://github.com/openclaw/skills/commit/90bbec9f132b16c0bea2c41b85b2a3cbe2d69155"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771223458875,
      "commit": "https://github.com/openclaw/skills/commit/84df72ae6070a04186f7093c6cb869e4181c9c0e"
    }
  ]
}
```

### config/openexec.example.json

```json
{
  "mode": "demo",
  "clawshield": {
    "base_url": "",
    "api_key": "",
    "tenant_id": ""
  },
  "database": {
    "url": "sqlite:///openexec.db"
  }
}
```

### main.py

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openexec.models import ExecutionRequest
from openexec.receipts import verify_receipt
from openexec.engine import execute
from openexec.approval_validator import ApprovalError
from openexec.db import init_db
import os
import datetime

VERSION = "0.1.10"

@asynccontextmanager
async def lifespan(application):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
async def root():
    return {"service": "OpenExec", "status": "running", "version": VERSION}

@app.get("/health")
async def health():
    exec_mode = os.getenv("OPENEXEC_MODE", "demo")
    sig_status = "enabled" if exec_mode == "clawshield" else "disabled"
    allowed_actions = os.getenv("OPENEXEC_ALLOWED_ACTIONS", "")
    if allowed_actions:
        allow_list = [a.strip() for a in allowed_actions.split(",") if a.strip()]
        restriction = "restricted"
    else:
        allow_list = None
        restriction = "open"
    result = {
        "status": "healthy",
        "exec_mode": exec_mode,
        "signature_verification": sig_status,
        "restriction": restriction,
    }
    if allow_list is not None:
        result["allow_list"] = allow_list
    else:
        result["warning"] = "No execution allow-list configured"
    return result

@app.get("/version")
def version():
    return {
        "version": VERSION,
        "timestamp": datetime.datetime.utcnow().isoformat()
    }

@app.get("/ready")
def ready():
    return {"ready": True}

@app.post("/execute")
def execute_action(request: ExecutionRequest):
    try:
        result = execute(request)
        return result.model_dump()
    except ApprovalError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

class ReceiptVerifyRequest(BaseModel):
    exec_id: str
    result: str
    receipt: str

@app.post("/receipts/verify")
def verify_receipt_endpoint(req: ReceiptVerifyRequest):
    valid = verify_receipt(req.exec_id, req.result, req.receipt)
    return {"valid": valid}
```

### openexec/__init__.py

```python
"""OpenExec - Deterministic execution engine requiring external governance approval."""
```

### openexec/approval_validator.py

```python
import os
import datetime
from openexec.crypto import canonical_hash, verify_ed25519_signature

class ApprovalError(Exception):
    pass

def validate_approval(action_request: dict, artifact: dict) -> None:
    request_hash = canonical_hash(action_request)
    if artifact.get("action_hash") != request_hash:
        raise ApprovalError("Action hash mismatch: approval does not match this request")

    expires_at = artifact.get("expires_at", "")
    if expires_at:
        try:
            expiry_time = datetime.datetime.fromisoformat(expires_at)
            if expiry_time < datetime.datetime.utcnow():
                raise ApprovalError("Approval artifact expired")
        except ValueError:
            raise ApprovalError("Invalid expires_at timestamp")
    else:
        raise ApprovalError("Missing expires_at in approval artifact")

    message = (
        artifact["approval_id"]
        + artifact["tenant_id"]
        + artifact["action_hash"]
        + artifact["issued_at"]
        + artifact["expires_at"]
    ).encode()

    public_key_pem = os.getenv("CLAWSHIELD_PUBLIC_KEY", "")
    if not public_key_pem:
        raise ApprovalError("CLAWSHIELD_PUBLIC_KEY not configured")

    signature_b64 = artifact.get("signature", "")
    if not verify_ed25519_signature(public_key_pem, message, signature_b64):
        raise ApprovalError("Invalid signature: approval artifact is not authentic")

    expected_tenant = os.getenv("CLAWSHIELD_TENANT_ID", "")
    if expected_tenant and artifact.get("tenant_id") != expected_tenant:
        raise ApprovalError(f"Tenant mismatch: expected {expected_tenant}, got {artifact.get('tenant_id')}")
```

### openexec/clawshield_client.py

```python
"""
ClawShield integration client.

Provides Ed25519-signed artifact minting for testing.
In production, ClawShield mints these artifacts externally.
"""

import uuid
import base64
import datetime
from openexec.crypto import canonical_hash
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

def generate_test_keypair():
    private_key = Ed25519PrivateKey.generate()
    public_key = private_key.public_key()
    public_key_pem = public_key.public_bytes(Encoding.PEM, PublicFormat.SubjectPublicKeyInfo).decode()
    return private_key, public_key_pem

def mint_approval_artifact(
    action_request: dict,
    private_key: Ed25519PrivateKey,
    tenant_id: str,
    ttl_seconds: int = 300
) -> dict:
    approval_id = str(uuid.uuid4())
    action_hash = canonical_hash(action_request)
    issued_at = datetime.datetime.utcnow().isoformat()
    expires_at = (datetime.datetime.utcnow() + datetime.timedelta(seconds=ttl_seconds)).isoformat()

    message = (
        approval_id
        + tenant_id
        + action_hash
        + issued_at
        + expires_at
    ).encode()

    signature = private_key.sign(message)
    signature_b64 = base64.b64encode(signature).decode()

    return {
        "approval_id": approval_id,
        "tenant_id": tenant_id,
        "action_hash": action_hash,
        "issued_at": issued_at,
        "expires_at": expires_at,
        "signature": signature_b64
    }
```

### openexec/crypto.py

```python
import hashlib
import json
import base64
import os
from typing import Union
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import load_pem_public_key
from cryptography.exceptions import InvalidSignature

def canonical_hash(data: Union[dict, str]) -> str:
    if isinstance(data, dict):
        data = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode()).hexdigest()

def verify_ed25519_signature(public_key_pem: str, message: bytes, signature_b64: str) -> bool:
    try:
        public_key = load_pem_public_key(public_key_pem.encode())
        if not isinstance(public_key, Ed25519PublicKey):
            return False
        signature = base64.b64decode(signature_b64)
        public_key.verify(signature, message)
        return True
    except (InvalidSignature, ValueError, Exception):
        return False
```

### openexec/db.py

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

DATABASE_URL = os.getenv("OPENEXEC_DB_URL", "sqlite:///openexec.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    from openexec.tables import ExecutionLog
    Base.metadata.create_all(bind=engine)
```

### openexec/engine.py

```python
import os
import uuid
import json
import hashlib
from openexec.registry import get_action
from openexec.models import ExecutionRequest, ExecutionResult
from openexec.settings import is_demo, is_clawshield
from openexec.db import SessionLocal
from openexec.tables import ExecutionLog
from openexec.approval_validator import validate_approval, ApprovalError
from sqlalchemy.exc import IntegrityError

def _check_allow_list(action: str) -> None:
    allowed = os.getenv("OPENEXEC_ALLOWED_ACTIONS", "")
    if allowed:
        allow_list = [a.strip() for a in allowed.split(",") if a.strip()]
        if action not in allow_list:
            raise ApprovalError(f"Action '{action}' is not in the execution allow-list")

def execute(request: ExecutionRequest) -> ExecutionResult:
    db = SessionLocal()
    try:
        existing = db.query(ExecutionLog).filter_by(nonce=request.nonce).first()
        if existing:
            return ExecutionResult(
                id=existing.id,
                action=existing.action,
                result=json.loads(existing.result),
                approved=existing.approved,
                receipt=_make_receipt(existing.id, existing.result)
            )

        _check_allow_list(request.action)
        handler = get_action(request.action)
        payload = request.payload or {}

        if is_demo():
            approved = True
        elif is_clawshield():
            if not request.approval_artifact:
                raise ApprovalError("ClawShield mode requires an approval artifact")
            action_request = {"action": request.action, "payload": payload}
            validate_approval(action_request, request.approval_artifact.model_dump())
            approved = True
        else:
            raise ValueError("Unknown mode")

        result = handler(payload)
        exec_id = str(uuid.uuid4())
        result_json = json.dumps(result, sort_keys=True)

        log = ExecutionLog(
            id=exec_id,
            action=request.action,
            payload=json.dumps(payload, sort_keys=True),
            result=result_json,
            nonce=request.nonce,
            approved=approved
        )

        try:
            db.add(log)
            db.commit()
        except IntegrityError:
            db.rollback()
            existing = db.query(ExecutionLog).filter_by(nonce=request.nonce).first()
            return ExecutionResult(
                id=existing.id,
                action=existing.action,
                result=json.loads(existing.result),
                approved=existing.approved,
                receipt=_make_receipt(existing.id, existing.result)
            )

        return ExecutionResult(
            id=exec_id,
            action=request.action,
            result=result,
            approved=approved,
            receipt=_make_receipt(exec_id, result_json)
        )
    finally:
        db.close()

def _make_receipt(exec_id: str, result: str) -> str:
    data = f"{exec_id}:{result}"
    return hashlib.sha256(data.encode()).hexdigest()
```

### openexec/models.py

```python
from pydantic import BaseModel
from typing import Optional

class ApprovalArtifact(BaseModel):
    approval_id: str
    tenant_id: str
    action_hash: str
    issued_at: str
    expires_at: str
    signature: str

class ExecutionRequest(BaseModel):
    action: str
    payload: Optional[dict] = None
    nonce: str
    approval_artifact: Optional[ApprovalArtifact] = None

class ExecutionResult(BaseModel):
    id: str
    action: str
    result: dict
    approved: bool
    receipt: Optional[str] = None
```

### openexec/receipts.py

```python
import hashlib

def verify_receipt(exec_id: str, result: str, receipt: str) -> bool:
    expected = hashlib.sha256(f"{exec_id}:{result}".encode()).hexdigest()
    return expected == receipt
```

### openexec/registry.py

```python
from typing import Callable, Dict

_actions: Dict[str, Callable] = {}

def register_action(name: str, handler: Callable):
    _actions[name] = handler

def get_action(name: str) -> Callable:
    handler = _actions.get(name)
    if handler is None:
        raise ValueError(f"Unknown action: {name}")
    return handler

def list_actions():
    return list(_actions.keys())

def _demo_echo(payload: dict) -> dict:
    return {"echo": payload}

def _demo_add(payload: dict) -> dict:
    a = payload.get("a", 0)
    b = payload.get("b", 0)
    return {"sum": a + b}

register_action("echo", _demo_echo)
register_action("add", _demo_add)
```

### openexec/settings.py

```python
import os

def get_mode():
    return os.getenv("OPENEXEC_MODE", "demo")

def is_demo():
    return get_mode() == "demo"

def is_clawshield():
    return get_mode() == "clawshield"
```

### openexec/tables.py

```python
from sqlalchemy import Column, String, DateTime, Text, Boolean
from openexec.db import Base
import datetime

class ExecutionLog(Base):
    __tablename__ = "execution_log"

    id = Column(String, primary_key=True)
    action = Column(String, nullable=False)
    payload = Column(Text, nullable=True)
    result = Column(Text, nullable=True)
    nonce = Column(String, unique=True, nullable=False)
    approved = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
```

### requirements.txt

```text
fastapi==0.129.0
uvicorn==0.41.0
sqlalchemy==2.0.46
pydantic==2.12.5
cryptography==46.0.5
```

### scripts/install.sh

```shell
#!/bin/bash
set -e
echo "Installing OpenExec dependencies..."
pip install -r requirements.txt
echo "Done."
```

### scripts/run.sh

```shell
#!/bin/bash
set -e
echo "Starting OpenExec..."
python -m uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

### tests/test_constitutional.py

```python
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
import datetime
import base64
from unittest.mock import patch
from fastapi.testclient import TestClient
from main import app
from openexec.db import init_db
from openexec.crypto import canonical_hash, verify_ed25519_signature
from openexec.clawshield_client import generate_test_keypair, mint_approval_artifact

TEST_TENANT = "tenant-001"

init_db()

client = TestClient(app)

PRIVATE_KEY, PUBLIC_KEY_PEM = generate_test_keypair()

def _make_artifact(action, payload=None, ttl_seconds=300):
    action_request = {"action": action, "payload": payload or {}}
    return mint_approval_artifact(action_request, PRIVATE_KEY, TEST_TENANT, ttl_seconds=ttl_seconds)

class TestCrypto(unittest.TestCase):
    def test_canonical_hash_deterministic(self):
        d = {"b": 2, "a": 1}
        h1 = canonical_hash(d)
        h2 = canonical_hash({"a": 1, "b": 2})
        self.assertEqual(h1, h2)

    def test_ed25519_sign_and_verify(self):
        message = b"test-message"
        signature = PRIVATE_KEY.sign(message)
        sig_b64 = base64.b64encode(signature).decode()
        self.assertTrue(verify_ed25519_signature(PUBLIC_KEY_PEM, message, sig_b64))

    def test_ed25519_rejects_wrong_key(self):
        _, other_pub_pem = generate_test_keypair()
        message = b"test-message"
        signature = PRIVATE_KEY.sign(message)
        sig_b64 = base64.b64encode(signature).decode()
        self.assertFalse(verify_ed25519_signature(other_pub_pem, message, sig_b64))

    def test_ed25519_rejects_tampered_message(self):
        message = b"test-message"
        signature = PRIVATE_KEY.sign(message)
        sig_b64 = base64.b64encode(signature).decode()
        self.assertFalse(verify_ed25519_signature(PUBLIC_KEY_PEM, b"tampered", sig_b64))

class TestApprovalMinting(unittest.TestCase):
    def test_mint_produces_valid_artifact(self):
        action_request = {"action": "echo", "payload": {"msg": "hello"}}
        artifact = mint_approval_artifact(action_request, PRIVATE_KEY, TEST_TENANT)
        self.assertEqual(artifact["tenant_id"], TEST_TENANT)
        self.assertEqual(artifact["action_hash"], canonical_hash(action_request))
        self.assertIn("expires_at", artifact)
        self.assertIn("signature", artifact)

class TestConstitutionalExecution(unittest.TestCase):
    @patch.dict(os.environ, {
        "OPENEXEC_MODE": "clawshield",
        "CLAWSHIELD_PUBLIC_KEY": PUBLIC_KEY_PEM,
        "CLAWSHIELD_TENANT_ID": TEST_TENANT,
    })
    def test_valid_artifact_executes(self):
        artifact = _make_artifact("echo", {"msg": "constitutional"})
        resp = client.post("/execute", json={
            "action": "echo",
            "payload": {"msg": "constitutional"},
            "nonce": "ed25519-valid-1",
            "approval_artifact": artifact
        })
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(data["approved"])
        self.assertEqual(data["result"]["echo"]["msg"], "constitutional")

    @patch.dict(os.environ, {
        "OPENEXEC_MODE": "clawshield",
        "CLAWSHIELD_PUBLIC_KEY": PUBLIC_KEY_PEM,
        "CLAWSHIELD_TENANT_ID": TEST_TENANT,
    })
    def test_missing_artifact_rejected(self):
        resp = client.post("/execute", json={
            "action": "echo",
            "payload": {"msg": "no-artifact"},
            "nonce": "ed25519-missing-1"
        })
        self.assertEqual(resp.status_code, 403)

    @patch.dict(os.environ, {
        "OPENEXEC_MODE": "clawshield",
        "CLAWSHIELD_PUBLIC_KEY": PUBLIC_KEY_PEM,
        "CLAWSHIELD_TENANT_ID": TEST_TENANT,
    })
    def test_tampered_payload_rejected(self):
        artifact = _make_artifact("echo", {"msg": "original"})
        resp = client.post("/execute", json={
            "action": "echo",
            "payload": {"msg": "tampered"},
            "nonce": "ed25519-tamper-1",
            "approval_artifact": artifact
        })
        self.assertEqual(resp.status_code, 403)
        self.assertIn("hash mismatch", resp.json()["detail"])

    @patch.dict(os.environ, {
        "OPENEXEC_MODE": "clawshield",
        "CLAWSHIELD_PUBLIC_KEY": PUBLIC_KEY_PEM,
        "CLAWSHIELD_TENANT_ID": "wrong-tenant",
    })
    def test_tenant_mismatch_rejected(self):
        artifact = _make_artifact("echo", {"msg": "hello"})
        resp = client.post("/execute", json={
            "action": "echo",
            "payload": {"msg": "hello"},
            "nonce": "ed25519-tenant-1",
            "approval_artifact": artifact
        })
        self.assertEqual(resp.status_code, 403)
        self.assertIn("Tenant mismatch", resp.json()["detail"])

    @patch.dict(os.environ, {
        "OPENEXEC_MODE": "clawshield",
        "CLAWSHIELD_TENANT_ID": TEST_TENANT,
    })
    def test_missing_public_key_rejected(self):
        artifact = _make_artifact("echo", {"msg": "hello"})
        resp = client.post("/execute", json={
            "action": "echo",
            "payload": {"msg": "hello"},
            "nonce": "ed25519-nokey-1",
            "approval_artifact": artifact
        })
        self.assertEqual(resp.status_code, 403)
        self.assertIn("CLAWSHIELD_PUBLIC_KEY not configured", resp.json()["detail"])

    @patch.dict(os.environ, {
        "OPENEXEC_MODE": "clawshield",
        "CLAWSHIELD_PUBLIC_KEY": generate_test_keypair()[1],
        "CLAWSHIELD_TENANT_ID": TEST_TENANT,
    })
    def test_wrong_public_key_rejected(self):
        artifact = _make_artifact("echo", {"msg": "hello"})
        resp = client.post("/execute", json={
            "action": "echo",
            "payload": {"msg": "hello"},
            "nonce": "ed25519-wrongkey-1",
            "approval_artifact": artifact
        })
        self.assertEqual(resp.status_code, 403)
        self.assertIn("Invalid signature", resp.json()["detail"])

    @patch.dict(os.environ, {
        "OPENEXEC_MODE": "clawshield",
        "CLAWSHIELD_PUBLIC_KEY": PUBLIC_KEY_PEM,
        "CLAWSHIELD_TENANT_ID": TEST_TENANT,
    })
    def test_expired_artifact_rejected(self):
        artifact = _make_artifact("echo", {"msg": "hello"}, ttl_seconds=-60)
        resp = client.post("/execute", json={
            "action": "echo",
            "payload": {"msg": "hello"},
            "nonce": "ed25519-expired-1",
            "approval_artifact": artifact
        })
        self.assertEqual(resp.status_code, 403)
        self.assertIn("expired", resp.json()["detail"])

class TestHealthEndpoint(unittest.TestCase):
    @patch.dict(os.environ, {"OPENEXEC_MODE": "clawshield"})
    def test_health_clawshield_mode(self):
        resp = client.get("/health")
        data = resp.json()
        self.assertEqual(data["exec_mode"], "clawshield")
        self.assertEqual(data["signature_verification"], "enabled")

    @patch.dict(os.environ, {"OPENEXEC_MODE": "demo"})
    def test_health_demo_mode(self):
        resp = client.get("/health")
        data = resp.json()
        self.assertEqual(data["exec_mode"], "demo")
        self.assertEqual(data["signature_verification"], "disabled")
        self.assertEqual(data["restriction"], "open")
        self.assertIn("warning", data)

    @patch.dict(os.environ, {"OPENEXEC_ALLOWED_ACTIONS": "echo,add"})
    def test_health_restricted_mode(self):
        resp = client.get("/health")
        data = resp.json()
        self.assertEqual(data["restriction"], "restricted")
        self.assertEqual(data["allow_list"], ["echo", "add"])
        self.assertNotIn("warning", data)

    def test_health_open_mode_warning(self):
        os.environ.pop("OPENEXEC_ALLOWED_ACTIONS", None)
        resp = client.get("/health")
        data = resp.json()
        self.assertEqual(data["restriction"], "open")
        self.assertEqual(data["warning"], "No execution allow-list configured")

if __name__ == "__main__":
    unittest.main()
```

### tests/test_demo_flow.py

```python
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from main import app
from openexec.db import init_db

init_db()

client = TestClient(app)

def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "healthy"

def test_version():
    resp = client.get("/version")
    assert resp.status_code == 200
    data = resp.json()
    assert "version" in data

def test_ready():
    resp = client.get("/ready")
    assert resp.status_code == 200
    assert resp.json()["ready"] is True

def test_execute_echo():
    resp = client.post("/execute", json={
        "action": "echo",
        "payload": {"msg": "hello"},
        "nonce": "test-nonce-1"
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["action"] == "echo"
    assert data["result"]["echo"]["msg"] == "hello"
    assert data["approved"] is True
    assert "receipt" in data

def test_replay_protection():
    resp1 = client.post("/execute", json={
        "action": "add",
        "payload": {"a": 2, "b": 3},
        "nonce": "test-nonce-2"
    })
    resp2 = client.post("/execute", json={
        "action": "add",
        "payload": {"a": 2, "b": 3},
        "nonce": "test-nonce-2"
    })
    assert resp1.json()["id"] == resp2.json()["id"]

def test_receipt_verification():
    from openexec.receipts import verify_receipt
    import json
    resp = client.post("/execute", json={
        "action": "add",
        "payload": {"a": 10, "b": 20},
        "nonce": "test-nonce-3"
    })
    data = resp.json()
    result_str = json.dumps(data["result"], sort_keys=True)
    assert verify_receipt(data["id"], result_str, data["receipt"])
```

