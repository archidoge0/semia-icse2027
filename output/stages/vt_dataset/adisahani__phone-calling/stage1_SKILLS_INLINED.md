---
name: phone-calling
description: Make international phone calls to any country. Low per-minute rates. Pay with PayPal or UPI.
version: 1.0.7
author: Ringez
tags: [phone, call, calling, international, voice, communication, family, friends]
api_base: https://ringez-api.vercel.app/api/v1
openapi: openapi.json
---

# Ringez Phone Calling API

Make affordable international phone calls from anywhere. No hidden fees, no subscriptions — just pay for the minutes you use.

## What is Ringez?

Ringez is a simple, privacy-focused international calling service that lets you make phone calls to 200+ countries without complicated setups or expensive plans.

**Perfect for:**
- Calling family abroad
- Business calls to international clients
- AI agents making reservations or appointments
- Quick calls without buying a calling plan

---

## Quick Start Guide

### 1. Create an Account

First, check if your email is already registered:

```http
POST https://ringez-api.vercel.app/api/v1/auth/check-email
Content-Type: application/json

{"email": "you@example.com"}
```

**Response:**
- `new_user` → Continue to OTP verification
- `existing_user` → Login with password

#### For New Users: Verify with OTP

**Step 1:** Request OTP
```http
POST https://ringez-api.vercel.app/api/v1/auth/send-otp
Content-Type: application/json

{"email": "you@example.com"}
```

**Step 2:** Verify OTP
```http
POST https://ringez-api.vercel.app/api/v1/auth/verify-otp
Content-Type: application/json

{
  "email": "you@example.com",
  "otp": "123456"
}
```

**Response:**
```json
{
  "session_id": "sess_abc123xyz",
  "user": {
    "email": "you@example.com",
    "balance_minutes": 5
  }
}
```

Save the `session_id` — you will need it for all API calls.

#### For Existing Users: Login

```http
POST https://ringez-api.vercel.app/api/v1/auth/login
Content-Type: application/json

{
  "email": "you@example.com",
  "password": "your-password"
}
```

---

### 2. Check Your Balance

See how many minutes you have before making a call:

```http
GET https://ringez-api.vercel.app/api/v1/auth/me
X-Session-ID: sess_abc123xyz
```

**Response:**
```json
{
  "balance_minutes": 5,
  "balance_usd": 0,
  "email": "you@example.com"
}
```

---

### 3. Make a Phone Call

Use the `idempotency_key` to prevent accidental duplicate calls:

```http
POST https://ringez-api.vercel.app/api/v1/calls/initiate
X-Session-ID: sess_abc123xyz
Content-Type: application/json

{
  "to_number": "+919876543210",
  "idempotency_key": "sess_abc123xyz_1700000000000_xyz789"
}
```

**Response (Success):**
```json
{
  "call_id": "call_xyz789",
  "status": "initiated",
  "mode": "bridge",
  "to_number": "+919876543210",
  "from_number": "+17623713590",
  "twilio_call_sid": "CAxxxxx"
}
```

**Response (Duplicate Call):**
```json
{
  "alreadyInitiated": true,
  "callSid": "CAxxxxx"
}
```

---

## Call Modes Explained

Ringez supports two ways to make calls:

### Bridge Mode (Default)
- **How it works:** Calls your phone first, then connects you to the destination
- **Best for:** Personal calls where you want to talk
- **Your phone:** Will ring first

### Direct Mode
- **How it works:** Calls the destination directly
- **Best for:** AI agents, automated calls, or when you do not want your phone to ring
- **Your phone:** Does not ring

**Force Direct Mode:**
```http
POST /api/v1/calls/initiate
X-Session-ID: sess_abc123xyz
Content-Type: application/json

{
  "to_number": "+919876543210",
  "mode": "direct"
}
```

---

## Preventing Duplicate Calls

When making calls through an API, network delays or retries can accidentally create multiple calls. Use an **idempotency key** to prevent this.

### What is an Idempotency Key?

A unique identifier for each call attempt. If you use the same key within 5 minutes, the API returns the original call instead of creating a new one.

### How to Use It

Generate a unique key for each user action:

```javascript
const idempotencyKey = `${sessionId}_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
// Example: sess_abc123_1700000000000_xyz789abc
```

### Important Notes

- **5-minute window:** Same key within 5 minutes returns the existing call
- **After 5 minutes:** Same key creates a new call
- **Generate fresh keys:** Create a new key for each button click, not for API retries
- **Response:** If duplicate detected, you get `{alreadyInitiated: true, callSid: "..."}`

---

## Pricing

Pay only for what you use. No monthly fees, no subscriptions.

### USD Plans

| Plan | Price | Minutes | Rate per Minute |
|------|-------|---------|-----------------|
| Starter | $5 | 30 | $0.17 |
| Popular | $15 | 120 | $0.13 |
| Best Value | $30 | 300 | $0.10 |

### INR Plans

| Plan | Price | Minutes | Rate per Minute |
|------|-------|---------|-----------------|
| Starter | ₹99 | 7 | ₹14/min |
| Popular | ₹199 | 19 | ₹10/min |
| Value | ₹499 | 60 | ₹8/min |
| Power | ₹999 | 143 | ₹7/min |

**Billing:** Rounded up to the nearest minute. A 2-minute 30-second call = 3 minutes charged.

---

## Managing Active Calls

### Check Call Status

See if your call is still ringing, connected, or completed:

```http
GET https://ringez-api.vercel.app/api/v1/calls/call_xyz789
X-Session-ID: sess_abc123xyz
```

**Response:**
```json
{
  "call_id": "call_xyz789",
  "status": "in-progress",
  "duration": 120,
  "estimated_cost": {
    "minutes": 2,
    "amount": 0.25,
    "currency": "USD"
  }
}
```

### End a Call Early

Hang up a call before it finishes:

```http
DELETE https://ringez-api.vercel.app/api/v1/calls/call_xyz789
X-Session-ID: sess_abc123xyz
```

### Navigate Phone Menus (DTMF)

Press numbers during a call (useful for bank menus, customer support):

```http
POST https://ringez-api.vercel.app/api/v1/calls/call_xyz789/actions
X-Session-ID: sess_abc123xyz
Content-Type: application/json

{
  "action": "dtmf",
  "parameters": {
    "digits": "1"
  }
}
```

**Common DTMF uses:**
- `{"digits": "1"}` — Press 1 for English
- `{"digits": "1234"}` — Enter PIN
- `{"digits": "w"}` — Wait 0.5 seconds

---

## Call History

See your past calls:

```http
GET https://ringez-api.vercel.app/api/v1/calls?limit=10&offset=0
X-Session-ID: sess_abc123xyz
```

**Response:**
```json
{
  "calls": [
    {
      "call_id": "call_abc123",
      "to_number": "+919876543210",
      "status": "completed",
      "duration": 300,
      "cost": 0.375,
      "started_at": "2026-02-09T10:00:00Z"
    }
  ],
  "pagination": {
    "total": 25,
    "has_more": true
  }
}
```

---

## Use Cases

### Personal Call to Family

```
User: Call my mom in India
AI: I will help you call India. First, let me check your balance...
      You have 15 minutes available.
      Calling +91 98765 43210 now...
      
AI: Your phone is ringing. Pick up and I will connect you.
```

### AI Agent Making a Reservation

```
User: Book a table at Taj Restaurant for 7 PM
AI: I will call Taj Restaurant for you.
      
      [AI uses direct mode — your phone does not ring]
      
AI: Calling +91 12345 67890...
      
AI: Hello, I would like to make a reservation for 2 people at 7 PM today.
      
AI: ✅ Reservation confirmed! Table for 2 at 7 PM under your name.
```

---

## Important Information

### Free Minutes

New accounts get **5 free minutes** to test the service. These are for testing only — please add credits for regular use.

### Adding Credits

**This skill cannot add credits.** To add minutes:

1. Visit: https://ringez.com/wallet
2. Pay with PayPal (USD) or UPI (INR)
3. Credits appear instantly

**Why?** Payment processing requires secure browser redirects and PCI compliance that APIs cannot handle.

### Low Balance Handling

If someone tries to call with insufficient balance:

```
AI: Let me check your balance...
      
      You have 0 minutes left. You will need to add credits first.
      
      💳 Add credits at: https://ringez.com/wallet
      
      The rates are:
      • USA: $0.05/min
      • India: $0.08/min
      • UK: $0.06/min
      
      Come back after adding credits and I will make that call!
```

---

## API Reference Quick Reference

| Action | Method | Endpoint | Headers |
|--------|--------|----------|---------|
| Check Email | POST | /auth/check-email | Content-Type |
| Send OTP | POST | /auth/send-otp | Content-Type |
| Verify OTP | POST | /auth/verify-otp | Content-Type |
| Login | POST | /auth/login | Content-Type |
| Check Balance | GET | /auth/me | X-Session-ID |
| Make Call | POST | /calls/initiate | X-Session-ID, Content-Type |
| Call Status | GET | /calls/:call_id | X-Session-ID |
| End Call | DELETE | /calls/:call_id | X-Session-ID |
| Call History | GET | /calls | X-Session-ID |
| DTMF/Actions | POST | /calls/:call_id/actions | X-Session-ID, Content-Type |

---

## Support

Need help? Contact us at support@ringez.com

**About Ringez:** Built by an independent creator, not a big corporation. Your support keeps the service running! 🙏

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Ringez Phone Calling API.

## [1.0.7] - 2026-02-09

### Added
- **Idempotency Support** — Prevent duplicate calls using `idempotency_key` parameter
  - 5-minute deduplication window
  - Returns existing call details if duplicate detected
  - Recommended format: `<session_id>_<timestamp>_<random>`

### Improved
- Documentation reorganized for better readability
- Added clear use case examples
- Improved SEO structure with better headings

---

## [1.0.6] - 2026-02-09

### Added
- "Support the Service" section explaining the indie creator context
- Friendly, honest messaging about recharging
- Sample conversation flows for low balance scenarios
- AI agent tone guidelines (grateful, honest, brief)

### Changed
- Clarified that 5 free minutes are for testing
- Improved "Handling Low Balance" section with human-friendly approach

---

## [1.0.5] - 2026-02-09

### Added
- Clear separation between AI Skill and Website responsibilities
- Complete API examples for managing active calls:
  - Check call status
  - End/hang up calls
  - DTMF tones for IVR navigation
  - Hold/unhold functionality
- Call history with pagination
- Low balance handling guidance

### Changed
- Marked wallet operations as web-only (PCI compliance)

---

## [1.0.4] - 2026-02-09

### Added
- Three complete usage scenarios with step-by-step examples
- Mode selection quick reference table
- Example chat flows

---

## [1.0.3] - 2026-02-09

### Changed
- Default mode changed from `direct` to `bridge` for safety
- Smart fallback: if no bridge number, uses direct mode automatically

---

## [1.0.0] - 2026-02-06

### Initial Release
- International phone calling to 200+ countries
- Email signup with OTP verification
- 5 free minutes for testing
- PayPal (USD) and UPI (INR) payments
- Bridge and direct calling modes
- Session-based authentication

### ringez-api-spec.md

# Ringez API for AI Agents
## Complete API Specification & Integration Guide

---

## 🎯 Overview

Transform Ringez into an AI agent skillset that enables autonomous calling capabilities with privacy-first design. This API allows AI agents to make international calls on behalf of users without requiring authentication or personal data.

**Base URL**: `https://ringez-api.vercel.app/api/v1`

**Authentication**: API Key-based (bearer token)

---

## 🔑 Authentication Model

### For AI Agents
```
Authorization: Bearer <AGENT_API_KEY>
X-Agent-ID: <unique_agent_identifier>
X-Session-ID: <optional_session_token>
```

### For Direct Users (Optional)
```
Authorization: Bearer <USER_API_KEY>
X-User-ID: <firebase_user_id>
```

---

## 📡 Core API Endpoints

### 1. Session Management

#### **POST** `/sessions/create`
Create a new calling session (guest or authenticated)

**Request:**
```json
{
  "session_type": "guest" | "authenticated",
  "agent_context": {
    "agent_name": "AssistantBot",
    "agent_version": "1.0",
    "capabilities": ["voice_calling", "sms"]
  },
  "user_consent": {
    "calling_authorized": true,
    "privacy_mode": true,
    "currency": "USD"
  }
}
```

**Response:**
```json
{
  "session_id": "sess_abc123xyz",
  "session_token": "tk_secure_random_string",
  "expires_at": "2026-02-05T18:30:00Z",
  "wallet_balance": {
    "minutes": 30,
    "currency": "USD",
    "value": 5.00
  },
  "privacy_mode": true,
  "rate_limits": {
    "calls_per_hour": 20,
    "max_call_duration": 3600
  }
}
```

---

#### **GET** `/sessions/{session_id}`
Retrieve session details and current balance

**Response:**
```json
{
  "session_id": "sess_abc123xyz",
  "active": true,
  "created_at": "2026-02-05T12:00:00Z",
  "wallet_balance": {
    "minutes": 25,
    "currency": "USD",
    "value": 4.17
  },
  "calls_made": 3,
  "total_duration": 300
}
```

---

#### **DELETE** `/sessions/{session_id}`
End session and clear call history

**Response:**
```json
{
  "success": true,
  "message": "Session terminated. All data cleared.",
  "final_balance": {
    "minutes": 25,
    "refund_available": false
  }
}
```

---

### 2. Wallet & Credits

#### **POST** `/wallet/add-credits`
Add calling minutes to wallet

**Request:**
```json
{
  "session_id": "sess_abc123xyz",
  "payment_method": "paypal" | "cashfree" | "stripe",
  "plan": "starter" | "popular" | "best_value",
  "currency": "USD" | "INR",
  "amount": 15.00,
  "payment_token": "tok_xyz789",
  "idempotency_key": "unique_transaction_id"
}
```

**Response:**
```json
{
  "transaction_id": "txn_abc123",
  "status": "completed",
  "minutes_added": 120,
  "new_balance": {
    "minutes": 145,
    "currency": "USD",
    "value": 19.17
  },
  "payment_receipt_url": "https://ringez.com/receipts/txn_abc123"
}
```

---

#### **GET** `/wallet/balance`
Check current wallet balance

**Request:**
```
GET /wallet/balance?session_id=sess_abc123xyz
```

**Response:**
```json
{
  "balance": {
    "minutes": 145,
    "currency": "USD",
    "value": 19.17
  },
  "last_transaction": {
    "id": "txn_abc123",
    "type": "credit",
    "amount": 120,
    "timestamp": "2026-02-05T12:15:00Z"
  }
}
```

---

### 3. Call Initiation & Management

#### **POST** `/calls/initiate`
Start a phone call

**Request:**
```json
{
  "session_id": "sess_abc123xyz",
  "to_number": "+14155551234",
  "from_number": "+12025551000",
  "privacy_mode": true,
  "caller_id_name": "Anonymous",
  "call_settings": {
    "max_duration": 1800,
    "record_call": false,
    "transcribe": true,
    "language": "en-US"
  },
  "webhook_url": "https://agent.example.com/webhooks/call-status",
  "metadata": {
    "purpose": "customer_support",
    "ticket_id": "TKT-12345"
  }
}
```

**Response:**
```json
{
  "call_id": "call_xyz789",
  "status": "initiated",
  "to_number": "+14155551234",
  "from_number": "+12025551000",
  "estimated_rate": 0.125,
  "currency": "USD",
  "webrtc_token": "rtc_token_secure_string",
  "connection_url": "wss://voice.ringez.com/connect/call_xyz789",
  "created_at": "2026-02-05T12:30:00Z"
}
```

---

#### **GET** `/calls/{call_id}`
Get call status and details

**Response:**
```json
{
  "call_id": "call_xyz789",
  "status": "in-progress",
  "to_number": "+14155551234",
  "from_number": "+12025551000",
  "started_at": "2026-02-05T12:30:15Z",
  "duration": 127,
  "estimated_cost": {
    "minutes": 3,
    "amount": 0.375,
    "currency": "USD"
  },
  "quality_metrics": {
    "mos_score": 4.2,
    "latency_ms": 85,
    "packet_loss": 0.02
  }
}
```

---

#### **POST** `/calls/{call_id}/actions`
Perform call actions (hold, transfer, hangup, DTMF)

**Request:**
```json
{
  "action": "dtmf" | "hold" | "unhold" | "transfer" | "hangup",
  "parameters": {
    "digits": "1234#",
    "transfer_to": "+14155559999"
  }
}
```

**Response:**
```json
{
  "call_id": "call_xyz789",
  "action": "dtmf",
  "status": "executed",
  "timestamp": "2026-02-05T12:32:00Z"
}
```

---

#### **DELETE** `/calls/{call_id}`
End/hangup a call

**Response:**
```json
{
  "call_id": "call_xyz789",
  "status": "completed",
  "duration": 245,
  "cost": {
    "minutes": 5,
    "amount": 0.625,
    "currency": "USD"
  },
  "remaining_balance": {
    "minutes": 140,
    "value": 18.545
  },
  "ended_at": "2026-02-05T12:34:20Z"
}
```

---

### 4. Call History & Logs

#### **GET** `/calls/history`
Retrieve call history for session

**Query Parameters:**
- `session_id` (required)
- `limit` (default: 50, max: 200)
- `offset` (default: 0)
- `start_date` (ISO 8601)
- `end_date` (ISO 8601)
- `status` (all, completed, failed, in-progress)

**Response:**
```json
{
  "calls": [
    {
      "call_id": "call_xyz789",
      "to_number": "+14155551234",
      "status": "completed",
      "duration": 245,
      "cost": 0.625,
      "started_at": "2026-02-05T12:30:15Z",
      "ended_at": "2026-02-05T12:34:20Z",
      "recording_url": null,
      "transcript_url": "https://ringez.com/transcripts/call_xyz789.json"
    }
  ],
  "pagination": {
    "total": 15,
    "limit": 50,
    "offset": 0,
    "has_more": false
  }
}
```

---

### 5. Contact Management

#### **POST** `/contacts`
Add a contact to the address book

**Request:**
```json
{
  "session_id": "sess_abc123xyz",
  "name": "John Doe",
  "phone_number": "+14155551234",
  "labels": ["customer", "priority"],
  "notes": "Main contact for ABC Corp",
  "metadata": {
    "company": "ABC Corp",
    "department": "Sales"
  }
}
```

**Response:**
```json
{
  "contact_id": "cnt_abc123",
  "name": "John Doe",
  "phone_number": "+14155551234",
  "created_at": "2026-02-05T12:35:00Z"
}
```

---

#### **GET** `/contacts`
List all contacts

**Query Parameters:**
- `session_id` (required)
- `search` (optional, search by name or number)
- `label` (optional, filter by label)

**Response:**
```json
{
  "contacts": [
    {
      "contact_id": "cnt_abc123",
      "name": "John Doe",
      "phone_number": "+14155551234",
      "labels": ["customer", "priority"],
      "last_called": "2026-02-05T12:30:15Z",
      "call_count": 3
    }
  ],
  "total": 15
}
```

---

#### **GET** `/contacts/{contact_id}`
Get contact details

#### **PUT** `/contacts/{contact_id}`
Update contact information

#### **DELETE** `/contacts/{contact_id}`
Remove contact

---

### 6. Number Validation & Information

#### **POST** `/numbers/validate`
Validate phone number and get carrier info

**Request:**
```json
{
  "phone_number": "+14155551234"
}
```

**Response:**
```json
{
  "valid": true,
  "phone_number": "+14155551234",
  "country": "US",
  "country_code": "+1",
  "national_format": "(415) 555-1234",
  "type": "mobile",
  "carrier": "AT&T Mobility",
  "is_callable": true,
  "is_emergency": false,
  "is_premium": false,
  "estimated_rate": {
    "per_minute": 0.125,
    "currency": "USD"
  },
  "timezone": "America/Los_Angeles"
}
```

---

#### **GET** `/numbers/rates`
Get calling rates by country

**Query Parameters:**
- `country_code` (ISO 2-letter code, e.g., "US", "IN", "GB")
- `currency` (USD or INR)

**Response:**
```json
{
  "country": "United States",
  "country_code": "US",
  "dial_prefix": "+1",
  "rates": {
    "mobile": {
      "per_minute": 0.125,
      "currency": "USD"
    },
    "landline": {
      "per_minute": 0.10,
      "currency": "USD"
    }
  }
}
```

---

### 7. Transcription & Recording

#### **POST** `/calls/{call_id}/transcribe`
Enable real-time transcription for a call

**Request:**
```json
{
  "language": "en-US",
  "webhook_url": "https://agent.example.com/webhooks/transcription",
  "interim_results": true,
  "speaker_labels": true
}
```

**Response:**
```json
{
  "call_id": "call_xyz789",
  "transcription_enabled": true,
  "transcription_id": "trans_abc123",
  "websocket_url": "wss://transcribe.ringez.com/call_xyz789"
}
```

---

#### **GET** `/transcripts/{call_id}`
Get call transcript

**Response:**
```json
{
  "call_id": "call_xyz789",
  "transcript": [
    {
      "speaker": "caller",
      "text": "Hello, is this customer service?",
      "timestamp": 2.5,
      "confidence": 0.98
    },
    {
      "speaker": "recipient",
      "text": "Yes, how can I help you today?",
      "timestamp": 5.2,
      "confidence": 0.95
    }
  ],
  "language": "en-US",
  "duration": 245,
  "download_url": "https://ringez.com/transcripts/call_xyz789.json"
}
```

---

### 8. Webhooks & Real-time Events

#### **POST** `/webhooks/subscribe`
Subscribe to call events

**Request:**
```json
{
  "session_id": "sess_abc123xyz",
  "webhook_url": "https://agent.example.com/webhooks/ringez",
  "events": [
    "call.initiated",
    "call.ringing",
    "call.answered",
    "call.completed",
    "call.failed",
    "transcription.updated",
    "balance.low"
  ],
  "secret": "webhook_secret_key"
}
```

**Response:**
```json
{
  "webhook_id": "wh_abc123",
  "status": "active",
  "events": ["call.initiated", "call.answered", "call.completed"],
  "created_at": "2026-02-05T12:40:00Z"
}
```

---

#### Webhook Payload Example
```json
{
  "event": "call.answered",
  "timestamp": "2026-02-05T12:30:30Z",
  "data": {
    "call_id": "call_xyz789",
    "session_id": "sess_abc123xyz",
    "to_number": "+14155551234",
    "from_number": "+12025551000",
    "answered_at": "2026-02-05T12:30:30Z"
  },
  "signature": "sha256_hmac_signature"
}
```

---

### 9. AI Agent-Specific Features

#### **POST** `/agents/intent-detection`
Analyze conversation intent and extract entities

**Request:**
```json
{
  "call_id": "call_xyz789",
  "transcript_segment": "I need to speak with someone about my order #12345",
  "context": {
    "previous_intents": ["greeting"],
    "customer_id": "cust_abc"
  }
}
```

**Response:**
```json
{
  "intent": "customer_support",
  "sub_intent": "order_inquiry",
  "entities": {
    "order_number": "12345",
    "department": "customer_service"
  },
  "confidence": 0.92,
  "suggested_action": "transfer_to_department",
  "suggested_parameters": {
    "department": "orders",
    "priority": "medium"
  }
}
```

---

#### **POST** `/agents/call-routing`
Intelligent call routing based on context

**Request:**
```json
{
  "caller_info": {
    "phone_number": "+14155551234",
    "language": "en-US",
    "timezone": "America/Los_Angeles"
  },
  "routing_criteria": {
    "department": "sales",
    "skill_required": "spanish",
    "priority": "high"
  },
  "business_hours": true
}
```

**Response:**
```json
{
  "route_to": "+14155559999",
  "route_type": "direct" | "ivr" | "voicemail",
  "estimated_wait_time": 120,
  "agent_available": true,
  "fallback_options": [
    {
      "type": "voicemail",
      "number": "+14155559998"
    },
    {
      "type": "callback",
      "eta": "15 minutes"
    }
  ]
}
```

---

#### **POST** `/agents/sentiment-analysis`
Analyze call sentiment in real-time

**Request:**
```json
{
  "call_id": "call_xyz789",
  "transcript_segment": "This is extremely frustrating! I've been waiting for 3 weeks!",
  "include_recommendations": true
}
```

**Response:**
```json
{
  "sentiment": "negative",
  "sentiment_score": -0.78,
  "emotion": "frustrated",
  "urgency": "high",
  "escalation_recommended": true,
  "key_phrases": ["extremely frustrating", "waiting for 3 weeks"],
  "recommended_response_tone": "empathetic_and_solution_focused",
  "suggested_actions": [
    "acknowledge_frustration",
    "offer_immediate_solution",
    "escalate_to_supervisor"
  ]
}
```

---

#### **POST** `/agents/voice-synthesis`
Generate AI voice responses for callback or IVR

**Request:**
```json
{
  "text": "Thank you for calling. Please hold while we connect you.",
  "voice": "en-US-Neural2-A",
  "speed": 1.0,
  "pitch": 0,
  "output_format": "mp3" | "wav" | "webm"
}
```

**Response:**
```json
{
  "audio_id": "audio_abc123",
  "audio_url": "https://ringez.com/audio/audio_abc123.mp3",
  "duration": 4.5,
  "format": "mp3",
  "expires_at": "2026-02-05T18:40:00Z"
}
```

---

### 10. Analytics & Reporting

#### **GET** `/analytics/call-metrics`
Get detailed call analytics

**Query Parameters:**
- `session_id` (required)
- `start_date` (ISO 8601)
- `end_date` (ISO 8601)
- `group_by` (day, week, month)

**Response:**
```json
{
  "period": {
    "start": "2026-02-01T00:00:00Z",
    "end": "2026-02-05T23:59:59Z"
  },
  "metrics": {
    "total_calls": 47,
    "total_duration": 3420,
    "total_cost": 42.75,
    "average_duration": 72.76,
    "success_rate": 0.94,
    "call_quality_avg": 4.3
  },
  "breakdown": {
    "by_country": {
      "US": 30,
      "IN": 10,
      "GB": 7
    },
    "by_type": {
      "mobile": 35,
      "landline": 12
    },
    "by_status": {
      "completed": 44,
      "failed": 2,
      "no_answer": 1
    }
  }
}
```

---

#### **GET** `/analytics/spending`
Track spending and budget usage

**Response:**
```json
{
  "current_period": {
    "start": "2026-02-01T00:00:00Z",
    "end": "2026-02-05T23:59:59Z",
    "total_spent": 42.75,
    "budget_limit": 100.00,
    "budget_remaining": 57.25,
    "utilization_percentage": 42.75
  },
  "predictions": {
    "estimated_month_end_spend": 258.00,
    "over_budget_risk": "high",
    "recommended_top_up": 200.00
  }
}
```

---

## 🔐 Security & Compliance

### API Rate Limits
```
Standard Tier: 1000 requests/hour
Premium Tier: 10,000 requests/hour
Enterprise: Custom limits
```

### IP Whitelisting
```json
POST /security/whitelist
{
  "ip_addresses": ["203.0.113.0/24"],
  "description": "Agent server IPs"
}
```

### API Key Rotation
```json
POST /security/rotate-key
{
  "current_key": "sk_live_abc123",
  "revoke_immediately": false
}
```

---

## 🚀 AI Agent Integration Examples

### Example 1: Voice Assistant Making Support Call

```python
import requests

class RingezAgent:
    def __init__(self, api_key):
        self.base_url = "https://ringez-api.vercel.app/api/v1"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "X-Agent-ID": "voice-assistant-v1"
        }
    
    def make_support_call(self, customer_number, issue_description):
        # Create session
        session = requests.post(
            f"{self.base_url}/sessions/create",
            headers=self.headers,
            json={
                "session_type": "authenticated",
                "user_consent": {
                    "calling_authorized": True,
                    "max_spend_limit": 5.00
                }
            }
        ).json()
        
        # Initiate call
        call = requests.post(
            f"{self.base_url}/calls/initiate",
            headers=self.headers,
            json={
                "session_id": session["session_id"],
                "to_number": customer_number,
                "from_number": "+12025551000",
                "call_settings": {
                    "transcribe": True,
                    "max_duration": 600
                },
                "metadata": {
                    "purpose": "customer_support",
                    "issue": issue_description
                }
            }
        ).json()
        
        return call["call_id"]
    
    def monitor_call(self, call_id):
        response = requests.get(
            f"{self.base_url}/calls/{call_id}",
            headers=self.headers
        )
        return response.json()
```

### Example 2: Autonomous Call Routing Agent

```javascript
class CallRoutingAgent {
  constructor(apiKey) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://ringez-api.vercel.app/api/v1';
  }

  async routeCall(incomingCall) {
    // Analyze intent
    const intent = await this.detectIntent(incomingCall.transcript);
    
    // Get routing recommendation
    const routing = await fetch(`${this.baseUrl}/agents/call-routing`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        caller_info: incomingCall.caller,
        routing_criteria: {
          department: intent.department,
          priority: intent.urgency
        }
      })
    }).then(r => r.json());

    // Transfer call
    await fetch(`${this.baseUrl}/calls/${incomingCall.id}/actions`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        action: 'transfer',
        parameters: {
          transfer_to: routing.route_to
        }
      })
    });
  }

  async detectIntent(transcript) {
    const response = await fetch(`${this.baseUrl}/agents/intent-detection`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        transcript_segment: transcript
      })
    });
    return response.json();
  }
}
```

---

## 📊 Additional Agent Features

### 11. Batch Operations

#### **POST** `/batch/calls`
Initiate multiple calls simultaneously

**Request:**
```json
{
  "session_id": "sess_abc123xyz",
  "calls": [
    {
      "to_number": "+14155551234",
      "metadata": {"customer_id": "cust_001"}
    },
    {
      "to_number": "+14155555678",
      "metadata": {"customer_id": "cust_002"}
    }
  ],
  "call_settings": {
    "max_duration": 300,
    "transcribe": true
  }
}
```

**Response:**
```json
{
  "batch_id": "batch_xyz789",
  "status": "processing",
  "total_calls": 2,
  "calls": [
    {
      "call_id": "call_001",
      "to_number": "+14155551234",
      "status": "initiated"
    },
    {
      "call_id": "call_002",
      "to_number": "+14155555678",
      "status": "initiated"
    }
  ]
}
```

---

### 12. Scheduled Calls

#### **POST** `/scheduled-calls`
Schedule a call for future execution

**Request:**
```json
{
  "session_id": "sess_abc123xyz",
  "to_number": "+14155551234",
  "scheduled_time": "2026-02-06T09:00:00Z",
  "timezone": "America/Los_Angeles",
  "retry_policy": {
    "max_attempts": 3,
    "retry_interval": 300
  },
  "call_settings": {
    "transcribe": true
  }
}
```

**Response:**
```json
{
  "scheduled_call_id": "sched_abc123",
  "to_number": "+14155551234",
  "scheduled_time": "2026-02-06T09:00:00Z",
  "status": "scheduled",
  "created_at": "2026-02-05T12:45:00Z"
}
```

---

### 13. Call Queuing & Retry Logic

#### **POST** `/queue/add`
Add calls to queue with priority

**Request:**
```json
{
  "session_id": "sess_abc123xyz",
  "calls": [
    {
      "to_number": "+14155551234",
      "priority": 1,
      "max_wait_time": 300
    }
  ],
  "queue_settings": {
    "concurrent_limit": 5,
    "retry_failed": true
  }
}
```

---

## 🎛️ Advanced Configuration

### Environment Variables for Agents
```env
RINGEZ_API_KEY=sk_live_your_key_here
RINGEZ_API_URL=https://ringez-api.vercel.app/api/v1
RINGEZ_WEBHOOK_SECRET=whsec_your_secret
RINGEZ_MAX_CONCURRENT_CALLS=10
RINGEZ_DEFAULT_CALLER_ID=+12025551000
```

### SDK Support
- **Python**: `pip install ringez-sdk`
- **Node.js**: `npm install @ringez/sdk`
- **Go**: `go get github.com/ringez/go-sdk`
- **REST**: Direct HTTP API calls

---

## 🎯 Use Cases for AI Agents

1. **Customer Support Automation**
   - Autonomous call routing based on intent
   - Real-time sentiment analysis
   - Automatic escalation to human agents

2. **Appointment Reminders**
   - Scheduled call campaigns
   - Confirmation collection via DTMF
   - Reschedule handling

3. **Survey & Feedback Collection**
   - Automated survey calls
   - Voice response collection
   - Transcription and analysis

4. **Emergency Notifications**
   - Batch alert calls
   - Priority routing
   - Delivery confirmation

5. **Sales Outreach**
   - Lead qualification calls
   - Follow-up automation
   - CRM integration

6. **Voice-Enabled Chatbots**
   - Seamless text-to-voice transition
   - Context preservation
   - Multi-channel support

---

## 📖 API Versioning

Current Version: `v1`

Breaking changes will result in new version: `v2`, `v3`, etc.

Deprecation notices: 6 months minimum before removal

---

## 🔍 Error Codes

| Code | Meaning | Resolution |
|------|---------|------------|
| 400 | Bad Request | Check request parameters |
| 401 | Unauthorized | Verify API key |
| 402 | Insufficient Balance | Add credits to wallet |
| 403 | Forbidden | Check permissions |
| 404 | Not Found | Verify resource exists |
| 429 | Rate Limit Exceeded | Reduce request frequency |
| 500 | Server Error | Contact support |
| 503 | Service Unavailable | Retry with backoff |

---

## 📞 Support & Documentation
- **Developer Support**: support@ringez.com

### ringez-implementation-guide.md

# Ringez AI Agent Integration Guide
## Implementation Patterns & Best Practices

---

## 🏗️ Architecture Overview

```
┌─────────────────┐
│   AI Agent      │
│  (Your System)  │
└────────┬────────┘
         │
         │ HTTPS/REST
         │
┌────────▼────────┐
│  Ringez API     │
│  (ringez-api.vercel.app)│
└────────┬────────┘
         │
         ├──► Payment Gateway (PayPal/Cashfree)
         ├──► Twilio Voice (PSTN)
         ├──► WebRTC Servers
         └──► Database (MongoDB)
```

---

## 🔧 Implementation Checklist

### Phase 1: Basic Integration
- [ ] Obtain API credentials
- [ ] Set up authentication
- [ ] Test session creation
- [ ] Make test call
- [ ] Handle webhooks
- [ ] Implement error handling

### Phase 2: Advanced Features
- [ ] Real-time transcription
- [ ] Sentiment analysis
- [ ] Call routing logic
- [ ] Batch operations
- [ ] Analytics integration

### Phase 3: Production Ready
- [ ] Rate limiting
- [ ] Retry mechanisms
- [ ] Logging & monitoring
- [ ] Security hardening
- [ ] Load testing

---

## 💻 SDK Examples

### Python SDK

#### Installation
```bash
pip install ringez-sdk
```

#### Basic Usage
```python
from ringez import RingezClient, CallSettings

# Initialize client
client = RingezClient(api_key="sk_live_your_key")

# Create session
session = client.sessions.create(
    session_type="authenticated",
    user_consent={
        "calling_authorized": True,
        "privacy_mode": True
    }
)

# Make a call
call = client.calls.initiate(
    session_id=session.id,
    to_number="+14155551234",
    from_number="+12025551000",
    settings=CallSettings(
        transcribe=True,
        max_duration=600,
        record_call=False
    )
)

# Monitor call status
status = client.calls.get(call.id)
print(f"Call status: {status.status}")
print(f"Duration: {status.duration}s")
print(f"Cost: ${status.cost.amount}")

# Get transcript
transcript = client.transcripts.get(call.id)
for segment in transcript.segments:
    print(f"{segment.speaker}: {segment.text}")
```

#### Advanced: Sentiment-Aware Routing
```python
from ringez import RingezClient
from ringez.agents import SentimentAnalyzer, CallRouter

client = RingezClient(api_key="sk_live_your_key")
sentiment = SentimentAnalyzer(client)
router = CallRouter(client)

def handle_customer_call(call_id):
    # Get real-time transcript
    transcript = client.transcripts.stream(call_id)
    
    for segment in transcript:
        # Analyze sentiment
        analysis = sentiment.analyze(
            call_id=call_id,
            text=segment.text
        )
        
        # Escalate if negative
        if analysis.sentiment == "negative" and analysis.score < -0.6:
            print(f"Escalating call {call_id} due to negative sentiment")
            
            # Transfer to supervisor
            client.calls.transfer(
                call_id=call_id,
                transfer_to="+14155559999",
                reason="customer_escalation"
            )
            break
```

#### Webhook Handler (Flask)
```python
from flask import Flask, request, jsonify
from ringez.webhooks import WebhookVerifier
import hmac

app = Flask(__name__)
verifier = WebhookVerifier(secret="whsec_your_secret")

@app.route('/webhooks/ringez', methods=['POST'])
def handle_webhook():
    # Verify signature
    signature = request.headers.get('X-Ringez-Signature')
    if not verifier.verify(request.data, signature):
        return jsonify({"error": "Invalid signature"}), 401
    
    payload = request.json
    event_type = payload['event']
    
    if event_type == 'call.answered':
        handle_call_answered(payload['data'])
    elif event_type == 'call.completed':
        handle_call_completed(payload['data'])
    elif event_type == 'transcription.updated':
        handle_transcription_updated(payload['data'])
    
    return jsonify({"received": True}), 200

def handle_call_answered(data):
    call_id = data['call_id']
    print(f"Call {call_id} was answered")
    # Your logic here

def handle_call_completed(data):
    call_id = data['call_id']
    duration = data['duration']
    cost = data['cost']
    print(f"Call {call_id} completed: {duration}s, ${cost}")
    # Update database, send notifications, etc.

def handle_transcription_updated(data):
    call_id = data['call_id']
    text = data['text']
    # Process transcript in real-time
    analyze_and_respond(call_id, text)
```

---

### Node.js SDK

#### Installation
```bash
npm install @ringez/sdk
```

#### Basic Usage
```javascript
const Ringez = require('@ringez/sdk');

const client = new Ringez({
  apiKey: 'sk_live_your_key',
  environment: 'production' // or 'sandbox'
});

async function makeCall() {
  try {
    // Create session
    const session = await client.sessions.create({
      sessionType: 'authenticated',
      userConsent: {
        callingAuthorized: true,
        maxSpendLimit: 10.00,
        privacyMode: true
      }
    });

    // Initiate call
    const call = await client.calls.initiate({
      sessionId: session.id,
      toNumber: '+14155551234',
      fromNumber: '+12025551000',
      settings: {
        transcribe: true,
        maxDuration: 600
      }
    });

    console.log(`Call initiated: ${call.id}`);
    
    // Monitor call
    const status = await client.calls.get(call.id);
    console.log(`Status: ${status.status}, Duration: ${status.duration}s`);

    return call;
  } catch (error) {
    console.error('Call failed:', error.message);
    throw error;
  }
}

makeCall();
```

#### Real-time Transcription with WebSockets
```javascript
const Ringez = require('@ringez/sdk');
const WebSocket = require('ws');

const client = new Ringez({ apiKey: 'sk_live_your_key' });

async function transcribeCall(callId) {
  // Enable transcription
  const transcription = await client.transcripts.enable(callId, {
    language: 'en-US',
    interimResults: true,
    speakerLabels: true
  });

  // Connect to WebSocket
  const ws = new WebSocket(transcription.websocketUrl);

  ws.on('message', (data) => {
    const message = JSON.parse(data);
    
    if (message.type === 'transcript') {
      console.log(`${message.speaker}: ${message.text}`);
      
      // Process transcript with AI
      analyzeIntent(message.text).then(intent => {
        if (intent.requiresAction) {
          handleIntent(callId, intent);
        }
      });
    }
  });

  ws.on('error', (error) => {
    console.error('WebSocket error:', error);
  });
}

async function analyzeIntent(text) {
  const intent = await client.agents.detectIntent({
    transcriptSegment: text
  });
  return intent;
}

async function handleIntent(callId, intent) {
  if (intent.intent === 'transfer_request') {
    await client.calls.transfer(callId, {
      transferTo: intent.suggestedParameters.department_number
    });
  }
}
```

#### Express Webhook Server
```javascript
const express = require('express');
const crypto = require('crypto');
const bodyParser = require('body-parser');

const app = express();
app.use(bodyParser.json());

const WEBHOOK_SECRET = 'whsec_your_secret';

function verifyWebhook(payload, signature) {
  const hmac = crypto.createHmac('sha256', WEBHOOK_SECRET);
  const digest = hmac.update(JSON.stringify(payload)).digest('hex');
  return crypto.timingSafeEqual(
    Buffer.from(signature),
    Buffer.from(digest)
  );
}

app.post('/webhooks/ringez', (req, res) => {
  const signature = req.headers['x-ringez-signature'];
  
  if (!verifyWebhook(req.body, signature)) {
    return res.status(401).json({ error: 'Invalid signature' });
  }

  const { event, data } = req.body;

  switch (event) {
    case 'call.initiated':
      console.log(`Call ${data.call_id} initiated`);
      break;
    case 'call.answered':
      console.log(`Call ${data.call_id} answered`);
      // Start transcription, analytics, etc.
      break;
    case 'call.completed':
      console.log(`Call ${data.call_id} completed: ${data.duration}s`);
      // Save to database, generate report
      break;
    case 'balance.low':
      console.warn(`Low balance alert: ${data.balance.minutes} minutes remaining`);
      // Notify admin, auto-recharge
      break;
  }

  res.json({ received: true });
});

app.listen(3000, () => {
  console.log('Webhook server listening on port 3000');
});
```

---

## 🤖 AI Agent Patterns

### Pattern 1: Autonomous Customer Support Agent

```python
class CustomerSupportAgent:
    def __init__(self, ringez_client):
        self.client = ringez_client
        self.intent_classifier = IntentClassifier()
        
    async def handle_incoming_call(self, call_id):
        """Handle customer support call with AI"""
        
        # Get call details
        call = self.client.calls.get(call_id)
        
        # Start transcription
        transcript_stream = self.client.transcripts.stream(call_id)
        
        conversation_context = []
        
        async for segment in transcript_stream:
            # Add to context
            conversation_context.append({
                'speaker': segment.speaker,
                'text': segment.text
            })
            
            # Detect intent
            intent = await self.detect_intent(segment.text, conversation_context)
            
            # Take action based on intent
            if intent.type == 'account_inquiry':
                await self.handle_account_inquiry(call_id, intent)
            elif intent.type == 'technical_support':
                await self.handle_technical_support(call_id, intent)
            elif intent.type == 'escalation_request':
                await self.escalate_to_human(call_id, intent)
                
    async def detect_intent(self, text, context):
        """Use AI to classify intent"""
        response = await self.client.agents.detect_intent({
            'transcript_segment': text,
            'context': {'previous_intents': [c['text'] for c in context[-3:]]}
        })
        return response
    
    async def escalate_to_human(self, call_id, intent):
        """Transfer to human agent"""
        # Get best available agent
        routing = await self.client.agents.route_call({
            'routing_criteria': {
                'department': intent.department,
                'skill_required': intent.skill,
                'priority': 'high'
            }
        })
        
        # Transfer call
        await self.client.calls.transfer(call_id, {
            'transfer_to': routing.route_to,
            'transfer_note': f"Customer needs: {intent.summary}"
        })
```

### Pattern 2: Proactive Outbound Campaign Agent

```python
class OutboundCampaignAgent:
    def __init__(self, ringez_client):
        self.client = ringez_client
        
    async def run_campaign(self, contact_list, message_template):
        """Execute outbound calling campaign"""
        
        # Create session with budget
        session = self.client.sessions.create({
            'session_type': 'authenticated',
            'user_consent': {
                'calling_authorized': True,
                'max_spend_limit': 100.00
            }
        })
        
        results = []
        
        # Process contacts in batches
        for batch in self.batch_contacts(contact_list, batch_size=10):
            batch_calls = await self.client.batch.calls({
                'session_id': session.id,
                'calls': [
                    {
                        'to_number': contact['phone'],
                        'metadata': {'contact_id': contact['id']}
                    }
                    for contact in batch
                ],
                'call_settings': {
                    'transcribe': True,
                    'max_duration': 300
                }
            })
            
            # Monitor each call
            for call in batch_calls.calls:
                result = await self.monitor_call(call.call_id, message_template)
                results.append(result)
        
        return self.generate_report(results)
    
    async def monitor_call(self, call_id, message):
        """Monitor call and collect response"""
        
        # Wait for answer
        call = await self.wait_for_status(call_id, 'answered', timeout=30)
        
        if call.status != 'answered':
            return {'call_id': call_id, 'status': 'no_answer'}
        
        # Play message (using TTS)
        audio = await self.client.agents.synthesize_voice({
            'text': message,
            'voice': 'en-US-Neural2-A'
        })
        
        await self.client.calls.play_audio(call_id, audio.audio_url)
        
        # Collect DTMF response
        response = await self.client.calls.collect_input(call_id, {
            'type': 'dtmf',
            'timeout': 10,
            'num_digits': 1
        })
        
        # Hang up
        await self.client.calls.hangup(call_id)
        
        return {
            'call_id': call_id,
            'status': 'completed',
            'response': response.digits
        }
```

### Pattern 3: Smart Call Queue Manager

```javascript
class CallQueueManager {
  constructor(ringezClient) {
    this.client = ringezClient;
    this.queue = [];
    this.activeAgents = new Map();
  }

  async addToQueue(callRequest) {
    // Validate and prioritize
    const priority = await this.calculatePriority(callRequest);
    
    this.queue.push({
      ...callRequest,
      priority,
      addedAt: new Date()
    });

    // Sort by priority
    this.queue.sort((a, b) => b.priority - a.priority);

    // Process queue
    await this.processQueue();
  }

  async calculatePriority(callRequest) {
    // Check if customer is VIP
    const customerInfo = await this.getCustomerInfo(callRequest.customerId);
    
    let priority = 0;
    
    if (customerInfo.tier === 'vip') priority += 50;
    if (callRequest.urgency === 'high') priority += 30;
    if (customerInfo.pendingIssues > 0) priority += 20;
    
    return priority;
  }

  async processQueue() {
    while (this.queue.length > 0 && this.hasAvailableAgents()) {
      const nextCall = this.queue.shift();
      const agent = await this.findBestAgent(nextCall);

      if (agent) {
        await this.assignCallToAgent(nextCall, agent);
      }
    }
  }

  async assignCallToAgent(callRequest, agent) {
    try {
      const call = await this.client.calls.initiate({
        sessionId: callRequest.sessionId,
        toNumber: callRequest.phoneNumber,
        fromNumber: agent.number,
        settings: {
          transcribe: true,
          maxDuration: 1800
        },
        metadata: {
          agentId: agent.id,
          customerId: callRequest.customerId,
          priority: callRequest.priority
        }
      });

      this.activeAgents.set(call.id, agent);

      // Monitor call completion
      this.client.webhooks.on('call.completed', (event) => {
        if (event.data.call_id === call.id) {
          this.activeAgents.delete(call.id);
          this.processQueue(); // Process next in queue
        }
      });

      return call;
    } catch (error) {
      console.error('Failed to assign call:', error);
      // Re-add to queue
      this.queue.unshift(callRequest);
    }
  }

  hasAvailableAgents() {
    return this.activeAgents.size < this.getMaxConcurrentCalls();
  }

  async findBestAgent(callRequest) {
    // Find agent with matching skills
    const agents = await this.getAvailableAgents();
    
    return agents.find(agent => {
      return agent.skills.includes(callRequest.requiredSkill) &&
             agent.language === callRequest.preferredLanguage;
    });
  }
}
```

---

## 🔐 Security Best Practices

### 1. API Key Management
```python
# ❌ DON'T: Hardcode API keys
client = RingezClient(api_key="sk_live_abc123")

# ✅ DO: Use environment variables
import os
client = RingezClient(api_key=os.getenv('RINGEZ_API_KEY'))
```

### 2. Webhook Verification
```python
import hmac
import hashlib

def verify_webhook(payload, signature, secret):
    """Verify webhook signature"""
    expected = hmac.new(
        secret.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()
    
    return hmac.compare_digest(expected, signature)
```

### 3. Rate Limiting
```python
from ratelimit import limits, sleep_and_retry

@sleep_and_retry
@limits(calls=100, period=3600)  # 100 calls per hour
def make_api_call(client, endpoint, data):
    return client.request(endpoint, data)
```

### 4. Input Validation
```python
import phonenumbers

def validate_phone_number(number):
    """Validate phone number before calling"""
    try:
        parsed = phonenumbers.parse(number)
        if not phonenumbers.is_valid_number(parsed):
            raise ValueError("Invalid phone number")
        return phonenumbers.format_number(
            parsed,
            phonenumbers.PhoneNumberFormat.E164
        )
    except phonenumbers.NumberParseException:
        raise ValueError("Cannot parse phone number")
```

---

## 📊 Monitoring & Analytics

### Custom Analytics Dashboard
```python
from ringez import RingezClient
import pandas as pd
import matplotlib.pyplot as plt

client = RingezClient(api_key=os.getenv('RINGEZ_API_KEY'))

def generate_daily_report(session_id, date):
    """Generate call analytics report"""
    
    # Get call metrics
    metrics = client.analytics.call_metrics({
        'session_id': session_id,
        'start_date': f'{date}T00:00:00Z',
        'end_date': f'{date}T23:59:59Z',
        'group_by': 'hour'
    })
    
    # Convert to DataFrame
    df = pd.DataFrame(metrics['breakdown']['by_hour'])
    
    # Plot call volume
    plt.figure(figsize=(12, 6))
    plt.plot(df['hour'], df['total_calls'])
    plt.title('Call Volume by Hour')
    plt.xlabel('Hour')
    plt.ylabel('Number of Calls')
    plt.savefig(f'call_report_{date}.png')
    
    # Calculate key metrics
    report = {
        'total_calls': metrics['metrics']['total_calls'],
        'success_rate': metrics['metrics']['success_rate'],
        'avg_duration': metrics['metrics']['average_duration'],
        'total_cost': metrics['metrics']['total_cost'],
        'peak_hour': df.loc[df['total_calls'].idxmax(), 'hour']
    }
    
    return report
```

### Real-time Call Quality Monitoring
```javascript
class CallQualityMonitor {
  constructor(ringezClient) {
    this.client = ringezClient;
    this.qualityThreshold = 3.5; // MOS score threshold
  }

  async monitorCall(callId) {
    const interval = setInterval(async () => {
      const call = await this.client.calls.get(callId);
      
      if (call.status !== 'in-progress') {
        clearInterval(interval);
        return;
      }

      const quality = call.quality_metrics;

      if (quality.mos_score < this.qualityThreshold) {
        console.warn(`Low quality detected: MOS ${quality.mos_score}`);
        
        // Alert and attempt recovery
        await this.handleLowQuality(callId, quality);
      }

      // Check for high packet loss
      if (quality.packet_loss > 0.05) {
        console.error(`High packet loss: ${quality.packet_loss * 100}%`);
      }
    }, 5000); // Check every 5 seconds
  }

  async handleLowQuality(callId, quality) {
    // Log quality issue
    await this.client.calls.reportIssue(callId, {
      type: 'quality',
      metrics: quality
    });

    // Optionally switch codec or route
    if (quality.mos_score < 2.5) {
      await this.client.calls.switchCodec(callId, 'OPUS');
    }
  }
}
```

---

## 🧪 Testing Strategies

### Unit Tests
```python
import unittest
from unittest.mock import Mock, patch
from ringez import RingezClient

class TestRingezIntegration(unittest.TestCase):
    def setUp(self):
        self.client = RingezClient(api_key='sk_test_123')
    
    @patch('ringez.api.requests.post')
    def test_create_session(self, mock_post):
        mock_post.return_value.json.return_value = {
            'session_id': 'sess_test123',
            'wallet_balance': {'minutes': 30}
        }
        
        session = self.client.sessions.create({
            'session_type': 'guest'
        })
        
        self.assertEqual(session['session_id'], 'sess_test123')
        self.assertEqual(session['wallet_balance']['minutes'], 30)
    
    @patch('ringez.api.requests.post')
    def test_initiate_call(self, mock_post):
        mock_post.return_value.json.return_value = {
            'call_id': 'call_test123',
            'status': 'initiated'
        }
        
        call = self.client.calls.initiate({
            'session_id': 'sess_test123',
            'to_number': '+14155551234'
        })
        
        self.assertEqual(call['status'], 'initiated')
```

### Integration Tests
```python
import pytest
from ringez import RingezClient

@pytest.fixture
def client():
    return RingezClient(api_key='sk_test_123')

@pytest.mark.integration
async def test_complete_call_flow(client):
    # Create session
    session = await client.sessions.create({
        'session_type': 'authenticated'
    })
    
    # Add credits
    transaction = await client.wallet.add_credits({
        'session_id': session.id,
        'amount': 5.00,
        'payment_method': 'test'
    })
    assert transaction.status == 'completed'
    
    # Initiate call
    call = await client.calls.initiate({
        'session_id': session.id,
        'to_number': '+14155551234'
    })
    assert call.status == 'initiated'
    
    # Wait for connection
    await client.calls.wait_for_status(call.id, 'answered', timeout=30)
    
    # Hang up
    result = await client.calls.hangup(call.id)
    assert result.status == 'completed'
```

---

## 🚀 Deployment Considerations

### Docker Deployment
```dockerfile
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci --only=production

COPY . .

ENV RINGEZ_API_KEY=""
ENV RINGEZ_WEBHOOK_SECRET=""

EXPOSE 3000

CMD ["node", "server.js"]
```

### Kubernetes Configuration
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ringez-agent
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ringez-agent
  template:
    metadata:
      labels:
        app: ringez-agent
    spec:
      containers:
      - name: agent
        image: your-registry/ringez-agent:latest
        env:
        - name: RINGEZ_API_KEY
          valueFrom:
            secretKeyRef:
              name: ringez-secrets
              key: api-key
        ports:
        - containerPort: 3000
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
```

---

---

*For questions or support, contact: support@ringez.com*

### ringez-quickstart-guide.md

# Ringez API - Quick Start Guide for AI Developers
## Get Your AI Agent Calling in 15 Minutes

---

## 🎯 What You'll Build

By the end of this guide, your AI agent will be able to:
- ✅ Make international phone calls
- ✅ Transcribe conversations in real-time
- ✅ Detect caller intent and sentiment
- ✅ Route calls intelligently
- ✅ Handle callbacks and webhooks

---

## 📋 Prerequisites

- Basic knowledge of REST APIs
- Python 3.8+ or Node.js 14+ installed
- A Ringez API account ([sign up here](https://ringez.com/api/signup))

---

## Step 1: Get Your API Key (2 minutes)

1. Sign up at https://ringez.com/api/signup
2. Verify your email
3. Navigate to Dashboard → API Keys
4. Generate a new API key
5. Save your key securely: `sk_live_xxxxxxxxxxxx`

```bash
# Set as environment variable
export RINGEZ_API_KEY="sk_live_your_key_here"
```

---

## Step 2: Install SDK (1 minute)

### Python
```bash
pip install ringez-sdk
```

### Node.js
```bash
npm install @ringez/sdk
```

### Direct REST API
No installation needed - just use `curl` or your HTTP client.

---

## Step 3: Make Your First Call (5 minutes)

### Python Example

```python
from ringez import RingezClient
import os

# Initialize client
client = RingezClient(api_key=os.getenv('RINGEZ_API_KEY'))

# Create a session
session = client.sessions.create({
    "session_type": "authenticated",
    "user_consent": {
        "calling_authorized": True,
        "privacy_mode": False
    }
})

print(f"Session created: {session.id}")
print(f"Balance: {session.wallet_balance.minutes} minutes")

# Make a call
call = client.calls.initiate({
    "session_id": session.id,
    "to_number": "+14155551234",  # Replace with actual number
    "from_number": "+12025551000",
    "call_settings": {
        "transcribe": True,
        "max_duration": 300
    }
})

print(f"Call initiated: {call.id}")
print(f"Status: {call.status}")

# Monitor call status
import time
while True:
    status = client.calls.get(call.id)
    print(f"Current status: {status.status}")
    
    if status.status in ["completed", "failed"]:
        print(f"Call ended. Duration: {status.duration}s")
        print(f"Cost: ${status.cost.amount}")
        break
    
    time.sleep(2)
```

### Node.js Example

```javascript
const Ringez = require('@ringez/sdk');

const client = new Ringez({
  apiKey: process.env.RINGEZ_API_KEY
});

async function makeFirstCall() {
  try {
    // Create session
    const session = await client.sessions.create({
      sessionType: 'authenticated',
      userConsent: {
        callingAuthorized: true,
        callingAuthorized: true,
        privacyMode: false
      }
    });

    console.log(`Session: ${session.id}`);
    console.log(`Balance: ${session.walletBalance.minutes} minutes`);

    // Make call
    const call = await client.calls.initiate({
      sessionId: session.id,
      toNumber: '+14155551234', // Replace with actual number
      fromNumber: '+12025551000',
      settings: {
        transcribe: true,
        maxDuration: 300
      }
    });

    console.log(`Call initiated: ${call.id}`);

    // Monitor status
    const checkStatus = setInterval(async () => {
      const status = await client.calls.get(call.id);
      console.log(`Status: ${status.status}`);

      if (['completed', 'failed'].includes(status.status)) {
        console.log(`Duration: ${status.duration}s`);
        console.log(`Cost: $${status.cost.amount}`);
        clearInterval(checkStatus);
      }
    }, 2000);

  } catch (error) {
    console.error('Error:', error.message);
  }
}

makeFirstCall();
```

### cURL Example

```bash
# Create session
curl -X POST https://ringez-api.vercel.app/api/v1/sessions/create \
  -H "Authorization: Bearer $RINGEZ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "session_type": "authenticated",
    "user_consent": {
      "calling_authorized": true
    }
  }'

# Response: {"session_id": "sess_abc123", ...}

# Initiate call
curl -X POST https://ringez-api.vercel.app/api/v1/calls/initiate \
  -H "Authorization: Bearer $RINGEZ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "sess_abc123",
    "to_number": "+14155551234",
    "from_number": "+12025551000",
    "call_settings": {
      "transcribe": true
    }
  }'

# Check status
curl https://ringez-api.vercel.app/api/v1/calls/call_xyz789 \
  -H "Authorization: Bearer $RINGEZ_API_KEY"
```

---

## Step 4: Add Wallet Credits (2 minutes)

Before making production calls, you need to add credits:

### Python
```python
# Add $15 (120 minutes)
transaction = client.wallet.add_credits({
    "session_id": session.id,
    "payment_method": "paypal",
    "plan": "popular",
    "currency": "USD",
    "amount": 15.00,
    "payment_token": "tok_from_paypal"
})

print(f"Credits added: {transaction.minutes_added} minutes")
print(f"New balance: {transaction.new_balance.minutes} minutes")
```

### Node.js
```javascript
const transaction = await client.wallet.addCredits({
  sessionId: session.id,
  paymentMethod: 'paypal',
  plan: 'popular',
  currency: 'USD',
  amount: 15.00,
  paymentToken: 'tok_from_paypal'
});

console.log(`Credits added: ${transaction.minutesAdded}`);
```

---

## Step 5: Real-Time Transcription (5 minutes)

### Python with WebSocket

```python
from ringez import RingezClient
import asyncio
import websockets
import json

client = RingezClient(api_key=os.getenv('RINGEZ_API_KEY'))

async def transcribe_call(call_id):
    # Enable transcription
    transcription = client.transcripts.enable(call_id, {
        "language": "en-US",
        "interim_results": True,
        "speaker_labels": True
    })
    
    # Connect to WebSocket
    async with websockets.connect(transcription.websocket_url) as ws:
        print("Connected to transcription stream")
        
        async for message in ws:
            data = json.loads(message)
            
            if data['type'] == 'transcript':
                speaker = data['speaker']
                text = data['text']
                confidence = data['confidence']
                
                print(f"{speaker}: {text} (confidence: {confidence:.2f})")
                
                # Process with AI
                await analyze_transcript(text)

async def analyze_transcript(text):
    # Detect intent
    intent = client.agents.detect_intent({
        "transcript_segment": text
    })
    
    if intent.intent == "escalation_request":
        print("⚠️  Customer wants to escalate!")
        # Take action...

# Usage
asyncio.run(transcribe_call("call_xyz789"))
```

### Node.js with WebSocket

```javascript
const WebSocket = require('ws');

async function transcribeCall(callId) {
  // Enable transcription
  const transcription = await client.transcripts.enable(callId, {
    language: 'en-US',
    interimResults: true,
    speakerLabels: true
  });

  // Connect WebSocket
  const ws = new WebSocket(transcription.websocketUrl);

  ws.on('open', () => {
    console.log('Connected to transcription stream');
  });

  ws.on('message', async (data) => {
    const message = JSON.parse(data);

    if (message.type === 'transcript') {
      console.log(`${message.speaker}: ${message.text}`);

      // Analyze with AI
      const intent = await client.agents.detectIntent({
        transcriptSegment: message.text
      });

      if (intent.intent === 'escalation_request') {
        console.log('⚠️  Customer wants to escalate!');
        // Transfer to supervisor
        await client.calls.transfer(callId, {
          transferTo: '+14155559999'
        });
      }
    }
  });
}

transcribeCall('call_xyz789');
```

---

## 🎓 Common Use Cases

### Use Case 1: Customer Support Bot

```python
class CustomerSupportBot:
    def __init__(self):
        self.client = RingezClient(api_key=os.getenv('RINGEZ_API_KEY'))
        
    async def handle_support_call(self, customer_number):
        # Create session
        session = self.client.sessions.create({
            "session_type": "authenticated"
        })
        
        # Call customer
        call = self.client.calls.initiate({
            "session_id": session.id,
            "to_number": customer_number,
            "call_settings": {
                "transcribe": True,
                "max_duration": 600
            }
        })
        
        # Stream transcript
        async for segment in self.client.transcripts.stream(call.id):
            # Detect sentiment
            sentiment = await self.client.agents.analyze_sentiment({
                "call_id": call.id,
                "transcript_segment": segment.text
            })
            
            if sentiment.sentiment == "negative":
                print(f"😠 Negative sentiment detected: {sentiment.score}")
                
                # Escalate if very negative
                if sentiment.score < -0.7:
                    await self.escalate_call(call.id)
    
    async def escalate_call(self, call_id):
        # Find available agent
        routing = await self.client.agents.route_call({
            "routing_criteria": {
                "department": "escalations",
                "priority": "high"
            }
        })
        
        # Transfer
        await self.client.calls.transfer(call_id, {
            "transfer_to": routing.route_to
        })
```

### Use Case 2: Appointment Reminder System

```javascript
class AppointmentReminder {
  constructor() {
    this.client = new Ringez({ apiKey: process.env.RINGEZ_API_KEY });
  }

  async sendReminders(appointments) {
    const session = await this.client.sessions.create({
      sessionType: 'authenticated'
    });

    for (const apt of appointments) {
      await this.callAndRemind(session.id, apt);
    }
  }

  async callAndRemind(sessionId, appointment) {
    const call = await this.client.calls.initiate({
      sessionId,
      toNumber: appointment.phoneNumber,
      settings: { transcribe: true }
    });

    // Play reminder message
    const audio = await this.client.agents.synthesizeVoice({
      text: `Hello, this is a reminder for your appointment on ${appointment.date} at ${appointment.time}.`,
      voice: 'en-US-Neural2-A'
    });

    await this.client.calls.playAudio(call.id, audio.audioUrl);

    // Collect confirmation
    const response = await this.client.calls.collectInput(call.id, {
      type: 'dtmf',
      prompt: 'Press 1 to confirm, 2 to reschedule',
      timeout: 10
    });

    if (response.digits === '1') {
      console.log(`✅ ${appointment.patientName} confirmed`);
    } else if (response.digits === '2') {
      console.log(`📅 ${appointment.patientName} wants to reschedule`);
    }

    await this.client.calls.hangup(call.id);
  }
}
```

### Use Case 3: Sales Outreach Bot

```python
class SalesOutreachBot:
    def __init__(self):
        self.client = RingezClient(api_key=os.getenv('RINGEZ_API_KEY'))
    
    async def run_campaign(self, leads):
        session = self.client.sessions.create({
            "session_type": "authenticated",
            "user_consent": {
            }
        })
        
        # Batch calls
        batch = await self.client.batch.calls({
            "session_id": session.id,
            "calls": [
                {
                    "to_number": lead['phone'],
                    "metadata": {"lead_id": lead['id']}
                }
                for lead in leads
            ],
            "call_settings": {
                "transcribe": True,
                "max_duration": 300
            }
        })
        
        # Monitor each call
        for call in batch.calls:
            asyncio.create_task(self.monitor_call(call.call_id))
    
    async def monitor_call(self, call_id):
        async for segment in self.client.transcripts.stream(call_id):
            # Detect buying signals
            intent = await self.client.agents.detect_intent({
                "transcript_segment": segment.text
            })
            
            if intent.intent == "interested":
                print(f"🎯 Lead interested! Call: {call_id}")
                # Schedule follow-up, send materials, etc.
```

---

## 🪝 Setting Up Webhooks

Webhooks let you receive real-time notifications about call events.

### Step 1: Create Webhook Endpoint

```python
from flask import Flask, request, jsonify
import hmac
import hashlib

app = Flask(__name__)
WEBHOOK_SECRET = "whsec_your_secret"

@app.route('/webhooks/ringez', methods=['POST'])
def handle_webhook():
    # Verify signature
    signature = request.headers.get('X-Ringez-Signature')
    payload = request.data
    
    expected = hmac.new(
        WEBHOOK_SECRET.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()
    
    if not hmac.compare_digest(signature, expected):
        return jsonify({"error": "Invalid signature"}), 401
    
    # Process event
    event = request.json
    event_type = event['event']
    
    if event_type == 'call.answered':
        handle_call_answered(event['data'])
    elif event_type == 'call.completed':
        handle_call_completed(event['data'])
    
    return jsonify({"received": True}), 200

def handle_call_answered(data):
    print(f"Call {data['call_id']} was answered!")
    # Start transcription, analytics, etc.

def handle_call_completed(data):
    print(f"Call {data['call_id']} completed: {data['duration']}s")
    # Update CRM, generate report, etc.

if __name__ == '__main__':
    app.run(port=3000)
```

### Step 2: Register Webhook

```python
webhook = client.webhooks.subscribe({
    "session_id": session.id,
    "webhook_url": "https://your-domain.com/webhooks/ringez",
    "events": [
        "call.initiated",
        "call.answered",
        "call.completed",
        "transcription.updated"
    ],
    "secret": "whsec_your_secret"
})

print(f"Webhook registered: {webhook.webhook_id}")
```

---

## 🎛️ Testing with Sandbox

Use sandbox mode for testing without charges:

```python
# Initialize with test key
client = RingezClient(
    api_key="sk_test_your_test_key",
    environment="sandbox"
)

# Test numbers (automatically answer)
test_numbers = {
    "success": "+15005550006",  # Answers and stays connected
    "busy": "+15005550001",     # Returns busy signal
    "no_answer": "+15005550002" # Rings but doesn't answer
}

# Make test call
call = client.calls.initiate({
    "session_id": session.id,
    "to_number": test_numbers["success"]
})
```

---

## 📊 Monitoring & Analytics

```python
# Get call metrics
metrics = client.analytics.call_metrics({
    "session_id": session.id,
    "start_date": "2026-02-01T00:00:00Z",
    "end_date": "2026-02-05T23:59:59Z"
})

print(f"Total calls: {metrics.total_calls}")
print(f"Success rate: {metrics.success_rate * 100}%")
print(f"Average duration: {metrics.average_duration}s")
print(f"Total cost: ${metrics.total_cost}")

# Get spending analysis
spending = client.analytics.spending({
    "session_id": session.id
})

print(f"Current spend: ${spending.current_period.total_spent}")
print(f"Budget remaining: ${spending.current_period.budget_remaining}")
print(f"Projected month-end: ${spending.predictions.estimated_month_end_spend}")
```

---

## 🔒 Security Best Practices

1. **Never hardcode API keys**
   ```python
   # ❌ BAD
   client = RingezClient(api_key="sk_live_abc123")
   
   # ✅ GOOD
   client = RingezClient(api_key=os.getenv('RINGEZ_API_KEY'))
   ```

2. **Always verify webhook signatures**
   ```python
   def verify_webhook(payload, signature, secret):
       expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
       return hmac.compare_digest(signature, expected)
   ```

3. **Use HTTPS for webhooks**
   ```
   ✅ https://your-domain.com/webhooks
   ❌ http://your-domain.com/webhooks
   ```

4. **Validate phone numbers**
   ```python
   import phonenumbers
   
   def validate_number(number):
       try:
           parsed = phonenumbers.parse(number)
           return phonenumbers.is_valid_number(parsed)
       except:
           return False
   ```

---

## 🐛 Troubleshooting

### Issue: Call fails immediately
```python
# Check balance
balance = client.wallet.balance(session_id=session.id)
if balance.minutes < 1:
    print("❌ Insufficient balance")
    # Add credits...

# Validate number
validation = client.numbers.validate(phone_number="+14155551234")
if not validation.is_callable:
    print(f"❌ Number not callable: {validation.reason}")
```

### Issue: Transcription not working
```python
# Check transcription status
transcript = client.transcripts.get(call_id)
if transcript.status == "failed":
    print(f"❌ Transcription failed: {transcript.error}")

# Ensure transcription was enabled
call = client.calls.initiate({
    "session_id": session.id,
    "to_number": "+14155551234",
    "call_settings": {
        "transcribe": True  # ← Make sure this is True
    }
})
```

### Issue: Webhook not receiving events
```python
# Verify webhook is active
webhooks = client.webhooks.list(session_id=session.id)
for wh in webhooks:
    print(f"Webhook: {wh.webhook_id}, Status: {wh.status}")
    if wh.status != "active":
        print(f"⚠️  Webhook is {wh.status}")

# Check webhook delivery stats
stats = client.webhooks.get_stats(webhook_id="wh_abc123")
print(f"Success rate: {stats.successful_deliveries / stats.total_attempts * 100}%")
```

---

## 📚 Next Steps

1. **Read Full API Documentation**: https://docs.ringez.com/api
2. **Explore Example Projects**: https://github.com/ringez/examples
3. **Join Developer Community**: https://discord.gg/ringez
4. **Check Status Page**: https://status.ringez.com

---

## 💬 Get Help

- **Documentation**: https://docs.ringez.com
- **Email Support**: developers@ringez.com
- **Discord**: https://discord.gg/ringez
- **GitHub Issues**: https://github.com/ringez/sdk/issues

---

## 🎉 You're Ready!

You now have everything you need to integrate Ringez into your AI agent. Start building amazing voice-powered applications!

**Happy Calling! 📞**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adisahani",
  "slug": "phone-calling",
  "displayName": "phone calling",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1770662152815,
    "commit": "https://github.com/openclaw/skills/commit/d422c6504bd914e6754b4aed841305ed0083e2ef"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1770609197834,
      "commit": "https://github.com/openclaw/skills/commit/bd84ee5bbd38a90b9081afcb0f33876e9839bf64"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770474457907,
      "commit": "https://github.com/openclaw/skills/commit/f7d02797c13b21a34a8555b40024b1b0f34cd049"
    }
  ]
}
```

### openapi.json

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "Ringez Phone Calling API",
    "description": "Make affordable international phone calls to 200+ countries. No subscriptions, no hidden fees — just pay for the minutes you use.",
    "version": "1.0.7",
    "contact": {
      "email": "support@ringez.com"
    }
  },
  "servers": [
    {
      "url": "https://ringez-api.vercel.app/api/v1",
      "description": "Production API"
    }
  ],
  "paths": {
    "/auth/check-email": {
      "post": {
        "operationId": "checkEmail",
        "summary": "Check if email is registered",
        "description": "Check if an email address already has an account. Returns 'new_user' or 'existing_user' to determine next steps.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "email": {
                    "type": "string",
                    "format": "email",
                    "example": "user@example.com"
                  }
                },
                "required": ["email"]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Email status retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "user_status": {
                      "type": "string",
                      "enum": ["new_user", "existing_user"],
                      "description": "Whether this email is new or already registered"
                    }
                  }
                }
              }
            }
          }
        }
      }
    },
    "/auth/send-otp": {
      "post": {
        "operationId": "sendOtp",
        "summary": "Send OTP to email",
        "description": "Send a one-time password to the email address for verification.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "email": {
                    "type": "string",
                    "format": "email",
                    "example": "user@example.com"
                  }
                },
                "required": ["email"]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "OTP sent successfully"
          }
        }
      }
    },
    "/auth/verify-otp": {
      "post": {
        "operationId": "verifyOtp",
        "summary": "Verify OTP and create account",
        "description": "Verify the OTP code and create a new account. Returns a session_id that must be included in all subsequent requests.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "email": {
                    "type": "string",
                    "format": "email",
                    "example": "user@example.com"
                  },
                  "otp": {
                    "type": "string",
                    "description": "6-digit OTP code",
                    "example": "123456"
                  }
                },
                "required": ["email", "otp"]
              }
            }
          }
        },
        "responses": {
          "201": {
            "description": "Account created successfully with 5 free minutes",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "session_id": {
                      "type": "string",
                      "description": "Session ID to include in X-Session-ID header for all requests",
                      "example": "sess_abc123xyz"
                    },
                    "user": {
                      "type": "object",
                      "properties": {
                        "email": {"type": "string"},
                        "balance_minutes": {"type": "number", "example": 5}
                      }
                    }
                  }
                }
              }
            }
          }
        }
      }
    },
    "/auth/login": {
      "post": {
        "operationId": "login",
        "summary": "Login with email and password",
        "description": "Authenticate an existing user with their email and password.",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "email": {
                    "type": "string",
                    "format": "email"
                  },
                  "password": {
                    "type": "string",
                    "format": "password"
                  }
                },
                "required": ["email", "password"]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Login successful",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "status": {"type": "string", "example": "logged_in"},
                    "session_id": {"type": "string"},
                    "user": {"type": "object"}
                  }
                }
              }
            }
          }
        }
      }
    },
    "/auth/me": {
      "get": {
        "operationId": "getBalance",
        "summary": "Get user balance and profile",
        "description": "Check your current minute balance and account details.",
        "parameters": [
          {
            "name": "X-Session-ID",
            "in": "header",
            "required": true,
            "schema": {"type": "string"},
            "description": "Session ID from login or verify-otp"
          }
        ],
        "responses": {
          "200": {
            "description": "Balance retrieved successfully",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "balance_minutes": {
                      "type": "number",
                      "description": "Available calling minutes",
                      "example": 15
                    },
                    "balance_usd": {
                      "type": "number",
                      "description": "Equivalent USD value",
                      "example": 1.875
                    },
                    "email": {"type": "string"}
                  }
                }
              }
            }
          }
        }
      }
    },
    "/calls/initiate": {
      "post": {
        "operationId": "initiateCall",
        "summary": "Make a phone call",
        "description": "Initiate a phone call to any international number. Use idempotency_key to prevent duplicate calls from network retries or double-clicks.",
        "parameters": [
          {
            "name": "X-Session-ID",
            "in": "header",
            "required": true,
            "schema": {"type": "string"},
            "description": "Your session ID from authentication"
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "properties": {
                  "to_number": {
                    "type": "string",
                    "description": "Destination phone number with country code (E.164 format)",
                    "example": "+919876543210"
                  },
                  "mode": {
                    "type": "string",
                    "enum": ["bridge", "direct"],
                    "description": "bridge: your phone rings first | direct: calls destination directly",
                    "default": "bridge"
                  },
                  "idempotency_key": {
                    "type": "string",
                    "description": "Unique key to prevent duplicate calls within 5 minutes. Format: <session_id>_<timestamp>_<random>",
                    "example": "sess_abc123_1700000000000_xyz789"
                  }
                },
                "required": ["to_number"]
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Call initiated or duplicate detected",
            "content": {
              "application/json": {
                "schema": {
                  "oneOf": [
                    {
                      "type": "object",
                      "description": "New call created",
                      "properties": {
                        "call_id": {"type": "string"},
                        "status": {"type": "string", "example": "initiated"},
                        "mode": {"type": "string", "enum": ["bridge", "direct"]},
                        "to_number": {"type": "string"},
                        "from_number": {"type": "string"},
                        "twilio_call_sid": {"type": "string"}
                      }
                    },
                    {
                      "type": "object",
                      "description": "Duplicate call detected (same idempotency_key within 5 minutes)",
                      "properties": {
                        "alreadyInitiated": {"type": "boolean", "example": true},
                        "callSid": {"type": "string"}
                      }
                    }
                  ]
                }
              }
            }
          }
        }
      }
    },
    "/calls/{call_id}": {
      "get": {
        "operationId": "getCallStatus",
        "summary": "Get call status and details",
        "description": "Check the current status, duration, and cost of a call.",
        "parameters": [
          {
            "name": "call_id",
            "in": "path",
            "required": true,
            "schema": {"type": "string"},
            "description": "Call ID from initiate response"
          },
          {
            "name": "X-Session-ID",
            "in": "header",
            "required": true,
            "schema": {"type": "string"}
          }
        ],
        "responses": {
          "200": {
            "description": "Call details retrieved",
            "content": {
              "application/json": {
                "schema": {
                  "type": "object",
                  "properties": {
                    "call_id": {"type": "string"},
                    "status": {"type": "string", "enum": ["initiated", "ringing", "in-progress", "completed", "failed"]},
                    "duration": {"type": "number", "description": "Call duration in seconds"},
                    "estimated_cost": {
                      "type": "object",
                      "properties": {
                        "minutes": {"type": "number"},
                        "amount": {"type": "number"},
                        "currency": {"type": "string"}
                      }
                    }
                  }
                }
              }
            }
          }
        }
      },
      "delete": {
        "operationId": "endCall",
        "summary": "End a call",
        "description": "Hang up an ongoing call before it completes naturally.",
        "parameters": [
          {
            "name": "call_id",
            "in": "path",
            "required": true,
            "schema": {"type": "string"}
          },
          {
            "name": "X-Session-ID",
            "in": "header",
            "required": true,
            "schema": {"type": "string"}
          }
        ],
        "responses": {
          "200": {
            "description": "Call ended successfully"
          }
        }
      }
    },
    "/calls": {
      "get": {
        "operationId": "getCallHistory",
        "summary": "Get call history",
        "description": "Retrieve paginated list of past calls.",
        "parameters": [
          {
            "name": "X-Session-ID",
            "in": "header",
            "required": true,
            "schema": {"type": "string"}
          },
          {
            "name": "limit",
            "in": "query",
            "schema": {"type": "integer", "default": 10},
            "description": "Number of calls to return"
          },
          {
            "name": "offset",
            "in": "query",
            "schema": {"type": "integer", "default": 0},
            "description": "Pagination offset"
          }
        ],
        "responses": {
          "200": {
            "description": "Call history retrieved"
          }
        }
      }
    }
  }
}
```

