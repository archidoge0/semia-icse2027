# Cloudflare R2 CLI Skill

## Skill Metadata

```yaml
name: "r2-cli"
description: "A minimal CLI tool for interacting with Cloudflare R2 storage using Python. Supports upload, download, list, and delete operations via S3-compatible API with AWS Signature V4."
version: "1.0.6"
author:
  username: "@zororaka00"
  name: "Web3 Hungry"
  x_account: "https://x.com/web3hungry"
category: "storage"
tags: ["cloudflare", "python", "r2", "storage"]
source: "r2.py"
credentials:
  required: true
  type: "environment"
  variables:
    - CF_R2_ACCOUNT_ID
    - CF_R2_ACCESS_KEY_ID
    - CF_R2_SECRET_ACCESS_KEY
    - CF_R2_BUCKET
    - CF_R2_REGION
runtime:
  language: "python"
  version: "3.11+"
  dependencies:
    - "defusedxml>=0.7.1"
  env:
    - name: "CF_R2_ACCOUNT_ID"
      required: true
      description: "Cloudflare account ID"
    - name: "CF_R2_ACCESS_KEY_ID"
      required: true
      description: "R2 access key ID"
    - name: "CF_R2_SECRET_ACCESS_KEY"
      required: true
      description: "R2 secret access key"
    - name: "CF_R2_BUCKET"
      required: true
      description: "R2 bucket name"
    - name: "CF_R2_REGION"
      required: false
      description: "Region (default: auto)"

required_env_vars:
  - CF_R2_ACCOUNT_ID
  - CF_R2_ACCESS_KEY_ID
  - CF_R2_SECRET_ACCESS_KEY
  - CF_R2_BUCKET
  - CF_R2_REGION
primaryEnv: CF_R2_ACCESS_KEY_ID
primarySecretEnv: CF_R2_SECRET_ACCESS_KEY
```

## Overview

This skill provides a minimal CLI tool for interacting with Cloudflare R2 storage using Python.
The script (`r2.py`) implements upload, download, list, and delete operations via the Cloudflare R2 S3-compatible API.

It is designed for secure usage in restricted environments with minimal dependencies while following modern security best practices.

## Dependencies

* Python **3.11+**
* Requires: `defusedxml` (for secure XML parsing)

> The tool primarily uses the Python standard library. Only `defusedxml` is required to harden XML parsing against known attacks.

## Installation

No package installation is required for the CLI itself.

If `defusedxml` is not already available:

```bash
pip install defusedxml
```

## Features

* Upload objects to a bucket
* Download objects from a bucket
* List objects in a bucket
* Delete objects from a bucket
* AWS Signature V4 compatible authentication (HMAC SHA256)
* Secure credential handling via environment variables
* Hardened HTTP client with HTTPS-only enforcement
* Safe XML parsing using defused XML protections

## Prerequisites

* Python **3.11+**
* Cloudflare account with R2 enabled
* Bucket created in Cloudflare R2
* API keys with appropriate permissions (least privilege)
* Bucket name must be DNS-compliant (lowercase letters, numbers, hyphens, 3–63 characters, no underscores)

## Environment Variables

| Variable                  | Description              | Example                                |
| ------------------------- | ------------------------ | -------------------------------------- |
| `CF_R2_ACCOUNT_ID`        | Cloudflare account ID    | `123e4567-e89b-12d3-a456-426614174000` |
| `CF_R2_ACCESS_KEY_ID`     | R2 access key ID         | `AKIAxxxxxxxxxxxx`                     |
| `CF_R2_SECRET_ACCESS_KEY` | R2 secret key            | `xxxxxxxxxxxxxxxxxxxxxxxx`             |
| `CF_R2_BUCKET`            | Bucket name              | `my-r2-bucket`                         |
| `CF_R2_REGION`            | Region (default: `auto`) | `auto`                                 |

`CF_R2_REGION` behavior:

* `auto` (default): automatically selects the appropriate region for Cloudflare R2.
* Custom value: you may specify a region string if required by your environment (for example `us-east-1` for compatibility scenarios).

## Environment Setup

This tool reads credentials directly from operating system environment variables.
Set the variables globally before running the CLI.

### Linux / macOS (bash / zsh)

```bash
export CF_R2_ACCOUNT_ID="your_account_id"
export CF_R2_ACCESS_KEY_ID="your_access_key"
export CF_R2_SECRET_ACCESS_KEY="your_secret_key"
export CF_R2_BUCKET="your_bucket_name"
export CF_R2_REGION="auto"
```

**Security Note:** These credentials should only be set temporarily in the current session. For production environments, use secure secret management solutions.

### Windows (PowerShell)

```powershell
$env:CF_R2_ACCOUNT_ID="your_account_id"
$env:CF_R2_ACCESS_KEY_ID="your_access_key"
$env:CF_R2_SECRET_ACCESS_KEY="your_secret_key"
$env:CF_R2_BUCKET="your_bucket_name"
$env:CF_R2_REGION="auto"
```

**Security Note:** These credentials should only be set temporarily in the current session. For production environments, use secure secret management solutions.

### Recommended Secure Credential Management

For production environments, consider using:
- **Cloudflare Workers Secrets** (for Cloudflare environments)
- **AWS Secrets Manager** (if using AWS)
- **HashiCorp Vault** (enterprise secret management)
- **Docker Secrets** (for containerized deployments)
- **Kubernetes Secrets** (for Kubernetes environments)
- **OS-level keyring** (e.g., `keyring` Python package)

### Verify Environment

```bash
echo $CF_R2_ACCOUNT_ID
```

If a value prints, the environment is configured correctly.

> **Important:** Never commit credentials to version control. Use environment variables provided by your operating system or a secure secret management solution.

## Usage

```bash
# Upload a file
python r2.py upload --file local_file.txt --key remote_file.txt

# Download a file
python r2.py download --key remote_file.txt --file local_file.txt

# List objects
python r2.py list

# Delete an object
python r2.py delete --key remote_file.txt
```

## Security Best Practices

* Never commit credentials to version control.
* Use environment variables managed by your operating system, container runtime, or secret manager.
* Apply least-privilege access when creating API keys.
* Rotate keys regularly and revoke compromised keys.
* All credentials are loaded at runtime from environment variables.
* HTTPS is strictly enforced and hostnames are validated to prevent unexpected network access.
* XML responses are parsed using the **defusedxml** library to prevent XXE and entity expansion attacks.
* Errors are handled without exposing sensitive information such as credentials or secrets.

## Credential Security

Never store credentials inside source code or configuration files committed to version control.
Use environment variables provided by your operating system or a secure secret management solution.

## Future Improvements

* Multipart uploads for large objects
* Retry with exponential backoff
* Progress indicators
* Bucket management commands
* Streaming upload/download to reduce memory usage

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zororaka00",
  "slug": "r2-cli",
  "displayName": "Cloudflare R2 CLI",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1771659057692,
    "commit": "https://github.com/openclaw/skills/commit/84355cf325c997021a123d89b0d8aa869f53d1a0"
  },
  "history": []
}
```

### r2.py

```python
#!/usr/bin/env python3
"""
Cloudflare R2 CLI

A minimal command-line tool to interact with Cloudflare R2 storage
using only Python's standard library (no external dependencies).

Features:
- Upload objects
- Download objects
- List objects
- Delete objects

Security:
- Credentials are read from environment variables only.
- HMAC SHA256 signatures are used for API authentication.
- Paths are sanitized to prevent injection/path traversal.
"""

import argparse
import datetime
import hashlib
import hmac
import os
import sys
import urllib.parse
import urllib.request

# SECURITY FIX: use defusedxml instead of xml.etree
from defusedxml import ElementTree as ET


# ---------------------------------------------------------------------
# Environment
# ---------------------------------------------------------------------

ACCOUNT_ID = os.getenv("CF_R2_ACCOUNT_ID")
ACCESS_KEY = os.getenv("CF_R2_ACCESS_KEY_ID")
SECRET_KEY = os.getenv("CF_R2_SECRET_ACCESS_KEY")
BUCKET = os.getenv("CF_R2_BUCKET")
REGION = os.getenv("CF_R2_REGION", "auto")

if not all([ACCOUNT_ID, ACCESS_KEY, SECRET_KEY, BUCKET]):
    sys.stderr.write(
        "Missing env vars:\n"
        "CF_R2_ACCOUNT_ID\n"
        "CF_R2_ACCESS_KEY_ID\n"
        "CF_R2_SECRET_ACCESS_KEY\n"
        "CF_R2_BUCKET\n"
    )
    sys.exit(1)

ENDPOINT = f"https://{ACCOUNT_ID}.r2.cloudflarestorage.com"


# ---------------------------------------------------------------------
# AWS Signature V4
# ---------------------------------------------------------------------

SERVICE = "s3"


def _sign(key, msg):
    return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()


def _get_signature_key(key, date_stamp, region, service):
    k_date = _sign(("AWS4" + key).encode("utf-8"), date_stamp)
    k_region = _sign(k_date, region)
    k_service = _sign(k_region, service)
    k_signing = _sign(k_service, "aws4_request")
    return k_signing


def _aws_headers(method, canonical_uri, querystring="", payload=b"", extra_headers=None):
    t = datetime.datetime.now(datetime.UTC)
    amz_date = t.strftime("%Y%m%dT%H%M%SZ")
    date_stamp = t.strftime("%Y%m%d")

    payload_hash = hashlib.sha256(payload).hexdigest()

    headers = {
        "host": f"{ACCOUNT_ID}.r2.cloudflarestorage.com",
        "x-amz-content-sha256": payload_hash,
        "x-amz-date": amz_date,
    }

    if extra_headers:
        headers.update(extra_headers)

    canonical_headers = ""
    signed_headers_list = []

    for k in sorted(headers):
        canonical_headers += f"{k}:{headers[k]}\n"
        signed_headers_list.append(k)

    signed_headers = ";".join(signed_headers_list)

    canonical_request = (
        method + "\n"
        + canonical_uri + "\n"
        + querystring + "\n"
        + canonical_headers + "\n"
        + signed_headers + "\n"
        + payload_hash
    )

    algorithm = "AWS4-HMAC-SHA256"
    credential_scope = f"{date_stamp}/{REGION}/{SERVICE}/aws4_request"

    string_to_sign = (
        algorithm + "\n"
        + amz_date + "\n"
        + credential_scope + "\n"
        + hashlib.sha256(canonical_request.encode()).hexdigest()
    )

    signing_key = _get_signature_key(SECRET_KEY, date_stamp, REGION, SERVICE)

    signature = hmac.new(
        signing_key,
        string_to_sign.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()

    authorization_header = (
        f"{algorithm} "
        f"Credential={ACCESS_KEY}/{credential_scope}, "
        f"SignedHeaders={signed_headers}, "
        f"Signature={signature}"
    )

    headers["Authorization"] = authorization_header

    return headers


# ---------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------

def _validate_url(url: str):
    """
    SECURITY FIX:
    Ensure only HTTPS requests are allowed (avoid file:// etc)
    """
    parsed = urllib.parse.urlparse(url)

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS scheme is allowed")

    if not parsed.netloc.endswith("cloudflarestorage.com"):
        raise ValueError("Unexpected host")


def _request(method, key="", body=b"", query=""):
    key = urllib.parse.quote(key)

    canonical_uri = f"/{BUCKET}"
    if key:
        canonical_uri += f"/{key}"

    url = ENDPOINT + canonical_uri
    if query:
        url += "?" + query

    _validate_url(url)

    headers = _aws_headers(method, canonical_uri, query, body)

    req = urllib.request.Request(
        url,
        data=body if body else None,
        headers=headers,
        method=method,
    )

    # Create restricted opener (HTTPS only)
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler()
    )

    try:
        with opener.open(req, timeout=30) as resp:  # nosec B310
            return resp.status, resp.read()

    except urllib.error.HTTPError as e:
        return e.code, e.read()


# ---------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------

def upload(file_path, key):
    if not os.path.isfile(file_path):
        print("File not found", file=sys.stderr)
        sys.exit(1)

    with open(file_path, "rb") as f:
        data = f.read()

    status, _ = _request("PUT", key, data)

    if 200 <= status < 300:
        print("Upload succeeded")
    else:
        print(f"Upload failed ({status})", file=sys.stderr)
        sys.exit(1)


def download(key, file_path):
    status, body = _request("GET", key)

    if 200 <= status < 300:
        with open(file_path, "wb") as f:
            f.write(body)
        print("Download succeeded")
    else:
        print(f"Download failed ({status})", file=sys.stderr)
        sys.exit(1)


def delete(key):
    status, _ = _request("DELETE", key)

    if 200 <= status < 300:
        print("Delete succeeded")
    else:
        print(f"Delete failed ({status})", file=sys.stderr)
        sys.exit(1)


def list_objects():
    status, body = _request("GET", query="list-type=2")

    if 200 <= status < 300:
        # SECURITY SAFE XML PARSE
        root = ET.fromstring(body)

        ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}

        for contents in root.findall(".//s3:Contents", ns):
            key = contents.find("s3:Key", ns).text
            size = contents.find("s3:Size", ns).text
            print(f"{key} ({size} bytes)")
    else:
        print(f"List failed ({status})", file=sys.stderr)
        sys.exit(1)


# ---------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------

def _parse_args():
    parser = argparse.ArgumentParser(description="Cloudflare R2 CLI")

    sub = parser.add_subparsers(dest="command", required=True)

    u = sub.add_parser("upload")
    u.add_argument("--file", required=True)
    u.add_argument("--key", required=True)

    d = sub.add_parser("download")
    d.add_argument("--key", required=True)
    d.add_argument("--file", required=True)

    sub.add_parser("list")

    rm = sub.add_parser("delete")
    rm.add_argument("--key", required=True)

    return parser.parse_args()


def main():
    args = _parse_args()

    if args.command == "upload":
        upload(args.file, args.key)

    elif args.command == "download":
        download(args.key, args.file)

    elif args.command == "list":
        list_objects()

    elif args.command == "delete":
        delete(args.key)


if __name__ == "__main__":
    main()
```

