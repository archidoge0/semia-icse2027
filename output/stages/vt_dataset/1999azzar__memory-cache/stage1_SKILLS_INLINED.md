---
name: memory-cache
description: High-performance temporary storage system using Redis. Supports namespaced keys (mema:*), TTL management, and session context caching. Use for: (1) Saving agent state, (2) Caching API results, (3) Sharing data between sub-agents.
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":["REDIS_URL"]},"install":[{"id":"pip-dependencies","kind":"exec","command":"pip install -r requirements.txt"}]}}
---

# Memory Cache

Standardized Redis-backed caching system for OpenClaw agents.

## Prerequisites
- **Binary**: `python3` must be available on the host.
- **Credentials**: `REDIS_URL` environment variable (e.g., `redis://localhost:6379/0`).

## Setup
1. Copy `env.example.txt` to `.env`.
2. Configure your connection in `.env`.
3. Dependencies are listed in `requirements.txt`.

## Core Workflows

### 1. Store and Retrieve
- **Store**: `python3 $WORKSPACE/skills/memory-cache/scripts/cache_manager.py set mema:cache:<name> <value> [--ttl 3600]`
- **Fetch**: `python3 $WORKSPACE/skills/memory-cache/scripts/cache_manager.py get mema:cache:<name>`

### 2. Search & Maintenance
- **Scan**: `python3 $WORKSPACE/skills/memory-cache/scripts/cache_manager.py scan [pattern]`
- **Ping**: `python3 $WORKSPACE/skills/memory-cache/scripts/cache_manager.py ping`

## Key Naming Convention
Strictly enforce the `mema:` prefix:
- `mema:context:*` – Session state.
- `mema:cache:*` – Volatile data.
- `mema:state:*` – Persistent state.

## [Additional Markdown]

### references/key-standards.md

# Redis Key Naming Standards

## Core Namespace: `mema:`

### 1. Ephemeral Context (Short-Term Memory)
- **Prefix**: `mema:context:`
- **Purpose**: Store conversation state, recent tool outputs, or temporary reasoning buffers.
- **TTL**: 1-24 hours.
- **Examples**:
  - `mema:context:summary` (Current active context summary)
  - `mema:context:last_search` (Last search results)

### 2. Task Queues
- **Prefix**: `mema:queue:`
- **Purpose**: Managing background tasks or agent handoffs.
- **Structure**: Lists or Streams.
- **Examples**:
  - `mema:queue:pending_reports`
  - `mema:queue:notifications`

### 3. Application State (Persistent)
- **Prefix**: `mema:state:`
- **Purpose**: Long-term configuration or state flags.
- **TTL**: None (Persistent).
- **Examples**:
  - `mema:state:maintenance_mode` (1/0)
  - `mema:state:last_backup_ts`

### 4. Cache (External Data)
- **Prefix**: `mema:cache:`
- **Purpose**: Cached API responses (Google, Wiki, etc.).
- **TTL**: 24h - 7 days.
- **Examples**:
  - `mema:cache:search:<hash>`
  - `mema:cache:rss:<feed_id>`

## Best Practices
1.  **Colon Separators**: Always use `:` to separate hierarchy.
2.  **Snake Case**: Use `snake_case` for segments.
3.  **Deterministic**: Key names should be predictable (e.g., using hashes of inputs).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1999azzar",
  "slug": "memory-cache",
  "displayName": "Memory Cache",
  "latest": {
    "version": "1.1.9",
    "publishedAt": 1771264297872,
    "commit": "https://github.com/openclaw/skills/commit/57899001be9099f3e657b35b28ece76fe92c336b"
  },
  "history": [
    {
      "version": "1.1.4",
      "publishedAt": 1771262958120,
      "commit": "https://github.com/openclaw/skills/commit/6f67dae4a866c0b0f4e987cb26f3f1dc254c87af"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770939626089,
      "commit": "https://github.com/openclaw/skills/commit/e6244a197d807a6ead0389e77b601d9ebaa44a13"
    }
  ]
}
```

### env.example.txt

```text
REDIS_URL=redis://localhost:6379/0
# Optional: Individual connection settings
# REDIS_HOST=localhost
# REDIS_PORT=6379
# REDIS_PASSWORD=
# REDIS_DB=0
# REDIS_SOCKET_TIMEOUT=5
# REDIS_SOCKET_CONNECT_TIMEOUT=5
```

### requirements.txt

```text
redis>=5.0.0
python-dotenv>=1.0.0
```

### scripts/cache.sh

```shell
#!/usr/bin/env bash
set -e

BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$BASE_DIR/../.venv"
REQ_FILE="$BASE_DIR/../requirements.txt"
PYTHON_SCRIPT="$BASE_DIR/cache_manager.py"

if [ ! -d "$VENV_DIR" ]; then
    echo "Initializing environment..."
    python3 -m venv "$VENV_DIR"
    source "$VENV_DIR/bin/activate"
    pip install -q --upgrade pip
    pip install -q -r "$REQ_FILE"
    echo "Environment ready."
else
    source "$VENV_DIR/bin/activate"
fi

python3 "$PYTHON_SCRIPT" "$@"
```

### scripts/cache_manager.py

```python
#!/usr/bin/env python3
"""
Mema Memory Cache Manager. Fast, robust Redis client with key validation.
Uses redis-py connection pool, SCAN (not KEYS), timeouts, and retries.
"""
import argparse
import json
import os
import re
import sys
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

try:
    import redis
    from redis.backoff import ExponentialBackoff
    from redis.retry import Retry
except ImportError:
    print("Error: redis package required. Run: pip install redis", file=sys.stderr)
    sys.exit(1)

REDIS_URL = os.getenv("REDIS_URL")
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_DB = int(os.getenv("REDIS_DB", "0"))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD") or None
REDIS_SOCKET_TIMEOUT = float(os.getenv("REDIS_SOCKET_TIMEOUT", "5.0"))
REDIS_SOCKET_CONNECT_TIMEOUT = float(os.getenv("REDIS_SOCKET_CONNECT_TIMEOUT", "2.0"))

KEY_PREFIX = "mema:"
KEY_PATTERN = re.compile(r"^mema:[a-z]+:[a-zA-Z0-9_:.-]+$")
MAX_KEY_LEN = 512
MAX_VALUE_LEN = 512 * 1024  # 512 MiB


class CacheError(Exception):
    pass


class KeyValidationError(CacheError):
    pass


def _client() -> redis.Redis:
    retry = Retry(ExponentialBackoff(cap=1.0), 3)
    if REDIS_URL:
        return redis.from_url(
            REDIS_URL,
            socket_timeout=REDIS_SOCKET_TIMEOUT,
            socket_connect_timeout=REDIS_SOCKET_CONNECT_TIMEOUT,
            retry=retry,
            retry_on_timeout=True,
            decode_responses=True,
        )
    return redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        db=REDIS_DB,
        password=REDIS_PASSWORD,
        socket_timeout=REDIS_SOCKET_TIMEOUT,
        socket_connect_timeout=REDIS_SOCKET_CONNECT_TIMEOUT,
        retry=retry,
        retry_on_timeout=True,
        decode_responses=True,
    )


def validate_key(key: str) -> None:
    if not key or not isinstance(key, str):
        raise KeyValidationError("Key must be a non-empty string")
    if len(key) > MAX_KEY_LEN:
        raise KeyValidationError(f"Key length exceeds {MAX_KEY_LEN}")
    if not key.startswith(KEY_PREFIX):
        raise KeyValidationError(f"Key must start with {KEY_PREFIX}")
    if not KEY_PATTERN.match(key):
        raise KeyValidationError(
            f"Key must match mema:<category>:<name> (snake_case, alphanumeric, : . - _)"
        )


def set_key(key: str, value: str, ttl: Optional[int] = None) -> str:
    validate_key(key)
    if len(value) > MAX_VALUE_LEN:
        raise CacheError(f"Value length exceeds {MAX_VALUE_LEN}")
    r = _client()
    try:
        if ttl and ttl > 0:
            r.set(key, value, ex=ttl)
        else:
            r.set(key, value)
        return "OK"
    except redis.RedisError as e:
        raise CacheError(str(e))


def get_key(key: str) -> Optional[str]:
    validate_key(key)
    r = _client()
    try:
        return r.get(key)
    except redis.RedisError as e:
        raise CacheError(str(e))


def del_key(key: str) -> int:
    validate_key(key)
    r = _client()
    try:
        return r.delete(key)
    except redis.RedisError as e:
        raise CacheError(str(e))


def exists_key(key: str) -> int:
    validate_key(key)
    r = _client()
    try:
        return r.exists(key)
    except redis.RedisError as e:
        raise CacheError(str(e))


def key_ttl(key: str) -> int:
    validate_key(key)
    r = _client()
    try:
        ttl = r.ttl(key)
        return ttl if ttl is not None else -2
    except redis.RedisError as e:
        raise CacheError(str(e))


def expire_key(key: str, ttl: int) -> bool:
    validate_key(key)
    if ttl <= 0:
        raise KeyValidationError("TTL must be positive")
    r = _client()
    try:
        return r.expire(key, ttl)
    except redis.RedisError as e:
        raise CacheError(str(e))


def scan_keys(pattern: str, count: int = 100) -> list[str]:
    if not pattern.startswith(KEY_PREFIX) and "*" not in pattern:
        pattern = f"{KEY_PREFIX}*" if pattern == "*" else f"{KEY_PREFIX}*{pattern}*"
    r = _client()
    try:
        return list(r.scan_iter(match=pattern, count=count))
    except redis.RedisError as e:
        raise CacheError(str(e))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Mema Memory Cache Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_set = subparsers.add_parser("set", help="Set a key (mema:category:name)")
    p_set.add_argument("key", help="Key (e.g. mema:cache:search:123)")
    p_set.add_argument("value", help="String value")
    p_set.add_argument("--ttl", type=int, help="TTL in seconds")
    p_set.add_argument("--json", action="store_true", help="Encode value as JSON")

    p_get = subparsers.add_parser("get", help="Get a key")
    p_get.add_argument("key")
    p_get.add_argument("--json", action="store_true", help="Decode value as JSON")

    p_del = subparsers.add_parser("del", help="Delete a key")
    p_del.add_argument("key")

    p_exists = subparsers.add_parser("exists", help="Return 1 if key exists, 0 otherwise")
    p_exists.add_argument("key")

    p_ttl = subparsers.add_parser("ttl", help="Get key TTL in seconds (-1 no expiry, -2 missing)")
    p_ttl.add_argument("key")

    p_expire = subparsers.add_parser("expire", help="Set TTL on existing key")
    p_expire.add_argument("key")
    p_expire.add_argument("seconds", type=int, help="TTL in seconds")

    p_scan = subparsers.add_parser("scan", help="List keys by pattern (SCAN, safe for production)")
    p_scan.add_argument("pattern", default="*", nargs="?", help="Glob pattern (default: mema:*)")
    p_scan.add_argument("--count", type=int, default=100, help="SCAN count hint")

    p_keys = subparsers.add_parser("keys", help="List keys by pattern (alias for scan)")
    p_keys.add_argument("pattern", default="*", nargs="?", help="Glob pattern (default: mema:*)")

    p_ping = subparsers.add_parser("ping", help="Check Redis connection")

    args = parser.parse_args()

    try:
        if args.command == "set":
            value = args.value
            if getattr(args, "json", False):
                try:
                    json.loads(value)
                except json.JSONDecodeError:
                    value = json.dumps(value)
            print(set_key(args.key, value, getattr(args, "ttl", None)))
        elif args.command == "get":
            out = get_key(args.key)
            if out is None:
                return 0
            if getattr(args, "json", False):
                try:
                    parsed = json.loads(out)
                    print(json.dumps(parsed, indent=2))
                except json.JSONDecodeError:
                    print(out)
            else:
                print(out)
        elif args.command == "del":
            print(del_key(args.key))
        elif args.command == "exists":
            print(exists_key(args.key))
        elif args.command == "ttl":
            print(key_ttl(args.key))
        elif args.command == "expire":
            print("1" if expire_key(args.key, args.seconds) else "0")
        elif args.command == "scan":
            for k in scan_keys(args.pattern, getattr(args, "count", 100)):
                print(k)
        elif args.command == "keys":
            for k in scan_keys(args.pattern, 100):
                print(k)
        elif args.command == "ping":
            r = _client()
            r.ping()
            print("PONG")
    except KeyValidationError as e:
        print(f"Validation error: {e}", file=sys.stderr)
        return 2
    except CacheError as e:
        print(f"Cache error: {e}", file=sys.stderr)
        return 1
    except redis.RedisError as e:
        print(f"Redis error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

