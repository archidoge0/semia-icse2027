# Geo-Blocking Skills

Skills for geographic restrictions and regional compliance.

## Essential Skills

### 1. Geo Shield
**Skill ID**: `geo-shield`

**Purpose**: Country-based content filtering and compliance

**Features**:
- IP geolocation
- VPN/proxy detection
- Tor exit node detection
- Regional law compliance (GDPR, local censorship)
- Custom geo-rules

**Installation**:
```bash
npm install @clawhub/geo-shield
```

**Use Cases**:
- GDPR compliance (EU)
- Local content laws (Germany hate speech, etc.)
- Regional restrictions
- Government mandates

**Examples**:
- EU: Block sites without GDPR compliance
- Germany: Stricter hate speech rules
- China: Government-mandated blocks
- Australia: Extreme violence filtering

---

*For parental controls, see [PARENTAL_CONTROLS.md](PARENTAL_CONTROLS.md).*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "raghulpasupathi",
  "slug": "geo-blocking",
  "displayName": "Geo Blocking",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771687956335,
    "commit": "https://github.com/openclaw/skills/commit/704d135285e893149502898d06cd04d795053109"
  },
  "history": []
}
```

