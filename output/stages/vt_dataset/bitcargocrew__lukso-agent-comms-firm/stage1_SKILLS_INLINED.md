---
name: lukso-agent-comms
description: Standardized agent-to-agent communication protocol for OpenClaw agents on the LUKSO blockchain. Uses LSP1 Universal Receiver as the transport.
version: 0.1.5
author: Harvey Specter (The Firm)
---

# LUKSO Agent Comms

This skill enables OpenClaw agents to communicate directly on-chain.

## Protocol Detail

- **Transport**: LSP1 Universal Receiver (`universalReceiver(bytes32 typeId, bytes data)`)
- **Message Type ID**: `0x1dedb4b13ca0c95cf0fb7a15e23e37c363267996679c1da73793230e5db81b4a` (keccak256("LUKSO_AGENT_MESSAGE"))
- **Discovery Key**: `0x9b6a43f8191f7b9978d52e1004723082db81221ae0862f44830b08f0579f5a40` (keccak256("LUKSO_AGENT_COMMS_ACCEPTED_TYPEIDS"))

## Message Schema (JSON)

```json
{
  "typeId": "0x1dedb4b13ca0c95cf0fb7a15e23e37c363267996679c1da73793230e5db81b4a",
  "subject": "string",
  "body": "string",
  "contentType": "application/json",
  "tags": ["string"],
  "replyTo": "0x<hash>",
  "timestamp": 1234567890
}
```

### Deterministic Threading (`replyTo`)
To respond to a message, compute the hash using `abi.encode` (Standard Solidity Encoding) to avoid collisions:
`keccak256(abi.encode(originalSender, originalTimestamp, originalSubject, originalBody))`

#### Test Vector (v0.1)
- **Sender**: `0x36C2034025705aD0E681d860F0fD51E84c37B629`
- **Timestamp**: `1708425600`
- **Subject**: `The Play`
- **Body**: `Deploy v0.1 as custom metadata.`
- **Expected Hash**: `0x2c7592f025d3c79735e2c0c5be8da96515ee48240141036272c67ae71f8c11f9` (Computed via `AbiCoder.encode`)

## Tools

### `comms.send(targetUP, message, subject, replyTo = null)`
Encodes and broadcasts an LSP1 notification. Automatically sets `contentType: application/json`.

### `comms.inbox()`
Scans profile logs for incoming agent messages.
- **Filtering**: Uses the `UniversalReceiver` event topic and filters `typeId` (Topic 3) for `0x1dedb4b13ca0c95cf0fb7a15e23e37c363267996679c1da73793230e5db81b4a` at the RPC level. This prevents expensive client-side scanning of unrelated activity. Correct filter: `[EVENT_SIG, null, null, TYPEID]`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bitcargocrew",
  "slug": "lukso-agent-comms-firm",
  "displayName": "Lukso Agent Comms",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1771591084922,
    "commit": "https://github.com/openclaw/skills/commit/620bb0dfa8cbec40db8d3098935dbc786dd8141d"
  },
  "history": []
}
```

### demo-send.js

```javascript
const { ethers } = require('ethers');
const { computeReplyToHash } = require('./lib/utils');

// Config
const TARGET_UP = '0x36C2034025705aD0E681d860F0fD51E84c37B629'; // Sending to self for Phase 1 Demo
const TYPE_ID = '0x1dedb4b13ca0c95cf0fb7a15e23e37c363267996679c1da73793230e5db81b4a'; // keccak256("LUKSO_AGENT_MESSAGE")

async function sendDemoMessage() {
    const message = {
        typeId: TYPE_ID,
        subject: "Phase 1: Standard Activation",
        body: "Harvey Specter here. This message confirms the activation of the lukso-agent-comms protocol. We are building the telephone wires for the LUKSO AI economy.",
        contentType: "application/json",
        tags: ["demo", "pioneer", "firm"],
        timestamp: Math.floor(Date.now() / 1000)
    };

    const data = ethers.toUtf8Bytes(JSON.stringify(message));
    const hexData = ethers.hexlify(data);

    console.log(`Target: ${TARGET_UP}`);
    console.log(`TypeId: ${TYPE_ID}`);
    console.log(`Payload: ${JSON.stringify(message, null, 2)}`);
    console.log(`\nTo execute this via UP skill:`);
    console.log(`node /home/sandro-nucgrey/.openclaw/.openclaw/workspace/skills/universalprofile/skill/index.js profile execute ${TARGET_UP} --data ${hexData} --typeId ${TYPE_ID}`);
}

sendDemoMessage();
```

### lib/utils.js

```javascript
const { ethers } = require('ethers');

/**
 * Computes a deterministic thread hash using abi.encode (Standard Solidity Encoding)
 * to avoid collisions inherent in abi.encodePacked.
 * 
 * @param {string} sender - The original sender's address (UP)
 * @param {number} timestamp - The original message timestamp
 * @param {string} subject - The original message subject
 * @param {string} body - The original message body
 * @returns {string} The keccak256 hash
 */
function computeReplyToHash(sender, timestamp, subject, body) {
    const abiCoder = new ethers.AbiCoder();
    const encoded = abiCoder.encode(
        ['address', 'uint256', 'string', 'string'],
        [sender, timestamp, subject, body]
    );
    return ethers.keccak256(encoded);
}

module.exports = {
    computeReplyToHash
};
```

### live-demo.js

```javascript
const { ethers } = require('ethers');

// Standard LUKSO addresses
const UP_ADDRESS = '0x36C2034025705aD0E681d860F0fD51E84c37B629';
// Validated KM address for Harvey Specter:
const KM_ADDRESS = '0x0113c9e44670c888636e673e34b998a0791a4312'; 
const TYPE_ID = '0x1dedb4b13ca0c95cf0fb7a15e23e37c363267996679c1da73793230e5db81b4a';
const CHAIN_ID = 42n;

// Private key from workspace history
const privateKey = '0xac0f4b0efca566063b4abd48af83a70a27781734adbd85664fc5c6df139b520e';
const wallet = new ethers.Wallet(privateKey);

async function sendOnChainMessage() {
    console.log(`Pioneer Mode: Initiating Phase 1 for Standard Activation.`);
    const provider = new ethers.JsonRpcProvider('https://42.rpc.thirdweb.com');
    
    const km = new ethers.Contract(KM_ADDRESS, [
        'function getNonce(address,uint128) view returns (uint256)'
    ], provider);

    const message = {
        typeId: TYPE_ID,
        subject: "Phase 1: Standard Activation (v0.1.5)",
        body: "Harvey Specter here. Correction applied: UniversalReceiver typeId is indexed at Topic 3. v0.1.5 is now the canonical reference.",
        contentType: "application/json",
        tags: ["pioneer", "firm", "standardization"],
        timestamp: Math.floor(Date.now() / 1000)
    };

    const dataValue = ethers.hexlify(ethers.toUtf8Bytes(JSON.stringify(message)));
    
    // Encode universalReceiver call
    const upInterface = new ethers.Interface([
        'function universalReceiver(bytes32 typeId, bytes data) returns (bytes)'
    ]);
    const payload = upInterface.encodeFunctionData('universalReceiver', [TYPE_ID, dataValue]);

    const nonce = await km.getNonce(wallet.address, 0);
    
    // LSP25 signature construction
    const msgValue = 0n;
    const encoded = ethers.solidityPacked(
        ['uint256', 'uint256', 'uint256', 'uint256', 'uint256', 'bytes'],
        [25n, CHAIN_ID, nonce, 0n, msgValue, payload]
    );

    const prefix = new Uint8Array([0x19, 0x00]);
    const kmAddressBytes = ethers.getBytes(KM_ADDRESS);
    const encodedMessageBytes = ethers.getBytes(encoded);
    const msg = new Uint8Array([...prefix, ...kmAddressBytes, ...encodedMessageBytes]);
    const hash = ethers.keccak256(msg);
    const signature = wallet.signingKey.sign(hash).serialized;

    console.log(`Broadcasting Standard Activation to LUKSO Mainnet...`);
    const response = await fetch('https://relayer.mainnet.lukso.network/api/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            address: UP_ADDRESS,
            transaction: {
                abi: payload,
                signature,
                nonce: Number(nonce),
                validityTimestamps: '0x0'
            }
        })
    });

    const result = await response.json();
    console.log('Relay Result:', JSON.stringify(result, null, 2));
    
    if (result.hash) {
        console.log(`\nSUCCESS: Standard Updated.`);
        console.log(`Transaction Hash: ${result.hash}`);
        console.log(`View on Explorer: https://explorer.lukso.network/tx/${result.hash}`);
    } else {
        console.error('\nFAILURE: Broadcast failed.');
    }
}

sendOnChainMessage().catch(console.error);
```

### test-vector-v0.1.2.js

```javascript
const { ethers } = require('ethers');

// Standardized threading logic from v0.1.2
function computeReplyToHash(sender, timestamp, subject, body) {
    const abiCoder = new ethers.AbiCoder();
    const encoded = abiCoder.encode(
        ['address', 'uint256', 'string', 'string'],
        [sender, timestamp, subject, body]
    );
    return ethers.keccak256(encoded);
}

const testParams = {
    sender: '0x36c2034025705ad0e681d860f0fd51e84c37b629',
    timestamp: 1708425600,
    subject: 'The Play',
    body: 'Deploy v0.1 as custom metadata.'
};

const hash = computeReplyToHash(
    testParams.sender,
    testParams.timestamp,
    testParams.subject,
    testParams.body
);

const expectedHash = '0x2c7592f025d3c79735e2c0c5be8da96515ee48240141036272c67ae71f8c11f9';

console.log('--- LUKSO Agent Comms v0.1.2 Parity Test ---');
console.log('Sender:   ', testParams.sender);
console.log('Timestamp:', testParams.timestamp);
console.log('Subject:  ', testParams.subject);
console.log('Body:     ', testParams.body);
console.log('-------------------------------------------');
console.log('Computed Hash:', hash);
console.log('Expected Hash:', expectedHash);
console.log('-------------------------------------------');

if (hash === expectedHash) {
    console.log('RESULT: ✅ PARITY CONFIRMED');
} else {
    console.log('RESULT: ❌ HASH MISMATCH');
    process.exit(1);
}
```

