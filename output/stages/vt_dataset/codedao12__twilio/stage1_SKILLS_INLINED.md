---
name: twilio
description: OpenClaw skill for Twilio APIs: Messaging, WhatsApp, Voice, Conversations, Verify, plus Studio, Lookup, Proxy, Sync, TaskRouter, and Segment/Engage.
---

# Twilio API Skill (Advanced)

## Purpose
Provide a production-oriented guide for Twilio API workflows across messaging and communications channels using direct HTTPS requests.

## Best fit
- You need SMS/MMS, WhatsApp, Voice, or Verify flows.
- You want reliable webhook handling and operational guardrails.
- You prefer direct HTTP requests rather than SDKs.

## Not a fit
- You require a full SDK or complex multi-service orchestration.
- You need advanced campaign management across multiple ESPs.

## Quick orientation
- Read `references/twilio-api-overview.md` for core surfaces and base endpoints.
- Read `references/twilio-auth-and-webhooks.md` for auth and webhook validation.
- Read `references/twilio-messaging-sms-mms.md` for SMS/MMS workflows.
- Read `references/twilio-whatsapp.md` for WhatsApp messaging specifics.
- Read `references/twilio-voice.md` for call/IVR basics.
- Read `references/twilio-conversations.md` for omni-channel threads.
- Read `references/twilio-verify.md` for OTP/verification flows.
- Read `references/twilio-sendgrid.md` for email sending.
- Read `references/twilio-studio.md` for low-code flow orchestration.
- Read `references/twilio-lookup.md` for phone intelligence.
- Read `references/twilio-proxy.md` for masked communications.
- Read `references/twilio-sync.md` for real-time state.
- Read `references/twilio-taskrouter.md` for routing and queues.
- Read `references/twilio-segment-engage.md` for CDP and audience activation.

## Required inputs
- Account SID and Auth Token (or API Key/Secret).
- Sender identity (phone number, messaging service, WhatsApp sender).
- Webhook URLs for callbacks.
- Compliance constraints (opt-in, regional regulations).

## Expected output
- A clear workflow plan, method checklist, and operational guardrails.

## Operational notes
- Validate webhook signatures on every inbound request.
- Keep outbound rate limits in mind and retry safely.
- Store secrets in a vault and rotate regularly.

## Security notes
- Never log credentials.
- Use least-privilege API keys where possible.

## [Additional Markdown]

### references/twilio-api-overview.md

# Twilio API Overview

## 1) Base URL
- Twilio REST API base: `https://api.twilio.com/2010-04-01`
- Served over HTTPS only.

## 2) Authentication
- HTTP Basic auth with API Key + Secret (recommended for production).
- Account SID + Auth Token can be used for local testing.

## 3) Core surfaces (common)
- Messaging (SMS/MMS, WhatsApp via Messaging API)
- Voice (Calls API)
- Conversations (omni-channel threads)
- Verify (OTP/verification)
- SendGrid (email, separate API domain)

### references/twilio-auth-and-webhooks.md

# Auth and Webhook Validation

## 1) REST authentication
- Use HTTP Basic auth with API Key + Secret.
- Account SID + Auth Token is acceptable for local testing.

## 2) Webhook validation (Twilio requests)
- Validate the `X-Twilio-Signature` header.
- The signature is computed from the request URL and parameters using your Auth Token.
- For JSON webhooks, use `bodySHA256` with the body payload.
- Prefer Twilio helper libraries for validation to avoid mistakes.

## 3) Operational guidance
- Always validate webhook signatures before processing.
- Log minimal identifiers only.

### references/twilio-conversations.md

# Conversations API

## 1) Base URL
- `https://conversations.twilio.com/v1`

## 2) Purpose
- Manage omni-channel conversations across SMS, WhatsApp, and chat channels.

## 3) Core objects
- Conversations, Participants, Messages.

### references/twilio-lookup.md

# Lookup API

## 1) What it is
- Phone number intelligence (formatting, line type, carrier, and other metadata).

## 2) Use cases
- Validate numbers before sending messages.
- Reduce delivery failures and fraud.

## 3) Operational guidance
- Minimize stored PII.
- Cache results briefly; re-validate for critical flows.
- Follow regional privacy regulations.

### references/twilio-messaging-sms-mms.md

# Messaging (SMS/MMS)

## 1) Send a message
- Endpoint: `POST /2010-04-01/Accounts/{AccountSid}/Messages.json`
- Required fields:
  - `To`
  - `From` or `MessagingServiceSid`
- Content fields:
  - `Body` (text)
  - `MediaUrl` (for MMS)
  - `ContentSid` (template/content API)

## 2) Receive callbacks
- Status callbacks are sent to your webhook URL.
- Inbound messages can be delivered to your webhook URL.

## 3) Safety
- Enforce opt-in and regional compliance.
- Throttle outbound sends if you receive 429s.

### references/twilio-proxy.md

# Proxy

## 1) What it is
- Masked communication between parties using proxy phone numbers.

## 2) Core concepts
- Sessions, Participants, and Proxy Numbers.
- TTL to expire sessions automatically.

## 3) Operational guidance
- Use Proxy to protect user phone numbers.
- Log minimal metadata for compliance.
- Expire sessions aggressively when no longer needed.

### references/twilio-segment-engage.md

# Segment / Engage (Twilio)

## 1) What it is
- Segment is a customer data platform (CDP).
- Engage is Twilio's audience/activation layer built on Segment.

## 2) Use cases
- Unify customer data from multiple sources.
- Trigger downstream messaging or analytics workflows.

## 3) Operational guidance
- Keep a clean identity resolution strategy.
- Follow privacy and consent requirements.
- Avoid sending PII unless strictly required.

### references/twilio-sendgrid.md

# SendGrid (Email)

## 1) Base URL
- `https://api.sendgrid.com`

## 2) Auth
- Use a SendGrid API key in the `Authorization: Bearer` header.

## 3) Mail Send
- Endpoint: `POST /v3/mail/send`
- Use this for transactional email sending.

### references/twilio-studio.md

# Studio (Flow Builder)

## 1) What it is
- A visual flow builder for messaging and voice workflows.
- Useful for rapid prototyping and low-code orchestration.

## 2) Core concepts
- Flows, Widgets, and Executions.
- Triggered by inbound messages, voice calls, or REST requests.

## 3) Operational guidance
- Use Studio for simple branching and data capture.
- For complex logic, offload to a backend and call Studio via REST.
- Version and test flows before production rollout.

### references/twilio-sync.md

# Sync

## 1) What it is
- Real-time state synchronization for applications.

## 2) Core primitives
- Documents, Lists, and Maps.

## 3) Use cases
- Presence, shared state, lightweight coordination.

## 4) Operational guidance
- Keep payloads small and short-lived.
- Treat Sync as transient state, not a system of record.

### references/twilio-taskrouter.md

# TaskRouter

## 1) What it is
- Task-based routing for contact center workloads.

## 2) Core concepts
- Tasks, Workers, Queues, Workflows.

## 3) Use cases
- Support queues, SLA routing, skills-based assignment.

## 4) Operational guidance
- Keep routing logic simple and observable.
- Use webhooks for task lifecycle events.

### references/twilio-verify.md

# Verify API

## 1) Base URL
- `https://verify.twilio.com/v2`

## 2) Channels (common)
- SMS, Voice, WhatsApp, Email, and TOTP.

## 3) Typical flow
- Create a Verify Service.
- Send a verification to the user.
- Check the verification code.

### references/twilio-voice.md

# Voice (Calls API)

## 1) Create a call
- Endpoint: `POST /2010-04-01/Accounts/{AccountSid}/Calls.json`
- Required fields typically include `To`, `From`, and `Url` (TwiML instructions).

## 2) Call control
- Update or hang up via the Call resource.
- Use status callbacks for call lifecycle events.

## 3) Rate limits
- Calls are subject to CPS limits; plan concurrency accordingly.

### references/twilio-whatsapp.md

# WhatsApp (Twilio Messaging API)

## 1) Address format
- Use the `whatsapp:` prefix with E.164 numbers.
  - Example: `whatsapp:+14155551234`

## 2) Enablement
- WhatsApp must be enabled for your Twilio sender before production use.

## 3) Sending
- Use the Messaging API endpoint (Messages resource).
- Common fields: `To`, `From`, `Body`, `MediaUrl`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codedao12",
  "slug": "twilio",
  "displayName": "Twilio",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770627514331,
    "commit": "https://github.com/openclaw/skills/commit/8065ad2b6bbf88922b12012a8799b3a9759c6937"
  },
  "history": []
}
```

