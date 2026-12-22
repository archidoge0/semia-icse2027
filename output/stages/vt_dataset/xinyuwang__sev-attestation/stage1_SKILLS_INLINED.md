---
name: sev-attestation
description: Perform AMD SEV-SNP remote attestation to cryptographically verify VM identity and integrity. Use when proving a VM is running in a genuine AMD SEV-SNP confidential computing environment, verifying VM integrity before trusting it with secrets, checking SEV-SNP availability, generating attestation reports, validating AMD certificate chains (ARK/ASK/VCEK), or debugging attestation failures.
---

# sev-attestation

AMD SEV-SNP remote attestation for cryptographic VM identity verification.

## Description

Perform AMD SEV-SNP (Secure Encrypted Virtualization - Secure Nested Paging) remote attestation to cryptographically verify VM identity and integrity. Use this skill when:

- Proving a VM is running in a genuine AMD SEV-SNP confidential computing environment
- Verifying the integrity of a confidential VM before trusting it with secrets
- Checking if SEV-SNP is available and properly configured
- Generating attestation reports for remote verification
- Validating AMD certificate chains (ARK → ASK → VCEK)
- Debugging attestation failures or certificate issues

**Keywords**: SEV-SNP, attestation, confidential computing, AMD, VCEK, certificate chain, remote attestation, VM identity, TCB, measurement

## Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                    SEV-SNP Attestation Flow                      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  1. Detection    │
                    │  Is SEV-SNP      │
                    │  available?      │
                    └────────┬────────┘
                             │
              ┌──────────────┴──────────────┐
              │                             │
              ▼                             ▼
        ┌─────────┐                   ┌─────────┐
        │   YES   │                   │   NO    │
        └────┬────┘                   └────┬────┘
             │                              │
             ▼                              ▼
    ┌─────────────────┐             ┌─────────────────┐
    │ 2. Generate     │             │ Exit with       │
    │    Report       │             │ helpful error   │
    └────────┬────────┘             └─────────────────┘
             │
             ▼
    ┌─────────────────┐
    │ 3. Display      │
    │    Report Info  │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ 4. Fetch AMD    │
    │    Certificates │
    │ (ARK, ASK, VCEK)│
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ 5. Verify       │
    │    Cert Chain   │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ 6. Verify       │
    │    Report Sig   │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │   PASSED or     │
    │   FAILED        │
    └─────────────────┘
```

## Quick Start

### Check if SEV-SNP is Available

```bash
./scripts/detect-sev-snp.sh
```

### Run Full Attestation

```bash
./scripts/full-attestation.sh [output_dir]
```

This runs the complete 6-step attestation workflow and outputs PASSED or FAILED.

## Individual Steps

Each step can be run independently for debugging or custom workflows:

| Script | Purpose |
|--------|---------|
| `scripts/detect-sev-snp.sh` | Check SEV-SNP availability |
| `scripts/generate-report.sh <output_dir>` | Generate attestation report with nonce |
| `scripts/fetch-certificates.sh <report_file> <output_dir>` | Fetch AMD certificates from KDS |
| `scripts/verify-chain.sh <certs_dir>` | Verify certificate chain |
| `scripts/verify-report.sh <report_file> <certs_dir>` | Verify report signature |

## Prerequisites

- **snpguest**: Rust CLI from [virtee/snpguest](https://github.com/virtee/snpguest)
- **openssl**: For certificate operations
- **curl**: For fetching certificates from AMD KDS
- **Root access**: Required to access `/dev/sev-guest`

Install snpguest:
```bash
cargo install snpguest
```

## Reference Documentation

- [Report Fields](references/report-fields.md) - Attestation report field reference
- [Error Codes](references/error-codes.md) - Common errors and troubleshooting
- [Manual Verification](references/manual-verification.md) - OpenSSL-based verification without snpguest

## Technical Details

- **AMD KDS URL**: `https://kdsintf.amd.com`
- **Certificate Chain**: ARK (self-signed) → ASK → VCEK
- **Report Signature**: ECDSA P-384
- **Device**: `/dev/sev-guest` (requires root or sev group membership)

## [Additional Markdown]

### README.md

# SEV-SNP 远程证明工具

AMD SEV-SNP 远程证明，用于验证虚拟机身份和完整性。

## 快速开始

```bash
# 检测 SEV-SNP 是否可用
./scripts/detect-sev-snp.sh

# 运行完整证明流程
./scripts/full-attestation.sh ./output
```

## 脚本说明

| 脚本 | 功能 |
|------|------|
| `detect-sev-snp.sh` | 检测 SEV-SNP 可用性 |
| `generate-report.sh` | 生成证明报告 |
| `fetch-certificates.sh` | 从 AMD 获取证书 |
| `verify-chain.sh` | 验证证书链 |
| `verify-report.sh` | 验证报告签名 |
| `full-attestation.sh` | 完整证明流程 |

## 依赖

- snpguest (`cargo install snpguest`)
- openssl
- curl
- root 权限

## 参考文档

- `references/report-fields.md` - 报告字段说明
- `references/error-codes.md` - 错误排查
- `references/manual-verification.md` - 手动验证方法

### references/error-codes.md

# SEV-SNP Attestation Error Codes and Troubleshooting

This guide covers common errors encountered during SEV-SNP attestation and their solutions.

## Detection Errors

### /dev/sev-guest not found

**Symptoms:**
```
Error: /dev/sev-guest not found
SEV-SNP is not available on this system.
```

**Causes:**
1. VM is not running with SEV-SNP protection
2. Kernel module not loaded
3. Missing kernel support

**Solutions:**

1. **Check if VM has SEV-SNP enabled:**
   ```bash
   dmesg | grep -i sev
   # Should show: "SEV-SNP: SEV-SNP detected" or similar
   ```

2. **Load the kernel module:**
   ```bash
   sudo modprobe sev-guest
   ```

3. **Verify kernel config:**
   ```bash
   grep CONFIG_SEV_GUEST /boot/config-$(uname -r)
   # Should show: CONFIG_SEV_GUEST=y or CONFIG_SEV_GUEST=m
   ```

4. **Check with hypervisor admin** that SEV-SNP is enabled for your VM.

### Kernel module not loaded

**Symptoms:**
```
Checking kernel modules (sev-guest or ccp)... NOT LOADED
```

**Solutions:**

1. **Load the module:**
   ```bash
   sudo modprobe sev-guest
   # or for older kernels:
   sudo modprobe ccp
   ```

2. **Make it persistent:**
   ```bash
   echo "sev-guest" | sudo tee /etc/modules-load.d/sev-guest.conf
   ```

### SEV-SNP not detected in firmware/CPU

**Symptoms:**
```
Checking SEV-SNP firmware/CPU support... NOT DETECTED
```

**Causes:**
1. Running on non-AMD or older AMD CPU
2. SEV-SNP disabled in BIOS
3. Hypervisor doesn't support SEV-SNP

**Solutions:**

1. **Verify CPU support:**
   ```bash
   # SEV-SNP requires AMD EPYC 7003 (Milan) or newer
   cat /proc/cpuinfo | grep "model name" | head -1
   ```

2. **Contact system administrator** to enable SEV-SNP in BIOS/hypervisor.

## Report Generation Errors

### Permission denied accessing /dev/sev-guest

**Symptoms:**
```
Error: Could not open /dev/sev-guest: Permission denied
```

**Solutions:**

1. **Run as root:**
   ```bash
   sudo ./scripts/generate-report.sh ./output
   ```

2. **Add user to sev group:**
   ```bash
   sudo usermod -a -G sev $USER
   # Log out and back in
   ```

3. **Check device permissions:**
   ```bash
   ls -la /dev/sev-guest
   # Fix if needed:
   sudo chmod 660 /dev/sev-guest
   sudo chown root:sev /dev/sev-guest
   ```

### snpguest not found

**Symptoms:**
```
Error: snpguest not found
```

**Solutions:**

1. **Install snpguest:**
   ```bash
   cargo install snpguest
   ```

2. **Add cargo bin to PATH:**
   ```bash
   export PATH="$HOME/.cargo/bin:$PATH"
   ```

3. **Install Rust if needed:**
   ```bash
   curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
   ```

### IOCTL failure

**Symptoms:**
```
Error: IOCTL SNP_GET_REPORT failed
```

**Causes:**
1. Incorrect kernel/firmware version
2. SEV-SNP not properly initialized

**Solutions:**

1. **Check dmesg for errors:**
   ```bash
   dmesg | grep -i "sev\|snp" | tail -20
   ```

2. **Verify firmware version:**
   ```bash
   # On host (requires access)
   cat /sys/kernel/security/sev/api_major
   cat /sys/kernel/security/sev/api_minor
   ```

## Certificate Fetch Errors

### Failed to fetch certificates from AMD KDS

**Symptoms:**
```
Error: Failed to fetch certificate chain
curl: (7) Failed to connect to kdsintf.amd.com
```

**Causes:**
1. Network connectivity issues
2. Firewall blocking HTTPS
3. AMD KDS service unavailable

**Solutions:**

1. **Test connectivity:**
   ```bash
   curl -I https://kdsintf.amd.com
   ```

2. **Check firewall rules** for outbound HTTPS (port 443).

3. **Use a proxy if required:**
   ```bash
   export https_proxy=http://proxy.example.com:8080
   ```

### VCEK not found for this chip

**Symptoms:**
```
Error: Failed to fetch VCEK certificate
HTTP 404 Not Found
```

**Causes:**
1. CHIP_ID not registered with AMD
2. Invalid TCB version in request
3. Report from development/test hardware

**Solutions:**

1. **Verify CHIP_ID extraction:**
   ```bash
   xxd -p -s 416 -l 64 report.bin | tr -d '\n'
   ```

2. **Contact AMD** if using production hardware without VCEK.

## Chain Verification Errors

### ARK self-signature failed

**Symptoms:**
```
✗ ARK self-signature verification FAILED
```

**Causes:**
1. Corrupted ARK certificate
2. Wrong certificate file

**Solutions:**

1. **Re-fetch certificates:**
   ```bash
   rm -rf ./output/certs
   ./scripts/fetch-certificates.sh ./output/report.bin ./output
   ```

2. **Verify certificate format:**
   ```bash
   openssl x509 -in certs/ark.pem -text -noout
   ```

### VCEK not signed by ASK

**Symptoms:**
```
✗ VCEK signature verification FAILED
```

**Causes:**
1. VCEK from different platform than ASK
2. Mixed Milan/Genoa certificates

**Solutions:**

1. **Ensure consistent platform:**
   - Milan requires Milan certificates
   - Genoa requires Genoa certificates

2. **Re-fetch all certificates** from scratch.

## Report Verification Errors

### Report signature verification failed

**Symptoms:**
```
✗ Report signature verification FAILED
Verified NOK
```

**Causes:**
1. Report tampered or corrupted
2. Wrong VCEK certificate
3. Certificate/report mismatch

**Solutions:**

1. **Generate fresh report and certificates:**
   ```bash
   ./scripts/full-attestation.sh ./new-output
   ```

2. **Verify VCEK matches chip:**
   ```bash
   # Compare CHIP_ID in report with VCEK
   xxd -p -s 416 -l 64 report.bin | tr -d '\n'
   openssl x509 -in certs/vcek.pem -text | grep -A1 hwID
   ```

### TCB mismatch

**Symptoms:**
```
Warning: TCB version mismatch between report and VCEK
```

**Causes:**
1. Firmware updated since VCEK was issued
2. TCB downgraded (security concern)

**Solutions:**

1. **Fetch fresh VCEK** with current TCB values.

2. **If TCB downgraded**, investigate why firmware was rolled back.

## General Troubleshooting

### Enable verbose output

Set environment variable for more details:
```bash
export SEV_DEBUG=1
./scripts/full-attestation.sh ./output
```

### Collect diagnostic information

```bash
# System info
uname -a
cat /proc/cpuinfo | grep -E "vendor|model name|flags" | head -5

# SEV status
dmesg | grep -i sev
cat /sys/kernel/security/sev/* 2>/dev/null
ls -la /dev/sev*

# Kernel modules
lsmod | grep -E "sev|ccp"
```

### Getting help

1. Check [AMD SEV-SNP documentation](https://developer.amd.com/sev/)
2. Review [snpguest issues](https://github.com/virtee/snpguest/issues)
3. Consult your cloud provider's confidential computing documentation

### references/manual-verification.md

# Manual SEV-SNP Verification with OpenSSL

This guide explains how to verify SEV-SNP attestation reports using only OpenSSL, without relying on `snpguest`. This is useful for understanding the verification process or when snpguest is not available.

## Prerequisites

- OpenSSL 1.1.1+ (with ECDSA P-384 support)
- Python 3 (for byte manipulation)
- curl (for fetching certificates)
- xxd (for hex dumps)

## Overview

The verification process involves:
1. Extracting the signature and signed data from the report
2. Converting AMD's signature format to DER format
3. Extracting the public key from VCEK
4. Verifying the signature with OpenSSL

## Step 1: Understand Report Structure

The SEV-SNP attestation report is 1184 bytes (0x4A0):

```
Offset    Size    Field
------    ----    -----
0x000     672     Signed data
0x2A0     144     Signature (R || S)
0x330     336     Reserved
```

The signature is ECDSA P-384, stored as:
- R: 72 bytes, little-endian (padded from 48 bytes)
- S: 72 bytes, little-endian (padded from 48 bytes)

## Step 2: Extract Components

```bash
# Create working directory
WORK_DIR=$(mktemp -d)
REPORT="report.bin"

# Extract signed data (first 672 bytes)
dd if="$REPORT" of="$WORK_DIR/signed_data.bin" bs=1 count=672

# Extract signature (144 bytes at offset 672)
dd if="$REPORT" of="$WORK_DIR/sig_raw.bin" bs=1 skip=672 count=144

# Extract R and S components
dd if="$WORK_DIR/sig_raw.bin" of="$WORK_DIR/r_le.bin" bs=1 count=72
dd if="$WORK_DIR/sig_raw.bin" of="$WORK_DIR/s_le.bin" bs=1 skip=72 count=72
```

## Step 3: Convert Signature to DER Format

AMD stores signatures in little-endian format, but OpenSSL expects big-endian DER format.

```python
#!/usr/bin/env python3
# convert_signature.py

import sys

def le_to_be_48(data):
    """Convert 72-byte LE to 48-byte BE (P-384 integer)"""
    # Reverse for big-endian
    be_data = data[::-1]
    # Strip leading zeros, keep 48 bytes
    first_nonzero = next((i for i, b in enumerate(be_data) if b != 0), len(be_data))
    trimmed = be_data[first_nonzero:]
    # Pad or truncate to 48 bytes
    if len(trimmed) < 48:
        trimmed = b'\x00' * (48 - len(trimmed)) + trimmed
    return trimmed[-48:]

def to_der_int(data):
    """Convert bytes to DER INTEGER"""
    # If high bit set, prepend 0x00
    if data[0] & 0x80:
        data = b'\x00' + data
    return bytes([0x02, len(data)]) + data

# Read R and S
with open(sys.argv[1], 'rb') as f:
    r_le = f.read()
with open(sys.argv[2], 'rb') as f:
    s_le = f.read()

# Convert to big-endian
r_be = le_to_be_48(r_le)
s_be = le_to_be_48(s_le)

# Create DER sequence
r_der = to_der_int(r_be)
s_der = to_der_int(s_be)
seq = r_der + s_der
sig_der = bytes([0x30, len(seq)]) + seq

# Write DER signature
with open(sys.argv[3], 'wb') as f:
    f.write(sig_der)

print(f"DER signature: {len(sig_der)} bytes")
```

Run the conversion:
```bash
python3 convert_signature.py "$WORK_DIR/r_le.bin" "$WORK_DIR/s_le.bin" "$WORK_DIR/signature.der"
```

## Step 4: Extract VCEK Public Key

```bash
# Extract public key from VCEK certificate
openssl x509 -in certs/vcek.pem -pubkey -noout > "$WORK_DIR/vcek_pub.pem"

# Verify it's an EC key
openssl ec -in "$WORK_DIR/vcek_pub.pem" -pubin -text -noout
```

Expected output should show "ASN1 OID: secp384r1" indicating P-384 curve.

## Step 5: Verify Signature

```bash
# Verify the signature
openssl dgst -sha384 \
    -verify "$WORK_DIR/vcek_pub.pem" \
    -signature "$WORK_DIR/signature.der" \
    "$WORK_DIR/signed_data.bin"
```

If successful, you'll see:
```
Verified OK
```

If it fails:
```
Verified NOK
```

## Complete Script

Here's a complete script combining all steps:

```bash
#!/bin/bash
# manual-verify.sh - Manually verify SEV-SNP report with OpenSSL

set -euo pipefail

REPORT="${1:?Usage: $0 <report.bin> <vcek.pem>}"
VCEK="${2:?Usage: $0 <report.bin> <vcek.pem>}"

WORK_DIR=$(mktemp -d)
trap "rm -rf $WORK_DIR" EXIT

echo "Extracting report components..."

# Extract signed data and signature
dd if="$REPORT" of="$WORK_DIR/signed.bin" bs=1 count=672 2>/dev/null
dd if="$REPORT" of="$WORK_DIR/r_le.bin" bs=1 skip=672 count=72 2>/dev/null
dd if="$REPORT" of="$WORK_DIR/s_le.bin" bs=1 skip=744 count=72 2>/dev/null

echo "Converting signature format..."

# Convert signature (Python inline)
python3 - "$WORK_DIR" <<'EOF'
import sys
work = sys.argv[1]

def convert(le_path, size=48):
    with open(le_path, 'rb') as f:
        data = f.read()[::-1]  # reverse for BE
    i = next((i for i, b in enumerate(data) if b), len(data))
    trimmed = data[i:] or b'\x00'
    return trimmed.zfill(size)[-size:].replace(b'\x00', b'', len(trimmed)-size) if len(trimmed) > size else (b'\x00'*(size-len(trimmed)) + trimmed)

def to_der_int(data):
    data = bytes(data)
    if data[0] & 0x80:
        data = b'\x00' + data
    return bytes([0x02, len(data)]) + data

r = bytearray(open(f'{work}/r_le.bin', 'rb').read())[::-1]
s = bytearray(open(f'{work}/s_le.bin', 'rb').read())[::-1]

# Strip leading zeros, keep 48 bytes
for arr in [r, s]:
    while len(arr) > 48 and arr[0] == 0:
        arr.pop(0)
    while len(arr) < 48:
        arr.insert(0, 0)

r_der = to_der_int(bytes(r[-48:]))
s_der = to_der_int(bytes(s[-48:]))
seq = r_der + s_der
sig = bytes([0x30, len(seq)]) + seq

open(f'{work}/sig.der', 'wb').write(sig)
EOF

echo "Extracting VCEK public key..."
openssl x509 -in "$VCEK" -pubkey -noout > "$WORK_DIR/pub.pem"

echo "Verifying signature..."
if openssl dgst -sha384 -verify "$WORK_DIR/pub.pem" \
    -signature "$WORK_DIR/sig.der" "$WORK_DIR/signed.bin"; then
    echo ""
    echo "✓ Report signature is VALID"
    exit 0
else
    echo ""
    echo "✗ Report signature is INVALID"
    exit 1
fi
```

## Verifying Certificate Chain Manually

### Verify ARK is Self-Signed

```bash
openssl verify -CAfile certs/ark.pem certs/ark.pem
# Expected: certs/ark.pem: OK
```

### Verify ASK is Signed by ARK

```bash
openssl verify -CAfile certs/ark.pem certs/ask.pem
# Expected: certs/ask.pem: OK
```

### Verify VCEK is Signed by ASK

```bash
# Create CA bundle
cat certs/ark.pem certs/ask.pem > certs/ca_bundle.pem

openssl verify -CAfile certs/ca_bundle.pem certs/vcek.pem
# Expected: certs/vcek.pem: OK
```

## Extracting Report Fields

To manually extract and display report fields:

```bash
# Version (offset 0, 4 bytes, little-endian)
echo -n "Version: "
xxd -p -s 0 -l 4 report.bin | fold -w2 | tac | tr -d '\n'
echo

# Policy (offset 8, 8 bytes)
echo -n "Policy: 0x"
xxd -p -s 8 -l 8 report.bin | fold -w2 | tac | tr -d '\n'
echo

# REPORT_DATA (offset 0x50, 64 bytes)
echo "Report Data:"
xxd -p -s 80 -l 64 report.bin | fold -w64

# MEASUREMENT (offset 0x90, 48 bytes)
echo "Measurement:"
xxd -p -s 144 -l 48 report.bin | tr -d '\n'
echo

# CHIP_ID (offset 0x1A0, 64 bytes)
echo "Chip ID:"
xxd -p -s 416 -l 64 report.bin | tr -d '\n'
echo
```

## Security Considerations

When performing manual verification:

1. **Always verify the full certificate chain** before trusting the VCEK
2. **Check certificate validity dates** using `openssl x509 -dates`
3. **Verify REPORT_DATA** matches your challenge/nonce
4. **Check POLICY.DEBUG bit** (bit 3) is not set
5. **Validate TCB versions** against your security requirements

## References

- [AMD SEV-SNP ABI Specification](https://www.amd.com/system/files/TechDocs/56860.pdf)
- [OpenSSL ECDSA Documentation](https://www.openssl.org/docs/man1.1.1/man3/ECDSA_sign.html)
- [RFC 5480 - ECC Subject Public Key Information](https://tools.ietf.org/html/rfc5480)

### references/report-fields.md

# SEV-SNP Attestation Report Fields

This document describes the fields in an AMD SEV-SNP attestation report.

## Report Structure Overview

The attestation report is a 1184-byte (0x4A0) binary structure signed by the AMD Platform Security Processor (PSP). The signature covers bytes 0x00-0x29F (672 bytes).

## Key Fields

### VERSION (offset 0x00, 4 bytes)

Report format version. Currently version 2 for SEV-SNP.

```
Value: 0x02000000 (little-endian) = version 2
```

### GUEST_SVN (offset 0x04, 4 bytes)

Guest Security Version Number. Set by the hypervisor, represents the guest's security version.

### POLICY (offset 0x08, 8 bytes)

Guest policy flags controlling VM behavior:

| Bit | Name | Description |
|-----|------|-------------|
| 0 | SMT | Allow SMT (hyperthreading) |
| 1 | Reserved | - |
| 2 | MIGRATE_MA | Allow migration via Migration Agent |
| 3 | DEBUG | Debug mode (attestation should fail if set) |
| 4-15 | Reserved | - |
| 16-19 | ABI_MAJOR | Minimum ABI major version |
| 20-27 | ABI_MINOR | Minimum ABI minor version |

**Security Note**: If bit 3 (DEBUG) is set, the VM is in debug mode and should NOT be trusted with secrets.

### FAMILY_ID (offset 0x10, 16 bytes)

Family ID set by the guest owner. Can be used to group related VMs.

### IMAGE_ID (offset 0x20, 16 bytes)

Image ID set by the guest owner. Identifies the specific VM image.

### VMPL (offset 0x30, 4 bytes)

Virtual Machine Privilege Level (0-3) at which the report was generated.

- VMPL 0: Most privileged (firmware)
- VMPL 1-3: Less privileged (OS, applications)

### SIGNATURE_ALGO (offset 0x34, 4 bytes)

Signature algorithm used. Value 1 = ECDSA P-384 with SHA-384.

### TCB_VERSION (offset 0x38, 8 bytes)

Trusted Computing Base version, containing component versions:

| Offset | Size | Component |
|--------|------|-----------|
| 0x00 | 1 | Boot Loader SPL |
| 0x01 | 1 | TEE SPL |
| 0x02-0x05 | 4 | Reserved |
| 0x06 | 1 | SNP SPL |
| 0x07 | 1 | Microcode SPL |

SPL = Security Patch Level

### PLATFORM_INFO (offset 0x40, 8 bytes)

Platform configuration information:

| Bit | Name | Description |
|-----|------|-------------|
| 0 | SMT_EN | SMT enabled on platform |
| 1 | TSME_EN | Transparent SME enabled |

### AUTHOR_KEY_EN (offset 0x48, 4 bytes)

Whether an author key was used for the MEASUREMENT digest.

### REPORT_DATA (offset 0x50, 64 bytes)

**Critical field**: Guest-provided data included in the report.

Used for:
- Freshness nonce (prevent replay attacks)
- Hash of public key for key binding
- Application-specific data

The verifier should check that REPORT_DATA matches the expected nonce/challenge.

### MEASUREMENT (offset 0x90, 48 bytes)

**Critical field**: SHA-384 hash of the initial guest memory contents.

This is the cryptographic measurement of:
- Guest firmware
- Initial kernel/initrd (if launch-measured)
- Initial memory state

Compare against known-good measurements to verify guest integrity.

### HOST_DATA (offset 0xC0, 32 bytes)

Data provided by the hypervisor. Can be used for hypervisor identification.

### ID_KEY_DIGEST (offset 0xE0, 48 bytes)

SHA-384 digest of the ID public key, if AUTHOR_KEY_EN is set.

### AUTHOR_KEY_DIGEST (offset 0x110, 48 bytes)

SHA-384 digest of the Author public key, if AUTHOR_KEY_EN is set.

### REPORT_ID (offset 0x140, 32 bytes)

Unique report identifier for this report instance.

### REPORT_ID_MA (offset 0x160, 32 bytes)

Report ID of the Migration Agent, if migration is allowed.

### REPORTED_TCB (offset 0x180, 8 bytes)

TCB version reported to the guest (may differ from actual TCB_VERSION).

### CHIP_ID (offset 0x1A0, 64 bytes)

**Critical field**: Unique identifier for the AMD chip.

Used to:
- Fetch the chip-specific VCEK certificate
- Verify the report came from a specific physical processor

### COMMITTED_TCB (offset 0x1E0, 8 bytes)

Committed TCB version that matches the VCEK certificate.

### CURRENT_BUILD (offset 0x1E8, 1 byte)

Current firmware build number.

### CURRENT_MINOR (offset 0x1E9, 1 byte)

Current firmware minor version.

### CURRENT_MAJOR (offset 0x1EA, 1 byte)

Current firmware major version.

### COMMITTED_BUILD (offset 0x1EB, 1 byte)

Committed firmware build number.

### COMMITTED_MINOR (offset 0x1EC, 1 byte)

Committed firmware minor version.

### COMMITTED_MAJOR (offset 0x1ED, 1 byte)

Committed firmware major version.

### LAUNCH_TCB (offset 0x1F0, 8 bytes)

TCB version at VM launch time.

### SIGNATURE (offset 0x2A0, 144 bytes)

ECDSA P-384 signature over bytes 0x00-0x29F.

Format: R (72 bytes, little-endian) || S (72 bytes, little-endian)

The signature is verified using the VCEK public key.

## Verification Checklist

When verifying an attestation report, check:

1. **VERSION**: Is it a supported version?
2. **POLICY.DEBUG**: Is debug mode disabled (bit 3 = 0)?
3. **REPORT_DATA**: Does it match your challenge/nonce?
4. **MEASUREMENT**: Does it match expected known-good value?
5. **SIGNATURE**: Is it valid using the VCEK certificate?
6. **TCB_VERSION**: Is it at acceptable security patch level?

## References

- [AMD SEV-SNP ABI Specification](https://www.amd.com/system/files/TechDocs/56860.pdf)
- [AMD SEV Secure Nested Paging Firmware ABI Specification](https://developer.amd.com/sev/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xinyuwang",
  "slug": "sev-attestation",
  "displayName": "sev-attestation",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770018254373,
    "commit": "https://github.com/clawdbot/skills/commit/8eeee5beabd40bbb2c65c37a32772e85018052a0"
  },
  "history": []
}
```

### scripts/detect-sev-snp.sh

```shell
#!/bin/bash
# detect-sev-snp.sh - Check if AMD SEV-SNP is available on this system
#
# Exit codes:
#   0 - SEV-SNP is available
#   1 - SEV-SNP is NOT available

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "=== AMD SEV-SNP Detection ==="
echo ""

CHECKS_PASSED=0
CHECKS_TOTAL=2

# Check 1: /dev/sev-guest device
echo -n "Checking /dev/sev-guest device... "
if [[ -c /dev/sev-guest ]]; then
    echo -e "${GREEN}FOUND${NC}"
    ((CHECKS_PASSED++))
else
    echo -e "${RED}NOT FOUND${NC}"
    echo "  └─ The /dev/sev-guest device is required for SEV-SNP attestation"
    echo "     This device is created by the sev-guest kernel module"
fi

# Check 2: Kernel module
echo -n "Checking kernel modules (sev-guest or ccp)... "
if lsmod 2>/dev/null | grep -qE '^(sev_guest|ccp)\s'; then
    LOADED_MODULE=$(lsmod | grep -oE '^(sev_guest|ccp)' | head -1)
    echo -e "${GREEN}LOADED${NC} ($LOADED_MODULE)"
    ((CHECKS_PASSED++))
elif [[ -d /sys/module/sev_guest ]] || [[ -d /sys/module/ccp ]]; then
    echo -e "${GREEN}BUILT-IN${NC}"
    ((CHECKS_PASSED++))
else
    echo -e "${RED}NOT LOADED${NC}"
    echo "  └─ Try: modprobe sev-guest"
fi

# Summary
echo ""
echo "=== Summary ==="
if [[ $CHECKS_PASSED -eq $CHECKS_TOTAL ]]; then
    echo -e "${GREEN}SEV-SNP is AVAILABLE${NC} ($CHECKS_PASSED/$CHECKS_TOTAL checks passed)"
    echo ""
    echo "You can now generate an attestation report:"
    echo "  ./scripts/generate-report.sh ./attestation-output"
    exit 0
else
    echo -e "${RED}SEV-SNP is NOT AVAILABLE${NC} ($CHECKS_PASSED/$CHECKS_TOTAL checks passed)"
    echo ""
    echo "Possible reasons:"
    echo "  - This VM is not running with SEV-SNP protection"
    echo "  - SEV-SNP is not enabled in the hypervisor/BIOS"
    echo "  - The kernel does not have SEV-SNP guest support"
    echo "  - The CPU does not support SEV-SNP (requires AMD EPYC 7003+ series)"
    exit 1
fi
```

### scripts/fetch-certificates.sh

```shell
#!/bin/bash
# fetch-certificates.sh - Fetch AMD certificates from KDS
#
# Usage: ./fetch-certificates.sh <report_file> <output_dir>
#
# Fetches:
#   - ARK (AMD Root Key) - Self-signed root certificate
#   - ASK (AMD SEV Key) - Intermediate certificate signed by ARK
#   - VCEK (Versioned Chip Endorsement Key) - Chip-specific cert signed by ASK
#
# The VCEK is chip-specific and requires data from the attestation report.

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

AMD_KDS_URL="https://kdsintf.amd.com"

usage() {
    echo "Usage: $0 <report_file> <output_dir>"
    echo ""
    echo "Arguments:"
    echo "  report_file - Path to the attestation report.bin"
    echo "  output_dir  - Directory to store certificates"
    exit 1
}

if [[ $# -lt 2 ]]; then
    usage
fi

REPORT_FILE="$1"
OUTPUT_DIR="$2"

if [[ ! -f "$REPORT_FILE" ]]; then
    echo -e "${RED}Error: Report file not found: $REPORT_FILE${NC}"
    exit 1
fi

# Check dependencies
for cmd in snpguest curl openssl xxd; do
    if ! command -v $cmd &>/dev/null; then
        echo -e "${RED}Error: $cmd not found${NC}"
        if [[ "$cmd" == "snpguest" ]]; then
            echo "Install with: cargo install snpguest"
        fi
        exit 1
    fi
done

mkdir -p "$OUTPUT_DIR/certs"

echo "=== Fetching AMD Certificates from KDS ==="
echo ""
echo "KDS URL: $AMD_KDS_URL"
echo ""

# Method 1: Try using snpguest fetch (preferred)
echo "Attempting certificate fetch via snpguest..."

if snpguest fetch ca pem milan "$OUTPUT_DIR/certs" 2>/dev/null; then
    echo -e "${GREEN}Fetched ARK and ASK certificates${NC}"
else
    echo -e "${YELLOW}snpguest fetch ca failed, trying manual fetch...${NC}"

    # Manual fetch of ARK and ASK
    echo "Fetching ARK (AMD Root Key)..."
    curl -sf "$AMD_KDS_URL/vcek/v1/Milan/cert_chain" -o "$OUTPUT_DIR/certs/cert_chain.pem" || {
        echo -e "${RED}Failed to fetch certificate chain${NC}"
        exit 1
    }

    # Split the chain into ARK and ASK
    # The chain typically has ASK first, then ARK
    csplit -sf "$OUTPUT_DIR/certs/cert_" -b "%d.pem" "$OUTPUT_DIR/certs/cert_chain.pem" '/-----BEGIN CERTIFICATE-----/' '{*}' 2>/dev/null || true

    # Rename appropriately (cert_1.pem is ASK, cert_2.pem is ARK)
    if [[ -f "$OUTPUT_DIR/certs/cert_1.pem" ]]; then
        mv "$OUTPUT_DIR/certs/cert_1.pem" "$OUTPUT_DIR/certs/ask.pem"
    fi
    if [[ -f "$OUTPUT_DIR/certs/cert_2.pem" ]]; then
        mv "$OUTPUT_DIR/certs/cert_2.pem" "$OUTPUT_DIR/certs/ark.pem"
    fi
    rm -f "$OUTPUT_DIR/certs/cert_0.pem" "$OUTPUT_DIR/certs/cert_"*.pem 2>/dev/null || true

    echo -e "${GREEN}Fetched ARK and ASK certificates${NC}"
fi

# Fetch VCEK using report data
echo ""
echo "Fetching VCEK (Versioned Chip Endorsement Key)..."

# snpguest can fetch VCEK directly using the report
if snpguest fetch vcek pem milan "$OUTPUT_DIR/certs" "$REPORT_FILE" 2>/dev/null; then
    echo -e "${GREEN}Fetched VCEK certificate${NC}"
else
    echo -e "${YELLOW}snpguest fetch vcek failed, trying manual method...${NC}"

    # Extract CHIP_ID and TCB from report for manual VCEK fetch
    # This requires parsing the binary report
    # Report structure: CHIP_ID at offset 0x1A0 (416), TCB_VERSION at offset 0x38 (56)

    CHIP_ID=$(xxd -p -s 416 -l 64 "$REPORT_FILE" | tr -d '\n')

    # TCB version components (each 1 byte at specific offsets in TCB)
    # TCB_VERSION is at offset 0x38 (56) in the report, 8 bytes total
    TCB_BYTES=$(xxd -p -s 56 -l 8 "$REPORT_FILE" | tr -d '\n')

    # Parse TCB components: boot_loader, tee, snp, microcode (all in positions within TCB)
    BOOT_LOADER=$(printf "%d" "0x${TCB_BYTES:0:2}")
    TEE=$(printf "%d" "0x${TCB_BYTES:2:2}")
    SNP=$(printf "%d" "0x${TCB_BYTES:12:2}")
    MICROCODE=$(printf "%d" "0x${TCB_BYTES:14:2}")

    VCEK_URL="$AMD_KDS_URL/vcek/v1/Milan/${CHIP_ID}?blSPL=${BOOT_LOADER}&teeSPL=${TEE}&snpSPL=${SNP}&ucodeSPL=${MICROCODE}"

    echo "Fetching VCEK from: ${VCEK_URL:0:80}..."

    curl -sf "$VCEK_URL" -o "$OUTPUT_DIR/certs/vcek.der" || {
        echo -e "${RED}Failed to fetch VCEK certificate${NC}"
        echo "URL: $VCEK_URL"
        exit 1
    }

    # Convert DER to PEM
    openssl x509 -inform der -in "$OUTPUT_DIR/certs/vcek.der" -out "$OUTPUT_DIR/certs/vcek.pem" 2>/dev/null || {
        echo -e "${RED}Failed to convert VCEK to PEM${NC}"
        exit 1
    }

    echo -e "${GREEN}Fetched VCEK certificate${NC}"
fi

# Verify we have all certificates
echo ""
echo "=== Certificate Files ==="

CERTS_OK=true
for cert in ark.pem ask.pem vcek.pem; do
    CERT_PATH="$OUTPUT_DIR/certs/$cert"
    if [[ -f "$CERT_PATH" ]]; then
        SUBJECT=$(openssl x509 -in "$CERT_PATH" -noout -subject 2>/dev/null | sed 's/subject=//')
        echo -e "  ${GREEN}✓${NC} $cert: $SUBJECT"
    else
        echo -e "  ${RED}✗${NC} $cert: NOT FOUND"
        CERTS_OK=false
    fi
done

if $CERTS_OK; then
    echo ""
    echo -e "${GREEN}All certificates fetched successfully${NC}"
    echo ""
    echo "Next step: Verify certificate chain"
    echo "  ./scripts/verify-chain.sh $OUTPUT_DIR/certs"
else
    echo ""
    echo -e "${RED}Some certificates are missing${NC}"
    exit 1
fi
```

### scripts/full-attestation.sh

```shell
#!/bin/bash
# full-attestation.sh - Complete SEV-SNP attestation workflow
#
# Usage: ./full-attestation.sh [output_dir]
#
# Runs the complete 6-step attestation workflow:
#   1. Detection - Check SEV-SNP availability
#   2. Report generation - Request attestation from AMD PSP
#   3. Display report info
#   4. Fetch certificates - Get ARK, ASK, VCEK from AMD KDS
#   5. Verify chain - Validate certificate chain
#   6. Verify report - Validate report signature
#
# Exit codes:
#   0 - Attestation PASSED
#   1 - Attestation FAILED

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Get script directory for relative paths
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Default output directory
OUTPUT_DIR="${1:-./attestation-$(date +%Y%m%d-%H%M%S)}"

echo "╔══════════════════════════════════════════════════════════════════╗"
echo "║           AMD SEV-SNP Remote Attestation Workflow                 ║"
echo "╚══════════════════════════════════════════════════════════════════╝"
echo ""
echo "Output directory: $OUTPUT_DIR"
echo ""

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Track overall status
ATTESTATION_PASSED=true

# Step 1: Detection
echo "┌────────────────────────────────────────────────────────────────┐"
echo "│ Step 1/6: SEV-SNP Detection                                    │"
echo "└────────────────────────────────────────────────────────────────┘"
echo ""

if "$SCRIPT_DIR/detect-sev-snp.sh"; then
    echo ""
    echo -e "${GREEN}✓ Step 1 PASSED: SEV-SNP is available${NC}"
else
    echo ""
    echo -e "${RED}✗ Step 1 FAILED: SEV-SNP is not available${NC}"
    echo ""
    echo "╔══════════════════════════════════════════════════════════════════╗"
    echo -e "║                    ${RED}ATTESTATION FAILED${NC}                            ║"
    echo "╚══════════════════════════════════════════════════════════════════╝"
    echo ""
    echo "SEV-SNP is not available on this system. Attestation cannot proceed."
    exit 1
fi

echo ""
echo ""

# Step 2: Generate Report
echo "┌────────────────────────────────────────────────────────────────┐"
echo "│ Step 2/6: Generate Attestation Report                          │"
echo "└────────────────────────────────────────────────────────────────┘"
echo ""

if "$SCRIPT_DIR/generate-report.sh" "$OUTPUT_DIR"; then
    echo ""
    echo -e "${GREEN}✓ Step 2 PASSED: Attestation report generated${NC}"
else
    echo ""
    echo -e "${RED}✗ Step 2 FAILED: Could not generate attestation report${NC}"
    ATTESTATION_PASSED=false
fi

echo ""
echo ""

# Step 3: Display Report Info (informational, doesn't affect pass/fail)
echo "┌────────────────────────────────────────────────────────────────┐"
echo "│ Step 3/6: Display Report Information                           │"
echo "└────────────────────────────────────────────────────────────────┘"
echo ""

if [[ -f "$OUTPUT_DIR/report.bin" ]]; then
    if command -v snpguest &>/dev/null; then
        snpguest display report "$OUTPUT_DIR/report.bin" 2>/dev/null || echo "Could not display report details"
    else
        echo "Report generated at: $OUTPUT_DIR/report.bin"
        echo "Install snpguest for detailed report display"
    fi
    echo ""
    echo -e "${GREEN}✓ Step 3 PASSED: Report information displayed${NC}"
else
    echo -e "${YELLOW}⚠ Step 3 SKIPPED: No report file found${NC}"
fi

echo ""
echo ""

# Step 4: Fetch Certificates
echo "┌────────────────────────────────────────────────────────────────┐"
echo "│ Step 4/6: Fetch AMD Certificates                               │"
echo "└────────────────────────────────────────────────────────────────┘"
echo ""

if [[ -f "$OUTPUT_DIR/report.bin" ]]; then
    if "$SCRIPT_DIR/fetch-certificates.sh" "$OUTPUT_DIR/report.bin" "$OUTPUT_DIR"; then
        echo ""
        echo -e "${GREEN}✓ Step 4 PASSED: Certificates fetched from AMD KDS${NC}"
    else
        echo ""
        echo -e "${RED}✗ Step 4 FAILED: Could not fetch certificates${NC}"
        ATTESTATION_PASSED=false
    fi
else
    echo -e "${YELLOW}⚠ Step 4 SKIPPED: No report file available${NC}"
    ATTESTATION_PASSED=false
fi

echo ""
echo ""

# Step 5: Verify Certificate Chain
echo "┌────────────────────────────────────────────────────────────────┐"
echo "│ Step 5/6: Verify Certificate Chain                             │"
echo "└────────────────────────────────────────────────────────────────┘"
echo ""

if [[ -d "$OUTPUT_DIR/certs" ]]; then
    if "$SCRIPT_DIR/verify-chain.sh" "$OUTPUT_DIR/certs"; then
        echo ""
        echo -e "${GREEN}✓ Step 5 PASSED: Certificate chain is valid${NC}"
    else
        echo ""
        echo -e "${RED}✗ Step 5 FAILED: Certificate chain verification failed${NC}"
        ATTESTATION_PASSED=false
    fi
else
    echo -e "${YELLOW}⚠ Step 5 SKIPPED: No certificates directory${NC}"
    ATTESTATION_PASSED=false
fi

echo ""
echo ""

# Step 6: Verify Report Signature
echo "┌────────────────────────────────────────────────────────────────┐"
echo "│ Step 6/6: Verify Report Signature                              │"
echo "└────────────────────────────────────────────────────────────────┘"
echo ""

if [[ -f "$OUTPUT_DIR/report.bin" ]] && [[ -d "$OUTPUT_DIR/certs" ]]; then
    if "$SCRIPT_DIR/verify-report.sh" "$OUTPUT_DIR/report.bin" "$OUTPUT_DIR/certs"; then
        echo ""
        echo -e "${GREEN}✓ Step 6 PASSED: Report signature is valid${NC}"
    else
        echo ""
        echo -e "${RED}✗ Step 6 FAILED: Report signature verification failed${NC}"
        ATTESTATION_PASSED=false
    fi
else
    echo -e "${YELLOW}⚠ Step 6 SKIPPED: Missing report or certificates${NC}"
    ATTESTATION_PASSED=false
fi

echo ""
echo ""

# Final Summary
echo "╔══════════════════════════════════════════════════════════════════╗"
if $ATTESTATION_PASSED; then
    echo -e "║                    ${GREEN}ATTESTATION PASSED${NC}                            ║"
    echo "╚══════════════════════════════════════════════════════════════════╝"
    echo ""
    echo "The VM's identity has been cryptographically verified:"
    echo "  - Running on genuine AMD SEV-SNP hardware"
    echo "  - Certificate chain traces back to AMD root"
    echo "  - Attestation report signature is valid"
    echo ""
    echo "Output files saved to: $OUTPUT_DIR"
    echo "  - report.bin    : Attestation report"
    echo "  - nonce.hex     : Freshness nonce used"
    echo "  - certs/        : AMD certificate chain"
    exit 0
else
    echo -e "║                    ${RED}ATTESTATION FAILED${NC}                            ║"
    echo "╚══════════════════════════════════════════════════════════════════╝"
    echo ""
    echo "One or more verification steps failed. Review the output above"
    echo "for details on which step failed and why."
    echo ""
    echo "See references/error-codes.md for troubleshooting guidance."
    exit 1
fi
```

### scripts/generate-report.sh

```shell
#!/bin/bash
# generate-report.sh - Generate an AMD SEV-SNP attestation report
#
# Usage: ./generate-report.sh <output_dir> [report_data_hex]
#
# Arguments:
#   output_dir      - Directory to store report.bin and related files
#   report_data_hex - Optional 64-byte hex string for REPORT_DATA field
#                     If not provided, a random nonce is generated
#
# Outputs:
#   <output_dir>/report.bin   - Raw attestation report
#   <output_dir>/nonce.hex    - The nonce/report_data used

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

usage() {
    echo "Usage: $0 <output_dir> [report_data_hex]"
    echo ""
    echo "Arguments:"
    echo "  output_dir      - Directory to store report.bin and related files"
    echo "  report_data_hex - Optional 64-byte hex string for REPORT_DATA field"
    echo "                    If not provided, a random nonce is generated"
    exit 1
}

if [[ $# -lt 1 ]]; then
    usage
fi

OUTPUT_DIR="$1"
REPORT_DATA_HEX="${2:-}"

# Check dependencies
for cmd in snpguest openssl xxd; do
    if ! command -v $cmd &>/dev/null; then
        echo -e "${RED}Error: $cmd not found${NC}"
        if [[ "$cmd" == "snpguest" ]]; then
            echo "Install with: cargo install snpguest"
        fi
        exit 1
    fi
done

# Check for /dev/sev-guest
if [[ ! -c /dev/sev-guest ]]; then
    echo -e "${RED}Error: /dev/sev-guest not found${NC}"
    echo "SEV-SNP is not available on this system."
    echo "Run ./scripts/detect-sev-snp.sh for more details."
    exit 1
fi

# Create output directory
mkdir -p "$OUTPUT_DIR"

echo "=== Generating SEV-SNP Attestation Report ==="
echo ""

# Generate or use provided report data (nonce)
if [[ -z "$REPORT_DATA_HEX" ]]; then
    echo "Generating random nonce (64 bytes)..."
    REPORT_DATA_HEX=$(openssl rand -hex 64)
else
    # Validate hex string length (64 bytes = 128 hex chars)
    if [[ ${#REPORT_DATA_HEX} -ne 128 ]]; then
        echo -e "${RED}Error: report_data_hex must be exactly 128 hex characters (64 bytes)${NC}"
        exit 1
    fi
fi

echo "Nonce: ${REPORT_DATA_HEX:0:32}..."
echo "$REPORT_DATA_HEX" > "$OUTPUT_DIR/nonce.hex"

# Generate attestation report
echo ""
echo "Requesting attestation report from AMD PSP..."

# snpguest report requires the data as a file
echo -n "$REPORT_DATA_HEX" | xxd -r -p > "$OUTPUT_DIR/request_data.bin"

if snpguest report "$OUTPUT_DIR/report.bin" "$OUTPUT_DIR/request_data.bin" 2>&1; then
    echo -e "${GREEN}Report generated successfully${NC}"
else
    echo -e "${RED}Failed to generate attestation report${NC}"
    echo "Check permissions: /dev/sev-guest requires root or sev group"
    exit 1
fi

# Display report information
echo ""
echo "=== Report Summary ==="
if snpguest display report "$OUTPUT_DIR/report.bin" 2>/dev/null; then
    :
else
    echo -e "${YELLOW}Warning: Could not display report details${NC}"
    echo "The report was generated but snpguest display failed."
fi

echo ""
echo "=== Output Files ==="
echo "  Report:     $OUTPUT_DIR/report.bin"
echo "  Nonce:      $OUTPUT_DIR/nonce.hex"
echo ""
echo "Next step: Fetch AMD certificates"
echo "  ./scripts/fetch-certificates.sh $OUTPUT_DIR/report.bin $OUTPUT_DIR"
```

### scripts/verify-chain.sh

```shell
#!/bin/bash
# verify-chain.sh - Verify AMD certificate chain
#
# Usage: ./verify-chain.sh <certs_dir>
#
# Verifies:
#   1. ARK is self-signed (AMD Root Key)
#   2. ASK is signed by ARK (AMD SEV Key)
#   3. VCEK is signed by ASK (Versioned Chip Endorsement Key)

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

usage() {
    echo "Usage: $0 <certs_dir>"
    echo ""
    echo "Arguments:"
    echo "  certs_dir - Directory containing ark.pem, ask.pem, and vcek.pem"
    exit 1
}

if [[ $# -lt 1 ]]; then
    usage
fi

CERTS_DIR="$1"

# Verify required files exist
for cert in ark.pem ask.pem vcek.pem; do
    if [[ ! -f "$CERTS_DIR/$cert" ]]; then
        echo -e "${RED}Error: Missing certificate: $CERTS_DIR/$cert${NC}"
        exit 1
    fi
done

echo "=== AMD Certificate Chain Verification ==="
echo ""
echo "Certificate directory: $CERTS_DIR"
echo ""

CHAIN_VALID=true

# Step 1: Verify ARK is self-signed
echo "Step 1: Verifying ARK is self-signed..."
if openssl verify -CAfile "$CERTS_DIR/ark.pem" "$CERTS_DIR/ark.pem" 2>/dev/null | grep -q "OK"; then
    echo -e "  ${GREEN}✓${NC} ARK is self-signed (AMD Root Key)"

    # Show ARK details
    ARK_SUBJECT=$(openssl x509 -in "$CERTS_DIR/ark.pem" -noout -subject 2>/dev/null | sed 's/subject=//')
    ARK_ISSUER=$(openssl x509 -in "$CERTS_DIR/ark.pem" -noout -issuer 2>/dev/null | sed 's/issuer=//')
    echo "     Subject: $ARK_SUBJECT"
    echo "     Issuer:  $ARK_ISSUER"
else
    echo -e "  ${RED}✗${NC} ARK self-signature verification FAILED"
    CHAIN_VALID=false
fi

echo ""

# Step 2: Verify ASK is signed by ARK
echo "Step 2: Verifying ASK is signed by ARK..."
if openssl verify -CAfile "$CERTS_DIR/ark.pem" "$CERTS_DIR/ask.pem" 2>/dev/null | grep -q "OK"; then
    echo -e "  ${GREEN}✓${NC} ASK is signed by ARK (AMD SEV Key)"

    # Show ASK details
    ASK_SUBJECT=$(openssl x509 -in "$CERTS_DIR/ask.pem" -noout -subject 2>/dev/null | sed 's/subject=//')
    echo "     Subject: $ASK_SUBJECT"
else
    echo -e "  ${RED}✗${NC} ASK signature verification FAILED"
    echo "     ASK should be signed by ARK"
    CHAIN_VALID=false
fi

echo ""

# Step 3: Verify VCEK is signed by ASK
echo "Step 3: Verifying VCEK is signed by ASK..."

# Create certificate bundle (ARK + ASK) for VCEK verification
cat "$CERTS_DIR/ark.pem" "$CERTS_DIR/ask.pem" > "$CERTS_DIR/ca_bundle.pem"

if openssl verify -CAfile "$CERTS_DIR/ca_bundle.pem" "$CERTS_DIR/vcek.pem" 2>/dev/null | grep -q "OK"; then
    echo -e "  ${GREEN}✓${NC} VCEK is signed by ASK (Versioned Chip Endorsement Key)"

    # Show VCEK details
    VCEK_SUBJECT=$(openssl x509 -in "$CERTS_DIR/vcek.pem" -noout -subject 2>/dev/null | sed 's/subject=//')
    echo "     Subject: $VCEK_SUBJECT"

    # Extract and display TCB info from VCEK extensions if available
    echo ""
    echo "  VCEK Certificate Extensions:"
    # The VCEK has custom extensions with TCB info
    openssl x509 -in "$CERTS_DIR/vcek.pem" -noout -text 2>/dev/null | grep -A1 "hwID\|CHIP_ID\|1.3.6.1.4.1.3704" | head -10 || true
else
    echo -e "  ${RED}✗${NC} VCEK signature verification FAILED"
    echo "     VCEK should be signed by ASK"
    CHAIN_VALID=false
fi

# Cleanup
rm -f "$CERTS_DIR/ca_bundle.pem"

echo ""
echo "=== Chain Verification Summary ==="

if $CHAIN_VALID; then
    echo -e "${GREEN}Certificate chain is VALID${NC}"
    echo ""
    echo "Chain: ARK (AMD Root) → ASK (AMD SEV) → VCEK (Chip-specific)"
    echo ""
    echo "Next step: Verify attestation report signature"
    echo "  ./scripts/verify-report.sh <report.bin> $CERTS_DIR"
    exit 0
else
    echo -e "${RED}Certificate chain verification FAILED${NC}"
    echo ""
    echo "Possible causes:"
    echo "  - Certificates are corrupted or tampered"
    echo "  - Certificates are from different chip/platform"
    echo "  - Certificate files are in wrong format"
    exit 1
fi
```

### scripts/verify-report.sh

```shell
#!/bin/bash
# verify-report.sh - Verify SEV-SNP attestation report signature
#
# Usage: ./verify-report.sh <report_file> <certs_dir>
#
# Verifies:
#   1. Report signature using VCEK public key (ECDSA P-384)
#   2. Report structure integrity

set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

usage() {
    echo "Usage: $0 <report_file> <certs_dir>"
    echo ""
    echo "Arguments:"
    echo "  report_file - Path to attestation report.bin"
    echo "  certs_dir   - Directory containing vcek.pem"
    exit 1
}

if [[ $# -lt 2 ]]; then
    usage
fi

REPORT_FILE="$1"
CERTS_DIR="$2"

if [[ ! -f "$REPORT_FILE" ]]; then
    echo -e "${RED}Error: Report file not found: $REPORT_FILE${NC}"
    exit 1
fi

if [[ ! -f "$CERTS_DIR/vcek.pem" ]]; then
    echo -e "${RED}Error: VCEK certificate not found: $CERTS_DIR/vcek.pem${NC}"
    exit 1
fi

echo "=== SEV-SNP Report Signature Verification ==="
echo ""
echo "Report file: $REPORT_FILE"
echo "VCEK cert:   $CERTS_DIR/vcek.pem"
echo ""

# Check for snpguest (preferred method)
if command -v snpguest &>/dev/null; then
    echo "Verifying report using snpguest..."
    echo ""

    if snpguest verify attestation "$CERTS_DIR" "$REPORT_FILE" 2>&1; then
        echo ""
        echo -e "${GREEN}Report signature verification PASSED${NC}"

        # Display report details
        echo ""
        echo "=== Attestation Report Details ==="
        snpguest display report "$REPORT_FILE" 2>/dev/null || true

        exit 0
    else
        echo ""
        echo -e "${RED}Report signature verification FAILED${NC}"
        exit 1
    fi
fi

# Fallback: Manual verification using OpenSSL
echo "snpguest not found, attempting manual verification with OpenSSL..."
echo ""

# Check dependencies for manual verification
for cmd in openssl python3 xxd; do
    if ! command -v $cmd &>/dev/null; then
        echo -e "${RED}Error: $cmd not found (required for manual verification)${NC}"
        exit 1
    fi
done

# SEV-SNP report structure:
# - Total size: 0x4A0 (1184) bytes
# - Signature at offset 0x2A0 (672), 144 bytes (R: 72 bytes, S: 72 bytes, but padded)
# - Signed data: bytes 0x00 to 0x29F (672 bytes)

REPORT_SIZE=$(stat -c %s "$REPORT_FILE")
EXPECTED_SIZE=1184

if [[ $REPORT_SIZE -lt $EXPECTED_SIZE ]]; then
    echo -e "${RED}Error: Report file too small (${REPORT_SIZE} bytes, expected ${EXPECTED_SIZE})${NC}"
    exit 1
fi

WORK_DIR=$(mktemp -d)
trap 'rm -rf "$WORK_DIR"' EXIT

# Extract signed data (first 672 bytes)
dd if="$REPORT_FILE" of="$WORK_DIR/signed_data.bin" bs=1 count=672 2>/dev/null

# Extract signature (144 bytes at offset 672)
# The signature is in AMD's format: R (72 bytes, little-endian) || S (72 bytes, little-endian)
dd if="$REPORT_FILE" of="$WORK_DIR/sig_raw.bin" bs=1 skip=672 count=144 2>/dev/null

# Convert AMD signature format to DER format for OpenSSL
# AMD uses little-endian 576-bit integers padded to 72 bytes
# OpenSSL expects DER-encoded ECDSA signature

# Extract R and S (each 48 bytes significant for P-384, but stored as 72 bytes LE)
# We need to reverse byte order and take last 48 bytes
dd if="$WORK_DIR/sig_raw.bin" of="$WORK_DIR/r_le.bin" bs=1 count=72 2>/dev/null
dd if="$WORK_DIR/sig_raw.bin" of="$WORK_DIR/s_le.bin" bs=1 skip=72 count=72 2>/dev/null

# Reverse byte order (LE to BE) and extract 48 bytes for P-384
python3 - "$WORK_DIR" <<'PYEOF'
import sys
work_dir = sys.argv[1]

def read_le_to_be(filepath, out_path):
    with open(filepath, 'rb') as f:
        data = f.read()
    # Reverse for big-endian, strip leading zeros but keep at least 48 bytes
    be_data = data[::-1]
    # For P-384, we need exactly 48 bytes
    # Find first non-zero byte
    first_nonzero = 0
    for i, b in enumerate(be_data):
        if b != 0:
            first_nonzero = i
            break
    # Take from first non-zero, pad to 48 if needed
    trimmed = be_data[first_nonzero:]
    if len(trimmed) < 48:
        trimmed = b'\x00' * (48 - len(trimmed)) + trimmed
    elif len(trimmed) > 48:
        trimmed = trimmed[-48:]
    with open(out_path, 'wb') as f:
        f.write(trimmed)

read_le_to_be(f'{work_dir}/r_le.bin', f'{work_dir}/r_be.bin')
read_le_to_be(f'{work_dir}/s_le.bin', f'{work_dir}/s_be.bin')

# Create DER-encoded signature
# SEQUENCE { INTEGER r, INTEGER s }
def to_der_int(data):
    # If high bit set, prepend 0x00
    if data[0] & 0x80:
        data = b'\x00' + data
    return bytes([0x02, len(data)]) + data

with open(f'{work_dir}/r_be.bin', 'rb') as f:
    r = f.read()
with open(f'{work_dir}/s_be.bin', 'rb') as f:
    s = f.read()

r_der = to_der_int(r)
s_der = to_der_int(s)
seq_content = r_der + s_der
sig_der = bytes([0x30, len(seq_content)]) + seq_content

with open(f'{work_dir}/signature.der', 'wb') as f:
    f.write(sig_der)

print(f"DER signature created: {len(sig_der)} bytes")
PYEOF

# Extract public key from VCEK
openssl x509 -in "$CERTS_DIR/vcek.pem" -pubkey -noout > "$WORK_DIR/vcek_pub.pem"

# Verify signature
echo "Verifying ECDSA P-384 signature..."
if openssl dgst -sha384 -verify "$WORK_DIR/vcek_pub.pem" -signature "$WORK_DIR/signature.der" "$WORK_DIR/signed_data.bin" 2>/dev/null; then
    echo ""
    echo -e "${GREEN}Report signature verification PASSED${NC}"

    # Display basic report info
    echo ""
    echo "=== Report Summary ==="
    echo "Report version: $(xxd -p -s 0 -l 4 "$REPORT_FILE" | fold -w2 | tac | tr -d '\n')"

    # MEASUREMENT at offset 0x90, 48 bytes
    echo "Measurement:    $(xxd -p -s 144 -l 48 "$REPORT_FILE" | tr -d '\n')"

    # REPORT_DATA at offset 0x50, 64 bytes
    echo "Report data:    $(xxd -p -s 80 -l 32 "$REPORT_FILE" | tr -d '\n')..."

    exit 0
else
    echo ""
    echo -e "${RED}Report signature verification FAILED${NC}"
    echo ""
    echo "Possible causes:"
    echo "  - Report was tampered with"
    echo "  - VCEK certificate doesn't match the chip that generated the report"
    echo "  - Report format is incompatible"
    exit 1
fi
```

