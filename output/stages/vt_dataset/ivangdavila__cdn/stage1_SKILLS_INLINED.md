---
name: CDN
slug: cdn
description: Configure, optimize, and troubleshoot CDN deployments with caching strategies, security hardening, and multi-provider management.
---

## When to Use

User wants to set up, optimize, or debug a CDN. Covers provider selection, caching, security, and performance monitoring.

## Quick Reference

| Topic | File |
|-------|------|
| Provider comparison & CLIs | `providers.md` |
| Security hardening | `security.md` |
| Caching strategies | `caching.md` |
| Troubleshooting | `troubleshooting.md` |

## Core Capabilities

1. **Provider selection** — Compare Cloudflare, CloudFront, Bunny, Fastly based on use case, traffic, budget
2. **Cache configuration** — Set optimal cache-control headers, TTLs, cache keys
3. **Security setup** — SSL/TLS, WAF rules, DDoS protection, origin shielding
4. **Performance monitoring** — Cache hit ratios, TTFB, regional latency
5. **Invalidation** — Purge strategies, CI/CD integration, tagged invalidation
6. **Cost optimization** — Bandwidth analysis, tier recommendations, multi-CDN strategies
7. **Troubleshooting** — Debug cache misses, stale content, origin overload

## Cache-Control Checklist

Before deploying, verify:
- [ ] Hashed assets (JS/CSS) → `Cache-Control: public, max-age=31536000, immutable`
- [ ] HTML pages → Short TTL or `no-cache` with revalidation
- [ ] Images → Long TTL with content-based URLs or versioning
- [ ] API responses → Usually `no-store` unless explicitly cacheable
- [ ] User-specific content → `private` or `no-store`

## Security Checklist

- [ ] TLS 1.2+ enforced, weak ciphers disabled
- [ ] HSTS enabled with appropriate max-age
- [ ] Origin IPs hidden, authenticated origin pulls configured
- [ ] Rate limiting on sensitive endpoints (login, API)
- [ ] Security headers: CSP, X-Frame-Options, X-Content-Type-Options

## Common Mistakes

- Caching user-specific responses (auth tokens, personalized content)
- Using `max-age` without `immutable` for versioned assets
- Purging entire cache instead of targeted paths
- Ignoring `Vary` headers (cache poisoning risk)
- Origin not rejecting direct access (bypassing CDN protections)

## Decision: Do I Need a CDN?

Ask about:
- Geographic distribution of users
- Current page load times and Core Web Vitals
- Static vs dynamic content ratio
- Traffic volume and patterns

If users are mostly local and traffic is low → CDN may add complexity without benefit.
If global users OR heavy static assets OR need DDoS protection → CDN adds value.

## [Additional Markdown]

### caching.md

# CDN Caching Strategies

## Cache-Control Header Reference

| Directive | Meaning |
|-----------|---------|
| `public` | Any cache can store |
| `private` | Only browser can cache (not CDN) |
| `no-cache` | Must revalidate before using cached copy |
| `no-store` | Never cache at all |
| `max-age=N` | Cache for N seconds |
| `s-maxage=N` | CDN cache time (overrides max-age for CDN) |
| `immutable` | Content will never change (skip revalidation) |
| `stale-while-revalidate=N` | Serve stale while fetching fresh |
| `stale-if-error=N` | Serve stale if origin fails |

## Recommended Headers by Content Type

### Static Assets (JS, CSS with hash in filename)
```
Cache-Control: public, max-age=31536000, immutable
```
- 1 year cache (365 days)
- `immutable` prevents revalidation requests

### Images (with content-based URLs)
```
Cache-Control: public, max-age=31536000, immutable
```

### HTML Pages
```
Cache-Control: no-cache
# or
Cache-Control: public, max-age=0, must-revalidate
```
- Always revalidate to get fresh content
- Use ETags for efficient revalidation

### API Responses (cacheable)
```
Cache-Control: public, s-maxage=60, stale-while-revalidate=300
```
- CDN caches for 60s
- Serves stale for 5min while revalidating

### User-Specific Content
```
Cache-Control: private, no-store
```
- Never cache at CDN edge

## Cache Key Design

Default cache key: `scheme + host + path + query`

### Optimize Cache Keys
```
# Strip tracking parameters
?utm_source=x&utm_campaign=y → ignore these in cache key

# Normalize query parameter order
?b=2&a=1 → ?a=1&b=2

# Include relevant headers in key (carefully)
Vary: Accept-Encoding, Accept-Language
```

### Cache Key Pitfalls
- Including cookies in cache key → cache fragmentation
- Ignoring important query params → serving wrong content
- Not normalizing → duplicate cache entries

## Invalidation Strategies

### Versioned URLs (Best)
```
/assets/app.a1b2c3d4.js  # Hash in filename
/images/logo.v2.png       # Version in filename
```
- No invalidation needed
- New version = new URL = new cache entry

### Surrogate Keys / Tags
```
# Tag content at origin
Surrogate-Key: product-123 category-shoes homepage

# Purge by tag
curl -X POST "cdn.api/purge" -d '{"tags":["product-123"]}'
```
- Purge all content with specific tag
- More precise than path-based purging

### Path-Based Purging
```
# Purge specific paths
/images/*
/products/shoe-123.html
```
- Use when versioning not possible
- More expensive at scale

### Full Purge (Last Resort)
- Clears entire cache
- Causes origin traffic spike
- Only use for emergencies

## Performance Optimization

### Pre-warming Cache
After deploy, request critical assets from multiple edge locations:
```bash
# Hit from different regions
curl -H "X-Edge-Location: US-East" https://cdn.example.com/app.js
curl -H "X-Edge-Location: EU-West" https://cdn.example.com/app.js
```

### Stale-While-Revalidate
Serve cached content immediately while fetching fresh:
```
Cache-Control: max-age=60, stale-while-revalidate=3600
```
- Users always get fast response
- Fresh content fetched in background

### Connection Coalescing
- Keep-alive connections to origin
- HTTP/2 multiplexing
- Reduces origin latency

### providers.md

# CDN Providers Comparison

## Major Providers

| Provider | Best For | CLI | Free Tier |
|----------|----------|-----|-----------|
| **Cloudflare** | General web, DDoS protection | `wrangler`, API | Generous free tier |
| **AWS CloudFront** | AWS ecosystem, S3 integration | `aws cloudfront` | 1TB/month free (first year) |
| **Bunny CDN** | Cost-effective, simple | API, dashboard | No free tier, but cheap |
| **Fastly** | Real-time purging, edge compute | `fastly` CLI | Limited free tier |
| **Vercel/Netlify** | JAMstack, static sites | Built-in | Generous for static |

## CLI Quick Reference

### Cloudflare
```bash
# Purge cache
curl -X POST "https://api.cloudflare.com/client/v4/zones/{zone_id}/purge_cache" \
  -H "Authorization: Bearer $CF_TOKEN" \
  -d '{"purge_everything":true}'

# Purge specific URLs
curl -X POST "https://api.cloudflare.com/client/v4/zones/{zone_id}/purge_cache" \
  -H "Authorization: Bearer $CF_TOKEN" \
  -d '{"files":["https://example.com/styles.css"]}'
```

### AWS CloudFront
```bash
# Create invalidation
aws cloudfront create-invalidation \
  --distribution-id EDFDVBD6EXAMPLE \
  --paths "/images/*" "/css/*"

# Check invalidation status
aws cloudfront get-invalidation \
  --distribution-id EDFDVBD6EXAMPLE \
  --id IDFDVBD6EXAMPLE
```

### Bunny CDN
```bash
# Purge URL
curl -X POST "https://api.bunny.net/purge?url=https://example.com/image.jpg" \
  -H "AccessKey: $BUNNY_API_KEY"

# Purge entire pull zone
curl -X POST "https://api.bunny.net/pullzone/{id}/purgeCache" \
  -H "AccessKey: $BUNNY_API_KEY"
```

## Provider Selection Matrix

| Requirement | Recommended |
|-------------|-------------|
| Tight AWS integration | CloudFront |
| Best free tier | Cloudflare |
| Lowest cost at scale | Bunny |
| Edge computing needs | Cloudflare Workers, Fastly Compute |
| Real-time purging (<1s) | Fastly |
| Simple static hosting | Vercel, Netlify, Cloudflare Pages |
| Enterprise with SLA | Akamai, Fastly |

## Cost Estimation

Typical costs per 1TB bandwidth:
- Cloudflare Pro: ~$20/month flat
- CloudFront: ~$85 (varies by region)
- Bunny: ~$10
- Fastly: ~$100+

For accurate estimates, calculate:
1. Monthly bandwidth (GB)
2. Number of requests
3. Geographic distribution (some regions cost more)
4. Features needed (WAF, image optimization, etc.)

## Multi-CDN Strategy

When to use multiple CDNs:
- Traffic exceeds single provider limits
- Need geographic redundancy
- Different CDNs for different content types

Implementation:
1. DNS-based routing (Cloudflare Load Balancing, Route 53)
2. Origin-side logic for content routing
3. Monitoring to detect and failover on degradation

### security.md

# CDN Security Hardening

## SSL/TLS Configuration

### Minimum Requirements
- TLS 1.2+ only (disable TLS 1.0, 1.1)
- Disable weak ciphers (RC4, 3DES, CBC mode ciphers)
- Enable HSTS: `Strict-Transport-Security: max-age=31536000; includeSubDomains`
- Use modern certificate (RSA 2048+ or ECDSA)

### Certificate Management
- Monitor expiration dates (alert at 30, 14, 7 days)
- Automate renewal via ACME/Let's Encrypt
- Verify propagation to all edge nodes after renewal

## Origin Protection

### Hide Origin IP
- Never expose origin server IP in DNS
- Use CDN's origin shield feature
- Configure firewall to only accept CDN IPs

### Authenticated Origin Pulls
```
# Cloudflare: Authenticated Origin Pulls
# Origin verifies requests come from Cloudflare using client cert

# CloudFront: Custom header
# Add secret header in CloudFront, validate at origin
X-Origin-Verify: your-secret-token
```

### Origin Firewall Rules
```bash
# Only allow CDN IPs (example for Cloudflare)
# Get current IPs: https://www.cloudflare.com/ips/
iptables -A INPUT -p tcp --dport 443 -s 103.21.244.0/22 -j ACCEPT
iptables -A INPUT -p tcp --dport 443 -j DROP
```

## DDoS & Rate Limiting

### Rate Limiting Rules
| Endpoint | Threshold | Action |
|----------|-----------|--------|
| `/login` | 5 req/min per IP | Challenge/block |
| `/api/*` | 100 req/min per IP | Throttle |
| `/signup` | 3 req/min per IP | Challenge |
| General | 1000 req/min per IP | Log, then block |

### Bot Management
- Allow legitimate bots (Googlebot, Bingbot) via user-agent + IP verification
- Challenge suspicious patterns (headless browsers, rapid requests)
- Block known bad bot signatures

## WAF Configuration

### OWASP Core Rule Set
Enable these rule categories:
- SQL Injection (SQLi)
- Cross-Site Scripting (XSS)
- Local File Inclusion (LFI)
- Remote Code Execution (RCE)
- Protocol violations

### Custom Rules
```
# Block requests with suspicious patterns
if (request.uri contains "wp-admin" and not client.ip in whitelist) {
  block
}

# Require specific headers for API
if (request.uri starts_with "/api/" and not request.headers["X-API-Key"]) {
  return 403
}
```

## Security Headers

Add these via CDN edge:
```
# Content Security Policy
Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'

# Prevent clickjacking
X-Frame-Options: DENY

# Prevent MIME sniffing
X-Content-Type-Options: nosniff

# Referrer policy
Referrer-Policy: strict-origin-when-cross-origin

# Permissions policy
Permissions-Policy: geolocation=(), microphone=()
```

## Cache Security

### Prevent Cache Poisoning
- Normalize cache keys (strip tracking params)
- Validate `Vary` headers
- Never cache based on user-controllable headers without validation

### Sensitive Data
- **NEVER cache:** Auth responses, tokens, user-specific data
- Use `Cache-Control: no-store` for sensitive endpoints
- Audit cache keys regularly

### troubleshooting.md

# CDN Troubleshooting

## "Why Isn't This Cached?"

### Diagnostic Steps
1. Check response headers:
```bash
curl -I https://example.com/asset.js
# Look for:
# - Cache-Control header
# - CF-Cache-Status (Cloudflare)
# - X-Cache (CloudFront)
# - Age header
```

2. Common cache status values:
| Status | Meaning |
|--------|---------|
| HIT | Served from cache |
| MISS | Fetched from origin, now cached |
| EXPIRED | Was cached, TTL expired |
| BYPASS | Cache intentionally skipped |
| DYNAMIC | Not eligible for caching |

3. Check for cache-busting factors:
- `Set-Cookie` in response
- `Cache-Control: no-store` or `private`
- `Vary` header with high-cardinality values
- Query strings (some CDNs ignore by default)

### Common Causes
| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| Always MISS | `no-store` header | Fix origin Cache-Control |
| BYPASS | Set-Cookie present | Remove cookie from cacheable responses |
| Low hit ratio | Query string variations | Normalize cache key |
| DYNAMIC | Page rules excluding | Review CDN page rules |

## "Users See Stale Content"

### After Deploy
1. Verify invalidation completed:
```bash
# Cloudflare: check purge status
# CloudFront: check invalidation status
aws cloudfront get-invalidation --distribution-id XXX --id YYY
```

2. Check multiple edge locations:
```bash
# Use VPN or online tools to test from different regions
curl -H "Cache-Control: no-cache" https://example.com/app.js
```

3. Browser cache vs CDN cache:
- CDN purged but browser still has old version
- Solution: versioned filenames or `Clear-Site-Data` header

### Content Not Updating
1. Check `max-age` isn't too long for dynamic content
2. Verify origin is serving new content
3. Check for intermediate caches (browser, proxy)

## Origin Overload

### Symptoms
- High origin CPU/memory
- Slow response times
- 503/504 errors

### Causes
1. **Cache bypass attack** — Requests with unique query params
2. **Low cache hit ratio** — Too many cache misses
3. **Purge storm** — Full cache purge causing thundering herd

### Solutions
```
# Emergency: increase origin capacity or enable rate limiting

# Long-term:
# 1. Improve cache hit ratio
# 2. Use stale-while-revalidate
Cache-Control: max-age=60, stale-while-revalidate=3600, stale-if-error=86400

# 3. Origin shield (single point of origin contact)
# 4. Request coalescing (dedupe simultaneous requests)
```

## SSL/Certificate Issues

### Certificate Expired
```bash
# Check certificate
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -dates
```

### Mixed Content
- HTTPS page loading HTTP resources
- Fix: Update resource URLs to HTTPS or use protocol-relative URLs

### Certificate Mismatch
- CDN certificate doesn't match domain
- Check CDN certificate configuration and custom domains

## Performance Debugging

### High TTFB
1. Check origin response time
2. Check edge location (are users hitting far edges?)
3. Check SSL handshake time
4. Enable HTTP/2 or HTTP/3

### Slow in Specific Regions
```bash
# Test from multiple locations
# Use synthetic monitoring tools or:
curl -w "@timing.txt" -o /dev/null -s https://example.com

# timing.txt:
# time_namelookup: %{time_namelookup}\n
# time_connect: %{time_connect}\n
# time_appconnect: %{time_appconnect}\n
# time_starttransfer: %{time_starttransfer}\n
# time_total: %{time_total}\n
```

### Cache Miss Spikes
1. Check for cache purge events
2. Check for new content deployments
3. Look for attack patterns (unique query strings)

## Monitoring Checklist

| Metric | Alert Threshold |
|--------|-----------------|
| Cache hit ratio | < 85% |
| Origin 5xx rate | > 1% |
| Edge response time (p95) | > 500ms |
| Origin response time (p95) | > 1s |
| Bandwidth spike | > 2x normal |
| Certificate expiry | < 14 days |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cdn",
  "displayName": "CDN",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770979372869,
    "commit": "https://github.com/openclaw/skills/commit/58b27d9c67a3c36d025b5808ecf9fba24781f189"
  },
  "history": []
}
```

