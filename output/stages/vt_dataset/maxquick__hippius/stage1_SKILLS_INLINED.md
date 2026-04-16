---
name: hippius
description: Hippius decentralized storage on Bittensor Subnet 75 — upload files, query storage, manage buckets via S3-compatible API. Use when user asks to upload to Hippius, check storage status, set up Hippius credentials, list buckets/files, or asks about IPFS vs S3 options.
---

# Hippius Storage

Hippius is decentralized cloud storage on Bittensor SN75 with S3-compatible API.

**Recommended path:** S3 endpoint (`s3.hippius.com`) — the public IPFS node is deprecated.

## Quick Reference

| Key | Value |
|-----|-------|
| S3 Endpoint | `https://s3.hippius.com` |
| S3 Region | `decentralized` |
| Access Key Format | `hip_xxxxxxxxxxxx` |
| Console | [console.hippius.com](https://console.hippius.com) |
| Python CLI | `pip install hippius` (requires self-hosted IPFS node) |

## Setup

1. Get S3 credentials from [console.hippius.com](https://console.hippius.com/dashboard/settings) → Settings → API Keys
2. Set environment variables:
   ```bash
   export HIPPIUS_S3_ACCESS_KEY="hip_your_access_key"
   export HIPPIUS_S3_SECRET_KEY="your_secret_key"
   ```
3. Test: `aws --endpoint-url https://s3.hippius.com --region decentralized s3 ls`

## Common Operations

### Upload
```bash
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 cp <file> s3://<bucket>/<key>
```

### Download
```bash
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 cp s3://<bucket>/<key> <local_path>
```

### List buckets
```bash
aws --endpoint-url https://s3.hippius.com --region decentralized s3 ls
```

### List objects
```bash
aws --endpoint-url https://s3.hippius.com --region decentralized s3 ls s3://<bucket>/ --recursive
```

### Create bucket
```bash
aws --endpoint-url https://s3.hippius.com --region decentralized s3 mb s3://<bucket>
```

### Sync directory
```bash
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 sync ./local-dir/ s3://<bucket>/remote-dir/
```

## Python (boto3)

```python
import boto3
import os

s3 = boto3.client(
    's3',
    endpoint_url='https://s3.hippius.com',
    aws_access_key_id=os.environ['HIPPIUS_S3_ACCESS_KEY'],
    aws_secret_access_key=os.environ['HIPPIUS_S3_SECRET_KEY'],
    region_name='decentralized'
)

# Upload
s3.upload_file('local.txt', 'my-bucket', 'remote.txt')

# Download
s3.download_file('my-bucket', 'remote.txt', 'downloaded.txt')

# List
for obj in s3.list_objects_v2(Bucket='my-bucket').get('Contents', []):
    print(f"{obj['Key']} ({obj['Size']} bytes)")
```

## Scripts

- `scripts/query_storage.py` — Query S3 buckets/objects and RPC account info

Usage:
```bash
# List S3 buckets
python scripts/query_storage.py --s3-buckets

# List objects in bucket
python scripts/query_storage.py --s3-objects my-bucket

# Query blockchain credits (requires account address)
python scripts/query_storage.py --account 5Grwva... --credits
```

## References

- `references/storage_guide.md` — S3 vs IPFS comparison, code examples (Python, JS)
- `references/cli_commands.md` — `hippius` CLI reference (requires self-hosted IPFS node)

## Troubleshooting

**"Public store.hippius.network has been deprecated"**
Use S3 instead. The `hippius` CLI's IPFS commands require a self-hosted IPFS node.

**S3 auth errors**
- Access key must start with `hip_`
- Region must be `decentralized` (not `us-east-1`)
- Endpoint must be `https://s3.hippius.com`

## External Links

- [Hippius Docs](https://docs.hippius.com)
- [Hippius Console](https://console.hippius.com)
- [Hippius Stats](https://hipstats.com)
- [CLI GitHub](https://github.com/thenervelab/hippius-cli)

## [Additional Markdown]

### references/cli_commands.md

# Hippius CLI Commands Reference

**IMPORTANT**: The public IPFS endpoint is deprecated. Most commands require a self-hosted IPFS node. For most users, use the S3 endpoint instead.

## Installation

```bash
pip install hippius
```

## Configuration

Config stored at `~/.hippius/config.json`.

```bash
# View config
hippius config list

# Set HIPPIUS_KEY (API key from console.hippius.com)
hippius config set hippius hippius_key "your_hippius_key"

# Set seed phrase for blockchain operations
hippius config set substrate seed_phrase "your twelve word mnemonic"

# Set IPFS API URL (required for file operations)
hippius config set ipfs api_url http://localhost:5001
hippius config set ipfs local_ipfs true

# Reset to defaults
hippius config reset
```

## Account Management

```bash
hippius account login       # Interactive login with HIPPIUS_KEY
hippius account login-seed  # Interactive login with seed phrase
hippius account list        # List accounts
hippius account info        # Account info
hippius account balance     # Account balance
hippius account switch      # Switch account
```

## File Operations (Require IPFS Node)

All these fail without a configured IPFS node:

```bash
# Store (upload)
hippius store <file_path>
hippius store <file_path> --no-encrypt
hippius store <file_path> --encrypt

# Download
hippius download <CID> <output_path>

# Store directory
hippius store-dir <directory_path>

# Check if CID exists
hippius exists <CID>

# View file content
hippius cat <CID>

# Pin a CID
hippius pin <CID>

# Delete
hippius delete <CID>

# List files
hippius files

# Check credits
hippius credits
```

## Erasure Coding (Require IPFS Node)

```bash
# Erasure code a file
hippius erasure-code <file_path> --k 3 --m 5

# Reconstruct
hippius reconstruct <metadata_CID> <output_path>

# List erasure-coded files
hippius ec-files
```

## Global Options

```
--api-url <URL>       Custom IPFS API URL
--local-ipfs          Use local IPFS node (localhost:5001)
--substrate-url <URL> Custom Substrate WebSocket URL
--verbose / -v        Debug output
--encrypt             Encrypt files
--no-encrypt          Skip encryption
```

## S3 Alternative (Recommended)

Since IPFS endpoint is deprecated, use S3:

```bash
export AWS_ACCESS_KEY_ID="hip_your_access_key"
export AWS_SECRET_ACCESS_KEY="your_secret_key"

# Upload
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 cp file.txt s3://my-bucket/file.txt

# Download
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 cp s3://my-bucket/file.txt ./file.txt

# List
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 ls s3://my-bucket/
```

## Troubleshooting

**"Public store.hippius.network has been deprecated"**
- Use S3 instead (recommended)
- Or run local IPFS: `ipfs daemon` then `hippius config set ipfs api_url http://localhost:5001`

**Login Issues**
- `hippius account login` expects HIPPIUS_KEY (API key), not seed phrase
- For non-interactive setup, use `hippius config set` directly

### references/storage_guide.md

# Hippius Storage Guide

## Overview

Hippius offers S3-compatible storage with a decentralized backend on Bittensor Subnet 75.

**Current Status:**

| Storage Type | Status | Endpoint |
|-------------|--------|----------|
| **S3** | **Active (Recommended)** | `s3.hippius.com` |
| **IPFS** | Deprecated public node | Requires self-hosted IPFS node |

## S3-Compatible Storage

**Configuration:**
- Endpoint: `https://s3.hippius.com`
- Region: `decentralized`
- Auth: Access keys from console.hippius.com (prefix: `hip_`)

### AWS CLI

```bash
# Set credentials
export AWS_ACCESS_KEY_ID="hip_your_access_key"
export AWS_SECRET_ACCESS_KEY="your_secret_key"

# Create bucket
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 mb s3://my-bucket

# Upload a file
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 cp local_file.txt s3://my-bucket/remote_file.txt

# Download a file
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 cp s3://my-bucket/remote_file.txt local_file.txt

# List files
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 ls s3://my-bucket/

# List recursively
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 ls s3://my-bucket/ --recursive

# Sync directory
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 sync ./local-dir/ s3://my-bucket/remote-dir/

# Delete file
aws --endpoint-url https://s3.hippius.com --region decentralized \
    s3 rm s3://my-bucket/file.txt
```

### Python (boto3)

```python
import boto3

s3 = boto3.client(
    's3',
    endpoint_url='https://s3.hippius.com',
    aws_access_key_id='hip_your_access_key',
    aws_secret_access_key='your_secret_key',
    region_name='decentralized'
)

# Upload
s3.upload_file('local_file.txt', 'my-bucket', 'remote_file.txt')

# Download
s3.download_file('my-bucket', 'remote_file.txt', 'downloaded_file.txt')

# List objects
response = s3.list_objects_v2(Bucket='my-bucket')
for obj in response.get('Contents', []):
    print(f"{obj['Key']} ({obj['Size']} bytes)")

# Create bucket
s3.create_bucket(Bucket='my-new-bucket')
```

### Python (MinIO)

```python
from minio import Minio

client = Minio(
    "s3.hippius.com",
    access_key="hip_your_access_key",
    secret_key="your_secret_key",
    secure=True,
    region="decentralized"
)

# Upload
client.fput_object("my-bucket", "file.txt", "/path/to/file.txt")

# Download
client.fget_object("my-bucket", "file.txt", "/path/to/downloaded.txt")

# List objects
for obj in client.list_objects("my-bucket", recursive=True):
    print(f"{obj.object_name} ({obj.size} bytes)")
```

### JavaScript (MinIO)

```javascript
const { Client } = require('minio');

const client = new Client({
  endPoint: 's3.hippius.com',
  port: 443,
  useSSL: true,
  accessKey: 'hip_your_access_key',
  secretKey: 'your_secret_key',
  region: 'decentralized'
});

// Upload
await client.fPutObject('my-bucket', 'file.txt', '/path/to/file.txt');

// Download
await client.fGetObject('my-bucket', 'file.txt', '/path/to/downloaded.txt');

// List objects
const stream = client.listObjects('my-bucket', '', true);
stream.on('data', (obj) => console.log(obj.name, obj.size));
```

## IPFS Storage (Advanced)

The public IPFS endpoint is deprecated. To use IPFS:

1. Install and run IPFS daemon:
   ```bash
   brew install ipfs  # or equivalent
   ipfs init
   ipfs daemon
   ```

2. Configure hippius CLI:
   ```bash
   pip install hippius
   hippius config set ipfs api_url http://localhost:5001
   hippius config set ipfs local_ipfs true
   ```

3. Use hippius commands:
   ```bash
   hippius store /path/to/file.txt --no-encrypt
   hippius download QmYourCID /path/to/output.txt
   hippius pin QmYourCID
   hippius files
   ```

## Best Practices

1. **Use `decentralized` region** — not `us-east-1`
2. **Secure credentials** — use environment variables
3. **Organize with prefixes** — e.g., `snapshots/`, `files/`
4. **Keep a `latest` alias** — copy important files to a known key like `latest.tar.gz`
5. **Test round-trips** — verify upload AND download work

## Troubleshooting

**S3 Access Errors:**
- Verify access key starts with `hip_`
- Region must be `decentralized`
- Endpoint must be `https://s3.hippius.com`

**"Public store.hippius.network has been deprecated":**
Use S3 instead, or set up a local IPFS node.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maxquick",
  "slug": "hippius",
  "displayName": "Hippius Storage",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770965277680,
    "commit": "https://github.com/openclaw/skills/commit/5eab708233d1c2ac3a18ac9a0aa60b57e3410523"
  },
  "history": []
}
```

### scripts/query_storage.py

```python
#!/usr/bin/env python3
"""
Hippius Storage Query Script

Query storage information via:
1. S3 endpoint (s3.hippius.com) — for bucket/object listing (recommended)
2. Hippius RPC API (api.hippius.io) — for blockchain-level file/credit info

Requires either:
- S3: HIPPIUS_S3_ACCESS_KEY + HIPPIUS_S3_SECRET_KEY env vars (and aws CLI)
- RPC: Account address in SS58 format
"""

import json
import os
import subprocess
import sys
import argparse
from typing import Dict, Any, Optional
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


class Colors:
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    NC = '\033[0m'


def print_error(message: str) -> None:
    print(f"{Colors.RED}ERROR: {message}{Colors.NC}", file=sys.stderr)


def print_success(message: str) -> None:
    print(f"{Colors.GREEN}{message}{Colors.NC}")


def print_warning(message: str) -> None:
    print(f"{Colors.YELLOW}{message}{Colors.NC}")


def print_info(message: str) -> None:
    print(f"{Colors.BLUE}{message}{Colors.NC}")


def format_bytes(bytes_value: int) -> str:
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_value < 1024.0:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024.0
    return f"{bytes_value:.2f} PB"


# ---------------------------------------------------------------------------
# S3 Queries (recommended)
# ---------------------------------------------------------------------------

def get_s3_env() -> dict:
    """Get S3 environment variables for aws CLI calls."""
    access_key = os.environ.get("HIPPIUS_S3_ACCESS_KEY", "")
    secret_key = os.environ.get("HIPPIUS_S3_SECRET_KEY", "")
    if not access_key or not secret_key:
        return {}
    return {
        **os.environ,
        "AWS_ACCESS_KEY_ID": access_key,
        "AWS_SECRET_ACCESS_KEY": secret_key,
    }


def s3_cmd(args: list, env: dict) -> Optional[str]:
    """Run an aws s3 command and return stdout."""
    cmd = [
        "aws", "--endpoint-url", "https://s3.hippius.com",
        "--region", "decentralized",
    ] + args
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, env=env)
        if result.returncode != 0:
            print_error(f"aws s3 command failed: {result.stderr.strip()}")
            return None
        return result.stdout
    except FileNotFoundError:
        print_error("AWS CLI not found. Install with: pip install awscli")
        return None


def query_s3_buckets(env: dict) -> None:
    """List S3 buckets."""
    print_info("Listing S3 buckets...")
    print()
    output = s3_cmd(["s3", "ls"], env)
    if output is None:
        return
    if not output.strip():
        print_warning("No buckets found")
        return

    print("=" * 60)
    print("  S3 Buckets")
    print("=" * 60)
    print()
    lines = output.strip().split("\n")
    for line in lines:
        print(f"  {line}")
    print()
    print_success(f"Total buckets: {len(lines)}")


def query_s3_objects(bucket: str, env: dict, prefix: str = "") -> None:
    """List objects in an S3 bucket."""
    target = f"s3://{bucket}/{prefix}"
    print_info(f"Listing objects in {target}...")
    print()
    output = s3_cmd(["s3", "ls", target, "--recursive", "--human-readable"], env)
    if output is None:
        return
    if not output.strip():
        print_warning(f"No objects found in {target}")
        return

    print("=" * 60)
    print(f"  Objects in {target}")
    print("=" * 60)
    print()
    lines = output.strip().split("\n")
    for line in lines:
        print(f"  {line}")
    print()
    print_success(f"Total objects: {len(lines)}")


# ---------------------------------------------------------------------------
# RPC Queries (blockchain-level)
# ---------------------------------------------------------------------------

def rpc_call(method: str, params: list, api_url: str = "http://api.hippius.io") -> Optional[Dict[str, Any]]:
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1
    }
    headers = {"Content-Type": "application/json"}
    try:
        request = Request(
            api_url,
            data=json.dumps(payload).encode('utf-8'),
            headers=headers
        )
        with urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode('utf-8'))
            if "error" in data:
                print_error(f"RPC Error: {data['error']}")
                return None
            return data.get("result")
    except HTTPError as e:
        print_error(f"HTTP Error: {e.code} - {e.reason}")
        return None
    except URLError as e:
        print_error(f"Connection Error: {e.reason}")
        return None
    except json.JSONDecodeError:
        print_error("Failed to parse API response")
        return None
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return None


def query_user_files(account_id: str) -> None:
    print_info(f"Querying files for account: {account_id}")
    print()
    result = rpc_call("get_user_files", [account_id])
    if result is None:
        print_error("Failed to retrieve user files")
        return
    if not result or len(result) == 0:
        print_warning("No files found for this account")
        return

    print("=" * 60)
    print("  User Files (IPFS/Blockchain)")
    print("=" * 60)
    print()
    for idx, file_info in enumerate(result, 1):
        print(f"File #{idx}")
        print(f"  Hash: {file_info.get('hash', 'N/A')}")
        print(f"  Name: {file_info.get('name', 'N/A')}")
        print(f"  Size: {format_bytes(file_info.get('size', 0))}")
        miners = file_info.get('miners', [])
        print(f"  Pinning Miners: {', '.join(miners) if miners else 'None'}")
        print()
    print_success(f"Total files: {len(result)}")


def query_total_storage(account_id: str) -> None:
    print_info(f"Querying total storage for account: {account_id}")
    print()
    result = rpc_call("calculate_total_file_size", [account_id])
    if result is None:
        print_error("Failed to retrieve total storage")
        return

    print("=" * 60)
    print("  Total Storage Used (Blockchain)")
    print("=" * 60)
    print()
    total_bytes = int(result)
    print(f"  Total: {format_bytes(total_bytes)} ({total_bytes:,} bytes)")
    print()
    print_success("Storage query complete")


def query_account_credits(account_id: str) -> None:
    print_info(f"Querying credits for account: {account_id}")
    print()
    result = rpc_call("get_free_credits_rpc", [account_id])
    if result is None:
        print_error("Failed to retrieve account credits")
        return

    print("=" * 60)
    print("  Account Credits")
    print("=" * 60)
    print()
    credits = float(result) if result else 0.0
    print(f"  Free Credits: {credits:.4f}")
    print()
    if credits < 1.0:
        print_warning("Low credit balance - consider adding credits")
    else:
        print_success("Credit balance is healthy")


def main():
    parser = argparse.ArgumentParser(
        description="Query Hippius storage information",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # List S3 buckets (requires HIPPIUS_S3_ACCESS_KEY/SECRET_KEY)
  %(prog)s --s3-buckets

  # List objects in an S3 bucket
  %(prog)s --s3-objects my-bucket

  # List objects with a prefix
  %(prog)s --s3-objects my-bucket --prefix snapshots/

  # Query blockchain files for an account
  %(prog)s --account 5GrwvaEF... --files

  # Query credits for an account
  %(prog)s --account 5GrwvaEF... --credits

  # Query all blockchain info for an account
  %(prog)s --account 5GrwvaEF...
        """
    )

    # S3 queries
    s3_group = parser.add_argument_group("S3 queries (recommended)")
    s3_group.add_argument(
        "--s3-buckets",
        action="store_true",
        help="List S3 buckets"
    )
    s3_group.add_argument(
        "--s3-objects",
        metavar="BUCKET",
        help="List objects in an S3 bucket"
    )
    s3_group.add_argument(
        "--prefix",
        default="",
        help="Key prefix filter for --s3-objects"
    )

    # RPC queries
    rpc_group = parser.add_argument_group("Blockchain/RPC queries")
    rpc_group.add_argument(
        "--account",
        metavar="ADDRESS",
        help="Hippius account address (SS58 format)"
    )
    rpc_group.add_argument(
        "--files",
        action="store_true",
        help="Query user files (requires --account)"
    )
    rpc_group.add_argument(
        "--storage",
        action="store_true",
        help="Query total storage used (requires --account)"
    )
    rpc_group.add_argument(
        "--credits",
        action="store_true",
        help="Query account credits (requires --account)"
    )
    rpc_group.add_argument(
        "--api-url",
        default="http://api.hippius.io",
        help="Hippius RPC API URL (default: http://api.hippius.io)"
    )

    args = parser.parse_args()

    ran_something = False

    # S3 queries
    s3_env = get_s3_env()
    if args.s3_buckets:
        if not s3_env:
            print_error("Set HIPPIUS_S3_ACCESS_KEY and HIPPIUS_S3_SECRET_KEY environment variables")
            sys.exit(1)
        query_s3_buckets(s3_env)
        ran_something = True

    if args.s3_objects:
        if not s3_env:
            print_error("Set HIPPIUS_S3_ACCESS_KEY and HIPPIUS_S3_SECRET_KEY environment variables")
            sys.exit(1)
        query_s3_objects(args.s3_objects, s3_env, args.prefix)
        ran_something = True

    # RPC queries
    if args.account:
        specific = args.files or args.storage or args.credits
        if not specific:
            # Query all
            query_user_files(args.account)
            print()
            query_total_storage(args.account)
            print()
            query_account_credits(args.account)
        else:
            if args.files:
                query_user_files(args.account)
                print()
            if args.storage:
                query_total_storage(args.account)
                print()
            if args.credits:
                query_account_credits(args.account)
                print()
        ran_something = True

    if not ran_something:
        # Default: try S3 buckets if creds available, otherwise show help
        if s3_env:
            query_s3_buckets(s3_env)
        else:
            parser.print_help()
            print()
            print_info("Quick start:")
            print("  Set HIPPIUS_S3_ACCESS_KEY and HIPPIUS_S3_SECRET_KEY, then run:")
            print(f"  {sys.argv[0]} --s3-buckets")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        print_warning("Operation cancelled by user")
        sys.exit(130)
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        sys.exit(1)
```

