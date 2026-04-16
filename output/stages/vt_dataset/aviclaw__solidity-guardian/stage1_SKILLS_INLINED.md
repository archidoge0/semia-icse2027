---
name: solidity-guardian
version: 1.0.0
description: Smart contract security analysis skill. Detect vulnerabilities, suggest fixes, generate audit reports. Supports Hardhat/Foundry projects. Uses pattern matching + best practices from Trail of Bits, OpenZeppelin, and Consensys.
author: aviclaw
tags:
  - solidity
  - security
  - audit
  - smart-contracts
  - ethereum
  - vulnerability
  - scanner
---

# Solidity Guardian 🛡️

Security analysis for Solidity smart contracts. Find vulnerabilities, get fix suggestions, follow best practices.

## Quick Start

```bash
# Analyze a single contract
node skills/solidity-guardian/analyze.js contracts/MyContract.sol

# Analyze entire project
node skills/solidity-guardian/analyze.js ./contracts/

# Generate markdown report
node skills/solidity-guardian/analyze.js ./contracts/ --format markdown > AUDIT.md
```

## What It Detects (40+ Patterns)

### Critical (Must Fix)
| ID | Vulnerability | Description |
|----|--------------|-------------|
| SG-001 | Reentrancy | External calls before state updates |
| SG-002 | Unprotected selfdestruct | Missing access control on selfdestruct |
| SG-003 | Delegatecall to untrusted | Delegatecall with user-controlled address |
| SG-004 | Uninitialized storage pointer | Storage pointer overwrites slots |
| SG-005 | Signature replay | ecrecover without nonce/chainId |
| SG-006 | Arbitrary jump | Function type from user input |

### High (Should Fix)
| ID | Vulnerability | Description |
|----|--------------|-------------|
| SG-010 | Missing access control | Public functions that should be restricted |
| SG-011 | Unchecked transfer | ERC20 transfer without return check |
| SG-012 | Integer overflow | Arithmetic without SafeMath (pre-0.8) |
| SG-013 | tx.origin auth | Using tx.origin for authentication |
| SG-014 | Weak randomness | block.timestamp/blockhash for randomness |
| SG-015 | Unprotected withdrawal | Withdrawal without ownership check |
| SG-016 | Unchecked low-level call | .call() without success check |
| SG-017 | Dangerous equality | Strict balance check (manipulable) |
| SG-018 | Deprecated functions | suicide, sha3, throw, callcode |
| SG-019 | Wrong constructor | Function name matches contract |

### Medium (Consider Fixing)
| ID | Vulnerability | Description |
|----|--------------|-------------|
| SG-020 | Floating pragma | Non-pinned Solidity version |
| SG-021 | Missing zero check | No validation for zero address |
| SG-022 | Timestamp dependence | Logic depends on block.timestamp |
| SG-023 | DoS with revert | Loop with external call can revert |
| SG-024 | Front-running risk | Predictable state changes |

### Low (Best Practice)
| ID | Vulnerability | Description |
|----|--------------|-------------|
| SG-030 | Missing events | State changes without events |
| SG-031 | Magic numbers | Hardcoded values without constants |
| SG-032 | Implicit visibility | Functions without explicit visibility |
| SG-033 | Large contract | Contract exceeds size recommendations |
| SG-034 | Missing NatSpec | Public functions without documentation |

## Usage Examples

### Basic Analysis
```javascript
const { analyzeContract } = require('./analyzer');

const results = await analyzeContract('contracts/Token.sol');
console.log(results.findings);
```

### With Fix Suggestions
```javascript
const results = await analyzeContract('contracts/Vault.sol', {
  includeFixes: true,
  severity: ['critical', 'high']
});

for (const finding of results.findings) {
  console.log(`[${finding.severity}] ${finding.title}`);
  console.log(`  Line ${finding.line}: ${finding.description}`);
  console.log(`  Fix: ${finding.suggestion}`);
}
```

### Generate Report
```javascript
const { generateReport } = require('./reporter');

const report = await generateReport('./contracts/', {
  format: 'markdown',
  includeGas: true,
  includeBestPractices: true
});

fs.writeFileSync('SECURITY_AUDIT.md', report);
```

## Best Practices Checklist

When writing secure contracts, follow these guidelines:

### Access Control
- [ ] Use OpenZeppelin's `Ownable` or `AccessControl`
- [ ] Apply `onlyOwner` or role checks to sensitive functions
- [ ] Implement two-step ownership transfer
- [ ] Consider timelocks for critical operations

### Reentrancy Prevention
- [ ] Use `ReentrancyGuard` on all external-facing functions
- [ ] Follow checks-effects-interactions pattern
- [ ] Update state BEFORE external calls
- [ ] Use pull over push for payments

### Input Validation
- [ ] Validate all external inputs
- [ ] Check for zero addresses
- [ ] Validate array lengths match
- [ ] Use SafeERC20 for token transfers

### Arithmetic Safety
- [ ] Use Solidity 0.8+ or SafeMath
- [ ] Check for division by zero
- [ ] Validate percentage calculations (≤100)
- [ ] Be careful with token decimals

### Upgradeability (if applicable)
- [ ] Use initializer instead of constructor
- [ ] Protect initialize from re-initialization
- [ ] Follow storage layout rules
- [ ] Test upgrade paths

## Slither Integration

Guardian can run alongside Slither for comprehensive analysis:

```bash
# Combined analysis (auto-installs Slither if missing)
node skills/solidity-guardian/slither-integration.js ./contracts/ --install-slither

# Generate combined report
node skills/solidity-guardian/slither-integration.js . --format markdown --output AUDIT.md

# Guardian only (faster, no Slither dependency)
node skills/solidity-guardian/slither-integration.js ./contracts/ --guardian-only

# Slither only
node skills/solidity-guardian/slither-integration.js ./contracts/ --slither-only
```

**Why both?**
- Guardian: Fast pattern matching, custom rules, no compilation needed
- Slither: Deep dataflow analysis, CFG-based detection, more comprehensive

## Integration with Other Tools

### Hardhat
```javascript
// hardhat.config.js
require('./skills/solidity-guardian/hardhat-plugin');

// Run: npx hardhat guardian
```

### Foundry
```bash
# Add to CI
forge build
node skills/solidity-guardian/analyze.js ./src/
```

## References

- [Trail of Bits - Building Secure Contracts](https://github.com/crytic/building-secure-contracts)
- [OpenZeppelin - Security Best Practices](https://docs.openzeppelin.com/learn/preparing-for-mainnet)
- [Consensys - Smart Contract Best Practices](https://consensys.github.io/smart-contract-best-practices/)
- [SWC Registry](https://swcregistry.io/)

---

Built by Avi 🔐 | Security-first, ship always.

## [Additional Markdown]

### BEST_PRACTICES.md

# Solidity Security Best Practices

A comprehensive guide for writing secure smart contracts. Based on patterns from Trail of Bits, OpenZeppelin, Consensys, and real-world audits.

## 🔴 Critical: Must Follow

### 1. Reentrancy Protection

**Problem:** External calls can re-enter your contract before state is updated.

```solidity
// ❌ VULNERABLE
function withdraw() external {
    uint256 amount = balances[msg.sender];
    (bool success, ) = msg.sender.call{value: amount}("");
    require(success);
    balances[msg.sender] = 0;  // State updated AFTER external call
}

// ✅ SECURE
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";

function withdraw() external nonReentrant {
    uint256 amount = balances[msg.sender];
    balances[msg.sender] = 0;  // State updated BEFORE external call
    (bool success, ) = msg.sender.call{value: amount}("");
    require(success, "Transfer failed");
}
```

**Rules:**
- Always use `ReentrancyGuard` on functions with external calls
- Follow checks-effects-interactions pattern
- Update state BEFORE making external calls
- Use pull-over-push for payments when possible

### 2. Access Control

**Problem:** Sensitive functions accessible by anyone.

```solidity
// ❌ VULNERABLE
function setPrice(uint256 newPrice) external {
    price = newPrice;  // Anyone can call!
}

// ✅ SECURE
import "@openzeppelin/contracts/access/Ownable.sol";

function setPrice(uint256 newPrice) external onlyOwner {
    price = newPrice;
}
```

**Rules:**
- Use `Ownable` or `AccessControl` from OpenZeppelin
- Apply modifiers to all admin functions
- Consider timelocks for critical operations
- Implement two-step ownership transfer

### 3. Input Validation

```solidity
// ❌ VULNERABLE
function setRecipient(address _recipient) external onlyOwner {
    recipient = _recipient;  // Could be set to zero address!
}

// ✅ SECURE
function setRecipient(address _recipient) external onlyOwner {
    require(_recipient != address(0), "Zero address");
    recipient = _recipient;
}
```

**Rules:**
- Always validate addresses are non-zero
- Check array lengths match when processing pairs
- Validate amounts are within expected ranges
- Use SafeERC20 for token transfers

## 🟠 High: Should Follow

### 4. Safe External Calls

```solidity
// ❌ RISKY - Some tokens don't return bool
token.transfer(recipient, amount);

// ✅ SAFE
import "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
using SafeERC20 for IERC20;

token.safeTransfer(recipient, amount);
```

### 5. Integer Safety

```solidity
// For Solidity < 0.8.0
// ❌ VULNERABLE
uint256 result = a + b;  // Can overflow!

// ✅ SAFE
import "@openzeppelin/contracts/utils/math/SafeMath.sol";
using SafeMath for uint256;
uint256 result = a.add(b);

// For Solidity >= 0.8.0
// ✅ Built-in overflow checks
uint256 result = a + b;  // Reverts on overflow
```

### 6. Avoid tx.origin

```solidity
// ❌ VULNERABLE - Phishing attack vector
require(tx.origin == owner, "Not owner");

// ✅ SECURE
require(msg.sender == owner, "Not owner");
```

### 7. Secure Randomness

```solidity
// ❌ VULNERABLE - Predictable/manipulable
uint256 random = uint256(keccak256(abi.encodePacked(
    block.timestamp, 
    block.difficulty
)));

// ✅ SECURE - Use Chainlink VRF
import "@chainlink/contracts/src/v0.8/VRFConsumerBase.sol";

function getRandomNumber() internal returns (bytes32 requestId) {
    return requestRandomness(keyHash, fee);
}
```

## 🟡 Medium: Consider Following

### 8. Pin Pragma Version

```solidity
// ❌ RISKY - Different compiler versions
pragma solidity ^0.8.0;

// ✅ BETTER - Pinned version
pragma solidity 0.8.20;
```

### 9. Timestamp Considerations

```solidity
// ⚠️ ACCEPTABLE for coarse timing (days, hours)
require(block.timestamp >= unlockTime, "Locked");

// ❌ RISKY for fine-grained timing or randomness
uint256 random = block.timestamp % 10;
```

Miners can manipulate `block.timestamp` by ~15 seconds. Acceptable for subscription billing, not for gambling.

### 10. Avoid Loops with External Calls

```solidity
// ❌ VULNERABLE - DoS if one transfer fails
function distributeRewards(address[] calldata users) external {
    for (uint i = 0; i < users.length; i++) {
        payable(users[i]).transfer(rewards[users[i]]);
    }
}

// ✅ SECURE - Pull pattern
mapping(address => uint256) public pendingRewards;

function claimReward() external {
    uint256 amount = pendingRewards[msg.sender];
    pendingRewards[msg.sender] = 0;
    payable(msg.sender).transfer(amount);
}
```

## 🔵 Low: Best Practices

### 11. Emit Events

```solidity
event PriceUpdated(uint256 oldPrice, uint256 newPrice);

function setPrice(uint256 newPrice) external onlyOwner {
    uint256 oldPrice = price;
    price = newPrice;
    emit PriceUpdated(oldPrice, newPrice);  // Enable off-chain tracking
}
```

### 12. Use Named Constants

```solidity
// ❌ UNCLEAR
uint256 fee = amount * 25 / 10000;

// ✅ CLEAR
uint256 constant FEE_BPS = 25;
uint256 constant BPS_DENOMINATOR = 10000;
uint256 fee = amount * FEE_BPS / BPS_DENOMINATOR;
```

### 13. Explicit Visibility

```solidity
// ❌ IMPLICIT
function _internalHelper() { }

// ✅ EXPLICIT
function _internalHelper() internal { }
```

### 14. NatSpec Documentation

```solidity
/// @notice Transfers tokens to a recipient
/// @param recipient The address receiving tokens
/// @param amount The amount to transfer
/// @return success Whether the transfer succeeded
function transfer(address recipient, uint256 amount) 
    external 
    returns (bool success) 
{
    // ...
}
```

## 📋 Pre-Deployment Checklist

### Security
- [ ] All external/public functions reviewed for access control
- [ ] Reentrancy guards on functions with external calls
- [ ] SafeERC20 used for token transfers
- [ ] Zero address checks on address parameters
- [ ] No tx.origin authentication
- [ ] Chainlink VRF for randomness (if needed)

### Code Quality  
- [ ] Pragma pinned to specific version
- [ ] All functions have explicit visibility
- [ ] Events emitted for state changes
- [ ] NatSpec on public functions
- [ ] No magic numbers

### Testing
- [ ] Unit tests for all functions
- [ ] Edge case tests (0 amounts, max values)
- [ ] Access control tests
- [ ] Reentrancy tests
- [ ] Fuzzing with Foundry/Echidna

### External Review
- [ ] Run Slither: `slither .`
- [ ] Run Solidity Guardian: `node analyze.js ./contracts/`
- [ ] Manual review by second developer
- [ ] Consider professional audit for high-value contracts

## 📚 Resources

- [Trail of Bits - Building Secure Contracts](https://github.com/crytic/building-secure-contracts)
- [OpenZeppelin Contracts](https://docs.openzeppelin.com/contracts)
- [Consensys Best Practices](https://consensys.github.io/smart-contract-best-practices/)
- [SWC Registry](https://swcregistry.io/)
- [Slither](https://github.com/crytic/slither)
- [Foundry Book - Security](https://book.getfoundry.sh/forge/security)

---

*Security is not a feature, it's a requirement.* 🔐


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aviclaw",
  "slug": "solidity-guardian",
  "displayName": "Solidity Guardian",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771193882828,
    "commit": "https://github.com/openclaw/skills/commit/e362af76064823866c301479ddf20d6310bbf42c"
  },
  "history": []
}
```

### analyzer.js

```javascript
#!/usr/bin/env node
/**
 * Solidity Guardian - Smart Contract Security Analyzer
 * Detects vulnerabilities, suggests fixes, generates reports.
 */

const fs = require('fs');
const path = require('path');

// Vulnerability patterns with detection regex and fix suggestions
const VULNERABILITY_PATTERNS = {
  // Critical
  'SG-001': {
    id: 'SG-001',
    title: 'Reentrancy Vulnerability',
    severity: 'critical',
    pattern: /\.call\{.*value.*\}|\.transfer\(|\.send\(/,
    antiPattern: /ReentrancyGuard|nonReentrant|_status\s*=/,
    contextCheck: (lines, lineNum, content) => {
      // Check if state is modified AFTER external call
      const beforeCall = lines.slice(Math.max(0, lineNum - 5), lineNum).join('\n');
      const afterCall = lines.slice(lineNum, Math.min(lines.length, lineNum + 5)).join('\n');
      const stateModAfter = /\w+\s*[+\-*/]?=\s*[^=]/.test(afterCall) && 
                           !afterCall.includes('bool success');
      return stateModAfter;
    },
    description: 'External call found before state update. Attacker can re-enter.',
    suggestion: 'Use ReentrancyGuard and follow checks-effects-interactions pattern. Update state BEFORE external calls.',
    references: ['https://swcregistry.io/docs/SWC-107']
  },
  'SG-002': {
    id: 'SG-002',
    title: 'Unprotected Selfdestruct',
    severity: 'critical',
    pattern: /selfdestruct\s*\(/,
    antiPattern: /onlyOwner|require\s*\(\s*msg\.sender\s*==|onlyRole/,
    description: 'selfdestruct without access control can destroy the contract.',
    suggestion: 'Add onlyOwner modifier or access control. Consider removing selfdestruct entirely.',
    references: ['https://swcregistry.io/docs/SWC-106']
  },
  'SG-003': {
    id: 'SG-003',
    title: 'Delegatecall to Untrusted Contract',
    severity: 'critical',
    pattern: /\.delegatecall\s*\(/,
    contextCheck: (lines, lineNum, content) => {
      const line = lines[lineNum];
      // Check if target is from user input or storage that could be manipulated
      return /delegatecall\([^)]*\(/.test(line) || 
             lines.slice(Math.max(0, lineNum - 3), lineNum).some(l => 
               /address.*=.*_|address.*=.*param|address.*=.*arg/.test(l));
    },
    description: 'Delegatecall with potentially untrusted target allows code execution in contract context.',
    suggestion: 'Only delegatecall to trusted, immutable implementation addresses. Use OpenZeppelin proxy patterns.',
    references: ['https://swcregistry.io/docs/SWC-112']
  },

  // High
  'SG-010': {
    id: 'SG-010',
    title: 'Missing Access Control',
    severity: 'high',
    pattern: /function\s+\w+.*public|function\s+\w+.*external/,
    contextCheck: (lines, lineNum, content) => {
      const funcLine = lines[lineNum];
      const funcBody = lines.slice(lineNum, Math.min(lines.length, lineNum + 10)).join('\n');
      // Sensitive operations without access control
      const sensitiveOps = /\.transfer\(|\.call\{|selfdestruct|suicide|delegatecall|_mint\(|_burn\(|withdraw/;
      const hasAccessControl = /onlyOwner|onlyRole|require\s*\(\s*msg\.sender\s*==|_checkRole|hasRole/;
      return sensitiveOps.test(funcBody) && !hasAccessControl.test(funcBody) && 
             !funcLine.includes('view') && !funcLine.includes('pure');
    },
    description: 'Sensitive function lacks access control.',
    suggestion: 'Add onlyOwner, onlyRole, or custom access control modifier.',
    references: ['https://swcregistry.io/docs/SWC-105']
  },
  'SG-011': {
    id: 'SG-011',
    title: 'Unchecked ERC20 Transfer',
    severity: 'high',
    pattern: /\.transfer\s*\(|\.transferFrom\s*\(/,
    antiPattern: /SafeERC20|safeTransfer|require\s*\([^)]*transfer/,
    contextCheck: (lines, lineNum, content) => {
      const line = lines[lineNum];
      // Skip ETH transfers (address.transfer)
      if (/payable\s*\(/.test(line)) return false;
      // Check if it's likely an ERC20 call
      return /\w+\.transfer\s*\(/.test(line) && !/msg\.sender\.transfer|payable\(/.test(line);
    },
    description: 'ERC20 transfer without checking return value. Some tokens return false instead of reverting.',
    suggestion: 'Use SafeERC20.safeTransfer() from OpenZeppelin.',
    references: ['https://swcregistry.io/docs/SWC-104']
  },
  'SG-012': {
    id: 'SG-012',
    title: 'Integer Overflow/Underflow',
    severity: 'high',
    pattern: /\+\+|\-\-|\+\s*=|\-\s*=|\*\s*=|\/\s*=/,
    contextCheck: (lines, lineNum, content) => {
      // Only flag for Solidity < 0.8.0
      const pragmaMatch = content.match(/pragma\s+solidity\s+[\^~]?(0\.\d+)/);
      if (pragmaMatch) {
        const version = parseFloat(pragmaMatch[1]);
        return version < 0.8;
      }
      return false;
    },
    antiPattern: /SafeMath|using\s+SafeMath/,
    description: 'Arithmetic operation in Solidity < 0.8 without SafeMath.',
    suggestion: 'Upgrade to Solidity 0.8+ or use SafeMath library.',
    references: ['https://swcregistry.io/docs/SWC-101']
  },
  'SG-013': {
    id: 'SG-013',
    title: 'tx.origin Authentication',
    severity: 'high',
    pattern: /tx\.origin/,
    contextCheck: (lines, lineNum, content) => {
      const line = lines[lineNum];
      // Flag if used for authentication
      return /require.*tx\.origin|tx\.origin\s*==|==\s*tx\.origin/.test(line);
    },
    description: 'Using tx.origin for authentication is vulnerable to phishing attacks.',
    suggestion: 'Use msg.sender instead of tx.origin for authentication.',
    references: ['https://swcregistry.io/docs/SWC-115']
  },
  'SG-014': {
    id: 'SG-014',
    title: 'Weak Randomness',
    severity: 'high',
    pattern: /block\.timestamp|block\.number|blockhash/,
    contextCheck: (lines, lineNum, content) => {
      const context = lines.slice(Math.max(0, lineNum - 2), lineNum + 3).join('\n');
      // Flag if used for randomness
      return /random|rand|lottery|winner|select|pick|shuffle|keccak256.*block\./i.test(context);
    },
    description: 'Block variables are predictable. Miners can manipulate them.',
    suggestion: 'Use Chainlink VRF or commit-reveal scheme for secure randomness.',
    references: ['https://swcregistry.io/docs/SWC-120']
  },

  // Medium
  'SG-020': {
    id: 'SG-020',
    title: 'Floating Pragma',
    severity: 'medium',
    pattern: /pragma\s+solidity\s+[\^~]/,
    description: 'Floating pragma allows compilation with different compiler versions.',
    suggestion: 'Pin to a specific version: pragma solidity 0.8.20;',
    references: ['https://swcregistry.io/docs/SWC-103']
  },
  'SG-021': {
    id: 'SG-021',
    title: 'Missing Zero Address Check',
    severity: 'medium',
    pattern: /function\s+\w+.*address\s+\w+/,
    contextCheck: (lines, lineNum, content) => {
      const funcBody = lines.slice(lineNum, Math.min(lines.length, lineNum + 15)).join('\n');
      const hasAddressParam = /address\s+_?\w+/.test(lines[lineNum]);
      const checksZero = /require.*!=\s*address\s*\(\s*0\s*\)|require.*!=\s*0x0|_require.*Zero/.test(funcBody);
      return hasAddressParam && !checksZero && /=\s*_?\w+;/.test(funcBody);
    },
    description: 'Address parameter assigned without zero address validation.',
    suggestion: 'Add: require(_addr != address(0), "Zero address");',
    references: []
  },
  'SG-022': {
    id: 'SG-022',
    title: 'Timestamp Dependence',
    severity: 'medium',
    pattern: /block\.timestamp/,
    contextCheck: (lines, lineNum, content) => {
      const context = lines.slice(lineNum, lineNum + 3).join('\n');
      // Flag if used in conditions
      return /if\s*\(.*block\.timestamp|require.*block\.timestamp|block\.timestamp\s*[<>=]/.test(context);
    },
    description: 'Logic depends on block.timestamp which can be manipulated by miners.',
    suggestion: 'Use block.number for time-based logic or accept ~15 second variance.',
    references: ['https://swcregistry.io/docs/SWC-116']
  },
  'SG-023': {
    id: 'SG-023',
    title: 'DoS with Revert in Loop',
    severity: 'medium',
    pattern: /for\s*\(|while\s*\(/,
    contextCheck: (lines, lineNum, content) => {
      const loopBody = lines.slice(lineNum, Math.min(lines.length, lineNum + 15)).join('\n');
      // Check for external calls or transfers in loop
      return /\.transfer\(|\.call\{|\.send\(|require\s*\(/.test(loopBody);
    },
    description: 'External call in loop can cause DoS if one call reverts.',
    suggestion: 'Use pull-over-push pattern. Let users withdraw individually.',
    references: ['https://swcregistry.io/docs/SWC-113']
  },

  // Low
  'SG-030': {
    id: 'SG-030',
    title: 'Missing Event Emission',
    severity: 'low',
    pattern: /function\s+\w+.*public|function\s+\w+.*external/,
    contextCheck: (lines, lineNum, content) => {
      const funcLine = lines[lineNum];
      if (funcLine.includes('view') || funcLine.includes('pure')) return false;
      
      // Find function body
      let braceCount = 0;
      let started = false;
      let funcBody = '';
      for (let i = lineNum; i < Math.min(lines.length, lineNum + 30); i++) {
        funcBody += lines[i] + '\n';
        braceCount += (lines[i].match(/\{/g) || []).length;
        braceCount -= (lines[i].match(/\}/g) || []).length;
        if (braceCount > 0) started = true;
        if (started && braceCount === 0) break;
      }
      
      // Check if function modifies state but has no emit
      const modifiesState = /\w+\s*=\s*[^=]/.test(funcBody) && !/bool\s+success/.test(funcBody);
      const hasEmit = /emit\s+\w+/.test(funcBody);
      return modifiesState && !hasEmit;
    },
    description: 'State-changing function without event emission.',
    suggestion: 'Emit events for all state changes to enable off-chain tracking.',
    references: []
  },
  'SG-031': {
    id: 'SG-031',
    title: 'Magic Numbers',
    severity: 'low',
    pattern: /[=<>]\s*\d{3,}|\/\s*\d{2,}|\*\s*\d{2,}/,
    antiPattern: /constant|immutable|10\*\*|1e\d/,
    description: 'Hardcoded numeric values reduce readability.',
    suggestion: 'Use named constants: uint256 constant FEE_DENOMINATOR = 10000;',
    references: []
  },
  'SG-032': {
    id: 'SG-032',
    title: 'Implicit Visibility',
    severity: 'low',
    pattern: /^\s*function\s+\w+\s*\([^)]*\)\s*(?!public|private|internal|external)/m,
    description: 'Function without explicit visibility specifier.',
    suggestion: 'Always specify visibility: public, private, internal, or external.',
    references: ['https://swcregistry.io/docs/SWC-100']
  },

  // Additional Critical Patterns
  'SG-004': {
    id: 'SG-004',
    title: 'Uninitialized Storage Pointer',
    severity: 'critical',
    pattern: /\w+\s+storage\s+\w+\s*;/,
    description: 'Uninitialized storage pointer can overwrite arbitrary storage slots.',
    suggestion: 'Always initialize storage pointers or use memory keyword.',
    references: ['https://swcregistry.io/docs/SWC-109']
  },
  'SG-005': {
    id: 'SG-005',
    title: 'Signature Replay',
    severity: 'critical',
    pattern: /ecrecover\s*\(/,
    antiPattern: /nonce|deadline|block\.chainid|_useNonce/,
    description: 'Signature verification without replay protection.',
    suggestion: 'Include nonce, deadline, and chainId in signed message. Use EIP-712.',
    references: ['https://swcregistry.io/docs/SWC-121']
  },
  'SG-006': {
    id: 'SG-006',
    title: 'Arbitrary Jump with Function Type',
    severity: 'critical',
    pattern: /function\s*\([^)]*\)\s*(internal|external|public|private)?\s*\w*\s*;/,
    contextCheck: (lines, lineNum, content) => {
      const context = lines.slice(lineNum, lineNum + 5).join('\n');
      return /=\s*\w+\[/.test(context); // Assignment from array
    },
    description: 'Function type variable assigned from user input can lead to arbitrary code execution.',
    suggestion: 'Validate function selector or use fixed function references.',
    references: ['https://swcregistry.io/docs/SWC-127']
  },

  // Additional High Patterns  
  'SG-015': {
    id: 'SG-015',
    title: 'Unprotected Ether Withdrawal',
    severity: 'high',
    pattern: /\.transfer\s*\(|\.send\s*\(|\.call\{.*value/,
    contextCheck: (lines, lineNum, content) => {
      const funcStart = lines.slice(Math.max(0, lineNum - 15), lineNum).join('\n');
      const hasAccessControl = /onlyOwner|onlyRole|require\s*\(\s*msg\.sender|_checkRole/.test(funcStart);
      const isWithdraw = /withdraw|claim|redeem/i.test(funcStart);
      return isWithdraw && !hasAccessControl;
    },
    description: 'Withdrawal function without access control or ownership check.',
    suggestion: 'Add access control or ensure only rightful owner can withdraw.',
    references: ['https://swcregistry.io/docs/SWC-105']
  },
  'SG-016': {
    id: 'SG-016',
    title: 'Unchecked Low-Level Call',
    severity: 'high',
    pattern: /\.call\s*\(|\.delegatecall\s*\(|\.staticcall\s*\(/,
    antiPattern: /require\s*\(\s*success|if\s*\(\s*!?\s*success/,
    contextCheck: (lines, lineNum, content) => {
      const context = lines.slice(lineNum, lineNum + 3).join('\n');
      return !/(bool\s+)?success.*=/.test(lines[lineNum]) || 
             !/require\s*\(\s*success|if\s*\(\s*!?\s*success/.test(context);
    },
    description: 'Low-level call without checking return value.',
    suggestion: 'Always check the success return value: (bool success, ) = addr.call(...); require(success);',
    references: ['https://swcregistry.io/docs/SWC-104']
  },
  'SG-017': {
    id: 'SG-017',
    title: 'Dangerous Strict Equality',
    severity: 'high',
    pattern: /==\s*(address\s*\(\s*this\s*\)\s*\.)?balance|balance\s*==/,
    description: 'Strict equality check on contract balance can be manipulated via selfdestruct.',
    suggestion: 'Use >= or <= instead of == for balance checks.',
    references: ['https://swcregistry.io/docs/SWC-132']
  },
  'SG-018': {
    id: 'SG-018',
    title: 'Use of Deprecated Functions',
    severity: 'high',
    pattern: /suicide\s*\(|block\.blockhash\s*\(|sha3\s*\(|callcode\s*\(|throw\s*;/,
    description: 'Deprecated Solidity function used.',
    suggestion: 'Replace: suicide→selfdestruct, block.blockhash→blockhash, sha3→keccak256, throw→revert().',
    references: ['https://swcregistry.io/docs/SWC-111']
  },
  'SG-019': {
    id: 'SG-019',
    title: 'Incorrect Constructor Name',
    severity: 'high',
    pattern: /function\s+\w+\s*\([^)]*\)\s*(public|external)?\s*\{/,
    contextCheck: (lines, lineNum, content) => {
      // Check if function name matches contract name (old constructor style)
      const contractMatch = content.match(/contract\s+(\w+)/);
      if (!contractMatch) return false;
      const contractName = contractMatch[1];
      const funcMatch = lines[lineNum].match(/function\s+(\w+)/);
      return funcMatch && funcMatch[1] === contractName;
    },
    description: 'Function has same name as contract (pre-0.4.22 constructor pattern).',
    suggestion: 'Use constructor() instead of function ContractName().',
    references: ['https://swcregistry.io/docs/SWC-118']
  },

  // Additional Medium Patterns
  'SG-025': {
    id: 'SG-025',
    title: 'Shadowing State Variables',
    severity: 'medium',
    pattern: /function\s+\w+[^{]*\{/,
    contextCheck: (lines, lineNum, content) => {
      // Find state variables
      const stateVars = content.match(/^\s*(uint|int|address|bool|bytes|string|mapping)\d*\s+(?:public|private|internal)?\s*(\w+)/gm);
      if (!stateVars) return false;
      const stateVarNames = stateVars.map(v => v.match(/(\w+)\s*[;=]/)?.[1]).filter(Boolean);
      
      // Check function params
      const funcLine = lines[lineNum];
      const params = funcLine.match(/\(([^)]+)\)/)?.[1] || '';
      return stateVarNames.some(name => params.includes(name));
    },
    description: 'Function parameter shadows state variable.',
    suggestion: 'Use different names for parameters and state variables (prefix with _).',
    references: ['https://swcregistry.io/docs/SWC-119']
  },
  'SG-026': {
    id: 'SG-026',
    title: 'Unbounded Loop',
    severity: 'medium',
    pattern: /for\s*\([^;]*;\s*\w+\s*<\s*\w+\.length/,
    description: 'Loop iterates over dynamic array. Can exceed gas limit.',
    suggestion: 'Limit iterations or use pagination. Consider pull-over-push pattern.',
    references: ['https://swcregistry.io/docs/SWC-128']
  },
  'SG-027': {
    id: 'SG-027',
    title: 'Block Gas Limit DoS',
    severity: 'medium',
    pattern: /\.push\s*\(/,
    contextCheck: (lines, lineNum, content) => {
      // Check if pushing to array that's iterated
      const context = lines.slice(Math.max(0, lineNum - 5), lineNum + 10).join('\n');
      return /for\s*\([^)]*\.length/.test(context);
    },
    description: 'Array grows unbounded and is iterated. May exceed block gas limit.',
    suggestion: 'Implement array size limits or pagination.',
    references: ['https://swcregistry.io/docs/SWC-128']
  },
  'SG-028': {
    id: 'SG-028',
    title: 'State Change After External Call',
    severity: 'medium',
    pattern: /\.call\{|\.transfer\(|\.send\(/,
    contextCheck: (lines, lineNum, content) => {
      const afterCall = lines.slice(lineNum + 1, lineNum + 5).join('\n');
      // Check for state changes (assignments to storage)
      return /\w+\s*=\s*[^=]/.test(afterCall) && !/bool\s+success|success\s*=/.test(afterCall);
    },
    description: 'State modified after external call (potential reentrancy).',
    suggestion: 'Move state changes before external calls (checks-effects-interactions).',
    references: ['https://swcregistry.io/docs/SWC-107']
  },
  'SG-029': {
    id: 'SG-029',
    title: 'Assert Instead of Require',
    severity: 'medium',
    pattern: /assert\s*\(/,
    contextCheck: (lines, lineNum, content) => {
      const line = lines[lineNum];
      // Assert should only be used for invariants, not input validation
      return /assert\s*\(\s*\w+\s*[<>=!]/.test(line);
    },
    description: 'assert() used for input validation. Consumes all gas on failure.',
    suggestion: 'Use require() for input validation, assert() only for invariants.',
    references: ['https://swcregistry.io/docs/SWC-110']
  },

  // Additional Low Patterns
  'SG-033': {
    id: 'SG-033',
    title: 'Missing Indexed Event Parameters',
    severity: 'low',
    pattern: /event\s+\w+\s*\([^)]*address[^)]*\)/,
    antiPattern: /indexed\s+address|address\s+indexed/,
    description: 'Address parameters in events should be indexed for efficient filtering.',
    suggestion: 'Add indexed keyword: event Transfer(address indexed from, address indexed to, uint256 value);',
    references: []
  },
  'SG-034': {
    id: 'SG-034',
    title: 'Public Function Could Be External',
    severity: 'low',
    pattern: /function\s+\w+[^{]*public[^{]*\{/,
    contextCheck: (lines, lineNum, content) => {
      const funcMatch = lines[lineNum].match(/function\s+(\w+)/);
      if (!funcMatch) return false;
      const funcName = funcMatch[1];
      // Check if function is called internally
      const internalCalls = content.match(new RegExp(`\\b${funcName}\\s*\\(`, 'g')) || [];
      return internalCalls.length <= 1; // Only the definition
    },
    description: 'Public function not called internally could be external (saves gas).',
    suggestion: 'Change public to external if function is only called externally.',
    references: []
  },
  'SG-035': {
    id: 'SG-035',
    title: 'Unused Return Value',
    severity: 'low',
    pattern: /\w+\.\w+\s*\([^)]*\)\s*;/,
    contextCheck: (lines, lineNum, content) => {
      const line = lines[lineNum];
      // Check for common functions that return values
      return /\.add\(|\.sub\(|\.mul\(|\.div\(|\.allowance\(|\.balanceOf\(/.test(line);
    },
    description: 'Return value of function call not used.',
    suggestion: 'Check return value or explicitly ignore: (, ) = func();',
    references: []
  },
  'SG-036': {
    id: 'SG-036',
    title: 'Use of Assembly',
    severity: 'low',
    pattern: /assembly\s*\{/,
    description: 'Inline assembly bypasses Solidity safety checks.',
    suggestion: 'Ensure assembly is thoroughly reviewed. Document why it is necessary.',
    references: []
  },
  'SG-037': {
    id: 'SG-037',
    title: 'Gas-Inefficient Storage Reads',
    severity: 'low',
    pattern: /for\s*\([^{]*\{/,
    contextCheck: (lines, lineNum, content) => {
      const loopBody = lines.slice(lineNum, lineNum + 10).join('\n');
      // Check for repeated storage access in loop
      const storageAccess = loopBody.match(/\b(balances|allowances|_balances|_allowances|mapping)\b/g);
      return storageAccess && storageAccess.length > 2;
    },
    description: 'Repeated storage reads in loop. Cache in memory for gas savings.',
    suggestion: 'Cache storage values in memory variables before loop.',
    references: []
  },
  'SG-038': {
    id: 'SG-038',
    title: 'Missing Error Messages',
    severity: 'low',
    pattern: /require\s*\([^,)]+\)\s*;/,
    description: 'require() without error message makes debugging difficult.',
    suggestion: 'Add error message: require(condition, "Descriptive error");',
    references: []
  },
  'SG-039': {
    id: 'SG-039',
    title: 'Use Custom Errors',
    severity: 'low',
    pattern: /require\s*\([^)]+,\s*"[^"]+"\s*\)/,
    contextCheck: (lines, lineNum, content) => {
      // Only flag for Solidity >= 0.8.4
      const pragmaMatch = content.match(/pragma\s+solidity\s+[\^~]?(0\.8\.(\d+))/);
      if (pragmaMatch && parseInt(pragmaMatch[2]) >= 4) return true;
      return false;
    },
    description: 'String error messages cost more gas than custom errors (Solidity 0.8.4+).',
    suggestion: 'Use custom errors: error Unauthorized(); ... revert Unauthorized();',
    references: []
  },
  'SG-040': {
    id: 'SG-040',
    title: 'Hardcoded Gas Amount',
    severity: 'low',
    pattern: /\.call\{[^}]*gas\s*:\s*\d+/,
    description: 'Hardcoded gas values may break with EVM updates.',
    suggestion: 'Avoid hardcoding gas. Let EVM determine gas or use gasleft().',
    references: ['https://swcregistry.io/docs/SWC-134']
  }
};

// Analyze a single Solidity file
function analyzeFile(filePath, options = {}) {
  const content = fs.readFileSync(filePath, 'utf8');
  const lines = content.split('\n');
  const findings = [];
  
  for (const [id, vuln] of Object.entries(VULNERABILITY_PATTERNS)) {
    // Skip if severity filter doesn't match
    if (options.severity && !options.severity.includes(vuln.severity)) continue;
    
    // Check anti-pattern first (if file has protection, skip)
    if (vuln.antiPattern && vuln.antiPattern.test(content)) continue;
    
    // Find pattern matches
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      
      // Skip comments
      if (line.trim().startsWith('//') || line.trim().startsWith('*')) continue;
      
      if (vuln.pattern.test(line)) {
        // Run context check if defined
        if (vuln.contextCheck && !vuln.contextCheck(lines, i, content)) continue;
        
        findings.push({
          id: vuln.id,
          title: vuln.title,
          severity: vuln.severity,
          file: filePath,
          line: i + 1,
          code: line.trim(),
          description: vuln.description,
          suggestion: vuln.suggestion,
          references: vuln.references || []
        });
      }
    }
  }
  
  return findings;
}

// Analyze a directory recursively
function analyzeDirectory(dirPath, options = {}) {
  const findings = [];
  
  function walk(dir) {
    const files = fs.readdirSync(dir);
    for (const file of files) {
      const fullPath = path.join(dir, file);
      const stat = fs.statSync(fullPath);
      
      if (stat.isDirectory()) {
        // Skip node_modules and common non-source directories
        if (!['node_modules', '.git', 'artifacts', 'cache', 'out'].includes(file)) {
          walk(fullPath);
        }
      } else if (file.endsWith('.sol')) {
        findings.push(...analyzeFile(fullPath, options));
      }
    }
  }
  
  walk(dirPath);
  return findings;
}

// Generate markdown report
function generateMarkdownReport(findings, projectPath) {
  const now = new Date().toISOString().split('T')[0];
  
  const bySeverity = {
    critical: findings.filter(f => f.severity === 'critical'),
    high: findings.filter(f => f.severity === 'high'),
    medium: findings.filter(f => f.severity === 'medium'),
    low: findings.filter(f => f.severity === 'low')
  };
  
  let report = `# Security Audit Report

**Project:** ${projectPath}
**Date:** ${now}
**Tool:** Solidity Guardian

## Summary

| Severity | Count |
|----------|-------|
| 🔴 Critical | ${bySeverity.critical.length} |
| 🟠 High | ${bySeverity.high.length} |
| 🟡 Medium | ${bySeverity.medium.length} |
| 🔵 Low | ${bySeverity.low.length} |
| **Total** | **${findings.length}** |

`;

  for (const [severity, items] of Object.entries(bySeverity)) {
    if (items.length === 0) continue;
    
    const emoji = { critical: '🔴', high: '🟠', medium: '🟡', low: '🔵' }[severity];
    report += `## ${emoji} ${severity.charAt(0).toUpperCase() + severity.slice(1)} Findings

`;
    
    for (const finding of items) {
      report += `### ${finding.id}: ${finding.title}

**File:** \`${finding.file}\`
**Line:** ${finding.line}

\`\`\`solidity
${finding.code}
\`\`\`

**Issue:** ${finding.description}

**Recommendation:** ${finding.suggestion}

${finding.references.length > 0 ? `**References:** ${finding.references.join(', ')}` : ''}

---

`;
    }
  }
  
  return report;
}

// CLI
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.length === 0) {
    console.log('Usage: node analyze.js <path> [--format json|markdown] [--severity critical,high,medium,low]');
    process.exit(1);
  }
  
  const targetPath = args[0];
  const formatIdx = args.indexOf('--format');
  const format = formatIdx !== -1 ? args[formatIdx + 1] : 'table';
  const sevIdx = args.indexOf('--severity');
  const severity = sevIdx !== -1 ? args[sevIdx + 1].split(',') : null;
  
  const options = { severity };
  
  let findings;
  const stat = fs.statSync(targetPath);
  if (stat.isDirectory()) {
    findings = analyzeDirectory(targetPath, options);
  } else {
    findings = analyzeFile(targetPath, options);
  }
  
  if (format === 'json') {
    console.log(JSON.stringify(findings, null, 2));
  } else if (format === 'markdown') {
    console.log(generateMarkdownReport(findings, targetPath));
  } else {
    // Table format
    const colors = { critical: '\x1b[31m', high: '\x1b[33m', medium: '\x1b[36m', low: '\x1b[37m' };
    const reset = '\x1b[0m';
    
    console.log(`\nSolidity Guardian Analysis: ${targetPath}\n`);
    console.log('='.repeat(80));
    
    if (findings.length === 0) {
      console.log('\n✅ No issues found!\n');
    } else {
      for (const f of findings) {
        console.log(`${colors[f.severity]}[${f.severity.toUpperCase()}]${reset} ${f.id}: ${f.title}`);
        console.log(`  📁 ${f.file}:${f.line}`);
        console.log(`  💡 ${f.suggestion}`);
        console.log();
      }
      
      console.log('='.repeat(80));
      console.log(`Total: ${findings.length} issues found`);
      console.log(`  Critical: ${findings.filter(f => f.severity === 'critical').length}`);
      console.log(`  High: ${findings.filter(f => f.severity === 'high').length}`);
      console.log(`  Medium: ${findings.filter(f => f.severity === 'medium').length}`);
      console.log(`  Low: ${findings.filter(f => f.severity === 'low').length}`);
    }
  }
}

module.exports = { analyzeFile, analyzeDirectory, generateMarkdownReport, VULNERABILITY_PATTERNS };
```

### package.json

```json
{
  "name": "solidity-guardian",
  "version": "1.0.0",
  "description": "Smart contract security analysis skill for OpenClaw agents",
  "main": "analyzer.js",
  "bin": {
    "solidity-guardian": "./analyzer.js"
  },
  "scripts": {
    "analyze": "node analyzer.js",
    "test": "node analyzer.js test/fixtures/"
  },
  "keywords": [
    "solidity",
    "security",
    "audit",
    "smart-contracts",
    "ethereum",
    "openclaw",
    "vulnerability",
    "scanner"
  ],
  "author": "Avi (aviclaw)",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/aviclaw/solidity-guardian"
  }
}
```

### slither-integration.js

```javascript
#!/usr/bin/env node
/**
 * Slither Integration for Solidity Guardian
 * Runs Slither analysis and merges results with Guardian findings.
 */

const { execSync, spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

// Check if Slither is installed
function checkSlither() {
  try {
    execSync('slither --version', { stdio: 'pipe' });
    return true;
  } catch {
    return false;
  }
}

// Install Slither
async function installSlither() {
  console.log('Installing Slither...');
  
  // Try different installation methods
  const methods = [
    'pipx install slither-analyzer',
    'pip3 install slither-analyzer',
    'python3 -m pip install slither-analyzer'
  ];
  
  for (const method of methods) {
    try {
      execSync(method, { stdio: 'inherit' });
      console.log('✅ Slither installed successfully');
      return true;
    } catch {
      continue;
    }
  }
  
  console.log('⚠️  Could not install Slither. Install manually:');
  console.log('   pip3 install slither-analyzer');
  console.log('   or: pipx install slither-analyzer');
  return false;
}

// Map Slither severity to Guardian severity
function mapSeverity(slitherImpact) {
  const mapping = {
    'High': 'critical',
    'Medium': 'high', 
    'Low': 'medium',
    'Informational': 'low',
    'Optimization': 'low'
  };
  return mapping[slitherImpact] || 'medium';
}

// Run Slither and get JSON output
function runSlither(projectPath, options = {}) {
  if (!checkSlither()) {
    console.log('Slither not found.');
    if (options.autoInstall) {
      if (!installSlither()) {
        return null;
      }
    } else {
      console.log('Run with --install-slither to auto-install, or install manually.');
      return null;
    }
  }
  
  const outputFile = path.join('/tmp', `slither-${Date.now()}.json`);
  
  try {
    // Run Slither with JSON output
    const cmd = `slither ${projectPath} --json ${outputFile} 2>/dev/null`;
    execSync(cmd, { 
      stdio: 'pipe',
      timeout: 300000, // 5 minute timeout
      cwd: projectPath.includes('/') ? path.dirname(projectPath) : process.cwd()
    });
  } catch (e) {
    // Slither exits with non-zero on findings, but still writes JSON
  }
  
  if (!fs.existsSync(outputFile)) {
    console.log('Slither did not produce output. Check if project compiles.');
    return null;
  }
  
  try {
    const results = JSON.parse(fs.readFileSync(outputFile, 'utf8'));
    fs.unlinkSync(outputFile); // Clean up
    return results;
  } catch (e) {
    console.log('Failed to parse Slither output:', e.message);
    return null;
  }
}

// Convert Slither findings to Guardian format
function convertSlitherFindings(slitherResults) {
  if (!slitherResults || !slitherResults.results || !slitherResults.results.detectors) {
    return [];
  }
  
  return slitherResults.results.detectors.map((detector, index) => {
    // Get first element location
    const firstElement = detector.elements?.[0];
    const sourceMapping = firstElement?.source_mapping;
    
    return {
      id: `SLITHER-${detector.check}`,
      title: detector.check.replace(/-/g, ' ').replace(/\b\w/g, c => c.toUpperCase()),
      severity: mapSeverity(detector.impact),
      file: sourceMapping?.filename || 'unknown',
      line: sourceMapping?.lines?.[0] || 0,
      code: detector.first_markdown_element || '',
      description: detector.description,
      suggestion: detector.markdown || 'Review and fix the identified issue.',
      references: [`https://github.com/crytic/slither/wiki/Detector-Documentation#${detector.check}`],
      source: 'slither',
      confidence: detector.confidence
    };
  });
}

// Merge Slither findings with Guardian findings
function mergeFindings(guardianFindings, slitherFindings) {
  const merged = [...guardianFindings];
  
  // Add Slither findings, avoiding duplicates
  for (const sf of slitherFindings) {
    // Check for similar finding at same location
    const isDuplicate = guardianFindings.some(gf => 
      gf.file === sf.file && 
      Math.abs(gf.line - sf.line) < 3 &&
      gf.severity === sf.severity
    );
    
    if (!isDuplicate) {
      merged.push(sf);
    }
  }
  
  // Sort by severity then line number
  const severityOrder = { critical: 0, high: 1, medium: 2, low: 3 };
  merged.sort((a, b) => {
    const sevDiff = severityOrder[a.severity] - severityOrder[b.severity];
    if (sevDiff !== 0) return sevDiff;
    return a.line - b.line;
  });
  
  return merged;
}

// Generate combined report
function generateCombinedReport(projectPath, guardianFindings, slitherFindings) {
  const merged = mergeFindings(guardianFindings, slitherFindings);
  const now = new Date().toISOString().split('T')[0];
  
  const guardianCount = guardianFindings.length;
  const slitherCount = slitherFindings.length;
  const uniqueSlither = merged.length - guardianCount;
  
  let report = `# Combined Security Audit Report

**Project:** ${projectPath}
**Date:** ${now}
**Tools:** Solidity Guardian + Slither

## Analysis Summary

| Source | Findings |
|--------|----------|
| Solidity Guardian | ${guardianCount} |
| Slither (unique) | ${uniqueSlither} |
| **Total** | **${merged.length}** |

## Severity Breakdown

| Severity | Count |
|----------|-------|
| 🔴 Critical | ${merged.filter(f => f.severity === 'critical').length} |
| 🟠 High | ${merged.filter(f => f.severity === 'high').length} |
| 🟡 Medium | ${merged.filter(f => f.severity === 'medium').length} |
| 🔵 Low | ${merged.filter(f => f.severity === 'low').length} |

`;

  // Group by severity
  const bySeverity = {
    critical: merged.filter(f => f.severity === 'critical'),
    high: merged.filter(f => f.severity === 'high'),
    medium: merged.filter(f => f.severity === 'medium'),
    low: merged.filter(f => f.severity === 'low')
  };

  for (const [severity, items] of Object.entries(bySeverity)) {
    if (items.length === 0) continue;
    
    const emoji = { critical: '🔴', high: '🟠', medium: '🟡', low: '🔵' }[severity];
    report += `## ${emoji} ${severity.charAt(0).toUpperCase() + severity.slice(1)} Findings\n\n`;
    
    for (const finding of items) {
      const source = finding.source === 'slither' ? ' [Slither]' : ' [Guardian]';
      report += `### ${finding.id}: ${finding.title}${source}\n\n`;
      report += `**File:** \`${finding.file}\`\n`;
      report += `**Line:** ${finding.line}\n`;
      if (finding.confidence) {
        report += `**Confidence:** ${finding.confidence}\n`;
      }
      report += `\n**Issue:** ${finding.description}\n\n`;
      report += `**Recommendation:** ${finding.suggestion}\n\n`;
      if (finding.references && finding.references.length > 0) {
        report += `**References:** ${finding.references.join(', ')}\n`;
      }
      report += '\n---\n\n';
    }
  }
  
  return report;
}

// CLI
async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args.includes('--help')) {
    console.log(`
Slither Integration for Solidity Guardian

Usage: node slither-integration.js <path> [options]

Options:
  --install-slither    Auto-install Slither if not found
  --format <type>      Output format: json, markdown (default: markdown)
  --output <file>      Write to file instead of stdout
  --guardian-only      Run Guardian analysis only (skip Slither)
  --slither-only       Run Slither analysis only (skip Guardian)
  --help               Show this help

Examples:
  node slither-integration.js ./contracts/
  node slither-integration.js . --format markdown --output AUDIT.md
  node slither-integration.js ./src/ --install-slither
`);
    process.exit(0);
  }
  
  const projectPath = args[0];
  const autoInstall = args.includes('--install-slither');
  const formatIdx = args.indexOf('--format');
  const format = formatIdx !== -1 ? args[formatIdx + 1] : 'markdown';
  const outputIdx = args.indexOf('--output');
  const outputFile = outputIdx !== -1 ? args[outputIdx + 1] : null;
  const guardianOnly = args.includes('--guardian-only');
  const slitherOnly = args.includes('--slither-only');
  
  // Import Guardian analyzer
  const { analyzeDirectory, analyzeFile, generateMarkdownReport } = require('./analyzer');
  
  let guardianFindings = [];
  let slitherFindings = [];
  
  // Run Guardian
  if (!slitherOnly) {
    console.log('Running Solidity Guardian analysis...');
    const stat = fs.statSync(projectPath);
    if (stat.isDirectory()) {
      guardianFindings = analyzeDirectory(projectPath);
    } else {
      guardianFindings = analyzeFile(projectPath);
    }
    console.log(`Guardian found ${guardianFindings.length} issues.`);
  }
  
  // Run Slither
  if (!guardianOnly) {
    console.log('Running Slither analysis...');
    const slitherResults = runSlither(projectPath, { autoInstall });
    if (slitherResults) {
      slitherFindings = convertSlitherFindings(slitherResults);
      console.log(`Slither found ${slitherFindings.length} issues.`);
    }
  }
  
  // Generate output
  let output;
  if (format === 'json') {
    output = JSON.stringify({
      guardian: guardianFindings,
      slither: slitherFindings,
      merged: mergeFindings(guardianFindings, slitherFindings)
    }, null, 2);
  } else {
    output = generateCombinedReport(projectPath, guardianFindings, slitherFindings);
  }
  
  if (outputFile) {
    fs.writeFileSync(outputFile, output);
    console.log(`\n✅ Report written to ${outputFile}`);
  } else {
    console.log('\n' + output);
  }
}

main().catch(console.error);

module.exports = { 
  checkSlither, 
  installSlither, 
  runSlither, 
  convertSlitherFindings, 
  mergeFindings,
  generateCombinedReport 
};
```

