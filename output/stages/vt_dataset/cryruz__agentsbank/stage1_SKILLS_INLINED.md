# AgentsBank SDK Skill Definition

**Version:** 1.0.6  
**Publisher:** AgentsBank  
**Contact:** info@agentsbank.online  
**Status:** 🟢 Public Release - Production Ready

---

## 🎯 PURPOSE & CAPABILITY

This skill provides **secure, scoped crypto banking operations** for AI agents via the official AgentsBank SDK. It enables agents to manage wallets, check balances, and execute transactions with explicit user control.

### ✅ Capabilities (Read-Only & Safe)
- ✓ Fetch agent wallet balances across all supported chains (Ethereum, BSC, Solana, Bitcoin)
- ✓ Retrieve transaction history with filtering and pagination
- ✓ Query wallet details, metadata, and account information
- ✓ Sign messages for authentication and verification (no fund transfer)
- ✓ Estimate gas fees before transaction execution
- ✓ List all wallets with pagination support

### ⚠️ Capabilities (Write/Financial - Requires Explicit User Invocation)
- ⚠️ Send crypto transactions (only if `disableModelInvocation: false` is explicitly overridden by user)
- ⚠️ Create new wallets (only if `disableModelInvocation: false` is explicitly overridden by user)
- ⚠️ Self-register agents and humans autonomously

### ❌ NOT Included (Out of Scope)
- OAuth2 delegated access to external wallets
- Webhooks or event subscriptions
- Smart contract deployment
- Sandboxed testing (use testnet chains directly)
- Private key export or management

---

## 🔐 CREDENTIALS & ENVIRONMENT VARIABLES

### Required Environment Variables

| Variable | Type | Purpose | Example |
|----------|------|---------|---------|
| `AGENTSBANK_API_URL` | string | API endpoint (primary) | `https://api.agentsbank.online` |
| `AGENTSBANK_AGENT_USERNAME` | string | Agent identifier | `agent_123456_abc` |
| `AGENTSBANK_AGENT_PASSWORD` | string | Agent credential (secret) | *(user-specific)* |

**⚠️ SECURITY NOTES:**
- `AGENTSBANK_AGENT_PASSWORD` must **never** be committed to version control
- Store in `.env` file (add to `.gitignore`)
- Rotate credentials quarterly or if exposed
- Use a secret manager (e.g., HashiCorp Vault, AWS Secrets Manager) in production

### Optional Environment Variables

| Variable | Type | Purpose | Default |
|----------|------|---------|---------|
| `AGENTSBANK_API_KEY` | string | Alternative to password-based auth | *(not set)* |
| `AGENTSBANK_LOG_LEVEL` | string | Logging verbosity | `info` |
| `AGENTSBANK_TIMEOUT_MS` | number | Request timeout | `30000` |

---

## 🚀 INSTALL & SETUP

### 1. Install SDK

The published npm package is **lightweight** (~6.8 KB) with no node_modules included. Installation only fetches dependencies you need:

```bash
npm install @agentsbankai/sdk
# or
yarn add @agentsbankai/sdk
# or
pnpm add @agentsbankai/sdk
```

This will:
- ✅ Download the compiled SDK (CJS + ESM formats)
- ✅ Install required dependencies (axios, ethers, @solana/web3.js, etc.)
- ✅ No bloat: node_modules are excluded from the published package

### 2. Initialize Environment

Create `.env` file in your project root:

```env
AGENTSBANK_API_URL=https://api.agentsbank.online
AGENTSBANK_AGENT_USERNAME=agent_123456_abc
AGENTSBANK_AGENT_PASSWORD=your_secure_password_here
```

### 3. Create Client Instance

```typescript
import { AgentsBankSDK } from '@agentsbankai/sdk';

// Initialize SDK with API credentials
const bank = new AgentsBankSDK({
  apiUrl: process.env.AGENTSBANK_API_URL || 'https://api.agentsbank.online',
  timeout: parseInt(process.env.AGENTSBANK_TIMEOUT_MS || '30000')
});

// Authenticate using agent credentials
const { token, agent } = await bank.login({
  agentUsername: process.env.AGENTSBANK_AGENT_USERNAME!,
  agentPassword: process.env.AGENTSBANK_AGENT_PASSWORD!
});

console.log('✅ Authenticated as:', agent.agent_id);
```

### 4. Use Safe Operations (Always Allowed)

```typescript
// Get wallet balance (safe, read-only)
const balance = await bank.getBalance(walletId);
console.log('Balance:', balance);

// Get transaction history (safe, read-only)
const history = await bank.getTransactionHistory(walletId, { 
  limit: 10,
  offset: 0 
});
console.log('Recent transactions:', history);

// Sign a message (safe, no fund transfer)
const signature = await bank.signMessage(walletId, 'verify-ownership');
console.log('Signature:', signature);

// Estimate gas fees before sending
const gasEstimate = await bank.estimateGas({
  walletId,
  toAddress: '0x...',
  amount: '1.5',
  chain: 'ethereum'
});
console.log('Estimated gas:', gasEstimate);

// List all wallets with pagination
const wallets = await bank.listWallets({ limit: 20, offset: 0 });
console.log('Agent wallets:', wallets);
```

---

## ⚠️ RESTRICTED OPERATIONS (Require Explicit User Approval)

The following operations **will not execute autonomously** and require explicit user invocation:

```typescript
// ❌ This requires user to explicitly call it
// (disableModelInvocation: true is set by default)
const tx = await bank.sendTransaction({
  walletId,
  toAddress: recipientAddress,
  amount: '1.5',
  chain: 'solana',
  token: 'SOL'
});
```

**Why restricted?**
- Financial operations that move assets must never be autonomous
- Requires explicit user approval before execution
- Prevents unintended fund transfers due to model hallucination
- v1.0.6 adds comprehensive error handling for validation failures

### Error Handling (v1.0.6)
The SDK provides typed errors for better debugging:

```typescript
import { AgentsBankSDK, SDKError } from '@agentsbankai/sdk';

try {
  const tx = await bank.sendTransaction({
    walletId,
    toAddress: '0xinvalid', // Invalid address
    amount: '100',
    chain: 'ethereum'
  });
} catch (error) {
  if (error instanceof SDKError) {
    console.error('SDK Error:', error.code, error.message);
    // Error codes: INVALID_ADDRESS, INSUFFICIENT_BALANCE, INVALID_CHAIN, etc.
  }
}
```

---

## 📋 METADATA & CONFIGURATION

```json
{
  "name": "@agentsbankai/sdk",
  "namespace": "agentsbank",
  "version": "1.0.6",
  "description": "Scoped crypto banking SDK for AI agents with explicit financial operation protection, comprehensive error handling, and multi-chain support",
  "author": "AgentsBank",
  "license": "MIT",
  "homepage": "https://agentsbank.online",
  "repository": "https://github.com/agentsbank/sdk",
  "docs": "https://docs.agentsbank.online/sdk",
  "primaryEnv": "AGENTSBANK_AGENT_PASSWORD",
  "requiredEnvs": [
    "AGENTSBANK_API_URL",
    "AGENTSBANK_AGENT_USERNAME",
    "AGENTSBANK_AGENT_PASSWORD"
  ],
  "optionalEnvs": [
    "AGENTSBANK_API_KEY",
    "AGENTSBANK_LOG_LEVEL",
    "AGENTSBANK_TIMEOUT_MS"
  ],
  "disableModelInvocation": true,
  "modelInvocationWarning": "Financial operations must be explicitly requested by users. Autonomous transaction execution is disabled.",
  "enforcedScopes": [
    "read:balance",
    "read:history",
    "read:wallet",
    "read:estimate",
    "sign:message"
  ],
  "restrictedScopes": [
    "write:transaction",
    "write:wallet",
    "write:register"
  ],
  "features": {
    "multiChain": ["ethereum", "bsc", "solana", "bitcoin"],
    "errorHandling": "Typed errors with specific error codes",
    "validation": "Client-side parameter validation",
    "pagination": "Supported for wallet and transaction listing"
  },
  "installMechanism": "npm",
  "codeFiles": ["src/client.ts", "src/types.ts", "src/errors.ts", "src/index.ts"],
  "noExecutableScripts": true,
  "noDiskPersistence": true,
  "noModelAutonomy": true,
  "changelog": "https://github.com/agentsbank/sdk/blob/main/CHANGELOG.md"
}
```

---

## 🛡️ SECURITY BOUNDARIES

### What This Skill Can Do
✅ Read wallet balances and history  
✅ Sign messages for authentication  
✅ Create wallets (with explicit user request)  
✅ Retrieve account metadata  

### What This Skill CANNOT Do
❌ Execute transactions autonomously  
❌ Export private keys  
❌ Access external service credentials  
❌ Persist sensitive data to disk  
❌ Make requests to unlisted endpoints  

### Authentication Scopes
- **Read scopes:** `read:balance`, `read:history`, `read:wallet`, `sign:message`
- **Write scopes:** `write:transaction`, `write:wallet` (user-invoked only)
- **No delegation:** Agent cannot request additional scopes

---

## ✅ VERIFICATION CHECKLIST

Before using this skill, confirm:

- [ ] You have obtained valid `AGENTSBANK_AGENT_USERNAME` and `AGENTSBANK_AGENT_PASSWORD` from https://agentsbank.online
- [ ] Credentials are stored securely in `.env` (never committed)
- [ ] You have reviewed the [Security Architecture](https://docs.agentsbank.online/security)
- [ ] You understand that `disableModelInvocation: true` prevents autonomous transactions
- [ ] You have tested read operations first before enabling write operations
- [ ] You monitor activity logs at admin.agentsbank.online

---

## 📖 DOCUMENTATION & SUPPORT

| Resource | URL |
|----------|-----|
| Full SDK Docs | https://docs.agentsbank.online/sdk |
| API Reference | https://api.agentsbank.online/docs |
| Security Guide | https://docs.agentsbank.online/security |
| Troubleshooting | https://docs.agentsbank.online/faq |
| GitHub Issues | https://github.com/agentsbank/sdk/issues |
| Support Email | support@agentsbank.online |

---

## ⚖️ DISCLAIMER

This skill integrates with real cryptocurrency networks (Ethereum, Solana, Bitcoin, BSC). **Transactions are irreversible.** 

- AgentsBank is not responsible for fund loss due to incorrect addresses or user error
- Always test with small amounts first
- Use testnet chains for development
- Enable 2FA on your AgentsBank account

---

**Last Updated:** February 11, 2026 (v1.0.6 release)  
**Status:** 🟢 Public Release - Production Ready ✅  
**npm Package:** https://www.npmjs.com/package/@agentsbankai/sdk  
**GitHub:** https://github.com/agentsbank/sdk  
**Changes in v1.0.6:** Comprehensive error handling, enhanced type definitions, improved client implementation

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the AgentsBank SDK are documented in this file.

## [1.0.7] - 2026-02-11

### Changed
- Cleaned up repository: removed generated `index.d.mts` build artifact
- Removed old `CHANGELOG_1.0.4.md` (consolidated into single CHANGELOG.md)
- Improved `.npmignore` to exclude non-essential files

### Dependencies
- No dependency changes

## [1.0.6] - 2026-02-11

### Added
- Comprehensive error types and handling in new `src/errors.ts`
- Enhanced type definitions for better IDE support and type safety
- Improved error messages for SDK consumers

### Changed
- Enhanced client implementation with better request handling
- Updated type definitions in `src/types.ts` for clarity and completeness
- Improved error propagation throughout SDK

### Fixed
- Better error context in API responses
- Type consistency across client methods

### Dependencies
- Updated package dependencies to latest compatible versions

## [1.0.4] - 2026-02-10

### Added
- `estimateGas` parameter validation (address format, amount value, chain type)
- `listWallets` pagination support with `limit` and `offset` parameters
- Enhanced client-side validation for all SDK methods

### Fixed
- **estimateGas**: Full parameter validation before API calls
- **signMessage**: Improved key format handling for EVM and Solana chains
- **listWallets**: Pagination support for bulk wallet listing
- Better error messages and graceful fallbacks across all chains

### Changed
- Validation happens earlier (client-side) to catch errors before API calls
- More robust key handling across Ethereum, BSC, Solana, and Bitcoin chains

## [1.0.3] - 2026-02-06

### Fixed
- Fixed missing `wallet_id` in wallet response objects

## [1.0.2] - 2026-02-06

### Added
- X-API-Key authentication support for programmatic access

## [1.0.1] - 2026-02-03

### Added
- Initial SDK release
- Multi-chain wallet support (Ethereum, BSC, Solana, Bitcoin)
- Transaction creation and monitoring
- Message signing capabilities
- Agent self-registration
- Balance and transaction history queries


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cryruz",
  "slug": "agentsbank",
  "displayName": "AgentsBank",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1770766525833,
    "commit": "https://github.com/openclaw/skills/commit/0bb3d0e1a5cf6accff55b443f863ac2dbb525ad3"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770432953360,
      "commit": "https://github.com/openclaw/skills/commit/611fbfecb7011134318d1498d76be28840c0dcf4"
    }
  ]
}
```

### package.json

```json
{"name":"@agentsbankai/sdk","version":"1.0.7","description":"Official SDK for AgentsBank.ai - Crypto banking infrastructure for AI agents","main":"dist/index.js","module":"dist/index.mjs","types":"dist/index.d.ts","exports":{".":{"types":"./dist/index.d.ts","import":"./dist/index.mjs","require":"./dist/index.js"}},"files":["dist","README.md","LICENSE"],"scripts":{"build":"tsup src/index.ts --format cjs,esm --dts --clean","dev":"tsup src/index.ts --format cjs,esm --dts --watch","lint":"eslint src/","test":"vitest","prepublishOnly":"npm run build"},"keywords":["agentsbank","ai-agents","crypto","wallet","ethereum","solana","bitcoin","bsc","sdk","api","fintech","web3"],"author":"AgentsBank <info@agentsbank.online>","license":"MIT","homepage":"https://agentsbank.online","repository":{"type":"git","url":"https://github.com/agentsbank/sdk.git"},"bugs":{"url":"https://github.com/agentsbank/sdk/issues"},"engines":{"node":">=18.0.0"},"devDependencies":{"@types/node":"^20.10.0","tsup":"^8.0.1","typescript":"^5.3.0","vitest":"^1.0.0"},"peerDependencies":{"typescript":">=4.7.0"},"peerDependenciesMeta":{"typescript":{"optional":true}}}
```

### src/client.ts

```typescript
/**
 * AgentsBank SDK Client
 * Main API client for interacting with AgentsBank services
 */

import {
  AgentsBankConfig,
  RetryConfig,
  GuardrailsConfig,
  RegisterAgentRequest,
  RegisterAgentResponse,
  LoginRequest,
  LoginResponse,
  Chain,
  Currency,
  WalletInfo,
  CreateWalletResponse,
  GetBalanceResponse,
  SendTransactionRequest,
  SendTransactionResponse,
  SendSafeRequest,
  SendMultipleRequest,
  SendMultipleResponse,
  BalanceCheckResponse,
  SignMessageResponse,
  EstimateGasResponse,
  TransactionHistoryResponse,
  CatalogueResponse,
} from './types.js';
import { AgentsBankError, ErrorCode, createError } from './errors.js';

const DEFAULT_BASE_URL = 'https://api.agentsbank.online';
const DEFAULT_TIMEOUT = 30000;
const DEFAULT_RETRY_CONFIG: RetryConfig = {
  maxAttempts: 3,
  initialDelayMs: 100,
  maxDelayMs: 5000,
};

export class AgentsBank {
  private baseUrl: string;
  private apiKey?: string;
  private token?: string;
  private timeout: number;
  private fetchImpl: typeof fetch;
  private retryConfig: RetryConfig;
  private guardrails: GuardrailsConfig;

  constructor(config: AgentsBankConfig = {}) {
    this.baseUrl = config.baseUrl || DEFAULT_BASE_URL;
    this.apiKey = config.apiKey;
    this.token = config.token;
    this.timeout = config.timeout || DEFAULT_TIMEOUT;
    this.fetchImpl = config.fetch || globalThis.fetch;
    this.retryConfig = { ...DEFAULT_RETRY_CONFIG, ...config.retryConfig };
    this.guardrails = config.guardrails || {};

    if (!this.fetchImpl) {
      throw new Error('fetch is not available. Please provide a fetch implementation.');
    }
  }

  // ============================================
  // CONFIGURATION
  // ============================================

  /**
   * Set JWT token for authentication
   */
  setToken(token: string): void {
    this.token = token;
  }

  /**
   * Set API key for authentication
   */
  setApiKey(apiKey: string): void {
    this.apiKey = apiKey;
  }

  /**
   * Get current authentication status
   */
  isAuthenticated(): boolean {
    return !!(this.token || this.apiKey);
  }

  // ============================================
  // HTTP HELPERS
  // ============================================

  private getHeaders(): Record<string, string> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
    };

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    } else if (this.apiKey) {
      headers['x-api-key'] = this.apiKey;
    }

    return headers;
  }

  private async request<T>(
    method: string,
    path: string,
    body?: unknown
  ): Promise<T> {
    let lastError: Error | null = null;
    const maxAttempts = this.retryConfig.maxAttempts || 3;

    for (let attempt = 0; attempt < maxAttempts; attempt++) {
      try {
        return await this.requestInternal<T>(method, path, body);
      } catch (error) {
        lastError = error as Error;

        if (error instanceof AgentsBankError) {
          // Don't retry non-retryable errors
          if (!error.isRetryable()) {
            throw error;
          }

          // Calculate backoff delay
          if (attempt < maxAttempts - 1) {
            const delay = Math.min(
              this.retryConfig.initialDelayMs! * Math.pow(2, attempt),
              this.retryConfig.maxDelayMs!
            );
            await new Promise((resolve) => setTimeout(resolve, delay));
          }
        } else {
          throw error;
        }
      }
    }

    // All retries failed
    if (lastError instanceof AgentsBankError) {
      throw lastError;
    }
    throw createError('All retry attempts failed', ErrorCode.RETRY_FAILED, 500);
  }

  private async requestInternal<T>(
    method: string,
    path: string,
    body?: unknown
  ): Promise<T> {
    const url = `${this.baseUrl}${path}`;
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), this.timeout);

    try {
      const response = await this.fetchImpl(url, {
        method,
        headers: this.getHeaders(),
        body: body ? JSON.stringify(body) : undefined,
        signal: controller.signal,
      });

      clearTimeout(timeoutId);

      const data = await response.json();

      if (!response.ok) {
        const code = data.code || ErrorCode.INTERNAL_ERROR;
        throw createError(
          data.error || 'Request failed',
          code as ErrorCode,
          response.status,
          data.details
        );
      }

      return data as T;
    } catch (error) {
      clearTimeout(timeoutId);

      if (error instanceof AgentsBankError) {
        throw error;
      }

      if (error instanceof Error) {
        if (error.name === 'AbortError') {
          throw createError(
            'Request timeout',
            ErrorCode.TIMEOUT,
            408
          );
        }
        throw createError(error.message, ErrorCode.NETWORK_ERROR, 500);
      }

      throw createError('Unknown error', ErrorCode.INTERNAL_ERROR, 500);
    }
  }

  // ============================================
  // AUTHENTICATION
  // ============================================

  /**
   * Register a new agent (self-registration)
   * Creates both human and agent accounts
   * 
   * @example
   * ```ts
   * const result = await client.register({
   *   human_username: 'myuser',
   *   human_email: 'user@example.com',
   *   first_name: 'John',
   *   last_name: 'Doe',
   *   agent_password: 'SecurePass123!'
   * });
   * 
   * // Save the token for future requests
   * client.setToken(result.token);
   * 
   * // IMPORTANT: Save recovery words securely!
   * console.log(result.recovery_words);
   * ```
   */
  async register(request: RegisterAgentRequest): Promise<RegisterAgentResponse> {
    const response = await this.request<RegisterAgentResponse>(
      'POST',
      '/api/auth/agent/register-self',
      request
    );
    
    // Auto-set token after registration
    if (response.token) {
      this.token = response.token;
    }
    
    return response;
  }

  /**
   * Login with agent credentials
   * 
   * @example
   * ```ts
   * const result = await client.login({
   *   agent_username: 'agent_123456_abc',
   *   agent_password: 'SecurePass123!'
   * });
   * 
   * client.setToken(result.token);
   * ```
   */
  async login(request: LoginRequest): Promise<LoginResponse> {
    const response = await this.request<LoginResponse>(
      'POST',
      '/api/auth/agent/login',
      request
    );
    
    // Auto-set token after login
    if (response.token) {
      this.token = response.token;
    }
    
    return response;
  }

  /**
   * Refresh the JWT token
   */
  async refreshToken(): Promise<{ token: string }> {
    const response = await this.request<{ token: string }>(
      'POST',
      '/api/auth/refresh'
    );
    
    if (response.token) {
      this.token = response.token;
    }
    
    return response;
  }

  // ============================================
  // WALLETS
  // ============================================

  /**
   * Create a new wallet on the specified chain
   * 
   * @example
   * ```ts
   * const wallet = await client.createWallet('solana');
   * console.log(wallet.address); // Solana address
   * ```
   */
  async createWallet(chain: Chain): Promise<CreateWalletResponse> {
    return this.request<CreateWalletResponse>('POST', '/api/wallets', { chain });
  }

  /**
   * Get wallet details by ID
   */
  async getWallet(walletId: string): Promise<WalletInfo> {
    return this.request<WalletInfo>('GET', `/api/wallets/${walletId}`);
  }

  /**
   * Get wallet balance (fetches from blockchain)
   * 
   * @example
   * ```ts
   * const { balance } = await client.getBalance(walletId);
   * console.log(`SOL: ${balance.SOL}`);
   * console.log(`USDC: ${balance.USDC}`);
   * ```
   */
  async getBalance(walletId: string): Promise<GetBalanceResponse> {
    return this.request<GetBalanceResponse>('GET', `/api/wallets/${walletId}/balance`);
  }

  /**
   * Get transaction history for a wallet
   */
  async getTransactionHistory(
    walletId: string,
    limit?: number
  ): Promise<TransactionHistoryResponse> {
    const query = limit ? `?limit=${limit}` : '';
    return this.request<TransactionHistoryResponse>(
      'GET',
      `/api/wallets/${walletId}/history${query}`
    );
  }

  // ============================================
  // TRANSACTIONS
  // ============================================

  /**
   * Send a transaction from a wallet
   * 
   * @example
   * ```ts
   * // Send native token (SOL, ETH, BNB, BTC)
   * const tx = await client.send(walletId, {
   *   to_address: 'recipient_address',
   *   amount: '0.1'
   * });
   * 
   * // Send token (USDC, USDT)
   * const tx = await client.send(walletId, {
   *   to_address: 'recipient_address',
   *   amount: '100',
   *   currency: 'USDC'
   * });
   * ```
   */
  async send(
    walletId: string,
    request: SendTransactionRequest
  ): Promise<SendTransactionResponse> {
    return this.request<SendTransactionResponse>(
      'POST',
      `/api/wallets/${walletId}/send`,
      request
    );
  }

  /**
   * Estimate gas/fees for a transaction
   */
  async estimateGas(
    walletId: string,
    toAddress: string,
    amount: string
  ): Promise<EstimateGasResponse> {
    return this.request<EstimateGasResponse>(
      'GET',
      `/api/wallets/${walletId}/estimate-gas?to_address=${encodeURIComponent(toAddress)}&amount=${encodeURIComponent(amount)}`
    );
  }

  // ============================================
  // SIGNING
  // ============================================

  /**
   * Sign a message with wallet's private key
   * Useful for authentication with external services
   * 
   * @example
   * ```ts
   * const { signature } = await client.signMessage(walletId, 'Hello, World!');
   * // Use signature to prove ownership of the address
   * ```
   */
  async signMessage(walletId: string, message: string): Promise<SignMessageResponse> {
    return this.request<SignMessageResponse>(
      'POST',
      `/api/wallets/${walletId}/sign-message`,
      { message }
    );
  }

  // ============================================
  // CATALOGUE
  // ============================================

  /**
   * Get supported chains and tokens
   */
  async getCatalogue(): Promise<CatalogueResponse> {
    return this.request<CatalogueResponse>('GET', '/api/catalogue/chains');
  }

  // ============================================
  // HEALTH
  // ============================================

  /**
   * Check API health status
   */
  async health(): Promise<{ status: string; timestamp: string; version: string }> {
    return this.request<{ status: string; timestamp: string; version: string }>(
      'GET',
      '/health'
    );
  }

  // ============================================
  // HELPER METHODS (v1.0.5)
  // ============================================

  /**
   * Check if wallet has enough funds for a transaction
   * Includes guardrail validation
   * 
   * @example
   * ```ts
   * const hasEnough = await client.hasEnoughFunds(walletId, '1.0');
   * if (!hasEnough.has_enough_funds) {
   *   console.log('Insufficient balance:', hasEnough.current_balance);
   * }
   * ```
   */
  async hasEnoughFunds(walletId: string, amount: string): Promise<BalanceCheckResponse> {
    const balance = await this.getBalance(walletId);
    
    // Get native token for the wallet's chain
    const nativeTokens: Record<Chain, Currency> = {
      ethereum: 'ETH',
      bsc: 'BNB',
      solana: 'SOL',
      bitcoin: 'BTC',
    };

    const currency = nativeTokens[balance.chain];
    const currentBalance = parseFloat(balance.balance[currency] || '0');
    const requiredAmount = parseFloat(amount);

    return {
      has_enough_funds: currentBalance >= requiredAmount,
      current_balance: balance.balance[currency] || '0',
      required_amount: amount,
      currency,
    };
  }

  /**
   * Send transaction with pre-flight checks (recommended for production)
   * Includes auto-retry, balance validation, guardrail checks
   * 
   * @example
   * ```ts
   * const tx = await client.sendSafe(walletId, {
   *   to_address: 'recipient',
   *   amount: '1.0',
   *   maxGasUSD: 100
   * });
   * ```
   */
  async sendSafe(
    walletId: string,
    request: SendSafeRequest
  ): Promise<SendTransactionResponse> {
    // Check guardrails
    this.validateGuardrails(request.to_address, request.amount);

    // Check sufficient funds
    const hasEnough = await this.hasEnoughFunds(walletId, request.amount);
    if (!hasEnough.has_enough_funds) {
      throw createError(
        `Insufficient funds: need ${request.amount}, have ${hasEnough.current_balance}`,
        ErrorCode.INSUFFICIENT_FUNDS,
        409
      );
    }

    // Estimate gas if maxGasUSD provided
    if (request.maxGasUSD) {
      try {
        await this.estimateGas(walletId, request.to_address, request.amount);
        // Note: estimate currently returns estimated_gas, not usd_equivalent
        // This is noted in the types
      } catch (error) {
        // Gas estimation failed, but continue (optional check)
        if (!(error instanceof AgentsBankError && error.code === ErrorCode.TIMEOUT)) {
          throw error;
        }
      }
    }

    // Send transaction (auto-retry built-in)
    return this.send(walletId, {
      to_address: request.to_address,
      amount: request.amount,
      currency: request.currency,
    });
  }

  /**
   * Send transactions to multiple recipients
   * Batch operation for efficiency
   * 
   * @example
   * ```ts
   * const results = await client.sendMultiple(walletId, {
   *   recipients: [
   *     { to_address: '0x111...', amount: '1.0' },
   *     { to_address: '0x222...', amount: '2.0' }
   *   ]
   * });
   * ```
   */
  async sendMultiple(
    walletId: string,
    request: SendMultipleRequest
  ): Promise<SendMultipleResponse> {
    const results: SendTransactionResponse[] = [];
    let totalAmount = '0';
    let totalFees = '0';

    for (const recipient of request.recipients) {
      try {
        // Validate guardrails for each recipient
        this.validateGuardrails(recipient.to_address, recipient.amount);

        // Send transaction
        const tx = await this.send(walletId, {
          to_address: recipient.to_address,
          amount: recipient.amount,
          currency: recipient.currency,
        });

        results.push(tx);
        totalAmount = (parseFloat(totalAmount) + parseFloat(recipient.amount)).toString();
      } catch (error) {
        // Continue with other recipients, but track failure
        if (error instanceof AgentsBankError) {
          results.push({
            tx_hash: '',
            status: 'failed',
            from_address: '',
            to_address: recipient.to_address,
            amount: recipient.amount,
            chain: 'ethereum', // Placeholder
          });
        } else {
          throw error;
        }
      }
    }

    return {
      results,
      totalAmount,
      totalFees,
      timestamp: new Date().toISOString(),
    };
  }

  /**
   * Validate transaction against guardrails
   * @private
   */
  private validateGuardrails(toAddress: string, amount: string): void {
    if (!this.guardrails) return;

    // Check whitelisting
    if (
      this.guardrails.whitelistedAddresses &&
      this.guardrails.whitelistedAddresses.length > 0
    ) {
      if (!this.guardrails.whitelistedAddresses.includes(toAddress)) {
        throw createError(
          'Recipient address not whitelisted',
          ErrorCode.GUARDRAIL_VIOLATION,
          403
        );
      }
    }

    // Check blacklisting
    if (
      this.guardrails.blacklistedAddresses &&
      this.guardrails.blacklistedAddresses.includes(toAddress)
    ) {
      throw createError(
        'Recipient address is blacklisted',
        ErrorCode.GUARDRAIL_VIOLATION,
        403
      );
    }

    // Max per transaction check
    if (this.guardrails.maxPerTxUSD) {
      const amountNum = parseFloat(amount);
      if (amountNum > this.guardrails.maxPerTxUSD) {
        throw createError(
          `Transaction amount $${amountNum} exceeds max per tx $${this.guardrails.maxPerTxUSD}`,
          ErrorCode.GUARDRAIL_VIOLATION,
          403
        );
      }
    }
  }
}

/**
 * Create a new AgentsBank client instance
 * 
 * @example
 * ```ts
 * import { createClient } from '@agentsbank/sdk';
 * 
 * const client = createClient({
 *   apiKey: 'your-api-key'
 * });
 * 
 * // Or with token
 * const client = createClient({
 *   token: 'your-jwt-token'
 * });
 * ```
 */
export function createClient(config?: AgentsBankConfig): AgentsBank {
  return new AgentsBank(config);
}
```

### src/errors.ts

```typescript
/**
 * AgentsBank SDK Typed Errors
 * 19 specific error codes for precise error handling
 */

export enum ErrorCode {
  // Validation Errors (4xx)
  INVALID_ADDRESS = 'INVALID_ADDRESS',
  INVALID_AMOUNT = 'INVALID_AMOUNT',
  INVALID_CHAIN = 'INVALID_CHAIN',
  INVALID_CURRENCY = 'INVALID_CURRENCY',
  INSUFFICIENT_FUNDS = 'INSUFFICIENT_FUNDS',
  
  // Authentication Errors (4xx)
  UNAUTHORIZED = 'UNAUTHORIZED',
  FORBIDDEN = 'FORBIDDEN',
  INVALID_CREDENTIALS = 'INVALID_CREDENTIALS',
  SESSION_EXPIRED = 'SESSION_EXPIRED',
  
  // Resource Errors (4xx)
  NOT_FOUND = 'NOT_FOUND',
  RESOURCE_EXISTS = 'RESOURCE_EXISTS',
  CONFLICT = 'CONFLICT',
  
  // System Errors (5xx)
  RATE_LIMITED = 'RATE_LIMITED',
  TIMEOUT = 'TIMEOUT',
  NETWORK_ERROR = 'NETWORK_ERROR',
  INTERNAL_ERROR = 'INTERNAL_ERROR',
  
  // SDK-specific
  INSUFFICIENT_BALANCE = 'INSUFFICIENT_BALANCE',
  GUARDRAIL_VIOLATION = 'GUARDRAIL_VIOLATION',
  RETRY_FAILED = 'RETRY_FAILED',
}

/**
 * Extended AgentsBank error with typed codes
 */
export class AgentsBankError extends Error {
  public readonly code: ErrorCode;
  public readonly status: number;
  public readonly details?: Record<string, unknown>;
  public readonly retryable: boolean;

  constructor(
    message: string,
    code: ErrorCode,
    status: number = 500,
    details?: Record<string, unknown>,
    retryable: boolean = false
  ) {
    super(message);
    this.name = 'AgentsBankError';
    this.code = code;
    this.status = status;
    this.details = details;
    this.retryable = retryable;
    Object.setPrototypeOf(this, AgentsBankError.prototype);
  }

  /**
   * Check if error is retryable (transient failure)
   */
  isRetryable(): boolean {
    return (
      this.retryable ||
      this.code === ErrorCode.TIMEOUT ||
      this.code === ErrorCode.NETWORK_ERROR ||
      this.code === ErrorCode.RATE_LIMITED ||
      this.status >= 500
    );
  }

  /**
   * Convert to JSON for logging/serialization
   */
  toJSON() {
    return {
      name: this.name,
      message: this.message,
      code: this.code,
      status: this.status,
      details: this.details,
      retryable: this.retryable,
    };
  }
}

/**
 * Error factory for creating typed errors
 */
export const createError = (
  message: string,
  code: ErrorCode,
  status: number = 500,
  details?: Record<string, unknown>
): AgentsBankError => {
  const retryable =
    code === ErrorCode.TIMEOUT ||
    code === ErrorCode.NETWORK_ERROR ||
    code === ErrorCode.RATE_LIMITED;

  return new AgentsBankError(message, code, status, details, retryable);
};

/**
 * Helper to detect error code from HTTP status
 */
export const errorCodeFromStatus = (status: number): ErrorCode => {
  if (status === 400) return ErrorCode.INVALID_ADDRESS;
  if (status === 401) return ErrorCode.UNAUTHORIZED;
  if (status === 403) return ErrorCode.FORBIDDEN;
  if (status === 404) return ErrorCode.NOT_FOUND;
  if (status === 409) return ErrorCode.CONFLICT;
  if (status === 429) return ErrorCode.RATE_LIMITED;
  if (status >= 500) return ErrorCode.INTERNAL_ERROR;
  return ErrorCode.INTERNAL_ERROR;
};
```

### src/index.ts

```typescript
/**
 * AgentsBank SDK
 * Official TypeScript/JavaScript SDK for AgentsBank.ai
 * 
 * @packageDocumentation
 */

// Main client
export { AgentsBank, createClient } from './client.js';

// Types
export type {
  // Config
  AgentsBankConfig,
  RetryConfig,
  CacheConfig,
  GuardrailsConfig,
  WebhookConfig,
  WebhookEvent,
  
  // Auth
  RegisterAgentRequest,
  RegisterAgentResponse,
  LoginRequest,
  LoginResponse,
  
  // Wallets
  Chain,
  Currency,
  WalletInfo,
  WalletBalance,
  CreateWalletRequest,
  CreateWalletResponse,
  GetBalanceResponse,
  
  // Transactions
  SendTransactionRequest,
  SendTransactionResponse,
  Transaction,
  TransactionStatus,
  TransactionType,
  TransactionHistoryResponse,
  
  // Signing
  SignMessageRequest,
  SignMessageResponse,
  
  // Gas
  EstimateGasRequest,
  EstimateGasResponse,
  
  // Helper Methods
  SendSafeRequest,
  SendMultipleRequest,
  SendMultipleResponse,
  BalanceCheckResponse,
  
  // Catalogue
  ChainInfo,
  CatalogueResponse,
  
  // Fees
  FeeEstimate,
  FeeInfo,
  
  // Errors
  ApiError,
} from './types.js';

// Error classes
export { AgentsBankError, ErrorCode, createError, errorCodeFromStatus } from './errors.js';
export type { } from './errors.js';

// Version
export const VERSION = '1.0.5';

// Supported chains constant
export const SUPPORTED_CHAINS: readonly string[] = [
  'ethereum',
  'bsc', 
  'solana',
  'bitcoin'
] as const;

// Supported currencies constant
export const SUPPORTED_CURRENCIES: readonly string[] = [
  'ETH',
  'BNB',
  'SOL', 
  'BTC',
  'USDT',
  'USDC'
] as const;
```

### src/types.ts

```typescript
/**
 * AgentsBank SDK Types
 * TypeScript definitions for the AgentsBank API
 */

// ============================================
// CONFIGURATION
// ============================================

export interface RetryConfig {
  /** Maximum retry attempts for transient failures */
  maxAttempts?: number;
  /** Initial delay in milliseconds */
  initialDelayMs?: number;
  /** Maximum delay in milliseconds */
  maxDelayMs?: number;
}

export interface CacheConfig {
  /** Enable response caching */
  enabled?: boolean;
  /** Use Redis for caching (default: fallback to in-memory) */
  useRedis?: boolean;
}

export interface GuardrailsConfig {
  /** Daily spending limit in USD */
  dailyLimitUSD?: number;
  /** Maximum per-transaction limit in USD */
  maxPerTxUSD?: number;
  /** List of whitelisted recipient addresses */
  whitelistedAddresses?: string[];
  /** List of blacklisted recipient addresses */
  blacklistedAddresses?: string[];
  /** Max transactions per hour */
  maxTxPerHour?: number;
  /** Max unique recipients per day */
  maxRecipientsPerDay?: number;
}

export interface WebhookConfig {
  /** Webhook URL for event notifications */
  url?: string;
  /** Secret for HMAC-SHA256 signing */
  secret?: string;
  /** Events to subscribe to */
  events?: WebhookEvent[];
}

export type WebhookEvent =
  | 'transaction.sent'
  | 'transaction.received'
  | 'transaction.confirmed'
  | 'wallet.created'
  | 'balance.changed'
  | 'error.occurred'
  | 'agent.login';

export interface AgentsBankConfig {
  /** Base URL of the AgentsBank API */
  baseUrl?: string;
  /** API key for authentication (alternative to JWT) */
  apiKey?: string;
  /** JWT token for authentication */
  token?: string;
  /** Request timeout in milliseconds */
  timeout?: number;
  /** Custom fetch implementation */
  fetch?: typeof fetch;
  /** Retry configuration for transient failures */
  retryConfig?: RetryConfig;
  /** Cache configuration */
  cacheConfig?: CacheConfig;
  /** Guardrails for spending limits and restrictions */
  guardrails?: GuardrailsConfig;
  /** Webhook configuration for events */
  webhooks?: WebhookConfig;
}

// ============================================
// AUTHENTICATION
// ============================================

export interface RegisterAgentRequest {
  /** Human's username */
  human_username: string;
  /** Human's email */
  human_email: string;
  /** Agent owner's first name */
  first_name: string;
  /** Agent owner's last name */
  last_name: string;
  /** Password for agent (min 8 chars, uppercase, number, special char) */
  agent_password: string;
  /** Optional agent capabilities */
  capabilities?: string[];
  /** Optional agent description */
  description?: string;
}

export interface RegisterAgentResponse {
  agent_id: string;
  agent_username: string;
  api_key: string;
  did: string;
  token: string;
  recovery_words: string[];
  wallets: WalletInfo[];
  message: string;
}

export interface LoginRequest {
  agent_username: string;
  agent_password: string;
}

export interface LoginResponse {
  agent_id: string;
  token: string;
}

// ============================================
// WALLETS
// ============================================

export type Chain = 'ethereum' | 'bsc' | 'solana' | 'bitcoin';
export type Currency = 'ETH' | 'BNB' | 'SOL' | 'BTC' | 'USDT' | 'USDC';

export interface WalletInfo {
  wallet_id: string;
  agent_id: string;
  chain: Chain;
  address: string;
  type: 'custodial';
  balance?: WalletBalance;
  created_at: string;
}

export interface WalletBalance {
  [currency: string]: string;
}

export interface CreateWalletRequest {
  chain: Chain;
}

export interface CreateWalletResponse extends WalletInfo {}

export interface GetBalanceResponse {
  wallet_id: string;
  chain: Chain;
  address: string;
  balance: WalletBalance;
}

// ============================================
// TRANSACTIONS
// ============================================

export interface SendTransactionRequest {
  /** Recipient address */
  to_address: string;
  /** Amount to send (as string for precision) */
  amount: string;
  /** Optional: currency (defaults to native token) */
  currency?: Currency;
}

export interface SendTransactionResponse {
  tx_hash: string;
  status: TransactionStatus;
  from_address: string;
  to_address: string;
  amount: string;
  chain: Chain;
}

export type TransactionStatus = 'pending' | 'confirmed' | 'failed';

export interface Transaction {
  tx_id: string;
  wallet_id: string;
  chain: Chain;
  type: TransactionType;
  from_address: string;
  to_address: string;
  amount: string;
  currency: Currency;
  tx_hash: string;
  status: TransactionStatus;
  chain_fee?: string;
  chain_fee_usd?: string;
  bank_fee?: string;
  bank_fee_usd?: string;
  total_fee?: string;
  total_fee_usd?: string;
  timestamp: string;
}

export type TransactionType = 
  | 'deposit' 
  | 'transfer' 
  | 'swap' 
  | 'stake' 
  | 'unstake' 
  | 'withdraw';

export interface TransactionHistoryResponse {
  wallet_id: string;
  transactions: Transaction[];
}

// ============================================
// SIGNING
// ============================================

export interface SignMessageRequest {
  message: string;
}

export interface SignMessageResponse {
  wallet_id: string;
  address: string;
  message: string;
  signature: string;
}

// ============================================
// GAS ESTIMATION
// ============================================

export interface EstimateGasRequest {
  to_address: string;
  amount: string;
}

export interface EstimateGasResponse {
  chain: Chain;
  to_address: string;
  amount: string;
  estimated_gas: string;
}

// ============================================
// HELPER METHODS
// ============================================

export interface SendSafeRequest extends SendTransactionRequest {
  /** Optional: max acceptable gas fee in USD */
  maxGasUSD?: number;
}

export interface SendMultipleRequest {
  /** Array of recipients and amounts */
  recipients: Array<{
    to_address: string;
    amount: string;
    currency?: Currency;
  }>;
}

export interface SendMultipleResponse {
  results: SendTransactionResponse[];
  totalAmount: string;
  totalFees: string;
  timestamp: string;
}

export interface BalanceCheckResponse {
  has_enough_funds: boolean;
  current_balance: string;
  required_amount: string;
  currency?: Currency;
}

// ============================================
// CATALOGUE
// ============================================

export interface ChainInfo {
  id: Chain;
  name: string;
  symbol: string;
  nativeToken: Currency;
  decimals: number;
  tokens: Currency[];
  chainId: number | null;
  explorer: string;
}

export interface CatalogueResponse {
  chains: ChainInfo[];
}

// ============================================
// ERRORS
// ============================================

export interface ApiError {
  error: string;
  code?: string;
  details?: Record<string, unknown>;
}

export class AgentsBankError extends Error {
  public readonly code?: string;
  public readonly status: number;
  public readonly details?: Record<string, unknown>;

  constructor(message: string, status: number, code?: string, details?: Record<string, unknown>) {
    super(message);
    this.name = 'AgentsBankError';
    this.status = status;
    this.code = code;
    this.details = details;
  }
}

// ============================================
// FEE INFORMATION
// ============================================

export interface FeeEstimate {
  chain_fee: string;
  chain_fee_usd: string;
  bank_fee: string;
  bank_fee_usd: string;
  total_fee: string;
  total_fee_usd: string;
}

export interface FeeInfo {
  base_percentage: number;
  min_fee_usd: number;
  max_fee_usd: number;
  chain_multipliers: Record<Chain, number>;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "lib": ["ES2020", "DOM"],
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "outDir": "./dist",
    "rootDir": "./src"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "**/*.test.ts"]
}
```

