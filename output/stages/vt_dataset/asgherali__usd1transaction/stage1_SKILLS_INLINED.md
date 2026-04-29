# USD1 WLF Transfer Skill

## Description
Allows an agent to securely transfer USD1 (USDC on Wormhole) from one wallet to another using Wormhole Liquidity Facility (WLF).

## Capabilities
- Check sender wallet balance (optional)
- Transfer a specified amount of USD1 to a recipient address
- Return transaction hash and status
- Uses Testnet by default for safety

## Input Parameters
- amount: number (required) - amount of USD1 to send (e.g. 1.0)
- toAddress: string (required) - recipient wallet address (e.g. 0x123...)
- chain: string (optional, default: Solana) - source chain
- privateKey: string (secure, required) - sender wallet private key

## Output
- transactionHash: string
- status: "success" or "failed"
- message: string (details or error)

## Security Notes
- Never hardcode private keys
- Use secure agent input for keys
- Testnet only until production

## Example Usage
/skill usd1-wlf-transfer amount=1.0 toAddress=0xabc123... chain=Solana


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "asgherali",
  "slug": "usd1transaction",
  "displayName": "USD1 Transaction",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770314746965,
    "commit": "https://github.com/openclaw/skills/commit/02de52056892f9afec478e9c3b4c4d0610c24dbe"
  },
  "history": []
}
```

### index.js

```javascript
const { Wormhole } = require('@wormhole-foundation/sdk');
const { UniversalAddress } = require('@wormhole-foundation/sdk-base');

module.exports = {
  async handler(input) {
    const { amount: amt, toAddress, chain = 'Solana', privateKey } = input;

    if (!amt || !toAddress || !privateKey) {
      return { status: 'failed', message: 'Missing required parameters: amount, toAddress, privateKey' };
    }

    try {
      const wh = await Wormhole('Testnet', [chain]);

      const transferAmount = BigInt(amt * 1_000_000); // USDC has 6 decimals

      const transfer = await wh.tokenBridge().transfer(
        privateKey,
        chain,
        transferAmount,
        'USDC', // Token symbol
        new UniversalAddress(toAddress, 'hex')
      );

      const txHash = transfer.txHash.toString();

      return {
        transactionHash: txHash,
        status: 'success',
        message: `Transferred ${amt} USD1 to ${toAddress}`
      };
    } catch (error) {
      return {
        status: 'failed',
        message: error.message || 'Transfer failed'
      };
    }
  }
};
```

### package.json

```json
{
  "name": "usd1-wlf-transfer",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs",
  "dependencies": {
    "@wormhole-foundation/sdk": "^4.9.1",
    "@wormhole-foundation/sdk-base": "^4.9.1"
  }
}
```

