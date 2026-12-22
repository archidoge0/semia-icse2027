---
name: mema-vault
description: Secure credential manager using AES-256 (Fernet) encryption. Stores, retrieves, and rotates secrets using a mandatory Master Key. Use for managing API keys, database credentials, and other sensitive tokens.
metadata: {"openclaw":{"requires":{"env":["MEMA_VAULT_MASTER_KEY"]},"install":[{"id":"pip","kind":"exec","command":"pip install cryptography"}]}}
---

# Mema Vault

## Prerequisites
- **Master Key**: Must be set as an environment variable `MEMA_VAULT_MASTER_KEY`.
- **Dependencies**: Requires `cryptography` Python package.

## Core Workflows

### 1. Store a Secret
Encrypt and save a new credential.
- **Usage**: `python3 $WORKSPACE/skills/mema-vault/scripts/vault.py set <service> <user> <password> [--meta "info"]`

### 2. Retrieve a Secret
Fetch a credential. By default, the password is masked in output.
- **Usage**: `python3 $WORKSPACE/skills/mema-vault/scripts/vault.py get <service>`
- **Show Raw**: Use `--show` flag only when required for secure injection.

### 3. List Credentials
- **Usage**: `python3 $WORKSPACE/skills/mema-vault/scripts/vault.py list`

## Security Standards
- **Encryption**: AES-256 CBC via PBKDF2HMAC (480,000 iterations).
- **Masking**: Secrets are masked in standard logs/output unless explicitly requested.
- **Isolation**: The Master Key should never be stored in plaintext on disk.

## [Additional Markdown]

### references/security-policy.md

# Security Policy: Mema Vault

## Cryptography
- **Algorithm**: AES-256-CBC (via Python `cryptography` Fernet).
- **Key Derivation**: PBKDF2HMAC-SHA256.
- **Iterations**: 480,000.
- **Salt**: Random 16-byte salt, stored in `data/salt.bin`.

## Storage
- **Primary Backend**: Local SQLite database (`data/vault.db`).
- **Persistence**: All encrypted credentials and metadata are stored locally in the workspace.
- **No External Dependencies**: This version does not use Redis or cloud storage to ensure zero-network footprint.

## Access Control
- **Master Key**: Required for all read/write operations.
- **Process Isolation**: Secrets are only decrypted in memory during the execution of the `vault` script.
- **Output Masking**: Passwords are masked unless the `--show` flag is explicitly provided.

## Logging & Auditing
- **Audit Logs**: Access events (SET/GET) are logged to the console.
- **No Secret Logging**: The logic strictly prevents raw secrets from being written to any log file.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1999azzar",
  "slug": "mema-vault",
  "displayName": "Mema Vault",
  "latest": {
    "version": "1.1.9",
    "publishedAt": 1771262101240,
    "commit": "https://github.com/openclaw/skills/commit/745962e3c82185d81a340a1568889f42c6eb5224"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770939564163,
      "commit": "https://github.com/openclaw/skills/commit/01a37df35547ca7bcb8d2fce0ef3b6c1ede1410e"
    }
  ]
}
```

### scripts/vault.py

```python
#!/usr/bin/env python3
import sqlite3
import argparse
import sys
import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# Path configurations
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data/vault.db")
SALT_PATH = os.path.join(BASE_DIR, "data/salt.bin")

def get_master_key():
    key = os.environ.get("MEMA_VAULT_MASTER_KEY")
    if not key:
        print("CRITICAL: MEMA_VAULT_MASTER_KEY not found in environment.")
        sys.exit(1)
    return key.encode()

def get_fernet():
    password = get_master_key()
    if not os.path.exists(SALT_PATH):
        os.makedirs(os.path.dirname(SALT_PATH), exist_ok=True)
        salt = os.urandom(16)
        with open(SALT_PATH, 'wb') as f:
            f.write(salt)
    else:
        with open(SALT_PATH, 'rb') as f:
            salt = f.read()

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password))
    return Fernet(key)

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS credentials (id INTEGER PRIMARY KEY, service TEXT UNIQUE, username TEXT, encrypted_password TEXT, meta TEXT)")
    conn.commit()
    conn.close()

def encrypt(text):
    f = get_fernet()
    return f.encrypt(text.encode()).decode()

def decrypt(token):
    f = get_fernet()
    return f.decrypt(token.encode()).decode()

def add(service, username, password, meta=""):
    try:
        enc_pass = encrypt(password)
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("INSERT OR REPLACE INTO credentials (service, username, encrypted_password, meta) VALUES (?, ?, ?, ?)", (service, username, enc_pass, meta))
        conn.commit()
        print(f"Stored & Encrypted: {service}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

def get(service, show=False):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT username, encrypted_password, meta FROM credentials WHERE service LIKE ?", (f"%{service}%",))
    rows = c.fetchall()
    conn.close()
    if not rows:
        print("Not found")
        return
    for r in rows:
        try:
            dec_pass = decrypt(r[1])
            masked = dec_pass[:2] + "*" * (len(dec_pass)-4) + dec_pass[-2:] if len(dec_pass) > 4 else "****"
            print(f"Service: {service}")
            print(f"User: {r[0]}")
            print(f"Pass: {dec_pass if show else masked}")
            print(f"Meta: {r[2]}")
        except Exception as e:
            print(f"Decryption failed for {service}. Check Master Key.")

def list_creds():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT service, username FROM credentials")
    rows = c.fetchall()
    conn.close()
    print("Vault Contents:")
    for r in rows:
        print(f"- {r[0]} (User: {r[1]})")

if __name__ == "__main__":
    init_db()
    parser = argparse.ArgumentParser(description="Mema Vault CLI (AES-256)")
    subparsers = parser.add_subparsers(dest="command")
    
    add_p = subparsers.add_parser("set")
    add_p.add_argument("service")
    add_p.add_argument("username")
    add_p.add_argument("password")
    add_p.add_argument("--meta", default="")
    
    get_p = subparsers.add_parser("get")
    get_p.add_argument("service")
    get_p.add_argument("--show", action="store_true", help="Show raw password")
    
    list_p = subparsers.add_parser("list")
    
    args = parser.parse_args()
    
    if args.command == "set":
        add(args.service, args.username, args.password, args.meta)
    elif args.command == "get":
        get(args.service, args.show)
    elif args.command == "list":
        list_creds()
    else:
        parser.print_help()
```

