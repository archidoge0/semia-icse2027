---
name: "SSL"
version: "1.0.2"
description: "Set up HTTPS, manage TLS certificates, and debug secure connection issues."
---

## Triggers

Activate on: SSL certificate, HTTPS setup, Let's Encrypt, certbot, TLS configuration, certificate expired, mixed content, certificate chain error.

## Core Tasks

| Task | Tool/Method |
|------|-------------|
| Get free cert | `certbot`, acme.sh, Caddy (auto) |
| Check cert status | `openssl s_client -connect host:443` |
| View cert details | `openssl x509 -in cert.pem -text -noout` |
| Test config | ssllabs.com/ssltest or `testssl.sh` |
| Convert formats | See `formats.md` |

## Quick Cert Commands

```bash
# Let's Encrypt with certbot (most common)
certbot certonly --nginx -d example.com -d www.example.com

# Check expiry
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -dates

# Verify chain is complete
openssl s_client -connect example.com:443 -servername example.com
# Look for "Verify return code: 0 (ok)"
```

## Common Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `certificate has expired` | Cert past valid date | Renew with certbot renew |
| `unable to verify` / `self signed` | Missing intermediate cert | Include full chain in config |
| `hostname mismatch` | Cert doesn't cover this domain | Get cert for correct domain or add SAN |
| `mixed content` | HTTP resources on HTTPS page | Change all URLs to HTTPS or use `//` |
| `ERR_CERT_AUTHORITY_INVALID` | Self-signed or untrusted CA | Use Let's Encrypt or install CA cert |

For detailed troubleshooting steps, see `troubleshooting.md`.

## Server Config Patterns

**Nginx:**
```nginx
server {
    listen 443 ssl http2;
    ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;
}
```

**Apache:**
```apache
SSLEngine on
SSLCertificateFile /path/to/cert.pem
SSLCertificateKeyFile /path/to/privkey.pem
SSLCertificateChainFile /path/to/chain.pem
```

For Node.js, Caddy, Traefik, and HAProxy, see `servers.md`.

## Renewal

Let's Encrypt certs expire in 90 days. Always automate:

```bash
# Test renewal
certbot renew --dry-run

# Cron (certbot usually adds this)
0 0 * * * certbot renew --quiet
```

## Certificate Types

| Type | Use case |
|------|----------|
| Single domain | One site (example.com) |
| Wildcard (*.domain.com) | All subdomains |
| Multi-domain (SAN) | Multiple different domains on one cert |
| Self-signed | Local dev only — browsers will warn |

## What This Doesn't Cover

- Application auth (JWT, OAuth) → see `oauth` skill
- SSH keys → see `linux` or server skills
- VPN/tunnel setup → see networking skills
- Firewall configuration → see server/infrastructure skills

## [Additional Markdown]

### formats.md

# Certificate Format Conversions

## Common Formats

| Format | Extension | Description |
|--------|-----------|-------------|
| PEM | .pem, .crt, .cer | Base64 encoded, most common for Linux/Unix |
| DER | .der, .cer | Binary format, common for Java/Windows |
| PKCS#12 | .p12, .pfx | Bundle with key + cert, password protected |
| PKCS#7 | .p7b | Certificate chain without private key |

## Conversion Commands

**PEM to DER:**
```bash
openssl x509 -outform der -in cert.pem -out cert.der
```

**DER to PEM:**
```bash
openssl x509 -inform der -in cert.der -out cert.pem
```

**PEM to PKCS#12 (for Windows/Java):**
```bash
openssl pkcs12 -export -out cert.pfx -inkey privkey.pem -in cert.pem -certfile chain.pem
```

**PKCS#12 to PEM:**
```bash
# Extract certificate
openssl pkcs12 -in cert.pfx -clcerts -nokeys -out cert.pem

# Extract private key
openssl pkcs12 -in cert.pfx -nocerts -out privkey.pem
```

**Extract from PKCS#7:**
```bash
openssl pkcs7 -print_certs -in cert.p7b -out cert.pem
```

## Combining Files

**Create full chain (for nginx):**
```bash
cat cert.pem intermediate.pem > fullchain.pem
```

**Verify key matches certificate:**
```bash
# These should output the same hash
openssl x509 -noout -modulus -in cert.pem | openssl md5
openssl rsa -noout -modulus -in privkey.pem | openssl md5
```

### servers.md

# SSL Configuration by Server

## Nginx

```nginx
server {
    listen 80;
    server_name example.com www.example.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name example.com www.example.com;

    ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;

    # Modern config (TLS 1.2+)
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
    ssl_prefer_server_ciphers off;

    # HSTS (optional but recommended)
    add_header Strict-Transport-Security "max-age=63072000" always;
}
```

## Apache

```apache
<VirtualHost *:80>
    ServerName example.com
    Redirect permanent / https://example.com/
</VirtualHost>

<VirtualHost *:443>
    ServerName example.com

    SSLEngine on
    SSLCertificateFile /etc/letsencrypt/live/example.com/cert.pem
    SSLCertificateKeyFile /etc/letsencrypt/live/example.com/privkey.pem
    SSLCertificateChainFile /etc/letsencrypt/live/example.com/chain.pem

    # Modern config
    SSLProtocol all -SSLv3 -TLSv1 -TLSv1.1
</VirtualHost>
```

## Caddy

Caddy handles SSL automatically. Just use HTTPS in your address:

```caddyfile
example.com {
    reverse_proxy localhost:3000
}

# That's it - Caddy gets and renews certs automatically
```

For custom certs:
```caddyfile
example.com {
    tls /path/to/cert.pem /path/to/key.pem
    reverse_proxy localhost:3000
}
```

## Node.js / Express

```javascript
const https = require('https');
const fs = require('fs');
const express = require('express');

const app = express();

const options = {
  key: fs.readFileSync('/etc/letsencrypt/live/example.com/privkey.pem'),
  cert: fs.readFileSync('/etc/letsencrypt/live/example.com/fullchain.pem')
};

https.createServer(options, app).listen(443);

// Redirect HTTP to HTTPS
const http = require('http');
http.createServer((req, res) => {
  res.writeHead(301, { Location: `https://${req.headers.host}${req.url}` });
  res.end();
}).listen(80);
```

## Traefik

```yaml
# traefik.yml
entryPoints:
  web:
    address: ":80"
    http:
      redirections:
        entryPoint:
          to: websecure
          scheme: https
  websecure:
    address: ":443"

certificatesResolvers:
  letsencrypt:
    acme:
      email: admin@example.com
      storage: /letsencrypt/acme.json
      httpChallenge:
        entryPoint: web
```

```yaml
# docker-compose.yml labels
labels:
  - "traefik.http.routers.myapp.rule=Host(`example.com`)"
  - "traefik.http.routers.myapp.tls.certresolver=letsencrypt"
```

## HAProxy

```haproxy
frontend https_front
    bind *:443 ssl crt /etc/haproxy/certs/example.com.pem
    default_backend app_servers

frontend http_front
    bind *:80
    redirect scheme https code 301
```

Note: HAProxy expects cert + key in a single PEM file:
```bash
cat fullchain.pem privkey.pem > /etc/haproxy/certs/example.com.pem
```

### troubleshooting.md

# SSL Troubleshooting Guide

## Diagnostic Commands

```bash
# Full connection test with chain
openssl s_client -connect example.com:443 -servername example.com

# Check certificate dates
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -dates

# View full certificate details
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -text -noout

# Test specific TLS version
openssl s_client -connect example.com:443 -tls1_2
openssl s_client -connect example.com:443 -tls1_3

# Check what ciphers are supported
nmap --script ssl-enum-ciphers -p 443 example.com
```

## Problem: Certificate Chain Incomplete

**Symptoms:**
- Works in Chrome but fails in curl/wget
- "unable to verify the first certificate"
- Some clients show warning, others don't

**Diagnosis:**
```bash
openssl s_client -connect example.com:443
# Look for "Verify return code: 21 (unable to verify)"
```

**Fix:**
Include the intermediate certificate in your config. For Let's Encrypt, use `fullchain.pem` not just `cert.pem`.

## Problem: Certificate Expired

**Symptoms:**
- Browser shows "Your connection is not private"
- `NET::ERR_CERT_DATE_INVALID`

**Diagnosis:**
```bash
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -dates
```

**Fix:**
```bash
# Force renewal
certbot renew --force-renewal

# Or for specific domain
certbot certonly --nginx -d example.com --force-renewal
```

## Problem: Hostname Mismatch

**Symptoms:**
- "SSL_ERROR_BAD_CERT_DOMAIN"
- "The certificate is not valid for the requested resource"

**Diagnosis:**
```bash
echo | openssl s_client -connect example.com:443 2>/dev/null | openssl x509 -noout -subject -ext subjectAltName
```

**Fix:**
Get a new certificate that includes all required domains:
```bash
certbot certonly --nginx -d example.com -d www.example.com -d api.example.com
```

## Problem: Mixed Content

**Symptoms:**
- Page loads but some resources blocked
- Console shows "Mixed Content" warnings
- Padlock icon shows warning

**Fix:**
1. Find HTTP resources: Check browser DevTools → Console
2. Change URLs to HTTPS or use protocol-relative (`//example.com/resource`)
3. Add upgrade header: `Content-Security-Policy: upgrade-insecure-requests`

## Problem: Renewal Failing

**Diagnosis:**
```bash
certbot renew --dry-run
cat /var/log/letsencrypt/letsencrypt.log
```

**Common causes:**
- Port 80 blocked (needed for HTTP-01 challenge)
- DNS not pointing to server (for DNS-01)
- Old certbot version
- Server config syntax error

## Problem: Permission Denied

**Symptoms:**
- Web server can't read certificate files
- "permission denied" in server logs

**Fix:**
```bash
# Let's Encrypt default perms are usually fine
# But if needed:
chmod 644 /etc/letsencrypt/live/example.com/fullchain.pem
chmod 600 /etc/letsencrypt/live/example.com/privkey.pem
chown root:ssl-cert /etc/letsencrypt/live/example.com/privkey.pem
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "ssl",
  "displayName": "SSL",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770916265957,
    "commit": "https://github.com/openclaw/skills/commit/a469cbe4b8611df0439cd60428aea5f7108bc3bd"
  },
  "history": []
}
```

