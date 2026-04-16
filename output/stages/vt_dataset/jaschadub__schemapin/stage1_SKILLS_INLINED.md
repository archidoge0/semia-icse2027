# SchemaPin Development Skills Guide

**Purpose**: This guide helps AI assistants quickly integrate SchemaPin into applications for cryptographic tool schema verification.

**For Full Documentation**: See the [README](https://github.com/ThirdKeyAI/SchemaPin/blob/main/README.md), [Technical Specification](https://github.com/ThirdKeyAI/SchemaPin/blob/main/TECHNICAL_SPECIFICATION.md), and language-specific READMEs in each subdirectory.

## What SchemaPin Does

SchemaPin prevents "MCP Rug Pull" attacks by enabling developers to cryptographically sign their tool schemas (ECDSA P-256 + SHA-256) and clients to verify schemas haven't been tampered with. It uses Trust-On-First-Use (TOFU) key pinning and RFC 8615 `.well-known` endpoints for public key discovery.

**Part of the ThirdKey trust stack**: SchemaPin (tool integrity) → AgentPin (agent identity) → Symbiont (runtime)

---

## Quick Start by Language

### Python

```bash
pip install schemapin
```

```python
from schemapin.crypto import KeyManager, SignatureManager
from schemapin.core import SchemaPinCore

# Generate keys
private_key, public_key = KeyManager.generate_keypair()

# Sign a schema
core = SchemaPinCore()
canonical = core.canonicalize_schema(schema_dict)
signature = SignatureManager.sign_schema(private_key, canonical)

# Verify
is_valid = SignatureManager.verify_signature(public_key, canonical, signature)
```

### JavaScript

```bash
npm install schemapin
```

```javascript
import { KeyManager, SignatureManager, SchemaPinCore } from 'schemapin';

// Generate keys
const { privateKey, publicKey } = KeyManager.generateKeypair();

// Sign a schema
const core = new SchemaPinCore();
const canonical = core.canonicalizeSchema(schema);
const signature = await SignatureManager.signSchema(privateKey, canonical);

// Verify
const isValid = await SignatureManager.verifySignature(publicKey, canonical, signature);
```

### Go

```bash
go get github.com/ThirdKeyAi/schemapin/go@v1.3.0
```

```go
import (
    "github.com/ThirdKeyAi/schemapin/go/pkg/core"
    "github.com/ThirdKeyAi/schemapin/go/pkg/crypto"
)

// Generate keys
km := crypto.NewKeyManager()
privKey, pubKey, _ := km.GenerateKeypair()

// Sign a schema
spc := core.NewSchemaPinCore()
canonical, _ := spc.CanonicalizeSchema(schema)
sig, _ := crypto.NewSignatureManager().SignSchema(privKey, canonical)

// Verify
valid, _ := crypto.NewSignatureManager().VerifySignature(pubKey, canonical, sig)
```

### Rust

```toml
[dependencies]
schemapin = "1.3"
```

```rust
use schemapin::crypto::{generate_key_pair, sign_data, verify_signature};
use schemapin::core::SchemaPinCore;

// Generate keys
let key_pair = generate_key_pair()?;

// Sign
let core = SchemaPinCore::new();
let canonical = core.canonicalize_schema(&schema)?;
let signature = sign_data(&key_pair.private_key_pem, &canonical)?;

// Verify
let is_valid = verify_signature(&key_pair.public_key_pem, &canonical, &signature)?;
```

---

## Core Concepts

### 1. Schema Canonicalization

Schemas are canonicalized (deterministic JSON serialization with sorted keys) before hashing. This ensures identical schemas always produce the same hash regardless of key ordering.

### 2. `.well-known` Discovery

Developers publish their public key at `https://example.com/.well-known/schemapin.json`:

```python
from schemapin.utils import create_well_known_response

response = create_well_known_response(
    public_key_pem=public_key_pem,
    developer_name="Acme Corp",
    schema_version="1.2",
    revocation_endpoint="https://example.com/.well-known/schemapin-revocations.json"
)
```

### 3. TOFU Key Pinning

On first verification, the developer's public key fingerprint is pinned. Subsequent verifications reject different keys for the same domain — detecting key substitution attacks.

### 4. Verification Workflows

**Online** (standard):
```python
workflow = SchemaVerificationWorkflow(pin_store)
result = workflow.verify_schema(schema, signature, "https://example.com")
```

**Offline** (v1.2.0 — no HTTP required):
```python
from schemapin.verification import verify_schema_offline, KeyPinStore

pin_store = KeyPinStore()
result = verify_schema_offline(
    schema, signature_b64, domain, tool_id,
    discovery_data, revocation_doc, pin_store
)
```

---

## v1.2.0 Features

### Standalone Revocation Documents

```python
from schemapin.revocation import (
    build_revocation_document, add_revoked_key,
    check_revocation, RevocationReason
)

doc = build_revocation_document("example.com")
add_revoked_key(doc, fingerprint, RevocationReason.KEY_COMPROMISE)
check_revocation(doc, some_fingerprint)  # raises if revoked
```

### Trust Bundles (Offline / Air-Gapped)

Pre-package discovery + revocation data for environments without internet:

```python
from schemapin.bundle import SchemaPinTrustBundle

bundle = SchemaPinTrustBundle.from_json(bundle_json_str)
discovery = bundle.find_discovery("example.com")
revocation = bundle.find_revocation("example.com")
```

### Pluggable Discovery Resolvers

```python
from schemapin.resolver import (
    WellKnownResolver,    # HTTP .well-known lookups
    LocalFileResolver,    # Local JSON files
    TrustBundleResolver,  # In-memory trust bundles
    ChainResolver,        # First-match fallthrough
)

# Chain: try bundle first, fall back to HTTP
resolver = ChainResolver([
    TrustBundleResolver.from_json(bundle_json),
    WellKnownResolver(timeout=10),
])
```

### Resolver-Based Verification

```python
from schemapin.verification import verify_schema_with_resolver

result = verify_schema_with_resolver(
    schema, signature_b64, domain, tool_id,
    resolver, pin_store
)
```

---

## v1.3.0 Features

### SkillSigner — File-Based Skill Folder Signing

Sign entire skill directories (e.g., a folder containing `SKILL.md`) with ECDSA P-256. Produces a `.schemapin.sig` manifest alongside the files, proving no file has been tampered with.

**Python:**
```python
from schemapin.skill import sign_skill, verify_skill_offline

# Sign a skill directory
sig = sign_skill("./my-skill/", private_key_pem, "example.com")
# Writes .schemapin.sig into ./my-skill/

# Verify offline
from schemapin.verification import KeyPinStore
result = verify_skill_offline("./my-skill/", discovery_data, sig, revocation_doc, KeyPinStore())
```

**JavaScript:**
```javascript
import { signSkill, verifySkillOffline } from 'schemapin/skill';

const sig = await signSkill('./my-skill/', privateKeyPem, 'example.com');
const result = verifySkillOffline('./my-skill/', discoveryData, sig, revDoc, pinStore);
```

**Go:**
```go
import "github.com/ThirdKeyAi/schemapin/go/pkg/skill"

sig, err := skill.SignSkill("./my-skill/", privateKeyPEM, "example.com", "", "")
result := skill.VerifySkillOffline("./my-skill/", disc, sig, rev, pinStore, "")
```

**Rust:**
```rust
use schemapin::skill::{sign_skill, verify_skill_offline};

let sig = sign_skill("./my-skill/", &private_key_pem, "example.com", None, None)?;
let result = verify_skill_offline("./my-skill/", &disc, Some(&sig), rev.as_ref(), Some(&pin_store), None);
```

### `.schemapin.sig` Format

```json
{
  "schemapin_version": "1.3",
  "skill_name": "my-skill",
  "skill_hash": "sha256:<root_hash>",
  "signature": "<base64_ecdsa_signature>",
  "signed_at": "2026-02-14T00:00:00Z",
  "domain": "example.com",
  "signer_kid": "sha256:<key_fingerprint>",
  "file_manifest": {
    "SKILL.md": "sha256:<file_hash>"
  }
}
```

### Tamper Detection

```python
from schemapin.skill import detect_tampered_files, canonicalize_skill

_, current_manifest = canonicalize_skill("./my-skill/")
tampered = detect_tampered_files(current_manifest, sig.file_manifest)
# tampered.modified, tampered.added, tampered.removed
```

---

## Server-Side Setup

### Publishing `.well-known` Endpoints

Python CLI tools are included:

```bash
# Generate a keypair
schemapin-keygen --output-dir ./keys

# Sign a schema
schemapin-sign --key ./keys/private.pem --schema schema.json

# Verify a signature
schemapin-verify --key ./keys/public.pem --schema schema.json --signature sig.b64
```

Go CLI equivalents are also available (`go install github.com/ThirdKeyAi/schemapin/go/cmd/...@v1.3.0`).

---

## Architecture

```
Developer                          Client (AI Platform)
─────────                          ────────────────────
1. Generate ECDSA P-256 keypair
2. Publish public key at           3. Discover public key from
   /.well-known/schemapin.json        /.well-known/schemapin.json
4. Sign tool schema                5. Verify signature
   (canonicalize → SHA-256            (canonicalize → SHA-256
    → ECDSA sign)                      → ECDSA verify)
                                   6. TOFU pin the key fingerprint
                                   7. Check revocation status
```

---

## Language API Reference

| Operation | Python | JavaScript | Go | Rust |
|-----------|--------|------------|----|----|
| Generate keys | `KeyManager.generate_keypair()` | `KeyManager.generateKeypair()` | `km.GenerateKeypair()` | `generate_key_pair()` |
| Sign schema | `SignatureManager.sign_schema()` | `SignatureManager.signSchema()` | `sm.SignSchema()` | `sign_data()` |
| Verify signature | `SignatureManager.verify_signature()` | `SignatureManager.verifySignature()` | `sm.VerifySignature()` | `verify_signature()` |
| Canonicalize | `SchemaPinCore().canonicalize_schema()` | `new SchemaPinCore().canonicalizeSchema()` | `spc.CanonicalizeSchema()` | `SchemaPinCore::new().canonicalize_schema()` |
| Discover key | `PublicKeyDiscovery.fetch_well_known()` | `PublicKeyDiscovery.fetchWellKnown()` | `FetchWellKnown()` | `WellKnownResolver` (fetch feature) |
| Offline verify | `verify_schema_offline()` | `verifySchemaOffline()` | `VerifySchemaOffline()` | `verify_schema_offline()` |
| Resolver verify | `verify_schema_with_resolver()` | `verifySchemaWithResolver()` | `VerifySchemaWithResolver()` | `verify_schema_with_resolver()` |
| Sign skill folder | `sign_skill()` | `signSkill()` | `skill.SignSkill()` | `sign_skill()` |
| Verify skill | `verify_skill_offline()` | `verifySkillOffline()` | `skill.VerifySkillOffline()` | `verify_skill_offline()` |
| Detect tampering | `detect_tampered_files()` | `detectTamperedFiles()` | `skill.DetectTamperedFiles()` | `detect_tampered_files()` |

---

## Testing

```bash
# Python
cd python && python -m pytest tests/ -v

# JavaScript
cd javascript && npm test

# Go
cd go && go test ./...

# Rust
cd rust && cargo test
```

---

## Pro Tips for AI Assistants

1. **Always canonicalize** before signing or verifying — raw JSON comparison will fail
2. **Use offline verification** when you have pre-fetched discovery data — avoids HTTP calls during schema validation
3. **Trust bundles** are ideal for CI/CD and air-gapped deployments
4. **ChainResolver** lets you layer resolvers: bundle → local files → HTTP as fallback
5. **TOFU pinning** means the first key seen for a domain is trusted — warn users on key changes
6. **All languages use the same crypto** — ECDSA P-256 + SHA-256, so cross-language verification works
7. **Revocation checking** should always be performed — both simple lists and standalone documents
8. **SkillSigner** signs entire directories — ideal for SKILL.md folders uploaded to registries like ClaWHub
9. **`.schemapin.sig`** is auto-excluded from hashing — you can re-sign a directory without removing the old signature first

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the SchemaPin project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.0] - 2026-02-14

### Added

#### SkillSigner — File-Based Skill Folder Signing & Verification (All Languages)

- **`skill` module (Rust, Python, JavaScript, Go)**: Deterministic directory canonicalization and cryptographic signing for AgentSkills (SKILL.md) folders.
- **`canonicalize_skill()`**: Recursively walks skill directory in sorted order, hashes each file as `SHA256(relative_path + content)`, produces deterministic root hash and file manifest. Skips `.schemapin.sig` and symlinks.
- **`parse_skill_name()`**: Extracts skill name from SKILL.md YAML frontmatter `name:` field, falls back to directory basename.
- **`sign_skill()`**: Signs a skill folder with an ECDSA P-256 private key. Writes `.schemapin.sig` JSON containing root hash, per-file manifest, signature, domain, signer KID, and timestamp.
- **`verify_skill_offline()`**: 7-step offline verification: load signature, validate discovery, extract key, check revocation, TOFU pin, canonicalize and compare, verify ECDSA signature.
- **`verify_skill_with_resolver()`**: Resolves discovery and revocation documents via `SchemaResolver` trait, then delegates to offline verification.
- **`load_signature()`**: Loads and parses `.schemapin.sig` JSON from a skill directory.
- **`detect_tampered_files()`**: Compares current file manifest against signed manifest, reports modified, added, and removed files.
- **`SkillSignature` struct**: Serializable signature document with `schemapin_version`, `skill_name`, `skill_hash`, `signature`, `signed_at`, `domain`, `signer_kid`, and `file_manifest`.

### Security

- Bumped `cryptography` dependency from 44.0.1/45.0.5 to 46.0.5 in Python and server packages.

## [1.2.0] - 2026-02-11

### Added

#### Rust Crate: Offline Verification, Trust Bundles, Resolver Abstraction

- **`error.rs`**: Unified `Error` type using `thiserror`, wrapping `crypto::Error` via `From`. Feature-gated `Http` variant. `ErrorCode` enum for structured verification results.
- **`types/discovery.rs`**: `WellKnownResponse` with optional `contact` and `revocation_endpoint` fields.
- **`types/revocation.rs`**: `RevocationDocument`, `RevokedKey`, `RevocationReason` enum (`KeyCompromise`, `Superseded`, `CessationOfOperation`, `PrivilegeWithdrawn`).
- **`types/pinning.rs`**: `PinnedTool`, `PinnedKey`, `TrustLevel` enum (`Tofu`, `Verified`, `Pinned`).
- **`types/bundle.rs`**: `SchemaPinTrustBundle`, `BundledDiscovery` with `find_discovery()` and `find_revocation()` methods.
- **`canonicalize.rs`**: JSON canonicalization with recursive key sorting and SHA-256 hashing. Functions: `canonicalize_schema()`, `hash_canonical()`, `canonicalize_and_hash()`.
- **`discovery.rs`**: URL construction, validation, builder. Functions: `construct_well_known_url()`, `validate_well_known_response()`, `build_well_known_response()`, `check_key_revocation()`, and fetch-gated `fetch_well_known()`.
- **`revocation.rs`**: Standalone revocation documents. Functions: `build_revocation_document()`, `add_revoked_key()`, `check_revocation()`, `check_revocation_combined()`, and fetch-gated `fetch_revocation_document()`.
- **`pinning.rs`**: TOFU key pinning keyed by `tool_id@domain`. `KeyPinStore` with `check_and_pin()`, `add_key()`, `get_tool()`, JSON serialization. `PinningResult` enum and `check_pinning()` wrapper.
- **`resolver.rs`**: `SchemaResolver` trait with 4 implementations: `WellKnownResolver` (fetch-gated), `LocalFileResolver`, `TrustBundleResolver`, `ChainResolver`. `AsyncSchemaResolver` trait (fetch-gated).
- **`verification.rs`**: `VerificationResult` struct. Functions: `verify_schema_offline()` (7-step flow), `verify_schema_with_resolver()`, and fetch-gated `verify_schema()`.

#### Python: Offline Verification, Trust Bundles, Resolver Abstraction

- **`revocation.py`**: `RevocationReason` enum, `RevokedKey`/`RevocationDocument` dataclasses. Functions: `build_revocation_document()`, `add_revoked_key()`, `check_revocation()`, `check_revocation_combined()`, `fetch_revocation_document()`.
- **`bundle.py`**: `SchemaPinTrustBundle` dataclass with `find_discovery()`, `find_revocation()`. Flattened `BundledDiscovery` format via dict merging.
- **`resolver.py`**: `SchemaResolver` ABC with 4 implementations: `WellKnownResolver`, `LocalFileResolver`, `TrustBundleResolver`, `ChainResolver`.
- **`verification.py`**: `ErrorCode` enum (8 codes), `KeyPinStore` in-memory pin store, `VerificationResult` dataclass. Functions: `verify_schema_offline()` (7-step flow), `verify_schema_with_resolver()`.
- **`utils.py`**: `create_well_known_response()` now accepts `revocation_endpoint` parameter, default `schema_version` changed to `"1.2"`.

#### JavaScript: Offline Verification, Trust Bundles, Resolver Abstraction

- **`revocation.js`**: `RevocationReason` constants. Functions: `buildRevocationDocument()`, `addRevokedKey()`, `checkRevocation()`, `checkRevocationCombined()`, `fetchRevocationDocument()`.
- **`bundle.js`**: Functions: `createTrustBundle()`, `createBundledDiscovery()`, `findDiscovery()`, `findRevocation()`, `parseTrustBundle()`. Flattened format via object spread.
- **`resolver.js`**: `SchemaResolver` base class with 4 implementations: `WellKnownResolver`, `LocalFileResolver`, `TrustBundleResolver`, `ChainResolver`.
- **`verification.js`**: `ErrorCode` constants, `KeyPinStore` class. Functions: `verifySchemaOffline()` (7-step flow), `verifySchemaWithResolver()`.
- **`utils.js`**: `createWellKnownResponse()` now accepts `revocationEndpoint` parameter, default `schemaVersion` changed to `"1.2"`.

#### Go: Offline Verification, Trust Bundles, Resolver Abstraction

- **`pkg/revocation/`**: `RevocationReason` type with constants, `RevokedKey`/`RevocationDocument` structs. Functions: `BuildRevocationDocument()`, `AddRevokedKey()`, `CheckRevocation()`, `CheckRevocationCombined()`, `FetchRevocationDocument()`.
- **`pkg/bundle/`**: `SchemaPinTrustBundle` struct with `FindDiscovery()`, `FindRevocation()`. `BundledDiscovery` with custom `MarshalJSON`/`UnmarshalJSON` for flattened format.
- **`pkg/resolver/`**: `SchemaResolver` interface with 4 implementations: `WellKnownResolver`, `LocalFileResolver`, `TrustBundleResolver`, `ChainResolver`.
- **`pkg/verification/`**: `ErrorCode` type (8 codes), `KeyPinStore` struct, `VerificationResult` struct. Functions: `VerifySchemaOffline()` (7-step flow), `VerifySchemaWithResolver()`.
- **`pkg/discovery/`**: Added `RevocationEndpoint` field to `WellKnownResponse`.
- **`pkg/utils/`**: `CreateWellKnownResponse()` now accepts `revocationEndpoint` parameter, default `schemaVersion` changed to `"1.2"`.

#### Specification Updates (v1.2)

- **Section 6**: Added `revocation_endpoint` and `contact` optional fields to `.well-known` response.
- **Section 8.5**: Standalone Revocation Document format.
- **Section 8.6**: Revocation Reasons (`key_compromise`, `superseded`, `cessation_of_operation`, `privilege_withdrawn`).
- **Section 8.7**: Combined Revocation Checking (simple list + standalone document).
- **Section 13**: Trust Bundles — format, use cases, `SchemaPinTrustBundle` structure.
- **Section 14**: Discovery Resolver — `SchemaResolver` abstraction, four implementations, `fetch` feature gate.
- **Section 15**: Offline Verification — `verify_schema_offline()` as core primitive, 7-step flow.
- **Section 12**: Updated backward compatibility note for v1.2.

### Changed

- **Rust**: Version bumped from 1.1.7 to 1.2.0
- **Rust**: Added `serde_json`, `thiserror`, `chrono` dependencies
- **Rust**: Added feature-gated `reqwest`, `tokio`, `async-trait` dependencies under `fetch` feature
- **Rust**: Added `tempfile` dev-dependency
- **Python**: Version bumped from 1.1.7 to 1.2.0
- **JavaScript**: Version bumped from 1.1.7 to 1.2.0
- **Go**: Version bumped from 1.1.7 to 1.2.0
- **All languages**: Default `schema_version` in `create_well_known_response()` changed from `"1.1"` to `"1.2"`

### Notes

- **Backward Compatible**: Existing core/crypto modules are untouched — no breaking changes in any language
- **No new dependencies**: Python uses stdlib `dataclasses`/`json`/`abc`, JS uses Node builtins, Go uses stdlib
- **Feature Flags** (Rust only): `default = []` (everything except HTTP). `fetch` enables HTTP-based discovery.
- 109 Python tests, 96 JavaScript tests, and all Go tests pass

## [1.1.7] - 2026-02-06

### Fixed

- **Go**: `NewSchemaVerificationWorkflow` now validates that pinning database path is not empty
- **Go**: Fixed all golangci-lint errors (unchecked error returns, gosimple, ineffassign)
- **Rust**: Fixed `cargo fmt` formatting issues in core and crypto modules
- **CI**: Fixed version consistency check in release-combined workflow (grep for `var Version` not `const Version`)
- **CI**: Fixed GitHub Release race condition where parallel release workflows would fail trying to create duplicate releases
- **CI**: Fixed duplicate `[dependencies]` section in crates.io release workflow test step

### Security

- **python-multipart**: Updated from 0.0.18 to 0.0.22 to fix HIGH severity CVE (dependabot alert #18)
- **js-yaml transitive CVE**: Eliminated by migrating ESLint from v8 to v9 flat config, removing the vulnerable transitive dependency (dependabot alert #17, MEDIUM severity)
- **brace-expansion**: Updated to fix low severity ReDoS vulnerability
- **cryptography**: Updated from 44.0.1 to 45.0.5 in server requirements to align with main Python package

### Changed

- **ESLint 9 migration**: Replaced legacy `.eslintrc.cjs` with `eslint.config.js` (flat config format) in JavaScript package
- **Version alignment**: Server and integration demo versions now aligned with core library versions

### Dependencies

- `python-multipart` 0.0.18 → 0.0.22 (server)
- `cryptography` 44.0.1 → 45.0.5 (server)
- `eslint` ^8.57.0 → ^9.0.0 (JavaScript devDependencies)
- Added `@eslint/js` ^9.0.0 and `globals` ^16.0.0 (JavaScript devDependencies)

## [1.1.0] - 2025-01-07

### Added

#### Phase 1: Key Revocation System
- **Schema Version 1.1**: Enhanced `.well-known/schemapin.json` format with `revoked_keys` array
- **Key Revocation Support**: Automatic checking of revoked keys during verification
- **Backward Compatibility**: Full support for schema v1.0 endpoints
- **Revocation Validation**: Comprehensive validation of revoked key entries

#### Phase 2: Interactive Key Pinning
- **Interactive Pinning**: User prompts for key pinning decisions with detailed information
- **Domain Policies**: Configurable policies for automatic vs. interactive pinning
- **Enhanced UX**: Rich terminal output with colored status indicators and clear prompts
- **Key Management**: Advanced key pinning with metadata and policy enforcement

#### Phase 3: CLI Tools
- **schemapin-keygen**: Complete key generation tool with ECDSA/RSA support
- **schemapin-sign**: Schema signing tool with batch processing and metadata
- **schemapin-verify**: Verification tool with interactive pinning and discovery
- **Comprehensive Options**: Full CLI interface with extensive configuration options

#### Phase 4: Integration Demo and Production Server
- **Integration Demo**: Complete cross-language compatibility demonstration
- **Production Server**: Docker-ready `.well-known` endpoint server
- **Real-world Examples**: Practical usage scenarios and deployment guides
- **Cross-language Testing**: Validation of Python/JavaScript interoperability

#### Phase 5: Package Management and Distribution
- **Python Package**: Complete PyPI-ready package with modern packaging standards
- **JavaScript Package**: npm-ready package with comprehensive metadata
- **Build Scripts**: Automated building and testing infrastructure
- **Distribution Tools**: Publishing workflows and validation scripts

### Enhanced

#### Core Functionality
- **ECDSA P-256 Signatures**: Industry-standard cryptographic verification
- **Schema Canonicalization**: Deterministic JSON serialization for consistent hashing
- **Trust-On-First-Use (TOFU)**: Secure key pinning with user control
- **Public Key Discovery**: RFC 8615 compliant `.well-known` endpoint discovery

#### Security Features
- **Key Revocation**: Comprehensive revocation checking and validation
- **Signature Verification**: Robust cryptographic signature validation
- **Key Pinning Storage**: Secure local storage of pinned keys with metadata
- **Domain Validation**: Proper domain-based key association and verification

#### Developer Experience
- **High-level APIs**: Simple workflows for both developers and clients
- **Comprehensive Testing**: Full test suites with security validation
- **Rich Documentation**: Complete API documentation and usage examples
- **Cross-platform Support**: Works on Linux, macOS, and Windows

#### Package Quality
- **Modern Packaging**: Uses pyproject.toml and latest npm standards
- **Comprehensive Metadata**: Rich package information for discoverability
- **Development Tools**: Integrated linting, testing, and quality checks
- **Security Compliance**: Bandit security scanning and vulnerability checks

### Technical Specifications

#### Cryptographic Standards
- **Signature Algorithm**: ECDSA with P-256 curve (secp256r1)
- **Hash Algorithm**: SHA-256 for schema integrity
- **Key Format**: PEM encoding for interoperability
- **Signature Format**: Base64 encoding for transport

#### Protocol Compliance
- **RFC 8615**: `.well-known` URI specification compliance
- **JSON Schema**: Structured schema validation and canonicalization
- **HTTP Standards**: Proper HTTP headers and status codes
- **Cross-language**: Full Python and JavaScript compatibility

#### Package Standards
- **Python**: PEP 517/518 compliant with pyproject.toml
- **JavaScript**: Modern ES modules with comprehensive exports
- **Semantic Versioning**: Proper version management and compatibility
- **License Compliance**: MIT license with proper attribution

### Dependencies

#### Python Requirements
- `cryptography>=41.0.0` - ECDSA cryptographic operations
- `requests>=2.31.0` - HTTP client for key discovery
- Python 3.8+ support with type hints

#### JavaScript Requirements
- Node.js 18.0.0+ - Modern JavaScript runtime
- Zero external dependencies - Uses built-in crypto module
- ES modules with proper exports configuration

### Breaking Changes
- None - Full backward compatibility maintained

### Security Notes
- All cryptographic operations use industry-standard algorithms
- Key revocation checking prevents use of compromised keys
- Interactive pinning provides user control over trust decisions
- Secure storage of pinned keys with proper metadata

### Migration Guide
- Existing v1.0 implementations continue to work without changes
- New features are opt-in and backward compatible
- CLI tools provide migration assistance for existing workflows

## [1.0.0] - 2024-12-01

### Added
- Initial release of SchemaPin protocol
- Basic ECDSA P-256 signature verification
- Simple key pinning mechanism
- Python and JavaScript reference implementations
- Core cryptographic operations and schema canonicalization

---

For more details on any release, see the [GitHub releases page](https://github.com/thirdkey/schemapin/releases).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jaschadub",
  "slug": "schemapin",
  "displayName": "SchemaPin",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771137797912,
    "commit": "https://github.com/openclaw/skills/commit/f49432c8627b855fb6da1e1a04d6385749443746"
  },
  "history": []
}
```

