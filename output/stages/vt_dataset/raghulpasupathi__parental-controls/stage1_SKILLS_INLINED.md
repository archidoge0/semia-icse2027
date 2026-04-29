# Parental Controls Skills

Skills for parent/guardian management and monitoring.

## Essential Skills

### 1. Parent Portal
**Skill ID**: `parent-portal`

**Purpose**: Guardian interface for monitoring and configuration

**Features**:
- Weekly activity reports
- Real-time alerts (high-risk content)
- Settings lock (PIN protection)
- Screen time management
- Content review dashboard
- Whitelist/blacklist management

**Installation**: Download from ClawHub

**Configuration**:
```javascript
{
  "skill": "parent-portal",
  "settings": {
    "pinProtection": true,
    "weeklyReports": true,
    "realTimeAlerts": true,
    "categories": ["csam", "self-harm", "high-nsfw"],
    "alertEmail": "parent@example.com"
  }
}
```

**Features**:
- **Activity Dashboard**: See what was blocked and when
- **PIN Lock**: Children can't disable protection
- **Reports**: Weekly summary emails (opt-in)
- **Alerts**: Immediate notification for critical content

**Use Cases**:
- Family internet safety
- School monitoring (with consent)
- Child protection

---

*For complete skill index, see [RECOMMENDED_SKILLS.md](../RECOMMENDED_SKILLS.md).*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "raghulpasupathi",
  "slug": "parental-controls",
  "displayName": "Parental Controls",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771695332271,
    "commit": "https://github.com/openclaw/skills/commit/98414c97e0a91897df8a86c5321bfe5c4873182f"
  },
  "history": []
}
```

