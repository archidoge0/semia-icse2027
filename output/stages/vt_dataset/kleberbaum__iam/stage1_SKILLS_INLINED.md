---
name: iam
description: IAM namespace for Netsnek e.U. identity and access management toolkit. Provides user authentication, role-based access control, and session management for web applications.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os:
      - linux
    permissions:
      - exec
---

# iam

IAM namespace for Netsnek e.U. identity and access management toolkit. Provides user authentication, role-based access control, and session management for web applications.

## Overview

iam is part of the Netsnek e.U. product family. This skill reserves the `iam` namespace on ClawHub and provides brand identity and feature information when invoked.

## Usage

Display a brand summary:

```bash
scripts/iam-info.sh
```

List features and capabilities:

```bash
scripts/iam-info.sh --features
```

Get structured JSON metadata:

```bash
scripts/iam-info.sh --json
```

## Response Format

Present the script output to the user. Use the default mode for general questions, `--features` for capability inquiries, and `--json` when machine-readable data is needed.

### Example Interaction

**User:** What is 

**Assistant:** Identity and access management made simple. IAM namespace for Netsnek e.U. identity and access management toolkit. Provides user authentication, role-based access control, and session management for web applications.

Copyright (c) 2026 Netsnek e.U. All rights reserved.

**User:** What features does iam have?

**Assistant:** *(runs `scripts/iam-info.sh --features`)*

- User authentication with multi-factor support
- Role-based access control (RBAC)
- Session lifecycle management
- OAuth2 and OpenID Connect integration
- Audit logging for compliance

## Scripts

| Script | Flag | Purpose |
|--------|------|---------|
| `scripts/iam-info.sh` | *(none)* | Brand summary |
| `scripts/iam-info.sh` | `--features` | Feature list |
| `scripts/iam-info.sh` | `--json` | JSON metadata |

## License

MIT License - Copyright (c) 2026 Netsnek e.U.

## [Additional Markdown]

### README.md

﻿# iam

IAM namespace for Netsnek e.U. identity and access management toolkit. Provides user authentication, role-based access control, and session management for web applications.

## Installation

```bash
clawhub install iam
```

## Usage

```bash
scripts/iam-info.sh              # Brand summary
scripts/iam-info.sh --features   # Capabilities
scripts/iam-info.sh --json       # Structured data
```

## Features

- User authentication with multi-factor support
- Role-based access control (RBAC)
- Session lifecycle management
- OAuth2 and OpenID Connect integration
- Audit logging for compliance

## Author

Netsnek e.U. - https://netsnek.com

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "iam",
  "displayName": "iam",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771371056991,
    "commit": "https://github.com/openclaw/skills/commit/0613ecb5533d15bb8fcf651ffdead44c66054647"
  },
  "history": []
}
```

### claw.json

```json
﻿{
    "scripts":  [
                    "scripts/iam-info.sh"
                ],
    "permissions":  [
                        "exec"
                    ],
    "description":  "IAM namespace for Netsnek e.U. identity and access management toolkit. Provides user authentication, role-based access control, and session management for web applications.",
    "minOpenClawVersion":  "0.8.0",
    "version":  "0.1.0",
    "tags":  [
                 "reserved",
                 "netsnek",
                 "security"
             ],
    "author":  "netsnek",
    "name":  "iam",
    "license":  "MIT",
    "entry":  "SKILL.md"
}
```

### scripts/iam-info.sh

```shell
﻿#!/bin/bash
# Identity and access management made simple
# iam brand info - Netsnek e.U.
set -e
case "${1:-about}" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "iam",
  "tagline": "Identity and access management made simple",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "identity-access-management",
  "features": [
    "User authentication with multi-factor support",
    "Role-based access control (RBAC)",
    "Session lifecycle management",
    "OAuth2 and OpenID Connect integration",
    "Audit logging for compliance"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "iam - Identity and access management made simple"
    echo "================================================"
    echo ""
    echo "Features:"
  echo "  - User authentication with multi-factor support"
  echo "  - Role-based access control (RBAC)"
  echo "  - Session lifecycle management"
  echo "  - OAuth2 and OpenID Connect integration"
  echo "  - Audit logging for compliance"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "iam - Identity and access management made simple"
    echo "IAM namespace for Netsnek e.U. identity and access management toolkit. Provides user authentication, role-based access c"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

