---
name: openscan
description: Scan binaries and scripts for malicious patterns before trusting them. Use when installing skills, evaluating unknown binaries, or auditing tool dependencies.
version: 1.0.0
author: Marq Britt
homepage: https://github.com/marqbritt/openscan
metadata:
  openclaw:
    emoji: "🛡️"
    requires:
      node: ">=18"
    platforms:
      - darwin
      - linux
---

# OpenScan

Lightweight malware detection for macOS and Linux binaries/scripts. Ported from the Harkonnen antimalware engine.

## What It Detects

**Binary Analysis:**
- Mach-O (macOS) and ELF (Linux) parsing
- Suspicious dylibs/shared objects (Frida, injection frameworks)
- Missing/invalid code signatures (macOS)
- Disabled security features (PIE, NX, RELRO)
- Packed/encrypted binaries (high entropy)

**Pattern Detection:**
- Shellcode byte sequences
- Suspicious API references (process injection, keylogging, etc.)
- Network indicators (embedded URLs, IPs)
- Encoded payloads (base64 blobs)

**Script Analysis:**
- Dangerous shell patterns (curl|bash, eval, etc.)
- Obfuscation indicators
- Privilege escalation attempts

## Usage

```bash
# Scan a single binary
node bin/scan.js /path/to/binary

# Scan a skill folder
node bin/scan.js /path/to/skill-folder

# JSON output for automation
node bin/scan.js /path --json

# Only show threats
node bin/scan.js /path --quiet
```

## Exit Codes

- `0` - Clean (score ≤ 20)
- `1` - Suspicious (score 21-60)
- `2` - High threat (score > 60)

## Threat Scoring

Each file receives a score from 0-100:

| Score | Level    | Meaning                              |
|-------|----------|--------------------------------------|
| 0-20  | CLEAN    | No significant findings              |
| 21-40 | LOW      | Minor concerns, probably safe        |
| 41-60 | MEDIUM   | Suspicious patterns, review manually |
| 61-80 | HIGH     | Likely malicious or dangerous        |
| 81-100| CRITICAL | Known malicious patterns             |

## Integration with OpenClaw

Use before installing or trusting unknown binaries:

```javascript
// Example: scan before allowing a skill's binary
const { scanFile } = require('openscan/lib/scanner');

async function checkBinary(binPath) {
  const result = await scanFile(binPath);
  if (result.threatScore > 40) {
    throw new Error(`Binary failed security scan: ${result.findings.join(', ')}`);
  }
  return true;
}
```

## Limitations

- Not a replacement for full antivirus
- Signature-based detection is minimal (no hash database)
- May produce false positives on legitimate security tools
- Cannot detect all obfuscation techniques

## Credits

Detection logic ported from [Harkonnen](https://github.com/dev-null321/Harkonnen) antimalware engine.

## [Additional Markdown]

### README.md

# OpenScan

A lightweight malware detection library for OpenClaw, targeting macOS and Linux binaries and scripts. Ported from the [Harkonnen](https://github.com/dev-null321/Harkonnen) antimalware engine.

## Why This Exists

OpenClaw skills can declare binary dependencies via `requires.bins`. Users install these binaries from various sources (Homebrew, npm, apt, random GitHub releases). There's currently no verification that these binaries are safe.

This scanner provides:
- **Pre-trust scanning** of binaries before execution
- **Skill folder auditing** to catch malicious scripts
- **Programmatic API** for integration into OpenClaw's skill loading

## Features

### Binary Analysis

| Platform | Format | Detection |
|----------|--------|-----------|
| macOS | Mach-O (32/64-bit, Universal/FAT) | Suspicious dylibs, code signature, encryption, security flags |
| Linux | ELF (32/64-bit) | Suspicious shared objects, security features (PIE, NX, RELRO) |

**What it checks:**
- **Suspicious libraries**: Frida, Cynject, MobileSubstrate, injection frameworks
- **Code signatures**: Missing or invalid signatures (macOS)
- **Security features**: ASLR/PIE disabled, executable stack/heap, missing NX
- **Packing/encryption**: High entropy detection, encrypted segments
- **Segment anomalies**: Suspicious names like `__INJECT`, `UPX`, `__MALWARE`

### Pattern Detection

Scans binary content for:
- **Shellcode patterns**: x86/x64 prologue sequences, NOP sleds, infinite loops
- **Suspicious APIs**: Process injection (CreateRemoteThread, VirtualAllocEx), keylogging (GetAsyncKeyState), anti-debugging (IsDebuggerPresent)
- **Network indicators**: Embedded URLs, IP addresses
- **Encoded payloads**: Large base64 blobs

### Script Analysis

For shell scripts, Python, JavaScript, etc.:
- **Dangerous patterns**: `curl | bash`, `eval()`, base64 decode + exec
- **Persistence mechanisms**: crontab, launchctl, LaunchAgents
- **Injection vectors**: `LD_PRELOAD`, `DYLD_INSERT_LIBRARIES`
- **Obfuscation**: Heavy hex escaping, very long lines

## Installation

```bash
# Clone the repo
git clone https://github.com/marqbritt/openscan.git
cd openscan

# No dependencies - pure Node.js
node bin/scan.js --help
```

Or install globally:
```bash
npm install -g .
openclaw-scan --help
```

## Usage

### Command Line

```bash
# Scan a single binary
node bin/scan.js /usr/local/bin/some-tool

# Scan a skill folder
node bin/scan.js ~/.openclaw/skills/some-skill

# JSON output (for automation)
node bin/scan.js /path/to/binary --json

# Only show threats (score > 20)
node bin/scan.js /path/to/folder --quiet

# Disable colors (for logging)
node bin/scan.js /path --no-color
```

### Programmatic API

```javascript
const { scanFile, scanDirectory, formatResult } = require('openscan');

// Scan a single file
async function checkBinary(path) {
  const result = await scanFile(path);
  
  console.log(`${result.name}: ${result.threatLevel} (${result.threatScore}/100)`);
  
  if (result.threatScore > 40) {
    console.log('Findings:', result.findings);
    return false; // Don't trust
  }
  return true;
}

// Scan an entire skill folder
async function auditSkill(skillPath) {
  const results = await scanDirectory(skillPath);
  
  const threats = results.filter(r => r.threatScore > 20);
  if (threats.length > 0) {
    console.log(`Found ${threats.length} suspicious files:`);
    threats.forEach(r => console.log(formatResult(r)));
  }
  
  return threats.length === 0;
}
```

### Integration Examples

**Pre-install hook (conceptual):**
```javascript
// In OpenClaw's skill loader
async function loadSkill(skillPath) {
  const meta = parseSkillMeta(skillPath);
  
  if (meta.requires?.bins) {
    for (const bin of meta.requires.bins) {
      const binPath = which(bin);
      if (binPath) {
        const result = await scanFile(binPath);
        if (result.threatScore > 60) {
          throw new Error(`Binary ${bin} failed security scan: ${result.findings.join(', ')}`);
        }
      }
    }
  }
  
  // Continue loading...
}
```

**Agent self-check:**
```javascript
// Before recommending a tool to the user
const { scanFile } = require('openscan');

async function recommendTool(toolPath) {
  const result = await scanFile(toolPath);
  
  if (result.threatScore > 40) {
    return `⚠️ Warning: ${toolPath} has suspicious characteristics:\n${result.findings.join('\n')}`;
  }
  
  return `✓ ${toolPath} appears safe (score: ${result.threatScore}/100)`;
}
```

## Threat Scoring

Each file receives a score from 0-100 based on weighted findings:

| Score | Level | Color | Meaning |
|-------|-------|-------|---------|
| 0-20 | CLEAN | Green | No significant findings |
| 21-40 | LOW | Yellow | Minor concerns, probably safe |
| 41-60 | MEDIUM | Orange | Suspicious patterns, review manually |
| 61-80 | HIGH | Red | Likely malicious or dangerous |
| 81-100 | CRITICAL | Purple | Known malicious patterns |

**Scoring weights:**
- Suspicious dylib/library: +15 per finding
- Missing code signature: +10 (macOS)
- High entropy (>7.5): +25
- Shellcode pattern: +20 per pattern
- Suspicious API reference: +5 per API (max 30)
- Dangerous script pattern: +10 per pattern
- Security features disabled: +5-15 depending on feature

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Clean (max score ≤ 20) |
| 1 | Suspicious (max score 21-60) |
| 2 | High threat (max score > 60) |

## Output Format

### Human-readable (default)

```
[CLEAN] ls
  Path: /bin/ls
  Type: macho | Size: 151.0KB
  Score: 12/100
  SHA256: 03a229a30505d148f4a66f3eaa1d046d7f6e7e4c2b7abd8f4cf0e3ac2b124651
  Findings:
    - Suspicious API: exec
    - Found 4 URL(s)
```

### JSON (--json)

```json
{
  "path": "/bin/ls",
  "name": "ls",
  "exists": true,
  "size": 154624,
  "type": "macho",
  "hashes": {
    "md5": "...",
    "sha256": "..."
  },
  "threatScore": 12,
  "threatLevel": "CLEAN",
  "findings": [
    "Suspicious API: exec",
    "Found 4 URL(s)"
  ],
  "details": {
    "binary": { ... },
    "patterns": { ... },
    "packing": { ... }
  }
}
```

## Architecture

```
lib/
├── entropy.js    # Shannon entropy calculation
│                 # - calculateEntropy(buffer) → 0-8
│                 # - detectPacking(buffer) → {isPacked, entropy, regions}
│
├── macho.js      # Mach-O parser (macOS)
│                 # - parseMachO(buffer) → {segments, dylibs, flags, ...}
│                 # - Handles FAT/Universal binaries
│                 # - Code signature detection
│
├── elf.js        # ELF parser (Linux)
│                 # - parseELF(buffer) → {sections, libs, flags, ...}
│                 # - Security feature detection (PIE, NX, RELRO)
│
├── patterns.js   # Pattern detection
│                 # - scanPatterns(buffer) → {shellcode, apis, urls, ...}
│                 # - Shellcode byte sequences
│                 # - API string references
│
└── scanner.js    # Main orchestrator
                  # - scanFile(path) → result
                  # - scanDirectory(path) → results[]
                  # - Threat scoring and formatting
```

## Limitations

1. **Not a replacement for antivirus/EDR** - This is lightweight static analysis, not a full security product.

2. **No signature database** - Does not check file hashes against known malware databases. Could integrate VirusTotal API in the future.

3. **Static analysis only** - Cannot detect runtime-only malicious behavior. No sandboxing or dynamic analysis.

4. **False positives** - Security tools, debuggers, and legitimate system utilities may trigger findings.

5. **Obfuscation** - Sophisticated obfuscation or custom packers may evade detection.

## Future Enhancements

- [ ] VirusTotal API integration for hash lookups
- [ ] Local blocklist of known-bad hashes
- [ ] npm package audit integration
- [ ] Homebrew formula verification
- [ ] OpenClaw core integration (pre-load hooks)
- [ ] ClawHub server-side scanning

## Credits

Detection logic ported from [Harkonnen](https://github.com/dev-null321/Harkonnen) antimalware engine by dev-null321.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dev-null321",
  "slug": "openscan",
  "displayName": "OpenScan",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770504942370,
    "commit": "https://github.com/openclaw/skills/commit/bdb029c409880dc41eb5405fa13733ad367f85be"
  },
  "history": []
}
```

### bin/scan.js

```javascript
#!/usr/bin/env node
/**
 * OpenScan CLI
 * Scan binaries and scripts for malicious patterns
 */

const fs = require('fs');
const path = require('path');
const { scanFile, scanDirectory, formatResult } = require('../lib/scanner');

const VERSION = '1.0.0';

function printHelp() {
  console.log(`
OpenScan v${VERSION}
Scan binaries and scripts for malicious patterns.

Usage:
  scan <path> [options]

Options:
  --json          Output results as JSON
  --quiet         Only output threats (score > 20)
  --no-color      Disable colored output
  --max-size=N    Max file size in MB (default: 50)
  --help          Show this help
  --version       Show version

Examples:
  scan /usr/local/bin/some-binary
  scan ./my-skill --json
  scan /path/to/file --quiet
`);
}

async function main() {
  const args = process.argv.slice(2);
  
  if (args.includes('--help') || args.includes('-h')) {
    printHelp();
    process.exit(0);
  }

  if (args.includes('--version') || args.includes('-v')) {
    console.log(VERSION);
    process.exit(0);
  }

  // Parse options
  const options = {
    json: args.includes('--json'),
    quiet: args.includes('--quiet'),
    noColor: args.includes('--no-color')
  };

  const maxSizeArg = args.find(a => a.startsWith('--max-size='));
  if (maxSizeArg) {
    options.maxSize = parseInt(maxSizeArg.split('=')[1], 10) * 1024 * 1024;
  }

  // Get target path
  const targetPath = args.find(a => !a.startsWith('--'));
  
  if (!targetPath) {
    console.error('Error: No path specified');
    printHelp();
    process.exit(1);
  }

  const fullPath = path.resolve(targetPath);

  if (!fs.existsSync(fullPath)) {
    console.error(`Error: Path not found: ${fullPath}`);
    process.exit(1);
  }

  const stats = fs.statSync(fullPath);
  let results;

  if (stats.isDirectory()) {
    if (!options.json) {
      console.log(`Scanning directory: ${fullPath}\n`);
    }
    results = await scanDirectory(fullPath, options);
  } else {
    results = [await scanFile(fullPath, options)];
  }

  // Filter if quiet mode
  if (options.quiet) {
    results = results.filter(r => r.threatScore > 20);
  }

  // Output
  if (options.json) {
    console.log(JSON.stringify(results, null, 2));
  } else {
    let threatCount = 0;
    let highThreatCount = 0;

    for (const result of results) {
      console.log(formatResult(result, options));
      if (result.threatScore > 20) threatCount++;
      if (result.threatScore > 60) highThreatCount++;
    }

    console.log('\n' + '='.repeat(50));
    console.log(`Scanned: ${results.length} file(s)`);
    console.log(`Threats: ${threatCount} suspicious, ${highThreatCount} high-risk`);
    console.log('='.repeat(50));
  }

  // Exit code based on findings
  const maxScore = Math.max(...results.map(r => r.threatScore), 0);
  if (maxScore > 60) {
    process.exit(2); // High threat
  } else if (maxScore > 20) {
    process.exit(1); // Suspicious
  }
  process.exit(0); // Clean
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### lib/elf.js

```javascript
/**
 * ELF Binary Parser - for Linux executable analysis
 * Parses ELF headers, sections, and detects suspicious patterns
 */

const { calculateEntropy } = require('./entropy');

// ELF magic
const ELF_MAGIC = Buffer.from([0x7f, 0x45, 0x4c, 0x46]); // \x7fELF

// ELF classes
const ELFCLASS32 = 1;
const ELFCLASS64 = 2;

// Section header types
const SHT = {
  SHT_NULL: 0,
  SHT_PROGBITS: 1,
  SHT_SYMTAB: 2,
  SHT_STRTAB: 3,
  SHT_DYNAMIC: 6,
  SHT_NOTE: 7,
  SHT_NOBITS: 8,
  SHT_DYNSYM: 11
};

// Suspicious shared objects
const SUSPICIOUS_LIBS = [
  'libfrida',
  'libcycript',
  'libsubstrate',
  'preload',
  'inject',
  'hook',
  'keylog',
  'rootkit',
  'backdoor'
];

// Suspicious section names
const SUSPICIOUS_SECTIONS = [
  '.evil',
  '.malware',
  '.inject',
  '.packed',
  'UPX',
  '.upx',
  '.aspack',
  '.petite',
  '.nsp'
];

/**
 * Check if buffer is ELF
 */
function isELF(buffer) {
  if (buffer.length < 4) return false;
  return buffer.slice(0, 4).equals(ELF_MAGIC);
}

/**
 * Parse ELF binary
 * @param {Buffer} buffer - Binary data
 * @returns {object|null} Parsed info or null if not ELF
 */
function parseELF(buffer) {
  if (!isELF(buffer)) return null;
  if (buffer.length < 52) return null; // Minimum ELF header size

  const elfClass = buffer[4];
  const is64 = elfClass === ELFCLASS64;
  const dataEncoding = buffer[5]; // 1 = little endian, 2 = big endian
  const isLE = dataEncoding === 1;

  const readU16 = isLE
    ? (off) => buffer.readUInt16LE(off)
    : (off) => buffer.readUInt16BE(off);

  const readU32 = isLE
    ? (off) => buffer.readUInt32LE(off)
    : (off) => buffer.readUInt32BE(off);

  const readU64 = isLE
    ? (off) => buffer.readBigUInt64LE(off)
    : (off) => buffer.readBigUInt64BE(off);

  // Parse ELF header
  const result = {
    type: 'elf',
    is64,
    isLE,
    osABI: buffer[7],
    elfType: readU16(16),
    machine: readU16(18),
    entryPoint: is64 ? Number(readU64(24)) : readU32(24),
    sections: [],
    dynamicLibs: [],
    suspiciousFindings: [],
    entropy: calculateEntropy(buffer),
    hasDebugInfo: false,
    isStripped: true,
    hasPIE: false,
    hasStackCanary: false,
    hasNX: false,
    hasRelRO: false
  };

  // Get section header info
  const shOff = is64 ? Number(readU64(40)) : readU32(32);
  const shEntSize = is64 ? readU16(58) : readU16(46);
  const shNum = is64 ? readU16(60) : readU16(48);
  const shStrIndex = is64 ? readU16(62) : readU16(50);

  if (shOff === 0 || shNum === 0 || shOff + shNum * shEntSize > buffer.length) {
    // No section headers or invalid
    return result;
  }

  // First, get the section string table
  let strTabOff = 0;
  let strTabSize = 0;

  if (shStrIndex < shNum) {
    const strTabSecOff = shOff + shStrIndex * shEntSize;
    if (is64) {
      strTabOff = Number(readU64(strTabSecOff + 24));
      strTabSize = Number(readU64(strTabSecOff + 32));
    } else {
      strTabOff = readU32(strTabSecOff + 16);
      strTabSize = readU32(strTabSecOff + 20);
    }
  }

  // Parse section headers
  for (let i = 0; i < shNum; i++) {
    const secOff = shOff + i * shEntSize;
    if (secOff + shEntSize > buffer.length) break;

    const shName = readU32(secOff);
    const shType = readU32(secOff + 4);
    const shFlags = is64 ? Number(readU64(secOff + 8)) : readU32(secOff + 8);
    const shAddr = is64 ? Number(readU64(secOff + 16)) : readU32(secOff + 12);
    const shOffset = is64 ? Number(readU64(secOff + 24)) : readU32(secOff + 16);
    const shSize = is64 ? Number(readU64(secOff + 32)) : readU32(secOff + 20);

    // Get section name from string table
    let sectionName = '';
    if (strTabOff > 0 && shName < strTabSize) {
      const nameStart = strTabOff + shName;
      let nameEnd = nameStart;
      while (nameEnd < buffer.length && nameEnd < strTabOff + strTabSize && buffer[nameEnd] !== 0) {
        nameEnd++;
      }
      sectionName = buffer.slice(nameStart, nameEnd).toString('utf8');
    }

    result.sections.push({
      name: sectionName,
      type: shType,
      flags: shFlags,
      addr: shAddr,
      offset: shOffset,
      size: shSize
    });

    // Check for suspicious section names
    if (SUSPICIOUS_SECTIONS.some(s => sectionName.toLowerCase().includes(s.toLowerCase()))) {
      result.suspiciousFindings.push(`Suspicious section: ${sectionName}`);
    }

    // Check for debug info
    if (sectionName.startsWith('.debug') || sectionName === '.symtab') {
      result.hasDebugInfo = true;
      result.isStripped = false;
    }

    // Check for stack canary
    if (sectionName === '.note.gnu.build-id') {
      result.hasStackCanary = true;
    }
  }

  // Parse dynamic section for libraries
  const dynSection = result.sections.find(s => s.type === SHT.SHT_DYNAMIC);
  const dynStrSection = result.sections.find(s => s.name === '.dynstr');

  if (dynSection && dynStrSection && dynSection.offset + dynSection.size <= buffer.length) {
    parseDynamicSection(buffer, dynSection, dynStrSection, result, is64, readU64, readU32);
  }

  // Analyze program headers for security features
  const phOff = is64 ? Number(readU64(32)) : readU32(28);
  const phEntSize = is64 ? readU16(54) : readU16(42);
  const phNum = is64 ? readU16(56) : readU16(44);

  if (phOff > 0 && phNum > 0 && phOff + phNum * phEntSize <= buffer.length) {
    for (let i = 0; i < phNum; i++) {
      const phEntry = phOff + i * phEntSize;
      const pType = readU32(phEntry);
      const pFlags = is64 ? readU32(phEntry + 4) : readU32(phEntry + 24);

      // PT_GNU_STACK (0x6474e551) - check NX
      if (pType === 0x6474e551) {
        result.hasNX = !(pFlags & 1); // No execute if PF_X not set
      }

      // PT_GNU_RELRO (0x6474e552)
      if (pType === 0x6474e552) {
        result.hasRelRO = true;
      }
    }
  }

  // Check ELF type for PIE
  // ET_DYN (3) can be PIE
  if (result.elfType === 3) {
    result.hasPIE = true;
  }

  // High entropy check
  if (result.entropy > 7.0) {
    result.suspiciousFindings.push(`High entropy (${result.entropy.toFixed(2)}) - possibly packed`);
  }

  // Security feature warnings
  if (!result.hasPIE) {
    result.suspiciousFindings.push('ASLR/PIE disabled');
  }
  if (!result.hasNX) {
    result.suspiciousFindings.push('NX (No-Execute) disabled - executable stack');
  }

  return result;
}

/**
 * Parse the dynamic section for library dependencies
 */
function parseDynamicSection(buffer, dynSection, dynStrSection, result, is64, readU64, readU32) {
  const entrySize = is64 ? 16 : 8;
  const DT_NEEDED = 1;
  const DT_NULL = 0;

  for (let off = dynSection.offset; off < dynSection.offset + dynSection.size; off += entrySize) {
    if (off + entrySize > buffer.length) break;

    const tag = is64 ? Number(readU64(off)) : readU32(off);
    const val = is64 ? Number(readU64(off + 8)) : readU32(off + 4);

    if (tag === DT_NULL) break;

    if (tag === DT_NEEDED) {
      // val is offset into .dynstr
      const strStart = dynStrSection.offset + val;
      if (strStart < buffer.length) {
        let strEnd = strStart;
        while (strEnd < buffer.length && buffer[strEnd] !== 0) {
          strEnd++;
        }
        const libName = buffer.slice(strStart, strEnd).toString('utf8');
        result.dynamicLibs.push(libName);

        if (SUSPICIOUS_LIBS.some(s => libName.toLowerCase().includes(s.toLowerCase()))) {
          result.suspiciousFindings.push(`Suspicious library: ${libName}`);
        }
      }
    }
  }
}

/**
 * Calculate threat score for ELF binary
 * @returns {number} Score 0-100
 */
function calculateThreatScore(parsed) {
  if (!parsed) return 0;

  let score = 0;

  // Suspicious findings
  score += parsed.suspiciousFindings.length * 15;

  // Security features missing
  if (!parsed.hasPIE) score += 10;
  if (!parsed.hasNX) score += 15;
  if (!parsed.hasRelRO) score += 5;

  // Stripped binary with suspicious patterns is more concerning
  if (parsed.isStripped && parsed.suspiciousFindings.length > 0) {
    score += 10;
  }

  // High entropy
  if (parsed.entropy > 7.5) {
    score += 25;
  } else if (parsed.entropy > 7.0) {
    score += 15;
  }

  return Math.min(score, 100);
}

module.exports = {
  parseELF,
  isELF,
  calculateThreatScore,
  SUSPICIOUS_LIBS,
  SUSPICIOUS_SECTIONS
};
```

### lib/entropy.js

```javascript
/**
 * Entropy calculation - ported from Harkonnen static-analysis.h
 * Shannon entropy for detecting packed/encrypted binaries
 */

/**
 * Calculate Shannon entropy of a buffer
 * @param {Buffer} buffer - Binary data to analyze
 * @returns {number} Entropy value 0-8 (8 = maximum randomness)
 */
function calculateEntropy(buffer) {
  if (!buffer || buffer.length === 0) return 0;

  // Count byte frequencies
  const byteCounts = new Array(256).fill(0);
  for (let i = 0; i < buffer.length; i++) {
    byteCounts[buffer[i]]++;
  }

  // Calculate Shannon entropy
  let entropy = 0;
  const size = buffer.length;

  for (let i = 0; i < 256; i++) {
    if (byteCounts[i] > 0) {
      const probability = byteCounts[i] / size;
      entropy -= probability * Math.log2(probability);
    }
  }

  return entropy;
}

/**
 * Calculate entropy for sections of a binary
 * Useful for detecting packed sections within otherwise normal binaries
 * @param {Buffer} buffer - Binary data
 * @param {number} chunkSize - Size of each chunk to analyze
 * @returns {Array<{offset: number, entropy: number}>}
 */
function calculateSectionEntropy(buffer, chunkSize = 4096) {
  const results = [];

  for (let offset = 0; offset < buffer.length; offset += chunkSize) {
    const end = Math.min(offset + chunkSize, buffer.length);
    const chunk = buffer.slice(offset, end);
    results.push({
      offset,
      size: chunk.length,
      entropy: calculateEntropy(chunk)
    });
  }

  return results;
}

/**
 * Detect if binary is likely packed/encrypted based on entropy
 * @param {Buffer} buffer 
 * @returns {{isPacked: boolean, entropy: number, highEntropyRegions: number}}
 */
function detectPacking(buffer) {
  const overallEntropy = calculateEntropy(buffer);
  const sections = calculateSectionEntropy(buffer);

  // Count sections with very high entropy (>7.5)
  const highEntropyRegions = sections.filter(s => s.entropy > 7.5).length;

  return {
    isPacked: overallEntropy > 7.0 || highEntropyRegions > sections.length * 0.5,
    entropy: overallEntropy,
    highEntropyRegions,
    totalRegions: sections.length
  };
}

module.exports = {
  calculateEntropy,
  calculateSectionEntropy,
  detectPacking
};
```

### lib/macho.js

```javascript
/**
 * Mach-O Binary Parser - ported from Harkonnen concepts
 * Parses macOS/iOS executables for security analysis
 */

const { calculateEntropy } = require('./entropy');

// Mach-O magic numbers
const MAGIC = {
  MH_MAGIC: 0xfeedface,      // 32-bit
  MH_CIGAM: 0xcefaedfe,      // 32-bit, swapped
  MH_MAGIC_64: 0xfeedfacf,   // 64-bit
  MH_CIGAM_64: 0xcffaedfe,   // 64-bit, swapped
  FAT_MAGIC: 0xcafebabe,     // Universal binary
  FAT_CIGAM: 0xbebafeca      // Universal, swapped
};

// Load commands we care about
const LC = {
  LC_SEGMENT: 0x1,
  LC_SEGMENT_64: 0x19,
  LC_LOAD_DYLIB: 0xc,
  LC_LOAD_WEAK_DYLIB: 0x80000018,
  LC_REEXPORT_DYLIB: 0x8000001f,
  LC_CODE_SIGNATURE: 0x1d,
  LC_ENCRYPTION_INFO: 0x21,
  LC_ENCRYPTION_INFO_64: 0x2c,
  LC_DYLD_INFO: 0x22,
  LC_DYLD_INFO_ONLY: 0x80000022
};

// Suspicious dylibs (Frida, injection frameworks, etc.)
const SUSPICIOUS_DYLIBS = [
  'FridaGadget',
  'frida',
  'cynject',
  'libcycript',
  'MobileSubstrate',
  'SubstrateLoader',
  'SubstrateInserter',
  'substrate',
  'SSLKillSwitch',
  'TrustMe',
  'xcon',
  'libReveal',
  'RevealServer',
  'shadow'
];

// Suspicious segment names
const SUSPICIOUS_SEGMENTS = [
  '__INJECT',
  '__IMPORT',
  'UPX0',
  'UPX1',
  '__MALWARE',
  '__PACKED'
];

/**
 * Parse Mach-O binary
 * @param {Buffer} buffer - Binary data
 * @returns {object|null} Parsed info or null if not Mach-O
 */
function parseMachO(buffer) {
  if (buffer.length < 4) return null;

  const magicBE = buffer.readUInt32BE(0);

  // Check for FAT/Universal binary (always big-endian header)
  if (magicBE === MAGIC.FAT_MAGIC || magicBE === MAGIC.FAT_CIGAM) {
    return parseFatBinary(buffer);
  }

  // Check for regular Mach-O
  if (!isMachO(buffer)) return null;

  return parseSingleMachO(buffer, 0);
}

/**
 * Check if buffer starts with Mach-O magic (including FAT)
 */
function isMachO(buffer) {
  if (buffer.length < 4) return false;
  const magic = buffer.readUInt32LE(0);
  const magicBE = buffer.readUInt32BE(0);
  
  // Check regular Mach-O
  if (magic === MAGIC.MH_MAGIC || magic === MAGIC.MH_CIGAM ||
      magic === MAGIC.MH_MAGIC_64 || magic === MAGIC.MH_CIGAM_64) {
    return true;
  }
  
  // Check FAT/Universal (big-endian header)
  if (magicBE === MAGIC.FAT_MAGIC || magicBE === MAGIC.FAT_CIGAM) {
    return true;
  }
  
  return false;
}

/**
 * Parse a FAT/Universal binary
 */
function parseFatBinary(buffer) {
  const magic = buffer.readUInt32BE(0);
  const nArch = buffer.readUInt32BE(4);

  if (nArch > 10) return null; // Sanity check

  const architectures = [];
  let offset = 8;

  for (let i = 0; i < nArch && offset + 20 <= buffer.length; i++) {
    const cpuType = buffer.readUInt32BE(offset);
    const cpuSubtype = buffer.readUInt32BE(offset + 4);
    const archOffset = buffer.readUInt32BE(offset + 8);
    const archSize = buffer.readUInt32BE(offset + 12);

    if (archOffset + archSize <= buffer.length) {
      const archBuffer = buffer.slice(archOffset, archOffset + archSize);
      const parsed = parseSingleMachO(archBuffer, archOffset);
      if (parsed) {
        parsed.cpuType = cpuType;
        parsed.cpuSubtype = cpuSubtype;
        architectures.push(parsed);
      }
    }
    offset += 20;
  }

  return {
    type: 'fat',
    architectures
  };
}

/**
 * Parse a single Mach-O binary
 */
function parseSingleMachO(buffer, baseOffset = 0) {
  const magic = buffer.readUInt32LE(0);
  const is64 = (magic === MAGIC.MH_MAGIC_64 || magic === MAGIC.MH_CIGAM_64);
  const swapped = (magic === MAGIC.MH_CIGAM || magic === MAGIC.MH_CIGAM_64);

  const readU32 = swapped
    ? (off) => buffer.readUInt32BE(off)
    : (off) => buffer.readUInt32LE(off);

  // Parse header
  const headerSize = is64 ? 32 : 28;
  if (buffer.length < headerSize) return null;

  const cpuType = readU32(4);
  const cpuSubtype = readU32(8);
  const fileType = readU32(12);
  const nCmds = readU32(16);
  const sizeOfCmds = readU32(20);
  const flags = readU32(24);

  const result = {
    type: 'macho',
    is64,
    cpuType,
    cpuSubtype,
    fileType,
    flags,
    segments: [],
    dylibs: [],
    hasCodeSignature: false,
    isEncrypted: false,
    suspiciousFindings: [],
    entropy: calculateEntropy(buffer)
  };

  // Parse load commands
  let cmdOffset = headerSize;

  for (let i = 0; i < nCmds && cmdOffset + 8 <= buffer.length; i++) {
    const cmd = readU32(cmdOffset);
    const cmdSize = readU32(cmdOffset + 4);

    if (cmdSize < 8 || cmdOffset + cmdSize > buffer.length) break;

    // Parse segment
    if (cmd === LC.LC_SEGMENT || cmd === LC.LC_SEGMENT_64) {
      const segName = readCString(buffer, cmdOffset + 8, 16);
      result.segments.push(segName);

      if (SUSPICIOUS_SEGMENTS.some(s => segName.includes(s))) {
        result.suspiciousFindings.push(`Suspicious segment: ${segName}`);
      }
    }

    // Parse dylib loads
    if (cmd === LC.LC_LOAD_DYLIB || cmd === LC.LC_LOAD_WEAK_DYLIB || cmd === LC.LC_REEXPORT_DYLIB) {
      const nameOffset = readU32(cmdOffset + 8);
      if (cmdOffset + nameOffset < buffer.length) {
        const dylibName = readCString(buffer, cmdOffset + nameOffset, cmdSize - nameOffset);
        result.dylibs.push(dylibName);

        if (SUSPICIOUS_DYLIBS.some(s => dylibName.toLowerCase().includes(s.toLowerCase()))) {
          result.suspiciousFindings.push(`Suspicious dylib: ${dylibName}`);
        }
      }
    }

    // Check for code signature
    if (cmd === LC.LC_CODE_SIGNATURE) {
      result.hasCodeSignature = true;
    }

    // Check for encryption
    if (cmd === LC.LC_ENCRYPTION_INFO || cmd === LC.LC_ENCRYPTION_INFO_64) {
      const cryptId = readU32(cmdOffset + (cmd === LC.LC_ENCRYPTION_INFO_64 ? 16 : 12));
      if (cryptId !== 0) {
        result.isEncrypted = true;
        result.suspiciousFindings.push('Binary is encrypted');
      }
    }

    cmdOffset += cmdSize;
  }

  // Flag analysis
  const PIE = 0x200000;
  const ALLOW_STACK_EXECUTION = 0x20000;
  const NO_HEAP_EXECUTION = 0x1000000;

  if (!(flags & PIE)) {
    result.suspiciousFindings.push('PIE (ASLR) disabled');
  }
  if (flags & ALLOW_STACK_EXECUTION) {
    result.suspiciousFindings.push('Executable stack allowed');
  }
  if (!(flags & NO_HEAP_EXECUTION)) {
    result.suspiciousFindings.push('Executable heap allowed');
  }

  // High entropy check
  if (result.entropy > 7.0) {
    result.suspiciousFindings.push(`High entropy (${result.entropy.toFixed(2)}) - possibly packed`);
  }

  return result;
}

/**
 * Read null-terminated C string from buffer
 */
function readCString(buffer, offset, maxLen) {
  let end = offset;
  const limit = Math.min(offset + maxLen, buffer.length);

  while (end < limit && buffer[end] !== 0) {
    end++;
  }

  return buffer.slice(offset, end).toString('utf8');
}

/**
 * Calculate threat score for Mach-O binary
 * @returns {number} Score 0-100
 */
function calculateThreatScore(parsed) {
  if (!parsed) return 0;

  let score = 0;

  // Handle FAT binaries
  if (parsed.type === 'fat') {
    // Average score across architectures
    const scores = parsed.architectures.map(a => calculateThreatScore(a));
    return Math.max(...scores);
  }

  // Suspicious findings
  score += parsed.suspiciousFindings.length * 15;

  // Encryption without signature is suspicious
  if (parsed.isEncrypted && !parsed.hasCodeSignature) {
    score += 20;
  }

  // Missing code signature on modern macOS is unusual for legitimate apps
  if (!parsed.hasCodeSignature) {
    score += 10;
  }

  // High entropy
  if (parsed.entropy > 7.5) {
    score += 25;
  } else if (parsed.entropy > 7.0) {
    score += 15;
  }

  return Math.min(score, 100);
}

module.exports = {
  parseMachO,
  isMachO,
  calculateThreatScore,
  MAGIC,
  SUSPICIOUS_DYLIBS,
  SUSPICIOUS_SEGMENTS
};
```

### lib/patterns.js

```javascript
/**
 * Pattern Detection - ported from Harkonnen static-analysis.h
 * Detects suspicious strings, shellcode patterns, and API references
 */

// Shellcode patterns (byte sequences commonly found in exploits)
const SHELLCODE_PATTERNS = [
  { pattern: Buffer.from([0x31, 0xc0, 0x50, 0x68]), name: 'x86 shellcode prologue (xor eax; push)' },
  { pattern: Buffer.from([0xeb, 0xfe]), name: 'Infinite loop (jmp $-2)' },
  { pattern: Buffer.from([0xcc, 0xcc, 0xcc, 0xcc]), name: 'INT3 breakpoint sled' },
  { pattern: Buffer.from([0x90, 0x90, 0x90, 0x90, 0x90, 0x90, 0x90, 0x90]), name: 'NOP sled' },
  { pattern: Buffer.from([0x31, 0xc9, 0xf7, 0xe1]), name: 'x86 register clearing' },
  { pattern: Buffer.from([0x48, 0x31, 0xc0]), name: 'x64 xor rax, rax' },
  { pattern: Buffer.from([0x48, 0x31, 0xff]), name: 'x64 xor rdi, rdi' },
];

// Suspicious API references (Linux/macOS only)
const SUSPICIOUS_APIS = [
  // Process manipulation (Unix)
  'ptrace',           // Debugger/injection
  'process_vm_readv', // Read another process memory (Linux)
  'process_vm_writev',// Write another process memory (Linux)
  'task_for_pid',     // Get task port for another process (macOS)
  'mach_vm_read',     // Read VM of another task (macOS)
  'mach_vm_write',    // Write VM of another task (macOS)
  
  // Code injection / dynamic loading
  'dlopen',           // Load shared library
  'dlsym',            // Get symbol from library
  'NSCreateObjectFileImageFromMemory', // macOS in-memory loading
  
  // Memory manipulation
  'mmap',             // Map memory (can create executable regions)
  'mprotect',         // Change memory protection
  'memfd_create',     // Create anonymous file in memory (Linux)
  'fexecve',          // Execute from fd
  
  // Execution
  'execve',           // Execute program
  'execl',
  'execlp',
  'execle',
  'execv',
  'execvp',
  'posix_spawn',      // Spawn process
  'posix_spawnp',
  'system',           // Shell command
  'popen',            // Shell command with pipe
  
  // Network (suspicious in non-network tools)
  'socket',
  'connect',
  'bind',
  'listen',
  'accept',
  
  // Keylogging (macOS)
  'CGEventTapCreate',         // Event tap for key capture
  'CGEventTapEnable',
  'IOHIDManagerCreate',       // HID device access
  
  // Anti-debugging
  'PT_DENY_ATTACH',   // macOS anti-debug
  'P_TRACED',         // Check if being traced
  'sysctl',           // Can check for debugger
  
  // Privilege escalation
  'setuid',           // Set user ID
  'setgid',           // Set group ID
  'seteuid',          // Set effective UID
  'setegid',          // Set effective GID
  'AuthorizationExecuteWithPrivileges', // macOS priv escalation (deprecated but still used)
  
  // Persistence (macOS)
  'SMJobBless',       // Install privileged helper
  'LSRegisterURL',    // Register app
  
  // Environment manipulation
  'DYLD_INSERT_LIBRARIES', // macOS dylib injection
  'LD_PRELOAD'             // Linux shared library injection
];

// Suspicious strings
const SUSPICIOUS_STRINGS = [
  // Command execution
  '/bin/sh',
  '/bin/bash',
  'cmd.exe',
  'powershell',
  'cmd /c',
  
  // Reverse shells
  '/dev/tcp/',
  'bash -i',
  'nc -e',
  'ncat',
  
  // Persistence
  '/etc/cron',
  'launchd',
  'LaunchAgents',
  'LaunchDaemons',
  
  // Data exfiltration
  'pastebin.com',
  'transfer.sh',
  'file.io',
  
  // C2 indicators
  'beacon',
  'payload',
  'shellcode',
  'backdoor',
  'rootkit',
  'keylog',
  'ransom'
];

// URL/IP patterns (regexes)
const URL_PATTERN = /https?:\/\/[^\s<>"{}|\\^`[\]]+/gi;
const IP_PATTERN = /\b(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b/g;
const BASE64_PATTERN = /[A-Za-z0-9+/]{40,}={0,2}/g;

/**
 * Find a pattern in a buffer
 * @param {Buffer} buffer 
 * @param {Buffer} pattern 
 * @returns {number[]} Array of offsets where pattern was found
 */
function findPattern(buffer, pattern) {
  const offsets = [];
  let pos = 0;

  while (pos <= buffer.length - pattern.length) {
    const idx = buffer.indexOf(pattern, pos);
    if (idx === -1) break;
    offsets.push(idx);
    pos = idx + 1;
  }

  return offsets;
}

/**
 * Find a string in a buffer (case insensitive)
 * @param {Buffer} buffer 
 * @param {string} str 
 * @returns {number[]} Array of offsets
 */
function findString(buffer, str) {
  const offsets = [];
  const strLower = str.toLowerCase();
  const strUpper = str.toUpperCase();
  const strBuffer = Buffer.from(str);
  const strBufferLower = Buffer.from(strLower);
  const strBufferUpper = Buffer.from(strUpper);

  // Try exact match first
  let pos = 0;
  while (pos <= buffer.length - strBuffer.length) {
    let idx = buffer.indexOf(strBuffer, pos);
    if (idx === -1) {
      idx = buffer.indexOf(strBufferLower, pos);
    }
    if (idx === -1) {
      idx = buffer.indexOf(strBufferUpper, pos);
    }
    if (idx === -1) break;
    offsets.push(idx);
    pos = idx + 1;
  }

  return offsets;
}

/**
 * Scan buffer for all suspicious patterns
 * @param {Buffer} buffer 
 * @returns {object} Scan results
 */
function scanPatterns(buffer) {
  const results = {
    shellcodePatterns: [],
    suspiciousAPIs: [],
    suspiciousStrings: [],
    urls: [],
    ips: [],
    base64Blobs: [],
    findings: []
  };

  // Scan for shellcode patterns
  for (const { pattern, name } of SHELLCODE_PATTERNS) {
    const offsets = findPattern(buffer, pattern);
    if (offsets.length > 0) {
      results.shellcodePatterns.push({ name, count: offsets.length, offsets: offsets.slice(0, 5) });
      results.findings.push(`Shellcode pattern: ${name}`);
    }
  }

  // Convert buffer to string for text pattern matching
  // Use latin1 to preserve all bytes
  const text = buffer.toString('latin1');

  // Scan for suspicious APIs
  for (const api of SUSPICIOUS_APIS) {
    const offsets = findString(buffer, api);
    if (offsets.length > 0) {
      results.suspiciousAPIs.push({ api, count: offsets.length });
      results.findings.push(`Suspicious API: ${api}`);
    }
  }

  // Scan for suspicious strings
  for (const str of SUSPICIOUS_STRINGS) {
    const offsets = findString(buffer, str);
    if (offsets.length > 0) {
      results.suspiciousStrings.push({ string: str, count: offsets.length });
      results.findings.push(`Suspicious string: ${str}`);
    }
  }

  // Extract URLs
  const urls = text.match(URL_PATTERN) || [];
  results.urls = [...new Set(urls)].slice(0, 10);
  if (results.urls.length > 0) {
    results.findings.push(`Found ${results.urls.length} URL(s)`);
  }

  // Extract IPs
  const ips = text.match(IP_PATTERN) || [];
  // Filter out common safe IPs
  const filteredIPs = ips.filter(ip => 
    !ip.startsWith('127.') && 
    !ip.startsWith('0.') &&
    ip !== '255.255.255.255'
  );
  results.ips = [...new Set(filteredIPs)].slice(0, 10);
  if (results.ips.length > 0) {
    results.findings.push(`Found ${results.ips.length} IP address(es)`);
  }

  // Look for large base64 blobs (potential encoded payloads)
  const base64 = text.match(BASE64_PATTERN) || [];
  const largeBase64 = base64.filter(b => b.length > 100);
  results.base64Blobs = largeBase64.length;
  if (largeBase64.length > 0) {
    results.findings.push(`Found ${largeBase64.length} large base64 blob(s) - potential encoded payload`);
  }

  return results;
}

/**
 * Calculate threat score based on patterns
 * @param {object} patternResults 
 * @returns {number} Score 0-100
 */
function calculatePatternScore(patternResults) {
  let score = 0;

  // Shellcode patterns are very suspicious
  score += patternResults.shellcodePatterns.length * 20;

  // Suspicious APIs
  score += Math.min(patternResults.suspiciousAPIs.length * 5, 30);

  // Suspicious strings
  score += Math.min(patternResults.suspiciousStrings.length * 3, 20);

  // Network indicators
  if (patternResults.urls.length > 0) score += 10;
  if (patternResults.ips.length > 0) score += 10;

  // Base64 blobs
  score += Math.min(patternResults.base64Blobs * 5, 15);

  return Math.min(score, 100);
}

module.exports = {
  scanPatterns,
  calculatePatternScore,
  findPattern,
  findString,
  SUSPICIOUS_APIS,
  SUSPICIOUS_STRINGS,
  SHELLCODE_PATTERNS
};
```

### lib/scanner.js

```javascript
/**
 * Main Scanner - orchestrates all detection modules
 * Provides unified interface for scanning binaries and scripts
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { execSync } = require('child_process');

const { calculateEntropy, detectPacking } = require('./entropy');
const { parseMachO, isMachO, calculateThreatScore: machoThreatScore } = require('./macho');
const { parseELF, isELF, calculateThreatScore: elfThreatScore } = require('./elf');
const { scanPatterns, calculatePatternScore } = require('./patterns');

// Threat level thresholds
const THREAT_LEVELS = {
  CLEAN: { max: 20, label: 'CLEAN', color: '\x1b[32m' },
  LOW: { max: 40, label: 'LOW', color: '\x1b[33m' },
  MEDIUM: { max: 60, label: 'MEDIUM', color: '\x1b[38;5;208m' },
  HIGH: { max: 80, label: 'HIGH', color: '\x1b[31m' },
  CRITICAL: { max: 100, label: 'CRITICAL', color: '\x1b[35m' }
};

/**
 * Scan a single file
 * @param {string} filePath - Path to file
 * @param {object} options - Scan options
 * @returns {object} Scan result
 */
async function scanFile(filePath, options = {}) {
  const result = {
    path: filePath,
    name: path.basename(filePath),
    exists: false,
    size: 0,
    type: 'unknown',
    hashes: {},
    threatScore: 0,
    threatLevel: 'CLEAN',
    findings: [],
    details: {}
  };

  // Check file exists
  if (!fs.existsSync(filePath)) {
    result.findings.push('File not found');
    return result;
  }

  result.exists = true;
  const stats = fs.statSync(filePath);
  result.size = stats.size;

  // Skip very large files unless forced
  const maxSize = options.maxSize || 50 * 1024 * 1024; // 50MB default
  if (result.size > maxSize) {
    result.findings.push(`File too large (${(result.size / 1024 / 1024).toFixed(1)}MB), skipped`);
    return result;
  }

  // Read file
  const buffer = fs.readFileSync(filePath);

  // Calculate hashes
  result.hashes = {
    md5: crypto.createHash('md5').update(buffer).digest('hex'),
    sha256: crypto.createHash('sha256').update(buffer).digest('hex')
  };

  // Determine file type and parse accordingly
  if (isMachO(buffer)) {
    result.type = 'macho';
    result.details.binary = parseMachO(buffer);
    if (result.details.binary) {
      result.findings.push(...(result.details.binary.suspiciousFindings || []));
    }
  } else if (isELF(buffer)) {
    result.type = 'elf';
    result.details.binary = parseELF(buffer);
    if (result.details.binary) {
      result.findings.push(...(result.details.binary.suspiciousFindings || []));
    }
  } else if (isScript(buffer, filePath)) {
    result.type = 'script';
    result.details.script = analyzeScript(buffer, filePath);
    result.findings.push(...(result.details.script.findings || []));
  } else {
    result.type = 'data';
  }

  // Pattern scanning
  result.details.patterns = scanPatterns(buffer);
  result.findings.push(...result.details.patterns.findings);

  // Entropy analysis
  result.details.packing = detectPacking(buffer);
  if (result.details.packing.isPacked) {
    result.findings.push(`Possibly packed (entropy: ${result.details.packing.entropy.toFixed(2)})`);
  }

  // Calculate threat score
  result.threatScore = calculateOverallScore(result);
  result.threatLevel = getThreatLevel(result.threatScore);

  // macOS: Check code signature if available
  if (process.platform === 'darwin' && (result.type === 'macho' || isExecutable(filePath))) {
    result.details.codesign = checkCodeSignature(filePath);
    if (!result.details.codesign.valid) {
      result.findings.push('Invalid or missing code signature');
      result.threatScore = Math.min(result.threatScore + 15, 100);
      result.threatLevel = getThreatLevel(result.threatScore);
    }
  }

  return result;
}

/**
 * Check if buffer/path indicates a script
 */
function isScript(buffer, filePath) {
  const ext = path.extname(filePath).toLowerCase();
  const scriptExts = ['.sh', '.bash', '.zsh', '.py', '.rb', '.pl', '.js', '.php'];
  
  if (scriptExts.includes(ext)) return true;

  // Check for shebang
  if (buffer.length >= 2 && buffer[0] === 0x23 && buffer[1] === 0x21) {
    return true;
  }

  return false;
}

/**
 * Analyze a script file
 */
function analyzeScript(buffer, filePath) {
  const content = buffer.toString('utf8');
  const findings = [];
  const ext = path.extname(filePath).toLowerCase();

  // Dangerous patterns in shell scripts
  const dangerousPatterns = [
    { pattern: /curl\s+[^|]*\|\s*(ba)?sh/gi, name: 'curl pipe to shell' },
    { pattern: /wget\s+[^|]*\|\s*(ba)?sh/gi, name: 'wget pipe to shell' },
    { pattern: /eval\s*\(/gi, name: 'eval usage' },
    { pattern: /base64\s+-d/gi, name: 'base64 decode' },
    { pattern: /\$\(.*base64.*\)/gi, name: 'base64 in command substitution' },
    { pattern: /nc\s+-[el]/gi, name: 'netcat listener/exec' },
    { pattern: /\/dev\/tcp\//gi, name: 'bash /dev/tcp network' },
    { pattern: /rm\s+-rf\s+[\/~]/gi, name: 'dangerous rm -rf' },
    { pattern: /chmod\s+[0-7]*777/gi, name: 'chmod 777' },
    { pattern: />\s*\/etc\//gi, name: 'writing to /etc' },
    { pattern: /crontab/gi, name: 'crontab modification' },
    { pattern: /launchctl/gi, name: 'launchctl usage' },
    { pattern: /DYLD_INSERT_LIBRARIES/gi, name: 'DYLD injection' },
    { pattern: /LD_PRELOAD/gi, name: 'LD_PRELOAD injection' }
  ];

  for (const { pattern, name } of dangerousPatterns) {
    if (pattern.test(content)) {
      findings.push(`Dangerous pattern: ${name}`);
    }
  }

  // Check for obfuscation indicators
  const obfuscationIndicators = [
    { check: () => (content.match(/\\x[0-9a-f]{2}/gi) || []).length > 20, name: 'Heavy hex escaping' },
    { check: () => (content.match(/\$'\\/g) || []).length > 10, name: 'ANSI-C quoting abuse' },
    { check: () => content.split('\n').some(l => l.length > 1000), name: 'Very long lines' }
  ];

  for (const { check, name } of obfuscationIndicators) {
    if (check()) {
      findings.push(`Obfuscation indicator: ${name}`);
    }
  }

  return {
    type: ext || 'shell',
    lines: content.split('\n').length,
    findings
  };
}

/**
 * Check if file is executable
 */
function isExecutable(filePath) {
  try {
    const stats = fs.statSync(filePath);
    return !!(stats.mode & fs.constants.S_IXUSR);
  } catch {
    return false;
  }
}

/**
 * Check code signature on macOS
 */
function checkCodeSignature(filePath) {
  try {
    execSync(`codesign --verify --deep --strict "${filePath}" 2>&1`, {
      encoding: 'utf8',
      stdio: ['pipe', 'pipe', 'pipe']
    });
    return { valid: true, signed: true };
  } catch (err) {
    const output = err.stdout || err.stderr || '';
    if (output.includes('not signed')) {
      return { valid: false, signed: false, error: 'Not signed' };
    }
    return { valid: false, signed: true, error: output.trim() };
  }
}

/**
 * Calculate overall threat score
 */
function calculateOverallScore(result) {
  let score = 0;

  // Binary analysis score
  if (result.type === 'macho' && result.details.binary) {
    score += machoThreatScore(result.details.binary) * 0.4;
  } else if (result.type === 'elf' && result.details.binary) {
    score += elfThreatScore(result.details.binary) * 0.4;
  } else if (result.type === 'script' && result.details.script) {
    score += result.details.script.findings.length * 10;
  }

  // Pattern score
  if (result.details.patterns) {
    score += calculatePatternScore(result.details.patterns) * 0.4;
  }

  // Packing score
  if (result.details.packing && result.details.packing.isPacked) {
    score += 20;
  }

  return Math.min(Math.round(score), 100);
}

/**
 * Get threat level from score
 */
function getThreatLevel(score) {
  for (const [level, config] of Object.entries(THREAT_LEVELS)) {
    if (score <= config.max) {
      return level;
    }
  }
  return 'CRITICAL';
}

/**
 * Scan a directory recursively
 */
async function scanDirectory(dirPath, options = {}) {
  const results = [];
  const maxDepth = options.maxDepth || 10;

  async function walk(dir, depth) {
    if (depth > maxDepth) return;

    const entries = fs.readdirSync(dir, { withFileTypes: true });

    for (const entry of entries) {
      const fullPath = path.join(dir, entry.name);

      // Skip hidden files/dirs unless requested
      if (!options.includeHidden && entry.name.startsWith('.')) {
        continue;
      }

      if (entry.isDirectory()) {
        // Skip node_modules, .git, etc.
        if (['node_modules', '.git', '__pycache__', 'venv'].includes(entry.name)) {
          continue;
        }
        await walk(fullPath, depth + 1);
      } else if (entry.isFile()) {
        const result = await scanFile(fullPath, options);
        results.push(result);
      }
    }
  }

  await walk(dirPath, 0);
  return results;
}

/**
 * Format scan result for display
 */
function formatResult(result, options = {}) {
  const reset = '\x1b[0m';
  const levelConfig = THREAT_LEVELS[result.threatLevel] || THREAT_LEVELS.CLEAN;
  const color = options.noColor ? '' : levelConfig.color;
  const colorReset = options.noColor ? '' : reset;

  let output = '';
  output += `\n${color}[${levelConfig.label}]${colorReset} ${result.name}\n`;
  output += `  Path: ${result.path}\n`;
  output += `  Type: ${result.type} | Size: ${(result.size / 1024).toFixed(1)}KB\n`;
  output += `  Score: ${result.threatScore}/100\n`;

  if (result.hashes.sha256) {
    output += `  SHA256: ${result.hashes.sha256}\n`;
  }

  if (result.findings.length > 0) {
    output += `  Findings:\n`;
    for (const finding of result.findings.slice(0, 10)) {
      output += `    - ${finding}\n`;
    }
    if (result.findings.length > 10) {
      output += `    ... and ${result.findings.length - 10} more\n`;
    }
  }

  return output;
}

module.exports = {
  scanFile,
  scanDirectory,
  formatResult,
  THREAT_LEVELS,
  getThreatLevel
};
```

### package.json

```json
{
  "name": "openscan",
  "version": "1.0.0",
  "description": "Lightweight malware detection for OpenClaw - scan binaries and scripts for malicious patterns",
  "main": "lib/scanner.js",
  "bin": {
    "openscan": "bin/scan.js"
  },
  "scripts": {
    "test": "node test/test.js",
    "scan": "node bin/scan.js"
  },
  "keywords": [
    "openclaw",
    "security",
    "malware",
    "scanner",
    "macho",
    "elf",
    "binary-analysis"
  ],
  "author": "Marq Britt",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/dev-null321/openScan"
  },
  "engines": {
    "node": ">=18"
  },
  "files": [
    "lib/",
    "bin/",
    "SKILL.md",
    "README.md"
  ]
}
```

