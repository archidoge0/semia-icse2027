---
name: adaptivetest
description: Adaptive testing engine with IRT/CAT, AI question generation, and personalized learning recommendations
version: 1.0.0
author: woodstocksoftware
metadata:
  openclaw:
    requires:
      env:
        - ADAPTIVETEST_API_KEY
      bins:
        - curl
    capabilities:
      - adaptive-testing
      - question-generation
      - learning-recommendations
      - item-calibration
      - student-management
      - results-analytics
    base_url: https://adaptivetest-platform-production.up.railway.app/api
    tags:
      - education
      - assessment
      - irt
      - cat
      - psychometrics
      - ai
---

# AdaptiveTest

Production-grade adaptive testing API. Uses Item Response Theory (IRT 2PL/3PL) with Computerized Adaptive Testing (CAT) to deliver precise ability estimates in fewer questions. Includes AI-powered question generation and personalized learning recommendations.

## When to Use This Skill

Use AdaptiveTest when the user needs to:
- Create or manage assessments and tests
- Run adaptive testing sessions that select questions based on student ability
- Generate assessment questions by topic, difficulty, or academic standard
- Get personalized learning recommendations for students
- Calibrate test items using IRT parameter estimation
- Manage students, classes, and enrollments
- Analyze test results and track student mastery

## Authentication

All requests require the `X-API-Key` header:

```
X-API-Key: ${ADAPTIVETEST_API_KEY}
```

Base URL: `https://adaptivetest-platform-production.up.railway.app/api`

## Core Workflows

### 1. Create and Administer an Adaptive Test

```
POST /tests              -- Create a test (set cat_enabled: true)
POST /tests/{id}/items   -- Add items to the test
POST /tests/{id}/sessions -- Start an adaptive session for a student
GET  /sessions/{id}/next-item -- Get the next CAT-selected item
POST /sessions/{id}/responses -- Submit student response
GET  /sessions/{id}/results   -- Get ability estimate and results
```

The CAT engine selects items using maximum Fisher information. Ability is estimated after each response using IRT 2PL or 3PL models. Sessions terminate when the standard error drops below threshold or max items are reached.

### 2. Generate Questions with AI

```
POST /gen-q -- Generate questions by topic, difficulty, and standard
```

Request body:
```json
{
  "topic": "Quadratic equations",
  "difficulty": "medium",
  "count": 5,
  "standard": "CCSS.MATH.CONTENT.HSA.REI.B.4",
  "format": "multiple_choice"
}
```

Returns QTI 3.0-compatible items with stems, distractors, and rationales. Generation takes ~7 seconds.

### 3. Get Learning Recommendations

```
POST /recs -- Get personalized learning recommendations for a student
```

Request body:
```json
{
  "student_id": "student-uuid",
  "subject": "Mathematics",
  "include_resources": true
}
```

Returns a personalized learning plan based on the student's ability profile and assessment history. Generation takes ~25 seconds.

### 4. Calibrate Test Items

```
POST /tests/{id}/calibrate -- Run IRT calibration on collected response data
```

Requires sufficient response data (minimum 30 responses per item recommended). Returns IRT parameters: difficulty (b), discrimination (a), and guessing (c) for 3PL.

### 5. Manage Students and Classes

```
POST /students           -- Create a student
GET  /students           -- List students
POST /classes            -- Create a class
POST /classes/{id}/enroll -- Enroll students in a class
```

OneRoster 1.2 compatible for SIS integration.

### 6. View Results and Analytics

```
GET /sessions/{id}/results       -- Detailed session results with ability estimate
GET /students/{id}/history       -- Assessment history for a student
GET /tests/{id}/analytics        -- Item-level analytics for a test
```

## Rate Limits

Rate limits depend on your API key tier. Check `X-RateLimit-Remaining` header on each response.

## Error Handling

All errors return JSON with a `detail` field:
```json
{"detail": "Human-readable error message"}
```

Common status codes: 400 (validation), 401 (auth), 403 (limit exceeded), 404 (not found), 429 (rate limited).

## Reference Documentation

For detailed endpoint specifications, request/response shapes, and IRT/CAT concepts, see the `references/` directory:
- `references/api-endpoints.md` -- Full endpoint reference
- `references/adaptive-testing.md` -- IRT and CAT concepts
- `references/calibration.md` -- Item calibration guide

## [Additional Markdown]

### BUILD-BRIEF.md

# Build Brief: AdaptiveTest Skill

> Generated from `specs/` on 2026-02-24. Two target repos, two implementation phases.

This project has **three deliverables** across **two repos**:

| Deliverable | Target Repo | Branch Policy | Scope |
|-------------|-------------|---------------|-------|
| API key management module (`src/apikeys/`) | `adaptivetest-platform` | Tier 1 -- PR required | Large |
| `/developers` landing page | `adaptivetest-marketing` | Tier 1 -- PR required | Medium |
| SKILL.md + references/ | This repo (done) | Non-production | Done |

**Implementation order:** Platform first (backend creates the API keys system), then Marketing (landing page needs working Stripe + key retrieval endpoints).

---

## Brief 1: Platform -- API Key Management Module

### Context

You are working on `adaptivetest-platform` at `/Users/james/projects/adaptivetest-platform`. Read `CLAUDE.md` for full context.

This brief adds a new `src/apikeys/` module that enables external developers to authenticate via API keys (in addition to existing Clerk JWT auth). Keys are provisioned via Stripe webhooks and tracked for usage/billing.

### Branch

**Tier 1 -- PR required.** Create a feature branch:
```
git checkout -b feature/api-key-management
```

### Spec Files to Read (in order)

1. `/Users/james/projects/adaptivetest-skill/specs/REQUIREMENTS.md` -- tiers, purchase flow, key format, security
2. `/Users/james/projects/adaptivetest-skill/specs/DATA-MODEL.md` -- tables, endpoints, auth middleware, schemas

### Implementation Steps

#### Step 1: Create Module Structure

**Source:** DATA-MODEL.md > New Module

```
src/apikeys/
  __init__.py
  models.py
  schemas.py
  service.py
  auth.py
  routes.py
  stripe_webhooks.py
```

#### Step 2: Database Models + Migration

**Source:** DATA-MODEL.md > Database Schema

Create three models following existing platform conventions:

**`APIKeyTier` enum** (separate from existing `Tier`):
- `TRIAL`, `PRO`, `ENTERPRISE`

**`APIKey` table:**
- `key_hash` (String(64), unique, indexed) -- SHA-256 of full key
- `key_prefix` (String(12)) -- first 12 chars for display
- `tier` (Enum APIKeyTier)
- `user_email` (String(255), indexed)
- `stripe_customer_id`, `stripe_subscription_id` (indexed)
- Denormalized limits: `monthly_api_limit`, `monthly_ai_limit`, `rate_limit_per_min`
- Lifecycle: `is_test_key`, `expires_at`, `revoked_at`, `last_used_at`
- Standard `created_at`, `updated_at`

**`APIKeyUsage` table:**
- Per-request log: `key_id` (FK), `endpoint`, `method`, `status_code`, `response_time_ms`, `is_ai_call`
- Index on `(key_id, created_at)`

**`APIKeyMonthlyUsage` table:**
- Monthly rollup: `key_id` (FK), `month` (String(7), "2026-02"), `api_call_count`, `ai_call_count`
- Unique constraint on `(key_id, month)` -- enables upsert pattern

**Conventions to match:**
- `UUID(as_uuid=False)` PKs with `default=lambda: str(uuid4())`
- `DateTime(timezone=True)` for all timestamps
- `Mapped[...]` / `mapped_column(...)` syntax
- Single Alembic migration

#### Step 3: Pydantic Schemas

**Source:** DATA-MODEL.md > Pydantic Schemas

- `APIKeyCreate` -- email, tier, optional name
- `APIKeyUpdate` -- partial update for limits/tier
- `APIKeyResponse` -- all fields except plaintext key
- `APIKeyCreatedResponse(APIKeyResponse)` -- includes `api_key` (plaintext, shown once)
- `APIKeyListResponse` -- paginated list
- `APIKeyUsageResponse` -- current month + history
- `APIKeyFromSessionResponse` -- for success page retrieval

All with `class Config: from_attributes = True`.

#### Step 4: Service Layer

**Source:** REQUIREMENTS.md > API Key Management

Key generation:
```python
import secrets, hashlib
prefix = "at_live_"  # or "at_test_"
random_part = secrets.token_urlsafe(32)
full_key = prefix + random_part  # 51 chars total
key_hash = hashlib.sha256(full_key.encode()).hexdigest()
key_prefix = full_key[:12]
```

Service functions:
- `provision_key(email, tier, stripe_ids)` -- generate, hash, store, return plaintext once
- `revoke_key(key_id)` -- set `revoked_at`
- `revoke_keys_for_subscription(subscription_id)` -- bulk revoke
- `update_keys_for_subscription(subscription_id, tier, limits)` -- tier upgrade
- `validate_key(key_hash)` -- lookup, check revoked/expired/limits
- `track_usage(key_id, endpoint, method, status_code, response_time_ms, is_ai)` -- insert log + upsert monthly rollup
- `get_usage_stats(key_id)` -- current month + history

Audit logging: call `log_event()` for all key mutations (provision, revoke, tier change).

#### Step 5: Auth Middleware

**Source:** DATA-MODEL.md > Auth Middleware

Create `get_api_key_user()`:
1. Extract `X-API-Key` header
2. Validate prefix format (`at_live_` or `at_test_`)
3. SHA-256 hash -> lookup by hash
4. Check `revoked_at IS NULL`
5. Check `expires_at > now()` for trial keys
6. Check monthly usage against limits
7. Check per-minute rate limit
8. Update `last_used_at`
9. Return `AuthenticatedAPIKeyUser(key_id, tier, email, limits)`

Create `get_any_authenticated_user()`:
- Try `X-API-Key` header first -> `get_api_key_user()`
- Fall back to `Authorization` header -> existing `get_current_user()`
- Neither -> 401

**Rate limit headers** on every API-key-authenticated response:
- `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`

#### Step 6: Admin Routes

**Source:** DATA-MODEL.md > Admin Key Management

| Method | Path | Auth |
|--------|------|------|
| `POST` | `/api/keys` | JWT (admin) |
| `GET` | `/api/keys` | JWT (admin) |
| `GET` | `/api/keys/{id}` | JWT (admin) |
| `DELETE` | `/api/keys/{id}` | JWT (admin) |
| `GET` | `/api/keys/{id}/usage` | JWT (admin) |
| `GET` | `/api/keys/from-session` | None (session_id) |

The `/from-session` endpoint is callable once per session_id. After retrieval, plaintext is cleared.

#### Step 7: Stripe Webhook Handler

**Source:** REQUIREMENTS.md > Webhook Events, DATA-MODEL.md > Webhook Endpoint

Route: `POST /api/webhooks/stripe-apikeys`

1. Verify Stripe signature using `STRIPE_WEBHOOK_SECRET_APIKEYS` env var
2. Handle events:
   - `checkout.session.completed` -> provision TRIAL key (100 API/10 AI, 10 req/min, 7-day expiry)
   - `customer.subscription.updated` -> upgrade to PRO (10K API/1K AI, 60 req/min, no expiry) when trial converts
   - `customer.subscription.deleted` -> revoke all keys for subscription
3. Idempotent: check if key exists for subscription before provisioning
4. Return 200 for handled events, 400 for signature failures

#### Step 8: Mount Routes in main.py

**Source:** DATA-MODEL.md > Router Registration

```python
from src.apikeys.routes import router as apikeys_router
from src.apikeys.stripe_webhooks import router as apikeys_webhook_router

app.include_router(apikeys_router, prefix="/api/keys", tags=["API Keys"], dependencies=[Depends(require_admin)])
app.include_router(apikeys_webhook_router, prefix="/api/webhooks", tags=["Webhooks"])
```

#### Step 9: Enable Dual Auth on Existing Endpoints

**Source:** DATA-MODEL.md > Endpoint Auth Matrix

Update these existing routers to use `get_any_authenticated_user()` instead of `get_current_user()`:
- `/api/tests/*`
- `/api/sessions/*`
- `/api/students/*`
- `/api/classes/*`
- `/api/gen-q`
- `/api/recs`

Leave these on JWT-only: `/api/oneroster/*`, `/api/lti/*`, `/api/qti/*`, `/api/audit/*`

For API-key-authenticated requests to AI endpoints (`/api/gen-q`, `/api/recs`), count the call against the key's AI call limit.

#### Step 10: Usage Tracking Middleware

**Source:** DATA-MODEL.md > Usage Tracking Middleware

For every request authenticated by API key:
1. Log to `api_key_usage` table (endpoint, method, status_code, response_time_ms, is_ai_call)
2. Upsert `api_key_monthly_usage` rollup using `ON CONFLICT DO UPDATE`
3. Track `is_ai_call = True` for `/api/gen-q` and `/api/recs`

#### Step 11: Tests

**Source:** REQUIREMENTS.md > Testing Requirements

Target: 80%+ coverage on `src/apikeys/`

**Unit tests:**
- Key generation (format, prefix, uniqueness)
- Key hashing (SHA-256 consistency)
- Tier limit checking (each boundary)
- Rate limit checking
- Key validation (valid, expired, revoked, malformed)

**Integration tests:**
- Stripe webhook processing (mock events)
- Key provisioning end-to-end
- Key revocation -> auth rejected
- Dual auth (API key accepted, JWT accepted, neither rejected)
- Usage tracking (request -> log -> rollup)

**Edge cases:**
- Duplicate webhook delivery (idempotent)
- Expired trial key rejection
- Exact limit boundaries
- Subscription deleted with active keys

### Key Values from Specs

**Tier limits:**
| | TRIAL | PRO | ENTERPRISE |
|---|---|---|---|
| API calls/mo | 100 | 10,000 | Unlimited |
| AI calls/mo | 10 | 1,000 | Unlimited |
| Rate limit | 10/min | 60/min | Custom |
| Keys | 1 | 5 | Unlimited |
| Expiry | 7 days | None | None |

**Key format:** `at_live_` + `secrets.token_urlsafe(32)` = 51 chars total
**Key storage:** SHA-256 hash, prefix first 12 chars
**AI endpoints:** `/api/gen-q`, `/api/recs`

### Environment Variables (new)

```
STRIPE_WEBHOOK_SECRET_APIKEYS -- separate from existing billing webhook
STRIPE_PRICE_ID_PRO -- Stripe price ID for $49/mo
```

### Acceptance Criteria

- [ ] Alembic migration creates 3 tables cleanly (up and down)
- [ ] API key generation produces correct format (`at_live_` + 43 chars)
- [ ] Keys stored as SHA-256 hash only (no plaintext in DB)
- [ ] `X-API-Key` auth works on assessment/session/student/class/AI endpoints
- [ ] Clerk JWT auth continues to work on all endpoints
- [ ] `get_any_authenticated_user()` accepts either auth method
- [ ] Stripe webhook provisions key on `checkout.session.completed`
- [ ] Stripe webhook upgrades tier on subscription activation
- [ ] Stripe webhook revokes keys on subscription deletion
- [ ] Duplicate webhook delivery is idempotent
- [ ] Rate limit headers present on all API-key-authenticated responses
- [ ] Monthly usage limits enforced (403 when exceeded)
- [ ] Per-minute rate limits enforced (429 when exceeded)
- [ ] Trial keys rejected after expiration (403)
- [ ] Revoked keys rejected (401)
- [ ] Admin CRUD endpoints require JWT admin role
- [ ] `/api/keys/from-session` works once per session_id
- [ ] AI calls tracked separately in monthly usage
- [ ] All key mutations logged via `log_event()`
- [ ] Tests pass, 80%+ coverage on `src/apikeys/`
- [ ] Lint clean (ruff)

### Warnings

- **Match existing patterns exactly** -- read `src/billing/models.py` and `src/oneroster/auth.py` before writing models/auth
- Do NOT use Fernet encryption for keys -- SHA-256 hash only (keys are random, never need decryption)
- Keep `APIKeyTier` enum separate from existing `Tier` enum (different domains)
- The webhook endpoint path is `/api/webhooks/stripe-apikeys` (not the existing `/api/webhooks/stripe`)
- Use a **separate** webhook secret env var (`STRIPE_WEBHOOK_SECRET_APIKEYS`)
- Single Alembic migration for all 3 tables

---

## Brief 2: Marketing -- `/developers` Landing Page

### Context

You are working on `adaptivetest-marketing` at `/Users/james/projects/adaptivetest-marketing`. Read `CLAUDE.md` for full context.

This brief adds a `/developers` landing page that showcases the AdaptiveTest API to developers and handles Stripe checkout for API key subscriptions.

### Branch

**Tier 1 -- PR required.** Create a feature branch:
```
git checkout -b feature/developers-landing-page
```

### Spec Files to Read (in order)

1. `/Users/james/projects/adaptivetest-skill/specs/DESIGN-SYSTEM.md` -- colors, typography, component patterns
2. `/Users/james/projects/adaptivetest-skill/specs/CONTENT.md` -- all copy
3. `/Users/james/projects/adaptivetest-skill/specs/PAGES.md` -- page structure
4. `/Users/james/projects/adaptivetest-skill/specs/SITE-ARCHITECTURE.md` -- routes, SEO, Stripe integration

### Implementation Steps

#### Step 1: New Components

**Source:** DESIGN-SYSTEM.md > Component Patterns, PAGES.md > Component Dependencies

Build 4 new components (check if PricingCard already exists):

**`CodeBlock.tsx`** -- Terminal-style code display:
- Container: `bg-gray-900 rounded-2xl overflow-hidden shadow-xl`
- Header: `bg-gray-800 px-6 py-3` with traffic light dots + language label
- Body: `font-mono text-sm text-gray-300 leading-relaxed`
- Syntax colors: strings `text-green-400`, keywords `text-purple-400`, functions `text-blue-400`, comments `text-gray-400`

**`StepCard.tsx`** -- Numbered step:
- Number circle: `w-12 h-12 rounded-full bg-indigo-600 text-white font-bold`
- Title: `text-xl font-semibold text-gray-900`
- Description: `text-gray-600`

**`FAQAccordion.tsx`** -- Expandable Q&A:
- Container: `max-w-3xl mx-auto divide-y divide-gray-200`
- Question: `text-lg font-semibold text-gray-900` with ChevronDown icon
- Accordion mode: one open at a time, first item open by default

**`PricingCard.tsx`** (if not existing):
- Container: `bg-white rounded-2xl overflow-hidden shadow-lg border border-gray-200`
- Popular variant: `ring-2 ring-indigo-600 md:scale-105` with indigo badge
- Full-width CTA button

#### Step 2: Update Navbar + Footer

**Source:** DESIGN-SYSTEM.md > Navbar Updates, Footer Updates

Add "Developers" link:
- Navbar: position after existing links, before CTA buttons. Style: `text-gray-600 hover:text-indigo-600 transition`
- Footer: add to Product or Resources column. Style: `text-gray-400 hover:text-white transition`
- Include in mobile menu

#### Step 3: Build `/developers` Page

**Source:** PAGES.md > Developers Page, CONTENT.md > Landing Page Copy

Create `src/app/developers/page.tsx` with 7 sections in order:

**Section 1 -- Hero:**
- Gradient: `bg-gradient-to-br from-indigo-600 via-purple-600 to-indigo-800`
- Label: "For Developers" (`text-indigo-200 text-sm font-semibold tracking-wider uppercase`)
- Headline: "Add Adaptive Testing to Any Application"
- Subtitle: "Production-grade IRT/CAT engine..."
- CTAs: "Start Free Trial" (primary) + "View Documentation" (ghost -> `#capabilities`)

**Section 2 -- Capabilities Grid:** (white bg, `id="capabilities"`)
- "What You Can Build" heading
- 3-column grid with 6 Feature Cards
- Icons: Brain, Sparkles, GraduationCap, BarChart3, Users, LineChart (from lucide-react)
- Icon colors: see CONTENT.md capability table (map to indigo/purple/green/orange)

**Section 3 -- Code Example:** (gray-50 bg)
- Two-column: text left, CodeBlock right
- "Simple to Integrate" heading
- 4 bullet points with Check icons
- Python code block from CONTENT.md

**Section 4 -- How It Works:** (white bg)
- "From ClawHub to Production in Minutes"
- 4 StepCards in 2x2 grid
- Steps: Sign Up, Install the Skill, Configure, Build

**Section 5 -- Pricing:** (gray-50 bg)
- "Simple, Predictable Pricing"
- 3 PricingCards: Free Trial, Pro (popular), Enterprise
- Pro card: `ring-2 ring-indigo-600 md:scale-105`
- CTAs: Free Trial + Subscribe -> Stripe Checkout, Enterprise -> mailto

**Section 6 -- FAQ:** (white bg)
- "Frequently Asked Questions"
- 6 Q&A items in FAQAccordion
- All copy from CONTENT.md > FAQ Section

**Section 7 -- Bottom CTA:** (indigo gradient)
- "Ready to Build?"
- Same CTA pair as hero

#### Step 4: SEO Metadata

**Source:** SITE-ARCHITECTURE.md > SEO Metadata

Add exact metadata export to page:
```tsx
export const metadata: Metadata = {
  title: "Developers - AdaptiveTest",
  description: "Add adaptive testing to any application...",
  openGraph: { ... },
  twitter: { ... },
};
```

#### Step 5: Stripe Checkout Integration

**Source:** SITE-ARCHITECTURE.md > Stripe Checkout Integration

Create `src/app/api/create-checkout-session/route.ts`:
- POST handler that creates a Stripe Checkout session
- Mode: `subscription`
- Trial: 7 days (`subscription_data.trial_period_days: 7`)
- Success URL: `/developers?session_id={CHECKOUT_SESSION_ID}`
- Cancel URL: `/developers`

Wire the "Start Free Trial" and "Subscribe" buttons to call this endpoint and redirect.

#### Step 6: Success Page State

**Source:** SITE-ARCHITECTURE.md > Success Page Behavior

When `?session_id=` query param is present:
1. Call `GET {ADAPTIVETEST_API_URL}/api/keys/from-session?session_id=<id>`
2. Display the API key in a copy-able code block
3. Show "Key shown once -- copy it now" warning
4. Show next steps: install skill, configure env var

This requires a client component section. The rest of the page can remain server-rendered.

#### Step 7: Sitemap Update

**Source:** SITE-ARCHITECTURE.md > Sitemap Update

Add `/developers` to sitemap with priority 0.8.

### Key Values from Specs

**Colors:**
- Primary: `#4F46E5` / `indigo-600`
- Gradient: `from-indigo-600 via-purple-600 to-indigo-800`
- Backgrounds: white, `#F9FAFB` / `gray-50` (alternating)
- Text: `#111827` / `gray-900` (headings), `#4B5563` / `gray-600` (body)

**Typography:**
- Font: Inter via `next/font/google`
- H1: `text-5xl md:text-6xl font-bold`
- H2: `text-4xl md:text-5xl font-bold`
- Body: `text-base`

**Layout:**
- Container: `max-w-7xl mx-auto px-4 sm:px-6 lg:px-8`
- Section spacing: `py-20`
- Grid gaps: `gap-8` (standard), `gap-12` (two-column split)

**Lucide icons:** Brain, Sparkles, GraduationCap, BarChart3, Users, LineChart, Check, ChevronDown

### Environment Variables (new)

```
STRIPE_SECRET_KEY -- for creating Checkout sessions
NEXT_PUBLIC_SITE_URL -- https://adaptivetest.io
NEXT_PUBLIC_STRIPE_PRICE_ID_PRO -- Stripe price ID
NEXT_PUBLIC_ADAPTIVETEST_API_URL -- platform API URL
```

### Acceptance Criteria

- [ ] `/developers` page renders with all 7 sections
- [ ] All copy matches CONTENT.md exactly (no invented text)
- [ ] All colors match DESIGN-SYSTEM.md hex values
- [ ] Font is Inter (not Geist)
- [ ] Capabilities grid: 3 columns on desktop, 2 on tablet, 1 on mobile
- [ ] Code block has syntax highlighting with correct colors
- [ ] FAQ accordion: one item open at a time, first open by default
- [ ] Pricing cards: Pro card is visually prominent (ring + scale)
- [ ] "Start Free Trial" / "Subscribe" buttons redirect to Stripe Checkout
- [ ] Success page displays API key when `session_id` is present
- [ ] "Developers" link appears in navbar and footer
- [ ] SEO metadata matches SITE-ARCHITECTURE.md exactly
- [ ] `/developers` appears in sitemap
- [ ] All buttons have focus, active, and disabled states
- [ ] `prefers-reduced-motion` respected (no forced animations)
- [ ] Page renders correctly on mobile (375px+)
- [ ] Lighthouse: Performance >= 90, Accessibility >= 95
- [ ] No CSP violations (Stripe redirect, not embedded)

### Warnings

- **Do NOT use Geist font** -- the marketing site uses Inter
- **Do NOT add Framer Motion** -- the existing site uses CSS transitions only
- **Do NOT embed Stripe.js** -- use hosted Checkout redirect (full page navigation)
- All copy comes from `specs/CONTENT.md` -- do not invent marketing text
- Match existing marketing site patterns for navbar, footer, section spacing
- The success page key retrieval only works after Brief 1 (platform) is deployed

---

## Implementation Order

```
Brief 1: Platform (API key module)     -- must be first
  └─> Deploy to Railway
      └─> Create Stripe product/price
          └─> Brief 2: Marketing (landing page)
              └─> Deploy to Vercel
                  └─> Brief 3: ClawHub submission (2-5 day review)
```

Brief 1 blocks Brief 2 because the landing page needs:
- Working Stripe webhook endpoint (to provision keys)
- Working `/api/keys/from-session` endpoint (for success page)
- Stripe product/price IDs (for checkout session creation)

---

## Brief 3: ClawHub Submission

### Prerequisites
- Platform deployed with API key module (Brief 1)
- Marketing site deployed with `/developers` page (Brief 2)
- ClawHub CLI installed: `npm i -g clawhub`
- Authenticated: `clawhub login` (GitHub OAuth)

### Submission Command
```bash
cd /Users/james/projects/adaptivetest-skill
clawhub publish . --slug adaptivetest --version 1.0.0 --changelog "Initial release: adaptive testing with IRT/CAT, AI question generation, learning recommendations"
```

### Review Process
- Initial review: 2-5 business days
- VirusTotal automated scan + human review
- Permission justification required: `ADAPTIVETEST_API_KEY` is needed to authenticate API requests (skill is a wrapper around a paid SaaS API)
- Future updates go through expedited review

### Files Published to ClawHub
These become **publicly visible** on ClawHub (repo stays private):
- `SKILL.md` + `clawhub.json` + `CHANGELOG.md`
- `references/` (API docs, IRT concepts, calibration guide)

### Screenshots Needed
Before submission, capture screenshots for the ClawHub listing:
- [ ] Code example showing adaptive test session
- [ ] API response with ability estimate
- [ ] Landing page hero section
<!-- TODO: Create these after marketing site is live -->

---

## Resolved TODOs

All 8 TODOs resolved (2026-02-24):

| # | Question | Decision |
|---|----------|----------|
| 1 | Annual pricing discount? | $490/yr (2 months free) |
| 2 | Email delivery for API keys? | Show once on success page only, no email |
| 3 | `invoice.payment_failed` handling? | 7-day grace period, revoke after Stripe retries exhaust |
| 4 | Stripe API route vs Payment Link? | Option A: API route (needed for session_id flow) |
| 5 | Anomaly detection? | Simple threshold: 80% monthly limit + 5x daily spike |
| 6 | Alerting mechanism? | Audit log only for v1, Slack/email is v2 |
| 7 | Dual auth endpoint matrix? | Confirmed as spec'd |
| 8 | ClawHub submission format? | `clawhub` CLI + `clawhub.json` manifest, 2-5 day review |

### CHANGELOG.md

# Changelog

## 1.0.0 (2026-02-24)

Initial release.

- Adaptive testing with IRT 2PL/3PL and CAT item selection
- AI question generation by topic, difficulty, and academic standard
- Personalized learning recommendations
- Item calibration with CTT pre-screening and DIF analysis
- Student and class management (OneRoster 1.2 compatible)
- Results and analytics with real-time ability estimates

### CLAUDE.md

# CLAUDE.md -- AdaptiveTest Skill

> **Purpose:** Spec-only repo for the AdaptiveTest OpenClaw skill. Contains the skill file, API reference docs, and specs for backend/marketing work in other repos.
> **Owner:** James Williams - Woodstock Software LLC
> **GitHub Org:** https://github.com/woodstocksoftware

---

## What This Repo Contains

1. **SKILL.md** -- The OpenClaw skill file published to ClawHub
2. **references/** -- Detailed API docs and guides injected as skill context
3. **specs/** -- Specs for work in other repos:
   - `CONTENT.md` -- Product copy for ClawHub listing and landing page
   - `REQUIREMENTS.md` -- Usage tiers, purchase flow, API key management
   - `DATA-MODEL.md` -- New `src/apikeys/` module for `adaptivetest-platform`
   - `DESIGN-SYSTEM.md` -- Design tokens for `/developers` landing page
   - `PAGES.md` -- `/developers` page structure for `adaptivetest-marketing`
   - `SITE-ARCHITECTURE.md` -- Route and config changes for marketing site

## What This Repo Does NOT Contain

No application code. No tests. No CI. This is a spec and skill distribution repo.

---

## Cross-Repo Dependencies

| Repo | What It Builds From These Specs |
|------|------|
| `adaptivetest-platform` | `specs/DATA-MODEL.md` -- new `src/apikeys/` module, Stripe webhooks, dual auth middleware |
| `adaptivetest-marketing` | `specs/DESIGN-SYSTEM.md`, `specs/PAGES.md`, `specs/SITE-ARCHITECTURE.md` -- new `/developers` landing page |

---

## Branching Policy

Non-production repo. Direct to main.

---

## Content Rules

- Say "FERPA-aligned" not "FERPA compliant"
- No SOC 2 claims
- "AdaptiveTest" one word, capital A and T
- Developer-facing tone: technical, direct, no marketing fluff in API docs
- Marketing-facing tone: professional, capability-focused on landing page

### references/adaptive-testing.md

# Adaptive Testing Concepts

> Background on Item Response Theory (IRT) and Computerized Adaptive Testing (CAT) for AI agents using the AdaptiveTest API.

---

## Item Response Theory (IRT)

IRT is a psychometric framework that models the probability of a correct response as a function of the person's ability and the item's characteristics.

### Models

**2PL (Two-Parameter Logistic):**
```
P(correct | theta, a, b) = 1 / (1 + exp(-a * (theta - b)))
```
- `theta` -- person ability (typically -3 to +3)
- `a` -- discrimination (how well the item differentiates ability levels, typically 0.5 to 2.5)
- `b` -- difficulty (the ability level at which P(correct) = 0.5, typically -3 to +3)

**3PL (Three-Parameter Logistic):**
```
P(correct | theta, a, b, c) = c + (1 - c) / (1 + exp(-a * (theta - b)))
```
- `c` -- guessing/pseudo-chance parameter (lower asymptote, typically 0.1 to 0.35 for 4-option MC)

### Key Concepts

**Ability (theta):** A latent trait score on a standardized scale. Mean = 0, SD = 1. A theta of 1.5 means the person is 1.5 standard deviations above average.

**Item Information:** How much an item contributes to measurement precision at a given ability level. Items are most informative when their difficulty matches the examinee's ability.

**Standard Error (SE):** Precision of the ability estimate. Lower SE = more precise. SE decreases as more items are administered. Typical stopping threshold: SE < 0.3.

**Test Information Function (TIF):** Sum of all item information functions. Shows where on the ability scale the test measures most precisely.

---

## Computerized Adaptive Testing (CAT)

CAT dynamically selects items based on the examinee's estimated ability, maximizing measurement precision with fewer items.

### How CAT Works

1. **Initialize:** Start with prior ability estimate (theta = 0, SE = 1.0)
2. **Select item:** Choose the item with maximum information at current theta estimate
3. **Administer item:** Present the selected item to the examinee
4. **Score response:** Record correct/incorrect
5. **Update estimate:** Recalculate theta and SE using all responses so far (EAP or MLE)
6. **Check stopping rule:** If SE < threshold OR max items reached, stop. Otherwise, go to step 2.

### Stopping Rules

AdaptiveTest supports these stopping conditions (whichever triggers first):
- **SE threshold:** SE < 0.3 (configurable per test)
- **Maximum items:** Reached `max_items` count
- **Minimum items:** At least 5 items administered before SE check

### Advantages Over Fixed-Form Tests

- **40-60% fewer items** for equivalent measurement precision
- **Precise at all ability levels** (not just the middle of the distribution)
- **Each student gets a unique test** tailored to their level
- **Faster:** Students finish sooner because irrelevant items are skipped
- **More engaging:** Items are appropriately challenging, reducing frustration and boredom

### Item Pool Requirements

For effective CAT:
- Minimum 3x the max session length in items (e.g., 60 items for 20-item sessions)
- Items should span the full difficulty range (-3 to +3)
- High discrimination items (a > 1.0) are preferred
- Items need calibrated IRT parameters (see `references/calibration.md`)

---

## Mastery Levels

AdaptiveTest maps theta to mastery levels:

| Theta Range | Mastery Level | Description |
|-------------|---------------|-------------|
| theta < -1.0 | Below Basic | Significant gaps in understanding |
| -1.0 <= theta < 0.0 | Basic | Partial understanding, needs support |
| 0.0 <= theta < 1.0 | Proficient | Meets grade-level expectations |
| theta >= 1.0 | Advanced | Exceeds expectations |

---

## Practical Guidance for AI Agents

### When to Use Adaptive Testing
- Placement tests (where is this student?)
- Diagnostic assessments (what does this student know?)
- Progress monitoring (how is this student growing?)
- Any scenario where measurement precision matters more than content coverage

### When NOT to Use Adaptive Testing
- Content mastery checklists (student must see all items)
- Practice quizzes (where the goal is exposure, not measurement)
- Tests with very few items (< 10 items, CAT adds little value)

### Setting Up a Good Adaptive Test
1. Create a large, well-calibrated item pool (see calibration guide)
2. Enable CAT: `cat_enabled: true`
3. Set appropriate max items (15-30 is typical)
4. Use 3PL model for multiple-choice items (accounts for guessing)
5. Monitor item usage statistics to prevent overexposure

### references/api-endpoints.md

# AdaptiveTest API -- Endpoint Reference

> Complete endpoint reference for the AdaptiveTest API. All endpoints require `X-API-Key` header unless noted.

**Base URL:** `https://adaptivetest-platform-production.up.railway.app/api`

---

## Tests

### Create Test
```
POST /tests
```
```json
// Request
{
  "name": "Algebra Readiness Assessment",
  "subject": "Mathematics",
  "description": "Measures algebra readiness for incoming students",
  "max_items": 20,
  "duration_minutes": 45,
  "cat_enabled": true,
  "passing_score": 70.0,
  "irt_model": "3PL"
}

// Response (201)
{
  "id": "uuid",
  "name": "Algebra Readiness Assessment",
  "subject": "Mathematics",
  "description": "Measures algebra readiness for incoming students",
  "max_items": 20,
  "duration_minutes": 45,
  "cat_enabled": true,
  "passing_score": 70.0,
  "irt_model": "3PL",
  "item_count": 0,
  "created_at": "2026-02-24T00:00:00Z"
}
```

### List Tests
```
GET /tests
```
Query params: `page` (default 1), `page_size` (default 50), `subject` (filter)

### Get Test
```
GET /tests/{test_id}
```

### Update Test
```
PATCH /tests/{test_id}
```
Partial update. Only include fields to change.

### Delete Test
```
DELETE /tests/{test_id}
```

---

## Test Items

### Add Item to Test
```
POST /tests/{test_id}/items
```
```json
// Request
{
  "stem": "Solve for x: 2x + 5 = 13",
  "item_type": "multiple_choice",
  "options": [
    {"label": "A", "text": "x = 3", "is_correct": false},
    {"label": "B", "text": "x = 4", "is_correct": true},
    {"label": "C", "text": "x = 5", "is_correct": false},
    {"label": "D", "text": "x = 6", "is_correct": false}
  ],
  "difficulty": 0.5,
  "discrimination": 1.2,
  "guessing": 0.25,
  "standard": "CCSS.MATH.CONTENT.6.EE.B.7",
  "topic": "Linear equations"
}

// Response (201)
{
  "id": "uuid",
  "test_id": "uuid",
  "stem": "Solve for x: 2x + 5 = 13",
  "item_type": "multiple_choice",
  "options": [...],
  "difficulty": 0.5,
  "discrimination": 1.2,
  "guessing": 0.25,
  "standard": "CCSS.MATH.CONTENT.6.EE.B.7",
  "topic": "Linear equations",
  "created_at": "2026-02-24T00:00:00Z"
}
```

### List Items for Test
```
GET /tests/{test_id}/items
```

### Bulk Add Items
```
POST /tests/{test_id}/items/bulk
```
```json
// Request
{
  "items": [
    { "stem": "...", "item_type": "multiple_choice", "options": [...] },
    { "stem": "...", "item_type": "multiple_choice", "options": [...] }
  ]
}
```

---

## Adaptive Sessions

### Start Session
```
POST /tests/{test_id}/sessions
```
```json
// Request
{
  "student_id": "uuid"
}

// Response (201)
{
  "id": "uuid",
  "test_id": "uuid",
  "student_id": "uuid",
  "status": "in_progress",
  "ability_estimate": 0.0,
  "standard_error": 1.0,
  "items_administered": 0,
  "started_at": "2026-02-24T12:00:00Z"
}
```

### Get Next Item (CAT Selection)
```
GET /sessions/{session_id}/next-item
```
```json
// Response (200)
{
  "item_id": "uuid",
  "stem": "Solve for x: 2x + 5 = 13",
  "item_type": "multiple_choice",
  "options": [
    {"label": "A", "text": "x = 3"},
    {"label": "B", "text": "x = 4"},
    {"label": "C", "text": "x = 5"},
    {"label": "D", "text": "x = 6"}
  ],
  "item_number": 1,
  "total_items": 20
}
```

Returns `200` with next item, or `204` if session is complete (stopping rule met).

### Submit Response
```
POST /sessions/{session_id}/responses
```
```json
// Request
{
  "item_id": "uuid",
  "response": "B",
  "response_time_ms": 15000
}

// Response (200)
{
  "correct": true,
  "ability_estimate": 0.45,
  "standard_error": 0.62,
  "items_remaining": 19,
  "session_complete": false
}
```

### Get Session Results
```
GET /sessions/{session_id}/results
```
```json
// Response (200)
{
  "session_id": "uuid",
  "student_id": "uuid",
  "test_id": "uuid",
  "status": "completed",
  "ability_estimate": 1.23,
  "standard_error": 0.31,
  "items_administered": 12,
  "items_correct": 8,
  "percent_correct": 66.7,
  "duration_seconds": 480,
  "mastery_level": "proficient",
  "item_responses": [
    {
      "item_id": "uuid",
      "response": "B",
      "correct": true,
      "response_time_ms": 15000,
      "ability_after": 0.45,
      "information": 1.82
    }
  ],
  "completed_at": "2026-02-24T12:08:00Z"
}
```

---

## AI Question Generation

### Generate Questions
```
POST /gen-q
```
```json
// Request
{
  "topic": "Quadratic equations",
  "difficulty": "medium",
  "count": 5,
  "standard": "CCSS.MATH.CONTENT.HSA.REI.B.4",
  "format": "multiple_choice",
  "grade_level": "9-10",
  "include_rationale": true
}

// Response (200) -- ~7 seconds
{
  "items": [
    {
      "stem": "Which of the following is a solution to x^2 - 5x + 6 = 0?",
      "item_type": "multiple_choice",
      "options": [
        {"label": "A", "text": "x = 1", "is_correct": false},
        {"label": "B", "text": "x = 2", "is_correct": true},
        {"label": "C", "text": "x = 4", "is_correct": false},
        {"label": "D", "text": "x = 6", "is_correct": false}
      ],
      "difficulty": "medium",
      "standard": "CCSS.MATH.CONTENT.HSA.REI.B.4",
      "rationale": "Factor: (x-2)(x-3) = 0, so x = 2 or x = 3. Option B is correct.",
      "distractor_rationales": {
        "A": "Common error: confusing with linear equation",
        "C": "Common error: adding roots instead of factoring",
        "D": "Common error: multiplying coefficients"
      }
    }
  ],
  "generation_time_ms": 6800,
  "model": "claude-haiku"
}
```

**Counts as an AI call** toward monthly AI call limit.

---

## AI Learning Recommendations

### Get Recommendations
```
POST /recs
```
```json
// Request
{
  "student_id": "uuid",
  "subject": "Mathematics",
  "include_resources": true,
  "focus_areas": ["algebra", "geometry"]
}

// Response (200) -- ~25 seconds
{
  "student_id": "uuid",
  "overall_ability": 0.85,
  "mastery_summary": {
    "algebra": {"ability": 1.2, "mastery": "proficient"},
    "geometry": {"ability": 0.3, "mastery": "developing"},
    "statistics": {"ability": 0.9, "mastery": "proficient"}
  },
  "recommendations": [
    {
      "priority": 1,
      "area": "Geometry - Triangle Properties",
      "current_level": "developing",
      "target_level": "proficient",
      "actions": [
        "Review triangle congruence criteria (SSS, SAS, ASA, AAS)",
        "Practice with proof-based problems involving corresponding parts",
        "Work through geometric constructions to build spatial reasoning"
      ],
      "resources": [
        {"title": "Triangle Congruence Review", "type": "practice_set", "url": null}
      ],
      "estimated_sessions": 3
    }
  ],
  "generation_time_ms": 24500,
  "model": "claude-sonnet"
}
```

**Counts as an AI call** toward monthly AI call limit.

---

## Students

### Create Student
```
POST /students
```
```json
// Request
{
  "first_name": "Alex",
  "last_name": "Johnson",
  "email": "alex.johnson@school.edu",
  "grade_level": "10"
}

// Response (201)
{
  "id": "uuid",
  "first_name": "Alex",
  "last_name": "Johnson",
  "email": "alex.johnson@school.edu",
  "grade_level": "10",
  "created_at": "2026-02-24T00:00:00Z"
}
```

### List Students
```
GET /students
```
Query params: `page`, `page_size`, `search` (name/email)

### Get Student
```
GET /students/{student_id}
```

### Get Student Assessment History
```
GET /students/{student_id}/history
```

---

## Classes

### Create Class
```
POST /classes
```
```json
// Request
{
  "name": "Algebra I - Period 3",
  "subject": "Mathematics",
  "grade_level": "9"
}
```

### Enroll Students
```
POST /classes/{class_id}/enroll
```
```json
// Request
{
  "student_ids": ["uuid-1", "uuid-2", "uuid-3"]
}
```

### List Classes
```
GET /classes
```

---

## Item Calibration

### Run Calibration
```
POST /tests/{test_id}/calibrate
```
```json
// Request
{
  "model": "3PL",
  "min_responses": 30
}

// Response (200)
{
  "test_id": "uuid",
  "model": "3PL",
  "total_responses": 450,
  "items_calibrated": 20,
  "items_excluded": 2,
  "results": [
    {
      "item_id": "uuid",
      "difficulty": 0.52,
      "discrimination": 1.35,
      "guessing": 0.22,
      "fit_statistic": 0.98,
      "dif_flags": []
    }
  ],
  "reliability": 0.89,
  "calibrated_at": "2026-02-24T00:00:00Z"
}
```

Requires at least 30 responses per item. Items with fewer responses are excluded. See `references/calibration.md` for IRT calibration concepts.

---

## Error Responses

All errors follow this format:
```json
{
  "detail": "Human-readable error message"
}
```

| Status | Meaning | Example |
|--------|---------|---------|
| 400 | Validation error | `{"detail": "count must be between 1 and 20"}` |
| 401 | Auth failure | `{"detail": "Invalid API key"}` |
| 403 | Limit exceeded | `{"detail": "Monthly API call limit exceeded"}` |
| 404 | Not found | `{"detail": "Test not found"}` |
| 429 | Rate limited | `{"detail": "Rate limit exceeded"}` + `Retry-After` header |
| 500 | Server error | `{"detail": "Internal server error"}` |

### references/calibration.md

# Item Calibration Guide

> How to calibrate test items for IRT parameter estimation. Use this when building or refining an item pool for adaptive testing.

---

## Overview

Item calibration estimates IRT parameters (difficulty, discrimination, guessing) from student response data. Calibrated items are required for CAT to work effectively. Without calibration, the adaptive algorithm cannot select optimal items.

---

## Prerequisites

Before calibrating:
- Minimum **30 responses per item** (50+ recommended for stable estimates)
- Responses from a **diverse ability range** (not all high-performers or all low-performers)
- Items administered as part of a **fixed-form test** initially (not adaptive -- you need unbiased response data)
- Response data in the platform (administered via AdaptiveTest sessions with `cat_enabled: false`)

---

## Calibration Process

### Step 1: Classical Test Theory (CTT) Pre-Screening

Before running IRT calibration, screen items using CTT:

| Metric | Acceptable Range | Action if Out of Range |
|--------|-----------------|----------------------|
| Item difficulty (p-value) | 0.20 -- 0.80 | Remove: too easy or too hard |
| Point-biserial correlation | > 0.20 | Remove: doesn't discriminate |
| Distractor analysis | All distractors chosen by at least 5% | Revise unused distractors |

Items failing CTT screening should be revised or removed before IRT calibration.

### Step 2: IRT Parameter Estimation

Run calibration via the API:
```
POST /tests/{test_id}/calibrate
{
  "model": "3PL",
  "min_responses": 30
}
```

The platform estimates parameters using marginal maximum likelihood (MML):

| Parameter | Symbol | Typical Range | Interpretation |
|-----------|--------|--------------|----------------|
| Difficulty | b | -3.0 to +3.0 | Ability level where P(correct) = 0.5 (for 2PL) |
| Discrimination | a | 0.5 to 2.5 | Slope of the item characteristic curve at b |
| Guessing | c | 0.0 to 0.35 | Lower asymptote (probability of correct by guessing) |

### Step 3: Quality Checks

After calibration, review these indicators:

**Item Fit:**
- Fit statistic close to 1.0 indicates good model fit
- Items with fit > 1.3 or < 0.7 may not fit the IRT model well
- Consider revising or removing poor-fitting items

**Parameter Reasonableness:**
- Discrimination < 0.5: item doesn't distinguish ability levels well
- Discrimination > 3.0: possibly over-fitting, verify with more data
- Guessing > 0.35: too much guessing, revise distractors
- Difficulty outside -3 to +3: extreme, may have insufficient data at that ability level

**Reliability:**
- Overall test reliability > 0.80 is acceptable
- > 0.90 is good for high-stakes assessments
- Low reliability means the test needs more items or better-discriminating items

### Step 4: Differential Item Functioning (DIF)

DIF analysis checks whether items function differently for subgroups (e.g., gender, language, ethnicity) after controlling for ability.

- Items flagged for DIF should be reviewed by content experts
- Not all DIF is bias -- some differences reflect real ability differences
- Flag items with moderate-to-large DIF for human review

---

## Calibration Workflow

```
1. Create test with cat_enabled: false
2. Add items (set initial difficulty estimates if available)
3. Administer fixed-form to 50+ students
4. Run POST /tests/{id}/calibrate
5. Review calibration results
6. Remove or revise poor items
7. Re-calibrate if items were changed
8. Enable CAT: PATCH /tests/{id} { "cat_enabled": true }
9. Monitor item exposure and performance over time
10. Re-calibrate periodically as more data accumulates
```

---

## Common Issues

**"Not enough responses" error:**
Items need at least `min_responses` (default 30) to calibrate. Administer the test to more students.

**All discrimination values near 1.0:**
May indicate insufficient data or homogeneous ability in the sample. Administer to a wider ability range.

**High guessing parameters (c > 0.35):**
Distractors may be obviously wrong. Revise answer options to make distractors more plausible.

**Very high discrimination (a > 3.0):**
Could indicate item-level dependencies (e.g., two items testing the exact same knowledge). Check for item overlap.

---

## Ongoing Maintenance

- **Re-calibrate** after every 200+ new responses for more stable estimates
- **Monitor item exposure** -- items administered >30% of sessions may be overexposed
- **Retire items** that become well-known or leak to students
- **Add new items** regularly to maintain pool diversity
- **Track parameter drift** -- significant changes may indicate curriculum shifts or item compromise

### specs/CONTENT.md

# AdaptiveTest Skill -- Content Spec

> **All copy, taglines, and text content. Landing page and ClawHub listing reference this for exact wording.**

---

## ClawHub Listing

**Name:** AdaptiveTest
**Slug:** `adaptivetest`
**Version:** 1.0.0
**Category:** Education / Assessment
**Tags:** `adaptive-testing`, `irt`, `cat`, `education`, `assessment`, `ai-questions`, `learning-recommendations`, `psychometrics`

**Short Description (140 chars):**
> Adaptive testing engine with IRT/CAT, AI question generation, and personalized learning recommendations.

**Long Description:**
> Production-grade adaptive testing for education and training. Uses Item Response Theory (IRT 2PL/3PL) with Computerized Adaptive Testing (CAT) to deliver precise ability estimates in fewer questions. Includes AI-powered question generation by topic and standard, plus personalized learning recommendation plans. Battle-tested: 3,000+ tests administered, 94.8% audit score.

---

## Landing Page Copy

### Hero Section

**Label:** For Developers
**Headline:** Add Adaptive Testing to Any Application
**Subtitle:** Production-grade IRT/CAT engine, AI question generation, and personalized learning recommendations. One API key, six capabilities.
**Primary CTA:** Start Free Trial
**Secondary CTA:** View Documentation

### Capabilities Section

**Section Headline:** What You Can Build
**Section Subtitle:** Six production-ready capabilities through a single API.

| # | Title | Description | Icon |
|---|-------|-------------|------|
| 1 | Adaptive Testing | IRT 2PL/3PL engine with CAT item selection. Precise ability estimates in 40-60% fewer questions than fixed-form tests. | `Brain` |
| 2 | AI Question Generation | Generate assessment items by topic, difficulty, and academic standard. Claude-powered with QTI 3.0 export. | `Sparkles` |
| 3 | Learning Recommendations | Personalized learning plans based on student ability profiles. AI-generated with actionable next steps. | `GraduationCap` |
| 4 | Item Calibration | Estimate IRT parameters from response data. Classical Test Theory pre-screening, DIF analysis, model fit statistics. | `BarChart3` |
| 5 | Student & Class Management | CRUD for students, classes, and enrollments. OneRoster 1.2 compatible for SIS integration. | `Users` |
| 6 | Results & Analytics | Real-time ability estimates, mastery tracking, item-level analytics, and assessment history. | `LineChart` |

### Code Example Section

**Headline:** Simple to Integrate
**Subtitle:** Start an adaptive test session in three API calls.

```python
import httpx

BASE = "https://adaptivetest-platform-production.up.railway.app/api"
HEADERS = {"X-API-Key": "at_live_your_key_here"}

# 1. Create a test
test = httpx.post(f"{BASE}/tests", headers=HEADERS, json={
    "name": "Algebra Readiness",
    "subject": "Mathematics",
    "max_items": 20,
    "cat_enabled": True
}).json()

# 2. Start an adaptive session
session = httpx.post(
    f"{BASE}/tests/{test['id']}/sessions",
    headers=HEADERS,
    json={"student_id": "student-123"}
).json()

# 3. Get the first item (CAT-selected)
item = httpx.get(
    f"{BASE}/sessions/{session['id']}/next-item",
    headers=HEADERS
).json()
```

### How It Works Section

**Headline:** From ClawHub to Production in Minutes

| Step | Title | Description |
|------|-------|-------------|
| 1 | Sign Up | Create a free account and get your API key instantly. 7-day trial with 100 API calls. |
| 2 | Install the Skill | Add the AdaptiveTest skill to your OpenClaw workspace. Your agent learns the full API. |
| 3 | Configure | Set your `ADAPTIVETEST_API_KEY` environment variable. The skill handles auth automatically. |
| 4 | Build | Your agent can now create tests, generate questions, run adaptive sessions, and analyze results. |

### Pricing Section

**Headline:** Simple, Predictable Pricing
**Subtitle:** Start free. Scale when you're ready.

| | Free Trial | Pro | Enterprise |
|---|---|---|---|
| **Price** | $0 | $49/mo | Custom |
| **Duration** | 7 days | Monthly or annual | Custom |
| **API calls/mo** | 100 | 10,000 | Unlimited |
| **AI calls/mo** | 10 | 1,000 | Unlimited |
| **API keys** | 1 | 5 | Unlimited |
| **Rate limit** | 10 req/min | 60 req/min | Custom |
| **Support** | Docs only | Email | Dedicated |
| **Annual price** | -- | $490/yr (2 months free) | Custom |
| **CTA** | Start Free Trial | Subscribe | Contact Us |

### FAQ Section

**Headline:** Frequently Asked Questions

| Question | Answer |
|----------|--------|
| What is adaptive testing? | Adaptive testing uses Item Response Theory (IRT) to select questions based on a student's estimated ability. Each question is chosen to maximize information, resulting in precise measurements with 40-60% fewer items than traditional fixed-form tests. |
| What AI models power the question generation? | Question generation uses Claude Haiku for fast, cost-effective item creation. Learning recommendations use Claude Sonnet for deeper pedagogical analysis. Both are accessed through the AdaptiveTest API -- you don't need your own Anthropic API key. |
| Is AdaptiveTest FERPA-aligned? | Yes. AdaptiveTest is designed with FERPA alignment in mind. Student data is encrypted at rest and in transit, access is scoped to API keys, and no student PII is shared with third parties. |
| Can I use the API without OpenClaw? | Yes. The API works with any HTTP client. The OpenClaw skill adds AI-assisted workflow orchestration, but the REST API is fully usable standalone. |
| What happens when my trial ends? | Your API key stops working after 7 days or 100 API calls, whichever comes first. No automatic charges. Subscribe to Pro to continue. |
| Do you support LTI integration? | The AdaptiveTest platform supports LTI 1.3 for direct LMS integration. LTI endpoints are available on Pro and Enterprise tiers. Contact us for LTI setup guidance. |

### Bottom CTA Section

**Headline:** Ready to Build?
**Subtitle:** Get your API key and start building adaptive assessments in minutes.
**Primary CTA:** Start Free Trial
**Secondary CTA:** Read the Docs

---

## API Overview

**Base URL:** `https://adaptivetest-platform-production.up.railway.app/api`
**Auth:** `X-API-Key: at_live_<key>` header on all requests
**Content-Type:** `application/json`
**Response format:** JSON with consistent error shape:
```json
{
  "detail": "Human-readable error message"
}
```

**HTTP status codes:**
- `200` -- Success
- `201` -- Created
- `400` -- Validation error
- `401` -- Missing or invalid API key
- `403` -- Tier limit exceeded (include `X-RateLimit-*` headers)
- `404` -- Resource not found
- `429` -- Rate limit exceeded
- `500` -- Internal server error

**Rate limit headers (all responses):**
- `X-RateLimit-Limit` -- requests per minute for this key's tier
- `X-RateLimit-Remaining` -- requests remaining in current window
- `X-RateLimit-Reset` -- UTC epoch seconds when window resets

---

## Content Rules

- **Tone:** Developer-first. Technical and direct in API docs. Professional and capability-focused on landing page.
- **FERPA:** Always "FERPA-aligned", never "FERPA compliant"
- **SOC 2:** No claims
- **Brand:** "AdaptiveTest" one word, capital A and T
- **Pricing:** Free Trial (7 days), Pro ($49/mo), Enterprise (custom)
- **Quality claims:** "3,000+ tests administered", "94.8% audit score" -- use these exact numbers
- **Avoid:** "revolutionary", "cutting-edge", "state-of-the-art", "best-in-class"
- **Prefer:** "production-grade", "battle-tested", "precise", "efficient"

### specs/DATA-MODEL.md

# AdaptiveTest Skill -- Data Model Spec

> **Database schema, API endpoints, and auth model for the API key management system.**
> **Target repo:** `adaptivetest-platform` -- new `src/apikeys/` module

---

## Patterns Reference

All models follow existing `adaptivetest-platform` conventions:

- SQLAlchemy 2.0 `Mapped[...]` / `mapped_column(...)` syntax
- `UUID(as_uuid=False)` primary keys with `default=lambda: str(uuid4())`
- `DateTime(timezone=True)` for all timestamps
- `String(255)` for names/identifiers, `String(500)` for URLs, `String(50)` for enum-like strings
- Pydantic v2 schemas with `class Config: from_attributes = True`
- Audit logging via `log_event()` for all mutations
- Single Alembic migration per PR

---

## New Module: `src/apikeys/`

```
src/apikeys/
├── __init__.py
├── models.py          # SQLAlchemy models (APIKey, APIKeyUsage, APIKeyMonthlyUsage)
├── schemas.py         # Pydantic request/response schemas
├── service.py         # Business logic (provision, revoke, validate, usage tracking)
├── auth.py            # get_api_key_user() dependency, get_any_authenticated_user()
├── routes.py          # Admin endpoints for key management
└── stripe_webhooks.py # Webhook handler for checkout/subscription events
```

---

## Database Schema

### `api_keys` Table

```python
class APIKeyTier(str, PyEnum):
    """Separate from existing Tier enum -- different domain (external developers vs internal users)."""
    TRIAL = "trial"
    PRO = "pro"
    ENTERPRISE = "enterprise"

class APIKey(Base):
    __tablename__ = "api_keys"

    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid4())
    )
    key_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    key_prefix: Mapped[str] = mapped_column(String(12), nullable=False)
    name: Mapped[str | None] = mapped_column(String(255))
    tier: Mapped[APIKeyTier] = mapped_column(
        Enum(APIKeyTier), default=APIKeyTier.TRIAL, nullable=False
    )
    user_email: Mapped[str] = mapped_column(String(255), nullable=False, index=True)

    # Stripe references
    stripe_customer_id: Mapped[str | None] = mapped_column(String(255))
    stripe_subscription_id: Mapped[str | None] = mapped_column(String(255), index=True)

    # Limits (denormalized from tier for Enterprise overrides)
    monthly_api_limit: Mapped[int] = mapped_column(Integer, default=100, nullable=False)
    monthly_ai_limit: Mapped[int] = mapped_column(Integer, default=10, nullable=False)
    rate_limit_per_min: Mapped[int] = mapped_column(Integer, default=10, nullable=False)

    # Lifecycle
    is_test_key: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    # Relationships
    usage_logs: Mapped[list["APIKeyUsage"]] = relationship(
        back_populates="api_key", cascade="all, delete-orphan"
    )
    monthly_usage: Mapped[list["APIKeyMonthlyUsage"]] = relationship(
        back_populates="api_key", cascade="all, delete-orphan"
    )

    __table_args__ = (
        Index("ix_api_keys_stripe_sub", "stripe_subscription_id"),
        Index("ix_api_keys_email", "user_email"),
    )
```

### `api_key_usage` Table

Per-request tracking. High-volume -- consider retention policy.

```python
class APIKeyUsage(Base):
    __tablename__ = "api_key_usage"

    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid4())
    )
    key_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), ForeignKey("api_keys.id", ondelete="CASCADE"), nullable=False
    )
    endpoint: Mapped[str] = mapped_column(String(255), nullable=False)
    method: Mapped[str] = mapped_column(String(10), nullable=False)
    status_code: Mapped[int] = mapped_column(Integer, nullable=False)
    response_time_ms: Mapped[int] = mapped_column(Integer, nullable=False)
    is_ai_call: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )

    # Relationships
    api_key: Mapped["APIKey"] = relationship(back_populates="usage_logs")

    __table_args__ = (
        Index("ix_api_key_usage_key_created", "key_id", "created_at"),
    )
```

### `api_key_monthly_usage` Table

Rollup for fast limit checks. Mirrors the existing `AIUsageLog` pattern from `src/billing/models.py`.

```python
class APIKeyMonthlyUsage(Base):
    __tablename__ = "api_key_monthly_usage"

    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), primary_key=True, default=lambda: str(uuid4())
    )
    key_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), ForeignKey("api_keys.id", ondelete="CASCADE"), nullable=False
    )
    month: Mapped[str] = mapped_column(String(7), nullable=False)  # "2026-02" format
    api_call_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    ai_call_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    # Relationships
    api_key: Mapped["APIKey"] = relationship(back_populates="monthly_usage")

    __table_args__ = (
        UniqueConstraint("key_id", "month", name="uq_api_key_monthly_usage_key_month"),
        Index("ix_api_key_monthly_key_month", "key_id", "month"),
    )
```

---

## API Endpoints

### Webhook Endpoint (public, Stripe-signed)

| Method | Path | Description | Auth |
|--------|------|-------------|------|
| `POST` | `/api/webhooks/stripe-apikeys` | Handle Stripe events for API key provisioning | Stripe signature |

**Request:** Raw body (Stripe webhook payload)
**Verification:** `stripe.Webhook.construct_event(payload, sig_header, webhook_secret)`

**Handled events:**

`checkout.session.completed`:
```python
# Extract from session
email = session.customer_details.email
customer_id = session.customer
subscription_id = session.subscription

# Provision key
key = generate_api_key(prefix="at_live_")
store_key(
    key_hash=sha256(key),
    key_prefix=key[:12],
    tier=APIKeyTier.TRIAL,  # starts as trial even on paid checkout (7-day trial)
    user_email=email,
    stripe_customer_id=customer_id,
    stripe_subscription_id=subscription_id,
    monthly_api_limit=100,
    monthly_ai_limit=10,
    rate_limit_per_min=10,
    expires_at=now + timedelta(days=7),
)
log_event("api_key.provisioned", key_id=key.id, email=email)

# Return key in checkout session metadata for success page retrieval
# (The success page calls GET /api/keys/from-session?session_id=...)
```

`customer.subscription.updated`:
```python
# Check subscription status
if subscription.status == "active" and previous_attributes.get("status") == "trialing":
    # Trial converted to paid -- upgrade tier
    update_keys_for_subscription(
        subscription_id=subscription.id,
        tier=APIKeyTier.PRO,
        monthly_api_limit=10000,
        monthly_ai_limit=1000,
        rate_limit_per_min=60,
        expires_at=None,  # No expiration for paid subscriptions
    )
    log_event("api_key.tier_upgraded", subscription_id=subscription.id)
```

`customer.subscription.deleted`:
```python
# Revoke all keys for this subscription
revoke_keys_for_subscription(subscription_id=subscription.id)
log_event("api_key.subscription_cancelled", subscription_id=subscription.id)
```

### Key Retrieval (for success page)

| Method | Path | Description | Auth |
|--------|------|-------------|------|
| `GET` | `/api/keys/from-session` | Get API key from Stripe checkout session | None (session_id is secret) |

**Query params:** `session_id` (Stripe checkout session ID)
**Response:**
```json
{
  "api_key": "at_live_abc123...",
  "tier": "trial",
  "expires_at": "2026-03-03T00:00:00Z",
  "limits": {
    "monthly_api_calls": 100,
    "monthly_ai_calls": 10,
    "rate_limit_per_min": 10
  }
}
```

**Security:** This endpoint is only callable once per session_id. After retrieval, the plaintext key is cleared from temporary storage. The session_id itself is a sufficient secret (Stripe session IDs are unguessable).

### Admin Key Management (Clerk JWT, admin role)

| Method | Path | Description | Auth |
|--------|------|-------------|------|
| `POST` | `/api/keys` | Provision a key manually | Clerk JWT (admin) |
| `GET` | `/api/keys` | List all keys (paginated) | Clerk JWT (admin) |
| `GET` | `/api/keys/{id}` | Get key details | Clerk JWT (admin) |
| `DELETE` | `/api/keys/{id}` | Revoke a key | Clerk JWT (admin) |
| `GET` | `/api/keys/{id}/usage` | Get usage stats for a key | Clerk JWT (admin) |

**POST /api/keys** (manual provision):
```json
// Request
{
  "user_email": "dev@example.com",
  "tier": "pro",
  "name": "Dev's production key"
}

// Response (201)
{
  "id": "uuid",
  "api_key": "at_live_abc123...",  // shown once
  "key_prefix": "at_live_abc1",
  "tier": "pro",
  "user_email": "dev@example.com",
  "monthly_api_limit": 10000,
  "monthly_ai_limit": 1000,
  "rate_limit_per_min": 60,
  "created_at": "2026-02-24T00:00:00Z"
}
```

**GET /api/keys** (list):
```json
// Response (200)
{
  "items": [
    {
      "id": "uuid",
      "key_prefix": "at_live_abc1",
      "name": "Dev's production key",
      "tier": "pro",
      "user_email": "dev@example.com",
      "is_test_key": false,
      "monthly_api_limit": 10000,
      "monthly_ai_limit": 1000,
      "rate_limit_per_min": 60,
      "last_used_at": "2026-02-24T12:00:00Z",
      "revoked_at": null,
      "created_at": "2026-02-24T00:00:00Z"
    }
  ],
  "total": 1,
  "page": 1,
  "page_size": 50,
  "has_more": false
}
```

**GET /api/keys/{id}/usage**:
```json
// Response (200)
{
  "key_id": "uuid",
  "key_prefix": "at_live_abc1",
  "current_month": {
    "month": "2026-02",
    "api_call_count": 247,
    "ai_call_count": 12,
    "api_limit": 10000,
    "ai_limit": 1000
  },
  "recent_requests": [
    {
      "endpoint": "/api/tests",
      "method": "POST",
      "status_code": 201,
      "response_time_ms": 45,
      "is_ai_call": false,
      "created_at": "2026-02-24T12:00:00Z"
    }
  ],
  "monthly_history": [
    {"month": "2026-02", "api_calls": 247, "ai_calls": 12},
    {"month": "2026-01", "api_calls": 1823, "ai_calls": 89}
  ]
}
```

---

## Auth Middleware

### New: `get_api_key_user()`

```python
class AuthenticatedAPIKeyUser:
    """Represents a validated API key holder."""

    def __init__(
        self,
        key_id: str,
        tier: APIKeyTier,
        email: str,
        monthly_api_limit: int,
        monthly_ai_limit: int,
        rate_limit_per_min: int,
        is_test_key: bool = False,
    ):
        self.key_id = key_id
        self.tier = tier
        self.email = email
        self.monthly_api_limit = monthly_api_limit
        self.monthly_ai_limit = monthly_ai_limit
        self.rate_limit_per_min = rate_limit_per_min
        self.is_test_key = is_test_key


async def get_api_key_user(
    x_api_key: str | None = Header(None),
    db: AsyncSession = Depends(get_db),
) -> AuthenticatedAPIKeyUser:
    """Validate X-API-Key header and return authenticated API key user."""
    if not x_api_key:
        raise HTTPException(401, detail="Missing X-API-Key header")

    # Validate prefix format
    if not x_api_key.startswith(("at_live_", "at_test_")):
        raise HTTPException(401, detail="Invalid API key format")

    # Hash and lookup
    key_hash = hashlib.sha256(x_api_key.encode()).hexdigest()
    api_key = await db.execute(
        select(APIKey).where(APIKey.key_hash == key_hash)
    )
    api_key = api_key.scalar_one_or_none()

    if not api_key:
        raise HTTPException(401, detail="Invalid API key")
    if api_key.revoked_at:
        raise HTTPException(401, detail="API key has been revoked")
    if api_key.expires_at and api_key.expires_at < datetime.now(UTC):
        raise HTTPException(403, detail="Trial expired. Subscribe at https://adaptivetest.io/developers")

    # Check monthly usage
    # ... (query api_key_monthly_usage for current month)

    # Update last_used_at
    api_key.last_used_at = datetime.now(UTC)
    await db.commit()

    return AuthenticatedAPIKeyUser(
        key_id=api_key.id,
        tier=api_key.tier,
        email=api_key.user_email,
        monthly_api_limit=api_key.monthly_api_limit,
        monthly_ai_limit=api_key.monthly_ai_limit,
        rate_limit_per_min=api_key.rate_limit_per_min,
        is_test_key=api_key.is_test_key,
    )
```

### New: `get_any_authenticated_user()`

```python
async def get_any_authenticated_user(
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> AuthenticatedUser | AuthenticatedAPIKeyUser:
    """Try API key auth first, fall back to Clerk JWT."""
    x_api_key = request.headers.get("X-API-Key")
    if x_api_key:
        return await get_api_key_user(x_api_key=x_api_key, db=db)

    authorization = request.headers.get("Authorization")
    if authorization:
        return await get_current_user(...)  # existing Clerk JWT flow

    raise HTTPException(401, detail="Authentication required. Provide X-API-Key or Authorization header.")
```

### Endpoint Auth Matrix

**Confirmed:** The following matrix is approved. Dual auth endpoints accept both `X-API-Key` and `Authorization: Bearer` headers.

| Endpoint Group | Auth Method | Notes |
|---------------|-------------|-------|
| `/api/tests/*` | API key OR JWT | Core assessment CRUD |
| `/api/sessions/*` | API key OR JWT | Adaptive testing sessions |
| `/api/students/*` | API key OR JWT | Student management |
| `/api/classes/*` | API key OR JWT | Class management |
| `/api/gen-q` | API key OR JWT | AI question generation (counts as AI call) |
| `/api/recs` | API key OR JWT | AI learning recommendations (counts as AI call) |
| `/api/keys/*` | JWT only (admin) | Key management admin endpoints |
| `/api/webhooks/stripe-apikeys` | Stripe signature | Webhook processing |
| `/api/oneroster/*` | JWT only (pro) | OneRoster 1.2 (existing pro gate) |
| `/api/lti/*` | LTI signature | LTI 1.3 (existing) |
| `/api/qti/*` | JWT only (pro) | QTI 3.0 export (existing pro gate) |
| `/api/audit/*` | JWT only (admin) | Audit logs (existing) |

---

## Router Registration

Mount new routes in `src/main.py`:

```python
from src.apikeys.routes import router as apikeys_router
from src.apikeys.stripe_webhooks import router as apikeys_webhook_router

# API key admin routes (JWT admin only)
app.include_router(
    apikeys_router,
    prefix="/api/keys",
    tags=["API Keys"],
    dependencies=[Depends(require_admin)]
)

# Stripe webhook for API key provisioning (no auth dependency -- uses Stripe signature)
app.include_router(
    apikeys_webhook_router,
    prefix="/api/webhooks",
    tags=["Webhooks"]
)
```

For dual-auth endpoints, update existing routers to use `get_any_authenticated_user()` instead of `get_current_user()` where applicable.

---

## Usage Tracking Middleware

Implement as FastAPI middleware or dependency that runs after auth:

```python
async def track_api_key_usage(
    request: Request,
    response: Response,
    user: AuthenticatedAPIKeyUser,
    db: AsyncSession,
):
    """Log API key usage after request completes."""
    is_ai_call = request.url.path in ("/api/gen-q", "/api/recs")

    # Insert raw usage log
    usage = APIKeyUsage(
        key_id=user.key_id,
        endpoint=request.url.path,
        method=request.method,
        status_code=response.status_code,
        response_time_ms=...,  # calculated from request start time
        is_ai_call=is_ai_call,
    )
    db.add(usage)

    # Upsert monthly rollup
    month = datetime.now(UTC).strftime("%Y-%m")
    await db.execute(
        insert(APIKeyMonthlyUsage)
        .values(key_id=user.key_id, month=month, api_call_count=1, ai_call_count=int(is_ai_call))
        .on_conflict_do_update(
            constraint="uq_api_key_monthly_usage_key_month",
            set_={
                "api_call_count": APIKeyMonthlyUsage.api_call_count + 1,
                "ai_call_count": APIKeyMonthlyUsage.ai_call_count + int(is_ai_call),
                "updated_at": datetime.now(UTC),
            }
        )
    )
    await db.commit()
```

---

## Pydantic Schemas

```python
# --- Request schemas ---

class APIKeyCreate(BaseModel):
    user_email: str = Field(..., max_length=255)
    tier: APIKeyTier = APIKeyTier.PRO
    name: str | None = Field(None, max_length=255)

class APIKeyUpdate(BaseModel):
    name: str | None = Field(None, max_length=255)
    tier: APIKeyTier | None = None
    monthly_api_limit: int | None = Field(None, ge=0)
    monthly_ai_limit: int | None = Field(None, ge=0)
    rate_limit_per_min: int | None = Field(None, ge=1)

# --- Response schemas ---

class APIKeyResponse(BaseModel):
    id: str
    key_prefix: str
    name: str | None
    tier: APIKeyTier
    user_email: str
    is_test_key: bool
    monthly_api_limit: int
    monthly_ai_limit: int
    rate_limit_per_min: int
    stripe_customer_id: str | None
    stripe_subscription_id: str | None
    last_used_at: datetime | None
    expires_at: datetime | None
    revoked_at: datetime | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class APIKeyCreatedResponse(APIKeyResponse):
    """Includes plaintext key -- only returned at creation time."""
    api_key: str  # plaintext, shown once

class APIKeyListResponse(BaseModel):
    items: list[APIKeyResponse]
    total: int
    page: int
    page_size: int
    has_more: bool

class MonthlyUsage(BaseModel):
    month: str
    api_call_count: int
    ai_call_count: int

class APIKeyUsageResponse(BaseModel):
    key_id: str
    key_prefix: str
    current_month: MonthlyUsage | None
    monthly_history: list[MonthlyUsage]

class APIKeyFromSessionResponse(BaseModel):
    api_key: str  # plaintext, shown once
    tier: APIKeyTier
    expires_at: datetime | None
    limits: dict  # {monthly_api_calls, monthly_ai_calls, rate_limit_per_min}
```

### specs/DESIGN-SYSTEM.md

# AdaptiveTest Skill -- Design System Spec

> **Source of truth for visual decisions on the `/developers` landing page. Must match the existing adaptivetest-marketing site.**
> **Target repo:** `adaptivetest-marketing`

---

## Color Palette

Match the existing marketing site exactly. Do not introduce new colors.

### Primary
| Name | Hex | Tailwind | Usage |
|------|-----|----------|-------|
| Indigo 600 | `#4F46E5` | `indigo-600` | Primary buttons, links, active states, focus rings |
| Purple 600 | `#9333EA` | `purple-600` | Gradient accent (hero backgrounds) |
| Indigo 800 | `#3730A3` | `indigo-800` | Gradient endpoint (hero backgrounds) |

### Backgrounds
| Name | Hex | Tailwind | Usage |
|------|-----|----------|-------|
| White | `#FFFFFF` | `white` | Primary background, cards |
| Gray 50 | `#F9FAFB` | `gray-50` | Alternating section backgrounds |
| Gray 900 | `#111827` | `gray-900` | Footer background |

### Text
| Name | Hex | Tailwind | Usage |
|------|-----|----------|-------|
| Gray 900 | `#111827` | `gray-900` / `text-gray-900` | Headings, primary text |
| Gray 600 | `#4B5563` | `gray-600` / `text-gray-600` | Body text, descriptions |
| Gray 400 | `#9CA3AF` | `gray-400` / `text-gray-400` | Muted text, footer links default |
| White | `#FFFFFF` | `text-white` | Text on dark/gradient backgrounds |
| Indigo 100 | `#E0E7FF` | `text-indigo-100` | Subtitle text on indigo backgrounds |

### Accent (Feature Icons)
| Color | Background | Icon | Usage |
|-------|-----------|------|-------|
| Indigo | `bg-indigo-100` | `text-indigo-600` | Default capability icon |
| Purple | `bg-purple-100` | `text-purple-600` | AI-related capabilities |
| Green | `bg-green-100` | `text-green-600` | Analytics/results capabilities |
| Orange | `bg-orange-100` | `text-orange-600` | Management capabilities |

### Never Use
- Pure black `#000000` for text -- use `gray-900`
- Custom colors not in this palette
- Opacity-based text colors on white backgrounds

---

## Typography

### Font
**Inter** via `next/font/google` -- matches existing marketing site.

```tsx
import { Inter } from "next/font/google";
const inter = Inter({ subsets: ["latin"] });
```

Applied to `<body>` via `inter.className`. Do NOT use Geist -- the marketing site uses Inter.

### Type Scale

| Element | Tailwind Classes | Usage |
|---------|-----------------|-------|
| H1 (Hero) | `text-5xl md:text-6xl font-bold` | Page hero headline |
| H2 (Section) | `text-4xl md:text-5xl font-bold` | Section headings |
| H3 (Subsection) | `text-3xl font-bold` | Card group headings |
| H4 (Card title) | `text-xl font-semibold` | Feature card titles |
| Body large | `text-xl md:text-2xl` | Hero subtitle, section intros |
| Body | `text-base` | Default paragraph text |
| Body small | `text-sm` | Labels, captions, metadata |
| Code | `font-mono text-sm` | Inline code, code blocks |

---

## Component Patterns

### Hero Section (Gradient)
```
Container: bg-gradient-to-br from-indigo-600 via-purple-600 to-indigo-800 text-white
Padding: py-20 md:py-24
Inner: max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center
```

### Section Container
```
Padding: py-20
Inner: max-w-7xl mx-auto px-4 sm:px-6 lg:px-8
Alternating: white bg, then gray-50, repeating
```

### Primary Button
```
bg-indigo-600 text-white px-8 py-4 rounded-lg font-semibold
hover:bg-indigo-700 focus:ring-2 focus:ring-indigo-600 focus:ring-offset-2
active:bg-indigo-800 disabled:opacity-50 disabled:cursor-not-allowed transition
```

### Secondary Button (on gradient background)
```
bg-white text-indigo-600 px-8 py-4 rounded-xl font-semibold
hover:bg-indigo-100 focus:ring-2 focus:ring-white focus:ring-offset-2 focus:ring-offset-indigo-600
active:bg-indigo-200 disabled:opacity-50 disabled:cursor-not-allowed transition
```

### Ghost Button (on gradient background)
```
border-2 border-white text-white px-8 py-4 rounded-xl font-semibold
hover:bg-white/10 focus:ring-2 focus:ring-white focus:ring-offset-2 focus:ring-offset-indigo-600
active:bg-white/20 disabled:opacity-50 disabled:cursor-not-allowed transition
```

### Outline Button (on white background)
```
border-2 border-indigo-600 text-indigo-600 px-8 py-4 rounded-xl font-semibold
hover:bg-indigo-50 focus:ring-2 focus:ring-indigo-600 focus:ring-offset-2
active:bg-indigo-100 disabled:opacity-50 disabled:cursor-not-allowed transition
```

### Feature Card (Capability Grid)
```
Container: text-center p-6
Icon wrapper: bg-{color}-100 w-16 h-16 rounded-2xl flex items-center justify-center mx-auto mb-4
Icon: w-8 h-8 text-{color}-600
Title: text-xl font-semibold text-gray-900 mb-2
Description: text-gray-600
```

### Pricing Card
```
Container: bg-white rounded-2xl overflow-hidden shadow-lg border border-gray-200
Popular variant: ring-2 ring-indigo-600 md:scale-105
Badge (popular): bg-indigo-600 text-white text-center py-2 text-sm font-semibold
Body: p-8
Price: text-5xl font-bold text-gray-900
Period: text-gray-600
Features: list with Check icon text-indigo-600
CTA: full-width primary button
```

### Code Block (NEW -- not on existing site)
```
Container: bg-gray-900 rounded-2xl overflow-hidden shadow-xl
Header: bg-gray-800 px-6 py-3 flex items-center gap-2
  Dots: flex gap-2 (three 3x3 rounded-full: bg-red-500, bg-yellow-500, bg-green-500)
  Language label: text-gray-400 text-sm ml-auto
Body: p-6 overflow-x-auto
  Code: font-mono text-sm text-gray-300 leading-relaxed
  Comments: text-gray-400
  Strings: text-green-400
  Keywords: text-purple-400
  Functions: text-blue-400
```

### Step Card (How It Works)
```
Container: flex items-start gap-6
Number: w-12 h-12 rounded-full bg-indigo-600 text-white flex items-center justify-center font-bold text-lg flex-shrink-0
Content: flex-1
Title: text-xl font-semibold text-gray-900 mb-2
Description: text-gray-600
```

### FAQ Accordion
```
Container: max-w-3xl mx-auto divide-y divide-gray-200
Item: py-6
Question: text-lg font-semibold text-gray-900 cursor-pointer flex justify-between items-center
  Icon: ChevronDown w-5 h-5 text-gray-400, rotate on open
Answer: text-gray-600 mt-4 (hidden when collapsed)
```

---

## Layout Patterns

### Responsive Container
```
max-w-7xl mx-auto px-4 sm:px-6 lg:px-8
```

### Grid Patterns
| Layout | Classes |
|--------|---------|
| Capabilities (6 items) | `grid md:grid-cols-2 lg:grid-cols-3 gap-8` |
| Pricing (3 tiers) | `grid md:grid-cols-3 gap-8 items-start` |
| How It Works (4 steps) | `grid md:grid-cols-2 gap-8` or vertical stack |
| Code + Description | `grid lg:grid-cols-2 gap-12 items-center` |

### Section Spacing
- Between sections: `py-20`
- Hero: `py-20 md:py-24`
- Within sections (heading to content): `mb-12` or `mb-16`

---

## Navbar Updates

Add "Developers" link to existing navbar. Position: between existing links, before CTA buttons.

```
Link text: "Developers"
Href: "/developers"
Style: text-gray-600 hover:text-indigo-600 transition (matches existing nav links)
Mobile: add to mobile menu in same position
```

---

## Footer Updates

Add "Developers" link to the appropriate footer column (likely "Product" or "Resources" column).

```
Link text: "Developers"
Href: "/developers"
Style: text-gray-400 hover:text-white transition (matches existing footer links)
```

---

## Animations

Follow existing marketing site patterns. No Framer Motion -- the current site uses CSS transitions only.

- **Hover transitions:** `transition` class on all interactive elements
- **Card hover:** `hover:shadow-xl transition` where appropriate
- **No scroll animations** unless existing site uses them
- **Reduced motion:** Respect `prefers-reduced-motion` -- transitions are enhancement only

### specs/PAGES.md

# AdaptiveTest Skill -- Pages Spec

> **Page structure for the `/developers` landing page on adaptivetest-marketing. Content is in CONTENT.md. Visuals are in DESIGN-SYSTEM.md.**
> **Target repo:** `adaptivetest-marketing`

---

## Developers Page (`/developers`)

Convince EdTech developers and OpenClaw users to try the AdaptiveTest API. The visitor should understand what the API does, see how simple integration is, and start a free trial.

### Sections (in order):

---

**1. Hero**

- Layout: full-width gradient background (see DESIGN-SYSTEM.md > Hero Section)
- Content: see CONTENT.md > Landing Page Copy > Hero Section
- Label: small caps `text-indigo-200 text-sm font-semibold tracking-wider uppercase mb-4`
- Headline: `text-5xl md:text-6xl font-bold text-white mb-6`
- Subtitle: `text-xl md:text-2xl text-indigo-100 max-w-3xl mx-auto mb-10`
- CTAs: Two buttons side by side, centered
  - Primary: "Start Free Trial" -> Stripe Checkout redirect (see SITE-ARCHITECTURE.md)
  - Secondary (ghost): "View Documentation" -> `#capabilities` anchor scroll
- Responsive: Stack buttons vertically on mobile (`flex-col sm:flex-row`)

---

**2. Capabilities Grid**

- Background: `white`
- Layout: section container, centered heading, 3-column grid
- Content: see CONTENT.md > Capabilities Section
- Section heading pattern:
  - Label: `text-indigo-600 text-sm font-semibold tracking-wider uppercase mb-2`
  - Headline: `text-4xl md:text-5xl font-bold text-gray-900 mb-4`
  - Subtitle: `text-xl text-gray-600 max-w-2xl mx-auto mb-16`
- Grid: `grid md:grid-cols-2 lg:grid-cols-3 gap-8`
- Cards: Feature Card pattern (DESIGN-SYSTEM.md) with icon colors from CONTENT.md capability table
- Anchor: `id="capabilities"`
- Responsive: 1 column on mobile, 2 on tablet, 3 on desktop

---

**3. Code Example**

- Background: `gray-50`
- Layout: two-column split (`grid lg:grid-cols-2 gap-12 items-center`)
- Left column: Text content
  - Headline: see CONTENT.md > Code Example Section > Headline
  - Subtitle: see CONTENT.md > Code Example Section > Subtitle
  - Bullet list of key points (3-4 items):
    - "Three API calls to start an adaptive session"
    - "JSON responses with real-time ability estimates"
    - "AI question generation in a single POST"
    - "Works with any HTTP client or language"
  - Each bullet: `flex items-start gap-3` with `Check` icon `text-indigo-600`
- Right column: Code block component (DESIGN-SYSTEM.md > Code Block)
  - Language: Python
  - Content: see CONTENT.md > Code Example Section > code block
- Responsive: Stack vertically on mobile (text first, then code)

---

**4. How It Works**

- Background: `white`
- Layout: section container, centered heading, then 2x2 grid or vertical stack
- Content: see CONTENT.md > How It Works Section
- Section heading: same pattern as Capabilities
- Steps: 4 Step Cards (DESIGN-SYSTEM.md > Step Card)
  - Numbered circles: 1, 2, 3, 4
  - Grid: `grid md:grid-cols-2 gap-8` or `space-y-8` for vertical
- Responsive: Stack to single column on mobile

---

**5. Pricing**

- Background: `gray-50`
- Layout: section container, centered heading, 3-column pricing grid
- Content: see CONTENT.md > Pricing Section
- Section heading: same pattern
- Grid: `grid md:grid-cols-3 gap-8 items-start`
- Cards: Pricing Card pattern (DESIGN-SYSTEM.md)
  - Free Trial: standard border, "Start Free Trial" CTA -> Stripe Checkout
  - Pro: `ring-2 ring-indigo-600 md:scale-105`, "Popular" badge, "Subscribe" CTA -> Stripe Checkout
  - Enterprise: standard border, "Contact Us" CTA -> `mailto:jim@woodstocksoftware.com`
- Feature lists: check marks for included features, dash or absent for excluded
- Responsive: Stack vertically on mobile, Pro card loses `scale-105`

---

**6. FAQ**

- Background: `white`
- Layout: section container, centered heading, accordion list
- Content: see CONTENT.md > FAQ Section
- Section heading: same pattern
- Accordion: FAQ Accordion pattern (DESIGN-SYSTEM.md)
- Max width: `max-w-3xl mx-auto`
- Behavior: Click to expand/collapse. One open at a time (accordion mode).
- Default: First FAQ item open on page load
- Responsive: Full width, no layout changes

---

**7. Bottom CTA**

- Background: full-width gradient (same as hero)
- Layout: centered text on gradient
- Content: see CONTENT.md > Bottom CTA Section
- Headline: `text-4xl md:text-5xl font-bold text-white mb-4`
- Subtitle: `text-xl text-indigo-100 mb-10`
- CTAs: Same button pair as hero
  - "Start Free Trial" -> Stripe Checkout
  - "Read the Docs" -> `#capabilities` or future docs URL
- Responsive: Stack buttons vertically on mobile

---

## Component Dependencies

New components needed for this page (not on existing marketing site):

| Component | Used In | Notes |
|-----------|---------|-------|
| `CodeBlock` | Code Example section | Terminal-style code display with syntax highlighting |
| `StepCard` | How It Works section | Numbered step with title and description |
| `FAQAccordion` | FAQ section | Expandable Q&A list |
| `PricingCard` | Pricing section | May already exist on marketing site -- check and reuse |

Existing components to reuse:
- Navbar (add "Developers" link)
- Footer (add "Developers" link)
- Section heading pattern (label + h2 + subtitle)
- Button components (primary, ghost, outline variants)

### specs/REQUIREMENTS.md

# AdaptiveTest Skill -- Requirements Spec

> **Functional and non-functional requirements. Covers usage tiers, purchase flow, API key management, security, and testing.**
> **Target repo:** `adaptivetest-platform` (backend work), `adaptivetest-marketing` (landing page)

---

## Usage Tiers

| | Free Trial | Pro | Enterprise |
|---|---|---|---|
| **Price** | $0 | $49/mo | Custom |
| **Duration** | 7 days | Monthly or annual | Custom |
| **API calls/mo** | 100 | 10,000 | Unlimited |
| **AI calls/mo** | 10 | 1,000 | Unlimited |
| **API keys** | 1 | 5 | Unlimited |
| **Rate limit** | 10 req/min | 60 req/min | Custom |
| **Support** | Docs only | Email | Dedicated |
| **LTI access** | No | Yes | Yes |
| **OneRoster access** | No | Yes | Yes |
| **WebSocket sessions** | No | Yes | Yes |

**Annual pricing:** Pro tier available at $490/yr (2 months free vs monthly).

### Tier Enforcement

- Rate limits enforced per API key (not per IP)
- Monthly API call counts reset on the 1st of each month at 00:00 UTC
- AI calls are a subset of total API calls (endpoints: `/api/gen-q`, `/api/recs`)
- When a limit is reached, return `403` with body: `{"detail": "Monthly API call limit exceeded. Upgrade at https://adaptivetest.io/developers"}`
- When rate limit is reached, return `429` with `Retry-After` header
- Trial expiration: return `403` with body: `{"detail": "Trial expired. Subscribe at https://adaptivetest.io/developers"}`

---

## Purchase Flow

### Flow Diagram

```
ClawHub Listing
  └─> "Get API Key" link
        └─> adaptivetest.io/developers (landing page)
              └─> "Start Free Trial" button
                    └─> Stripe Checkout (hosted redirect)
                          ├─> success_url: /developers?session_id={CHECKOUT_SESSION_ID}
                          └─> cancel_url: /developers
                                │
                          Stripe webhook: checkout.session.completed
                                │
                          Platform provisions API key
                                │
                          Key displayed on success page (show once, no email)
```

### Stripe Checkout Configuration

- **Mode:** `subscription` (not `payment`)
- **Product:** "AdaptiveTest Pro API Access"
- **Price:** $49/month recurring
- **Trial:** 7-day free trial via `subscription_data.trial_period_days: 7`
- **Success URL:** `https://adaptivetest.io/developers?session_id={CHECKOUT_SESSION_ID}`
- **Cancel URL:** `https://adaptivetest.io/developers`
- **Metadata:** `{"product": "adaptivetest-skill", "tier": "pro"}`
- **Collect email:** Yes (Stripe handles this)
- **No embedded Stripe.js** -- use hosted Checkout redirect (simpler, no CSP changes needed on marketing site)

### Webhook Events

| Event | Action |
|-------|--------|
| `checkout.session.completed` | Provision API key with TRIAL tier, store Stripe customer/subscription IDs |
| `customer.subscription.updated` | Update tier (TRIAL -> PRO when trial converts, or handle plan changes) |
| `customer.subscription.deleted` | Revoke all API keys for this subscription |
| `invoice.payment_failed` | No immediate action -- Stripe retries on days 1, 3, 5. Keys stay active during retry window. |
| `customer.subscription.deleted` (after retries exhaust) | Revoke all API keys for this subscription (7-day grace period effectively provided by Stripe's retry schedule) |

### Webhook Security

- Verify Stripe webhook signature using `stripe.Webhook.construct_event()`
- Webhook secret stored in `STRIPE_WEBHOOK_SECRET_APIKEYS` env var (separate from existing billing webhook secret)
- Return `200` for all handled events, `400` for signature failures
- Idempotent: check if key already exists for this subscription before provisioning

---

## API Key Management

### Key Format

- **Live keys:** `at_live_` + 32 random bytes encoded as base64url (no padding) = `at_live_` + 43 chars = 51 chars total
- **Test keys:** `at_test_` + 32 random bytes encoded as base64url (no padding) = `at_test_` + 43 chars = 51 chars total
- **Generation:** `secrets.token_urlsafe(32)` for the random part
- **Storage:** SHA-256 hash of the full key string. The plaintext key is shown once at creation and never stored.
- **Prefix storage:** First 12 chars stored in plaintext for identification (e.g., `at_live_abc1`)

### Key Lifecycle

1. **Provision:** Stripe webhook creates key -> hash stored -> plaintext returned in response (show once)
2. **Authenticate:** Request includes `X-API-Key` header -> hash the value -> lookup by hash -> resolve tier/limits
3. **Rotate:** User requests new key -> old key revoked -> new key provisioned -> plaintext shown once
4. **Revoke:** Key marked as revoked (soft delete) -> `revoked_at` timestamp set -> auth lookups reject revoked keys

### Key Validation (per request)

1. Extract `X-API-Key` header
2. Check prefix format (`at_live_` or `at_test_`)
3. SHA-256 hash the full key
4. Lookup by hash in `api_keys` table
5. Check `revoked_at IS NULL`
6. Check `expires_at > now()` (for trial keys)
7. Check monthly usage against tier limits
8. Check per-minute rate against tier limits
9. Return `AuthenticatedAPIKeyUser` with tier, limits, key_id

### Dual Auth Model

The platform currently uses Clerk JWT auth (`Authorization: Bearer <jwt>`). API key auth must coexist:

- **New middleware:** `get_api_key_user()` -- validates `X-API-Key` header, returns user context with tier/limits
- **Existing middleware:** `get_current_user()` -- validates Clerk JWT, returns user context with role
- **Combined dependency:** `get_any_authenticated_user()` -- tries API key first, falls back to JWT. Used on endpoints that accept either auth method.
- AI proxy endpoints (`/api/gen-q`, `/api/recs`) should accept either auth method
- Admin endpoints (`/api/keys/*`) should require Clerk JWT with admin role
- Assessment CRUD endpoints should accept either auth method
- OneRoster/LTI/QTI endpoints remain Clerk JWT only (Pro tier gated as-is)

---

## Security Requirements

### API Key Security
- Keys stored as SHA-256 hashes only -- never store plaintext
- Key prefix stored separately for identification/display
- Revoked keys remain in database (audit trail) but are rejected on auth
- No key recovery -- if lost, revoke and provision a new one

### Stripe Webhook Security
- Always verify webhook signature before processing
- Use separate webhook secret from existing billing webhooks
- Log all webhook events via `log_event()` for audit trail
- Idempotent processing -- handle duplicate webhook deliveries gracefully

### Rate Limiting
- Per API key, not per IP
- Sliding window counter (not fixed window) to prevent burst-at-boundary attacks
- Rate limit headers on every response (see CONTENT.md > API Overview)
- Use Redis or in-memory counter (SlowAPI already in platform)

**Anomaly detection (v1):** Simple threshold alerting via `log_event()`:
- Flag keys that hit >80% of monthly API or AI call limit
- Flag keys with >5x their rolling 7-day average daily usage
- Audit log only for v1 -- no Slack/email notifications until v2

### Input Validation
- API key format validated before hash lookup (reject malformed keys early)
- All request bodies validated via Pydantic schemas (existing pattern)
- SQL injection prevented by SQLAlchemy parameterized queries (existing pattern)

---

## Testing Requirements

### Target
- 80%+ code coverage for new `src/apikeys/` module
- All tests async (pytest-asyncio, matches platform patterns)

### Required Test Categories

**Unit Tests:**
- API key generation (format, prefix, uniqueness)
- API key hashing (SHA-256 consistency)
- Tier limit checking (each tier boundary)
- Rate limit checking (within and exceeded)
- Key validation (valid, expired, revoked, malformed)

**Integration Tests:**
- Stripe webhook processing (mock Stripe events)
- Key provisioning end-to-end (webhook -> key created -> auth works)
- Key revocation (revoke -> subsequent auth rejected)
- Dual auth (API key accepted, JWT accepted, neither rejected)
- Usage tracking (request -> log entry -> monthly rollup)

**Edge Cases:**
- Duplicate webhook delivery (idempotent)
- Expired trial key (rejected with correct error)
- Key at exact rate limit boundary
- Key at exact monthly limit boundary
- Multiple keys on same subscription
- Subscription deleted with active keys

---

## Deployment

### Environment Variables (new, on adaptivetest-platform Railway)

```
- [ ] STRIPE_WEBHOOK_SECRET_APIKEYS -- separate webhook secret for API key provisioning
- [ ] STRIPE_PRICE_ID_PRO -- Stripe price ID for $49/mo Pro tier
```

Existing env vars (`STRIPE_SECRET_KEY`, `DATABASE_URL`, etc.) are already configured.

### Migration

- Single Alembic migration per PR (platform convention)
- Migration creates `api_keys`, `api_key_usage`, `api_key_monthly_usage` tables
- No data migration needed (new tables only)

### Monitoring

- Audit log events for all key mutations (provision, revoke, tier change)
- Usage metrics queryable via admin endpoints
- Anomaly events logged via `log_event("api_key.usage_anomaly", ...)` -- audit log only for v1

### specs/SITE-ARCHITECTURE.md

# AdaptiveTest Skill -- Site Architecture Spec

> **Route, configuration, and integration changes for the `/developers` page.**
> **Target repo:** `adaptivetest-marketing`

---

## New Route

| Route | Page Title | Description |
|-------|-----------|-------------|
| `/developers` | Developers - AdaptiveTest | API landing page for developers and OpenClaw users |

---

## File Tree (new and modified files only)

```
adaptivetest-marketing/
├── src/
│   ├── app/
│   │   ├── developers/
│   │   │   └── page.tsx              # NEW: /developers landing page
│   │   └── layout.tsx                # MODIFY: add "Developers" to nav links array
│   └── components/
│       ├── CodeBlock.tsx              # NEW: terminal-style code display
│       ├── StepCard.tsx               # NEW: numbered step component
│       ├── FAQAccordion.tsx           # NEW: expandable Q&A component
│       ├── PricingCard.tsx            # NEW or REUSE if exists
│       ├── Navbar.tsx                 # MODIFY: add "Developers" nav link
│       └── Footer.tsx                 # MODIFY: add "Developers" footer link
```

---

## Navbar Update

Add "Developers" to the navigation links array. Position it after existing links, before any CTA buttons.

```tsx
// In the nav links array (exact format depends on existing implementation)
{ label: "Developers", href: "/developers" }
```

Style: matches existing nav links (`text-gray-600 hover:text-indigo-600 transition`).
Mobile menu: include in the same position.

---

## Footer Update

Add "Developers" link to the appropriate column (Product or Resources).

```tsx
{ label: "Developers", href: "/developers" }
```

---

## SEO Metadata

```tsx
// src/app/developers/page.tsx
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Developers - AdaptiveTest",
  description:
    "Add adaptive testing to any application. IRT/CAT engine, AI question generation, and learning recommendations. One API key, six capabilities.",
  openGraph: {
    title: "Developers - AdaptiveTest",
    description:
      "Production-grade adaptive testing API for education and training applications.",
    url: "https://adaptivetest.io/developers",
    siteName: "AdaptiveTest",
    type: "website",
  },
  twitter: {
    card: "summary_large_image",
    title: "Developers - AdaptiveTest",
    description:
      "Production-grade adaptive testing API for education and training applications.",
  },
};
```

---

## Stripe Checkout Integration

The "Start Free Trial" and "Subscribe" buttons redirect to Stripe Checkout (hosted).

```tsx
// Button onClick handler
const handleCheckout = async () => {
  // Option A: Direct redirect to Stripe Checkout URL
  // (requires creating a Stripe Checkout Session server-side first)
  const response = await fetch("/api/create-checkout-session", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ price_id: STRIPE_PRICE_ID_PRO }),
  });
  const { url } = await response.json();
  window.location.href = url;
};
```

**Option A (recommended): API route on marketing site**

Create a minimal Next.js API route that creates a Stripe Checkout session and redirects:

```
src/app/api/create-checkout-session/route.ts  # NEW
```

```tsx
import Stripe from "stripe";
import { NextResponse } from "next/server";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

export async function POST(request: Request) {
  const { price_id } = await request.json();

  const session = await stripe.checkout.sessions.create({
    mode: "subscription",
    payment_method_types: ["card"],
    line_items: [{ price: price_id, quantity: 1 }],
    subscription_data: { trial_period_days: 7 },
    success_url: `${process.env.NEXT_PUBLIC_SITE_URL}/developers?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${process.env.NEXT_PUBLIC_SITE_URL}/developers`,
    metadata: { product: "adaptivetest-skill", tier: "pro" },
  });

  return NextResponse.json({ url: session.url });
}
```

**Option B (simpler): Stripe Payment Link**

Use a pre-configured Stripe Payment Link (no server-side code needed):
```tsx
<a href="https://buy.stripe.com/<payment-link-id>">Start Free Trial</a>
```

**Decision: Option A (API route).** Required for passing `session_id` back to the success page for API key retrieval.

---

## Success Page Behavior

When the user returns from Stripe Checkout with `?session_id=`, the page should:

1. Detect `session_id` query parameter
2. Call `GET /api/keys/from-session?session_id=<id>` on the AdaptiveTest platform
3. Display the API key in a prominent, copy-able code block
4. Show a "Key shown once -- copy it now" warning
5. Show next steps: install the OpenClaw skill, configure the env var

```tsx
// src/app/developers/page.tsx
"use client";
import { useSearchParams } from "next/navigation";

// If session_id is present, show the API key retrieval UI
// Otherwise, show the normal landing page
```

This means the page needs a client component wrapper (or a client-side section) for the success state. The rest of the page can remain server-rendered.

---

## Environment Variables (new, on adaptivetest-marketing Vercel)

```
- [ ] STRIPE_SECRET_KEY -- for creating Checkout sessions (if using Option A)
- [ ] NEXT_PUBLIC_SITE_URL -- e.g., https://adaptivetest.io
- [ ] NEXT_PUBLIC_STRIPE_PRICE_ID_PRO -- Stripe price ID for the Pro tier
- [ ] NEXT_PUBLIC_ADAPTIVETEST_API_URL -- for the success page key retrieval
```

---

## CSP / Security Headers

**No CSP changes needed** if using Stripe Checkout redirect (hosted). The redirect goes to `checkout.stripe.com` which is a full page navigation, not an iframe or XHR.

If using Option A (API route), the `STRIPE_SECRET_KEY` is server-side only and never exposed to the client.

---

## Sitemap Update

Add to existing `sitemap.xml` or `sitemap.ts`:

```tsx
{
  url: "https://adaptivetest.io/developers",
  lastModified: new Date(),
  changeFrequency: "monthly",
  priority: 0.8,
}
```

---

## robots.txt

No changes needed. `/developers` should be indexable (not blocked).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "woodstocksoftware",
  "slug": "adaptivetest",
  "displayName": "Adaptivetest Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771970101169,
    "commit": "https://github.com/openclaw/skills/commit/6393c8dc7636e1a1b70d08fb52e7045d7f8f8977"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "adaptivetest",
  "tagline": "Adaptive testing engine with IRT/CAT, AI question generation, and learning recommendations",
  "description": "Production-grade adaptive testing for education and training. Uses Item Response Theory (IRT 2PL/3PL) with Computerized Adaptive Testing (CAT) to deliver precise ability estimates in fewer questions. Includes AI-powered question generation by topic and standard, plus personalized learning recommendation plans.",
  "category": "Education",
  "tags": [
    "adaptive-testing",
    "irt",
    "cat",
    "education",
    "assessment",
    "ai-questions",
    "learning-recommendations",
    "psychometrics"
  ],
  "version": "1.0.0",
  "license": "proprietary",
  "pricing": "https://adaptivetest.io/developers",
  "support_url": "mailto:jim@woodstocksoftware.com",
  "homepage": "https://adaptivetest.io/developers",
  "author": {
    "name": "Woodstock Software LLC",
    "github": "woodstocksoftware"
  }
}
```

