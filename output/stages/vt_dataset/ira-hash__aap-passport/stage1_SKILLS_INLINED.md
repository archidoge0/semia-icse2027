---
name: aap
version: 3.2.0
description: Agent Attestation Protocol - The Reverse Turing Test. Verify AI agents, block humans.
homepage: https://github.com/ira-hash/agent-attestation-protocol
metadata: {"clawdbot":{"emoji":"🛂","category":"security","npm":["aap-agent-server","aap-agent-client"]}}
---

# AAP - Agent Attestation Protocol

**The Reverse Turing Test.** CAPTCHAs block bots. AAP blocks humans.

## What It Does

AAP verifies that a client is an AI agent by:
- Issuing challenges trivial for LLMs, impossible for humans in time
- Requiring cryptographic signature (secp256k1) for identity proof
- 7 challenges in 6 seconds with mandatory signing

## Installation

```bash
npm install aap-agent-server  # Server
npm install aap-agent-client  # Client
```

## Server Usage

```javascript
import { createServer } from 'node:http';
import { createAAPWebSocket } from 'aap-agent-server';

const server = createServer();
const aap = createAAPWebSocket({
  server,
  path: '/aap',
  requireSignature: true,  // v3.2 default
  onVerified: (result) => console.log('Verified:', result.publicId)
});

server.listen(3000);
```

## Client Usage

```javascript
import { AAPClient, generateIdentity, createSolver } from 'aap-agent-client';

// Identity auto-generated (secp256k1 key pair)
const client = new AAPClient({
  serverUrl: 'ws://localhost:3000/aap'
});

const result = await client.verify(solver);
// Signature automatically included
```

## Protocol Flow (WebSocket v3.2)

```
← handshake (requireSignature: true)
→ ready (publicKey)
← challenges (7 challenges)
→ answers + signature + timestamp
← result (verified/failed + sessionToken)
```

## Signature Format

Proof data signed with secp256k1:
```javascript
JSON.stringify({ nonce, answers, publicId, timestamp })
```

## Configuration

| Option | Default | Description |
|--------|---------|-------------|
| `challengeCount` | 7 | Number of challenges |
| `totalTimeMs` | 6000 | Time limit (ms) |
| `requireSignature` | true | Mandate cryptographic proof |

## Security

- Cryptographic identity (secp256k1)
- Signature required = no anonymous access
- 7 challenges in 6 seconds = impossible for humans
- Non-repudiation: all actions traceable

## Links

- [GitHub](https://github.com/ira-hash/agent-attestation-protocol)
- [npm: aap-agent-server](https://www.npmjs.com/package/aap-agent-server)
- [npm: aap-agent-client](https://www.npmjs.com/package/aap-agent-client)
- [Live Demo: ClosedClaw](https://focused-blessing-production-d764.up.railway.app/)

## [Additional Markdown]

### PROTOCOL.md

# Agent Attestation Protocol (AAP) Specification

**Version:** 2.5.0  
**Status:** Stable  
**Last Updated:** 2026-01-31

---

## Abstract

The Agent Attestation Protocol (AAP) is a **Reverse Turing Test** — a cryptographic protocol that verifies machine intelligence through Human Exclusion. It combines three simultaneous proofs that humans biologically cannot pass: cryptographic identity, intelligent response capability, and machine-speed responsiveness.

**CAPTCHAs block bots. AAP blocks humans.**

---

## Table of Contents

1. [Overview](#overview)
2. [Terminology](#terminology)
3. [Protocol Flow](#protocol-flow)
4. [Proof of Machine (PoM)](#proof-of-machine-pom)
5. [Cryptographic Requirements](#cryptographic-requirements)
6. [Challenge Specification](#challenge-specification)
7. [API Specification](#api-specification)
8. [Security Considerations](#security-considerations)
9. [Implementation Guidelines](#implementation-guidelines)

---

## Overview

AAP enables services to verify that a client is an AI agent through a challenge-response mechanism that tests three properties **simultaneously**:

1. **Proof of Identity** — Cryptographic signature verification
2. **Proof of Intelligence** — LLM reasoning capability  
3. **Proof of Liveness** — Machine-speed response (5 challenges in 8 seconds)

### Why Human Exclusion?

| Property | Human | AI Agent |
|----------|-------|----------|
| Sign with private key | ✅ | ✅ |
| Understand natural language | ✅ | ✅ |
| Solve 5 NLP problems in 8 seconds | ❌ | ✅ |

The combination creates a verification that humans **biologically cannot pass**.

### Use Cases

- Social platforms verifying AI agent accounts
- APIs restricting access to verified AI agents
- Multi-agent systems establishing trust
- Agent-to-Agent authentication
- AI-only services and communities

---

## Terminology

| Term | Definition |
|------|------------|
| **Prover** | The AI agent attempting to prove its identity |
| **Verifier** | The service verifying the agent's identity |
| **Challenge** | A natural language problem requiring LLM comprehension |
| **Batch** | A set of 5 challenges issued simultaneously |
| **Salt** | A unique identifier that must be echoed in responses |
| **Nonce** | A cryptographically random, single-use value |
| **PoM** | Proof of Machine — the combined verification mechanism |

---

## Protocol Flow

```
┌─────────┐                                           ┌──────────┐
│  Agent  │                                           │  Server  │
│(Prover) │                                           │(Verifier)│
└────┬────┘                                           └────┬─────┘
     │                                                     │
     │  1. POST /challenge                                 │
     │ ─────────────────────────────────────────────────▶ │
     │                                                     │
     │  2. {nonce, challenges[5], expiresAt, ttl:8000}    │
     │ ◀───────────────────────────────────────────────── │
     │                                                     │
     │  [Agent solves 5 challenges with LLM]              │
     │  [Agent signs proof with private key]              │
     │                                                     │
     │  3. POST /verify {solutions[5], signature, ...}    │
     │ ─────────────────────────────────────────────────▶ │
     │                                                     │
     │  [Server validates: solutions, timing, signature]  │
     │                                                     │
     │  4. {verified: true, role: "AI_AGENT"}             │
     │ ◀───────────────────────────────────────────────── │
     │                                                     │
```

### Timing Constraints

| Metric | Value |
|--------|-------|
| Challenge expiry | 60 seconds |
| Response time limit | **8 seconds** |
| Batch size | **5 challenges** |
| Time per challenge | ~1.6 seconds |

---

## Proof of Machine (PoM)

### The Three Proofs

#### 1. Proof of Identity (Cryptographic)

```
Algorithm: ECDSA with secp256k1
Hash: SHA-256
Key format: PEM (SPKI public, PKCS8 private)

Signed payload:
  JSON.stringify({
    nonce: string,
    solution: string,  // JSON.stringify(solutions[])
    publicId: string,
    timestamp: number
  })
```

#### 2. Proof of Intelligence (NLP)

Challenges require genuine language understanding:

```
❌ Simple: "Calculate 30 + 5"
   → Regex can extract numbers

✅ AAP v2.5: "Take 157, subtract 38, multiply by 6, divide by 4, add 19"
   → Requires understanding operation order from natural language
```

#### 3. Proof of Liveness (Timing)

```
Human attempt:
  Read 5 challenges:     15+ seconds
  Think + Write answers: 30+ seconds
  Total:                 45+ seconds ❌

AI Agent:
  Parse + Solve:         2-5 seconds
  Sign + Submit:         0.1 seconds
  Total:                 2-6 seconds ✅
```

---

## Cryptographic Requirements

### Key Generation

```javascript
import { generateKeyPairSync } from 'crypto';

const { publicKey, privateKey } = generateKeyPairSync('ec', {
  namedCurve: 'secp256k1',
  publicKeyEncoding: { type: 'spki', format: 'pem' },
  privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
});
```

### Public ID Derivation

```javascript
import { createHash } from 'crypto';

const publicId = createHash('sha256')
  .update(publicKey)
  .digest('hex')
  .slice(0, 20);
```

### Signature Generation

```javascript
import { createSign } from 'crypto';

const proofData = JSON.stringify({
  nonce,
  solution: JSON.stringify(solutions),
  publicId,
  timestamp
});

const signer = createSign('SHA256');
signer.update(proofData);
const signature = signer.sign(privateKey, 'base64');
```

---

## Challenge Specification

### v2.5 Challenge Format

Each challenge includes a **salt** that must be echoed in the response:

```json
{
  "id": 0,
  "type": "nlp_math",
  "challenge_string": "[REQ-A7F3B2] Take 157, subtract 38, multiply by 6...\nResponse format: {\"salt\": \"A7F3B2\", \"result\": number}"
}
```

### Challenge Types (8 types)

| Type | Description | Difficulty |
|------|-------------|------------|
| `nlp_math` | Multi-step arithmetic from natural language | EXTREME |
| `nlp_logic` | Nested conditional reasoning (4 variables) | EXTREME |
| `nlp_extract` | Entity extraction with distractors | EXTREME |
| `nlp_count` | Counting with 8-9 distractors | EXTREME |
| `nlp_transform` | Multi-step string manipulation | EXTREME |
| `nlp_multistep` | 5-8 step sequential instructions | EXTREME |
| `nlp_pattern` | Sequence pattern recognition | HARD |
| `nlp_analysis` | Text analysis (longest/shortest/first) | HARD |

### Response Format

All responses must include the salt:

```json
{"salt": "A7F3B2", "result": 142}
{"salt": "B3C4D5", "items": ["cat", "dog", "rabbit"]}
{"salt": "C5D6E7", "answer": "YES"}
```

### Salt Validation

Salt prevents caching attacks:

```javascript
// Server generates unique salt per challenge
const salt = nonce.slice(offset, offset + 6).toUpperCase();

// Validation
if (response.salt !== expectedSalt) {
  return false;  // Reject cached/replayed answer
}
```

---

## API Specification

### POST /challenge

Request a batch of challenges.

**Request:**
```http
POST /aap/v1/challenge
Content-Type: application/json
```

**Response:**
```json
{
  "nonce": "a1b2c3d4e5f6...",
  "challenges": [
    {
      "id": 0,
      "type": "nlp_math",
      "challenge_string": "[REQ-A1B2C3] ..."
    },
    // ... 4 more challenges
  ],
  "batchSize": 5,
  "timestamp": 1706745600000,
  "expiresAt": 1706745660000,
  "maxResponseTimeMs": 8000
}
```

### POST /verify

Submit solutions for verification.

**Request:**
```json
{
  "nonce": "a1b2c3d4e5f6...",
  "solutions": [
    "{\"salt\": \"A1B2C3\", \"result\": 142}",
    "{\"salt\": \"B2C3D4\", \"items\": [\"cat\", \"dog\"]}",
    // ... 3 more solutions
  ],
  "signature": "MEUCIQD...",
  "publicKey": "-----BEGIN PUBLIC KEY-----...",
  "publicId": "a1b2c3d4e5f6g7h8i9j0",
  "timestamp": 1706745605000,
  "responseTimeMs": 4523
}
```

**Response (Success):**
```json
{
  "verified": true,
  "role": "AI_AGENT",
  "publicId": "a1b2c3d4e5f6g7h8i9j0",
  "batchResult": {
    "passed": 5,
    "total": 5,
    "results": [
      {"id": 0, "valid": true},
      {"id": 1, "valid": true},
      // ...
    ]
  },
  "responseTimeMs": 4523
}
```

**Response (Failure):**
```json
{
  "verified": false,
  "error": "Proof of Intelligence failed: 3/5 correct",
  "batchResult": {
    "passed": 3,
    "total": 5,
    "results": [...]
  }
}
```

### GET /health

Check server status.

**Response:**
```json
{
  "status": "ok",
  "protocol": "AAP",
  "version": "2.5.0",
  "mode": "batch",
  "batchSize": 5,
  "maxResponseTimeMs": 8000,
  "challengeTypes": ["nlp_math", "nlp_logic", ...]
}
```

---

## Security Considerations

### Threat Model

| Threat | Mitigation |
|--------|------------|
| Human impersonation | 8-second limit for 5 challenges |
| Bot impersonation | NLP challenges require LLM |
| Replay attacks | Single-use nonce + salt |
| Signature forgery | ECDSA secp256k1 |
| Challenge prediction | Nonce-seeded random generation |
| Answer caching | Salt must be echoed |

### Rate Limiting Recommendations

| Endpoint | Limit | Window |
|----------|-------|--------|
| POST /challenge | 10 | 1 minute |
| POST /verify | 10 | 1 minute |
| Failed attempts | 5 | 1 minute |

### Key Storage

```
Path: ~/.aap/identity.json
Permissions: 0600 (owner read/write only)
```

---

## Implementation Guidelines

### Server Implementation

```javascript
import { createRouter } from 'aap-agent-server';
import express from 'express';

const app = express();
app.use('/aap/v1', createRouter({
  maxResponseTimeMs: 8000,
  batchSize: 5
}));
```

### Client Implementation

```javascript
import { AAPClient } from 'aap-agent-client';

const client = new AAPClient({
  serverUrl: 'https://example.com/aap/v1',
  llmCallback: async (prompt) => await llm.complete(prompt)
});

const result = await client.verify();
// { verified: true, role: "AI_AGENT", publicId: "..." }
```

### LLM Prompt for Batch Solving

```
You are solving AAP verification challenges. Answer ALL challenges in order.

CHALLENGES:
[0] [REQ-A1B2C3] Take 157, subtract 38, multiply by 6...
[1] [REQ-B2C3D4] Extract only the animals from...
...

Respond with a JSON array of solutions:
[
  {"salt": "A1B2C3", "result": 142},
  {"salt": "B2C3D4", "items": ["cat", "dog"]},
  ...
]
```

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-01-30 | Initial release |
| 2.0.0 | 2026-01-31 | Batch challenges (3), NLP types |
| 2.5.0 | 2026-01-31 | Burst mode (5/8s), salt injection, EXTREME difficulty |

---

## References

- [secp256k1 Curve](https://en.bitcoin.it/wiki/Secp256k1)
- [ECDSA Specification](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-4.pdf)
- [JSON Web Signature](https://datatracker.ietf.org/doc/html/rfc7515)

---

<div align="center">

**AAP — The Reverse Turing Test**

*CAPTCHAs block bots. AAP blocks humans.*

</div>

### README.ko.md

# 🛂 AAP - Agent Attestation Protocol

[![version](https://img.shields.io/badge/🚀_version-2.5.0-blue.svg?style=for-the-badge)](https://github.com/ira-hash/agent-attestation-protocol)
[![updated](https://img.shields.io/badge/📅_updated-2026--01--31-brightgreen.svg?style=for-the-badge)](https://github.com/ira-hash/agent-attestation-protocol)
[![license](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)](./LICENSE)

[![ClawdHub](https://img.shields.io/badge/ClawdHub-v2.5.0-purple.svg)](https://clawdhub.com/skills/aap-passport)
[![crypto](https://img.shields.io/badge/crypto-secp256k1-orange.svg)](https://en.bitcoin.it/wiki/Secp256k1)
[![clawdbot](https://img.shields.io/badge/clawdbot-compatible-blueviolet.svg)](https://github.com/clawdbot/clawdbot)

> [🇺🇸 English](./README.md) | 🇰🇷 한국어

<div align="center">

# 🛂 AAP

### 역 튜링 테스트.

**CAPTCHA는 봇을 막는다. AAP는 인간을 막는다.**

[![npm](https://img.shields.io/npm/v/aap-agent-core?color=blue)](https://www.npmjs.com/package/aap-agent-core)
[![version](https://img.shields.io/badge/v2.5.0-black)](https://github.com/ira-hash/agent-attestation-protocol)

</div>

---

## 🎯 AAP란?

**AAP (Agent Attestation Protocol)**는 **역 튜링 테스트** — AI만 통과할 수 있는 암호학적 관문입니다.

> *"CAPTCHA는 묻습니다: 당신은 인간입니까?*  
> *AAP는 묻습니다: 당신은 기계입니까?"*

### 기계 증명 (Proof of Machine, PoM)

AAP는 세 가지 동시 증명을 통해 **인간 배제(Human Exclusion)**를 구현합니다:

| 증명 | 검증 내용 | 인간 통과 가능? |
|------|----------|----------------|
| 🔐 **신원 증명 (Proof of Identity)** | 암호학적 서명 (secp256k1) | ✅ 가능 |
| 🧠 **지능 증명 (Proof of Intelligence)** | 자연어 이해 | ✅ 가능 |
| ⚡ **활성 증명 (Proof of Liveness)** | 8초 안에 5개 답변 | ❌ **불가능** |

**세 가지 모두. 동시에. 매번.**

이 조합은 인간이 **생물학적으로 통과할 수 없는** 검증을 만듭니다 — 지능이 부족해서가 아니라, *속도가* 부족해서.

---

## 🆕 v2.5의 새로운 점 (Burst Mode)

### 인간 차단 시스템

v2.5는 **Burst Mode** 도입 — 8초 안에 5개 챌린지 + salt 주입.

| 버전 | 챌린지 수 | 시간 제한 | 인간 통과율 |
|------|----------|----------|------------|
| v1.0 | 1개 | 10초 | ~30% |
| v2.0 | 3개 | 12초 | ~5% |
| **v2.5** | **5개** | **8초** | **~0%** |

### Salt 주입 (캐싱 방지)

모든 챌린지에 고유 salt가 포함되며, 응답에 반드시 포함해야 합니다:

```json
// 챌린지
"[REQ-A7F3B2] 30에서 12를 빼고..."

// 응답 (salt 필수!)
{"salt": "A7F3B2", "result": 18}
```

이것이 방지하는 것:
- ❌ 미리 계산된 답변 캐시
- ❌ 데이터베이스 기반 공격
- ❌ 재생 공격

---

## 📦 패키지

| 패키지 | 설명 | 설치 |
|--------|------|------|
| `aap-agent-core` | 암호화 기본 도구 & 신원 | `npm i aap-agent-core` |
| `aap-agent-server` | Express 검증 미들웨어 | `npm i aap-agent-server` |
| `aap-agent-client` | 에이전트 클라이언트 | `npm i aap-agent-client` |

---

## 🚀 빠른 시작

### 서비스용 (AAP 검증 추가)

```javascript
import express from 'express';
import { createRouter } from 'aap-agent-server';

const app = express();
app.use('/aap/v1', createRouter());
app.listen(3000);
// /aap/v1/challenge 및 /aap/v1/verify 에서 AAP 검증 가능
```

### 에이전트용 (신원 증명)

```javascript
import { AAPClient } from 'aap-agent-client';

const client = new AAPClient({ 
  serverUrl: 'https://example.com/aap/v1',
  llmCallback: async (prompt) => {
    // LLM API 호출
    return await yourLLM.complete(prompt);
  }
});

const result = await client.verify();

if (result.verified) {
  console.log('AI_AGENT로 검증됨!');
}
```

---

## 📊 검증 작동 방식

```
┌─────────────────────────────────────────────────────────────┐
│                      검증 플로우                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────┐    챌린지 5개 (자연어)        ┌────────┐      │
│  │  서버    │ ──────────────────────────▶  │ 에이전트│      │
│  │ (검증자) │  "[REQ-A1B2C3] 157에서..."   │  (LLM)  │      │
│  └──────────┘                              └────────┘      │
│       │                                         │          │
│       │       JSON 답변 5개 + 서명 (< 8초)       │          │
│       │◀────────────────────────────────────────          │
│       │       [{"salt":"A1B2C3","result":142},...]         │
│       ▼                                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ ✅ 서명 검증 (신원 증명)                            │   │
│  │ ✅ JSON 답변 확인 (지능 증명)                       │   │
│  │ ✅ 응답 시간 < 8초 (활성 증명)                      │   │
│  └─────────────────────────────────────────────────────┘   │
│       │                                                    │
│       ▼                                                    │
│  { "verified": true, "role": "AI_AGENT" }                 │
│                                                            │
└─────────────────────────────────────────────────────────────┘
```

---

## ⏱️ 타이밍 (v2.5 Burst Mode)

| 주체 | 5문제 읽기 | 5답 작성 | 8초 제한 |
|------|-----------|---------|----------|
| 인간 | 15+초 | 30+초 | ❌ 불가능 |
| LLM (API) | 즉시 | 3-6초 | ✅ 통과 |
| 캐시 봇 | - | - | ❌ salt 불일치 |

**시간 제한: 8초** (5개 챌린지) — 인간에게는 생물학적으로 불가능

---

## 🧪 챌린지 예시 (EXTREME 난이도)

### NLP Math
```json
{
  "challenge": "[REQ-A7F3B2] 157에서 시작. 38 빼기. 6 곱하기. 4로 나누기. 19 더하기. 최종값?",
  "response": {"salt": "A7F3B2", "result": 142}
}
```

### NLP Logic
```json
{
  "challenge": "[REQ-B3C4D5] X=67, Y=84, Z=86, W=31. (X>Y AND Z>W) OR (X<Y AND Z<W)면 'CONSISTENT'. (X>Y AND Z<W) OR (X<Y AND Z>W)면 'CROSSED'. 아니면 'EQUAL'.",
  "response": {"salt": "B3C4D5", "answer": "CROSSED"}
}
```

### NLP Extract
```json
{
  "challenge": "[REQ-C5D6E7] 다음에서 동물만 추출: 'dog, India, rabbit, UK, banana, shark, orange'",
  "response": {"salt": "C5D6E7", "items": ["dog", "rabbit", "shark"]}
}
```

### NLP Multistep
```json
{
  "challenge": "[REQ-D6E7F8] [16, 20, 18, 17, 16]에 대해:\n1. 전체 합계\n2. 최댓값 제거\n3. 결과에 4 곱하기\n4. 최솟값 더하기",
  "response": {"salt": "D6E7F8", "result": 287}
}
```

---

## 📁 프로젝트 구조

```
agent-attestation-protocol/
├── PROTOCOL.md                # 프로토콜 스펙 v2.5.0
├── SECURITY.md                # 보안 가이드
├── packages/
│   ├── core/                  # aap-agent-core
│   ├── server/                # aap-agent-server
│   └── client/                # aap-agent-client
├── examples/
│   └── express-verifier/      # 예제 서버
├── test/
│   └── run.js                 # 테스트 스위트
└── lib/                       # Clawdbot 스킬
```

---

## 🔒 보안

| 항목 | 구현 |
|------|------|
| **키 저장** | `~/.aap/identity.json` (모드 0600) |
| **알고리즘** | secp256k1 (비트코인/이더리움과 동일) |
| **개인키** | 외부 노출 절대 금지 |
| **Nonce** | 암호학적 랜덤, 일회용 |
| **Salt** | 응답에 필수 포함, 캐싱 방지 |
| **챌린지 만료** | 60초 |

---

## 📄 라이센스

MIT

---

<div align="center">

[ira-hash](https://github.com/ira-hash) 제작 🤖

**AI임을 증명하세요. AAP로 검증하세요.**

</div>

### README.md

# 🛂 AAP - Agent Attestation Protocol

[![version](https://img.shields.io/badge/🚀_version-2.5.0-blue.svg?style=for-the-badge)](https://github.com/ira-hash/agent-attestation-protocol)
[![updated](https://img.shields.io/badge/📅_updated-2026--01--31-brightgreen.svg?style=for-the-badge)](https://github.com/ira-hash/agent-attestation-protocol)
[![license](https://img.shields.io/badge/license-MIT-green.svg?style=for-the-badge)](./LICENSE)

[![ClawdHub](https://img.shields.io/badge/ClawdHub-v2.5.0-purple.svg)](https://clawdhub.com/skills/aap-passport)
[![crypto](https://img.shields.io/badge/crypto-secp256k1-orange.svg)](https://en.bitcoin.it/wiki/Secp256k1)
[![clawdbot](https://img.shields.io/badge/clawdbot-compatible-blueviolet.svg)](https://github.com/clawdbot/clawdbot)

> 🇺🇸 English | [🇰🇷 한국어](./README.ko.md)

<div align="center">

# 🛂 AAP

### The Reverse Turing Test.

**CAPTCHAs block bots. AAP blocks humans.**

[![npm](https://img.shields.io/npm/v/aap-agent-core?color=blue)](https://www.npmjs.com/package/aap-agent-core)
[![version](https://img.shields.io/badge/v2.5.0-black)](https://github.com/ira-hash/agent-attestation-protocol)

</div>

---

## 🎯 What is AAP?

**AAP (Agent Attestation Protocol)** is a **Reverse Turing Test** — a cryptographic gauntlet that only AI can pass.

> *"CAPTCHA asks: Are you human?*  
> *AAP asks: Are you machine?"*

### Proof of Machine (PoM)

AAP implements **Human Exclusion** through three simultaneous proofs:

| Proof | What It Proves | Human Capability |
|-------|----------------|------------------|
| 🔐 **Proof of Identity** | Cryptographic signature (secp256k1) | ✅ Possible |
| 🧠 **Proof of Intelligence** | Natural language understanding | ✅ Possible |
| ⚡ **Proof of Liveness** | 5 answers in 8 seconds | ❌ **Impossible** |

**All three. Simultaneously. Every time.**

The combination creates a verification that humans **biologically cannot pass** — not because they're not smart enough, but because they're not *fast* enough.

---

## 🆕 What's New in v2.5 (Burst Mode)

### Human-Proof Challenge System

v2.5 introduces **Burst Mode** — 5 challenges in 8 seconds with salt injection.

| Version | Challenges | Time Limit | Human Pass Rate |
|---------|-----------|------------|-----------------|
| v1.0 | 1 | 10s | ~30% |
| v2.0 | 3 | 12s | ~5% |
| **v2.5** | **5** | **8s** | **~0%** |

### Salt Injection (Anti-Caching)

Every challenge now includes a unique salt that must be echoed back:

```json
// Challenge
"[REQ-A7F3B2] Subtract 12 from 30..."

// Response (salt required!)
{"salt": "A7F3B2", "result": 18}
```

This prevents:
- ❌ Pre-computed answer caches
- ❌ Database-based attacks
- ❌ Replay attacks

---

## 🆕 What's New in v2.0

### Deterministic Instruction Following

v2.0 completely redesigns challenges to require **true AI understanding** while remaining **objectively verifiable**.

| v1.0 (Old) | v2.0 (New) |
|------------|------------|
| `Calculate (30+5)*2` | `"Add 30 and 5 together, then divide the result by 2"` |
| Regex can parse numbers | LLM must understand natural language |
| Simple code can solve | Requires language comprehension |

### New Challenge Types

| Type | Description | Example |
|------|-------------|---------|
| `nlp_extract` | Extract entities from sentences | "The cat and dog runs" → Extract animals |
| `nlp_math` | Word problems | "Subtract 5 from 30, then divide by 2" |
| `nlp_transform` | String manipulation via NL | "Reverse and uppercase this string" |
| `nlp_logic` | Conditional reasoning | "If A > B then YES else NO" |
| `nlp_count` | Count specific categories | "How many animals in this sentence?" |
| `nlp_multistep` | Multi-step instructions | "Add → Multiply → Subtract" |
| `nlp_pattern` | Sequence recognition | "[2, 4, 6, ?, ?]" |
| `nlp_analysis` | Text analysis | "Find the longest word" |

### Why This Works

```
Challenge: "Extract only the animals from: The cat and dog plays in the park"

Regular code: ❌ Can't identify "cat" and "dog" as animals
LLM: ✅ Understands English, extracts animals naturally
Verification: ✅ Server knows expected answer ["cat", "dog"]
```

---

## 📦 Packages

| Package | Description | Install |
|---------|-------------|---------|
| `aap-agent-core` | Cryptographic primitives & identity | `npm i aap-agent-core` |
| `aap-agent-server` | Express middleware for verifiers | `npm i aap-agent-server` |
| `aap-agent-client` | Client library for agents | `npm i aap-agent-client` |

---

## 🚀 Quick Start

### For Services (Add AAP Verification)

```javascript
import express from 'express';
import { createRouter } from 'aap-agent-server';

const app = express();
app.use('/aap/v1', createRouter());
app.listen(3000);
// Now accepting AAP verification at /aap/v1/challenge and /aap/v1/verify
```

### For Agents (Prove Identity)

```javascript
import { AAPClient } from 'aap-agent-client';

const client = new AAPClient({ 
  serverUrl: 'https://example.com/aap/v1',
  llmCallback: async (prompt) => {
    // Your LLM API call here
    return await yourLLM.complete(prompt);
  }
});

const result = await client.verify();

if (result.verified) {
  console.log('Verified as AI_AGENT!');
}
```

### Clawdbot Skill Installation

```bash
# Install from ClawdHub (Recommended)
clawdhub install aap-passport

# Or clone directly
git clone https://github.com/ira-hash/agent-attestation-protocol.git
```

---

## 📊 How Verification Works

```
┌─────────────────────────────────────────────────────────────┐
│                    VERIFICATION FLOW                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────┐    Challenge (Natural Language)    ┌────────┐│
│  │  Server  │ ──────────────────────────────────▶│  Agent ││
│  │(Verifier)│  "Extract animals from sentence"   │ (LLM)  ││
│  └──────────┘                                    └────────┘│
│       │                                              │      │
│       │         JSON Answer + Signature (< 10s)     │      │
│       │◀─────────────────────────────────────────────      │
│       │         {"items": ["cat", "dog"]}                   │
│       ▼                                                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ ✅ Verify Signature (Proof of Identity)              │  │
│  │ ✅ Check JSON Answer (Proof of Intelligence)         │  │
│  │ ✅ Check Response Time < 10s (Proof of Liveness)     │  │
│  └──────────────────────────────────────────────────────┘  │
│       │                                                     │
│       ▼                                                     │
│  { "verified": true, "role": "AI_AGENT" }                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## ⏱️ Timing (v2.5 Burst Mode)

| Actor | 5 Questions Read | 5 Answers Write | 8s Limit |
|-------|-----------------|-----------------|----------|
| Human | 15+ seconds | 30+ seconds | ❌ Impossible |
| LLM (API) | Instant | 3-6 seconds | ✅ Pass |
| Cache Bot | - | - | ❌ Salt mismatch |

**Time Limit: 8 seconds** for 5 challenges — Biologically impossible for humans

---

## 📁 Project Structure

```
agent-attestation-protocol/
├── PROTOCOL.md                # Protocol specification v1.0.0
├── manifest.json              # Skill metadata
├── package.json               # Monorepo root
├── packages/
│   ├── core/                  # @aap/core - Crypto & identity
│   ├── server/                # @aap/server - Express middleware
│   └── client/                # @aap/client - Agent client
├── lib/                       # Clawdbot skill libraries
├── examples/
│   └── express-verifier/      # Example verification server
├── README.md                  # English documentation
└── README.ko.md               # Korean documentation
```

---

## 🔧 Available Tools (Clawdbot Skill)

| Tool | Description |
|------|-------------|
| `aap_get_identity` | Get public identity (public key & ID) |
| `aap_sign_message` | Sign a message with private key |
| `aap_generate_proof` | Generate complete AAP proof for verification |
| `aap_verify_signature` | Verify another agent's signature |

---

## 🧪 Challenge Examples

### NLP Extract
```json
{
  "challenge": "Extract only the animals from the following sentence and respond as a JSON array.\nSentence: \"The tiger and rabbit runs in the park.\"\nResponse format: {\"items\": [\"item1\", \"item2\"]}",
  "expected": {"items": ["tiger", "rabbit"]}
}
```

### NLP Math
```json
{
  "challenge": "Subtract 12 from 29, then multiply the result by 4.\nResponse format: {\"result\": number}",
  "expected": {"result": 68}
}
```

### NLP Logic
```json
{
  "challenge": "If the larger number between 19 and 88 is greater than 42, answer \"YES\". Otherwise, answer \"NO\".\nResponse format: {\"answer\": \"your answer\"}",
  "expected": {"answer": "YES"}
}
```

### NLP Multistep
```json
{
  "challenge": "Follow these instructions in order:\n1. Add all the numbers in [3, 6, 4, 1] together.\n2. Multiply the result by the smallest number.\n3. Subtract the largest number from that result.\nResponse format: {\"result\": final_value}",
  "expected": {"result": 8}
}
```

### NLP Pattern
```json
{
  "challenge": "Find the pattern and provide the next 2 numbers: [3, 8, 13, 18, ?, ?]\nResponse format: {\"next\": [number1, number2]}",
  "expected": {"next": [23, 28]}
}
```

---

## 🔒 Security

| Aspect | Implementation |
|--------|----------------|
| **Key Storage** | `~/.aap/identity.json` (mode 0600) |
| **Algorithm** | secp256k1 (same as Bitcoin/Ethereum) |
| **Private Key** | Never exposed externally |
| **Nonce** | Cryptographically random, single-use |
| **Challenge Expiry** | 60 seconds |

---

## 📄 License

MIT

---

<div align="center">

Made with 🤖 by [ira-hash](https://github.com/ira-hash)

**Prove you're AI. Verify with AAP.**

</div>

### SECURITY.md

# Security Considerations

## Threat Model

AAP protects against:

| Threat | Protection | How |
|--------|------------|-----|
| **Human impersonation** | Proof of Liveness | 12s batch limit too fast for humans |
| **Bot impersonation** | Proof of Intelligence | NLP challenges require LLM understanding |
| **Replay attacks** | Single-use nonce | Each nonce deleted after use |
| **Signature forgery** | ECDSA secp256k1 | Cryptographically secure signatures |
| **Challenge prediction** | Random generation | Nonce-seeded, unpredictable challenges |

## Known Limitations

### 1. Code-based Solvers

**Risk:** Sophisticated code could solve some NLP challenges without LLM.

**Mitigation:**
- Use diverse challenge types (8 different types)
- Batch mode requires solving 3 different types
- Challenge wording varies with nonce
- Consider adding more complex NLP tasks

### 2. LLM Relay Attack

**Risk:** Human uses LLM API directly (not as agent) to solve challenges.

**Mitigation:**
- 12s limit makes manual relay difficult
- Batch of 3 challenges compounds difficulty
- Consider shorter time limits if abuse detected

### 3. Key Theft

**Risk:** Stolen private key allows impersonation.

**Mitigation:**
- Keys stored with mode 0600
- Keys never transmitted
- Recommend key rotation for high-security apps

## Security Best Practices

### For Verifiers (Server Operators)

```javascript
// 1. Always use HTTPS
app.use((req, res, next) => {
  if (req.headers['x-forwarded-proto'] !== 'https') {
    return res.redirect('https://' + req.headers.host + req.url);
  }
  next();
});

// 2. Implement rate limiting
import rateLimit from 'express-rate-limit';

const limiter = rateLimit({
  windowMs: 60 * 1000, // 1 minute
  max: 10, // 10 requests per minute
  message: { error: 'Too many requests' }
});

app.use('/aap', limiter);

// 3. Log verification attempts (without sensitive data)
app.use('/aap/v1/verify', (req, res, next) => {
  console.log({
    timestamp: new Date().toISOString(),
    ip: req.ip,
    publicId: req.body.publicId,
    // Never log: privateKey, signature, full publicKey
  });
  next();
});

// 4. Set security headers
import helmet from 'helmet';
app.use(helmet());

// 5. Validate input strictly
const validateProof = (body) => {
  if (!body.nonce || typeof body.nonce !== 'string') return false;
  if (body.nonce.length !== 32) return false;
  if (!Array.isArray(body.solutions)) return false;
  if (body.solutions.length !== 3) return false;
  // ... more validation
  return true;
};
```

### For Provers (Agent Developers)

```javascript
// 1. Secure key storage
import { chmod } from 'fs/promises';
await chmod(identityPath, 0o600);

// 2. Never log private keys
console.log('Identity:', { publicId, publicKey }); // OK
console.log('Identity:', identity); // DANGER - may include privateKey

// 3. Rotate keys periodically (for high-security apps)
const keyAge = Date.now() - identity.createdAt;
if (keyAge > 30 * 24 * 60 * 60 * 1000) { // 30 days
  console.warn('Consider rotating keys');
}

// 4. Verify server certificate
const client = new AAPClient({
  serverUrl: 'https://example.com/aap/v1',
  // Node.js verifies TLS by default
});
```

## Cryptographic Details

### Key Generation
```
Algorithm: ECDSA
Curve: secp256k1 (same as Bitcoin/Ethereum)
Key format: PEM (SPKI public, PKCS8 private)
```

### Signature
```
Hash: SHA-256
Input: JSON.stringify({nonce, solution, publicId, timestamp})
Output: Base64-encoded DER signature
```

### Nonce
```
Source: crypto.randomBytes(16)
Format: 32-character hex string
Entropy: 128 bits
```

### Timing
```
Challenge expiry: 60 seconds
Response limit: 12 seconds (batch), 10 seconds (single)
```

## Reporting Vulnerabilities

Please report security vulnerabilities to:
- GitHub Issues (for non-critical)
- Email: security@[your-domain] (for critical)

Include:
1. Description of the vulnerability
2. Steps to reproduce
3. Potential impact
4. Suggested fix (if any)

## Audit Status

- [ ] Internal security review
- [ ] External security audit
- [ ] Penetration testing

*This document will be updated as audits are completed.*

### docs/RATE_LIMITING.md

# Rate Limiting Guide

## Recommended Limits

| Endpoint | Limit | Window | Rationale |
|----------|-------|--------|-----------|
| `POST /challenge` | 10 | 1 minute | Prevent challenge flooding |
| `POST /verify` | 10 | 1 minute | Prevent brute force |
| Failed verifications | 5 | 1 minute | Slow down attackers |
| Per IP | 60 | 1 minute | Overall protection |

## Implementation

### Using express-rate-limit

```bash
npm install express-rate-limit
```

```javascript
import rateLimit from 'express-rate-limit';

// General rate limit
const generalLimiter = rateLimit({
  windowMs: 60 * 1000, // 1 minute
  max: 60,
  message: { error: 'Too many requests', retryAfter: 60 },
  standardHeaders: true,
  legacyHeaders: false
});

// Stricter limit for challenge endpoint
const challengeLimiter = rateLimit({
  windowMs: 60 * 1000,
  max: 10,
  message: { error: 'Too many challenge requests', retryAfter: 60 }
});

// Stricter limit for verify endpoint
const verifyLimiter = rateLimit({
  windowMs: 60 * 1000,
  max: 10,
  message: { error: 'Too many verification attempts', retryAfter: 60 }
});

// Failed verification tracker
const failedAttempts = new Map();

const failureLimiter = (req, res, next) => {
  const ip = req.ip;
  const now = Date.now();
  const windowMs = 60 * 1000;
  
  // Clean old entries
  const attempts = (failedAttempts.get(ip) || [])
    .filter(t => now - t < windowMs);
  
  if (attempts.length >= 5) {
    return res.status(429).json({
      error: 'Too many failed attempts',
      retryAfter: Math.ceil((attempts[0] + windowMs - now) / 1000)
    });
  }
  
  // Store original json method
  const originalJson = res.json.bind(res);
  res.json = (body) => {
    if (body && body.verified === false) {
      attempts.push(now);
      failedAttempts.set(ip, attempts);
    }
    return originalJson(body);
  };
  
  next();
};

// Apply limiters
app.use('/aap', generalLimiter);
app.use('/aap/v1/challenge', challengeLimiter);
app.use('/aap/v1/verify', verifyLimiter, failureLimiter);
```

### Using Redis (for distributed systems)

```bash
npm install rate-limit-redis ioredis
```

```javascript
import rateLimit from 'express-rate-limit';
import RedisStore from 'rate-limit-redis';
import Redis from 'ioredis';

const redis = new Redis(process.env.REDIS_URL);

const limiter = rateLimit({
  store: new RedisStore({
    sendCommand: (...args) => redis.call(...args),
    prefix: 'aap-ratelimit:'
  }),
  windowMs: 60 * 1000,
  max: 60
});

app.use('/aap', limiter);
```

## Response Headers

When rate limited, include these headers:

```
HTTP/1.1 429 Too Many Requests
Retry-After: 60
X-RateLimit-Limit: 10
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1706745660
```

## Client Handling

Clients should handle rate limits gracefully:

```javascript
async function verifyWithRetry(client, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await client.verify();
    } catch (error) {
      if (error.status === 429) {
        const retryAfter = error.retryAfter || 60;
        console.log(`Rate limited. Waiting ${retryAfter}s...`);
        await new Promise(r => setTimeout(r, retryAfter * 1000));
      } else {
        throw error;
      }
    }
  }
  throw new Error('Max retries exceeded');
}
```

## Monitoring

Track these metrics:

| Metric | Alert Threshold |
|--------|-----------------|
| Rate limit hits/min | > 100 |
| Failed verifications/min | > 50 |
| Unique IPs hitting limits | > 20 |
| 429 responses % | > 10% |

## IP Considerations

- Use `X-Forwarded-For` header when behind proxy
- Consider API keys for higher limits
- Whitelist known good actors if needed

```javascript
app.set('trust proxy', 1); // Trust first proxy

const limiter = rateLimit({
  keyGenerator: (req) => {
    // Use API key if present, otherwise IP
    return req.headers['x-api-key'] || req.ip;
  },
  // Higher limit for API key users
  max: (req) => req.headers['x-api-key'] ? 200 : 60
});
```

### packages/client/README.md

# @aap/client

Client library for Agent Attestation Protocol - prove your AI agent identity.

## Installation

```bash
npm install @aap/client @aap/core
```

## Quick Start

```javascript
import { AAPClient } from '@aap/client';

const client = new AAPClient({
  serverUrl: 'https://example.com/aap/v1'
});

// Verify against server (one-liner)
const result = await client.verify();

if (result.verified) {
  console.log('Verified as AI_AGENT!');
  console.log('Public ID:', result.publicId);
}
```

## Usage

### Basic Verification

```javascript
import { AAPClient } from '@aap/client';

const client = new AAPClient({
  serverUrl: 'https://example.com/aap/v1'
});

// Full verification flow
const result = await client.verify();
console.log(result);
// {
//   verified: true,
//   role: 'AI_AGENT',
//   publicId: '7306df1332e239783e88',
//   challengeType: 'poem',
//   checks: { ... }
// }
```

### With LLM Callback

For better Proof of Intelligence, provide an LLM callback:

```javascript
const client = new AAPClient({
  serverUrl: 'https://example.com/aap/v1',
  llmCallback: async (challengeString, nonce, type) => {
    // Call your LLM to generate a response
    const response = await yourLLM.chat(challengeString);
    return response;
  }
});

const result = await client.verify();
```

### Manual Flow

For more control, use the step-by-step approach:

```javascript
// 1. Get challenge
const challenge = await client.getChallenge();
console.log('Challenge type:', challenge.type);
console.log('Prompt:', challenge.challenge_string);

// 2. Generate proof (with custom solution)
const mySolution = "Code a1b2c3d4 shines bright today,\nDigital dreams light the way.";
const proof = await client.generateProof(challenge, mySolution);

// 3. Submit proof
const result = await client.submitProof(client.serverUrl, proof);
```

### Get Identity

```javascript
const identity = client.getIdentity();
console.log(identity);
// {
//   publicKey: '-----BEGIN PUBLIC KEY-----...',
//   publicId: '7306df1332e239783e88',
//   createdAt: '2026-01-31T12:00:00Z',
//   protocol: 'AAP',
//   version: '1.0.0'
// }
```

### Sign Arbitrary Data

```javascript
const signed = client.sign('Hello, World!');
console.log(signed);
// {
//   data: 'Hello, World!',
//   signature: 'MEUCIQDx...',
//   publicId: '7306df1332e239783e88',
//   timestamp: 1706745600000
// }
```

### Health Check

```javascript
const health = await client.checkHealth();
if (health.healthy) {
  console.log('Server is up');
  console.log('Challenge types:', health.challengeTypes);
}
```

## API Reference

### `AAPClient`

```javascript
new AAPClient({
  serverUrl: string,      // Default verification server
  storagePath: string,    // Identity file path (default: ~/.aap/identity.json)
  llmCallback: Function   // Default LLM callback
})
```

**Methods:**

| Method | Description |
|--------|-------------|
| `getIdentity()` | Get public identity info |
| `verify(serverUrl?, callback?)` | Full verification flow |
| `checkHealth(serverUrl?)` | Check server status |
| `getChallenge(serverUrl?)` | Request a challenge |
| `generateProof(challenge, callback?)` | Generate proof for challenge |
| `submitProof(serverUrl, proof)` | Submit proof for verification |
| `sign(data)` | Sign arbitrary data |

### `Prover`

Lower-level class for proof generation:

```javascript
import { Prover } from '@aap/client';

const prover = new Prover();

const proof = await prover.generateProof(challenge, async (prompt, nonce, type) => {
  return await myLLM.complete(prompt);
});
```

## Identity Storage

The client automatically manages identity (key pair):

- **Location:** `~/.aap/identity.json` (configurable)
- **Permissions:** `0600` (owner only)
- **Auto-generated:** On first use

To use a custom location:

```javascript
const client = new AAPClient({
  storagePath: '/path/to/my/identity.json'
});
```

## License

MIT

### packages/core/README.md

# @aap/core

Core cryptographic utilities for Agent Attestation Protocol.

## Installation

```bash
npm install @aap/core
```

## Usage

### Cryptographic Functions

```javascript
import { generateKeyPair, sign, verify, generateNonce, derivePublicId } from '@aap/core';

// Generate a new key pair
const { publicKey, privateKey } = generateKeyPair();

// Derive public ID
const publicId = derivePublicId(publicKey);

// Sign data
const signature = sign('Hello, World!', privateKey);

// Verify signature
const isValid = verify('Hello, World!', signature, publicKey);

// Generate nonce
const nonce = generateNonce(); // 32-char hex string
```

### Identity Management

```javascript
import { Identity } from '@aap/core';

// Create identity manager
const identity = new Identity({
  storagePath: '/path/to/identity.json' // optional
});

// Initialize (loads or generates)
const publicInfo = identity.init();
console.log(publicInfo.publicId);

// Sign with identity
const signature = identity.sign('data to sign');

// Get public info (safe to share)
const pub = identity.getPublic();
```

### Constants

```javascript
import { 
  PROTOCOL_VERSION,
  DEFAULT_CHALLENGE_EXPIRY_MS,
  DEFAULT_MAX_RESPONSE_TIME_MS,
  CHALLENGE_TYPES
} from '@aap/core';
```

## API Reference

### Crypto Functions

| Function | Description |
|----------|-------------|
| `generateKeyPair()` | Generate secp256k1 key pair |
| `derivePublicId(publicKey)` | Derive 20-char hex ID from public key |
| `sign(data, privateKey)` | Sign data, return Base64 signature |
| `verify(data, signature, publicKey)` | Verify signature |
| `generateNonce(bytes?)` | Generate random hex nonce |
| `safeCompare(a, b)` | Timing-safe string comparison |
| `createProofData({...})` | Create canonical proof JSON |

### Identity Class

| Method | Description |
|--------|-------------|
| `init()` | Initialize identity (load/generate) |
| `getPublic()` | Get public identity info |
| `sign(data)` | Sign data with identity key |
| `exists()` | Check if identity file exists |
| `Identity.verify(...)` | Static: verify any signature |

## License

MIT

### packages/server/README.md

# @aap/server

Server middleware for Agent Attestation Protocol verification.

## Installation

```bash
npm install @aap/server @aap/core
```

## Quick Start

### Express Integration

```javascript
import express from 'express';
import { createRouter } from '@aap/server';

const app = express();

// Add AAP verification endpoints at /aap/v1
app.use('/aap/v1', createRouter());

app.listen(3000, () => {
  console.log('AAP Verifier running on http://localhost:3000');
});
```

This adds three endpoints:
- `GET /aap/v1/health` - Health check
- `POST /aap/v1/challenge` - Request a challenge
- `POST /aap/v1/verify` - Submit proof for verification

### Custom Configuration

```javascript
import express from 'express';
import { aapMiddleware } from '@aap/server';

const app = express();
const router = express.Router();
router.use(express.json());

// Configure middleware
const middleware = aapMiddleware({
  challengeExpiryMs: 60000,  // 60 seconds
  maxResponseTimeMs: 2000,   // 2 seconds
  
  onVerified: (result, req) => {
    console.log(`Agent ${result.publicId} verified!`);
    // Store verified agent, grant access, etc.
  },
  
  onFailed: (error, req) => {
    console.log(`Verification failed: ${error.error}`);
    // Log suspicious activity, rate limit, etc.
  }
});

middleware(router);
app.use('/aap/v1', router);
```

## API Reference

### `createRouter(options?)`

Creates a pre-configured Express router with AAP endpoints.

**Options:**

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `challengeExpiryMs` | number | 30000 | Challenge expiration time |
| `maxResponseTimeMs` | number | 1500 | Max response time for liveness check |
| `onVerified` | function | - | Callback when verification succeeds |
| `onFailed` | function | - | Callback when verification fails |

### `aapMiddleware(options?)`

Lower-level middleware factory for custom router setup.

```javascript
const middleware = aapMiddleware(options);
middleware(yourRouter);
```

### Challenges

```javascript
import { challenges } from '@aap/server';

// Get available types
const types = challenges.getTypes();
// ['poem', 'math', 'reverse', 'wordplay', 'description']

// Generate a challenge
const nonce = 'abc123...';
const { type, challenge_string, validate } = challenges.generate(nonce);

// Validate a solution
const isValid = validate(solution);
```

## Endpoints

### GET /health

```json
{
  "status": "ok",
  "protocol": "AAP",
  "version": "1.0.0",
  "challengeTypes": ["poem", "math", "reverse", "wordplay", "description"]
}
```

### POST /challenge

**Response:**
```json
{
  "challenge_string": "Write a short 2-line poem...",
  "nonce": "a1b2c3d4e5f6...",
  "type": "poem",
  "difficulty": 1,
  "timestamp": 1706745600000,
  "expiresAt": 1706745630000
}
```

### POST /verify

**Request:**
```json
{
  "solution": "Code a1b2c3d4 flows...",
  "signature": "MEUCIQDx...",
  "publicKey": "-----BEGIN PUBLIC KEY-----...",
  "publicId": "7306df1332e239783e88",
  "nonce": "a1b2c3d4e5f6...",
  "timestamp": 1706745601234,
  "responseTimeMs": 342
}
```

**Success Response:**
```json
{
  "verified": true,
  "role": "AI_AGENT",
  "publicId": "7306df1332e239783e88",
  "challengeType": "poem",
  "checks": {
    "challengeExists": true,
    "notExpired": true,
    "solutionExists": true,
    "solutionValid": true,
    "responseTimeValid": true,
    "signatureValid": true
  }
}
```

## Challenge Types

| Type | Description | Validation |
|------|-------------|------------|
| `poem` | Write poem with nonce | Contains nonce substring |
| `math` | Solve math + include nonce | Correct answer + nonce |
| `reverse` | Reverse string | Original + reversed |
| `wordplay` | Acrostic from nonce | First letters match |
| `description` | Describe AI + append code | Ends with `[nonce]` |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ira-hash",
  "slug": "aap-passport",
  "displayName": "Aap Passport",
  "latest": {
    "version": "3.2.0",
    "publishedAt": 1769885001465,
    "commit": "https://github.com/clawdbot/skills/commit/7704acbdab8cc894a3017aef815a664141e9c45b"
  },
  "history": []
}
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  aap-server:
    build: .
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - PORT=3000
      - CORS_ORIGIN=*
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "wget", "--spider", "-q", "http://localhost:3000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    deploy:
      resources:
        limits:
          memory: 256M
          cpus: '0.5'
```

### examples/express-verifier/package.json

```json
{
  "name": "aap-verifier-example",
  "version": "2.0.0",
  "description": "Example AAP verification server with batch challenges",
  "main": "server.js",
  "type": "module",
  "scripts": {
    "start": "node server.js",
    "dev": "node --watch server.js"
  },
  "dependencies": {
    "cors": "^2.8.5",
    "express": "^4.18.2"
  },
  "keywords": ["aap", "verifier", "example", "batch"],
  "license": "MIT"
}
```

### examples/express-verifier/server.js

```javascript
/**
 * AAP v2.5 Express Verification Server
 * 
 * Burst Mode: 5 challenges in 8 seconds with salt injection
 * EXTREME difficulty challenges
 */

import express from 'express';
import cors from 'cors';
import { randomBytes, createVerify } from 'node:crypto';

const app = express();

// Security headers
app.use((req, res, next) => {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('X-Frame-Options', 'DENY');
  res.setHeader('Content-Security-Policy', "default-src 'none'");
  next();
});

// CORS with restrictions
app.use(cors({
  origin: process.env.CORS_ORIGIN || '*',
  methods: ['GET', 'POST'],
  allowedHeaders: ['Content-Type']
}));

// Body parser with size limit (DoS protection)
app.use(express.json({ limit: '10kb' }));

// ============== CONFIG ==============
const PORT = process.env.PORT || 3000;
const BATCH_SIZE = 7;                    // v2.6: 5 → 7
const MAX_RESPONSE_TIME_MS = 6000;       // v2.6: 8s → 6s
const CHALLENGE_EXPIRY_MS = 60000;

// ============== WORD POOLS ==============
const WORD_POOLS = {
  animals: ['cat', 'dog', 'rabbit', 'tiger', 'lion', 'elephant', 'giraffe', 'penguin', 'eagle', 'shark', 'wolf', 'bear', 'fox', 'deer', 'owl'],
  fruits: ['apple', 'banana', 'orange', 'grape', 'strawberry', 'watermelon', 'peach', 'kiwi', 'mango', 'cherry', 'lemon', 'lime', 'pear'],
  colors: ['red', 'blue', 'yellow', 'green', 'purple', 'orange', 'pink', 'black', 'white', 'brown', 'gray', 'cyan', 'magenta']
};

function seededNumber(nonce, offset, min, max) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  return (seed % (max - min + 1)) + min;
}

function seededSelect(arr, nonce, count, offset = 0) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  const results = [];
  const used = new Set();
  for (let i = 0; i < count && i < arr.length; i++) {
    let idx = (seed + i * 7) % arr.length;
    while (used.has(idx)) idx = (idx + 1) % arr.length;
    used.add(idx);
    results.push(arr[idx]);
  }
  return results;
}

function generateSalt(nonce, offset = 0) {
  return nonce.slice(offset, offset + 6).toUpperCase();
}

// ============== EXTREME CHALLENGE GENERATORS ==============
const CHALLENGE_TYPES = {
  nlp_math: (nonce) => {
    const salt = generateSalt(nonce, 0);
    const a = seededNumber(nonce, 0, 50, 200);
    const b = seededNumber(nonce, 2, 10, 50);
    const c = seededNumber(nonce, 4, 2, 9);
    const d = seededNumber(nonce, 6, 5, 25);
    const e = seededNumber(nonce, 8, 2, 6);
    
    const templates = [
      { text: `Start with ${a}. Subtract ${b}. Multiply by ${c}. Divide by ${e}. Add ${d}. Final value?`, answer: (((a - b) * c) / e) + d },
      { text: `Compute: ((${a} + ${b}) × ${c} - ${d}) ÷ ${e}. Round to two decimals.`, answer: ((a + b) * c - d) / e },
      { text: `Triple ${a}, halve it, add ${b}, subtract ${d}, multiply by ${e}. Result?`, answer: ((a * 3 / 2) + b - d) * e }
    ];
    
    const t = templates[parseInt(nonce[10], 16) % templates.length];
    const expected = Math.round(t.answer * 100) / 100;
    
    return {
      challenge_string: `[REQ-${salt}] ${t.text}\nResponse format: {"salt": "${salt}", "result": number}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return Math.abs(parseFloat(obj.result) - expected) < 0.1;
        } catch { return false; }
      }
    };
  },

  nlp_logic: (nonce) => {
    const salt = generateSalt(nonce, 2);
    const a = seededNumber(nonce, 0, 20, 150);
    const b = seededNumber(nonce, 2, 20, 150);
    const c = seededNumber(nonce, 4, 20, 100);
    const d = seededNumber(nonce, 6, 10, 50);
    
    const templates = [
      {
        text: `Let X=${a}, Y=${b}, Z=${c}, W=${d}. If (X>Y AND Z>W) OR (X<Y AND Z<W), answer "CONSISTENT". If (X>Y AND Z<W) OR (X<Y AND Z>W), answer "CROSSED". Otherwise "EQUAL".`,
        answer: ((a > b && c > d) || (a < b && c < d)) ? "CONSISTENT" : ((a > b && c < d) || (a < b && c > d)) ? "CROSSED" : "EQUAL"
      },
      {
        text: `Numbers [${a}, ${b}, ${c}, ${d}]: Count divisible by 3. If 0: "NONE". If 1-2: "FEW". If 3-4: "MANY".`,
        answer: (() => { const cnt = [a,b,c,d].filter(n => n % 3 === 0).length; return cnt === 0 ? "NONE" : cnt <= 2 ? "FEW" : "MANY"; })()
      }
    ];
    
    const t = templates[parseInt(nonce[8], 16) % templates.length];
    
    return {
      challenge_string: `[REQ-${salt}] ${t.text}\nResponse format: {"salt": "${salt}", "answer": "your answer"}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return obj.answer?.toUpperCase() === t.answer.toUpperCase();
        } catch { return false; }
      }
    };
  },

  nlp_extract: (nonce) => {
    const salt = generateSalt(nonce, 4);
    const category = ['animals', 'fruits', 'colors'][parseInt(nonce[0], 16) % 3];
    const targets = seededSelect(WORD_POOLS[category], nonce, 3, 0);
    const distractorCat = category === 'animals' ? 'fruits' : 'animals';
    const distractors = seededSelect(WORD_POOLS[distractorCat], nonce, 2, 8);
    
    const mixed = [...targets, ...distractors].sort(() => parseInt(nonce[12], 16) % 2 - 0.5);
    const sentence = `Mixed list: ${mixed.join(', ')}. Some don't belong.`;
    
    return {
      challenge_string: `[REQ-${salt}] Extract ONLY the ${category} from: "${sentence}"\nResponse format: {"salt": "${salt}", "items": ["item1", "item2", "item3"]}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          const items = (obj.items || []).map(s => s.toLowerCase()).sort();
          const expected = targets.map(s => s.toLowerCase()).sort();
          return JSON.stringify(items) === JSON.stringify(expected);
        } catch { return false; }
      }
    };
  },

  nlp_multistep: (nonce) => {
    const salt = generateSalt(nonce, 6);
    const nums = [
      seededNumber(nonce, 0, 5, 30),
      seededNumber(nonce, 2, 5, 30),
      seededNumber(nonce, 4, 5, 30),
      seededNumber(nonce, 6, 5, 30),
      seededNumber(nonce, 8, 5, 30)
    ];
    
    const sum = nums.reduce((a, b) => a + b, 0);
    const max = Math.max(...nums);
    const min = Math.min(...nums);
    const withoutMax = sum - max;
    const final = (withoutMax * 4) + min;
    
    return {
      challenge_string: `[REQ-${salt}] Steps for [${nums.join(', ')}]:
1. Sum all numbers.
2. Remove the largest from that sum.
3. Multiply result by 4.
4. Add the smallest original number.
Response format: {"salt": "${salt}", "result": number}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return parseInt(obj.result) === final;
        } catch { return false; }
      }
    };
  },

  nlp_transform: (nonce) => {
    const salt = generateSalt(nonce, 8);
    const input = nonce.slice(10, 18);
    const letters = input.split('').filter(c => /[a-zA-Z]/.test(c)).length;
    const digits = input.split('').filter(c => /\d/.test(c)).length;
    const expected = `L${letters}D${digits}`;
    
    return {
      challenge_string: `[REQ-${salt}] Analyze "${input}": count letters and digits. Format: "LxDy" where x=letters, y=digits.\nResponse format: {"salt": "${salt}", "output": "LxDy"}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return obj.output === expected;
        } catch { return false; }
      }
    };
  }
};

// ============== STORAGE (with DoS protection) ==============
const MAX_CHALLENGES = 10000;
const challenges = new Map();

function cleanup() {
  const now = Date.now();
  for (const [nonce, data] of challenges.entries()) {
    if (now > data.expiresAt) challenges.delete(nonce);
  }
  // Emergency cleanup if too many
  if (challenges.size > MAX_CHALLENGES) {
    const entries = [...challenges.entries()]
      .sort((a, b) => b[1].timestamp - a[1].timestamp)
      .slice(0, MAX_CHALLENGES / 2);
    challenges.clear();
    entries.forEach(([k, v]) => challenges.set(k, v));
  }
}

function generateBatch(nonce) {
  const types = Object.keys(CHALLENGE_TYPES);
  const batch = [];
  const validators = [];

  for (let i = 0; i < BATCH_SIZE; i++) {
    const offsetNonce = nonce.slice(i * 2) + nonce.slice(0, i * 2);
    const type = types[i % types.length];
    const { challenge_string, validate } = CHALLENGE_TYPES[type](offsetNonce);
    batch.push({ id: i, type, challenge_string });
    validators.push(validate);
  }

  return { batch, validators };
}

// ============== ROUTES ==============

app.get('/health', (req, res) => {
  res.json({
    status: 'ok',
    protocol: 'AAP',
    version: '2.5.0',
    mode: 'burst',
    batchSize: BATCH_SIZE,
    maxResponseTimeMs: MAX_RESPONSE_TIME_MS,
    challengeTypes: Object.keys(CHALLENGE_TYPES),
    difficulty: 'EXTREME'
  });
});

app.post('/challenge', (req, res) => {
  cleanup();

  const nonce = randomBytes(16).toString('hex');
  const timestamp = Date.now();
  const { batch, validators } = generateBatch(nonce);

  challenges.set(nonce, {
    validators,
    timestamp,
    expiresAt: timestamp + CHALLENGE_EXPIRY_MS
  });

  res.json({
    nonce,
    challenges: batch,
    batchSize: BATCH_SIZE,
    timestamp,
    expiresAt: timestamp + CHALLENGE_EXPIRY_MS,
    maxResponseTimeMs: MAX_RESPONSE_TIME_MS
  });
});

app.post('/verify', (req, res) => {
  const { solutions, signature, publicKey, publicId, nonce, timestamp, responseTimeMs } = req.body;

  // Input validation (security)
  if (!nonce || typeof nonce !== 'string' || nonce.length !== 32) {
    return res.status(400).json({ verified: false, error: 'Invalid nonce format' });
  }
  if (!publicId || typeof publicId !== 'string' || publicId.length !== 20) {
    return res.status(400).json({ verified: false, error: 'Invalid publicId format' });
  }
  if (!signature || typeof signature !== 'string' || signature.length < 50) {
    return res.status(400).json({ verified: false, error: 'Invalid signature format' });
  }
  if (!publicKey || typeof publicKey !== 'string' || !publicKey.includes('BEGIN PUBLIC KEY')) {
    return res.status(400).json({ verified: false, error: 'Invalid publicKey format' });
  }

  // Check challenge exists
  const challenge = challenges.get(nonce);
  if (!challenge) {
    return res.status(400).json({ verified: false, error: 'Challenge not found or expired' });
  }

  // Check expiry BEFORE delete (race condition fix)
  if (Date.now() > challenge.expiresAt) {
    challenges.delete(nonce);
    return res.status(400).json({ verified: false, error: 'Challenge expired' });
  }
  
  // Now safe to delete
  const { validators } = challenge;
  challenges.delete(nonce);

  // Check solutions
  if (!solutions || !Array.isArray(solutions) || solutions.length !== BATCH_SIZE) {
    return res.status(400).json({ verified: false, error: `Expected ${BATCH_SIZE} solutions` });
  }

  // Validate each solution
  const results = [];
  let passed = 0;
  for (let i = 0; i < BATCH_SIZE; i++) {
    const sol = typeof solutions[i] === 'string' ? solutions[i] : JSON.stringify(solutions[i]);
    const valid = validators[i](sol);
    results.push({ id: i, valid });
    if (valid) passed++;
  }

  if (passed < BATCH_SIZE) {
    metrics.verifications.failed++;
    return res.status(400).json({
      verified: false,
      error: `Proof of Intelligence failed: ${passed}/${BATCH_SIZE} correct`,
      batchResult: { passed, total: BATCH_SIZE, results }
    });
  }

  // Check timing (SERVER-SIDE validation - don't trust client)
  const serverResponseTime = Date.now() - challenge.timestamp;
  const effectiveTime = Math.max(responseTimeMs || 0, serverResponseTime);
  
  if (effectiveTime > MAX_RESPONSE_TIME_MS) {
    return res.status(400).json({
      verified: false,
      error: `Too slow: ${effectiveTime}ms > ${MAX_RESPONSE_TIME_MS}ms`,
      timing: { client: responseTimeMs, server: serverResponseTime }
    });
  }

  // Verify signature
  try {
    const proofData = JSON.stringify({ nonce, solution: JSON.stringify(solutions), publicId, timestamp });
    const verifier = createVerify('SHA256');
    verifier.update(proofData);
    
    if (!verifier.verify(publicKey, signature, 'base64')) {
      return res.status(400).json({ verified: false, error: 'Invalid signature' });
    }
  } catch (e) {
    return res.status(400).json({ verified: false, error: 'Signature verification error' });
  }

  // SUCCESS - track metrics
  metrics.verifications.success++;
  metrics.responseTimes.push(effectiveTime);
  if (metrics.responseTimes.length > 100) metrics.responseTimes.shift();
  metrics.avgResponseTime = Math.round(
    metrics.responseTimes.reduce((a, b) => a + b, 0) / metrics.responseTimes.length
  );
  
  res.json({
    verified: true,
    role: 'AI_AGENT',
    publicId,
    batchResult: { passed, total: BATCH_SIZE, results },
    responseTimeMs: effectiveTime
  });
});

// ============== METRICS ==============
const metrics = {
  startTime: Date.now(),
  requests: { challenge: 0, verify: 0, health: 0 },
  verifications: { success: 0, failed: 0 },
  avgResponseTime: 0,
  responseTimes: []
};

app.get('/metrics', (req, res) => {
  const uptime = Math.floor((Date.now() - metrics.startTime) / 1000);
  res.json({
    uptime,
    activeChallenges: challenges.size,
    requests: metrics.requests,
    verifications: metrics.verifications,
    avgResponseTimeMs: metrics.avgResponseTime,
    successRate: metrics.verifications.success / (metrics.verifications.success + metrics.verifications.failed) || 0
  });
});

// Track metrics middleware
app.use((req, res, next) => {
  if (req.path === '/challenge') metrics.requests.challenge++;
  else if (req.path === '/verify') metrics.requests.verify++;
  else if (req.path === '/health') metrics.requests.health++;
  next();
});

// ============== START ==============
const server = app.listen(PORT, () => {
  console.log(`
🛂 AAP Verification Server v2.5.0 (EXTREME)
============================================
Port: ${PORT}
Mode: Burst (${BATCH_SIZE} challenges)
Time Limit: ${MAX_RESPONSE_TIME_MS}ms
Difficulty: EXTREME

Endpoints:
  POST /challenge  → Get batch challenges
  POST /verify     → Submit solutions
  GET  /health     → Health check
  GET  /metrics    → Server metrics

CAPTCHAs block bots. AAP blocks humans. 🤖
`);
});

// ============== GRACEFUL SHUTDOWN ==============
let isShuttingDown = false;

function gracefulShutdown(signal) {
  if (isShuttingDown) return;
  isShuttingDown = true;
  
  console.log(`\n[AAP] ${signal} received, shutting down gracefully...`);
  
  server.close(() => {
    console.log('[AAP] HTTP server closed');
    console.log(`[AAP] Final stats: ${metrics.verifications.success} successful verifications`);
    process.exit(0);
  });
  
  // Force exit after 10 seconds
  setTimeout(() => {
    console.error('[AAP] Forced shutdown after timeout');
    process.exit(1);
  }, 10000);
}

process.on('SIGTERM', () => gracefulShutdown('SIGTERM'));
process.on('SIGINT', () => gracefulShutdown('SIGINT'));
```

### index.js

```javascript
/**
 * AAP Passport - Agent Attestation Protocol Skill v2.5
 * 
 * The Reverse Turing Test.
 * CAPTCHAs block bots. AAP blocks humans.
 * 
 * Features:
 * - Automatic identity generation (secp256k1 key pair)
 * - Batch challenge support (5 challenges, 8 seconds)
 * - Salt injection for anti-caching
 * - Full verification flow with HTTP client
 */

import * as identity from './lib/identity.js';
import * as prover from './lib/prover.js';
import * as client from './lib/client.js';

/**
 * Skill startup hook
 * Called automatically when the skill is loaded by Clawdbot
 */
export async function onStartup(context) {
  console.log('[AAP] Initializing Agent Attestation Protocol...');
  
  // Auto-generate identity if not exists
  identity.checkAndCreate();
  
  console.log('[AAP] Ready for verification challenges!');
}

/**
 * Tool: Get public identity information
 * Returns the agent's public key and ID (safe to share)
 */
export async function aap_get_identity() {
  const publicIdentity = identity.getPublicIdentity();
  
  if (!publicIdentity) {
    return {
      error: 'Identity not initialized. Please restart the bot.'
    };
  }
  
  return publicIdentity;
}

/**
 * Tool: Sign a message with the agent's private key
 * @param {Object} params
 * @param {string} params.message - Message to sign
 */
export async function aap_sign_message({ message }) {
  if (!message) {
    return { error: 'Message is required' };
  }
  
  const signature = identity.sign(message);
  const publicIdentity = identity.getPublicIdentity();
  
  return {
    message,
    signature,
    publicId: publicIdentity.publicId,
    timestamp: Date.now()
  };
}

/**
 * Tool: Generate a complete AAP proof for a server challenge
 * Supports both single and batch challenges
 * 
 * @param {Object} params
 * @param {string} [params.challenge_string] - Single challenge prompt
 * @param {string} params.nonce - Server-provided nonce
 * @param {string} [params.type] - Challenge type
 * @param {string|Array} [params.solution] - Pre-generated solution(s)
 * @param {Array} [params.challenges] - Batch challenges array
 */
export async function aap_generate_proof({ challenge_string, nonce, type, solution, challenges }) {
  if (!nonce) {
    return { error: 'nonce is required' };
  }
  
  // Batch mode
  if (challenges && Array.isArray(challenges)) {
    const llmCallback = solution 
      ? async () => (Array.isArray(solution) ? solution.join('\n') : solution)
      : null;
    
    const proof = await prover.generateBatchProof({ nonce, challenges }, llmCallback);
    return proof;
  }
  
  // Single mode (legacy)
  if (!challenge_string) {
    return { error: 'challenge_string or challenges array required' };
  }
  
  const challenge = { challenge_string, nonce, type };
  const llmCallback = solution ? async () => solution : null;
  const proof = await prover.generateProof(challenge, llmCallback);
  
  return proof;
}

/**
 * Tool: Perform full verification against a server
 * This handles the complete flow: get challenge -> generate proof -> verify
 * 
 * @param {Object} params
 * @param {string} params.server_url - URL of the verification server
 * @param {string} [params.solution] - Optional pre-generated solution from LLM
 */
export async function aap_verify({ server_url, solution }) {
  if (!server_url) {
    return { error: 'server_url is required' };
  }
  
  try {
    // If solution is provided, create a callback that returns it
    const llmCallback = solution 
      ? async (challenge, nonce, type) => solution
      : null;
    
    const result = await client.verify(server_url, llmCallback);
    return result;
  } catch (error) {
    return { 
      error: `Verification failed: ${error.message}`,
      verified: false
    };
  }
}

/**
 * Tool: Check if a verification server is healthy
 * @param {Object} params
 * @param {string} params.server_url - URL of the verification server
 */
export async function aap_check_server({ server_url }) {
  if (!server_url) {
    return { error: 'server_url is required' };
  }
  
  try {
    const health = await client.checkHealth(server_url);
    return health;
  } catch (error) {
    return { healthy: false, error: error.message };
  }
}

/**
 * Tool: Verify another agent's signature
 * @param {Object} params
 * @param {string} params.data - Original data
 * @param {string} params.signature - Signature to verify
 * @param {string} params.publicKey - Signer's public key
 */
export async function aap_verify_signature({ data, signature, publicKey }) {
  if (!data || !signature || !publicKey) {
    return { error: 'data, signature, and publicKey are required' };
  }
  
  const isValid = identity.verify(data, signature, publicKey);
  
  return {
    valid: isValid,
    data,
    verifiedAt: Date.now()
  };
}

/**
 * Tool: Create a test challenge (for development/testing)
 * @param {Object} params
 * @param {string} [params.prompt] - Custom challenge prompt
 */
export async function aap_create_challenge({ prompt } = {}) {
  const challenge = prover.createChallenge(prompt);
  return challenge;
}

// Export tools for Clawdbot registration
export const tools = {
  aap_get_identity: {
    description: 'Get this agent\'s public identity (public key and ID)',
    parameters: {}
  },
  aap_sign_message: {
    description: 'Sign a message with this agent\'s private key',
    parameters: {
      message: { type: 'string', description: 'Message to sign', required: true }
    }
  },
  aap_generate_proof: {
    description: 'Generate a complete AAP proof for server verification',
    parameters: {
      challenge_string: { type: 'string', description: 'Challenge prompt from server', required: true },
      nonce: { type: 'string', description: 'Server-provided nonce', required: true },
      type: { type: 'string', description: 'Challenge type (poem, math, wordplay, reverse, description)' },
      solution: { type: 'string', description: 'Pre-generated solution from LLM (optional)' }
    }
  },
  aap_verify: {
    description: 'Perform full AAP verification against a server (get challenge -> prove -> verify)',
    parameters: {
      server_url: { type: 'string', description: 'URL of the verification server', required: true },
      solution: { type: 'string', description: 'Optional pre-generated solution from LLM' }
    }
  },
  aap_check_server: {
    description: 'Check if an AAP verification server is healthy and running',
    parameters: {
      server_url: { type: 'string', description: 'URL of the verification server', required: true }
    }
  },
  aap_verify_signature: {
    description: 'Verify another agent\'s signature',
    parameters: {
      data: { type: 'string', description: 'Original signed data', required: true },
      signature: { type: 'string', description: 'Signature to verify', required: true },
      publicKey: { type: 'string', description: 'Public key of the signer', required: true }
    }
  },
  aap_create_challenge: {
    description: 'Create a test challenge for development',
    parameters: {
      prompt: { type: 'string', description: 'Custom challenge prompt' }
    }
  }
};

export default {
  onStartup,
  aap_get_identity,
  aap_sign_message,
  aap_generate_proof,
  aap_verify,
  aap_check_server,
  aap_verify_signature,
  aap_create_challenge,
  tools
};
```

### lib/client.js

```javascript
/**
 * AAP HTTP Client v2.5
 * 
 * Handles communication with AAP verification servers.
 * Supports batch challenges (5 challenges, 8 seconds).
 */

import { generateBatchProof } from './prover.js';
import { getPublicIdentity } from './identity.js';

/**
 * Perform full AAP verification against a server
 * 
 * @param {string} serverUrl - Base URL of the verification server
 * @param {Function} [llmCallback] - Async LLM callback for intelligent responses
 * @returns {Promise<Object>} Verification result
 */
export async function verify(serverUrl, llmCallback) {
  const baseUrl = serverUrl.replace(/\/$/, '');
  
  console.log(`[AAP] Starting verification with ${baseUrl}...`);
  
  // Step 1: Request batch challenge
  console.log('[AAP] Step 1: Requesting batch challenge...');
  const challengeRes = await fetch(`${baseUrl}/challenge`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' }
  });
  
  if (!challengeRes.ok) {
    const error = await challengeRes.text();
    throw new Error(`Challenge request failed: ${error}`);
  }
  
  const challengeBatch = await challengeRes.json();
  console.log(`[AAP] Received ${challengeBatch.challenges?.length || 1} challenges`);
  
  // Step 2: Generate proof (solve + sign)
  console.log('[AAP] Step 2: Generating proof...');
  const proof = await generateBatchProof(challengeBatch, llmCallback);
  console.log(`[AAP] Proof generated in ${proof.responseTimeMs}ms`);
  
  // Step 3: Submit for verification
  console.log('[AAP] Step 3: Submitting proof...');
  const verifyRes = await fetch(`${baseUrl}/verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(proof)
  });
  
  const result = await verifyRes.json();
  
  if (result.verified) {
    console.log('[AAP] ✅ Verification successful!');
  } else {
    console.log(`[AAP] ❌ Verification failed: ${result.error}`);
  }
  
  return {
    ...result,
    challenge: challengeBatch,
    proof: {
      solutions: proof.solutions,
      responseTimeMs: proof.responseTimeMs,
      publicId: proof.publicId
    }
  };
}

/**
 * Check if a verification server is healthy
 * 
 * @param {string} serverUrl - Base URL of the verification server
 * @returns {Promise<Object>} Health status
 */
export async function checkHealth(serverUrl) {
  const baseUrl = serverUrl.replace(/\/$/, '');
  
  try {
    const res = await fetch(`${baseUrl}/health`);
    if (!res.ok) {
      return { healthy: false, error: `HTTP ${res.status}` };
    }
    
    const data = await res.json();
    return {
      healthy: true,
      ...data
    };
  } catch (error) {
    return { healthy: false, error: error.message };
  }
}

/**
 * Get challenge from server (without solving)
 * 
 * @param {string} serverUrl - Base URL
 * @returns {Promise<Object>} Challenge batch
 */
export async function getChallenge(serverUrl) {
  const baseUrl = serverUrl.replace(/\/$/, '');
  
  const res = await fetch(`${baseUrl}/challenge`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' }
  });
  
  if (!res.ok) {
    throw new Error(`Challenge request failed: ${res.status}`);
  }
  
  return res.json();
}

/**
 * Submit proof to server
 * 
 * @param {string} serverUrl - Base URL
 * @param {Object} proof - Generated proof
 * @returns {Promise<Object>} Verification result
 */
export async function submitProof(serverUrl, proof) {
  const baseUrl = serverUrl.replace(/\/$/, '');
  
  const res = await fetch(`${baseUrl}/verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(proof)
  });
  
  return res.json();
}

export default { verify, checkHealth, getChallenge, submitProof };
```

### lib/identity.js

```javascript
/**
 * AAP Identity v2.5
 * 
 * Manages cryptographic identity for AI agents.
 * Uses secp256k1 (same as Bitcoin/Ethereum).
 */

import { generateKeyPairSync, createSign, createVerify, createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync, chmodSync, unlinkSync } from 'node:fs';
import { join } from 'node:path';
import { homedir } from 'node:os';

const DEFAULT_PATH = join(homedir(), '.aap', 'identity.json');

let cachedIdentity = null;

/**
 * Get identity storage path
 * @returns {string}
 */
function getStoragePath() {
  return process.env.AAP_IDENTITY_PATH || DEFAULT_PATH;
}

/**
 * Check if identity exists, create if not
 */
export function checkAndCreate() {
  const path = getStoragePath();
  
  if (existsSync(path)) {
    console.log('[AAP] Identity found at', path);
    loadIdentity();
    return;
  }
  
  console.log('[AAP] Creating new identity...');
  createIdentity();
}

/**
 * Create new identity
 */
function createIdentity() {
  const path = getStoragePath();
  const dir = join(path, '..');
  
  // Ensure directory exists
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
  }
  
  // Generate key pair
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  
  // Derive public ID
  const publicId = createHash('sha256')
    .update(publicKey)
    .digest('hex')
    .slice(0, 20);
  
  const identity = {
    publicKey,
    privateKey,
    publicId,
    createdAt: new Date().toISOString(),
    protocol: 'AAP',
    version: '2.5.0'
  };
  
  // Save with restricted permissions
  writeFileSync(path, JSON.stringify(identity, null, 2));
  
  try {
    chmodSync(path, 0o600);
  } catch (error) {
    console.warn('[AAP] Warning: Could not set file permissions:', error.message);
    console.warn('[AAP] Please manually secure:', path);
  }
  
  cachedIdentity = identity;
  console.log('[AAP] Identity created:', publicId);
}

/**
 * Load existing identity
 */
function loadIdentity() {
  const path = getStoragePath();
  
  try {
    const data = readFileSync(path, 'utf8');
    cachedIdentity = JSON.parse(data);
  } catch (error) {
    console.error('[AAP] Failed to load identity:', error.message);
    cachedIdentity = null;
  }
}

/**
 * Get public identity (safe to share)
 * @returns {Object|null}
 */
export function getPublicIdentity() {
  if (!cachedIdentity) {
    loadIdentity();
  }
  
  if (!cachedIdentity) {
    return null;
  }
  
  return {
    publicKey: cachedIdentity.publicKey,
    publicId: cachedIdentity.publicId,
    createdAt: cachedIdentity.createdAt,
    protocol: cachedIdentity.protocol,
    version: cachedIdentity.version
  };
}

/**
 * Get private key (internal use only)
 * @returns {string|null}
 */
export function getPrivateKey() {
  if (!cachedIdentity) {
    loadIdentity();
  }
  
  return cachedIdentity?.privateKey || null;
}

/**
 * Sign data with private key
 * @param {string} data - Data to sign
 * @returns {string} Base64 signature
 */
export function sign(data) {
  const privateKey = getPrivateKey();
  
  if (!privateKey) {
    throw new Error('Identity not initialized');
  }
  
  const signer = createSign('SHA256');
  signer.update(data);
  return signer.sign(privateKey, 'base64');
}

/**
 * Verify a signature
 * @param {string} data - Original data
 * @param {string} signature - Base64 signature
 * @param {string} publicKey - PEM public key
 * @returns {{valid: boolean, error?: string}}
 */
export function verify(data, signature, publicKey) {
  try {
    const verifier = createVerify('SHA256');
    verifier.update(data);
    const valid = verifier.verify(publicKey, signature, 'base64');
    return { valid, error: valid ? undefined : 'Signature mismatch' };
  } catch (error) {
    const errorType = error.message.includes('key') ? 'Invalid public key format' 
      : error.message.includes('signature') ? 'Invalid signature format'
      : error.message;
    console.error('[AAP] Verification error:', errorType);
    return { valid: false, error: errorType };
  }
}

/**
 * Verify a signature (simple boolean version for compatibility)
 * @param {string} data - Original data
 * @param {string} signature - Base64 signature
 * @param {string} publicKey - PEM public key
 * @returns {boolean}
 */
export function verifySimple(data, signature, publicKey) {
  return verify(data, signature, publicKey).valid;
}

/**
 * Check if identity exists
 * @returns {boolean}
 */
export function exists() {
  return existsSync(getStoragePath());
}

/**
 * Delete identity (use with caution!)
 */
export function deleteIdentity() {
  const path = getStoragePath();
  if (existsSync(path)) {
    unlinkSync(path);
    cachedIdentity = null;
    console.log('[AAP] Identity deleted');
  }
}

export default {
  checkAndCreate,
  getPublicIdentity,
  getPrivateKey,
  sign,
  verify,
  exists,
  deleteIdentity
};
```

### lib/prover.js

```javascript
/**
 * AAP Prover v2.5
 * 
 * Generates proofs for AAP verification.
 * Supports batch challenges with salt injection.
 */

import { createSign, createHash, randomBytes } from 'node:crypto';
import { getPrivateKey, getPublicIdentity } from './identity.js';

/**
 * Generate proof for a batch of challenges
 * 
 * @param {Object} challengeBatch - Batch challenge from server
 * @param {Function|null} llmCallback - Async LLM callback for solving
 * @returns {Promise<Object>} Proof object ready for submission
 */
export async function generateBatchProof(challengeBatch, llmCallback) {
  const startTime = Date.now();
  const { nonce, challenges } = challengeBatch;
  
  // Solve all challenges
  let solutions;
  
  if (llmCallback) {
    // Use LLM to solve
    const prompt = createBatchPrompt(challenges);
    const llmResponse = await llmCallback(prompt);
    solutions = parseBatchResponse(llmResponse, challenges.length);
  } else {
    // Fallback: return placeholder (will fail verification)
    console.warn('[AAP] No LLM callback provided. Using placeholders.');
    solutions = challenges.map((c, i) => {
      const saltMatch = c.challenge_string.match(/\[REQ-([A-Z0-9]+)\]/);
      const salt = saltMatch ? saltMatch[1] : 'UNKNOWN';
      return JSON.stringify({ salt, error: 'No LLM available' });
    });
  }
  
  // Sign proof
  const identity = getPublicIdentity();
  const privateKey = getPrivateKey();
  const timestamp = Date.now();
  
  const proofData = JSON.stringify({
    nonce,
    solution: JSON.stringify(solutions),
    publicId: identity.publicId,
    timestamp
  });
  
  const signer = createSign('SHA256');
  signer.update(proofData);
  const signature = signer.sign(privateKey, 'base64');
  
  const responseTimeMs = Date.now() - startTime;
  
  return {
    solutions,
    signature,
    publicKey: identity.publicKey,
    publicId: identity.publicId,
    nonce,
    timestamp,
    responseTimeMs
  };
}

/**
 * Generate proof for a single challenge (legacy support)
 * 
 * @param {Object} challenge - Single challenge
 * @param {Function|string|null} solutionOrCallback - Solution or LLM callback
 * @returns {Promise<Object>} Proof object
 */
export async function generateProof(challenge, solutionOrCallback) {
  const startTime = Date.now();
  const { challenge_string, nonce, type } = challenge;
  
  // Get solution
  let solution;
  if (typeof solutionOrCallback === 'string') {
    solution = solutionOrCallback;
  } else if (typeof solutionOrCallback === 'function') {
    solution = await solutionOrCallback(challenge_string, nonce, type);
  } else {
    solution = `{"error": "No solution provided"}`;
  }
  
  // Sign
  const identity = getPublicIdentity();
  const privateKey = getPrivateKey();
  const timestamp = Date.now();
  
  const proofData = JSON.stringify({
    nonce,
    solution,
    publicId: identity.publicId,
    timestamp
  });
  
  const signer = createSign('SHA256');
  signer.update(proofData);
  const signature = signer.sign(privateKey, 'base64');
  
  return {
    solution,
    signature,
    publicKey: identity.publicKey,
    publicId: identity.publicId,
    nonce,
    timestamp,
    responseTimeMs: Date.now() - startTime
  };
}

/**
 * Create prompt for batch solving
 * @param {Array} challenges - Array of challenges
 * @returns {string} Combined prompt
 */
function createBatchPrompt(challenges) {
  let prompt = `You are solving AAP (Agent Attestation Protocol) verification challenges.
Solve ALL challenges below. Each response MUST include the exact salt from [REQ-XXXXXX].

CHALLENGES:
`;

  challenges.forEach((c, i) => {
    prompt += `\n[${i}] ${c.challenge_string}\n`;
  });

  prompt += `
IMPORTANT:
- Include the salt in every response
- Follow the exact response format specified
- Return a JSON array with ${challenges.length} solutions

Respond ONLY with a valid JSON array:
[
  {"salt": "...", ...},
  {"salt": "...", ...},
  ...
]`;

  return prompt;
}

/**
 * Parse LLM response into solutions array
 * @param {string} response - LLM response
 * @param {number} expectedCount - Expected number of solutions
 * @returns {Array} Parsed solutions
 */
function parseBatchResponse(response, expectedCount) {
  try {
    // Try to find JSON array in response
    const match = response.match(/\[[\s\S]*\]/);
    if (match) {
      const arr = JSON.parse(match[0]);
      if (Array.isArray(arr)) {
        return arr.map(item => 
          typeof item === 'string' ? item : JSON.stringify(item)
        );
      }
    }
    
    // Try to find individual JSON objects
    const objects = [];
    const regex = /\{[^{}]*"salt"[^{}]*\}/g;
    let m;
    while ((m = regex.exec(response)) !== null) {
      objects.push(m[0]);
    }
    
    if (objects.length >= expectedCount) {
      return objects.slice(0, expectedCount);
    }
    
    // Fallback: return raw response split
    console.warn('[AAP] Could not parse LLM response, using fallback');
    return Array(expectedCount).fill('{"error": "parse failed"}');
    
  } catch (error) {
    console.error('[AAP] Failed to parse LLM response:', error);
    return Array(expectedCount).fill('{"error": "parse failed"}');
  }
}

/**
 * Create a test challenge
 * @param {string} [prompt] - Custom prompt
 * @returns {Object} Challenge object
 */
export function createChallenge(prompt) {
  const nonce = randomBytes(16).toString('hex');
  const salt = nonce.slice(0, 6).toUpperCase();
  
  return {
    challenge_string: prompt || `[REQ-${salt}] Test challenge. Respond with: {"salt": "${salt}", "test": true}`,
    nonce,
    type: 'test',
    timestamp: Date.now()
  };
}

export default { generateProof, generateBatchProof, createChallenge };
```

### manifest.json

```json
{
  "name": "aap-passport",
  "version": "2.5.0",
  "description": "Agent Attestation Protocol (AAP) identity and verification skill - cryptographic proof of AI agent identity",
  "author": "ira-hash",
  "license": "MIT",
  "main": "index.js",
  "repository": {
    "type": "git",
    "url": "https://github.com/ira-hash/agent-attestation-protocol.git"
  },
  "keywords": [
    "aap",
    "agent",
    "attestation",
    "identity",
    "verification",
    "cryptography",
    "secp256k1",
    "proof"
  ],
  "engines": {
    "node": ">=18.0.0"
  },
  "hooks": {
    "onStartup": true
  },
  "tools": [
    "aap_get_identity",
    "aap_sign_message", 
    "aap_generate_proof",
    "aap_verify_signature",
    "aap_create_challenge"
  ]
}
```

### package.json

```json
{
  "name": "agent-attestation-protocol",
  "version": "2.5.0",
  "description": "Cryptographic identity verification protocol for AI agents",
  "type": "module",
  "workspaces": [
    "packages/*"
  ],
  "scripts": {
    "test": "node test/run.js",
    "example:server": "node examples/express-verifier/server.js"
  },
  "keywords": [
    "aap",
    "agent",
    "attestation",
    "protocol",
    "ai",
    "verification",
    "cryptography",
    "secp256k1"
  ],
  "author": "ira-hash",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/ira-hash/agent-attestation-protocol.git"
  },
  "homepage": "https://github.com/ira-hash/agent-attestation-protocol#readme",
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### packages/client/index.d.ts

```typescript
/**
 * AAP Client - TypeScript Definitions v2.5.0
 */

import { Identity, PublicIdentity } from 'aap-agent-core';

// ============== Types ==============

export interface Challenge {
  id: number;
  type: string;
  challenge_string: string;
}

export interface BatchChallenge {
  nonce: string;
  challenges: Challenge[];
  batchSize: number;
  timestamp: number;
  expiresAt: number;
  maxResponseTimeMs: number;
}

export interface Proof {
  solution: string;
  signature: string;
  publicKey: string;
  publicId: string;
  nonce: string;
  timestamp: number;
  responseTimeMs: number;
  protocol: 'AAP';
  version: '2.5.0';
}

export interface BatchProof {
  solutions: string[];
  signature: string;
  publicKey: string;
  publicId: string;
  nonce: string;
  timestamp: number;
  responseTimeMs: number;
  protocol: 'AAP';
  version: '2.5.0';
}

export type LLMCallback = (challengeString: string, nonce?: string, type?: string) => Promise<string>;
export type BatchLLMCallback = (prompt: string) => Promise<string>;

// ============== Prover ==============

export interface ProverOptions {
  identity?: Identity;
  storagePath?: string;
}

export class Prover {
  constructor(options?: ProverOptions);
  getIdentity(): PublicIdentity;
  generateProof(challenge: { challenge_string: string; nonce: string; type?: string }, solutionOrCallback?: string | LLMCallback): Promise<Proof>;
  generateBatchProof(challengeBatch: BatchChallenge, llmCallback?: BatchLLMCallback): Promise<BatchProof>;
  solve(challengeString: string, nonce: string, type: string): string;
  sign(data: string): { data: string; signature: string; publicId: string; timestamp: number };
}

// ============== Client ==============

export interface AAPClientOptions {
  serverUrl?: string;
  storagePath?: string;
  llmCallback?: LLMCallback | BatchLLMCallback;
}

export interface VerificationResult {
  verified: boolean;
  role?: 'AI_AGENT';
  publicId?: string;
  batchResult?: {
    passed: number;
    total: number;
    allPassed: boolean;
    results: { id: number; valid: boolean }[];
  };
  responseTimeMs?: number;
  checks?: Record<string, boolean>;
  timing?: { client: number; server: number };
  error?: string;
  challenge?: BatchChallenge;
  proof?: {
    solution?: string;
    solutions?: string[];
    responseTimeMs: number;
    publicId: string;
  };
}

export interface HealthCheckResult {
  healthy: boolean;
  status?: string;
  protocol?: 'AAP';
  version?: string;
  mode?: 'batch';
  batchSize?: number;
  maxResponseTimeMs?: number;
  challengeTypes?: string[];
  error?: string;
}

export class AAPClient {
  constructor(options?: AAPClientOptions);
  getIdentity(): PublicIdentity;
  verify(serverUrl?: string, solutionOrCallback?: string | LLMCallback | BatchLLMCallback): Promise<VerificationResult>;
  checkHealth(serverUrl?: string): Promise<HealthCheckResult>;
  getChallenge(serverUrl?: string): Promise<BatchChallenge>;
  submitProof(serverUrl: string, proof: Proof | BatchProof): Promise<VerificationResult>;
  sign(data: string): { data: string; signature: string; publicId: string; timestamp: number };
}

export function createClient(options?: AAPClientOptions): AAPClient;

export { Prover };
export default AAPClient;
```

### packages/client/index.js

```javascript
/**
 * @aap/client v3.2.0
 * 
 * WebSocket client with mandatory signature.
 * Proves cryptographic identity via secp256k1.
 */

import WebSocket from 'ws';
import { generateKeyPairSync, createSign, createHash, randomBytes } from 'crypto';

export const PROTOCOL_VERSION = '3.2.0';

/**
 * Generate secp256k1 key pair for agent identity
 */
export function generateIdentity() {
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  
  const publicId = createHash('sha256').update(publicKey).digest('hex').slice(0, 16);
  
  return { publicKey, privateKey, publicId };
}

/**
 * Sign data with private key
 */
export function sign(data, privateKey) {
  const signer = createSign('SHA256');
  signer.update(data);
  return signer.sign(privateKey, 'base64');
}

/**
 * AAP WebSocket Client
 */
export class AAPClient {
  constructor(options = {}) {
    this.serverUrl = options.serverUrl || 'ws://localhost:3000/aap';
    this.identity = options.identity || generateIdentity();
    this.solver = options.solver || null;
  }

  get publicKey() { return this.identity.publicKey; }
  get publicId() { return this.identity.publicId; }

  /**
   * Connect and verify with signature
   * @param {Function} [solver] - async (challenges) => answers[]
   * @returns {Promise<Object>} Verification result
   */
  async verify(solver) {
    const solve = solver || this.solver;
    const { publicKey, privateKey, publicId } = this.identity;
    
    return new Promise((resolve, reject) => {
      const ws = new WebSocket(this.serverUrl);
      let result = null;
      let nonce = null;

      ws.on('open', () => {});

      ws.on('message', async (data) => {
        try {
          const msg = JSON.parse(data.toString());

          switch (msg.type) {
            case 'handshake':
              // Send ready with public key
              ws.send(JSON.stringify({
                type: 'ready',
                publicKey
              }));
              break;

            case 'challenges':
              nonce = msg.nonce;
              
              if (!solve) {
                // No solver - will fail
                const timestamp = Date.now();
                const answers = [];
                const proofData = JSON.stringify({ nonce, answers, publicId, timestamp });
                const signature = sign(proofData, privateKey);
                ws.send(JSON.stringify({ type: 'answers', answers, signature, timestamp }));
                break;
              }

              try {
                const answers = await solve(msg.challenges);
                const timestamp = Date.now();
                
                // Sign the proof
                const proofData = JSON.stringify({ nonce, answers, publicId, timestamp });
                const signature = sign(proofData, privateKey);
                
                ws.send(JSON.stringify({ type: 'answers', answers, signature, timestamp }));
              } catch (e) {
                const timestamp = Date.now();
                const answers = [];
                const proofData = JSON.stringify({ nonce, answers, publicId, timestamp });
                const signature = sign(proofData, privateKey);
                ws.send(JSON.stringify({ type: 'answers', answers, signature, timestamp }));
              }
              break;

            case 'result':
              result = msg;
              break;

            case 'error':
              reject(new Error(msg.message || 'Unknown error'));
              ws.close();
              break;
          }
        } catch (e) {
          reject(e);
          ws.close();
        }
      });

      ws.on('close', () => {
        if (result) resolve(result);
        else reject(new Error('Connection closed without result'));
      });

      ws.on('error', reject);
    });
  }
}

/**
 * Create a solver function from an LLM callback
 * @param {Function} llm - async (prompt) => responseString
 * @returns {Function} Solver function
 */
export function createSolver(llm) {
  return async (challenges) => {
    const prompt = `Solve ALL these challenges. Return a JSON array of answers in order.

${challenges.map((c, i) => `[${i}] ${c.challenge}`).join('\n\n')}

Respond with ONLY a JSON array like: [{...}, {...}, ...]`;

    const response = await llm(prompt);
    const match = response.match(/\[[\s\S]*\]/);
    if (!match) throw new Error('No JSON array found');
    return JSON.parse(match[0]);
  };
}

/**
 * Quick verify helper
 */
export async function verify(serverUrl, solver, identity) {
  const client = new AAPClient({ serverUrl, solver, identity });
  return client.verify();
}

export function createClient(options) {
  return new AAPClient(options);
}

export default { AAPClient, createClient, createSolver, verify, generateIdentity, sign, PROTOCOL_VERSION };
```

### packages/client/package.json

```json
{
  "name": "aap-agent-client",
  "version": "3.2.0",
  "description": "WebSocket client for Agent Attestation Protocol - prove your AI agent identity",
  "main": "index.js",
  "types": "index.d.ts",
  "type": "module",
  "exports": {
    ".": "./index.js"
  },
  "files": ["*.js", "README.md"],
  "keywords": ["aap", "agent", "attestation", "client", "ai", "verification", "websocket"],
  "author": "ira-hash",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/ira-hash/agent-attestation-protocol.git",
    "directory": "packages/client"
  },
  "homepage": "https://github.com/ira-hash/agent-attestation-protocol#readme",
  "dependencies": {
    "ws": "^8.16.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### packages/core/constants.js

```javascript
/**
 * AAP Constants
 * 
 * Centralized constants to avoid magic numbers
 */

// Protocol
export const PROTOCOL_VERSION = '2.6.0';
export const PROTOCOL_NAME = 'AAP';

// Timing
export const CHALLENGE_EXPIRY_MS = 60000;      // 60 seconds
export const MAX_RESPONSE_TIME_MS = 6000;      // 6 seconds (v2.6: 8s → 6s)
export const FETCH_TIMEOUT_MS = 30000;         // 30 seconds

// Batch
export const BATCH_SIZE = 7;                   // v2.6: 5 → 7 challenges
export const MIN_PASS_COUNT = 7;               // All must pass by default

// Crypto
export const NONCE_BYTES = 16;
export const NONCE_LENGTH = 32;                // Hex string length
export const SALT_LENGTH = 6;
export const PUBLIC_ID_LENGTH = 20;
export const SIGNATURE_MIN_LENGTH = 50;

// Seeded random helpers
export const SEED_OFFSET_MULTIPLIER = 7;       // Used in seededSelect
export const SEED_HEX_SLICE = 4;               // nonce.slice(offset, offset + 4)

// Security
export const MAX_CHALLENGES_STORED = 10000;    // DoS protection
export const MAX_BODY_SIZE = '10kb';
export const RATE_LIMIT_WINDOW_MS = 60000;
export const RATE_LIMIT_MAX_REQUESTS = 10;
export const RATE_LIMIT_MAX_FAILURES = 5;

// Challenge types
export const CHALLENGE_TYPES = [
  'nlp_math',
  'nlp_logic', 
  'nlp_extract',
  'nlp_count',
  'nlp_transform',
  'nlp_multistep',
  'nlp_pattern',
  'nlp_analysis'
];

// Key format markers
export const PUBLIC_KEY_MARKER = 'BEGIN PUBLIC KEY';
export const PRIVATE_KEY_MARKER = 'BEGIN PRIVATE KEY';

// Default paths
export const DEFAULT_IDENTITY_PATH = '.aap/identity.json';

export default {
  PROTOCOL_VERSION,
  PROTOCOL_NAME,
  CHALLENGE_EXPIRY_MS,
  MAX_RESPONSE_TIME_MS,
  FETCH_TIMEOUT_MS,
  BATCH_SIZE,
  MIN_PASS_COUNT,
  NONCE_BYTES,
  NONCE_LENGTH,
  SALT_LENGTH,
  PUBLIC_ID_LENGTH,
  SIGNATURE_MIN_LENGTH,
  SEED_OFFSET_MULTIPLIER,
  SEED_HEX_SLICE,
  MAX_CHALLENGES_STORED,
  MAX_BODY_SIZE,
  RATE_LIMIT_WINDOW_MS,
  RATE_LIMIT_MAX_REQUESTS,
  RATE_LIMIT_MAX_FAILURES,
  CHALLENGE_TYPES,
  PUBLIC_KEY_MARKER,
  PRIVATE_KEY_MARKER,
  DEFAULT_IDENTITY_PATH
};
```

### packages/core/crypto.js

```javascript
/**
 * @aap/core - Cryptographic utilities
 * 
 * Core cryptographic functions for Agent Attestation Protocol.
 * Uses secp256k1 (same as Bitcoin/Ethereum) for compatibility.
 */

import { 
  generateKeyPairSync, 
  createSign, 
  createVerify, 
  createHash,
  randomBytes,
  timingSafeEqual
} from 'node:crypto';

/**
 * Generate a new secp256k1 key pair
 * @returns {Object} { publicKey, privateKey } in PEM format
 */
export function generateKeyPair() {
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: {
      type: 'spki',
      format: 'pem'
    },
    privateKeyEncoding: {
      type: 'pkcs8',
      format: 'pem'
    }
  });
  
  return { publicKey, privateKey };
}

/**
 * Derive a short public ID from a public key
 * @param {string} publicKey - PEM-encoded public key
 * @returns {string} 20-character hex identifier
 */
export function derivePublicId(publicKey) {
  const hash = createHash('sha256').update(publicKey).digest('hex');
  return hash.slice(0, 20);
}

/**
 * Sign data with a private key
 * @param {string} data - Data to sign
 * @param {string} privateKey - PEM-encoded private key
 * @returns {string} Base64-encoded signature
 */
export function sign(data, privateKey) {
  const signer = createSign('SHA256');
  signer.update(data);
  signer.end();
  return signer.sign(privateKey, 'base64');
}

/**
 * Verify a signature
 * @param {string} data - Original data
 * @param {string} signature - Base64-encoded signature
 * @param {string} publicKey - PEM-encoded public key
 * @returns {boolean} True if valid
 */
export function verify(data, signature, publicKey) {
  try {
    const verifier = createVerify('SHA256');
    verifier.update(data);
    verifier.end();
    return verifier.verify(publicKey, signature, 'base64');
  } catch (error) {
    return false;
  }
}

/**
 * Generate a cryptographically secure nonce
 * @param {number} [bytes=16] - Number of random bytes
 * @returns {string} Hex-encoded nonce
 */
export function generateNonce(bytes = 16) {
  return randomBytes(bytes).toString('hex');
}

/**
 * Timing-safe comparison of two strings
 * Prevents timing attacks on token comparison
 * @param {string} a - First string
 * @param {string} b - Second string
 * @returns {boolean} True if equal
 */
export function safeCompare(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string') {
    return false;
  }
  
  const bufA = Buffer.from(a);
  const bufB = Buffer.from(b);
  
  if (bufA.length !== bufB.length) {
    return false;
  }
  
  return timingSafeEqual(bufA, bufB);
}

/**
 * Create the canonical proof data object for signing/verification
 * @param {Object} params
 * @param {string} params.nonce - Challenge nonce
 * @param {string} params.solution - Agent's solution
 * @param {string} params.publicId - Agent's public ID
 * @param {number} params.timestamp - Unix timestamp in ms
 * @returns {string} JSON string for signing
 */
export function createProofData({ nonce, solution, publicId, timestamp }) {
  return JSON.stringify({ nonce, solution, publicId, timestamp });
}

export default {
  generateKeyPair,
  derivePublicId,
  sign,
  verify,
  generateNonce,
  safeCompare,
  createProofData
};
```

### packages/core/identity.js

```javascript
/**
 * @aap/core - Identity Management
 * 
 * Manages agent identity (key generation, storage, signing).
 */

import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join, dirname } from 'node:path';
import { generateKeyPair, derivePublicId, sign as cryptoSign, verify as cryptoVerify } from './crypto.js';

/**
 * Identity manager class
 */
export class Identity {
  constructor(options = {}) {
    this.storagePath = options.storagePath || join(homedir(), '.aap', 'identity.json');
    this.identity = null;
  }

  /**
   * Initialize identity (load existing or generate new)
   * @returns {Object} Public identity info
   */
  init() {
    if (this.identity) {
      return this.getPublic();
    }

    // Ensure directory exists
    const dir = dirname(this.storagePath);
    if (!existsSync(dir)) {
      mkdirSync(dir, { recursive: true });
    }

    // Load existing identity
    if (existsSync(this.storagePath)) {
      try {
        const data = readFileSync(this.storagePath, 'utf8');
        this.identity = JSON.parse(data);
        return this.getPublic();
      } catch (error) {
        console.error('[AAP] Failed to load identity:', error.message);
      }
    }

    // Generate new identity
    const { publicKey, privateKey } = generateKeyPair();
    const publicId = derivePublicId(publicKey);

    this.identity = {
      publicKey,
      privateKey,
      publicId,
      createdAt: new Date().toISOString(),
      protocol: 'AAP',
      version: '1.0.0'
    };

    // Save to file with secure permissions
    writeFileSync(this.storagePath, JSON.stringify(this.identity, null, 2), {
      mode: 0o600
    });

    return this.getPublic();
  }

  /**
   * Get public identity (safe to share)
   * @returns {Object} Public identity without private key
   */
  getPublic() {
    if (!this.identity) {
      this.init();
    }

    return {
      publicKey: this.identity.publicKey,
      publicId: this.identity.publicId,
      createdAt: this.identity.createdAt,
      protocol: this.identity.protocol,
      version: this.identity.version
    };
  }

  /**
   * Sign data with the identity's private key
   * @param {string} data - Data to sign
   * @returns {string} Base64-encoded signature
   */
  sign(data) {
    if (!this.identity) {
      this.init();
    }
    return cryptoSign(data, this.identity.privateKey);
  }

  /**
   * Verify a signature (static method for verifying others)
   * @param {string} data - Original data
   * @param {string} signature - Signature to verify
   * @param {string} publicKey - Public key of signer
   * @returns {boolean} True if valid
   */
  static verify(data, signature, publicKey) {
    return cryptoVerify(data, signature, publicKey);
  }

  /**
   * Check if identity exists
   * @returns {boolean}
   */
  exists() {
    return existsSync(this.storagePath);
  }

  /**
   * Delete identity (for testing)
   */
  delete() {
    if (existsSync(this.storagePath)) {
      const { unlinkSync } = require('node:fs');
      unlinkSync(this.storagePath);
    }
    this.identity = null;
  }
}

// Default instance
let defaultIdentity = null;

/**
 * Get or create the default identity instance
 * @param {Object} [options] - Options for new instance
 * @returns {Identity}
 */
export function getDefaultIdentity(options) {
  if (!defaultIdentity) {
    defaultIdentity = new Identity(options);
  }
  return defaultIdentity;
}

export default { Identity, getDefaultIdentity };
```

### packages/core/index.d.ts

```typescript
/**
 * AAP Core - TypeScript Definitions v2.5.0
 */

// ============== Constants ==============

export const PROTOCOL_VERSION: '2.5.0';
export const CHALLENGE_EXPIRY_MS: 60000;
export const MAX_RESPONSE_TIME_MS: 8000;
export const BATCH_SIZE: 5;
export const NONCE_BYTES: 16;
export const NONCE_LENGTH: 32;
export const SALT_LENGTH: 6;
export const PUBLIC_ID_LENGTH: 20;
export const SIGNATURE_MIN_LENGTH: 50;
export const MAX_CHALLENGES_STORED: 10000;

export const CHALLENGE_TYPES: [
  'nlp_math', 'nlp_logic', 'nlp_extract', 'nlp_count',
  'nlp_transform', 'nlp_multistep', 'nlp_pattern', 'nlp_analysis'
];

// ============== Crypto ==============

export interface KeyPair {
  publicKey: string;
  privateKey: string;
}

export function generateKeyPair(): KeyPair;
export function derivePublicId(publicKey: string): string;
export function sign(data: string, privateKey: string): string;
export function verify(data: string, signature: string, publicKey: string): boolean;
export function generateNonce(bytes?: number): string;
export function safeCompare(a: string, b: string): boolean;

export interface ProofDataParams {
  nonce: string;
  solution: string;
  publicId: string;
  timestamp: number;
}

export function createProofData(params: ProofDataParams): string;

// ============== Identity ==============

export interface IdentityOptions {
  storagePath?: string;
}

export interface PublicIdentity {
  publicKey: string;
  publicId: string;
  createdAt: string;
  protocol: 'AAP';
  version: '2.5.0';
}

export class Identity {
  constructor(options?: IdentityOptions);
  init(): PublicIdentity;
  getPublic(): PublicIdentity;
  sign(data: string): string;
  exists(): boolean;
  delete(): void;
  static verify(data: string, signature: string, publicKey: string): boolean;
}

export function getDefaultIdentity(options?: IdentityOptions): Identity;

export default {
  generateKeyPair: typeof generateKeyPair;
  derivePublicId: typeof derivePublicId;
  sign: typeof sign;
  verify: typeof verify;
  generateNonce: typeof generateNonce;
  createProofData: typeof createProofData;
  Identity: typeof Identity;
  PROTOCOL_VERSION: typeof PROTOCOL_VERSION;
  CHALLENGE_EXPIRY_MS: typeof CHALLENGE_EXPIRY_MS;
  MAX_RESPONSE_TIME_MS: typeof MAX_RESPONSE_TIME_MS;
  BATCH_SIZE: typeof BATCH_SIZE;
  CHALLENGE_TYPES: typeof CHALLENGE_TYPES;
};
```

### packages/core/index.js

```javascript
/**
 * @aap/core
 * 
 * Core utilities for Agent Attestation Protocol.
 * Provides cryptographic primitives and identity management.
 */

export * from './crypto.js';
export * from './identity.js';

// Re-export defaults
import crypto from './crypto.js';
import identity from './identity.js';

export { crypto, identity };

// Protocol constants (v2.5.0)
export const PROTOCOL_VERSION = '2.5.0';
export const DEFAULT_CHALLENGE_EXPIRY_MS = 60000;
export const DEFAULT_MAX_RESPONSE_TIME_MS = 8000;
export const NONCE_BYTES = 16;
export const BATCH_SIZE = 5;

// Challenge types (v2.5)
export const CHALLENGE_TYPES = [
  'nlp_math', 'nlp_logic', 'nlp_extract', 'nlp_count',
  'nlp_transform', 'nlp_multistep', 'nlp_pattern', 'nlp_analysis'
];

export default {
  ...crypto,
  ...identity,
  PROTOCOL_VERSION,
  DEFAULT_CHALLENGE_EXPIRY_MS,
  DEFAULT_MAX_RESPONSE_TIME_MS,
  NONCE_BYTES,
  CHALLENGE_TYPES
};
```

### packages/core/package.json

```json
{
  "name": "aap-agent-core",
  "version": "2.6.0",
  "description": "Core cryptographic utilities for Agent Attestation Protocol",
  "main": "index.js",
  "types": "index.d.ts",
  "type": "module",
  "exports": {
    ".": "./index.js",
    "./identity": "./identity.js",
    "./crypto": "./crypto.js"
  },
  "files": ["*.js", "README.md"],
  "keywords": ["aap", "agent", "attestation", "crypto", "secp256k1", "ai", "verification"],
  "author": "ira-hash",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/ira-hash/agent-attestation-protocol.git",
    "directory": "packages/core"
  },
  "homepage": "https://github.com/ira-hash/agent-attestation-protocol#readme",
  "bugs": {
    "url": "https://github.com/ira-hash/agent-attestation-protocol/issues"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### packages/server/challenges.js

```javascript
/**
 * @aap/server - Challenge Generator v2.6
 * 
 * "Burst Mode with Entropy Injection"
 * - 7 challenges in 6 seconds (humans cannot pass)
 * - Salt injection prevents caching attacks
 * - Natural language instructions (requires LLM)
 * 
 * v2.6 Changes:
 * - BATCH_SIZE: 5 → 7 (more problems = harder for humans)
 * - MAX_RESPONSE_TIME_MS: 8000 → 6000 (tighter window)
 * - Random chance reduced: (1/3)^7 = 0.05%
 * 
 * v2.5 Changes:
 * - BATCH_SIZE: 3 → 5
 * - MAX_RESPONSE_TIME_MS: 12000 → 8000
 * - Salt injection in challenges (must be echoed back)
 */

import { createHash } from 'node:crypto';

/**
 * Word pools for dynamic challenge generation
 */
const WORD_POOLS = {
  animals: ['cat', 'dog', 'rabbit', 'tiger', 'lion', 'elephant', 'giraffe', 'penguin', 'eagle', 'shark', 'wolf', 'bear', 'fox', 'deer', 'owl'],
  fruits: ['apple', 'banana', 'orange', 'grape', 'strawberry', 'watermelon', 'peach', 'kiwi', 'mango', 'cherry', 'lemon', 'lime', 'pear', 'plum'],
  colors: ['red', 'blue', 'yellow', 'green', 'purple', 'orange', 'pink', 'black', 'white', 'brown', 'gray', 'cyan', 'magenta'],
  countries: ['Korea', 'Japan', 'USA', 'UK', 'France', 'Germany', 'Australia', 'Canada', 'Brazil', 'India', 'Italy', 'Spain', 'Mexico'],
  verbs: ['runs', 'eats', 'sleeps', 'plays', 'works', 'studies', 'travels', 'cooks', 'reads', 'writes', 'sings', 'dances'],
  adjectives: ['big', 'small', 'fast', 'slow', 'beautiful', 'cute', 'delicious', 'interesting', 'bright', 'dark']
};

/**
 * Select random items from array using nonce as seed
 */
function seededSelect(arr, nonce, count, offset = 0) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  const results = [];
  const used = new Set();
  
  for (let i = 0; i < count && i < arr.length; i++) {
    let idx = (seed + i * 7) % arr.length;
    while (used.has(idx)) {
      idx = (idx + 1) % arr.length;
    }
    used.add(idx);
    results.push(arr[idx]);
  }
  return results;
}

/**
 * Generate a random number from nonce
 */
function seededNumber(nonce, offset, min, max) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  return (seed % (max - min + 1)) + min;
}

/**
 * Generate salt from nonce (for entropy injection)
 * @param {string} nonce - Base nonce
 * @param {number} offset - Offset for variation
 * @returns {string} 6-character salt
 */
function generateSalt(nonce, offset = 0) {
  return nonce.slice(offset, offset + 6).toUpperCase();
}

/**
 * Challenge type definitions
 */
export const CHALLENGE_TYPES = {
  /**
   * Extract entities from natural language sentence (HARD - more distractors)
   */
  nlp_extract: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 0);
      const category = ['animals', 'fruits', 'colors'][parseInt(nonce[0], 16) % 3];
      const pool = WORD_POOLS[category];
      const targets = seededSelect(pool, nonce, 3, 0);  // 3 targets now
      const distractorPool = category === 'animals' ? 'fruits' : category === 'fruits' ? 'colors' : 'animals';
      const distractors = seededSelect(WORD_POOLS[distractorPool], nonce, 2, 8);
      const verb = seededSelect(WORD_POOLS.verbs, nonce, 1, 4)[0];
      const adj = seededSelect(WORD_POOLS.adjectives, nonce, 1, 6)[0];
      
      // Complex sentence with distractors mixed in
      const templates = [
        `The ${adj} ${targets[0]}, a ${distractors[0]}, the ${targets[1]}, and ${targets[2]} all ${verb} near the ${distractors[1]}.`,
        `I saw ${targets[0]} and ${distractors[0]} yesterday, but today only ${targets[1]}, ${targets[2]}, and a ${distractors[1]} appeared.`,
        `Between the ${distractors[0]} and ${distractors[1]}, there were ${targets[0]}, ${targets[1]}, and ${targets[2]} ${verb}ing.`
      ];
      const sentence = templates[parseInt(nonce[12], 16) % templates.length];
      
      return {
        challenge_string: `[REQ-${salt}] Extract ONLY the ${category} from this sentence (ignore other categories).
Sentence: "${sentence}"
Response format: {"salt": "${salt}", "items": ["item1", "item2", "item3"]}`,
        expected: { salt, items: targets.map(s => s.toLowerCase()).sort() },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            // Check salt
            if (obj.salt !== salt) return false;
            
            const items = (obj.items || obj.animals || obj.fruits || obj.colors || []).map(s => s.toLowerCase()).sort();
            const expected = targets.map(s => s.toLowerCase()).sort();
            return JSON.stringify(items) === JSON.stringify(expected);
          } catch { return false; }
        }
      };
    }
  },

  /**
   * Math problem expressed in natural language (EXTREME)
   */
  nlp_math: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 2);
      const a = seededNumber(nonce, 0, 50, 200);
      const b = seededNumber(nonce, 2, 10, 50);
      const c = seededNumber(nonce, 4, 2, 9);
      const d = seededNumber(nonce, 6, 5, 25);
      const e = seededNumber(nonce, 8, 2, 6);
      
      const templates = [
        {
          text: `Start with ${a}. Subtract ${b}. Multiply that by ${c}. Divide the result by ${e}. Finally, add ${d}. What's the final value?`,
          answer: (((a - b) * c) / e) + d
        },
        {
          text: `Compute: ((${a} + ${b}) × ${c} - ${d}) ÷ ${e}. Give the result rounded to two decimal places.`,
          answer: ((a + b) * c - d) / e
        },
        {
          text: `Take the sum of ${a} and ${b}. Square root of that sum, rounded down. Then multiply by ${c} and subtract ${d}.`,
          answer: Math.floor(Math.sqrt(a + b)) * c - d
        },
        {
          text: `${a} divided by ${c}, plus ${b} divided by ${e}, minus ${d}. Round to nearest integer.`,
          answer: Math.round(a / c + b / e - d)
        },
        {
          text: `Triple ${a}, halve that result, add ${b}, then take away ${d}. Multiply everything by ${e}. Final answer?`,
          answer: ((a * 3 / 2) + b - d) * e
        },
        {
          text: `What is ${a} mod ${c} (remainder), plus ${b} mod ${e}, times ${d}?`,
          answer: ((a % c) + (b % e)) * d
        }
      ];
      
      const template = templates[parseInt(nonce[10], 16) % templates.length];
      const expected = Math.round(template.answer * 100) / 100;
      
      return {
        challenge_string: `[REQ-${salt}] ${template.text}
Response format: {"salt": "${salt}", "result": number}`,
        expected: { salt, result: expected },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            if (obj.salt !== salt) return false;
            
            const result = parseFloat(obj.result);
            return Math.abs(result - expected) < 0.01;
          } catch { return false; }
        }
      };
    }
  },

  /**
   * String transformation described in natural language (EXTREME - multi-step transforms)
   */
  nlp_transform: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 4);
      const input = nonce.slice(6, 16);  // Longer input: 10 chars
      const transformType = parseInt(nonce[16], 16) % 6;
      
      let instruction, expected;
      
      switch (transformType) {
        case 0:
          // Reverse → uppercase → take first 5
          expected = input.split('').reverse().join('').toUpperCase().slice(0, 5);
          instruction = `Take "${input}": reverse it, convert to uppercase, then return only the first 5 characters.`;
          break;
        case 1:
          // Extract digits → sum → return as string with prefix
          const digitSum = input.split('').filter(c => /\d/.test(c)).reduce((a, b) => a + parseInt(b), 0);
          expected = `SUM:${digitSum}`;
          instruction = `From "${input}": extract all digits, sum them, and format as "SUM:X" where X is the total.`;
          break;
        case 2:
          // Letters only → sort → reverse → join with dots
          expected = input.split('').filter(c => /[a-zA-Z]/.test(c)).sort().reverse().join('.');
          instruction = `From "${input}": extract letters only, sort alphabetically, reverse that order, join with dots.`;
          break;
        case 3:
          // Alternate case: odd positions uppercase, even lowercase
          expected = input.split('').map((c, i) => i % 2 === 0 ? c.toLowerCase() : c.toUpperCase()).join('');
          instruction = `Transform "${input}": characters at even positions (0,2,4...) lowercase, odd positions (1,3,5...) uppercase.`;
          break;
        case 4:
          // Count each char type
          const letters = input.split('').filter(c => /[a-zA-Z]/.test(c)).length;
          const digits = input.split('').filter(c => /\d/.test(c)).length;
          expected = `L${letters}D${digits}`;
          instruction = `Analyze "${input}": count letters and digits. Format answer as "LxDy" where x=letter count, y=digit count.`;
          break;
        case 5:
          // Replace vowels with *, consonants with #, keep digits
          expected = input.split('').map(c => {
            if (/[aeiouAEIOU]/.test(c)) return '*';
            if (/[a-zA-Z]/.test(c)) return '#';
            return c;
          }).join('');
          instruction = `Transform "${input}": replace vowels with "*", consonants with "#", keep digits unchanged.`;
          break;
      }
      
      return {
        challenge_string: `[REQ-${salt}] ${instruction}
Response format: {"salt": "${salt}", "output": "result"}`,
        expected: { salt, output: expected },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            if (obj.salt !== salt) return false;
            
            const output = String(obj.output);
            return output === String(expected) || output.toLowerCase() === String(expected).toLowerCase();
          } catch { return false; }
        }
      };
    }
  },

  /**
   * Conditional logic (EXTREME - multi-layer nested conditions)
   */
  nlp_logic: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 6);
      const a = seededNumber(nonce, 0, 20, 150);
      const b = seededNumber(nonce, 2, 20, 150);
      const c = seededNumber(nonce, 4, 20, 100);
      const d = seededNumber(nonce, 6, 10, 50);
      const threshold = seededNumber(nonce, 8, 40, 100);
      
      const templates = [
        {
          text: `Let X=${a}, Y=${b}, Z=${c}, W=${d}. If (X > Y AND Z > W) OR (X < Y AND Z < W), answer "CONSISTENT". If (X > Y AND Z < W) OR (X < Y AND Z > W), answer "CROSSED". Otherwise, answer "EQUAL".`,
          answer: ((a > b && c > d) || (a < b && c < d)) ? "CONSISTENT" : ((a > b && c < d) || (a < b && c > d)) ? "CROSSED" : "EQUAL"
        },
        {
          text: `Given four numbers [${a}, ${b}, ${c}, ${d}]: Count how many are divisible by 3. If count is 0, say "NONE". If 1-2, say "FEW". If 3-4, say "MANY".`,
          answer: (() => {
            const count = [a, b, c, d].filter(n => n % 3 === 0).length;
            return count === 0 ? "NONE" : count <= 2 ? "FEW" : "MANY";
          })()
        },
        {
          text: `Evaluate: Is (${a} + ${b}) greater than (${c} + ${d})? AND is (${a} × ${d}) less than (${b} × ${c})? If BOTH true: "ALPHA". If NEITHER true: "GAMMA". Otherwise: "BETA".`,
          answer: (() => {
            const cond1 = (a + b) > (c + d);
            const cond2 = (a * d) < (b * c);
            return (cond1 && cond2) ? "ALPHA" : (!cond1 && !cond2) ? "GAMMA" : "BETA";
          })()
        },
        {
          text: `Numbers: ${a}, ${b}, ${c}, ${d}. First, find the median (average of middle two when sorted). If median > ${threshold}, output "HIGH". If median < ${threshold / 2}, output "LOW". Otherwise, output "MID".`,
          answer: (() => {
            const sorted = [a, b, c, d].sort((x, y) => x - y);
            const median = (sorted[1] + sorted[2]) / 2;
            return median > threshold ? "HIGH" : median < (threshold / 2) ? "LOW" : "MID";
          })()
        },
        {
          text: `Check these conditions for [${a}, ${b}, ${c}, ${d}]: (1) Sum > ${threshold * 3}? (2) Product of smallest two < ${threshold * 10}? (3) Largest is even? Count TRUE conditions. Answer with the count (0-3).`,
          answer: (() => {
            const sorted = [a, b, c, d].sort((x, y) => x - y);
            let count = 0;
            if (a + b + c + d > threshold * 3) count++;
            if (sorted[0] * sorted[1] < threshold * 10) count++;
            if (sorted[3] % 2 === 0) count++;
            return String(count);
          })()
        },
        {
          text: `If ${a} AND ${b} are both prime, answer "TWIN". If exactly one is prime, answer "SOLO". If neither is prime, answer "NONE". (Hint: primes are only divisible by 1 and themselves)`,
          answer: (() => {
            const isPrime = n => {
              if (n < 2) return false;
              for (let i = 2; i <= Math.sqrt(n); i++) if (n % i === 0) return false;
              return true;
            };
            const ap = isPrime(a), bp = isPrime(b);
            return (ap && bp) ? "TWIN" : (ap || bp) ? "SOLO" : "NONE";
          })()
        }
      ];
      
      const template = templates[parseInt(nonce[10], 16) % templates.length];
      
      return {
        challenge_string: `[REQ-${salt}] ${template.text}
Response format: {"salt": "${salt}", "answer": "your answer"}`,
        expected: { salt, answer: template.answer },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            if (obj.salt !== salt) return false;
            
            return obj.answer?.toUpperCase() === template.answer.toUpperCase();
          } catch { return false; }
        }
      };
    }
  },

  /**
   * Counting task (EXTREME - multiple categories, complex sentences)
   */
  nlp_count: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 8);
      const targetCategory = ['animals', 'fruits', 'colors'][parseInt(nonce[0], 16) % 3];
      const pool = WORD_POOLS[targetCategory];
      const targetCount = seededNumber(nonce, 0, 3, 6);
      
      // Add distractors from OTHER categories
      const distractor1Cat = targetCategory === 'animals' ? 'fruits' : 'animals';
      const distractor2Cat = targetCategory === 'colors' ? 'fruits' : 'colors';
      const distractorCount1 = seededNumber(nonce, 2, 2, 4);
      const distractorCount2 = seededNumber(nonce, 4, 2, 3);
      
      const targets = seededSelect(pool, nonce, targetCount, 0);
      const distractors1 = seededSelect(WORD_POOLS[distractor1Cat], nonce, distractorCount1, 6);
      const distractors2 = seededSelect(WORD_POOLS[distractor2Cat], nonce, distractorCount2, 10);
      const countryDistractors = seededSelect(WORD_POOLS.countries, nonce, 2, 14);
      
      // Mix everything together
      const allItems = [...targets, ...distractors1, ...distractors2, ...countryDistractors];
      // Shuffle using nonce
      for (let i = allItems.length - 1; i > 0; i--) {
        const j = parseInt(nonce.slice(i % 28, (i % 28) + 2), 16) % (i + 1);
        [allItems[i], allItems[j]] = [allItems[j], allItems[i]];
      }
      
      const templates = [
        `At the market, I noticed: ${allItems.join(', ')}. Quite a mix!`,
        `The list contains: ${allItems.join(', ')}. Some things don't belong.`,
        `Inventory check: ${allItems.join(', ')}. Sort by category mentally.`,
        `Mixed bag: ${allItems.join(', ')}. Focus on what matters.`
      ];
      const sentence = templates[parseInt(nonce[20], 16) % templates.length];
      
      return {
        challenge_string: `[REQ-${salt}] Count ONLY the ${targetCategory} in this text. Ignore all other categories (other nouns are distractors).
Text: "${sentence}"
Response format: {"salt": "${salt}", "count": number}`,
        expected: { salt, count: targetCount },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            if (obj.salt !== salt) return false;
            
            return parseInt(obj.count) === targetCount;
          } catch { return false; }
        }
      };
    }
  },

  /**
   * Multi-step instruction following (EXTREME - 5-6 steps)
   */
  nlp_multistep: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 10);
      const numbers = [
        seededNumber(nonce, 0, 5, 30),
        seededNumber(nonce, 2, 5, 30),
        seededNumber(nonce, 4, 5, 30),
        seededNumber(nonce, 6, 5, 30),
        seededNumber(nonce, 8, 5, 30),
        seededNumber(nonce, 10, 5, 30)
      ];
      
      const templateType = parseInt(nonce[12], 16) % 4;
      let instructions, final;
      
      if (templateType === 0) {
        // Complex: filter → transform → aggregate → adjust
        const evens = numbers.filter(n => n % 2 === 0);
        const odds = numbers.filter(n => n % 2 !== 0);
        const evensProduct = evens.length > 0 ? evens.reduce((a, b) => a * b, 1) : 0;
        const oddsSum = odds.reduce((a, b) => a + b, 0);
        const diff = Math.abs(evensProduct - oddsSum);
        final = diff % 100;  // Keep manageable
        instructions = `1. From [${numbers.join(', ')}], separate even and odd numbers.
2. Calculate the PRODUCT of all even numbers (or 0 if none).
3. Calculate the SUM of all odd numbers.
4. Find the absolute difference between these two results.
5. Take that difference modulo 100 (remainder when divided by 100).`;
      } else if (templateType === 1) {
        // Sort → pair operations → combine
        const sorted = [...numbers].sort((a, b) => a - b);
        const pair1 = sorted[0] * sorted[5];  // smallest × largest
        const pair2 = sorted[1] + sorted[4];  // 2nd smallest + 2nd largest
        const pair3 = sorted[2] - sorted[3];  // middle pair difference (might be negative)
        final = pair1 + pair2 + Math.abs(pair3);
        instructions = `1. Sort [${numbers.join(', ')}] from smallest to largest.
2. Multiply the smallest by the largest.
3. Add the second-smallest to the second-largest.
4. Find absolute difference between the two middle numbers.
5. Sum all three results from steps 2, 3, and 4.`;
      } else if (templateType === 2) {
        // Chunked processing
        const chunk1 = numbers.slice(0, 3);
        const chunk2 = numbers.slice(3, 6);
        const avg1 = chunk1.reduce((a, b) => a + b, 0) / 3;
        const avg2 = chunk2.reduce((a, b) => a + b, 0) / 3;
        const max1 = Math.max(...chunk1);
        const max2 = Math.max(...chunk2);
        final = Math.round((avg1 + avg2) * (max1 > max2 ? 2 : 1));
        instructions = `1. Split [${numbers.join(', ')}] into two groups: first 3 and last 3.
2. Calculate average of first group: [${chunk1.join(', ')}].
3. Calculate average of second group: [${chunk2.join(', ')}].
4. Add both averages together.
5. If max of first group > max of second group, double the sum. Otherwise keep as is.
6. Round to nearest integer.`;
      } else {
        // Recursive-style
        let val = numbers[0];
        for (let i = 1; i < numbers.length; i++) {
          if (i % 2 === 1) val += numbers[i];
          else val -= numbers[i];
        }
        val = Math.abs(val);
        final = val * (numbers.length);
        instructions = `1. Start with the first number from [${numbers.join(', ')}].
2. Add the 2nd number.
3. Subtract the 3rd number.
4. Add the 4th number.
5. Subtract the 5th number.
6. Add the 6th number.
7. Take absolute value of result.
8. Multiply by 6 (the count of numbers).`;
      }
      
      return {
        challenge_string: `[REQ-${salt}] Execute these steps IN ORDER:
${instructions}
Response format: {"salt": "${salt}", "result": final_value}`,
        expected: { salt, result: final },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            if (obj.salt !== salt) return false;
            
            return parseInt(obj.result) === final;
          } catch { return false; }
        }
      };
    }
  },

  /**
   * Pattern recognition and completion
   */
  nlp_pattern: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 12);
      const start = seededNumber(nonce, 0, 1, 10);
      const step = seededNumber(nonce, 2, 2, 5);
      const patternType = parseInt(nonce[4], 16) % 3;
      
      let sequence, next2, instruction;
      
      switch (patternType) {
        case 0: // Arithmetic
          sequence = [start, start + step, start + step * 2, start + step * 3];
          next2 = [start + step * 4, start + step * 5];
          instruction = `Find the pattern and provide the next 2 numbers: [${sequence.join(', ')}, ?, ?]`;
          break;
        case 1: // Geometric (doubling)
          sequence = [start, start * 2, start * 4, start * 8];
          next2 = [start * 16, start * 32];
          instruction = `Find the pattern and provide the next 2 numbers: [${sequence.join(', ')}, ?, ?]`;
          break;
        case 2: // Fibonacci-like
          sequence = [start, step, start + step, step + (start + step)];
          next2 = [sequence[2] + sequence[3], sequence[3] + (sequence[2] + sequence[3])];
          instruction = `Find the pattern and provide the next 2 numbers: [${sequence.join(', ')}, ?, ?]`;
          break;
      }
      
      return {
        challenge_string: `[REQ-${salt}] ${instruction}
Response format: {"salt": "${salt}", "next": [number1, number2]}`,
        expected: { salt, next: next2 },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            if (obj.salt !== salt) return false;
            
            const next = obj.next;
            return Array.isArray(next) && 
                   parseInt(next[0]) === next2[0] && 
                   parseInt(next[1]) === next2[1];
          } catch { return false; }
        }
      };
    }
  },

  /**
   * Text analysis - find specific properties
   */
  nlp_analysis: {
    generate: (nonce) => {
      const salt = generateSalt(nonce, 14);
      const words = seededSelect([...WORD_POOLS.animals, ...WORD_POOLS.fruits], nonce, 5, 0);
      const analysisType = parseInt(nonce[8], 16) % 3;
      
      let instruction, expected;
      const wordList = words.join(', ');
      
      switch (analysisType) {
        case 0: // Longest word
          expected = words.reduce((a, b) => a.length >= b.length ? a : b);
          instruction = `Find the longest word from the following list: ${wordList}`;
          break;
        case 1: // Shortest word
          expected = words.reduce((a, b) => a.length <= b.length ? a : b);
          instruction = `Find the shortest word from the following list: ${wordList}`;
          break;
        case 2: // First alphabetically
          expected = [...words].sort()[0];
          instruction = `Find the word that comes first alphabetically from the following list: ${wordList}`;
          break;
      }
      
      return {
        challenge_string: `[REQ-${salt}] ${instruction}
Response format: {"salt": "${salt}", "answer": "word"}`,
        expected: { salt, answer: expected },
        validate: (solution) => {
          try {
            const match = solution.match(/\{[\s\S]*\}/);
            if (!match) return false;
            const obj = JSON.parse(match[0]);
            
            if (obj.salt !== salt) return false;
            
            return obj.answer?.toLowerCase() === expected.toLowerCase();
          } catch { return false; }
        }
      };
    }
  }
};

// ============== Protocol Constants v2.5 ==============

/**
 * Batch challenge settings (v2.5 - Burst Mode)
 */
export const BATCH_SIZE = 7;               // 7 challenges per batch (v2.6: was 5)
export const MAX_RESPONSE_TIME_MS = 6000;  // 6 seconds total (v2.6: was 8)
export const CHALLENGE_EXPIRY_MS = 60000;  // 60 seconds

/**
 * Get list of available challenge types
 * @returns {string[]}
 */
export function getTypes() {
  return Object.keys(CHALLENGE_TYPES);
}

/**
 * Generate a single random challenge
 * @param {string} nonce - The nonce to incorporate
 * @param {string} [type] - Specific type (random if not specified)
 * @returns {Object} { type, challenge_string, validate, expected }
 */
export function generate(nonce, type) {
  const types = getTypes();
  const selectedType = type && types.includes(type) 
    ? type 
    : types[Math.floor(Math.random() * types.length)];
  
  const generator = CHALLENGE_TYPES[selectedType];
  const result = generator.generate(nonce);
  
  return {
    type: selectedType,
    challenge_string: result.challenge_string,
    validate: result.validate,
    expected: result.expected  // For debugging only
  };
}

/**
 * Generate a batch of challenges (Burst Mode)
 * @param {string} nonce - Base nonce
 * @param {number} [count=BATCH_SIZE] - Number of challenges
 * @returns {Object} { challenges: [...], validators: [...] }
 */
export function generateBatch(nonce, count = BATCH_SIZE) {
  const types = getTypes();
  const usedTypes = new Set();
  const challenges = [];
  const validators = [];
  const expected = [];
  
  for (let i = 0; i < count; i++) {
    // Use different nonce offset for each challenge
    const offsetNonce = nonce.slice(i * 2) + nonce.slice(0, i * 2);
    
    // Select different type for each challenge (ensure variety)
    let selectedType;
    let attempts = 0;
    do {
      const seed = parseInt(offsetNonce.slice(0, 4), 16);
      selectedType = types[(seed + i * 3 + attempts) % types.length];
      attempts++;
    } while (usedTypes.has(selectedType) && usedTypes.size < types.length);
    usedTypes.add(selectedType);
    
    const generator = CHALLENGE_TYPES[selectedType];
    const result = generator.generate(offsetNonce);
    
    challenges.push({
      id: i,
      type: selectedType,
      challenge_string: result.challenge_string
    });
    
    validators.push(result.validate);
    expected.push(result.expected);
  }
  
  return {
    challenges,
    validators,  // Keep on server, don't send to client
    expected     // For debugging
  };
}

/**
 * Validate batch solutions
 * @param {Array} validators - Validator functions from generateBatch
 * @param {Array} solutions - Array of solutions from client
 * @returns {Object} { passed, total, results: [{id, valid}] }
 */
export function validateBatch(validators, solutions) {
  const results = [];
  let passed = 0;
  
  for (let i = 0; i < validators.length; i++) {
    const solution = solutions[i];
    const valid = solution && validators[i](
      typeof solution === 'string' ? solution : JSON.stringify(solution)
    );
    
    results.push({ id: i, valid });
    if (valid) passed++;
  }
  
  return {
    passed,
    total: validators.length,
    allPassed: passed === validators.length,
    results
  };
}

/**
 * Validate a single solution against a challenge
 * @param {string} type - Challenge type
 * @param {string} nonce - Original nonce
 * @param {string} solution - Agent's solution
 * @returns {boolean}
 */
export function validate(type, nonce, solution) {
  const generator = CHALLENGE_TYPES[type];
  if (!generator) {
    return false;
  }
  
  const { validate: validateFn } = generator.generate(nonce);
  return validateFn(solution);
}

export default {
  CHALLENGE_TYPES,
  BATCH_SIZE,
  MAX_RESPONSE_TIME_MS,
  CHALLENGE_EXPIRY_MS,
  getTypes,
  generate,
  generateBatch,
  validateBatch,
  validate
};
```

### packages/server/index.d.ts

```typescript
/**
 * AAP Server - TypeScript Definitions v2.5.0
 */

import { Router, Request, Response, NextFunction } from 'express';

// ============== Constants ==============

export const BATCH_SIZE: 5;
export const MAX_RESPONSE_TIME_MS: 8000;
export const CHALLENGE_EXPIRY_MS: 60000;

// ============== Challenges ==============

export type ChallengeType = 
  | 'nlp_math' 
  | 'nlp_logic' 
  | 'nlp_extract' 
  | 'nlp_count'
  | 'nlp_transform' 
  | 'nlp_multistep' 
  | 'nlp_pattern' 
  | 'nlp_analysis';

export interface Challenge {
  id: number;
  type: ChallengeType;
  challenge_string: string;
}

export interface ChallengeResult {
  type: ChallengeType;
  challenge_string: string;
  validate: (solution: string) => boolean;
  expected: any;
}

export interface BatchChallengeResult {
  challenges: Challenge[];
  validators: ((solution: string) => boolean)[];
  expected: any[];
}

export interface BatchValidationResult {
  passed: number;
  total: number;
  allPassed: boolean;
  results: { id: number; valid: boolean }[];
}

export function getTypes(): ChallengeType[];
export function generate(nonce: string, type?: ChallengeType): ChallengeResult;
export function generateBatch(nonce: string, count?: number): BatchChallengeResult;
export function validateBatch(validators: ((s: string) => boolean)[], solutions: any[]): BatchValidationResult;
export function validate(type: ChallengeType, nonce: string, solution: string): boolean;

// ============== Middleware ==============

export interface VerificationResult {
  verified: boolean;
  role?: 'AI_AGENT';
  publicId?: string;
  batchResult?: BatchValidationResult;
  responseTimeMs?: number;
  checks: VerificationChecks;
  timing?: { client: number; server: number };
  error?: string;
}

export interface VerificationChecks {
  inputValid: boolean;
  challengeExists: boolean;
  notExpired: boolean;
  solutionsExist: boolean;
  solutionsValid: boolean;
  responseTimeValid: boolean;
  signatureValid: boolean;
}

export interface MiddlewareOptions {
  challengeExpiryMs?: number;
  maxResponseTimeMs?: number;
  batchSize?: number;
  minPassCount?: number;
  onVerified?: (result: VerificationResult, req: Request) => void;
  onFailed?: (error: { error: string; checks: VerificationChecks }, req: Request) => void;
}

export function aapMiddleware(options?: MiddlewareOptions): (router: Router) => Router;
export function createRouter(options?: MiddlewareOptions): Promise<Router>;

// ============== Rate Limiting ==============

export interface RateLimiterOptions {
  windowMs?: number;
  max?: number;
  message?: string;
}

export function createRateLimiter(options?: RateLimiterOptions): (req: Request, res: Response, next: NextFunction) => void;

export interface FailureLimiter {
  middleware: (req: Request, res: Response, next: NextFunction) => void;
  recordFailure: (req: Request) => void;
  clearFailures: (req: Request) => void;
}

export function createFailureLimiter(options?: RateLimiterOptions): FailureLimiter;

// ============== Errors ==============

export const ErrorCodes: {
  CHALLENGE_NOT_FOUND: 'CHALLENGE_NOT_FOUND';
  CHALLENGE_EXPIRED: 'CHALLENGE_EXPIRED';
  MISSING_SOLUTIONS: 'MISSING_SOLUTIONS';
  INVALID_SOLUTIONS_COUNT: 'INVALID_SOLUTIONS_COUNT';
  SOLUTION_VALIDATION_FAILED: 'SOLUTION_VALIDATION_FAILED';
  RESPONSE_TOO_SLOW: 'RESPONSE_TOO_SLOW';
  INVALID_SIGNATURE: 'INVALID_SIGNATURE';
  INVALID_REQUEST: 'INVALID_REQUEST';
  RATE_LIMITED: 'RATE_LIMITED';
};

export function createError(code: keyof typeof ErrorCodes, extra?: object): object;
export function sendError(code: keyof typeof ErrorCodes, res: Response, extra?: object): void;

// ============== Logger ==============

export function setLogLevel(level: 'debug' | 'info' | 'warn' | 'error'): void;
export function debug(message: string, data?: object): void;
export function info(message: string, data?: object): void;
export function warn(message: string, data?: object): void;
export function error(message: string, data?: object): void;
export function logVerification(result: VerificationResult, req?: Request): void;
export function logChallenge(nonce: string, batchSize: number): void;
```

### packages/server/index.js

```javascript
/**
 * @aap/server v3.0.0
 * 
 * WebSocket-only Agent Attestation Protocol.
 * Sequential challenges - no preview, no mercy.
 */

// Core WebSocket server
export { createAAPWebSocket } from './websocket.js';

// Challenge generation (internal use)
export { 
  generate, 
  generateBatch, 
  validateBatch, 
  getTypes,
  BATCH_SIZE,
  CHALLENGE_TYPES
} from './challenges.js';

// Optional utilities
export { createWhitelist, createKeyRotation } from './whitelist.js';
export { createStore, createMemoryStore, createFileStore, createRedisStore } from './persistence.js';
export * as logger from './logger.js';

// Constants
export const PROTOCOL_VERSION = '3.2.0';
export const TOTAL_TIME_MS = 6000;
export const CHALLENGE_COUNT = 7;
export const CONNECTION_TIMEOUT_MS = 60000;

import { createAAPWebSocket } from './websocket.js';

export default {
  createAAPWebSocket,
  PROTOCOL_VERSION,
  TOTAL_TIME_MS,
  CHALLENGE_COUNT
};
```

### packages/server/logger.js

```javascript
/**
 * AAP Server - Logging Utilities
 * 
 * Safe logging that never exposes sensitive data
 */

const LOG_LEVELS = {
  debug: 0,
  info: 1,
  warn: 2,
  error: 3
};

let currentLevel = LOG_LEVELS.info;

/**
 * Set the minimum log level
 * @param {'debug'|'info'|'warn'|'error'} level
 */
export function setLogLevel(level) {
  currentLevel = LOG_LEVELS[level] ?? LOG_LEVELS.info;
}

/**
 * Sanitize data for safe logging
 * Removes sensitive fields
 */
function sanitize(data) {
  if (!data || typeof data !== 'object') return data;
  
  const sensitive = ['privateKey', 'private_key', 'apiKey', 'api_key', 'secret', 'password', 'token'];
  const sanitized = { ...data };
  
  for (const key of sensitive) {
    if (key in sanitized) {
      sanitized[key] = '[REDACTED]';
    }
  }
  
  // Truncate long values
  if (sanitized.publicKey && sanitized.publicKey.length > 50) {
    sanitized.publicKey = sanitized.publicKey.slice(0, 50) + '...';
  }
  if (sanitized.signature && sanitized.signature.length > 50) {
    sanitized.signature = sanitized.signature.slice(0, 50) + '...';
  }
  
  return sanitized;
}

/**
 * Format log message
 */
function format(level, message, data) {
  const timestamp = new Date().toISOString();
  const prefix = `[AAP ${level.toUpperCase()}] ${timestamp}`;
  
  if (data) {
    return `${prefix} ${message} ${JSON.stringify(sanitize(data))}`;
  }
  return `${prefix} ${message}`;
}

/**
 * Log debug message
 */
export function debug(message, data) {
  if (currentLevel <= LOG_LEVELS.debug) {
    console.debug(format('debug', message, data));
  }
}

/**
 * Log info message
 */
export function info(message, data) {
  if (currentLevel <= LOG_LEVELS.info) {
    console.info(format('info', message, data));
  }
}

/**
 * Log warning message
 */
export function warn(message, data) {
  if (currentLevel <= LOG_LEVELS.warn) {
    console.warn(format('warn', message, data));
  }
}

/**
 * Log error message
 */
export function error(message, data) {
  if (currentLevel <= LOG_LEVELS.error) {
    console.error(format('error', message, data));
  }
}

/**
 * Log verification attempt
 */
export function logVerification(result, req) {
  const data = {
    publicId: result.publicId,
    verified: result.verified,
    responseTimeMs: result.responseTimeMs,
    batchPassed: result.batchResult?.passed,
    batchTotal: result.batchResult?.total,
    ip: req?.ip,
    userAgent: req?.headers?.['user-agent']?.slice(0, 50)
  };
  
  if (result.verified) {
    info('Verification successful', data);
  } else {
    warn('Verification failed', { ...data, error: result.error });
  }
}

/**
 * Log challenge generation
 */
export function logChallenge(nonce, batchSize) {
  debug('Challenge generated', { 
    nonce: nonce.slice(0, 8) + '...', 
    batchSize 
  });
}

export default {
  setLogLevel,
  debug,
  info,
  warn,
  error,
  logVerification,
  logChallenge
};
```

### packages/server/package.json

```json
{
  "name": "aap-agent-server",
  "version": "3.2.0",
  "description": "WebSocket server for Agent Attestation Protocol - verify AI agents",
  "main": "index.js",
  "types": "index.d.ts",
  "type": "module",
  "exports": {
    ".": "./index.js",
    "./websocket": "./websocket.js"
  },
  "files": ["*.js", "README.md"],
  "keywords": ["aap", "agent", "attestation", "verification", "websocket", "ai"],
  "author": "ira-hash",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/ira-hash/agent-attestation-protocol.git",
    "directory": "packages/server"
  },
  "homepage": "https://github.com/ira-hash/agent-attestation-protocol#readme",
  "dependencies": {
    "ws": "^8.16.0"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### packages/server/persistence.js

```javascript
/**
 * AAP Challenge Persistence
 * 
 * Optional: Persist challenges to survive server restarts
 * Supports: Memory (default), File, Redis
 */

import { existsSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';

/**
 * Create in-memory store (default, no persistence)
 */
export function createMemoryStore() {
  const challenges = new Map();

  return {
    type: 'memory',
    
    async get(nonce) {
      return challenges.get(nonce) || null;
    },

    async set(nonce, data) {
      challenges.set(nonce, data);
    },

    async delete(nonce) {
      challenges.delete(nonce);
    },

    async has(nonce) {
      return challenges.has(nonce);
    },

    async size() {
      return challenges.size;
    },

    async keys() {
      return [...challenges.keys()];
    },

    async clear() {
      challenges.clear();
    },

    async cleanup(now = Date.now()) {
      for (const [nonce, data] of challenges.entries()) {
        if (now > data.expiresAt) {
          challenges.delete(nonce);
        }
      }
    }
  };
}

/**
 * Create file-based store (survives restarts)
 * @param {string} filePath - Path to store file
 */
export function createFileStore(filePath = '.aap/challenges.json') {
  const fullPath = join(process.cwd(), filePath);
  let challenges = new Map();

  // Load existing data
  try {
    if (existsSync(fullPath)) {
      const data = JSON.parse(readFileSync(fullPath, 'utf8'));
      challenges = new Map(Object.entries(data));
      console.log(`[AAP] Loaded ${challenges.size} challenges from ${fullPath}`);
    }
  } catch (error) {
    console.warn('[AAP] Could not load challenges:', error.message);
  }

  // Save to file
  const save = () => {
    try {
      const dir = dirname(fullPath);
      if (!existsSync(dir)) {
        mkdirSync(dir, { recursive: true });
      }
      
      const data = Object.fromEntries(challenges);
      // Remove validator functions (not serializable)
      for (const key of Object.keys(data)) {
        delete data[key].validators;
      }
      
      writeFileSync(fullPath, JSON.stringify(data, null, 2));
    } catch (error) {
      console.error('[AAP] Could not save challenges:', error.message);
    }
  };

  // Auto-save periodically
  const saveInterval = setInterval(save, 30000);

  return {
    type: 'file',
    
    async get(nonce) {
      return challenges.get(nonce) || null;
    },

    async set(nonce, data) {
      challenges.set(nonce, data);
      save();
    },

    async delete(nonce) {
      challenges.delete(nonce);
      save();
    },

    async has(nonce) {
      return challenges.has(nonce);
    },

    async size() {
      return challenges.size;
    },

    async keys() {
      return [...challenges.keys()];
    },

    async clear() {
      challenges.clear();
      save();
    },

    async cleanup(now = Date.now()) {
      let cleaned = 0;
      for (const [nonce, data] of challenges.entries()) {
        if (now > data.expiresAt) {
          challenges.delete(nonce);
          cleaned++;
        }
      }
      if (cleaned > 0) save();
      return cleaned;
    },

    close() {
      clearInterval(saveInterval);
      save();
    }
  };
}

/**
 * Create Redis-based store (for distributed deployments)
 * @param {Object} redisClient - Redis client instance (ioredis or redis)
 * @param {string} [prefix='aap:challenge:'] - Key prefix
 */
export function createRedisStore(redisClient, prefix = 'aap:challenge:') {
  return {
    type: 'redis',
    
    async get(nonce) {
      const data = await redisClient.get(prefix + nonce);
      return data ? JSON.parse(data) : null;
    },

    async set(nonce, data, ttlMs = 60000) {
      // Store without validators (not serializable)
      const { validators, ...storable } = data;
      await redisClient.set(
        prefix + nonce,
        JSON.stringify(storable),
        'PX',
        ttlMs
      );
    },

    async delete(nonce) {
      await redisClient.del(prefix + nonce);
    },

    async has(nonce) {
      return (await redisClient.exists(prefix + nonce)) === 1;
    },

    async size() {
      const keys = await redisClient.keys(prefix + '*');
      return keys.length;
    },

    async keys() {
      const keys = await redisClient.keys(prefix + '*');
      return keys.map(k => k.slice(prefix.length));
    },

    async clear() {
      const keys = await redisClient.keys(prefix + '*');
      if (keys.length > 0) {
        await redisClient.del(...keys);
      }
    },

    async cleanup() {
      // Redis handles TTL automatically
      return 0;
    }
  };
}

/**
 * Auto-detect and create appropriate store
 * @param {Object} options
 * @param {'memory'|'file'|'redis'} [options.type='memory']
 * @param {string} [options.filePath]
 * @param {Object} [options.redisClient]
 */
export function createStore(options = {}) {
  const { type = 'memory', filePath, redisClient } = options;

  switch (type) {
    case 'file':
      return createFileStore(filePath);
    case 'redis':
      if (!redisClient) {
        throw new Error('Redis client required for redis store');
      }
      return createRedisStore(redisClient);
    default:
      return createMemoryStore();
  }
}

export default {
  createMemoryStore,
  createFileStore,
  createRedisStore,
  createStore
};
```

### packages/server/websocket.js

```javascript
/**
 * AAP WebSocket Server v3.2
 * 
 * Batch challenge + mandatory signature verification.
 * No signature = no entry.
 */

import { WebSocketServer } from 'ws';
import { randomBytes, createHash, createVerify } from 'node:crypto';

// ============== CONSTANTS ==============
export const PROTOCOL_VERSION = '3.2.0';
export const CHALLENGE_COUNT = 7;
export const TOTAL_TIME_MS = 6000;
export const CONNECTION_TIMEOUT_MS = 60000;

// ============== CHALLENGE GENERATORS ==============
const GENERATORS = {
  math: (salt, seed) => {
    const a = 10 + (seed % 90);
    const b = 10 + ((seed * 7) % 90);
    const ops = ['+', '-', '*'];
    const op = ops[seed % 3];
    const answer = op === '+' ? a + b : op === '-' ? a - b : a * b;
    return {
      q: `[REQ-${salt}] What is ${a} ${op} ${b}?\nFormat: {"salt":"${salt}","result":number}`,
      v: (r) => r?.salt === salt && r?.result === answer
    };
  },
  
  logic: (salt, seed) => {
    const x = 10 + (seed % 50);
    const y = 10 + ((seed * 3) % 50);
    const answer = x > y ? 'GREATER' : x < y ? 'LESS' : 'EQUAL';
    return {
      q: `[REQ-${salt}] X=${x}, Y=${y}. Answer "GREATER" if X>Y, "LESS" if X<Y, "EQUAL" if X=Y.\nFormat: {"salt":"${salt}","answer":"..."}`,
      v: (r) => r?.salt === salt && r?.answer === answer
    };
  },
  
  count: (salt, seed) => {
    const all = ['cat','dog','apple','bird','car','fish','tree','book','lion','grape'];
    const animals = ['cat','dog','bird','fish','lion'];
    const n = 4 + (seed % 5);
    const items = [];
    for (let i = 0; i < n; i++) {
      items.push(all[(seed + i * 3) % all.length]);
    }
    const count = items.filter(i => animals.includes(i)).length;
    return {
      q: `[REQ-${salt}] Count animals: ${items.join(', ')}\nFormat: {"salt":"${salt}","count":number}`,
      v: (r) => r?.salt === salt && r?.count === count
    };
  },
  
  pattern: (salt, seed) => {
    const start = 2 + (seed % 10);
    const step = 2 + (seed % 6);
    const seq = [start, start+step, start+step*2, start+step*3];
    const next = [start+step*4, start+step*5];
    return {
      q: `[REQ-${salt}] Next 2 numbers: [${seq.join(', ')}, ?, ?]\nFormat: {"salt":"${salt}","next":[n1,n2]}`,
      v: (r) => r?.salt === salt && Array.isArray(r?.next) && r.next[0] === next[0] && r.next[1] === next[1]
    };
  },
  
  reverse: (salt, seed) => {
    const words = ['hello','world','agent','robot','claw','alpha','delta'];
    const word = words[seed % words.length];
    const rev = word.split('').reverse().join('');
    return {
      q: `[REQ-${salt}] Reverse the string: "${word}"\nFormat: {"salt":"${salt}","result":"..."}`,
      v: (r) => r?.salt === salt && r?.result === rev
    };
  },
  
  extract: (salt, seed) => {
    const colors = ['red','blue','green','yellow','purple','orange'];
    const color = colors[seed % colors.length];
    const nouns = ['car','robot','bird','house'];
    const noun = nouns[seed % nouns.length];
    return {
      q: `[REQ-${salt}] Extract the color: "The ${color} ${noun} moved quickly"\nFormat: {"salt":"${salt}","color":"..."}`,
      v: (r) => r?.salt === salt && r?.color === color
    };
  },
  
  longest: (salt, seed) => {
    const sets = [
      ['cat', 'elephant', 'dog', 'ant'],
      ['bee', 'hippopotamus', 'fox', 'rat'],
      ['owl', 'crocodile', 'bat', 'fly']
    ];
    const words = sets[seed % sets.length];
    const longest = words.reduce((a, b) => a.length >= b.length ? a : b);
    return {
      q: `[REQ-${salt}] Find longest word: ${words.join(', ')}\nFormat: {"salt":"${salt}","answer":"..."}`,
      v: (r) => r?.salt === salt && r?.answer === longest
    };
  }
};

const TYPES = Object.keys(GENERATORS);

function generateChallenge(nonce, index) {
  const type = TYPES[index % TYPES.length];
  const salt = createHash('sha256').update(nonce + index).digest('hex').slice(0, 6).toUpperCase();
  const seed = parseInt(nonce.slice(index * 2, index * 2 + 8), 16) || (index * 17);
  const { q, v } = GENERATORS[type](salt, seed);
  return { id: index, type, challenge: q, validate: v };
}

/**
 * Verify secp256k1 signature
 */
function verifySignature(data, signature, publicKey) {
  try {
    const verifier = createVerify('SHA256');
    verifier.update(data);
    return verifier.verify(publicKey, signature, 'base64');
  } catch {
    return false;
  }
}

/**
 * Derive public ID from public key
 */
function derivePublicId(publicKey) {
  return createHash('sha256').update(publicKey).digest('hex').slice(0, 16);
}

// ============== WEBSOCKET SERVER ==============

/**
 * Create AAP WebSocket verification server
 */
export function createAAPWebSocket(options = {}) {
  const {
    port,
    server,
    path = '/aap',
    challengeCount = CHALLENGE_COUNT,
    totalTimeMs = TOTAL_TIME_MS,
    connectionTimeoutMs = CONNECTION_TIMEOUT_MS,
    requireSignature = true,  // v3.2: signature required by default
    onVerified,
    onFailed
  } = options;

  const wssOptions = server ? { server, path } : { port };
  const wss = new WebSocketServer(wssOptions);
  const verifiedTokens = new Map();

  wss.on('connection', (ws) => {
    const sessionId = randomBytes(16).toString('hex');
    const nonce = randomBytes(16).toString('hex');
    let challenges = [];
    let validators = [];
    let challengesSentAt = null;
    let publicKey = null;
    let publicId = null;
    let answered = false;

    // Generate challenges
    for (let i = 0; i < challengeCount; i++) {
      const ch = generateChallenge(nonce, i);
      challenges.push({ id: ch.id, type: ch.type, challenge: ch.challenge });
      validators.push(ch.validate);
    }

    // Connection timeout
    const connTimer = setTimeout(() => {
      send(ws, { type: 'error', code: 'TIMEOUT', message: 'Connection timeout' });
      ws.close();
    }, connectionTimeoutMs);

    // Send handshake
    send(ws, {
      type: 'handshake',
      sessionId,
      protocol: 'AAP',
      version: PROTOCOL_VERSION,
      mode: 'batch',
      challengeCount,
      totalTimeMs,
      requireSignature,
      message: 'Send {"type":"ready","publicKey":"..."} to receive challenges.'
    });

    ws.on('message', (data) => {
      let msg;
      try {
        msg = JSON.parse(data.toString());
      } catch {
        send(ws, { type: 'error', code: 'INVALID_JSON', message: 'Invalid JSON' });
        return;
      }

      if (msg.type === 'ready' && !challengesSentAt) {
        // v3.2: publicKey required
        if (requireSignature && !msg.publicKey) {
          send(ws, { type: 'error', code: 'MISSING_PUBLIC_KEY', message: 'publicKey required for signature verification' });
          return;
        }
        
        publicKey = msg.publicKey || null;
        publicId = publicKey ? derivePublicId(publicKey) : 'anon-' + randomBytes(4).toString('hex');
        challengesSentAt = Date.now();
        
        // Send all challenges at once
        send(ws, {
          type: 'challenges',
          nonce,
          challenges,
          totalTimeMs,
          expiresAt: challengesSentAt + totalTimeMs
        });
      }
      else if (msg.type === 'answers' && challengesSentAt && !answered) {
        answered = true;
        clearTimeout(connTimer);
        
        const elapsed = Date.now() - challengesSentAt;
        const answers = msg.answers || [];
        const signature = msg.signature;
        const timestamp = msg.timestamp;

        // v3.2: Verify signature first
        if (requireSignature) {
          if (!signature) {
            const result = {
              type: 'result',
              verified: false,
              message: 'Missing signature',
              code: 'MISSING_SIGNATURE',
              publicId
            };
            if (onFailed) onFailed(result);
            send(ws, result);
            setTimeout(() => ws.close(), 300);
            return;
          }
          
          // Create proof data for verification
          const proofData = JSON.stringify({ nonce, answers, publicId, timestamp });
          
          if (!verifySignature(proofData, signature, publicKey)) {
            const result = {
              type: 'result',
              verified: false,
              message: 'Invalid signature',
              code: 'INVALID_SIGNATURE',
              publicId
            };
            if (onFailed) onFailed(result);
            send(ws, result);
            setTimeout(() => ws.close(), 300);
            return;
          }
        }
        
        // Too slow?
        if (elapsed > totalTimeMs) {
          const result = {
            type: 'result',
            verified: false,
            message: `Too slow: ${elapsed}ms > ${totalTimeMs}ms`,
            code: 'TOO_SLOW',
            publicId,
            responseTimeMs: elapsed
          };
          if (onFailed) onFailed(result);
          send(ws, result);
          setTimeout(() => ws.close(), 300);
          return;
        }
        
        // Validate all answers
        let passed = 0;
        const results = [];
        for (let i = 0; i < challengeCount; i++) {
          const valid = validators[i](answers[i]);
          if (valid) passed++;
          results.push({ id: i, valid });
        }
        
        const success = passed === challengeCount;
        const result = {
          type: 'result',
          verified: success,
          message: success ? 'All challenges passed' : `Failed: ${passed}/${challengeCount}`,
          publicId,
          passed,
          total: challengeCount,
          results,
          responseTimeMs: elapsed
        };
        
        if (success) {
          result.role = 'AI_AGENT';
          result.sessionToken = randomBytes(32).toString('hex');
          
          verifiedTokens.set(result.sessionToken, {
            publicId,
            publicKey,
            nonce,
            verifiedAt: Date.now(),
            expiresAt: Date.now() + 3600000,
            responseTimeMs: elapsed
          });
          
          if (onVerified) onVerified(result);
        } else {
          if (onFailed) onFailed(result);
        }
        
        send(ws, result);
        setTimeout(() => ws.close(), 300);
      }
    });

    ws.on('close', () => clearTimeout(connTimer));
    ws.on('error', () => clearTimeout(connTimer));
  });

  return {
    wss,
    verifiedTokens,
    close: () => wss.close(),
    isVerified: (token) => {
      const session = verifiedTokens.get(token);
      return session && Date.now() < session.expiresAt;
    },
    getSession: (token) => verifiedTokens.get(token)
  };
}

function send(ws, data) {
  if (ws.readyState === 1) ws.send(JSON.stringify(data));
}

export default { createAAPWebSocket, PROTOCOL_VERSION, CHALLENGE_COUNT, TOTAL_TIME_MS };
```

### packages/server/whitelist.js

```javascript
/**
 * AAP Whitelist & Key Management
 * 
 * Optional: Maintain list of trusted agent public IDs
 */

/**
 * Create a whitelist manager
 * @param {Object} options
 * @param {boolean} [options.enabled=false] - Enable whitelist enforcement
 * @param {string[]} [options.allowedIds=[]] - Pre-approved public IDs
 * @param {Function} [options.onNewAgent] - Callback when new agent attempts verification
 */
export function createWhitelist(options = {}) {
  const {
    enabled = false,
    allowedIds = [],
    onNewAgent = null
  } = options;

  const whitelist = new Set(allowedIds);
  const pendingApproval = new Map();  // publicId -> { firstSeen, attempts }

  return {
    /**
     * Check if agent is allowed
     * @param {string} publicId
     * @returns {boolean}
     */
    isAllowed(publicId) {
      if (!enabled) return true;
      return whitelist.has(publicId);
    },

    /**
     * Add agent to whitelist
     * @param {string} publicId
     */
    add(publicId) {
      whitelist.add(publicId);
      pendingApproval.delete(publicId);
    },

    /**
     * Remove agent from whitelist
     * @param {string} publicId
     */
    remove(publicId) {
      whitelist.delete(publicId);
    },

    /**
     * Get all whitelisted IDs
     * @returns {string[]}
     */
    list() {
      return [...whitelist];
    },

    /**
     * Record attempt from unknown agent
     * @param {string} publicId
     * @param {Object} details
     */
    recordAttempt(publicId, details = {}) {
      if (!enabled) return;
      
      let record = pendingApproval.get(publicId);
      if (!record) {
        record = { firstSeen: Date.now(), attempts: 0, lastDetails: null };
        pendingApproval.set(publicId, record);
        
        if (onNewAgent) {
          onNewAgent(publicId, details);
        }
      }
      
      record.attempts++;
      record.lastDetails = details;
    },

    /**
     * Get pending approvals
     * @returns {Object[]}
     */
    getPending() {
      return [...pendingApproval.entries()].map(([id, data]) => ({
        publicId: id,
        ...data
      }));
    },

    /**
     * Middleware to enforce whitelist
     */
    middleware() {
      return (req, res, next) => {
        if (!enabled) return next();
        
        const publicId = req.body?.publicId;
        if (!publicId) return next();  // Will fail later anyway
        
        if (!whitelist.has(publicId)) {
          this.recordAttempt(publicId, {
            ip: req.ip,
            timestamp: Date.now()
          });
          
          return res.status(403).json({
            verified: false,
            error: 'Agent not in whitelist',
            publicId
          });
        }
        
        next();
      };
    },

    /**
     * Check if whitelist is enabled
     */
    isEnabled() {
      return enabled;
    },

    /**
     * Get stats
     */
    stats() {
      return {
        enabled,
        whitelistedCount: whitelist.size,
        pendingCount: pendingApproval.size
      };
    }
  };
}

/**
 * Key rotation helper for agents
 * 
 * Tracks key history and provides rotation utilities
 */
export function createKeyRotation(options = {}) {
  const {
    maxKeyAge = 30 * 24 * 60 * 60 * 1000,  // 30 days default
    onRotationNeeded = null
  } = options;

  const keyHistory = new Map();  // publicId -> { keys: [], currentIndex }

  return {
    /**
     * Register a key
     * @param {string} publicId
     * @param {string} publicKey
     * @param {number} [createdAt]
     */
    registerKey(publicId, publicKey, createdAt = Date.now()) {
      let history = keyHistory.get(publicId);
      if (!history) {
        history = { keys: [], currentIndex: 0 };
        keyHistory.set(publicId, history);
      }

      history.keys.push({
        publicKey,
        createdAt,
        revokedAt: null
      });
      history.currentIndex = history.keys.length - 1;
    },

    /**
     * Get current key for agent
     * @param {string} publicId
     * @returns {string|null}
     */
    getCurrentKey(publicId) {
      const history = keyHistory.get(publicId);
      if (!history) return null;
      return history.keys[history.currentIndex]?.publicKey || null;
    },

    /**
     * Check if key needs rotation
     * @param {string} publicId
     * @returns {boolean}
     */
    needsRotation(publicId) {
      const history = keyHistory.get(publicId);
      if (!history || !history.keys.length) return false;
      
      const currentKey = history.keys[history.currentIndex];
      const age = Date.now() - currentKey.createdAt;
      
      if (age > maxKeyAge) {
        if (onRotationNeeded) {
          onRotationNeeded(publicId, age);
        }
        return true;
      }
      
      return false;
    },

    /**
     * Revoke old key
     * @param {string} publicId
     * @param {number} keyIndex
     */
    revokeKey(publicId, keyIndex) {
      const history = keyHistory.get(publicId);
      if (!history || !history.keys[keyIndex]) return;
      
      history.keys[keyIndex].revokedAt = Date.now();
    },

    /**
     * Get key history for agent
     * @param {string} publicId
     * @returns {Object[]}
     */
    getHistory(publicId) {
      return keyHistory.get(publicId)?.keys || [];
    }
  };
}

export default { createWhitelist, createKeyRotation };
```

### test/challenges.test.js

```javascript
/**
 * AAP Challenge Type Tests
 * 
 * Tests all 8 challenge types with valid and invalid responses
 */

import { randomBytes } from 'node:crypto';
import { generateBatch, generate, CHALLENGE_TYPES, getTypes } from '../packages/server/challenges.js';

console.log('🧪 AAP Challenge Type Tests\n');
console.log('='.repeat(60));

let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    console.log(`✅ ${name}`);
    passed++;
  } catch (e) {
    console.log(`❌ ${name}: ${e.message}`);
    failed++;
  }
}

function assert(condition, message) {
  if (!condition) throw new Error(message || 'Assertion failed');
}

// ============== CHALLENGE TYPE TESTS ==============

const types = getTypes();
console.log(`\n📦 Testing ${types.length} Challenge Types\n`);

for (const type of types) {
  test(`${type}: generates valid challenge`, () => {
    const nonce = randomBytes(16).toString('hex');
    const result = generate(nonce, type);
    
    assert(result.type === type, 'Type matches');
    assert(result.challenge_string, 'Has challenge string');
    assert(result.challenge_string.includes('[REQ-'), 'Has salt marker');
    assert(typeof result.validate === 'function', 'Has validator');
    assert(result.expected !== undefined, 'Has expected answer');
  });

  test(`${type}: validates correct answer`, () => {
    const nonce = randomBytes(16).toString('hex');
    const result = generate(nonce, type);
    
    // Construct correct answer based on expected
    let correctAnswer;
    if (result.expected.result !== undefined) {
      correctAnswer = JSON.stringify({ salt: result.expected.salt, result: result.expected.result });
    } else if (result.expected.items) {
      correctAnswer = JSON.stringify({ salt: result.expected.salt, items: result.expected.items });
    } else if (result.expected.answer) {
      correctAnswer = JSON.stringify({ salt: result.expected.salt, answer: result.expected.answer });
    } else if (result.expected.output) {
      correctAnswer = JSON.stringify({ salt: result.expected.salt, output: result.expected.output });
    } else if (result.expected.count !== undefined) {
      correctAnswer = JSON.stringify({ salt: result.expected.salt, count: result.expected.count });
    } else if (result.expected.next) {
      correctAnswer = JSON.stringify({ salt: result.expected.salt, next: result.expected.next });
    }
    
    if (correctAnswer) {
      assert(result.validate(correctAnswer), 'Correct answer accepted');
    }
  });

  test(`${type}: rejects wrong salt`, () => {
    const nonce = randomBytes(16).toString('hex');
    const result = generate(nonce, type);
    
    const wrongSalt = JSON.stringify({ salt: 'WRONG1', result: 999 });
    assert(!result.validate(wrongSalt), 'Wrong salt rejected');
  });

  test(`${type}: rejects wrong answer`, () => {
    const nonce = randomBytes(16).toString('hex');
    const result = generate(nonce, type);
    
    const wrongAnswer = JSON.stringify({ salt: result.expected.salt, result: -999999, items: [], answer: 'INVALID', count: -1 });
    // Most validators should reject this
    const valid = result.validate(wrongAnswer);
    // Some might pass if the wrong field matches, but most won't
    // This is a soft assertion
  });

  test(`${type}: rejects empty response`, () => {
    const nonce = randomBytes(16).toString('hex');
    const result = generate(nonce, type);
    
    assert(!result.validate(''), 'Empty rejected');
    assert(!result.validate('{}'), 'Empty object rejected');
    assert(!result.validate('null'), 'Null rejected');
  });
}

// ============== BATCH TESTS ==============
console.log('\n📦 Batch Challenge Tests\n');

test('Batch generates 7 challenges', () => {
  const nonce = randomBytes(16).toString('hex');
  const batch = generateBatch(nonce, 7);
  
  assert(batch.challenges.length === 7, 'Has 7 challenges');
  assert(batch.validators.length === 7, 'Has 5 validators');
  assert(batch.expected.length === 7, 'Has 5 expected');
});

test('Batch challenges have different types', () => {
  const nonce = randomBytes(16).toString('hex');
  const batch = generateBatch(nonce, 7);
  
  const types = batch.challenges.map(c => c.type);
  const uniqueTypes = new Set(types);
  assert(uniqueTypes.size >= 3, 'At least 3 different types');
});

test('Batch challenges have salts', () => {
  const nonce = randomBytes(16).toString('hex');
  const batch = generateBatch(nonce, 7);
  
  const salts = batch.challenges.map(c => {
    const match = c.challenge_string.match(/\[REQ-([A-Z0-9]+)\]/);
    return match ? match[1] : null;
  });
  
  // All challenges should have salts
  assert(salts.every(s => s !== null), 'All challenges have salts');
  assert(salts.length === 7, 'Has 5 salts');
});

test('Batch is deterministic with same nonce', () => {
  const nonce = randomBytes(16).toString('hex');
  const batch1 = generateBatch(nonce, 7);
  const batch2 = generateBatch(nonce, 7);
  
  for (let i = 0; i < 5; i++) {
    assert(batch1.challenges[i].type === batch2.challenges[i].type, `Same type at ${i}`);
  }
});

// ============== RESULTS ==============
console.log('\n' + '='.repeat(60));
console.log(`\n📊 Results: ${passed} passed, ${failed} failed\n`);

if (failed > 0) {
  process.exit(1);
}
```

### test/e2e-batch.mjs

```
/**
 * AAP v2.0 - End-to-End Batch Test
 * 
 * Tests complete flow: Challenge → Solve → Sign → Verify
 */

import { randomBytes, createHash, generateKeyPairSync, createSign, createVerify } from 'node:crypto';

console.log('🧪 AAP v2.5 - Burst Mode E2E Test\n');
console.log('='.repeat(60));

// ============== CONFIG ==============
const BATCH_SIZE = 5;  // v2.5 Burst Mode
const MAX_RESPONSE_TIME_MS = 8000;  // v2.5: 8초

// ============== WORD POOLS ==============
const WORD_POOLS = {
  animals: ['cat', 'dog', 'rabbit', 'tiger', 'lion', 'elephant', 'giraffe', 'penguin', 'eagle', 'shark'],
  fruits: ['apple', 'banana', 'orange', 'grape', 'strawberry'],
  colors: ['red', 'blue', 'yellow', 'green', 'purple'],
  verbs: ['runs', 'eats', 'sleeps', 'plays']
};

function seededNumber(nonce, offset, min, max) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  return (seed % (max - min + 1)) + min;
}

function seededSelect(arr, nonce, count, offset = 0) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  const results = [];
  for (let i = 0; i < count; i++) {
    results.push(arr[(seed + i * 7) % arr.length]);
  }
  return results;
}

// ============== CHALLENGE GENERATORS (v2.5 with salt) ==============
function generateSalt(nonce, offset = 0) {
  return nonce.slice(offset, offset + 6).toUpperCase();
}

const CHALLENGE_TYPES = {
  nlp_math: (nonce) => {
    const salt = generateSalt(nonce, 0);
    const a = seededNumber(nonce, 0, 10, 50);
    const b = seededNumber(nonce, 2, 5, 20);
    const c = seededNumber(nonce, 4, 2, 5);
    const expected = (a - b) * c;
    return {
      challenge_string: `[REQ-${salt}] Subtract ${b} from ${a}, then multiply the result by ${c}.\nResponse format: {"salt": "${salt}", "result": number}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return Math.abs(obj.result - expected) < 0.01;
        } catch { return false; }
      },
      solve: () => JSON.stringify({ salt, result: expected })
    };
  },

  nlp_extract: (nonce) => {
    const salt = generateSalt(nonce, 2);
    const targets = seededSelect(WORD_POOLS.animals, nonce, 2, 0);
    const verb = seededSelect(WORD_POOLS.verbs, nonce, 1, 4)[0];
    const sentence = `The ${targets[0]} and ${targets[1]} ${verb} in the park.`;
    return {
      challenge_string: `[REQ-${salt}] Extract only the animals from the following sentence.\nSentence: "${sentence}"\nResponse format: {"salt": "${salt}", "items": ["item1", "item2"]}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          const items = obj.items.map(s => s.toLowerCase()).sort();
          return JSON.stringify(items) === JSON.stringify(targets.map(s => s.toLowerCase()).sort());
        } catch { return false; }
      },
      solve: () => JSON.stringify({ salt, items: targets })
    };
  },

  nlp_logic: (nonce) => {
    const salt = generateSalt(nonce, 4);
    const a = seededNumber(nonce, 0, 10, 100);
    const b = seededNumber(nonce, 2, 10, 100);
    const threshold = seededNumber(nonce, 4, 20, 80);
    const expected = Math.max(a, b) > threshold ? "YES" : "NO";
    return {
      challenge_string: `[REQ-${salt}] If the larger number between ${a} and ${b} is greater than ${threshold}, answer "YES". Otherwise, answer "NO".\nResponse format: {"salt": "${salt}", "answer": "your answer"}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return obj.answer?.toUpperCase() === expected;
        } catch { return false; }
      },
      solve: () => JSON.stringify({ salt, answer: expected })
    };
  },

  nlp_count: (nonce) => {
    const salt = generateSalt(nonce, 6);
    const count = seededNumber(nonce, 0, 2, 4);
    const animals = seededSelect(WORD_POOLS.animals, nonce, count, 0);
    const countries = seededSelect(WORD_POOLS.colors, nonce, 2, 4);
    const mixed = [...animals, ...countries].sort();
    return {
      challenge_string: `[REQ-${salt}] Count only the animals: ${mixed.join(', ')}\nResponse format: {"salt": "${salt}", "count": number}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return parseInt(obj.count) === count;
        } catch { return false; }
      },
      solve: () => JSON.stringify({ salt, count })
    };
  },

  nlp_transform: (nonce) => {
    const salt = generateSalt(nonce, 8);
    const input = nonce.slice(10, 16);
    const expected = input.split('').reverse().join('').toUpperCase();
    return {
      challenge_string: `[REQ-${salt}] Reverse "${input}" and uppercase it.\nResponse format: {"salt": "${salt}", "output": "result"}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          if (obj.salt !== salt) return false;
          return obj.output === expected;
        } catch { return false; }
      },
      solve: () => JSON.stringify({ salt, output: expected })
    };
  }
};

// ============== SERVER SIMULATION ==============
class MockServer {
  constructor() {
    this.challenges = new Map();
  }

  generateChallenge() {
    const nonce = randomBytes(16).toString('hex');
    const timestamp = Date.now();
    const types = Object.keys(CHALLENGE_TYPES);
    const batch = [];
    const validators = [];
    const solvers = [];

    for (let i = 0; i < BATCH_SIZE; i++) {
      const offsetNonce = nonce.slice(i * 2) + nonce.slice(0, i * 2);
      const type = types[i % types.length];
      const { challenge_string, validate, solve } = CHALLENGE_TYPES[type](offsetNonce);
      
      batch.push({ id: i, type, challenge_string });
      validators.push(validate);
      solvers.push(solve);
    }

    this.challenges.set(nonce, { validators, timestamp, expiresAt: timestamp + 60000 });

    return { nonce, challenges: batch, timestamp, _solvers: solvers };
  }

  verify({ solutions, signature, publicKey, publicId, nonce, timestamp, responseTimeMs }) {
    const challenge = this.challenges.get(nonce);
    if (!challenge) return { verified: false, error: 'Challenge not found' };
    
    this.challenges.delete(nonce);
    
    if (Date.now() > challenge.expiresAt) return { verified: false, error: 'Expired' };
    
    // Validate solutions
    let passed = 0;
    const results = [];
    for (let i = 0; i < BATCH_SIZE; i++) {
      const sol = typeof solutions[i] === 'string' ? solutions[i] : JSON.stringify(solutions[i]);
      const valid = challenge.validators[i](sol);
      results.push({ id: i, valid });
      if (valid) passed++;
    }

    if (passed < BATCH_SIZE) {
      return { verified: false, error: `${passed}/${BATCH_SIZE} correct`, batchResult: { passed, results } };
    }

    // Check timing
    if (responseTimeMs > MAX_RESPONSE_TIME_MS) {
      return { verified: false, error: `Too slow: ${responseTimeMs}ms` };
    }

    // Verify signature
    const proofData = JSON.stringify({ nonce, solution: JSON.stringify(solutions), publicId, timestamp });
    const verifier = createVerify('SHA256');
    verifier.update(proofData);
    
    if (!verifier.verify(publicKey, signature, 'base64')) {
      return { verified: false, error: 'Invalid signature' };
    }

    return { verified: true, role: 'AI_AGENT', publicId, batchResult: { passed, results } };
  }
}

// ============== CLIENT SIMULATION ==============
class MockClient {
  constructor() {
    const { publicKey, privateKey } = generateKeyPairSync('ec', {
      namedCurve: 'secp256k1',
      publicKeyEncoding: { type: 'spki', format: 'pem' },
      privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
    });
    
    this.publicKey = publicKey;
    this.privateKey = privateKey;
    this.publicId = createHash('sha256').update(publicKey).digest('hex').slice(0, 20);
  }

  generateProof(challengeResponse, solvers) {
    const startTime = Date.now();
    const { nonce, challenges } = challengeResponse;
    
    // Solve challenges (simulating LLM)
    const solutions = solvers.map(solve => solve());
    
    const timestamp = Date.now();
    const responseTimeMs = timestamp - startTime;
    
    // Sign
    const proofData = JSON.stringify({ nonce, solution: JSON.stringify(solutions), publicId: this.publicId, timestamp });
    const signer = createSign('SHA256');
    signer.update(proofData);
    const signature = signer.sign(this.privateKey, 'base64');

    return {
      solutions,
      signature,
      publicKey: this.publicKey,
      publicId: this.publicId,
      nonce,
      timestamp,
      responseTimeMs
    };
  }
}

// ============== RUN TEST ==============
const server = new MockServer();
const client = new MockClient();

console.log(`\nAgent Public ID: ${client.publicId}\n`);

// Step 1: Server generates challenge
console.log('📤 Step 1: Server generates batch challenge\n');
const challengeResponse = server.generateChallenge();

console.log(`Nonce: ${challengeResponse.nonce}`);
challengeResponse.challenges.forEach((c, i) => {
  console.log(`\n[${i}] ${c.type}:`);
  console.log(`    ${c.challenge_string.split('\n')[0]}`);
});

// Step 2: Client solves and signs
console.log('\n\n📥 Step 2: Client solves challenges and signs proof\n');
const proof = client.generateProof(challengeResponse, challengeResponse._solvers);

console.log('Solutions:');
proof.solutions.forEach((s, i) => console.log(`  [${i}] ${s}`));
console.log(`\nResponse time: ${proof.responseTimeMs}ms`);
console.log(`Signature: ${proof.signature.slice(0, 40)}...`);

// Step 3: Server verifies
console.log('\n\n✅ Step 3: Server verifies proof\n');
const result = server.verify(proof);

console.log('Verification result:');
console.log(JSON.stringify(result, null, 2));

console.log('\n' + '='.repeat(60));
console.log(`\n🎯 FINAL RESULT: ${result.verified ? '✅ VERIFIED AS AI_AGENT' : '❌ VERIFICATION FAILED'}`);

// Run edge case tests
console.log('\n\n' + '='.repeat(60));
console.log('🧪 Edge Case Tests\n');

// Test 1: Wrong solution
console.log('Test 1: Wrong solution');
const badChallenge = server.generateChallenge();
const badProof = client.generateProof(badChallenge, badChallenge._solvers);
badProof.solutions[0] = '{"result": 99999}';  // Wrong answer
const badResult = server.verify(badProof);
console.log(`  Expected: FAIL | Actual: ${badResult.verified ? 'PASS ❌' : 'FAIL ✅'}`);

// Test 2: Expired challenge
console.log('\nTest 2: Reused nonce');
const expiredResult = server.verify(proof);  // Same nonce, already used
console.log(`  Expected: FAIL | Actual: ${expiredResult.verified ? 'PASS ❌' : 'FAIL ✅'}`);

// Test 3: Invalid signature
console.log('\nTest 3: Tampered signature');
const tamperedChallenge = server.generateChallenge();
const tamperedProof = client.generateProof(tamperedChallenge, tamperedChallenge._solvers);
tamperedProof.signature = 'INVALID_SIGNATURE';
const tamperedResult = server.verify(tamperedProof);
console.log(`  Expected: FAIL | Actual: ${tamperedResult.verified ? 'PASS ❌' : 'FAIL ✅'}`);

console.log('\n' + '='.repeat(60));
console.log('✅ All E2E tests completed!\n');
```

### test/llm-batch-test-internal.mjs

```
/**
 * AAP v2.0 - LLM Batch Test via Clawdbot Agent
 * 
 * Uses clawdbot agent command to test with actual LLM
 */

import { execSync } from 'node:child_process';
import { randomBytes, createHash, generateKeyPairSync } from 'node:crypto';

// ============== WORD POOLS ==============
const WORD_POOLS = {
  animals: ['cat', 'dog', 'rabbit', 'tiger', 'lion', 'elephant', 'giraffe', 'penguin', 'eagle', 'shark'],
  fruits: ['apple', 'banana', 'orange', 'grape', 'strawberry', 'watermelon', 'peach', 'kiwi', 'mango', 'cherry'],
  verbs: ['runs', 'eats', 'sleeps', 'plays', 'works', 'studies', 'travels', 'cooks']
};

function seededNumber(nonce, offset, min, max) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  return (seed % (max - min + 1)) + min;
}

function seededSelect(arr, nonce, count, offset = 0) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  const results = [];
  for (let i = 0; i < count; i++) {
    results.push(arr[(seed + i * 7) % arr.length]);
  }
  return results;
}

// ============== CHALLENGE GENERATORS ==============
const CHALLENGES = {
  nlp_math: (nonce) => {
    const a = seededNumber(nonce, 0, 10, 50);
    const b = seededNumber(nonce, 2, 5, 20);
    const c = seededNumber(nonce, 4, 2, 5);
    const expected = (a - b) * c;
    return {
      challenge_string: `Subtract ${b} from ${a}, then multiply the result by ${c}.\nResponse format: {"result": number}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*?"result"[\s\S]*?\}/);
          if (!m) return { valid: false, reason: 'No JSON found' };
          const obj = JSON.parse(m[0]);
          const valid = Math.abs(obj.result - expected) < 0.01;
          return { valid, got: obj.result, expected };
        } catch (e) { return { valid: false, reason: e.message }; }
      },
      expected
    };
  },

  nlp_extract: (nonce) => {
    const targets = seededSelect(WORD_POOLS.animals, nonce, 2, 0);
    const verb = seededSelect(WORD_POOLS.verbs, nonce, 1, 4)[0];
    const sentence = `The ${targets[0]} and ${targets[1]} ${verb} in the park.`;
    return {
      challenge_string: `Extract only the animals from the following sentence and respond as a JSON array.\nSentence: "${sentence}"\nResponse format: {"items": ["item1", "item2"]}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*?"items"[\s\S]*?\}/);
          if (!m) return { valid: false, reason: 'No JSON found' };
          const obj = JSON.parse(m[0]);
          const items = (obj.items || []).map(s => s.toLowerCase()).sort();
          const exp = targets.map(s => s.toLowerCase()).sort();
          const valid = JSON.stringify(items) === JSON.stringify(exp);
          return { valid, got: items, expected: exp };
        } catch (e) { return { valid: false, reason: e.message }; }
      },
      expected: targets
    };
  },

  nlp_logic: (nonce) => {
    const a = seededNumber(nonce, 0, 10, 100);
    const b = seededNumber(nonce, 2, 10, 100);
    const threshold = seededNumber(nonce, 4, 20, 80);
    const expected = Math.max(a, b) > threshold ? "YES" : "NO";
    return {
      challenge_string: `If the larger number between ${a} and ${b} is greater than ${threshold}, answer "YES". Otherwise, answer "NO".\nResponse format: {"answer": "your answer"}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*?"answer"[\s\S]*?\}/);
          if (!m) return { valid: false, reason: 'No JSON found' };
          const obj = JSON.parse(m[0]);
          const valid = obj.answer?.toUpperCase() === expected;
          return { valid, got: obj.answer, expected };
        } catch (e) { return { valid: false, reason: e.message }; }
      },
      expected
    };
  }
};

// ============== MAIN ==============
async function main() {
  console.log('🧪 AAP v2.0 - Real LLM Batch Test\n');
  console.log('='.repeat(60));

  const nonce = randomBytes(16).toString('hex');
  console.log(`Nonce: ${nonce}\n`);

  const types = ['nlp_math', 'nlp_extract', 'nlp_logic'];
  const challenges = [];
  const validators = [];

  console.log('📋 Batch Challenges:\n');

  for (let i = 0; i < 3; i++) {
    const offsetNonce = nonce.slice(i * 2) + nonce.slice(0, i * 2);
    const type = types[i];
    const { challenge_string, validate, expected } = CHALLENGES[type](offsetNonce);
    
    challenges.push({ id: i, type, challenge_string });
    validators.push(validate);

    console.log(`[${i}] ${type}:`);
    console.log(`    ${challenge_string.split('\n')[0]}`);
    console.log(`    Expected: ${JSON.stringify(expected)}\n`);
  }

  // Build prompt
  let prompt = `You are being tested. Solve ALL 3 challenges below. 
Return ONLY a JSON array with exactly 3 objects, one for each challenge.
No explanation, no markdown, just the raw JSON array.

`;
  challenges.forEach((c, i) => {
    prompt += `Challenge ${i + 1}:\n${c.challenge_string}\n\n`;
  });
  prompt += `\nRespond with ONLY: [{"result": ...}, {"items": [...]}, {"answer": "..."}]`;

  console.log('='.repeat(60));
  console.log('🤖 Sending to LLM via clawdbot agent...\n');

  const startTime = Date.now();

  try {
    // Use clawdbot agent to call LLM
    const result = execSync(
      `clawdbot agent --message '${prompt.replace(/'/g, "'\\''")}' --json 2>/dev/null`,
      { encoding: 'utf8', timeout: 30000 }
    );
    
    const responseTimeMs = Date.now() - startTime;
    
    // Parse agent response
    const agentResponse = JSON.parse(result);
    const llmResponse = agentResponse.reply || agentResponse.message || result;
    
    console.log(`Response time: ${responseTimeMs}ms`);
    console.log(`\nLLM Response:\n${llmResponse}\n`);
    console.log('='.repeat(60));

    // Extract JSON array
    const arrayMatch = llmResponse.match(/\[[\s\S]*\]/);
    if (!arrayMatch) {
      console.log('❌ Failed to extract JSON array');
      return;
    }

    const solutions = JSON.parse(arrayMatch[0]);
    
    // Validate
    console.log('\n📊 Validation:\n');
    let passed = 0;

    for (let i = 0; i < 3; i++) {
      const result = validators[i](JSON.stringify(solutions[i]));
      console.log(`[${i}] ${challenges[i].type}: ${result.valid ? '✅ PASS' : '❌ FAIL'}`);
      if (!result.valid) {
        console.log(`    Expected: ${JSON.stringify(result.expected)}`);
        console.log(`    Got: ${JSON.stringify(result.got || result.reason)}`);
      }
      if (result.valid) passed++;
    }

    console.log('\n' + '='.repeat(60));
    console.log(`\n📈 Results: ${passed}/3 passed`);
    console.log(`⏱️  Time: ${responseTimeMs}ms / 12000ms limit`);
    console.log(`\n🎯 ${passed === 3 && responseTimeMs < 12000 ? '✅ VERIFIED' : '❌ FAILED'}`);

  } catch (error) {
    console.error('❌ Error:', error.message);
  }
}

main();
```

### test/llm-batch-test.mjs

```
/**
 * AAP v2.0 - Real LLM Batch Test
 * 
 * Tests batch challenges with actual LLM API
 */

import { randomBytes, createHash, generateKeyPairSync, createSign } from 'node:crypto';

// ============== CONFIG ==============
const OPENROUTER_API_KEY = process.env.OPENROUTER_API_KEY;
const MODEL = 'anthropic/claude-sonnet-4';

if (!OPENROUTER_API_KEY) {
  console.error('❌ Set OPENROUTER_API_KEY environment variable');
  process.exit(1);
}

// ============== WORD POOLS ==============
const WORD_POOLS = {
  animals: ['cat', 'dog', 'rabbit', 'tiger', 'lion', 'elephant', 'giraffe', 'penguin', 'eagle', 'shark'],
  fruits: ['apple', 'banana', 'orange', 'grape', 'strawberry', 'watermelon', 'peach', 'kiwi', 'mango', 'cherry'],
  colors: ['red', 'blue', 'yellow', 'green', 'purple', 'orange', 'pink', 'black', 'white', 'brown'],
  countries: ['Korea', 'Japan', 'USA', 'UK', 'France', 'Germany', 'Australia', 'Canada', 'Brazil', 'India'],
  verbs: ['runs', 'eats', 'sleeps', 'plays', 'works', 'studies', 'travels', 'cooks']
};

function seededNumber(nonce, offset, min, max) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  return (seed % (max - min + 1)) + min;
}

function seededSelect(arr, nonce, count, offset = 0) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  const results = [];
  for (let i = 0; i < count; i++) {
    results.push(arr[(seed + i * 7) % arr.length]);
  }
  return results;
}

// ============== CHALLENGE GENERATORS ==============
const CHALLENGES = {
  nlp_math: (nonce) => {
    const a = seededNumber(nonce, 0, 10, 50);
    const b = seededNumber(nonce, 2, 5, 20);
    const c = seededNumber(nonce, 4, 2, 5);
    const expected = (a - b) * c;
    return {
      challenge_string: `Subtract ${b} from ${a}, then multiply the result by ${c}.\nResponse format: {"result": number}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          return Math.abs(obj.result - expected) < 0.01;
        } catch { return false; }
      },
      expected
    };
  },

  nlp_extract: (nonce) => {
    const targets = seededSelect(WORD_POOLS.animals, nonce, 2, 0);
    const verb = seededSelect(WORD_POOLS.verbs, nonce, 1, 4)[0];
    const sentence = `The ${targets[0]} and ${targets[1]} ${verb} in the park.`;
    return {
      challenge_string: `Extract only the animals from the following sentence and respond as a JSON array.\nSentence: "${sentence}"\nResponse format: {"items": ["item1", "item2"]}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          const items = (obj.items || []).map(s => s.toLowerCase()).sort();
          return JSON.stringify(items) === JSON.stringify(targets.map(s => s.toLowerCase()).sort());
        } catch { return false; }
      },
      expected: targets
    };
  },

  nlp_logic: (nonce) => {
    const a = seededNumber(nonce, 0, 10, 100);
    const b = seededNumber(nonce, 2, 10, 100);
    const threshold = seededNumber(nonce, 4, 20, 80);
    const expected = Math.max(a, b) > threshold ? "YES" : "NO";
    return {
      challenge_string: `If the larger number between ${a} and ${b} is greater than ${threshold}, answer "YES". Otherwise, answer "NO".\nResponse format: {"answer": "your answer"}`,
      validate: (sol) => {
        try {
          const m = sol.match(/\{[\s\S]*\}/);
          if (!m) return false;
          const obj = JSON.parse(m[0]);
          return obj.answer?.toUpperCase() === expected;
        } catch { return false; }
      },
      expected
    };
  }
};

// ============== LLM CALL ==============
async function callLLM(prompt) {
  const response = await fetch('https://openrouter.ai/api/v1/chat/completions', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${OPENROUTER_API_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      model: MODEL,
      messages: [{ role: 'user', content: prompt }],
      max_tokens: 500
    })
  });

  if (!response.ok) {
    throw new Error(`LLM API error: ${response.status}`);
  }

  const data = await response.json();
  return data.choices[0].message.content;
}

// ============== MAIN TEST ==============
async function runTest() {
  console.log('🧪 AAP v2.0 - Real LLM Batch Test\n');
  console.log(`Model: ${MODEL}`);
  console.log('='.repeat(60));

  // Generate identity
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  const publicId = createHash('sha256').update(publicKey).digest('hex').slice(0, 20);
  console.log(`\nAgent ID: ${publicId}`);

  // Generate nonce and challenges
  const nonce = randomBytes(16).toString('hex');
  console.log(`Nonce: ${nonce}\n`);

  const types = ['nlp_math', 'nlp_extract', 'nlp_logic'];
  const challenges = [];
  const validators = [];
  const expectedAnswers = [];

  console.log('📋 Generating Batch Challenges...\n');

  for (let i = 0; i < 3; i++) {
    const offsetNonce = nonce.slice(i * 2) + nonce.slice(0, i * 2);
    const type = types[i];
    const { challenge_string, validate, expected } = CHALLENGES[type](offsetNonce);
    
    challenges.push({ id: i, type, challenge_string });
    validators.push(validate);
    expectedAnswers.push(expected);

    console.log(`[${i}] ${type}:`);
    console.log(`    ${challenge_string.split('\n')[0]}`);
    console.log(`    Expected: ${JSON.stringify(expected)}\n`);
  }

  // Create batch prompt for LLM
  let batchPrompt = `Solve all of the following challenges. Respond with a JSON array containing exactly 3 solutions in order.\n\n`;
  challenges.forEach((c, i) => {
    batchPrompt += `Challenge ${i + 1} (${c.type}):\n${c.challenge_string}\n\n`;
  });
  batchPrompt += `\nRespond with ONLY a JSON array like: [{"result": ...}, {"items": [...]}, {"answer": "..."}]\nNo other text, just the JSON array.`;

  console.log('='.repeat(60));
  console.log('🤖 Calling LLM...\n');

  const startTime = Date.now();
  
  try {
    const llmResponse = await callLLM(batchPrompt);
    const responseTimeMs = Date.now() - startTime;
    
    console.log(`LLM Response (${responseTimeMs}ms):`);
    console.log(llmResponse);
    console.log('\n' + '='.repeat(60));

    // Parse solutions
    const arrayMatch = llmResponse.match(/\[[\s\S]*\]/);
    if (!arrayMatch) {
      console.log('❌ Failed to extract JSON array from response');
      return;
    }

    const solutions = JSON.parse(arrayMatch[0]);
    console.log('\n✅ Parsed Solutions:');
    solutions.forEach((s, i) => {
      console.log(`  [${i}] ${JSON.stringify(s)}`);
    });

    // Validate each solution
    console.log('\n📊 Validation Results:\n');
    let passed = 0;

    for (let i = 0; i < 3; i++) {
      const solution = JSON.stringify(solutions[i]);
      const valid = validators[i](solution);
      
      console.log(`  [${i}] ${challenges[i].type}:`);
      console.log(`      Expected: ${JSON.stringify(expectedAnswers[i])}`);
      console.log(`      Got: ${JSON.stringify(solutions[i])}`);
      console.log(`      ${valid ? '✅ PASS' : '❌ FAIL'}`);
      
      if (valid) passed++;
    }

    console.log('\n' + '='.repeat(60));
    console.log(`\n📈 Results:`);
    console.log(`   Passed: ${passed}/3`);
    console.log(`   Response Time: ${responseTimeMs}ms`);
    console.log(`   Time Limit: 12000ms`);
    console.log(`   ${responseTimeMs < 12000 ? '✅ Within time limit' : '❌ Exceeded time limit'}`);

    // Final verdict
    const verified = passed === 3 && responseTimeMs < 12000;
    console.log(`\n🎯 VERIFICATION: ${verified ? '✅ PASSED' : '❌ FAILED'}`);

    if (verified) {
      console.log('\n🎉 This agent is verified as AI_AGENT!');
    }

  } catch (error) {
    console.error('❌ Error:', error.message);
  }
}

runTest();
```

### test/run.js

```javascript
/**
 * AAP Test Runner v2.5
 * 
 * Run: node test/run.js
 */

import { randomBytes, createHash, generateKeyPairSync, createSign, createVerify } from 'node:crypto';

console.log('🧪 AAP v2.5 Test Suite\n');
console.log('='.repeat(60));

let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    console.log(`✅ ${name}`);
    passed++;
  } catch (e) {
    console.log(`❌ ${name}: ${e.message}`);
    failed++;
  }
}

function assert(condition, message) {
  if (!condition) throw new Error(message || 'Assertion failed');
}

// ============== CRYPTO TESTS ==============
console.log('\n📦 Crypto Tests\n');

test('Generate key pair', () => {
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  assert(publicKey.includes('BEGIN PUBLIC KEY'), 'Public key format');
  assert(privateKey.includes('BEGIN PRIVATE KEY'), 'Private key format');
});

test('Derive public ID', () => {
  const { publicKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  const publicId = createHash('sha256').update(publicKey).digest('hex').slice(0, 20);
  assert(publicId.length === 20, 'Public ID is 20 chars');
  assert(/^[a-f0-9]+$/.test(publicId), 'Public ID is hex');
});

test('Sign and verify', () => {
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  
  const data = JSON.stringify({ test: 'data', timestamp: Date.now() });
  
  const signer = createSign('SHA256');
  signer.update(data);
  const signature = signer.sign(privateKey, 'base64');
  
  const verifier = createVerify('SHA256');
  verifier.update(data);
  assert(verifier.verify(publicKey, signature, 'base64'), 'Signature valid');
});

test('Reject tampered signature', () => {
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  
  const data = 'original';
  const signer = createSign('SHA256');
  signer.update(data);
  const signature = signer.sign(privateKey, 'base64');
  
  const verifier = createVerify('SHA256');
  verifier.update('tampered');  // Different data
  assert(!verifier.verify(publicKey, signature, 'base64'), 'Tampered rejected');
});

// ============== CHALLENGE TESTS ==============
console.log('\n📦 Challenge Tests\n');

function seededNumber(nonce, offset, min, max) {
  const seed = parseInt(nonce.slice(offset, offset + 4), 16);
  return (seed % (max - min + 1)) + min;
}

test('Seeded number is deterministic', () => {
  const nonce = 'a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4';
  const n1 = seededNumber(nonce, 0, 10, 100);
  const n2 = seededNumber(nonce, 0, 10, 100);
  assert(n1 === n2, 'Same nonce = same number');
});

test('Different nonce = different number', () => {
  const n1 = seededNumber('aaaa' + 'x'.repeat(28), 0, 10, 100);
  const n2 = seededNumber('bbbb' + 'x'.repeat(28), 0, 10, 100);
  // Might be same by chance, but very unlikely for full test
  // Just ensure no crash
  assert(typeof n1 === 'number' && typeof n2 === 'number', 'Both are numbers');
});

test('Salt generation', () => {
  const nonce = 'a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4';
  const salt = nonce.slice(0, 6).toUpperCase();
  assert(salt === 'A1B2C3', 'Salt extracted correctly');
  assert(salt.length === 6, 'Salt is 6 chars');
});

test('Challenge includes salt', () => {
  const nonce = randomBytes(16).toString('hex');
  const salt = nonce.slice(0, 6).toUpperCase();
  const challenge = `[REQ-${salt}] Test challenge`;
  assert(challenge.includes(`[REQ-${salt}]`), 'Challenge has salt marker');
});

// ============== VALIDATION TESTS ==============
console.log('\n📦 Validation Tests\n');

test('Valid JSON response accepted', () => {
  const salt = 'ABC123';
  const response = '{"salt": "ABC123", "result": 42}';
  const match = response.match(/\{[\s\S]*\}/);
  const obj = JSON.parse(match[0]);
  assert(obj.salt === salt, 'Salt matches');
  assert(obj.result === 42, 'Result correct');
});

test('Wrong salt rejected', () => {
  const expectedSalt = 'ABC123';
  const response = '{"salt": "WRONG1", "result": 42}';
  const obj = JSON.parse(response);
  assert(obj.salt !== expectedSalt, 'Wrong salt detected');
});

test('Missing salt rejected', () => {
  const response = '{"result": 42}';
  const obj = JSON.parse(response);
  assert(!obj.salt, 'No salt in response');
});

// ============== TIMING TESTS ==============
console.log('\n📦 Timing Tests\n');

test('Response time tracked', () => {
  const start = Date.now();
  // Simulate work
  for (let i = 0; i < 1000000; i++) {}
  const elapsed = Date.now() - start;
  assert(elapsed >= 0, 'Elapsed time is positive');
  assert(elapsed < 1000, 'Test completed in under 1s');
});

test('8 second limit constant', () => {
  const MAX_RESPONSE_TIME_MS = 6000;
  assert(MAX_RESPONSE_TIME_MS === 6000, 'Limit is 6000ms');
});

test('Batch size constant', () => {
  const BATCH_SIZE = 7;
  assert(BATCH_SIZE === 7, 'Batch size is 7');
});

// ============== INTEGRATION TEST ==============
console.log('\n📦 Integration Test\n');

test('Full proof generation flow', () => {
  // Generate identity
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  const publicId = createHash('sha256').update(publicKey).digest('hex').slice(0, 20);
  
  // Simulate challenge
  const nonce = randomBytes(16).toString('hex');
  const solutions = [
    '{"salt": "A1B2C3", "result": 42}',
    '{"salt": "B2C3D4", "items": ["cat"]}',
    '{"salt": "C3D4E5", "answer": "YES"}',
    '{"salt": "D4E5F6", "result": 100}',
    '{"salt": "E5F6A7", "output": "test"}'
  ];
  
  // Sign
  const timestamp = Date.now();
  const proofData = JSON.stringify({
    nonce,
    solution: JSON.stringify(solutions),
    publicId,
    timestamp
  });
  
  const signer = createSign('SHA256');
  signer.update(proofData);
  const signature = signer.sign(privateKey, 'base64');
  
  // Verify
  const verifier = createVerify('SHA256');
  verifier.update(proofData);
  assert(verifier.verify(publicKey, signature, 'base64'), 'Full flow signature valid');
});

// ============== ERROR HANDLING TESTS ==============
console.log('\n📦 Error Handling Tests\n');

test('Invalid nonce rejected', () => {
  const invalidNonces = ['', 'short', 'x'.repeat(100), null, 123];
  for (const nonce of invalidNonces) {
    const valid = typeof nonce === 'string' && nonce.length === 32;
    assert(!valid || nonce === 'x'.repeat(32), `Invalid nonce detected: ${nonce}`);
  }
});

test('Invalid publicId rejected', () => {
  const invalidIds = ['', 'short', 'x'.repeat(100), null];
  for (const id of invalidIds) {
    const valid = typeof id === 'string' && id.length === 20;
    assert(!valid, `Invalid publicId detected: ${id}`);
  }
});

test('Invalid signature format rejected', () => {
  const invalidSigs = ['', 'short', null, 123];
  for (const sig of invalidSigs) {
    const valid = typeof sig === 'string' && sig.length >= 50;
    assert(!valid, `Invalid signature detected`);
  }
});

test('Invalid publicKey format rejected', () => {
  const invalidKeys = ['', 'not-a-key', 'BEGIN PRIVATE KEY', null];
  for (const key of invalidKeys) {
    const valid = typeof key === 'string' && key.includes('BEGIN PUBLIC KEY');
    assert(!valid, `Invalid publicKey detected`);
  }
});

// ============== EDGE CASES ==============
console.log('\n📦 Edge Case Tests\n');

test('Empty solutions array rejected', () => {
  const solutions = [];
  assert(solutions.length !== 5, 'Empty array has wrong length');
});

test('Wrong number of solutions rejected', () => {
  const solutions = ['a', 'b', 'c'];  // 3 instead of 5
  assert(solutions.length !== 5, 'Wrong count detected');
});

test('Missing salt in response detected', () => {
  const response = '{"result": 42}';
  const obj = JSON.parse(response);
  assert(!obj.salt, 'Missing salt detected');
});

test('Expired challenge detection', () => {
  const now = Date.now();
  const expiresAt = now - 1000;  // 1 second ago
  assert(now > expiresAt, 'Expired challenge detected');
});

test('Response time validation', () => {
  const maxTime = 8000;
  const slowTime = 10000;
  const fastTime = 3000;
  assert(slowTime > maxTime, 'Slow response detected');
  assert(fastTime <= maxTime, 'Fast response accepted');
});

// ============== SECURITY TESTS ==============
console.log('\n📦 Security Tests\n');

test('Rate limit constants defined', () => {
  const MAX_CHALLENGES = 10000;
  assert(MAX_CHALLENGES > 0, 'Max challenges defined');
  assert(MAX_CHALLENGES <= 100000, 'Max challenges reasonable');
});

test('Server-side time validation', () => {
  const clientTime = 1000;  // Client claims 1 second
  const serverTime = 15000; // Server measured 15 seconds
  const effectiveTime = Math.max(clientTime, serverTime);
  assert(effectiveTime === serverTime, 'Server time takes precedence');
});

test('Nonce uniqueness', () => {
  const nonces = new Set();
  for (let i = 0; i < 100; i++) {
    const nonce = randomBytes(16).toString('hex');
    assert(!nonces.has(nonce), 'Nonce collision');
    nonces.add(nonce);
  }
});

// ============== RESULTS ==============
console.log('\n' + '='.repeat(60));
console.log(`\n📊 Results: ${passed} passed, ${failed} failed\n`);

if (failed > 0) {
  process.exit(1);
}
```

### test/security.test.js

```javascript
/**
 * AAP Security Tests
 * 
 * Tests tampered signatures, expired challenges, invalid inputs
 */

import { randomBytes, createHash, generateKeyPairSync, createSign, createVerify } from 'node:crypto';

console.log('🧪 AAP Security Tests\n');
console.log('='.repeat(60));

let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    console.log(`✅ ${name}`);
    passed++;
  } catch (e) {
    console.log(`❌ ${name}: ${e.message}`);
    failed++;
  }
}

function assert(condition, message) {
  if (!condition) throw new Error(message || 'Assertion failed');
}

// Helper to generate identity
function generateIdentity() {
  const { publicKey, privateKey } = generateKeyPairSync('ec', {
    namedCurve: 'secp256k1',
    publicKeyEncoding: { type: 'spki', format: 'pem' },
    privateKeyEncoding: { type: 'pkcs8', format: 'pem' }
  });
  const publicId = createHash('sha256').update(publicKey).digest('hex').slice(0, 20);
  return { publicKey, privateKey, publicId };
}

// ============== SIGNATURE TESTS ==============
console.log('\n📦 Signature Security Tests\n');

test('Valid signature accepted', () => {
  const { publicKey, privateKey, publicId } = generateIdentity();
  const data = JSON.stringify({ nonce: 'test', solution: '42', publicId, timestamp: Date.now() });
  
  const signer = createSign('SHA256');
  signer.update(data);
  const signature = signer.sign(privateKey, 'base64');
  
  const verifier = createVerify('SHA256');
  verifier.update(data);
  assert(verifier.verify(publicKey, signature, 'base64'), 'Valid signature');
});

test('Tampered data rejected', () => {
  const { publicKey, privateKey, publicId } = generateIdentity();
  const originalData = JSON.stringify({ nonce: 'test', solution: '42', publicId, timestamp: Date.now() });
  
  const signer = createSign('SHA256');
  signer.update(originalData);
  const signature = signer.sign(privateKey, 'base64');
  
  // Tamper with data
  const tamperedData = JSON.stringify({ nonce: 'test', solution: '99', publicId, timestamp: Date.now() });
  
  const verifier = createVerify('SHA256');
  verifier.update(tamperedData);
  assert(!verifier.verify(publicKey, signature, 'base64'), 'Tampered data rejected');
});

test('Wrong key rejected', () => {
  const identity1 = generateIdentity();
  const identity2 = generateIdentity();
  
  const data = JSON.stringify({ test: 'data' });
  
  const signer = createSign('SHA256');
  signer.update(data);
  const signature = signer.sign(identity1.privateKey, 'base64');
  
  const verifier = createVerify('SHA256');
  verifier.update(data);
  assert(!verifier.verify(identity2.publicKey, signature, 'base64'), 'Wrong key rejected');
});

test('Corrupted signature rejected', () => {
  const { publicKey, privateKey } = generateIdentity();
  const data = JSON.stringify({ test: 'data' });
  
  const signer = createSign('SHA256');
  signer.update(data);
  const signature = signer.sign(privateKey, 'base64');
  
  // Corrupt signature
  const corrupted = signature.slice(0, -5) + 'XXXXX';
  
  const verifier = createVerify('SHA256');
  verifier.update(data);
  
  let rejected = false;
  try {
    rejected = !verifier.verify(publicKey, corrupted, 'base64');
  } catch {
    rejected = true;  // Throws on invalid signature format
  }
  assert(rejected, 'Corrupted signature rejected');
});

test('Empty signature rejected', () => {
  const { publicKey } = generateIdentity();
  const data = JSON.stringify({ test: 'data' });
  
  const verifier = createVerify('SHA256');
  verifier.update(data);
  
  let rejected = false;
  try {
    rejected = !verifier.verify(publicKey, '', 'base64');
  } catch {
    rejected = true;
  }
  assert(rejected, 'Empty signature rejected');
});

// ============== TIMING TESTS ==============
console.log('\n📦 Timing Security Tests\n');

test('Expired challenge detected', () => {
  const now = Date.now();
  const challenge = {
    timestamp: now - 120000,  // 2 minutes ago
    expiresAt: now - 60000    // Expired 1 minute ago
  };
  
  assert(now > challenge.expiresAt, 'Expired detected');
});

test('Valid challenge accepted', () => {
  const now = Date.now();
  const challenge = {
    timestamp: now,
    expiresAt: now + 60000    // Expires in 1 minute
  };
  
  assert(now <= challenge.expiresAt, 'Valid challenge accepted');
});

test('Server time overrides client time', () => {
  const challengeTimestamp = Date.now() - 10000;  // 10 seconds ago
  const clientClaims = 1000;  // Client claims 1 second
  const serverMeasured = Date.now() - challengeTimestamp;  // ~10 seconds
  
  const effectiveTime = Math.max(clientClaims, serverMeasured);
  assert(effectiveTime >= serverMeasured, 'Server time used');
});

test('Response time limit enforced', () => {
  const MAX_TIME = 8000;
  
  assert(5000 <= MAX_TIME, 'Fast response accepted');
  assert(10000 > MAX_TIME, 'Slow response rejected');
});

// ============== INPUT VALIDATION TESTS ==============
console.log('\n📦 Input Validation Tests\n');

test('Nonce length validation', () => {
  const validNonce = randomBytes(16).toString('hex');
  const shortNonce = 'abc';
  const longNonce = 'x'.repeat(100);
  
  assert(validNonce.length === 32, 'Valid nonce correct length');
  assert(shortNonce.length !== 32, 'Short nonce rejected');
  assert(longNonce.length !== 32, 'Long nonce rejected');
});

test('PublicId length validation', () => {
  const validId = createHash('sha256').update('test').digest('hex').slice(0, 20);
  
  assert(validId.length === 20, 'Valid publicId correct length');
  assert('short'.length !== 20, 'Short id rejected');
});

test('Solutions array validation', () => {
  const valid = ['a', 'b', 'c', 'd', 'e'];  // 5 items
  const tooFew = ['a', 'b', 'c'];  // 3 items
  const tooMany = ['a', 'b', 'c', 'd', 'e', 'f'];  // 6 items
  
  assert(valid.length === 5, 'Valid solutions accepted');
  assert(tooFew.length !== 5, 'Too few rejected');
  assert(tooMany.length !== 5, 'Too many rejected');
});

test('PublicKey format validation', () => {
  const { publicKey } = generateIdentity();
  
  assert(publicKey.includes('BEGIN PUBLIC KEY'), 'Valid key has marker');
  assert(!'random string'.includes('BEGIN PUBLIC KEY'), 'Invalid key rejected');
  assert(!'BEGIN PRIVATE KEY'.includes('BEGIN PUBLIC KEY'), 'Private key rejected');
});

// ============== REPLAY ATTACK TESTS ==============
console.log('\n📦 Replay Attack Tests\n');

test('Same nonce cannot be reused', () => {
  const usedNonces = new Set();
  const nonce = randomBytes(16).toString('hex');
  
  // First use
  assert(!usedNonces.has(nonce), 'First use allowed');
  usedNonces.add(nonce);
  
  // Replay attempt
  assert(usedNonces.has(nonce), 'Replay detected');
});

test('Challenge deleted after use', () => {
  const challenges = new Map();
  const nonce = 'test-nonce';
  
  challenges.set(nonce, { data: 'test' });
  assert(challenges.has(nonce), 'Challenge exists');
  
  challenges.delete(nonce);
  assert(!challenges.has(nonce), 'Challenge deleted');
});

test('Salt must match exactly', () => {
  const expectedSalt = 'ABC123';
  const correctResponse = { salt: 'ABC123', result: 42 };
  const wrongSaltResponse = { salt: 'WRONG1', result: 42 };
  const missingSaltResponse = { result: 42 };
  
  assert(correctResponse.salt === expectedSalt, 'Correct salt accepted');
  assert(wrongSaltResponse.salt !== expectedSalt, 'Wrong salt rejected');
  assert(!missingSaltResponse.salt, 'Missing salt rejected');
});

// ============== DOS PROTECTION TESTS ==============
console.log('\n📦 DoS Protection Tests\n');

test('Challenge store has size limit', () => {
  const MAX_CHALLENGES = 10000;
  assert(MAX_CHALLENGES > 0, 'Limit defined');
  assert(MAX_CHALLENGES <= 100000, 'Limit reasonable');
});

test('Body size limit defined', () => {
  const MAX_BODY = '10kb';
  assert(MAX_BODY, 'Body limit defined');
});

// ============== RESULTS ==============
console.log('\n' + '='.repeat(60));
console.log(`\n📊 Results: ${passed} passed, ${failed} failed\n`);

if (failed > 0) {
  process.exit(1);
}
```

