---
name: JWT
slug: jwt
version: 1.0.1
description: Implement secure JWT authentication with proper validation, token lifecycle, and key management.
metadata: {"clawdbot":{"emoji":"🔐","os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Algorithm selection | `algorithms.md` |
| Token lifecycle | `lifecycle.md` |
| Validation checklist | `validation.md` |
| Common attacks | `attacks.md` |

## Security Fundamentals

- JWTs are signed, not encrypted—anyone can decode and read the payload; never store secrets in it
- Always verify signature before trusting claims—decode without verify is useless for auth
- The `alg: none` attack: reject tokens with algorithm "none"—some libraries accepted unsigned tokens
- Use strong secrets: HS256 needs 256+ bit key; short secrets are brute-forceable

## Algorithm Choice

- HS256 (HMAC): symmetric, same key signs and verifies—good for single service
- RS256 (RSA): asymmetric, private key signs, public verifies—good for distributed systems
- ES256 (ECDSA): smaller signatures than RSA, same security—preferred for size-sensitive cases
- Never let the token dictate algorithm—verify against expected algorithm server-side

## Required Claims

- `exp` (expiration): always set and verify—tokens without expiry live forever
- `iat` (issued at): when token was created—useful for invalidation policies
- `nbf` (not before): token not valid until this time—for scheduled access
- Clock skew: allow 30-60 seconds leeway when verifying time claims

## Audience & Issuer

- `iss` (issuer): who created the token—verify to prevent cross-service token theft
- `aud` (audience): intended recipient—API should reject tokens for other audiences
- `sub` (subject): who the token represents—typically user ID
- Token confusion attack: without aud/iss validation, token for Service A works on Service B

## Token Lifecycle

- Access tokens: short-lived (5-15 min)—limits damage if stolen
- Refresh tokens: longer-lived, stored securely—used only to get new access tokens
- Refresh token rotation: issue new refresh token on each use, invalidate old one
- Revocation is hard—JWTs are stateless; use short expiry + refresh, or maintain blacklist

## Storage

- httpOnly cookie: immune to XSS, but needs CSRF protection
- localStorage: vulnerable to XSS, but simpler for SPAs
- Memory only: most secure, but lost on page refresh
- Never store in URL parameters—visible in logs, history, referrer headers

## Validation Checklist

- Verify signature with correct algorithm (don't trust header's alg)
- Check `exp` is in future (with clock skew tolerance)
- Check `iat` is not unreasonably old (optional policy)
- Verify `iss` matches expected issuer
- Verify `aud` includes your service
- Check `nbf` if present

## Common Mistakes

- Storing sensitive data in payload—it's just base64, not encrypted
- Huge payloads—JWTs go in headers; many servers limit header size to 8KB
- No expiration—indefinite tokens are security nightmares
- Same secret across environments—dev tokens work in production
- Logging tokens—they're credentials; treat as passwords

## Key Rotation

- Use `kid` (key ID) claim to identify which key signed the token
- JWKS (JSON Web Key Set) endpoint for public key distribution
- Overlap period: accept old key while transitioning to new
- After rotation, old tokens still valid until they expire—plan accordingly

## Implementation

- Use established libraries—don't implement JWT parsing yourself
- Libraries: `jsonwebtoken` (Node), `PyJWT` (Python), `java-jwt` (Java), `golang-jwt` (Go)
- Middleware should reject invalid tokens early—before any business logic

## [Additional Markdown]

### algorithms.md

# Algorithm Traps

## Algorithm Confusion Attack

- Token says `alg: HS256`, server uses RS256 key as HMAC secret—forged token validates
- NEVER use token's `alg` header to select algorithm—server must enforce
- `algorithms: ['RS256']` in verify options—explicit allowlist
- Some libraries default to trusting header—check your library

## HS256 Traps

- Same secret for sign and verify—if verify key leaks, attacker can forge
- Secret must be 256+ bits—short secrets brute-forceable
- Secret in environment variable—not in code
- Rotating secret invalidates ALL existing tokens instantly

## RS256/ES256 Traps

- Private key signs, public key verifies—don't swap
- Public key can be shared—but attackers knowing it doesn't help them forge
- Key length matters: RSA 2048 minimum, 4096 recommended
- ECDSA (ES256) has smaller signatures—better for size-constrained cases

## `none` Algorithm Attack

- `alg: none` + no signature = unsigned token accepted by vulnerable libraries
- Most modern libraries reject by default—but verify yours
- Never allow `none` in algorithm allowlist
- Test by sending `alg: none` token to your service

## Key ID Traps

- `kid` header identifies which key—useful for rotation
- `kid` is untrusted input—validate against known key IDs
- Missing `kid` should use default—not error for backwards compatibility
- JWKS endpoint must be over HTTPS—attacker could inject keys

## Key Confusion

- Using private key for verification—different behavior than expected
- RSA vs ECDSA key format different—loading wrong type fails silently or oddly
- PEM vs JWK format—libraries handle both but not interchangeably

### attacks.md

# Common Attacks and Mitigations

## Algorithm Confusion

- **Attack:** Change `alg` from RS256 to HS256, sign with public key
- **Why it works:** Server uses public key as HMAC secret
- **Mitigation:** Never trust `alg` header—enforce expected algorithm server-side

## None Algorithm

- **Attack:** Set `alg: none`, remove signature entirely
- **Why it works:** Some libraries accept unsigned tokens
- **Mitigation:** Reject `none` explicitly, test your library

## Token Theft via XSS

- **Attack:** XSS steals token from localStorage or JavaScript variable
- **Why it works:** JavaScript can read non-httpOnly storage
- **Mitigation:** httpOnly cookie, or accept risk with short expiry + refresh rotation

## Token Theft via MITM

- **Attack:** Intercept token over non-HTTPS connection
- **Why it works:** Token sent in clear text
- **Mitigation:** HTTPS only, HSTS, never send token over HTTP

## Replay Attack

- **Attack:** Captured valid token reused by attacker
- **Why it works:** JWT valid until expiry, no way to detect replay
- **Mitigation:** Short expiry, bind to client (IP/fingerprint), one-time tokens for critical ops

## CSRF with Cookie

- **Attack:** Malicious site triggers request, browser sends cookie automatically
- **Why it works:** Cookies attach to requests regardless of origin
- **Mitigation:** SameSite=Strict, CSRF token in header, verify Origin

## Brute Force Secret

- **Attack:** Try common passwords as HS256 secret
- **Why it works:** Weak secrets are guessable
- **Mitigation:** 256+ bit random secret, rate limit, monitor for attempts

## Payload Tampering

- **Attack:** Modify payload, hope server doesn't verify
- **Why it works:** Only if server decodes without verify
- **Mitigation:** Always verify signature BEFORE trusting claims

## Key Confusion in JWKS

- **Attack:** Register malicious public key in JWKS endpoint
- **Why it works:** Server accepts attacker's key
- **Mitigation:** JWKS over HTTPS only, validate `kid` against allowlist

### lifecycle.md

# Token Lifecycle Traps

## Expiration Traps

- No `exp` claim = token valid forever—always set expiration
- `exp` is seconds since epoch, not milliseconds—common mistake
- Clock skew between servers—allow 30-60s tolerance
- Token valid until `exp` even after password change—revocation needed

## Refresh Token Traps

- Long-lived refresh token = high value target—store more securely than access token
- Refresh token rotation: issue new on each use, invalidate old
- Stolen refresh token without rotation = unlimited access
- Refresh endpoint should be rate-limited—attacker tries stolen token

## Revocation Traps

- JWTs are stateless—can't truly revoke without server-side state
- Blacklist approach: check token ID against revoked list—adds latency
- Short expiry + refresh mitigates—but gap between revoke and expiry exists
- User logout should invalidate refresh token—not just delete client-side

## Issuance Traps

- `iat` claim for issued-at—useful for "tokens before this date invalid"
- Replay attack: captured token reused—short expiry limits window
- Token per device vs single token—security vs UX tradeoff
- Re-authentication for sensitive ops—don't rely on old token

## Session Management Traps

- Multiple devices = multiple tokens—revoking one shouldn't revoke all (or should it?)
- "Log out everywhere" needs server-side tracking
- Session identifier in token vs token ID—different revocation granularity
- Background refresh before expiry—or user sees expiration mid-action

## Storage Lifecycle Traps

- httpOnly cookie survives page refresh—localStorage too but XSS-vulnerable
- Memory-only = lost on refresh—re-auth or use refresh token
- Cookie expiry independent of JWT expiry—can mismatch
- Clear on logout: cookie + localStorage + memory—all three

### validation.md

# Validation Traps

## Signature Verification Traps

- Decode without verify = reading claims without checking authenticity—useless for auth
- Verify with wrong key = invalid signature for valid token—check key first
- Algorithm must be enforced server-side—never trust token's `alg` claim
- Empty signature with `alg: none`—reject explicitly

## Time Claim Traps

- `exp` in past = expired—but clock skew causes false rejections
- `nbf` (not before) in future = not yet valid—less common but exists
- `iat` too far in past = suspicious—policy decision
- All time claims in seconds, not milliseconds—easy mistake

## Audience/Issuer Traps

- Missing `aud` check = token for Service A works on Service B
- `aud` can be string or array—handle both
- `iss` must match expected issuer exactly—including trailing slash
- Multiple issuers (federated auth) need explicit allowlist

## Claims Validation Traps

- `sub` (subject) exists but user deleted—check user still valid
- Custom claims untrusted like any input—validate/sanitize
- Nested claims need deep validation—don't assume structure
- Claim exists but empty string—truthy check passes, validation fails

## Error Handling Traps

- Don't reveal why validation failed—"invalid token" not "wrong issuer"
- Expired vs invalid = same HTTP 401—don't distinguish for attacker
- Logging token = logging credential—mask or hash in logs
- Catch library-specific exceptions—each throws differently

## Order of Operations Traps

- Decode claims BEFORE verify = acting on unsigned data
- Verify first, then check claims—signature proves claims unmodified
- Database lookup with unverified `sub`—attacker controls lookup
- Rate limit before validation—expensive verify is DoS vector


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "jwt",
  "displayName": "JWT",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771080850587,
    "commit": "https://github.com/openclaw/skills/commit/a37fa3f1216a6905be36ae26506984dec34c443a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770687933662,
      "commit": "https://github.com/openclaw/skills/commit/5078bee40290381998fb65242aa186e2b196ffca"
    }
  ]
}
```

