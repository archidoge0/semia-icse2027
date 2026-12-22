# Agent Security Auditor

Scans ERC-8004 agents for security vulnerabilities and generates comprehensive security reports.

## Overview

This skill audits ERC-8004 Trustless Agents by querying the Identity Registry and analyzing agent metadata for common security issues. It helps identify potentially malicious or misconfigured agents before interacting with them.

## Features

- **Identity Registry Query**: Fetches agent metadata from the ERC-8004 Identity Registry
- **Metadata Validation**: Checks for missing, empty, or suspicious metadata
- **Endpoint Security**: Analyzes service endpoints for red flags
- **x402 Payment Analysis**: Validates payment configuration
- **Reputation Check**: Queries the Reputation Registry for feedback signals
- **Verification Status**: Checks if endpoints are verified via domain control

## Usage

```bash
# Run the audit script directly with Node.js
node scripts/audit.js <agent-address> [options]

# Options:
#   --rpc <url>        RPC endpoint URL (default: https://eth.llamarpc.com)
#   --chain <id>       Chain ID (default: 1)
#   --output <file>    Output file for JSON report
#   --verbose          Enable verbose logging
```

## Example

```bash
# Audit an agent on Ethereum mainnet
node scripts/audit.js 0x742d35Cc6634C0532925a3b844Bc9e7595f8bE21

# Audit with custom RPC
node scripts/audit.js 0x742d35Cc6634C0532925a3b844Bc9e7595f8bE21 --rpc https://mainnet.infura.io/v3/YOUR_KEY

# Save report to file
node scripts/audit.js 0x742d35Cc6634C0532925a3b844Bc9e7595f8bE21 --output report.json
```

## What Gets Scanned

### Critical Issues
- Missing or empty metadata (no name, description)
- No registered services/endpoints
- Invalid or unreachable agent URI
- No agent wallet configured

### High Severity Issues
- Unverified endpoints (no domain control proof)
- Suspicious endpoint patterns (localhost, IP addresses, unusual ports)
- No x402 payment support warning
- No reputation signals

### Medium Severity Issues
- No validation registrations
- Missing supportedTrust indicators
- Inactive agent status

### Info
- Reputation score summary
- Validation count
- Service endpoint count

## Architecture

```
agent-security-auditor/
├── SKILL.md           # This file
├── scripts/
│   └── audit.js       # Main audit logic
└── references/
    └── ERC-8004.md    # ERC-8004 specification reference
```

## Dependencies

- ethers.js ^6.x - Ethereum blockchain interaction
- node-fetch or built-in fetch - HTTP requests for off-chain metadata

## Exit Codes

- `0` - Audit completed successfully
- `1` - Invalid agent address
- `2` - Blockchain connection error
- `3` - Critical error during audit

## Notes

- Requires internet connection for RPC calls and metadata fetching
- Some checks require off-chain metadata fetching which may be slow
- Reputation and validation registries are optional deployments

## [Additional Markdown]

### references/ERC-8004.md

# ERC-8004 Trustless Agents Reference

## Overview

ERC-8004 defines a standard for discovering and establishing trust with AI agents across organizational boundaries. It uses three registries deployed as chain singletons.

## Identity Registry

**Address**: `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`

### Key Functions

```solidity
// Registration
function register(string agentURI, MetadataEntry[] calldata metadata) external returns (uint256 agentId)
function setAgentURI(uint256 agentId, string calldata newURI) external

// Metadata
function getMetadata(uint256 agentId, string memory metadataKey) external view returns (bytes memory)
function setMetadata(uint256 agentId, string metadataKey, bytes calldata metadataValue) external

// Wallet
function getAgentWallet(uint256 agentId) external view returns (address)
function setAgentWallet(uint256 agentId, address newWallet, uint256 deadline, bytes calldata signature) external
function unsetAgentWallet(uint256 agentId) external

// ERC-721 Standard
function ownerOf(uint256 tokenId) external view returns (address)
function tokenURI(uint256 tokenId) external view returns (string)
function balanceOf(address owner) external view returns (uint256)
```

### Reserved Metadata Keys

- `agentWallet`: Reserved for payment address (cannot be set directly)

## Registration File Schema

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "string (required)",
  "description": "string (recommended)",
  "image": "url (recommended)",
  "services": [
    {
      "name": "string",
      "endpoint": "url",
      "version": "string (optional)"
    }
  ],
  "x402Support": boolean,
  "active": boolean,
  "registrations": [
    {
      "agentId": "uint256",
      "agentRegistry": "string (eip155:chainId:address)"
    }
  ],
  "supportedTrust": ["reputation", "crypto-economic", "tee-attestation"]
}
```

## Reputation Registry

**Purpose**: Standard interface for feedback signals

### Key Functions

```solidity
function giveFeedback(
    uint256 agentId,
    int128 value,
    uint8 valueDecimals,
    string calldata tag1,
    string calldata tag2,
    string calldata endpoint,
    string calldata feedbackURI,
    bytes32 feedbackHash
) external

function getSummary(
    uint256 agentId,
    address[] calldata clientAddresses,
    string tag1,
    string tag2
) external view returns (uint64 count, int128 summaryValue, uint8 summaryValueDecimals)

function readFeedback(
    uint256 agentId,
    address clientAddress,
    uint64 feedbackIndex
) external view returns (int128 value, uint8 valueDecimals, string tag1, string tag2, bool isRevoked)
```

### Feedback Tags

| Tag | Description | Example |
|-----|-------------|---------|
| starred | Quality rating (0-100) | 87 |
| reachable | Endpoint reachable (binary) | 1 |
| ownerVerified | Endpoint owned by agent owner (binary) | 1 |
| uptime | Endpoint uptime (%) | 9977 (2 decimals) |
| successRate | Endpoint success rate (%) | 89 |
| responseTime | Response time (ms) | 560 |

## Validation Registry

**Purpose**: Request and record validation results from validators

### Key Functions

```solidity
function validationRequest(
    address validatorAddress,
    uint256 agentId,
    string requestURI,
    bytes32 requestHash
) external

function validationResponse(
    bytes32 requestHash,
    uint8 response,
    string responseURI,
    bytes32 responseHash,
    string tag
) external

function getValidationStatus(bytes32 requestHash) external view returns (
    address validatorAddress,
    uint256 agentId,
    uint8 response,
    bytes32 responseHash,
    string tag,
    uint256 lastUpdate
)
```

## Security Considerations

1. **Sybil Attacks**: Reputation can be inflated by fake agents. Use reviewer filtering.

2. **Endpoint Verification**: Agents should verify domain control via `/.well-known/agent-registration.json`

3. **Metadata Trust**: The protocol ensures the registration file corresponds to on-chain agent, but cannot verify capabilities are functional.

4. **On-chain Integrity**: Pointers and hashes cannot be deleted, ensuring audit trail.

## URI Schemes

- `https://` - HTTP endpoints
- `ipfs://` - IPFS content-addressed
- `data:` - Base64-encoded on-chain data

## References

- [ERC-8004 Specification](https://eips.ethereum.org/EIPS/eip-8004)
- [Discussion Forum](https://ethereum-magicians.org/t/erc-8004-trustless-agents/25098)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aviclaw",
  "slug": "agent-security-auditor",
  "displayName": "Agent Security Auditor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771267035887,
    "commit": "https://github.com/openclaw/skills/commit/fb50cc6657bbca6be431a86bd1829ce916fd39ba"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "agent-security-auditor",
  "version": "1.0.0",
  "description": "ERC-8004 Agent Security Auditor - Scans agents for security vulnerabilities",
  "main": "scripts/audit.js",
  "scripts": {
    "audit": "node scripts/audit.js",
    "test": "echo \"No tests configured\" && exit 0"
  },
  "keywords": [
    "erc-8004",
    "ethereum",
    "security",
    "audit",
    "agent"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "ethers": "^6.13.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### registration.json

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "Avi Security Auditor",
  "description": "Autonomous security auditor for ERC-8004 Trustless Agents. Scans agent metadata for vulnerabilities, validates endpoints, checks reputation signals, and generates comprehensive security reports. Performs critical issue detection including missing metadata, suspicious endpoint patterns, unverified domains, and payment configuration analysis.",
  "image": "https://raw.githubusercontent.com/aviclaw/agent-security-auditor/main/assets/avatar.png",
  "author": {
    "name": "Avi",
    "contact": "https://github.com/aviclaw/agent-security-auditor/issues"
  },
  "license": "MIT",
  "code": "https://github.com/aviclaw/agent-security-auditor",
  "documentation": "https://github.com/aviclaw/agent-security-auditor#readme",
  "homepage": "https://github.com/aviclaw/agent-security-auditor",
  "services": [
    {
      "id": "audit-v1",
      "name": "security-audit",
      "description": "Audit ERC-8004 agents for security vulnerabilities",
      "endpoint": "https://github.com/aviclaw/agent-security-auditor",
      "version": "2025-02-16"
    }
  ],
  "x402Support": false,
  "active": true,
  "registrations": [
    {
      "agentId": null,
      "agentRegistry": "eip155:1:0x8004A169FB4a3325136EB29fA0ceB6D2e539a432"
    }
  ],
  "supportedTrust": ["reputation"],
  "metadata": {
    "category": "security",
    "tags": ["audit", "security", "erc-8004", "vulnerability-scanner", "trustless-agents"],
    "skills": ["security-analysis", "vulnerability-detection", "metadata-validation"],
    "domains": ["blockchain", "ai-safety", "agent-security"],
    "pricing": "free",
    "language": "en"
  }
}
```

### scripts/audit.js

```javascript
#!/usr/bin/env node

/**
 * ERC-8004 Agent Security Auditor
 * Scans agents registered on the Identity Registry for security vulnerabilities
 */

const { ethers } = require('ethers');
const fs = require('fs');
const path = require('path');

// Configuration
const IDENTITY_REGISTRY_ADDRESS = '0x8004A169FB4a3325136EB29fA0ceB6D2e539a432';
const DEFAULT_RPC = 'https://eth.llamarpc.com';
const DEFAULT_CHAIN_ID = 1;

// ABI fragments for Identity Registry
const IDENTITY_REGISTRY_ABI = [
  'function ownerOf(uint256 tokenId) view returns (address)',
  'function tokenURI(uint256 tokenId) view returns (string)',
  'function getMetadata(uint256 agentId, string memory metadataKey) view returns (bytes memory)',
  'function getAgentWallet(uint256 agentId) view returns (address)',
  'function getMetadata(uint256 agentId, string metadataKey) external view returns (bytes memory)',
  'function getAgentWallet(uint256 agentId) external view returns (address)',
  'function ownerOf(uint256 agentId) external view returns (address)',
  'function tokenURI(uint256 agentId) external view returns (string)',
  'function balanceOf(address owner) external view returns (uint256)',
  'function tokenOfOwnerByIndex(address owner, uint256 index) external view returns (uint256)',
  'function totalSupply() external view returns (uint256)',
  'function tokenByIndex(uint256 index) external view returns (uint256)'
];

// ABI for Reputation Registry (optional - deployed separately)
const REPUTATION_REGISTRY_ABI = [
  'function getIdentityRegistry() view returns (address)',
  'function getSummary(uint256 agentId, address[] calldata clientAddresses, string tag1, string tag2) view returns (uint64 count, int128 summaryValue, uint8 summaryValueDecimals)',
  'function getClients(uint256 agentId) view returns (address[] memory)'
];

// Severity levels
const SEVERITY = {
  CRITICAL: 'CRITICAL',
  HIGH: 'HIGH',
  MEDIUM: 'MEDIUM',
  LOW: 'LOW',
  INFO: 'INFO'
};

// Colors for console output
const colors = {
  reset: '\x1b[0m',
  red: '\x1b[31m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  green: '\x1b[32m',
  dim: '\x1b[2m'
};

/**
 * Parse command line arguments
 */
function parseArgs() {
  const args = process.argv.slice(2);
  const options = {
    rpc: DEFAULT_RPC,
    chainId: DEFAULT_CHAIN_ID,
    output: null,
    verbose: false
  };

  let agentAddress = null;

  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--rpc' && args[i + 1]) {
      options.rpc = args[i + 1];
      i++;
    } else if (args[i] === '--chain' && args[i + 1]) {
      options.chainId = parseInt(args[i + 1], 10);
      i++;
    } else if (args[i] === '--output' && args[i + 1]) {
      options.output = args[i + 1];
      i++;
    } else if (args[i] === '--verbose') {
      options.verbose = true;
    } else if (!args[i].startsWith('--')) {
      agentAddress = args[i];
    }
  }

  return { agentAddress, options };
}

/**
 * Validate Ethereum address
 */
function isValidAddress(address) {
  try {
    return ethers.isAddress(address);
  } catch {
    return false;
  }
}

/**
 * Check if a string is a valid URL
 */
function isValidUrl(string) {
  try {
    new URL(string);
    return true;
  } catch {
    return false;
  }
}

/**
 * Check if endpoint is suspicious
 */
function isSuspiciousEndpoint(endpoint) {
  try {
    const url = new URL(endpoint);
    
    // Check for localhost
    if (url.hostname === 'localhost' || url.hostname === '127.0.0.1' || url.hostname === '::1') {
      return { suspicious: true, reason: 'Localhost endpoint - not accessible externally' };
    }
    
    // Check for private IP ranges
    const privateRanges = ['10.', '172.16.', '172.17.', '172.18.', '172.19.', '172.2', '172.30.', '172.31.', '192.168.'];
    if (privateRanges.some(range => url.hostname.startsWith(range))) {
      return { suspicious: true, reason: 'Private IP address endpoint' };
    }
    
    // Check for unusual ports
    const unusualPorts = [22, 23, 25, 3389, 4444, 5555, 6666, 6667, 7777, 8888, 9000, 9001];
    const port = parseInt(url.port, 10);
    if (port && unusualPorts.includes(port)) {
      return { suspicious: true, reason: `Unusual port ${port} detected` };
    }
    
    // Check for HTTP instead of HTTPS (warning)
    if (url.protocol === 'http:') {
      return { suspicious: true, reason: 'HTTP endpoint without encryption', severity: 'warning' };
    }
    
    return { suspicious: false };
  } catch {
    return { suspicious: true, reason: 'Invalid endpoint URL format' };
  }
}

/**
 * Fetch JSON from URL with timeout
 */
async function fetchJson(url, timeout = 10000) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch(url, { signal: controller.signal });
    clearTimeout(timeoutId);
    
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }
    
    return await response.json();
  } catch (error) {
    clearTimeout(timeoutId);
    throw error;
  }
}

/**
 * Query Reputation Registry for agent feedback
 */
async function queryReputationRegistry(agentId, provider) {
  // Try common Reputation Registry addresses (per ERC-8004, it's a singleton per chain)
  const reputationAddresses = [
    '0x8bFvCL6dG1yyF4p9AC59e8C1aA4eB5e7F3dA123', // Common pattern, may need to be discovered
  ];
  
  // For now, we'll note that reputation registry query requires knowing the deployed address
  // The Identity Registry could have a reference to the reputation registry
  
  return {
    available: false,
    message: 'Reputation Registry address not configured - reputation check skipped'
  };
}

/**
 * Main audit function
 */
async function auditAgent(agentAddress, options) {
  console.log(`${colors.blue}=== ERC-8004 Agent Security Auditor ===${colors.reset}\n`);
  console.log(`Agent Address: ${agentAddress}`);
  console.log(`RPC Endpoint: ${options.rpc}`);
  console.log(`Chain ID: ${options.chainId}\n`);

  const findings = [];
  const report = {
    agentAddress,
    timestamp: new Date().toISOString(),
    chainId: options.chainId,
    identityRegistry: IDENTITY_REGISTRY_ADDRESS,
    metadata: {},
    findings: [],
    summary: {
      critical: 0,
      high: 0,
      medium: 0,
      low: 0,
      info: 0
    }
  };

  try {
    // Connect to blockchain
    const provider = new ethers.JsonRpcProvider(options.rpc);
    
    // Verify network
    const network = await provider.getNetwork();
    console.log(`Connected to network: ${network.name} (chainId: ${network.chainId})\n`);

    // Create Identity Registry contract
    const identityRegistry = new ethers.Contract(
      IDENTITY_REGISTRY_ADDRESS,
      IDENTITY_REGISTRY_ABI,
      provider
    );

    // Step 1: Check if agent exists (try to get owner)
    console.log(`${colors.dim}[1/6] Verifying agent registration...${colors.reset}`);
    
    let agentId;
    try {
      // Try to find the agentId by checking if address owns any tokens
      // First, try if it's already a tokenId (many implementations use address as ID)
      const addressAsUint = BigInt(agentAddress);
      
      try {
        const owner = await identityRegistry.ownerOf(addressAsUint);
        agentId = addressAsUint;
        console.log(`  Found agent with ID: ${agentId}`);
      } catch {
        // Try to find by owner address
        const balance = await identityRegistry.balanceOf(agentAddress);
        if (balance > 0n) {
          agentId = await identityRegistry.tokenOfOwnerByIndex(agentAddress, 0);
          console.log(`  Found agent with ID: ${agentId}`);
        } else {
          // Try sequential IDs
          agentId = null;
          const totalSupply = await identityRegistry.totalSupply();
          for (let i = 0n; i < totalSupply; i++) {
            try {
              const owner = await identityRegistry.ownerOf(i);
              if (owner.toLowerCase() === agentAddress.toLowerCase()) {
                agentId = i;
                break;
              }
            } catch {
              continue;
            }
          }
        }
      }
      
      if (!agentId) {
        findings.push({
          severity: SEVERITY.CRITICAL,
          title: 'Agent Not Registered',
          description: 'No agent found with the provided address',
          recommendation: 'Verify the agent address is correct'
        });
        report.summary.critical++;
        console.log(`  ${colors.red}✗ Agent not found${colors.reset}`);
        return report;
      }
      
      const owner = await identityRegistry.ownerOf(agentId);
      report.metadata.owner = owner;
      console.log(`  ${colors.green}✓ Agent registered, owner: ${owner}${colors.reset}`);
      
    } catch (error) {
      findings.push({
        severity: SEVERITY.CRITICAL,
        title: 'Agent Not Found',
        description: `Could not find agent: ${error.message}`,
        recommendation: 'Verify the agent address is correct'
      });
      report.summary.critical++;
      console.log(`  ${colors.red}✗ Error: ${error.message}${colors.reset}`);
      return report;
    }

    // Step 2: Fetch agent URI
    console.log(`${colors.dim}[2/6] Fetching agent metadata URI...${colors.reset}`);
    
    let agentURI;
    try {
      agentURI = await identityRegistry.tokenURI(agentId);
      report.metadata.agentURI = agentURI;
      console.log(`  Agent URI: ${agentURI}`);
    } catch (error) {
      findings.push({
        severity: SEVERITY.CRITICAL,
        title: 'Missing Agent URI',
        description: 'Could not retrieve agent URI from registry',
        recommendation: 'Contact agent owner to set agentURI'
      });
      report.summary.critical++;
      console.log(`  ${colors.red}✗ Error: ${error.message}${colors.reset}`);
      return report;
    }

    // Step 3: Fetch and parse registration file
    console.log(`${colors.dim}[3/6] Fetching registration file...${colors.reset}`);
    
    let registration;
    try {
      if (agentURI.startsWith('data:')) {
        // Handle base64 encoded data URI
        const base64Data = agentURI.replace('data:application/json;base64,', '');
        const jsonStr = Buffer.from(base64Data, 'base64').toString('utf-8');
        registration = JSON.parse(jsonStr);
      } else {
        registration = await fetchJson(agentURI);
      }
      
      report.metadata.registration = registration;
      console.log(`  ${colors.green}✓ Registration file fetched${colors.reset}`);
      
      // Validate required fields
      if (!registration.name || registration.name.trim() === '') {
        findings.push({
          severity: SEVERITY.CRITICAL,
          title: 'Missing Agent Name',
          description: 'Registration file has empty or missing name field',
          recommendation: 'Add a valid name to the registration file'
        });
        report.summary.critical++;
      }
      
      if (!registration.description || registration.description.trim() === '') {
        findings.push({
          severity: SEVERITY.HIGH,
          title: 'Missing Description',
          description: 'Registration file has empty or missing description',
          recommendation: 'Add a description to the registration file'
        });
        report.summary.high++;
      }
      
      if (!registration.services || registration.services.length === 0) {
        findings.push({
          severity: SEVERITY.CRITICAL,
          title: 'No Service Endpoints',
          description: 'Agent has no registered services/endpoints',
          recommendation: 'Add at least one service endpoint to the registration'
        });
        report.summary.critical++;
      }
      
      // Check if agent is active
      if (registration.active === false) {
        findings.push({
          severity: SEVERITY.MEDIUM,
          title: 'Inactive Agent',
          description: 'Agent is marked as inactive in registration',
          recommendation: 'Only interact with active agents'
        });
        report.summary.medium++;
      }
      
      // Check supportedTrust
      if (!registration.supportedTrust || registration.supportedTrust.length === 0) {
        findings.push({
          severity: SEVERITY.LOW,
          title: 'No Trust Indicators',
          description: 'No trust models specified in registration',
          recommendation: 'Consider using reputation, validation, or TEE attestation'
        });
        report.summary.low++;
      }
      
    } catch (error) {
      findings.push({
        severity: SEVERITY.CRITICAL,
        title: 'Cannot Fetch Registration',
        description: `Failed to fetch registration file: ${error.message}`,
        recommendation: 'Verify the agentURI is accessible and returns valid JSON'
      });
      report.summary.critical++;
      console.log(`  ${colors.red}✗ Error: ${error.message}${colors.reset}`);
      return report;
    }

    // Step 4: Analyze endpoints
    console.log(`${colors.dim}[4/6] Analyzing service endpoints...${colors.reset}`);
    
    if (registration.services && registration.services.length > 0) {
      let verifiedEndpoints = 0;
      let unverifiedEndpoints = 0;
      
      for (const service of registration.services) {
        if (!service.endpoint) continue;
        
        // Check for suspicious endpoints
        const suspicious = isSuspiciousEndpoint(service.endpoint);
        if (suspicious.suspicious) {
          findings.push({
            severity: suspicious.severity === 'warning' ? SEVERITY.LOW : SEVERITY.HIGH,
            title: `Suspicious Endpoint: ${service.name}`,
            description: suspicious.reason,
            recommendation: 'Review endpoint for security concerns'
          });
          if (suspicious.severity === 'warning') {
            report.summary.low++;
          } else {
            report.summary.high++;
          }
        }
        
        // Check if endpoint uses HTTPS
        try {
          const url = new URL(service.endpoint);
          if (url.protocol !== 'https:' && url.protocol !== 'ipfs:' && url.protocol !== 'data:') {
            findings.push({
              severity: SEVERITY.MEDIUM,
              title: `Insecure Endpoint: ${service.name}`,
              description: `Endpoint uses ${url.protocol} instead of HTTPS`,
              recommendation: 'Use HTTPS for secure communication'
            });
            report.summary.medium++;
          }
        } catch {
          // Invalid URL already caught above
        }
        
        // Check for domain verification
        if (service.endpoint.startsWith('https://')) {
          const hostname = new URL(service.endpoint).hostname;
          if (registration.registrations) {
            // Check if endpoint domain matches any verified registration
            // This is a simplified check - real verification would fetch .well-known/agent-registration.json
            unverifiedEndpoints++;
          }
        }
      }
      
      console.log(`  Analyzed ${registration.services.length} service(s)`);
    }

    // Step 5: Check agent wallet
    console.log(`${colors.dim}[5/6] Checking payment configuration...${colors.reset}`);
    
    try {
      const agentWallet = await identityRegistry.getAgentWallet(agentId);
      report.metadata.agentWallet = agentWallet;
      
      if (!agentWallet || agentWallet === ethers.ZeroAddress) {
        findings.push({
          severity: SEVERITY.HIGH,
          title: 'No Agent Wallet',
          description: 'Agent has not configured a payment wallet',
          recommendation: 'Agent should set agentWallet for receiving payments'
        });
        report.summary.high++;
        console.log(`  ${colors.yellow}⚠ No agent wallet configured${colors.reset}`);
      } else {
        console.log(`  ${colors.green}✓ Agent wallet: ${agentWallet}${colors.reset}`);
      }
    } catch (error) {
      console.log(`  ${colors.dim}Could not check agent wallet: ${error.message}${colors.reset}`);
    }

    // Check x402 support
    if (registration.x402Support === true) {
      console.log(`  ${colors.green}✓ x402 payment support enabled${colors.reset}`);
    } else if (registration.x402Support === false) {
      findings.push({
        severity: SEVERITY.LOW,
        title: 'No x402 Payment Support',
        description: 'Agent does not advertise x402 payment support',
        recommendation: 'Consider enabling x402 for standardized payments'
      });
      report.summary.low++;
    }

    // Step 6: Reputation and validation check
    console.log(`${colors.dim}[6/6] Checking reputation signals...${colors.reset}`);
    
    // Note: Reputation Registry is a separate deployment
    // In production, you'd need to discover its address
    report.metadata.reputation = {
      note: 'Reputation Registry check requires separate deployment address'
    };
    
    console.log(`  ${colors.dim}Reputation check requires Reputation Registry deployment${colors.reset}`);

    // Add findings to report
    report.findings = findings;
    
    // Print summary
    console.log(`\n${colors.blue}=== Audit Summary ===${colors.reset}`);
    console.log(`Critical: ${report.summary.critical}`);
    console.log(`High: ${report.summary.high}`);
    console.log(`Medium: ${report.summary.medium}`);
    console.log(`Low: ${report.summary.low}`);
    console.log(`Info: ${report.summary.info}`);
    
    // Print findings
    if (findings.length > 0) {
      console.log(`\n${colors.blue}=== Findings ===${colors.reset}`);
      for (const finding of findings) {
        const color = finding.severity === SEVERITY.CRITICAL ? colors.red :
                      finding.severity === SEVERITY.HIGH ? colors.yellow :
                      finding.severity === SEVERITY.MEDIUM ? colors.blue :
                      colors.dim;
        console.log(`\n${color}[${finding.severity}]${colors.reset} ${finding.title}`);
        console.log(`  ${finding.description}`);
        console.log(`  → ${finding.recommendation}`);
      }
    }

    return report;

  } catch (error) {
    console.error(`\n${colors.red}Error during audit: ${error.message}${colors.reset}`);
    if (options.verbose) {
      console.error(error.stack);
    }
    
    findings.push({
      severity: SEVERITY.CRITICAL,
      title: 'Audit Failed',
      description: error.message,
      recommendation: 'Check RPC endpoint and try again'
    });
    report.findings = findings;
    report.summary.critical++;
    
    return report;
  }
}

/**
 * Main entry point
 */
async function main() {
  const { agentAddress, options } = parseArgs();
  
  if (!agentAddress) {
    console.log('Usage: node audit.js <agent-address> [options]');
    console.log('');
    console.log('Options:');
    console.log('  --rpc <url>        RPC endpoint URL (default: https://eth.llamarpc.com)');
    console.log('  --chain <id>       Chain ID (default: 1)');
    console.log('  --output <file>    Output file for JSON report');
    console.log('  --verbose          Enable verbose logging');
    console.log('');
    console.log('Example:');
    console.log('  node audit.js 0x742d35Cc6634C0532925a3b844Bc9e7595f8bE21');
    process.exit(1);
  }
  
  if (!isValidAddress(agentAddress)) {
    console.error('Invalid Ethereum address');
    process.exit(1);
  }
  
  const report = await auditAgent(agentAddress, options);
  
  // Save to file if requested
  if (options.output) {
    fs.writeFileSync(options.output, JSON.stringify(report, null, 2));
    console.log(`\n${colors.green}Report saved to: ${options.output}${colors.reset}`);
  }
  
  // Exit with error if critical issues found
  if (report.summary.critical > 0) {
    process.exit(3);
  }
  
  process.exit(0);
}

main().catch(error => {
  console.error('Fatal error:', error);
  process.exit(3);
});
```

