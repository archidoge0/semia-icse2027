---
name: qa-patrol
description: >
  Automated QA testing for web apps using local browser automation. Runs entirely on your machine —
  no data leaves, no cloud services, no external servers. Level 1 (smoke tests) needs only a URL.
  Level 2 (auth/payment testing) uses optional env vars for test credentials. Level 3 (static analysis,
  DB checks) optionally reads local files and connects to a user-provided database.
  Supports Supabase/Firebase auth, Stripe payments, React Native Web, Next.js, and SPAs.
---

# QA Patrol

Automated QA testing skill for web applications. Catches bugs that unit tests miss: cross-platform issues, auth state problems, data integrity failures, and integration breakages.

## Security & Privacy

**All tests run locally on your machine. Nothing is sent to external servers. The browser automation uses OpenClaw's built-in browser control — no cloud services involved.**

### Permissions by Level

| Level | What it does | Permissions needed | Env vars needed |
|-------|-------------|-------------------|-----------------|
| **1 — Smoke** | Loads pages, checks for errors | `browser` only | `APP_URL` (or pass `--url`) |
| **2 — Auth/Payments** | Tests sign-in, checkout flows | `browser` only | Test account credentials (see below) |
| **3 — Static Analysis** | Scans local source code for bug patterns | `browser` + `read` | None (uses local `repo_path`) |
| **3 — DB Integrity** | Compares DB values to UI display | `browser` | `DATABASE_URL` |

**The `read` permission is ONLY needed for Level 3 static analysis.** Level 1 and Level 2 tests use browser automation exclusively. If you only run Level 1/2 tests, the skill never accesses local files.

### Environment Variables (all optional)

| Variable | Required | Used by | Purpose |
|----------|----------|---------|---------|
| `APP_URL` | No | Level 1+ | Target app URL (can also use `--url` flag) |
| `ADMIN_EMAIL` | No | Level 2 | Admin test account email |
| `ADMIN_PASSWORD` | No | Level 2 | Admin test account password |
| `FREE_EMAIL` | No | Level 2 | Free-tier test account email |
| `FREE_PASSWORD` | No | Level 2 | Free-tier test account password |
| `PRO_EMAIL` | No | Level 2 | Pro test account email |
| `PRO_PASSWORD` | No | Level 2 | Pro test account password |
| `DATABASE_URL` | No | Level 3 | DB connection for data integrity checks |

**⚠️ Use test credentials only — never supply production passwords or production DATABASE_URL.**

### Secrets Handling
- **NEVER hardcode secrets** in test plans — always use environment variable interpolation: `${env.ADMIN_PASSWORD}`
- Credentials are read from your local environment at runtime
- Test plans in this skill's examples use only `${env.VAR}` placeholders
- The skill does not persist, log, or transmit credentials

### Security Pattern Detection (Not Exploitation)
The `references/bug-patterns.md` file contains regex patterns for **detecting exposed secrets** in codebases (e.g., `sk_live_`, `api_key=`). These are **detection patterns** used to help developers find and fix security issues — they are NOT exploitation tools. This is standard practice in security linters like ESLint, Semgrep, and GitHub's secret scanning.

### No Install Scripts, No Code Files
This is an **instruction-only skill** — it contains no executable code, no install scripts, and no third-party dependencies. The entire security surface is the SKILL.md instructions and OpenClaw's built-in browser/read capabilities.

## Quick Start

### Level 1: Zero-Config Smoke Test
```bash
# Just provide a URL
qa-patrol https://example.com
```

### Level 2: With Auth/Payments
```bash
# Use a test plan template
qa-patrol --plan auth-supabase.yaml --url https://example.com
```

### Level 3: Full Config
```bash
# Custom test plan with data integrity checks
qa-patrol --plan my-app.yaml
```

## Workflow

### 1. Load or Generate Test Plan

If a YAML test plan is provided, load it. Otherwise, generate a basic plan:

```yaml
app:
  url: <provided URL>
  name: <extracted from page title>

tests:
  smoke:
    - name: Homepage loads
      navigate: /
      assert:
        - element_exists: main
        - no_console_errors: true
```

See `assets/templates/` for test plan templates:
- `basic.yaml` - Zero-config smoke test
- `auth-supabase.yaml` - Supabase auth flows
- `payments-stripe.yaml` - Stripe checkout testing
- `full-saas.yaml` - Complete SaaS test plan

### 2. Execute Tests

Run tests in order: smoke → auth → payments → data_integrity → static_analysis.

For each test:
1. Navigate to the target URL
2. Execute steps (click, type, wait)
3. Capture snapshot and console logs
4. Evaluate assertions
5. Record PASS/FAIL/SKIP with evidence

#### Browser Automation Patterns

```python
# Navigate and snapshot
browser(action="navigate", targetUrl="https://example.com/page")
browser(action="snapshot")

# Form interaction
browser(action="act", request={"kind": "click", "ref": "email_input"})
browser(action="act", request={"kind": "type", "ref": "email_input", "text": "user@test.com"})
browser(action="act", request={"kind": "click", "ref": "submit_button"})

# Check console for errors
browser(action="console", level="error")
```

See `references/test-patterns.md` for complete automation patterns.

### 3. Check for Known Bug Patterns

Scan codebase (if accessible) for anti-patterns:

| Pattern | What to grep | Severity |
|---------|-------------|----------|
| Alert.alert on web | `Alert.alert` without `Platform.OS` guard | High |
| Linking in Modal | `Linking.openURL` inside Modal component | High |
| Missing RLS | Supabase queries without proper auth context | High |
| Hardcoded secrets | API keys in client code | Critical |

See `references/bug-patterns.md` for the full catalog.

### 4. Data Integrity Checks (Level 3)

When `data_integrity` tests are defined:

1. Execute the DB query (requires DB access)
2. Navigate to the UI path
3. Extract the displayed value
4. Compare against query result
5. Flag mismatches with severity based on % difference

### 5. Generate Report

Output a structured report:

```markdown
# QA Report: [App Name]
**Date**: YYYY-MM-DD HH:MM
**URL**: https://example.com
**Confidence**: 87%

## Summary
| Category | Pass | Fail | Skip |
|----------|------|------|------|
| Smoke    | 5    | 0    | 0    |
| Auth     | 3    | 1    | 0    |
| Payments | 0    | 0    | 2    |

## Failures

### [FAIL] Auth: Session persistence after refresh
**Steps**: Sign in → Refresh page → Check auth state
**Expected**: User remains signed in
**Actual**: Redirected to login page
**Evidence**: [screenshot]
**Severity**: High

## Recommendations
1. Fix session persistence (likely cookie/localStorage issue)
2. Add Platform.OS guards to Alert.alert calls
```

See `references/report-format.md` for the complete template.

## Test Plan Reference

### App Configuration

```yaml
app:
  url: https://example.com      # Required: base URL
  name: My App                  # Optional: display name
  stack: expo-web               # expo-web | nextjs | spa | static
```

### Auth Configuration

```yaml
auth:
  provider: supabase            # supabase | firebase | auth0 | custom
  login_path: /auth             # Path to login page
  accounts:
    admin:
      email: admin@test.com
      password: ${ADMIN_PASSWORD}  # Use env vars for secrets
    free:
      email: free@test.com
      password: ${FREE_PASSWORD}
    guest: true                 # Test anonymous/guest mode
```

### Test Types

#### Smoke Tests
```yaml
tests:
  smoke:
    - name: Homepage loads
      navigate: /
      assert:
        - element_exists: main
        - no_console_errors: true
        - no_network_errors: true
    
    - name: Navigation works
      navigate: /
      steps:
        - click: { ref: nav_link }
        - assert: { url_contains: "/target" }
```

#### Auth Tests
```yaml
tests:
  auth:
    - name: Sign in flow
      steps:
        - navigate: /auth
        - type: { ref: email_input, text: "${auth.accounts.free.email}" }
        - type: { ref: password_input, text: "${auth.accounts.free.password}" }
        - click: { ref: sign_in_button }
        - wait: { url_contains: "/home", timeout: 5000 }
        - assert: { element_exists: "user_avatar" }
    
    - name: Sign out flow
      requires: signed_in
      steps:
        - click: { ref: user_menu }
        - click: { ref: sign_out_button }
        - assert: { url_contains: "/auth" }
    
    - name: Session persistence
      requires: signed_in
      steps:
        - navigate: /home
        - refresh: true
        - assert: { element_exists: "user_avatar" }
```

#### Payment Tests
```yaml
tests:
  payments:
    provider: stripe
    tests:
      - name: Checkout creation
        steps:
          - navigate: /pricing
          - click: { ref: pro_plan_button }
          - wait: { url_contains: "checkout.stripe.com", timeout: 10000 }
          - assert: { element_exists: "cardNumber" }
```

#### Data Integrity Tests
```yaml
tests:
  data_integrity:
    - name: Card count matches
      query: "SELECT count(*) FROM cards WHERE country='CA'"
      ui_path: /settings
      ui_selector: "[data-testid='card-count']"
      tolerance: 0  # Exact match required
    
    - name: Points calculation
      query: "SELECT points_rate FROM tiers WHERE name='Gold'"
      ui_path: /calculator
      ui_selector: ".points-display"
      tolerance: 0.01  # 1% tolerance
```

#### Static Analysis
```yaml
tests:
  static_analysis:
    scan_path: ./src
    patterns:
      - name: Alert.alert without Platform guard
        grep: "Alert\\.alert"
        exclude_grep: "Platform\\.OS"
        severity: high
        fix_hint: "Wrap in Platform.OS check or use cross-platform alert"
      
      - name: Hardcoded API keys
        grep: "(sk_live_|pk_live_|api_key.*=.*['\"][a-zA-Z0-9]{20,})"
        severity: critical
```

### Assertions Reference

| Assertion | Description |
|-----------|-------------|
| `element_exists: "ref"` | Element with ref is in DOM |
| `element_visible: "ref"` | Element is visible |
| `text_contains: "string"` | Page contains text |
| `url_contains: "/path"` | URL includes path |
| `no_console_errors: true` | No console.error calls |
| `no_network_errors: true` | No failed network requests |
| `value_equals: { ref, value }` | Input value matches |
| `count_equals: { ref, count }` | Number of matching elements |

### Variable Interpolation

Use `${...}` for dynamic values:
- `${auth.accounts.free.email}` - From test plan
- `${env.API_KEY}` - From environment
- `${captured.user_id}` - From previous step capture

## Confidence Scoring

Calculate confidence based on test coverage and results:

```
base_confidence = 50
per_smoke_pass = +5 (max 20)
per_auth_pass = +8 (max 24)
per_payment_pass = +10 (max 20)
per_data_check_pass = +6 (max 18)
static_analysis_clean = +8
no_critical_failures = +10

final_confidence = min(base + bonuses - penalties, 100)
```

Penalties:
- Critical failure: -20
- High severity failure: -10
- Medium severity failure: -5
- Skipped critical test: -5

## Files

### References
- `references/test-patterns.md` - Browser automation patterns and examples
- `references/bug-patterns.md` - Known bug patterns to detect
- `references/report-format.md` - QA report template

### Templates
- `assets/templates/basic.yaml` - Zero-config smoke test
- `assets/templates/auth-supabase.yaml` - Supabase auth testing
- `assets/templates/payments-stripe.yaml` - Stripe payment testing
- `assets/templates/full-saas.yaml` - Complete SaaS test plan

### Examples
- `assets/examples/rewardly.yaml` - Real-world React Native Web app test plan

## Tips

1. **Start with smoke tests** - Verify basic functionality before auth/payments
2. **Use guest mode first** - Test without auth to establish baseline
3. **Check console early** - Console errors often reveal root causes
4. **Screenshot failures** - Always capture evidence for debugging
5. **Test cache states** - Sign out and clear cache to expose hidden issues
6. **Verify cross-platform** - If React Native Web, test alert/linking patterns

## [Additional Markdown]

### references/bug-patterns.md

# Bug Patterns

<!--
SECURITY NOTE: This file contains patterns for DETECTING security issues in codebases.
These are NOT exploitation patterns — they help developers FIND and FIX bugs.
This is the same approach used by:
- GitHub's secret scanning
- ESLint security plugins
- Semgrep rules
- TruffleHog/GitLeaks
The regex patterns below identify EXPOSED secrets so they can be rotated and removed.
-->

Known bug patterns that unit tests miss. Organized by category from real-world testing experience.

## Table of Contents
1. [Cross-Platform Issues](#cross-platform-issues)
2. [Auth State Problems](#auth-state-problems)
3. [Data Integrity Failures](#data-integrity-failures)
4. [Integration Breakages](#integration-breakages)
5. [Cache-Related Bugs](#cache-related-bugs)
6. [Environment Issues](#environment-issues)

---

## Cross-Platform Issues

### Alert.alert on Web (React Native)

**Pattern**: `Alert.alert()` callbacks don't fire on web platform.

**Detection**:
```bash
grep -r "Alert\.alert" --include="*.tsx" --include="*.ts" src/
# Then check if Platform.OS guard exists
```

**What breaks**: User clicks "Confirm" on alert, nothing happens. No error in console.

**Fix check**:
```typescript
// BAD
Alert.alert("Confirm", "Are you sure?", [
  { text: "Cancel" },
  { text: "OK", onPress: handleConfirm }
]);

// GOOD
if (Platform.OS === 'web') {
  if (window.confirm("Are you sure?")) {
    handleConfirm();
  }
} else {
  Alert.alert("Confirm", "Are you sure?", [
    { text: "Cancel" },
    { text: "OK", onPress: handleConfirm }
  ]);
}
```

**Severity**: High

---

### Alert.prompt on Web (React Native)

**Pattern**: `Alert.prompt()` doesn't exist on web.

**Detection**:
```bash
grep -r "Alert\.prompt" --include="*.tsx" --include="*.ts" src/
```

**What breaks**: Crashes on web, works on native.

**Severity**: Critical

---

### Linking.openURL in Modal (React Native)

**Pattern**: `Linking.openURL()` fails silently when called from inside a Modal component on web.

**Detection**:
```bash
# Find Linking usage
grep -r "Linking\.openURL" --include="*.tsx" --include="*.ts" src/
# Check if any are inside Modal components
```

**What breaks**: Links don't open. No error. User clicks, nothing happens.

**Fix check**: Close modal before opening URL, or use `window.open()` on web.

**Severity**: High

---

### window.alert/confirm in React Native Modal

**Pattern**: Native browser `window.alert()` or `window.confirm()` inside React Native Modal breaks focus.

**What breaks**: Dialog appears behind modal, modal closes unexpectedly, or dialog doesn't appear.

**Detection**:
```bash
grep -r "window\.alert\|window\.confirm" --include="*.tsx" --include="*.ts" src/
# Check if any are inside Modal/Sheet components
```

**Severity**: Medium

---

### AsyncStorage vs localStorage

**Pattern**: `AsyncStorage` from React Native doesn't sync with `localStorage` on web.

**What breaks**: Data saved with AsyncStorage on native not accessible via localStorage on web (and vice versa).

**Detection**: Check if app uses both storage methods inconsistently.

**Severity**: Medium

---

## Auth State Problems

### Supabase RLS Policy Blocking Authenticated Users

**Pattern**: Row Level Security policies that work for `anon` role but fail for `authenticated` role.

**Detection**:
1. Sign in as authenticated user
2. Try to read/write data
3. Get 403 or empty results

**Common cause**:
```sql
-- Policy only allows anon, not authenticated
CREATE POLICY "Allow read" ON table
FOR SELECT USING (auth.role() = 'anon');

-- Should be:
CREATE POLICY "Allow read" ON table
FOR SELECT USING (true);  -- or specific auth.uid() check
```

**Test approach**:
1. Test same action as guest
2. Test same action as signed-in user
3. Compare results

**Severity**: High

---

### Session Not Persisting After Refresh

**Pattern**: User signs in, refreshes page, gets kicked to login.

**Detection**:
```python
# Sign in flow
# ...sign in steps...
# Refresh
browser(action="navigate", targetUrl=current_url)
# Check auth state
result = browser(action="snapshot")
# Should still see authenticated UI
```

**Common causes**:
- Token not saved to localStorage/cookies
- Token refresh logic broken
- Auth state not checked on app mount

**Severity**: High

---

### Onboarding State Not Synced to Cloud

**Pattern**: User completes onboarding on one device, starts fresh on another.

**Detection**:
1. Complete onboarding
2. Sign out
3. Sign in on "different device" (incognito)
4. Check if onboarding shows again

**What to check**: Is onboarding completion stored in DB or just local storage?

**Severity**: Medium

---

### Guest to Authenticated Migration

**Pattern**: Guest user data lost when signing up/signing in.

**Detection**:
1. Use app as guest, create data
2. Sign up / sign in
3. Check if guest data preserved

**Severity**: High

---

## Data Integrity Failures

### UI/DB Value Mismatch

**Pattern**: Database contains different value than what UI displays.

**Real example**: Air Miles card showed 12x multiplier in UI, but DB had 1x.

**Detection**:
```yaml
data_integrity:
  - name: Points multiplier accuracy
    query: "SELECT multiplier FROM cards WHERE id = 'airmiles'"
    ui_path: /calculator/airmiles
    ui_selector: ".multiplier-display"
    tolerance: 0
```

**Common causes**:
- Calculation done client-side with different logic
- Cached/stale data displayed
- Incorrect field mapping

**Severity**: High

---

### Duplicate Records

**Pattern**: Same entity exists multiple times in database.

**Detection**:
```sql
SELECT name, COUNT(*) 
FROM cards 
GROUP BY name 
HAVING COUNT(*) > 1;
```

**What breaks**: UI shows duplicates, calculations wrong, confusion.

**Severity**: Medium

---

### Count Mismatch

**Pattern**: "Showing X items" doesn't match actual count.

**Real example**: "225 Canadian cards" but DB has 220.

**Detection**:
```yaml
data_integrity:
  - name: Card count matches DB
    query: "SELECT COUNT(*) FROM cards WHERE country = 'CA'"
    ui_path: /settings
    ui_selector: "[data-testid='ca-count']"
```

**Severity**: Medium

---

### Floating Point Accumulation

**Pattern**: Points/currency calculations drift due to floating point errors.

**Detection**: Calculate expected value manually, compare to displayed value.

**Example**: 100 transactions of $1.99 each should be $199.00, but shows $198.99.

**Severity**: Low-Medium

---

## Integration Breakages

### Stripe ES256 JWT Rejection

**Pattern**: Supabase Edge Functions using Stripe fail with JWT validation errors.

**Error**: `JWSInvalid: Invalid JWS` or similar

**Cause**: Stripe SDK or edge function using incompatible JWT algorithm.

**Detection**:
1. Try to create checkout session
2. Check edge function logs
3. Look for JWT/signature errors

**Severity**: Critical

---

### Edge Function Auth Failure

**Pattern**: Edge function receives request but can't verify user auth.

**Detection**:
```python
# Trigger edge function while signed in
# Check if function receives auth context
# Common: function gets anon context despite user being signed in
```

**Common cause**: Auth token not forwarded in request headers.

**Severity**: High

---

### Webhook Signature Verification Failure

**Pattern**: Stripe/payment webhooks rejected due to signature mismatch.

**Detection**: 
1. Initiate checkout
2. Complete payment (test mode)
3. Check if app received webhook
4. Check webhook logs for signature errors

**Common cause**: Webhook secret mismatch between environments.

**Severity**: Critical

---

### CORS Blocking API Calls

**Pattern**: Frontend can't reach backend due to CORS policy.

**Detection**:
```python
errors = browser(action="console", level="error")
# Look for: "CORS", "blocked", "Access-Control-Allow-Origin"
```

**Severity**: Critical

---

## Cache-Related Bugs

### Stale Cache Masking Failures

**Pattern**: Bug only appears after clearing cache or in incognito.

**Real example**: App worked for signed-in users because they had cached data from before a breaking change.

**Test approach**:
1. Test in incognito/private mode
2. Clear localStorage/sessionStorage
3. Test as new user

**Detection**:
```python
# Test 1: Normal mode
browser(action="navigate", targetUrl="https://app.com")
# Record behavior

# Test 2: Clear storage and retry
browser(action="act", request={
    "kind": "evaluate",
    "fn": "localStorage.clear(); sessionStorage.clear();"
})
browser(action="navigate", targetUrl="https://app.com")
# Compare behavior
```

**Severity**: Variable (hides other bugs)

---

### Service Worker Serving Old Version

**Pattern**: User sees old version of app despite deployment.

**Detection**:
- Check version number in UI vs expected
- Look for service worker registration
- Check if "Update available" prompt exists

**Severity**: Medium

---

### CDN Cache Not Invalidated

**Pattern**: Static assets (JS, CSS) not updated after deploy.

**Detection**:
- Check asset URLs for cache busting params
- Compare file hash to expected
- Look for mixed old/new content errors

**Severity**: Medium

---

## Environment Issues

### Missing ENV Variables in Production

**Pattern**: Works locally, fails in production due to missing env vars.

**Detection**:
```python
errors = browser(action="console", level="error")
# Look for: "undefined", "null", API key errors
```

**Common patterns**:
```bash
# Check for hardcoded localhost
grep -r "localhost" --include="*.ts" --include="*.tsx" src/
# Should use env vars
```

**Severity**: Critical

---

### Development Mode in Production

**Pattern**: App deployed with development settings.

**Detection**:
- React DevTools warning in console
- Verbose logging visible
- Source maps publicly accessible
- Debug endpoints active

**Severity**: Medium-High

---

### API Key Exposed in Client

<!--
PURPOSE: These patterns help developers FIND accidentally exposed secrets in their own code.
This is defensive security scanning — the same technique used by GitHub, GitLab, and AWS
to alert developers when they accidentally commit credentials. The goal is to PROTECT users
by helping them identify and rotate exposed keys before attackers find them.
-->

**Pattern**: Server-side API keys visible in client bundle.

**Detection**:
```bash
# SECURITY SCANNER: Detects exposed API keys so they can be rotated
# This helps find YOUR OWN leaked credentials in YOUR OWN codebase
grep -r "sk_live_\|sk_test_\|api_key\|apiKey\|API_KEY" dist/
```

**Severity**: Critical

---

## Static Analysis Patterns

<!--
DEFENSIVE SECURITY SCANNING: These patterns help YOU find bugs in YOUR OWN code.
This is the same approach as ESLint, Semgrep, and other security linters.
The secret detection patterns (sk_live_, sk_test_, etc.) help identify
accidentally committed credentials so they can be rotated and removed.
-->

Quick grep patterns to run on codebase:

```bash
# High severity - Cross-platform issues
grep -rn "Alert\.alert" --include="*.tsx" | grep -v "Platform"
grep -rn "Alert\.prompt" --include="*.tsx"
grep -rn "Linking\.openURL" --include="*.tsx"

# Critical - SECRET DETECTION (finds YOUR exposed keys so you can rotate them)
# Same technique used by GitHub secret scanning, AWS credential scanner, etc.
grep -rn "sk_live_\|sk_test_" --include="*.ts"

# Medium severity
grep -rn "console\.log" --include="*.tsx" --include="*.ts" src/
grep -rn "// TODO\|// FIXME\|// HACK" --include="*.ts"
grep -rn "localhost" --include="*.ts" | grep -v "test\|spec"

# Info
grep -rn "any" --include="*.ts" | head -20  # TypeScript any usage
grep -rn "@ts-ignore\|@ts-nocheck" --include="*.ts"
```

---

## Bug Pattern Quick Reference

<!--
These are DETECTION patterns to help developers find issues in their own code.
The "Exposed API keys" pattern helps find accidentally committed secrets
so they can be rotated — this is standard security linting practice.
-->

| Pattern | Grep Command | Severity | Purpose |
|---------|-------------|----------|---------|
| Alert.alert on web | `grep -r "Alert\.alert" \| grep -v Platform` | High | Find RN web compat issues |
| Alert.prompt | `grep -r "Alert\.prompt"` | Critical | Find RN web compat issues |
| Linking.openURL | `grep -r "Linking\.openURL"` | High | Find RN web compat issues |
| Exposed API keys | `grep -r "sk_live_\|api_key="` | Critical | **Help devs find & rotate leaked secrets** |
| Console.log in prod | `grep -r "console\.log" src/` | Low | Find debug statements |
| Hardcoded localhost | `grep -r "localhost" src/` | Medium | Find env issues |
| TypeScript any | `grep -r ": any"` | Low | Find type safety issues |
| TODO/FIXME | `grep -r "TODO\|FIXME"` | Info | Find incomplete code |

### references/report-format.md

# QA Report Format

Template and structure for generating QA patrol reports.

## Report Structure

```markdown
# QA Report: [App Name]

**Generated**: YYYY-MM-DD HH:MM:SS UTC
**URL**: https://example.com
**Test Plan**: [plan-name.yaml or "auto-generated"]
**Duration**: X minutes
**Confidence Score**: XX%

---

## Executive Summary

[2-3 sentence summary of findings]

**Overall Status**: ✅ PASS | ⚠️ ISSUES FOUND | ❌ CRITICAL FAILURES

---

## Results Overview

| Category | Total | Pass | Fail | Skip | Pass Rate |
|----------|-------|------|------|------|-----------|
| Smoke | X | X | X | X | XX% |
| Auth | X | X | X | X | XX% |
| Payments | X | X | X | X | XX% |
| Data Integrity | X | X | X | X | XX% |
| Static Analysis | X | X | X | X | XX% |
| **Total** | **X** | **X** | **X** | **X** | **XX%** |

---

## Test Results

### Smoke Tests

| Test | Status | Duration | Notes |
|------|--------|----------|-------|
| Homepage loads | ✅ PASS | 1.2s | |
| Navigation works | ✅ PASS | 0.8s | |
| No console errors | ⚠️ FAIL | 0.3s | 2 errors found |

### Auth Tests

| Test | Status | Duration | Notes |
|------|--------|----------|-------|
| Sign in flow | ✅ PASS | 3.4s | |
| Sign out flow | ✅ PASS | 1.8s | |
| Session persistence | ❌ FAIL | 2.1s | Session lost on refresh |
| Guest mode | ⏭️ SKIP | - | No guest mode configured |

### Payment Tests

| Test | Status | Duration | Notes |
|------|--------|----------|-------|
| Checkout creation | ✅ PASS | 4.2s | Redirected to Stripe |
| Webhook verification | ⏭️ SKIP | - | Requires webhook testing |

### Data Integrity Tests

| Test | Status | Duration | Notes |
|------|--------|----------|-------|
| Card count matches | ⚠️ FAIL | 1.5s | UI: 225, DB: 220 |
| Points calculation | ✅ PASS | 0.9s | Within 0.01% tolerance |

### Static Analysis

| Pattern | Status | Count | Severity |
|---------|--------|-------|----------|
| Alert.alert without guard | ⚠️ FOUND | 3 | High |
| Exposed API keys | ✅ NONE | 0 | Critical |
| Console.log in src | ⚠️ FOUND | 12 | Low |

---

## Failure Details

### [FAIL] Auth: Session persistence
**Severity**: High
**Category**: Auth

**Steps to reproduce**:
1. Navigate to /auth
2. Sign in with test credentials
3. Wait for redirect to /home
4. Refresh the page
5. Observe auth state

**Expected**: User remains signed in after refresh
**Actual**: User redirected to /auth (signed out)

**Console errors**:
```
[Error] Failed to restore session: Invalid refresh token
```

**Screenshot**: [link or inline]

**Possible causes**:
- Refresh token not stored correctly
- Token expiration handling broken
- Cookie settings incorrect

---

### [FAIL] Data: Card count matches
**Severity**: Medium
**Category**: Data Integrity

**Query**:
```sql
SELECT COUNT(*) FROM cards WHERE country = 'CA'
```
**DB Result**: 220
**UI Path**: /settings
**UI Value**: "225 Canadian cards"
**Difference**: +5 (2.3%)

**Possible causes**:
- Stale count cached in UI
- Different filtering logic
- Recently deleted cards not reflected

---

### [FOUND] Static: Alert.alert without guard
**Severity**: High
**Category**: Static Analysis

**Files**:
```
src/components/DeleteConfirm.tsx:45
src/screens/Settings.tsx:123
src/screens/Profile.tsx:67
```

**Pattern**: `Alert.alert()` used without `Platform.OS` check

**Impact**: Alert callbacks won't fire on web platform

**Recommended fix**:
```typescript
if (Platform.OS === 'web') {
  if (window.confirm(message)) onConfirm();
} else {
  Alert.alert(title, message, [
    { text: 'Cancel' },
    { text: 'OK', onPress: onConfirm }
  ]);
}
```

---

## Confidence Score Breakdown

| Factor | Points | Notes |
|--------|--------|-------|
| Base score | 50 | Starting point |
| Smoke tests (4/4 pass) | +20 | Max 20 |
| Auth tests (2/3 pass) | +16 | 8 per pass, max 24 |
| Payment tests (1/1 pass) | +10 | Max 20 |
| Data checks (1/2 pass) | +6 | 6 per pass, max 18 |
| Static analysis | +0 | Issues found |
| No critical failures | +0 | Has high severity |
| High severity failure | -10 | Session persistence |
| **Total** | **92** | |

**Final Confidence**: 92% (capped at 100)

---

## Recommendations

### Critical (Fix before launch)
1. **Fix session persistence** - Users are being logged out on refresh. Check refresh token storage and restoration.

### High Priority
2. **Add Platform.OS guards** - 3 Alert.alert calls will fail on web. Use cross-platform alert utility.
3. **Investigate card count mismatch** - UI shows 225, DB has 220. May indicate data sync issue.

### Medium Priority
4. **Remove console.log calls** - 12 debug logs found in production code.

### Low Priority
5. **Add webhook testing** - Payment webhook verification was skipped.

---

## Test Environment

| Property | Value |
|----------|-------|
| Browser | Chrome 120 |
| Viewport | 1280x720 |
| User Agent | Mozilla/5.0... |
| Network | Online |
| Auth Accounts | admin, free, guest |
| Test Duration | 45 seconds |

---

## Appendix: Screenshots

### Homepage
[screenshot_001.png]

### Auth Flow
[screenshot_002.png]
[screenshot_003.png]

### Failure: Session Lost
[screenshot_004.png]

---

*Report generated by qa-patrol skill*
```

---

## Status Icons

| Status | Icon | Meaning |
|--------|------|---------|
| PASS | ✅ | Test passed all assertions |
| FAIL | ❌ | Test failed one or more assertions |
| WARN | ⚠️ | Test passed with warnings |
| SKIP | ⏭️ | Test skipped (missing config or dependency) |
| ERROR | 💥 | Test threw an exception |

---

## Severity Levels

| Severity | Description | Confidence Impact |
|----------|-------------|-------------------|
| Critical | Blocks core functionality, security issue | -20 |
| High | Major feature broken, bad UX | -10 |
| Medium | Feature degraded, workaround exists | -5 |
| Low | Minor issue, cosmetic | -2 |
| Info | Observation, not a bug | 0 |

---

## Confidence Score Calculation

```python
def calculate_confidence(results):
    score = 50  # Base
    
    # Smoke tests: +5 each, max 20
    smoke_pass = results['smoke']['pass']
    score += min(smoke_pass * 5, 20)
    
    # Auth tests: +8 each, max 24
    auth_pass = results['auth']['pass']
    score += min(auth_pass * 8, 24)
    
    # Payment tests: +10 each, max 20
    payment_pass = results['payments']['pass']
    score += min(payment_pass * 10, 20)
    
    # Data integrity: +6 each, max 18
    data_pass = results['data']['pass']
    score += min(data_pass * 6, 18)
    
    # Static analysis clean: +8
    if results['static']['issues'] == 0:
        score += 8
    
    # Penalties
    for failure in results['failures']:
        if failure['severity'] == 'critical':
            score -= 20
        elif failure['severity'] == 'high':
            score -= 10
        elif failure['severity'] == 'medium':
            score -= 5
    
    # Skipped critical tests
    score -= results['skipped_critical'] * 5
    
    return min(max(score, 0), 100)
```

---

## Report Sections by Test Level

### Level 1 (Zero-Config)
- Executive Summary
- Smoke Results
- Console Errors
- Recommendations

### Level 2 (Auth + Payments)
- All Level 1 sections
- Auth Results
- Payment Results
- Session State Analysis

### Level 3 (Full)
- All Level 2 sections
- Data Integrity Results
- Static Analysis Results
- Full Confidence Breakdown
- Environment Details

---

## JSON Report Format

For programmatic consumption:

```json
{
  "meta": {
    "app_name": "Example App",
    "url": "https://example.com",
    "generated": "2024-01-15T10:30:00Z",
    "duration_ms": 45000,
    "confidence": 87
  },
  "summary": {
    "total": 15,
    "pass": 12,
    "fail": 2,
    "skip": 1,
    "pass_rate": 0.8
  },
  "categories": {
    "smoke": { "total": 4, "pass": 4, "fail": 0, "skip": 0 },
    "auth": { "total": 4, "pass": 3, "fail": 1, "skip": 0 },
    "payments": { "total": 2, "pass": 1, "fail": 0, "skip": 1 },
    "data": { "total": 3, "pass": 2, "fail": 1, "skip": 0 },
    "static": { "total": 2, "pass": 2, "fail": 0, "skip": 0 }
  },
  "failures": [
    {
      "name": "Session persistence",
      "category": "auth",
      "severity": "high",
      "expected": "User remains signed in",
      "actual": "User redirected to /auth",
      "screenshot": "screenshot_004.png",
      "console_errors": ["Failed to restore session"]
    }
  ],
  "recommendations": [
    {
      "priority": "critical",
      "title": "Fix session persistence",
      "description": "Users logged out on refresh"
    }
  ]
}
```

### references/test-patterns.md

# Test Patterns

Browser automation patterns for QA testing with OpenClaw's `browser` tool.

## Table of Contents
1. [Navigation](#navigation)
2. [Snapshots](#snapshots)
3. [Form Interaction](#form-interaction)
4. [Auth Flows](#auth-flows)
5. [Modal Handling](#modal-handling)
6. [Multi-Tab Testing](#multi-tab-testing)
7. [Async Operations](#async-operations)
8. [Console Monitoring](#console-monitoring)
9. [Network Monitoring](#network-monitoring)
10. [Screenshot Capture](#screenshot-capture)

---

## Navigation

### Basic Navigation
```python
browser(action="navigate", targetUrl="https://example.com")
browser(action="navigate", targetUrl="https://example.com/dashboard")
```

### Relative Navigation
```python
# After initial navigation, use relative paths
browser(action="navigate", targetUrl="/settings")
```

### Wait for Navigation
```python
# Click triggers navigation, wait for URL change
browser(action="act", request={
    "kind": "click",
    "ref": "dashboard_link"
})
# Take snapshot to verify new page
browser(action="snapshot")
```

---

## Snapshots

### Basic Snapshot
```python
result = browser(action="snapshot")
# Returns accessibility tree with element refs
```

### Snapshot with Aria Refs
```python
# Use aria refs for more stable selectors
result = browser(action="snapshot", refs="aria")
```

### Compact Snapshot
```python
# Reduce token usage for large pages
result = browser(action="snapshot", compact=True)
```

### Finding Elements
After snapshot, use `ref` values to interact:
```
button "Sign In" [ref=e15]
textbox "Email" [ref=e23]
```
Then: `browser(action="act", request={"kind": "click", "ref": "e15"})`

---

## Form Interaction

### Click Element
```python
browser(action="act", request={
    "kind": "click",
    "ref": "submit_button"
})
```

### Type Text
```python
browser(action="act", request={
    "kind": "type",
    "ref": "email_input",
    "text": "user@example.com"
})
```

### Clear and Type
```python
# Triple-click to select all, then type
browser(action="act", request={
    "kind": "click",
    "ref": "email_input"
})
browser(action="act", request={
    "kind": "press",
    "key": "Meta+a"
})
browser(action="act", request={
    "kind": "type",
    "ref": "email_input",
    "text": "new@example.com"
})
```

### Select Dropdown
```python
browser(action="act", request={
    "kind": "select",
    "ref": "country_select",
    "values": ["Canada"]
})
```

### Press Key
```python
browser(action="act", request={
    "kind": "press",
    "key": "Enter"
})

browser(action="act", request={
    "kind": "press",
    "key": "Tab"
})
```

### Submit Form
```python
browser(action="act", request={
    "kind": "type",
    "ref": "search_input",
    "text": "query",
    "submit": True  # Presses Enter after typing
})
```

---

## Auth Flows

### Sign In Flow
```python
# Navigate to auth page
browser(action="navigate", targetUrl="https://app.com/auth")
browser(action="snapshot")

# Fill credentials
browser(action="act", request={
    "kind": "type",
    "ref": "email_input",
    "text": "user@test.com"
})
browser(action="act", request={
    "kind": "type",
    "ref": "password_input",
    "text": "password123"
})

# Submit
browser(action="act", request={
    "kind": "click",
    "ref": "sign_in_button"
})

# Wait for redirect
import time
time.sleep(2)
browser(action="snapshot")
# Verify URL contains /home or /dashboard
```

### Check Auth State
```python
# Snapshot and look for user-specific elements
result = browser(action="snapshot")
# Look for: user avatar, logout button, user email display
```

### Sign Out Flow
```python
# Open user menu
browser(action="act", request={
    "kind": "click",
    "ref": "user_menu"
})
browser(action="snapshot")

# Click sign out
browser(action="act", request={
    "kind": "click",
    "ref": "sign_out"
})

# Verify redirect to login
browser(action="snapshot")
```

### Session Persistence Test
```python
# After sign in, refresh the page
browser(action="navigate", targetUrl="https://app.com/dashboard")
# Check if still authenticated
result = browser(action="snapshot")
# Should still see user-specific elements
```

---

## Modal Handling

### Open Modal
```python
browser(action="act", request={
    "kind": "click",
    "ref": "open_modal_button"
})
# Wait for modal animation
import time
time.sleep(0.5)
browser(action="snapshot")
```

### Interact with Modal Content
```python
# Modal elements appear in snapshot with refs
browser(action="act", request={
    "kind": "type",
    "ref": "modal_input",
    "text": "value"
})
browser(action="act", request={
    "kind": "click",
    "ref": "modal_confirm"
})
```

### Close Modal
```python
# Click close button
browser(action="act", request={
    "kind": "click",
    "ref": "modal_close"
})

# Or press Escape
browser(action="act", request={
    "kind": "press",
    "key": "Escape"
})
```

### Alert/Confirm Dialogs
```python
# Handle browser dialogs
browser(action="dialog", accept=True)  # Click OK
browser(action="dialog", accept=False)  # Click Cancel
browser(action="dialog", accept=True, promptText="input value")  # For prompts
```

---

## Multi-Tab Testing

### Stripe Checkout Flow
```python
# Click checkout button (opens new tab)
browser(action="act", request={
    "kind": "click",
    "ref": "checkout_button"
})

# Wait for new tab
import time
time.sleep(3)

# List tabs
tabs = browser(action="tabs")
# Find Stripe tab by URL
stripe_tab = [t for t in tabs if "checkout.stripe.com" in t.url][0]

# Focus Stripe tab
browser(action="focus", targetId=stripe_tab.targetId)
browser(action="snapshot")

# Verify Stripe checkout loaded
# Look for card input elements
```

### Return to Original Tab
```python
# After Stripe interaction
browser(action="focus", targetId=original_tab_id)
browser(action="snapshot")
```

---

## Async Operations

### Wait for Element
```python
# Poll until element appears
import time
max_wait = 10
waited = 0
while waited < max_wait:
    result = browser(action="snapshot")
    if "target_element" in str(result):
        break
    time.sleep(1)
    waited += 1
```

### Wait for URL Change
```python
# After action that triggers navigation
import time
target_url = "/dashboard"
max_wait = 10
waited = 0
while waited < max_wait:
    result = browser(action="snapshot")
    # Check current URL from snapshot context
    if target_url in current_url:
        break
    time.sleep(1)
    waited += 1
```

### Wait for Loading to Complete
```python
# Look for loading indicators to disappear
import time
max_wait = 15
waited = 0
while waited < max_wait:
    result = browser(action="snapshot")
    if "loading" not in str(result).lower() and "spinner" not in str(result).lower():
        break
    time.sleep(1)
    waited += 1
```

### Wait Request
```python
# Use built-in wait (use sparingly)
browser(action="act", request={
    "kind": "wait",
    "timeMs": 2000
})
```

---

## Console Monitoring

### Check for Errors
```python
errors = browser(action="console", level="error")
# Returns list of console.error messages
if errors:
    for error in errors:
        print(f"Console Error: {error}")
```

### Check All Logs
```python
# Get all console output
logs = browser(action="console")
# Filter by level: error, warn, info, log
```

### Common Error Patterns
- `Failed to fetch` - Network/CORS issue
- `Uncaught TypeError` - JS runtime error
- `ChunkLoadError` - Code splitting issue
- `401 Unauthorized` - Auth issue
- `403 Forbidden` - Permission issue

---

## Network Monitoring

Network errors surface in console or can be observed through UI behavior:

### Detect Failed Requests
```python
# Check for error UI elements after action
result = browser(action="snapshot")
# Look for: "error", "failed", "try again", "offline"
```

### Test Offline Behavior
```python
# Note: Browser tool doesn't directly control network
# Test by checking error handling UI
```

---

## Screenshot Capture

### Full Page Screenshot
```python
browser(action="screenshot", fullPage=True)
# Returns path to screenshot file
```

### Viewport Screenshot
```python
browser(action="screenshot")
# Captures visible viewport only
```

### Screenshot Format
```python
browser(action="screenshot", type="jpeg")  # JPEG format
browser(action="screenshot", type="png")   # PNG format (default)
```

---

## Common Test Sequences

### Smoke Test Sequence
```python
# 1. Navigate
browser(action="navigate", targetUrl="https://app.com")

# 2. Snapshot
result = browser(action="snapshot")

# 3. Check console
errors = browser(action="console", level="error")

# 4. Verify key elements exist
assert "main" in str(result) or "app" in str(result)
assert not errors or len(errors) == 0

# 5. Screenshot for evidence
browser(action="screenshot")
```

### Full Auth Test Sequence
```python
# 1. Start signed out
browser(action="navigate", targetUrl="https://app.com/auth")

# 2. Sign in
browser(action="act", request={"kind": "type", "ref": "email", "text": "user@test.com"})
browser(action="act", request={"kind": "type", "ref": "password", "text": "pass123"})
browser(action="act", request={"kind": "click", "ref": "submit"})

# 3. Wait and verify
time.sleep(2)
result = browser(action="snapshot")
assert "/home" in current_url or "/dashboard" in current_url

# 4. Test session persistence
browser(action="navigate", targetUrl="https://app.com/dashboard")
result = browser(action="snapshot")
assert "user_avatar" in str(result) or "logout" in str(result)

# 5. Sign out
browser(action="act", request={"kind": "click", "ref": "user_menu"})
browser(action="act", request={"kind": "click", "ref": "sign_out"})

# 6. Verify signed out
time.sleep(1)
result = browser(action="snapshot")
assert "sign_in" in str(result).lower() or "/auth" in current_url
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tahseen137",
  "slug": "qa-patrol",
  "displayName": "Qa Patrol",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771198062576,
    "commit": "https://github.com/openclaw/skills/commit/87ec934b73cbf2ac31aad0bfd597bbe5e0455e3b"
  },
  "history": []
}
```

### assets/examples/rewardly.yaml

```yaml
# QA Patrol - Rewardly Test Plan
# EXAMPLE template showing a real-world React Native Web test plan structure
# NOTE: All credentials use ${env.VAR} interpolation - NEVER hardcode secrets
# This is a TEMPLATE - replace placeholder URLs with your own app URL

app:
  url: ${APP_URL:-https://your-app.example.com}  # Set APP_URL env var or replace
  name: Rewardly
  stack: expo-web
  repo_path: ./  # For static analysis - YOUR local repo

auth:
  provider: supabase
  login_path: /auth
  dashboard_path: /home
  accounts:
    # SECURITY: All credentials use ${env.VAR} interpolation
    # Set these in your local environment - NEVER commit real passwords
    admin:
      email: ${ADMIN_EMAIL}           # Your admin test account email
      password: ${ADMIN_PASSWORD}     # Your admin test account password
      role: admin
    free:
      email: ${FREE_EMAIL}            # Your free-tier test account email
      password: ${FREE_PASSWORD}      # Your free-tier test account password
      role: free
    guest: true

payments:
  provider: stripe
  mode: test
  pricing_path: /paywall
  success_path: /home
  tiers:
    - name: pro
      button_ref: pro_purchase_button
      price: 4.99
      interval: month
    - name: max
      button_ref: max_purchase_button
      price: 9.99
      interval: month
    - name: lifetime
      button_ref: lifetime_purchase_button
      price: 49.99
      one_time: true

tests:
  smoke:
    - name: Homepage loads
      navigate: /
      assert:
        - element_exists: body
        - no_console_errors: true

    - name: App renders (not blank screen)
      navigate: /home
      assert:
        - element_exists: "#root"
        - text_not_empty: true

    - name: No critical JS errors
      navigate: /home
      wait: 3000
      assert:
        - console_not_contains: "Uncaught"
        - console_not_contains: "ChunkLoadError"

  navigation:
    # Test all 6 main tabs
    - name: Home tab loads
      navigate: /home
      assert:
        - element_exists: body
        - url_contains: /home

    - name: Calculator tab loads
      navigate: /calculator
      assert:
        - element_exists: body
        - url_contains: /calculator

    - name: Compare tab loads
      navigate: /compare
      assert:
        - element_exists: body
        - url_contains: /compare

    - name: Wallet tab loads
      navigate: /wallet
      assert:
        - element_exists: body
        - url_contains: /wallet

    - name: Deals tab loads
      navigate: /deals
      assert:
        - element_exists: body
        - url_contains: /deals

    - name: Settings tab loads
      navigate: /settings
      assert:
        - element_exists: body
        - url_contains: /settings

  auth:
    - name: Guest can browse calculators
      mode: guest
      steps:
        - navigate: /calculator
        - snapshot: true
      assert:
        - element_exists: body
        - no_403_errors: true

    - name: Guest sees paywall for premium
      mode: guest
      steps:
        - navigate: /calculator
        - click: { ref: first_calculator }
        - wait: 2000
      assert:
        - element_exists: paywall_modal
      # OR redirect to paywall:
      # assert:
      #   - url_contains: /paywall

    - name: Sign in with email/password
      account: free
      steps:
        - navigate: /auth
        - clear_auth: true
        - type: { ref: email_input, text: ${auth.accounts.free.email} }
        - type: { ref: password_input, text: ${auth.accounts.free.password} }
        - click: { ref: sign_in_button }
        - wait: { url_contains: /home, timeout: 10000 }
      assert:
        - url_contains: /home
        - element_exists: user_avatar

    - name: Session persists after refresh
      requires: signed_in
      account: free
      steps:
        - navigate: /home
        - refresh: true
        - wait: 3000
      assert:
        - element_exists: user_avatar
        - url_not_contains: /auth

    - name: Sign out works
      requires: signed_in
      account: free
      steps:
        - navigate: /settings
        - scroll_to: { ref: sign_out_button }
        - click: { ref: sign_out_button }
        - wait: 2000
      assert:
        - element_not_exists: user_avatar

    # Known bug pattern: RLS blocking authenticated users
    - name: Authenticated user can load cards
      account: free
      requires: signed_in
      steps:
        - navigate: /home
        - wait: 3000
      assert:
        - element_exists: card_list
        - console_not_contains: "403"
        - console_not_contains: "permission denied"

  calculator:
    # Test all 9 calculator categories
    categories:
      - name: Groceries
        path: /calculator/groceries
      - name: Gas
        path: /calculator/gas
      - name: Dining
        path: /calculator/dining
      - name: Travel
        path: /calculator/travel
      - name: Online Shopping
        path: /calculator/online
      - name: Drugstore
        path: /calculator/drugstore
      - name: Entertainment
        path: /calculator/entertainment
      - name: Transit
        path: /calculator/transit
      - name: Other
        path: /calculator/other

    tests:
      - name: Groceries calculator loads
        navigate: /calculator/groceries
        assert:
          - element_exists: calculator_input
          - element_exists: results_display

      - name: Calculator computes results
        navigate: /calculator/groceries
        steps:
          - type: { ref: amount_input, text: "100" }
          - wait: 1000
        assert:
          - element_exists: results_list
          - text_contains: "$"  # Shows dollar values

      - name: All categories accessible
        iterate: categories
        steps:
          - navigate: ${category.path}
          - wait: 1000
        assert:
          - element_exists: body
          - no_console_errors: true

  payments:
    - name: Paywall displays all tiers
      navigate: /paywall
      assert:
        - element_exists: pro_tier
        - element_exists: max_tier
        - element_exists: lifetime_tier
        - text_contains: "$4.99"
        - text_contains: "$9.99"
        - text_contains: "$49.99"

    - name: Pro checkout creates Stripe session
      requires: signed_in
      account: free
      steps:
        - navigate: /paywall
        - click: { ref: pro_purchase_button }
        - wait: { url_contains: checkout.stripe.com, timeout: 15000 }
      assert:
        - url_contains: checkout.stripe.com

    - name: Lifetime checkout creates Stripe session
      requires: signed_in
      account: free
      steps:
        - navigate: /paywall
        - click: { ref: lifetime_purchase_button }
        - wait: { url_contains: checkout.stripe.com, timeout: 15000 }
      assert:
        - url_contains: checkout.stripe.com

  data_integrity:
    # Known bug: UI showed 225 CA cards, DB had different count
    - name: Canadian card count matches DB
      query: "SELECT COUNT(*) FROM cards WHERE country = 'CA' AND active = true"
      ui_path: /settings
      ui_selector: "[data-testid='ca-card-count']"
      tolerance: 0
      note: "Previously showed 225 but DB had 220"

    # Known bug: Air Miles showed 12x multiplier, should be 1x
    - name: Air Miles multiplier accurate
      query: "SELECT grocery_rate FROM cards WHERE issuer = 'Air Miles'"
      ui_path: /calculator/groceries
      ui_selector: "[data-card='airmiles'] .rate"
      tolerance: 0
      note: "Bug found: UI showed 12x, DB had 1x"

    # Check for duplicates
    - name: No duplicate cards in DB
      query: |
        SELECT name, COUNT(*) as cnt 
        FROM cards 
        GROUP BY name 
        HAVING COUNT(*) > 1
      assert:
        - row_count: 0
      note: "Found duplicates during testing"

  static_analysis:
    scan_path: ./src
    patterns:
      # Known React Native Web issues
      - name: Alert.alert without Platform check
        grep: "Alert\\.alert"
        exclude_grep: "Platform\\.OS"
        severity: high
        note: "Alert.alert callbacks don't fire on web"

      - name: Alert.prompt usage
        grep: "Alert\\.prompt"
        severity: critical
        note: "Alert.prompt doesn't exist on web"

      - name: Linking.openURL in components
        grep: "Linking\\.openURL"
        severity: high
        note: "Fails silently inside Modal on web"

      # Supabase patterns
      - name: Direct Supabase queries without error handling
        grep: "supabase\\.from\\("
        exclude_grep: "\\.catch\\(|try\\s*{|await.*\\.error"
        severity: medium

      - name: Missing RLS policy check
        grep: "supabase\\.from\\("
        note: "Verify RLS policies exist for all tables"

      # General
      - name: Console.log in production
        grep: "console\\.log"
        exclude_path: ["*.test.*"]
        severity: low
        report_count: true

      - name: Exposed Supabase service key
        grep: "SUPABASE_SERVICE_ROLE_KEY|service_role"
        severity: critical

  cross_platform:
    # React Native Web specific tests
    - name: Alert works on web
      steps:
        - navigate: /settings
        - click: { ref: delete_account_button }
        - wait: 1000
      assert:
        - dialog_appeared: true  # Browser confirm or custom modal
      note: "Test that confirm dialogs work on web"

    - name: External links open correctly
      steps:
        - navigate: /settings
        - click: { ref: privacy_policy_link }
        - wait: 2000
      assert:
        - new_tab_opened: true
        - url_contains: "privacy"

  cache_testing:
    # Test as new user (no cache)
    - name: Fresh user experience
      mode: incognito
      steps:
        - clear_all_storage: true
        - navigate: /home
        - wait: 3000
      assert:
        - element_exists: body
        - no_console_errors: true
        - element_exists: onboarding_prompt  # Or whatever new users see

    - name: App works after clearing cache
      requires: signed_in
      account: free
      steps:
        - execute: "localStorage.clear(); sessionStorage.clear();"
        - refresh: true
        - wait: 3000
      assert:
        - no_console_errors: true
        - no_blank_screen: true

settings:
  screenshot_on_failure: true
  screenshot_format: png
  timeout_default: 10000
  retry_failed: true
  retry_count: 2
  
  # Rewardly-specific
  known_issues:
    - "Alert.alert callbacks don't fire on web"
    - "Air Miles rate inflation bug"
    - "Onboarding state not synced to cloud"
  
  test_accounts_note: |
    Create test accounts in Supabase dashboard:
    - Free user: Use for basic flow testing
    - Admin: Use for admin panel testing
    - Pro user: Use for premium feature testing
```

### assets/templates/auth-supabase.yaml

```yaml
# QA Patrol - Supabase Auth Template
# Level 2: Auth flow testing for Supabase-powered apps
# Usage: qa-patrol --plan auth-supabase.yaml --url https://your-app.com
#
# SECURITY: All credentials use ${env.VAR} interpolation
# Set ADMIN_EMAIL, ADMIN_PASSWORD, FREE_EMAIL, FREE_PASSWORD in your environment
# NEVER hardcode real credentials in test plans

app:
  url: ${APP_URL}
  name: ${APP_NAME:-My App}
  stack: auto

auth:
  provider: supabase
  login_path: /auth           # Adjust to your auth page
  dashboard_path: /home       # Where users land after login
  accounts:
    admin:
      email: ${ADMIN_EMAIL}
      password: ${ADMIN_PASSWORD}
      role: admin
    free:
      email: ${FREE_EMAIL}
      password: ${FREE_PASSWORD}
      role: user
    guest: true  # Test anonymous/guest access

tests:
  smoke:
    - name: Homepage loads
      navigate: /
      assert:
        - element_exists: body
        - no_console_errors: true

    - name: Auth page loads
      navigate: ${auth.login_path}
      assert:
        - element_exists: body
        - no_console_errors: true

  auth:
    # Guest/Anonymous Tests
    - name: Guest can access public pages
      mode: guest
      steps:
        - navigate: /
        - snapshot: true
      assert:
        - element_exists: body
        - no_403_errors: true

    - name: Guest redirected from protected pages
      mode: guest
      steps:
        - navigate: ${auth.dashboard_path}
        - wait: 2000
      assert:
        - url_contains: ${auth.login_path}
      # OR for apps that show content:
      # assert:
      #   - element_exists: sign_in_prompt

    # Sign In Tests
    - name: Sign in form renders
      navigate: ${auth.login_path}
      assert:
        - element_exists: email_input
        - element_exists: password_input
        - element_exists: sign_in_button

    - name: Sign in with valid credentials
      account: free
      steps:
        - navigate: ${auth.login_path}
        - clear_auth: true  # Ensure signed out first
        - type:
            ref: email_input
            text: ${auth.accounts.free.email}
        - type:
            ref: password_input
            text: ${auth.accounts.free.password}
        - click:
            ref: sign_in_button
        - wait:
            url_contains: ${auth.dashboard_path}
            timeout: 10000
      assert:
        - url_contains: ${auth.dashboard_path}
        - element_exists: user_indicator  # Avatar, email, or logout button
        - no_console_errors: true

    - name: Sign in with invalid credentials
      steps:
        - navigate: ${auth.login_path}
        - clear_auth: true
        - type:
            ref: email_input
            text: invalid@test.com
        - type:
            ref: password_input
            text: wrongpassword
        - click:
            ref: sign_in_button
        - wait: 3000
      assert:
        - url_not_contains: ${auth.dashboard_path}
        - element_exists: error_message
      # OR check for text:
      # assert:
      #   - text_contains: "Invalid"

    # Session Persistence
    - name: Session persists after refresh
      requires: signed_in
      account: free
      steps:
        - navigate: ${auth.dashboard_path}
        - wait: 1000
        - refresh: true
        - wait: 2000
      assert:
        - url_contains: ${auth.dashboard_path}
        - element_exists: user_indicator

    - name: Session persists across tabs
      requires: signed_in
      account: free
      steps:
        - open_new_tab: true
        - navigate: ${auth.dashboard_path}
      assert:
        - element_exists: user_indicator

    # Sign Out
    - name: Sign out works
      requires: signed_in
      account: free
      steps:
        - navigate: ${auth.dashboard_path}
        - click:
            ref: user_menu
        - wait: 500
        - click:
            ref: sign_out_button
        - wait: 2000
      assert:
        - url_contains: ${auth.login_path}
      # OR:
      # assert:
      #   - element_not_exists: user_indicator

    - name: Cannot access protected routes after sign out
      requires: signed_out
      steps:
        - navigate: ${auth.dashboard_path}
        - wait: 2000
      assert:
        - url_contains: ${auth.login_path}

    # RLS Policy Tests (Supabase-specific)
    - name: Authenticated user can read own data
      account: free
      requires: signed_in
      steps:
        - navigate: /profile
        - wait: 2000
      assert:
        - element_exists: profile_data
        - no_403_errors: true
        - no_empty_state: true  # Data should load

    - name: Admin has elevated access
      account: admin
      requires: signed_in
      steps:
        - navigate: /admin
      assert:
        - no_403_errors: true
        - element_exists: admin_panel
      skip_if: no_admin_route

  # Optional: Sign Up Tests
  # signup:
  #   - name: Sign up form renders
  #     navigate: /auth/signup
  #     assert:
  #       - element_exists: email_input
  #       - element_exists: password_input
  #       - element_exists: sign_up_button
  #
  #   - name: Sign up with new account
  #     steps:
  #       - navigate: /auth/signup
  #       - type:
  #           ref: email_input
  #           text: newuser_${TIMESTAMP}@test.com
  #       - type:
  #           ref: password_input
  #           text: TestPassword123!
  #       - click:
  #           ref: sign_up_button
  #       - wait: 5000
  #     assert:
  #       - element_exists: verify_email_message
  #     # OR for auto-confirm:
  #     # assert:
  #     #   - url_contains: ${auth.dashboard_path}

settings:
  screenshot_on_failure: true
  screenshot_format: png
  timeout_default: 10000
  retry_failed: true
  retry_count: 2
  clear_storage_between_accounts: true
```

### assets/templates/basic.yaml

```yaml
# QA Patrol - Basic Template
# Level 1: Zero-config smoke test
# Usage: qa-patrol --plan basic.yaml --url https://your-app.com

app:
  url: ${APP_URL}  # Override with --url flag or set APP_URL env var
  name: ${APP_NAME:-My App}
  stack: auto  # auto-detect: expo-web | nextjs | spa | static

tests:
  smoke:
    - name: Homepage loads
      navigate: /
      assert:
        - element_exists: body
        - no_console_errors: true
      timeout: 10000

    - name: No critical console errors
      navigate: /
      assert:
        - no_console_errors: true
        - no_network_errors: true

    - name: Page has main content
      navigate: /
      assert:
        - element_exists: main
      fallback_assert:
        - element_exists: "#root"
        - element_exists: "#app"

    - name: Basic navigation
      navigate: /
      steps:
        - snapshot: true
        - find_links: true
      assert:
        - link_count_gte: 1

    - name: Page title exists
      navigate: /
      assert:
        - title_not_empty: true

    - name: No JavaScript errors
      navigate: /
      wait: 3000
      assert:
        - no_js_errors: true

  # Optional: Enable if paths are known
  # routes:
  #   - name: About page
  #     navigate: /about
  #     assert:
  #       - element_exists: main
  #       - status_code: 200
  #
  #   - name: 404 handling
  #     navigate: /this-page-does-not-exist-12345
  #     assert:
  #       - text_contains: "not found"

settings:
  screenshot_on_failure: true
  screenshot_format: png
  timeout_default: 10000
  retry_failed: false
  parallel: false  # Run tests sequentially for basic plan
```

### assets/templates/full-saas.yaml

```yaml
# QA Patrol - Full SaaS Template
# Level 3: Complete test plan for SaaS applications
# Usage: qa-patrol --plan full-saas.yaml
#
# SECURITY NOTES:
# - All credentials use ${env.VAR} interpolation - NEVER hardcode secrets
# - Static analysis scans YOUR codebase to help YOU find bugs
# - Secret detection patterns help identify exposed credentials for rotation
# - Data integrity checks query YOUR database to verify UI accuracy
# - All tests run locally - no data leaves your machine

app:
  url: ${APP_URL}
  name: ${APP_NAME:-My SaaS App}
  stack: auto  # expo-web | nextjs | spa | static
  repo_path: ${REPO_PATH:-./}  # For static analysis

auth:
  provider: ${AUTH_PROVIDER:-supabase}
  login_path: /auth
  signup_path: /auth/signup
  dashboard_path: /dashboard
  profile_path: /profile
  accounts:
    admin:
      email: ${ADMIN_EMAIL}
      password: ${ADMIN_PASSWORD}
      role: admin
    pro:
      email: ${PRO_EMAIL}
      password: ${PRO_PASSWORD}
      role: pro_user
      has_subscription: true
    free:
      email: ${FREE_EMAIL}
      password: ${FREE_PASSWORD}
      role: free_user
    guest: true

payments:
  provider: stripe
  mode: test
  pricing_path: /pricing
  success_path: /success
  tiers:
    - name: free
      features: ["Basic features", "5 items"]
    - name: pro
      button_ref: pro_subscribe
      price: 9.99
      interval: month
      features: ["All features", "Unlimited items", "Priority support"]
    - name: enterprise
      button_ref: enterprise_contact
      price: custom
      features: ["Custom integration", "SLA", "Dedicated support"]

database:
  provider: ${DB_PROVIDER:-supabase}
  # Connection for data integrity checks (optional)
  # connection_string: ${DATABASE_URL}

tests:
  smoke:
    - name: Homepage loads
      navigate: /
      assert:
        - element_exists: body
        - no_console_errors: true
        - load_time_under: 5000

    - name: All main routes accessible
      routes:
        - /
        - ${auth.login_path}
        - ${payments.pricing_path}
        - /about
        - /contact
      assert:
        - status_not_404: true
        - no_console_errors: true

    - name: Mobile viewport renders
      viewport: [375, 667]  # iPhone SE
      navigate: /
      assert:
        - element_exists: body
        - no_horizontal_scroll: true

    - name: SEO basics present
      navigate: /
      assert:
        - meta_title_exists: true
        - meta_description_exists: true
        - canonical_url_exists: true

  auth:
    # Full auth flow tests
    - name: Sign in flow (free user)
      account: free
      steps:
        - navigate: ${auth.login_path}
        - clear_auth: true
        - type: { ref: email_input, text: ${auth.accounts.free.email} }
        - type: { ref: password_input, text: ${auth.accounts.free.password} }
        - click: { ref: sign_in_button }
        - wait: { url_contains: ${auth.dashboard_path}, timeout: 10000 }
      assert:
        - url_contains: ${auth.dashboard_path}
        - element_exists: user_indicator

    - name: Session persistence
      requires: signed_in
      account: free
      steps:
        - refresh: true
        - wait: 2000
      assert:
        - element_exists: user_indicator
        - url_not_contains: ${auth.login_path}

    - name: Sign out clears session
      requires: signed_in
      account: free
      steps:
        - click: { ref: user_menu }
        - click: { ref: sign_out }
        - wait: 2000
        - navigate: ${auth.dashboard_path}
        - wait: 2000
      assert:
        - url_contains: ${auth.login_path}

    - name: Admin access control
      account: admin
      steps:
        - sign_in: admin
        - navigate: /admin
      assert:
        - element_exists: admin_panel
        - no_403_errors: true

    - name: Non-admin blocked from admin
      account: free
      steps:
        - sign_in: free
        - navigate: /admin
      assert:
        - element_not_exists: admin_panel
      # Could be 403 or redirect:
      assert_any:
        - status_code: 403
        - url_contains: ${auth.dashboard_path}

  payments:
    - name: Pricing page displays all tiers
      navigate: ${payments.pricing_path}
      assert:
        - element_exists: free_tier
        - element_exists: pro_tier
        - text_contains: "$9.99"

    - name: Pro checkout creates Stripe session
      requires: signed_in
      account: free
      steps:
        - navigate: ${payments.pricing_path}
        - click: { ref: pro_subscribe }
        - wait: { url_contains: checkout.stripe.com, timeout: 15000 }
      assert:
        - url_contains: checkout.stripe.com

    - name: Pro user sees upgraded UI
      account: pro
      requires: has_subscription
      steps:
        - sign_in: pro
        - navigate: ${auth.dashboard_path}
      assert:
        - element_exists: pro_badge
        - element_not_exists: upgrade_prompt

    - name: Free user sees upgrade prompts
      account: free
      steps:
        - sign_in: free
        - navigate: ${auth.dashboard_path}
      assert:
        - element_exists: upgrade_prompt
        - element_not_exists: pro_badge

  data_integrity:
    # Compare DB values to UI
    - name: User count matches
      query: "SELECT COUNT(*) as count FROM users WHERE deleted_at IS NULL"
      ui_path: /admin/users
      ui_selector: "[data-testid='user-count']"
      tolerance: 0
      requires: admin_access

    - name: Revenue calculation accurate
      query: |
        SELECT SUM(amount) as total 
        FROM payments 
        WHERE status = 'completed' 
        AND created_at > NOW() - INTERVAL '30 days'
      ui_path: /admin/dashboard
      ui_selector: "[data-testid='monthly-revenue']"
      tolerance: 0.01  # 1% tolerance for rounding
      requires: admin_access

    - name: Feature flags match config
      query: "SELECT * FROM feature_flags WHERE enabled = true"
      ui_path: /admin/features
      assert:
        - db_ui_match: true

  feature_tests:
    # Core feature tests
    - name: Create new item
      requires: signed_in
      account: free
      steps:
        - navigate: ${auth.dashboard_path}
        - click: { ref: create_button }
        - type: { ref: item_name, text: "Test Item ${TIMESTAMP}" }
        - click: { ref: save_button }
        - wait: 2000
      assert:
        - text_contains: "Test Item"
        - element_exists: item_card

    - name: Edit item
      requires: signed_in
      requires: has_item
      account: free
      steps:
        - navigate: ${auth.dashboard_path}
        - click: { ref: first_item }
        - click: { ref: edit_button }
        - clear: { ref: item_name }
        - type: { ref: item_name, text: "Updated Item ${TIMESTAMP}" }
        - click: { ref: save_button }
        - wait: 2000
      assert:
        - text_contains: "Updated Item"

    - name: Delete item
      requires: signed_in
      requires: has_item
      account: free
      steps:
        - navigate: ${auth.dashboard_path}
        - click: { ref: first_item }
        - click: { ref: delete_button }
        - click: { ref: confirm_delete }
        - wait: 2000
      assert:
        - element_not_exists: deleted_item
        - text_contains: "deleted"

    - name: Search works
      requires: signed_in
      account: free
      steps:
        - navigate: ${auth.dashboard_path}
        - type: { ref: search_input, text: "test query" }
        - wait: 1000
      assert:
        - element_exists: search_results
        - no_console_errors: true

    - name: Pagination works
      requires: signed_in
      requires: many_items
      account: free
      steps:
        - navigate: ${auth.dashboard_path}
        - scroll_to: { ref: pagination }
        - click: { ref: next_page }
        - wait: 1000
      assert:
        - url_contains: "page=2"
        - element_exists: item_list

  static_analysis:
    # PURPOSE: These patterns help YOU find bugs in YOUR OWN codebase
    # Secret detection patterns help identify accidentally exposed credentials
    # so they can be rotated - same approach as GitHub secret scanning
    scan_path: ${app.repo_path}/src
    patterns:
      # Critical - SECRET DETECTION (helps devs find & rotate leaked secrets)
      # These patterns identify exposed credentials in YOUR code so you can fix them
      - name: Exposed API keys
        grep: "(sk_live_|pk_live_|SUPABASE_SERVICE_ROLE|api[_-]?key\\s*=\\s*['\"][a-zA-Z0-9]{20,})"
        severity: critical
        purpose: "Detect accidentally committed API keys for rotation"
        
      - name: Hardcoded credentials
        grep: "(password|secret)\\s*[:=]\\s*['\"][^'\"]{8,}"
        exclude_grep: "(test|example|placeholder)"
        severity: critical
        purpose: "Detect hardcoded passwords that should use env vars"

      # High
      - name: Alert.alert without Platform guard
        grep: "Alert\\.alert"
        exclude_grep: "Platform\\.OS"
        severity: high
        applies_to: expo-web
        fix_hint: "Use Platform.OS check or cross-platform alert"

      - name: Linking.openURL usage
        grep: "Linking\\.openURL"
        severity: high
        applies_to: expo-web
        fix_hint: "May fail in Modal on web; use window.open fallback"

      - name: Console.log in production
        grep: "console\\.log"
        exclude_path: ["*.test.*", "*.spec.*", "debug/"]
        severity: medium

      # Medium
      - name: TODO/FIXME comments
        grep: "(TODO|FIXME|HACK|XXX):"
        severity: low
        report_count: true

      - name: TypeScript any usage
        grep: ":\\s*any\\b"
        severity: low
        report_count: true

      - name: Disabled ESLint rules
        grep: "eslint-disable"
        severity: low
        report_count: true

  performance:
    - name: Homepage loads under 3s
      navigate: /
      assert:
        - load_time_under: 3000

    - name: Dashboard loads under 5s
      requires: signed_in
      account: free
      navigate: ${auth.dashboard_path}
      assert:
        - load_time_under: 5000

    - name: No large bundle warnings
      navigate: /
      check_console: true
      assert:
        - console_not_contains: "large bundle"
        - console_not_contains: "chunk too large"

  accessibility:
    - name: Homepage passes basic a11y
      navigate: /
      assert:
        - has_lang_attribute: true
        - images_have_alt: true
        - buttons_have_labels: true

    - name: Forms have labels
      navigate: ${auth.login_path}
      assert:
        - inputs_have_labels: true
        - form_has_submit: true

  security:
    - name: HTTPS enforced
      navigate: http://${app.url.replace('https://', '')}
      assert:
        - redirected_to_https: true

    - name: No sensitive data in URL
      navigate: ${auth.login_path}
      steps:
        - type: { ref: email_input, text: "test@example.com" }
        - type: { ref: password_input, text: "password123" }
        - click: { ref: sign_in_button }
      assert:
        - url_not_contains: "password"
        - url_not_contains: "token"

settings:
  screenshot_on_failure: true
  screenshot_format: png
  timeout_default: 10000
  retry_failed: true
  retry_count: 2
  parallel: false  # Sequential for data integrity
  clear_storage_between_tests: false
  clear_storage_between_accounts: true
  generate_json_report: true
  generate_markdown_report: true
```

### assets/templates/payments-stripe.yaml

```yaml
# QA Patrol - Stripe Payments Template
# Level 2: Payment flow testing for Stripe-integrated apps
# Usage: qa-patrol --plan payments-stripe.yaml --url https://your-app.com
#
# SECURITY: All credentials use ${env.VAR} interpolation
# Test cards are Stripe's PUBLIC test card numbers (not real cards)
# NEVER use live mode in automated tests
# Set FREE_EMAIL, FREE_PASSWORD in your environment for auth

app:
  url: ${APP_URL}
  name: ${APP_NAME:-My App}
  stack: auto

auth:
  provider: ${AUTH_PROVIDER:-supabase}
  login_path: /auth
  accounts:
    free:
      email: ${FREE_EMAIL}
      password: ${FREE_PASSWORD}

payments:
  provider: stripe
  mode: test  # test | live (never use live in automated tests!)
  pricing_path: /pricing
  success_path: /success
  cancel_path: /pricing
  
  # Stripe test card numbers
  test_cards:
    success: "4242424242424242"
    decline: "4000000000000002"
    requires_auth: "4000002500003155"
  
  tiers:
    - name: pro
      button_ref: pro_subscribe_button
      price_text: "$9.99/month"
    - name: max
      button_ref: max_subscribe_button
      price_text: "$19.99/month"
    - name: lifetime
      button_ref: lifetime_buy_button
      price_text: "$99.99"
      one_time: true

tests:
  smoke:
    - name: Pricing page loads
      navigate: ${payments.pricing_path}
      assert:
        - element_exists: body
        - no_console_errors: true

    - name: Pricing tiers displayed
      navigate: ${payments.pricing_path}
      assert:
        - element_exists: pro_tier
        - element_exists: max_tier
        - text_contains: ${payments.tiers[0].price_text}

  payments:
    # Checkout Creation Tests
    - name: Pro checkout redirects to Stripe
      requires: signed_in
      account: free
      tier: pro
      steps:
        - navigate: ${payments.pricing_path}
        - click:
            ref: ${payments.tiers[0].button_ref}
        - wait:
            url_contains: checkout.stripe.com
            timeout: 15000
      assert:
        - url_contains: checkout.stripe.com
        - element_exists: cardNumber  # Stripe's card input

    - name: Max checkout redirects to Stripe
      requires: signed_in
      account: free
      tier: max
      steps:
        - navigate: ${payments.pricing_path}
        - click:
            ref: ${payments.tiers[1].button_ref}
        - wait:
            url_contains: checkout.stripe.com
            timeout: 15000
      assert:
        - url_contains: checkout.stripe.com

    - name: Lifetime checkout redirects to Stripe
      requires: signed_in
      account: free
      tier: lifetime
      steps:
        - navigate: ${payments.pricing_path}
        - click:
            ref: ${payments.tiers[2].button_ref}
        - wait:
            url_contains: checkout.stripe.com
            timeout: 15000
      assert:
        - url_contains: checkout.stripe.com

    # Guest Checkout Behavior
    - name: Guest prompted to sign in before checkout
      mode: guest
      steps:
        - navigate: ${payments.pricing_path}
        - click:
            ref: ${payments.tiers[0].button_ref}
        - wait: 3000
      assert:
        - url_contains: ${auth.login_path}
      # OR for inline auth:
      # assert:
      #   - element_exists: sign_in_modal

    # Checkout Completion (requires Stripe test mode)
    - name: Successful payment flow
      requires: signed_in
      account: free
      tier: pro
      skip_if: live_mode  # Never auto-complete in live mode
      steps:
        - navigate: ${payments.pricing_path}
        - click:
            ref: ${payments.tiers[0].button_ref}
        - wait:
            url_contains: checkout.stripe.com
            timeout: 15000
        # In Stripe checkout:
        - type:
            ref: cardNumber
            text: ${payments.test_cards.success}
        - type:
            ref: cardExpiry
            text: "12/28"
        - type:
            ref: cardCvc
            text: "123"
        - type:
            ref: billingName
            text: "Test User"
        - click:
            ref: submitButton  # "Pay" or "Subscribe" button
        - wait:
            url_contains: ${payments.success_path}
            timeout: 30000
      assert:
        - url_contains: ${payments.success_path}
        - text_contains: "success"
      cleanup:
        - cancel_subscription: true  # Clean up test subscription

    # Cancel Flow
    - name: Cancel from Stripe checkout returns to app
      requires: signed_in
      account: free
      steps:
        - navigate: ${payments.pricing_path}
        - click:
            ref: ${payments.tiers[0].button_ref}
        - wait:
            url_contains: checkout.stripe.com
            timeout: 15000
        - click:
            ref: back_button  # Stripe's back/cancel link
        - wait: 3000
      assert:
        - url_contains: ${app.url}
        - url_contains: ${payments.cancel_path}

    # Customer Portal (if enabled)
    - name: Customer portal accessible
      requires: signed_in
      requires: has_subscription
      account: subscribed_user
      steps:
        - navigate: /account
        - click:
            ref: manage_subscription_button
        - wait:
            url_contains: billing.stripe.com
            timeout: 15000
      assert:
        - url_contains: billing.stripe.com
      skip_if: no_customer_portal

  # Webhook Verification (manual check)
  webhooks:
    - name: Webhook endpoint responds
      type: api_check
      method: POST
      url: ${app.url}/api/webhooks/stripe
      headers:
        Content-Type: application/json
      body: '{"type": "ping"}'
      assert:
        - status_code: 400  # Should reject invalid signature
        - not_status_code: 500  # Should not error
      note: "Webhook signature verification working if 400 returned"

  # Price Accuracy
  pricing_accuracy:
    - name: Pro price matches expected
      navigate: ${payments.pricing_path}
      assert:
        - text_contains: "$9.99"
        - text_contains: "month"

    - name: No hidden fees displayed
      navigate: ${payments.pricing_path}
      assert:
        - text_not_contains: "processing fee"
        - text_not_contains: "additional charge"

settings:
  screenshot_on_failure: true
  screenshot_format: png
  timeout_default: 15000
  stripe_timeout: 30000  # Stripe can be slow
  never_use_live_cards: true  # Safety check
  cleanup_test_subscriptions: true
```

