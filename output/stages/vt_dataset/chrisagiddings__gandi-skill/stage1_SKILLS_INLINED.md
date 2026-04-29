---
name: gandi
description: "Comprehensive Gandi domain registrar integration for domain and DNS management. Register and manage domains, create/update/delete DNS records (A, AAAA, CNAME, MX, TXT, SRV, and more), configure email forwarding and aliases, check SSL certificate status, create DNS snapshots for safe rollback, bulk update zone files, and monitor domain expiration. Supports multi-domain management, zone file import/export, and automated DNS backups. Includes both read-only and destructive operations with safety controls."
metadata: {"openclaw":{"disable-model-invocation":true,"capabilities":["dns-modification","email-management","domain-registration","destructive-operations"],"credentials":{"type":"file","location":"~/.config/gandi/api_token","description":"Gandi Personal Access Token (PAT)","permissions":600},"requires":{"bins":["node","npm"]}}}
---

# Gandi Domain Registrar Skill

Comprehensive Gandi domain registrar integration for Moltbot.

**Status:** ✅ Phase 2 Complete - DNS modification & snapshots functional

## ⚠️ Security Warning

**This skill can perform DESTRUCTIVE operations on your Gandi account:**

- **DNS Modification:** Add, update, or delete DNS records (can break websites/email)
- **Email Management:** Create, modify, or delete email forwards (can intercept emails)
- **Domain Registration:** Register domains (creates financial transactions)
- **Bulk Operations:** Replace all DNS records at once (cannot be undone except via snapshots)

**Before running ANY script:**
1. Review the script code to understand what it does
2. Create DNS snapshots before bulk changes (`create-snapshot.js`)
3. Use read-only Personal Access Tokens where possible
4. Test on non-production domains first
5. Understand that some operations cannot be undone

**Destructive scripts** (⚠️ modify or delete data):
- `add-dns-record.js`, `delete-dns-record.js`, `update-dns-bulk.js`
- `add-email-forward.js`, `update-email-forward.js`, `delete-email-forward.js`
- `restore-snapshot.js` (replaces current DNS)

**Read-only scripts** (✅ safe, no modifications):
- `list-domains.js`, `list-dns.js`, `list-snapshots.js`
- `list-email-forwards.js`, `check-domain.js`, `check-ssl.js`

📖 **For complete script documentation:** See [SCRIPTS.md](SCRIPTS.md) for detailed information about:
- What each script does
- Network operations and API calls
- Security implications
- Undo/recovery procedures
- Audit workflow recommendations

## Current Capabilities

### Phase 1 (Complete)
- ✅ Personal Access Token authentication
- ✅ List domains in your account
- ✅ Get domain details (expiration, status, services)
- ✅ List DNS records for domains
- ✅ View domain and DNS information
- ✅ **Domain availability checking** ([#4](https://github.com/chrisagiddings/moltbot-gandi-skill/issues/4))
- ✅ **Smart domain suggestions with variations** ([#4](https://github.com/chrisagiddings/moltbot-gandi-skill/issues/4))
- ✅ SSL certificate status checker
- ✅ Error handling and validation

### Phase 2 (Complete)
- ✅ **Add/update DNS records** (A, AAAA, CNAME, MX, TXT, NS, SRV, CAA, PTR)
- ✅ **Delete DNS records**
- ✅ **Bulk DNS operations** (replace all records at once)
- ✅ **DNS zone snapshots** (create, list, restore)
- ✅ **Email forwarding** (create, list, update, delete forwards including catch-all)
- ✅ **Record validation** (automatic validation for each record type)
- ✅ **Safety features** (automatic snapshots before bulk changes, confirmation prompts)

## Coming Soon (Phase 3+)

- Domain registration
- Multi-organization support ([#1](https://github.com/chrisagiddings/moltbot-gandi-skill/issues/1))
- Gateway Console configuration ([#3](https://github.com/chrisagiddings/moltbot-gandi-skill/issues/3))
- Domain renewal management
- DNSSEC configuration
- Certificate management
- Email mailbox management (beyond forwarding)

## Setup

### Step 1: Create Personal Access Token

**⚠️ Security Recommendation:** Use the **minimum required scopes** for your use case.

1. Go to [Gandi Admin → Personal Access Tokens](https://admin.gandi.net/organizations/account/pat)
2. Click **"Create a token"**
3. Select your organization
4. Choose scopes:
   
   **Read-Only (Recommended for viewing only):**
   - ✅ Domain: read (required for listing domains)
   - ✅ LiveDNS: read (required for viewing DNS records)
   - ✅ Email: read (required for viewing email forwards)
   
   **Write Access (Required for modifications - use with caution):**
   - ⚠️ LiveDNS: write (enables DNS modification, deletion, bulk operations)
   - ⚠️ Email: write (enables email forward creation, updates, deletions)

5. Copy the token (you won't see it again!)

**Security Best Practices:**
- Create separate tokens for read-only vs. write operations
- Use read-only tokens for routine checks/monitoring
- Only use write tokens when actively making changes
- Rotate tokens regularly (every 90 days recommended)
- Delete unused tokens immediately
- **Never share or commit tokens to version control**

### Step 2: Store Token

Scripts check for credentials in priority order:
1. **`GANDI_API_TOKEN` environment variable** (checked first)
2. **`~/.config/gandi/api_token` file** (fallback if env var not set)

**Choose the method that fits your workflow:**

#### Option A: Environment Variable (Recommended for CI/CD)

```bash
# Set environment variable (replace YOUR_PAT with actual token)
export GANDI_API_TOKEN="YOUR_PERSONAL_ACCESS_TOKEN"

# Add to shell profile for persistence (~/.bashrc, ~/.zshrc, etc.)
echo 'export GANDI_API_TOKEN="YOUR_PERSONAL_ACCESS_TOKEN"' >> ~/.bashrc
```

**Benefits:**
- ✅ CI/CD friendly (standard pattern for automation)
- ✅ Container-ready (no file mounts needed)
- ✅ Works with secret management tools (1Password, Vault, etc.)
- ✅ Easy to switch between multiple tokens

#### Option B: File-based (Recommended for local development)

```bash
# Create config directory
mkdir -p ~/.config/gandi

# Store your token (replace YOUR_PAT with actual token)
echo "YOUR_PERSONAL_ACCESS_TOKEN" > ~/.config/gandi/api_token

# Secure the file (owner read-only)
chmod 600 ~/.config/gandi/api_token
```

**Benefits:**
- ✅ Token persists across shell sessions
- ✅ Secure file permissions (0600 = owner read-only)
- ✅ No risk of exposing token in process list
- ✅ Works offline (no external dependencies)

### Step 3: Install Dependencies

**Required:** Node.js >= 18.0.0

```bash
cd gandi-skill/scripts

# Install npm dependencies
npm install

# Verify installation
npm list --depth=0
```

**Expected packages:**
- axios (HTTP client for Gandi API)
- Any other dependencies listed in package.json

**Troubleshooting:**
- If `node` or `npm` not found: Install Node.js from [nodejs.org](https://nodejs.org/)
- If permission errors: Don't use `sudo` - fix npm permissions or use nvm
- If package errors: Delete `node_modules/` and `package-lock.json`, then `npm install` again

### Step 4: Test Authentication

```bash
cd gandi-skill/scripts
node test-auth.js
```

Expected output:
```
✅ Authentication successful!

Your organizations:
  1. Personal Account (uuid-here)
     Type: individual

🎉 You're ready to use the Gandi skill!
```

### Step 5: Setup Contact Information (Optional, for Domain Registration)

If you plan to register domains, save your contact information once for reuse:

```bash
cd gandi-skill/scripts
node setup-contact.js
```

**The script will prompt for:**
- Name (first and last)
- Email address
- Phone number (international format: +1.5551234567)
- Street address
- City
- State/Province (for US: 2-letter code like OH, automatically formatted to US-OH)
- ZIP/Postal code
- Country (2-letter code: US, FR, etc.)
- Type (individual or company)
- **Privacy preference:** Retain or auto-purge contact after registration

**Contact information is saved to:**
- `~/.config/gandi/contact.json`
- Permissions: 600 (owner read-write only)
- Outside the skill directory (never committed to git)

**Privacy Options:**

1. **RETAIN (default):** Keep contact saved for future registrations
   - Best for frequent domain registrations
   - Setup once, use forever
   - Delete manually anytime with `delete-contact.js`

2. **PURGE:** Auto-delete contact after each registration
   - Best for privacy-conscious users
   - Contact info only exists during registration
   - Must re-enter for next registration

**Managing saved contact:**
```bash
# View current contact
node view-contact.js

# Update contact info or privacy preference
node setup-contact.js

# Delete saved contact manually
node delete-contact.js

# Delete without confirmation
node delete-contact.js --force
```

**One-time purge override:**
```bash
# Register and delete contact (even if preference is "retain")
node register-domain.js example.com --purge-contact
```

## Usage Examples

### List Your Domains

```bash
node list-domains.js
```

Output shows:
- Domain names
- Expiration dates
- Auto-renewal status
- Services (LiveDNS, Email, etc.)
- Organization ownership

### List DNS Records

```bash
node list-dns.js example.com
```

Output shows:
- All DNS records grouped by type
- TTL values
- Record names and values
- Nameservers

### Using from Moltbot

Once configured, you can use natural language:

> "List my Gandi domains"

> "Show DNS records for example.com"

> "When does example.com expire?"

> "Is auto-renewal enabled for example.com?"

## Domain Availability Checking

### Check Single Domain

Check if a specific domain is available for registration:

```bash
node check-domain.js example.com
```

**Features:**
- Shows availability status (available/unavailable/pending/error)
- Displays pricing information (registration, renewal, transfer)
- Lists supported features (DNSSEC, LiveDNS, etc.)
- Shows TLD information

**Example Output:**
```
🔍 Checking availability for: example.com

Domain: example.com

✅ Status: AVAILABLE

💰 Pricing:
  1 year: 12.00 EUR (+ 2.40 tax)
  2 years: 24.00 EUR (+ 4.80 tax)

📋 Supported Features:
  • create
  • dnssec
  • livedns

🌐 TLD Information:
  Extension: com
```

### Smart Domain Suggestions

Find available alternatives with TLD variations and name modifications:

```bash
# Check all configured TLDs + variations
node suggest-domains.js example

# Check specific TLDs only
node suggest-domains.js example --tlds com,net,io

# Skip name variations (only check TLDs)
node suggest-domains.js example --no-variations

# Output as JSON
node suggest-domains.js example --json
```

**Name Variation Patterns:**
1. **Hyphenated**: Adds hyphens between word boundaries (`example` → `ex-ample`)
2. **Abbreviated**: Removes vowels (`example` → `exmpl`)
3. **Prefix**: Adds common prefixes (`example` → `get-example`, `my-example`)
4. **Suffix**: Adds common suffixes (`example` → `example-app`, `example-hub`)
5. **Numbers**: Appends numbers (`example` → `example2`, `example3`)

**Example Output:**
```
🔍 Checking availability for: example

📊 Checking 13 TLDs and generating variations...

═══════════════════════════════════════════════════════
📋 EXACT MATCHES (Different TLDs)
═══════════════════════════════════════════════════════

✅ Available:

  example.net                    12.00 EUR
  example.io                     39.00 EUR
  example.dev                    15.00 EUR

❌ Unavailable:

  example.com                    (unavailable)
  example.org                    (unavailable)

═══════════════════════════════════════════════════════
🎨 NAME VARIATIONS
═══════════════════════════════════════════════════════

Hyphenated:

  ✅ ex-ample.com                12.00 EUR

Prefix:

  ✅ get-example.com             12.00 EUR
  ✅ my-example.com              12.00 EUR

Suffix:

  ✅ example-app.com             12.00 EUR
  ✅ example-io.com              12.00 EUR

═══════════════════════════════════════════════════════
📊 SUMMARY: 8 available domains found
═══════════════════════════════════════════════════════
```

### Configuration

Domain checker configuration is stored in `gandi-skill/config/domain-checker-defaults.json`.

**Structure:**
```json
{
  "tlds": {
    "mode": "extend",
    "defaults": ["com", "net", "org", "info", "io", "dev", "app", "ai", "tech"],
    "custom": []
  },
  "variations": {
    "enabled": true,
    "patterns": ["hyphenated", "abbreviated", "prefix", "suffix", "numbers"],
    "prefixes": ["get", "my", "the", "try"],
    "suffixes": ["app", "hub", "io", "ly", "ai", "hq"],
    "maxNumbers": 3
  },
  "rateLimit": {
    "maxConcurrent": 3,
    "delayMs": 200,
    "maxRequestsPerMinute": 100
  },
  "limits": {
    "maxTlds": 5,
    "maxVariations": 10
  }
}
```

**Rate Limiting & Limits:**
- **maxConcurrent**: Maximum concurrent API requests (default: 3)
- **delayMs**: Delay between requests in milliseconds (default: 200ms)
- **maxRequestsPerMinute**: Hard limit on requests per minute (default: 100, Gandi allows 1000)
- **maxTlds**: Maximum TLDs to check in suggest-domains.js (default: 5)
- **maxVariations**: Maximum name variations to generate (default: 10)

These limits ensure good API citizenship and prevent overwhelming Gandi's API.

**TLD Modes:**
- `"extend"`: Use defaults + custom TLDs (merged list)
- `"replace"`: Use only custom TLDs (ignore defaults)

**Gateway Console Integration:**

When Gateway Console support is added ([#3](https://github.com/chrisagiddings/moltbot-gandi-skill/issues/3)), configuration will be available at:

```yaml
skills:
  entries:
    gandi:
      config:
        domainChecker:
          tlds:
            mode: extend
            defaults: [...]
            custom: [...]
          variations:
            enabled: true
            patterns: [...]
```

See `docs/gateway-config-design.md` for complete configuration architecture.

## DNS Management (Phase 2)

### Add or Update DNS Records

Create or update individual DNS records:

```bash
# Add an A record for root domain
node add-dns-record.js example.com @ A 192.168.1.1

# Add www subdomain pointing to root
node add-dns-record.js example.com www CNAME @

# Add MX record for email
node add-dns-record.js example.com @ MX "10 mail.example.com."

# Add TXT record for SPF
node add-dns-record.js example.com @ TXT "v=spf1 include:_spf.google.com ~all"

# Add with custom TTL (5 minutes)
node add-dns-record.js example.com api A 192.168.1.10 300
```

**Supported record types:** A, AAAA, CNAME, MX, TXT, NS, SRV, CAA, PTR

### Delete DNS Records

Remove specific DNS records:

```bash
# Delete old A record
node delete-dns-record.js example.com old A

# Delete with confirmation prompt
node delete-dns-record.js example.com test CNAME

# Delete without confirmation
node delete-dns-record.js example.com old A --force
```

### Bulk DNS Operations

Replace all DNS records at once:

```bash
# From JSON file
node update-dns-bulk.js example.com new-records.json

# From stdin
cat records.json | node update-dns-bulk.js example.com

# Skip automatic snapshot
node update-dns-bulk.js example.com records.json --no-snapshot

# Skip confirmation
node update-dns-bulk.js example.com records.json --force
```

**JSON format:**
```json
[
  {
    "rrset_name": "@",
    "rrset_type": "A",
    "rrset_ttl": 10800,
    "rrset_values": ["192.168.1.1"]
  },
  {
    "rrset_name": "www",
    "rrset_type": "CNAME",
    "rrset_ttl": 10800,
    "rrset_values": ["@"]
  },
  {
    "rrset_name": "@",
    "rrset_type": "MX",
    "rrset_ttl": 10800,
    "rrset_values": ["10 mail.example.com.", "20 mail2.example.com."]
  }
]
```

### DNS Zone Snapshots

Create safety backups before making changes:

```bash
# Create a snapshot
node create-snapshot.js example.com "Before migration"

# List all snapshots
node list-snapshots.js example.com

# Restore from a snapshot
node restore-snapshot.js example.com abc123-def456-ghi789

# Restore without confirmation
node restore-snapshot.js example.com abc123-def456-ghi789 --force
```

**Automatic snapshots:**
- Bulk updates automatically create snapshots (unless `--no-snapshot`)
- Snapshots are named with timestamp
- Use snapshots for easy rollback

### Common DNS Configuration Examples

#### Basic Website Setup
```bash
# Root domain
node add-dns-record.js example.com @ A 192.168.1.1

# WWW subdomain
node add-dns-record.js example.com www CNAME @
```

#### Email Configuration (Google Workspace)
```bash
# MX records
node add-dns-record.js example.com @ MX "1 ASPMX.L.GOOGLE.COM."
node add-dns-record.js example.com @ MX "5 ALT1.ASPMX.L.GOOGLE.COM."
node add-dns-record.js example.com @ MX "5 ALT2.ASPMX.L.GOOGLE.COM."

# SPF record
node add-dns-record.js example.com @ TXT "v=spf1 include:_spf.google.com ~all"
```

#### Domain Redirect Setup
To redirect one domain to another:

```bash
# Point root domain to same server
node add-dns-record.js old-domain.com @ A 192.168.1.1

# Point www to same CNAME
node add-dns-record.js old-domain.com www CNAME @
```

Then configure HTTP 301 redirect at the server level.

#### Subdomain Setup
```bash
# API subdomain
node add-dns-record.js example.com api A 192.168.1.10

# Staging subdomain
node add-dns-record.js example.com staging A 192.168.1.20

# Wildcard subdomain
node add-dns-record.js example.com "*" A 192.168.1.100
```

## Email Forwarding (Phase 2)

### List Email Forwards

See all email forwards configured for a domain:

```bash
node list-email-forwards.js example.com
```

### Create Email Forwards

Forward emails to one or more destinations:

```bash
# Simple forward
node add-email-forward.js example.com hello you@personal.com

# Forward to multiple destinations
node add-email-forward.js example.com support team1@example.com team2@example.com

# Catch-all forward (forwards all unmatched emails)
node add-email-forward.js example.com @ catchall@example.com
```

### Update Email Forwards

Change the destination(s) for an existing forward:

```bash
# Update single destination
node update-email-forward.js example.com hello newemail@personal.com

# Update to multiple destinations
node update-email-forward.js example.com support new1@example.com new2@example.com
```

**Note:** This replaces all existing destinations with the new ones.

### Delete Email Forwards

Remove email forwards:

```bash
# Delete with confirmation prompt
node delete-email-forward.js example.com old

# Delete without confirmation
node delete-email-forward.js example.com old --force

# Delete catch-all forward
node delete-email-forward.js example.com @ --force
```

### Common Email Forwarding Use Cases

#### Basic Email Forwarding
```bash
# Forward contact@ to your personal email
node add-email-forward.js example.com contact you@gmail.com

# Forward sales@ to team
node add-email-forward.js example.com sales team@example.com
```

#### Domain Migration Email Forwarding
```bash
# Forward all email from old domain to new domain
# Preserves the local part (username before @)

# First, list existing forwards on old domain
node list-email-forwards.js old-domain.com

# Then create matching forwards on new domain
node add-email-forward.js old-domain.com contact contact@new-domain.com
node add-email-forward.js old-domain.com support support@new-domain.com

# Or use catch-all to forward everything
node add-email-forward.js old-domain.com @ admin@new-domain.com
```

#### Team Distribution Lists
```bash
# Forward to entire team
node add-email-forward.js example.com team alice@example.com bob@example.com charlie@example.com

# Update team members
node update-email-forward.js example.com team alice@example.com dave@example.com
```

#### Catch-All Configuration
```bash
# Forward all unmatched emails to one address
node add-email-forward.js example.com @ catchall@example.com

# Forward all unmatched emails to multiple addresses
node add-email-forward.js example.com @ admin1@example.com admin2@example.com
```

**Note:** Catch-all forwards only apply to email addresses that don't have specific forwards configured.

### Email Forward Management Tips

1. **Test after creating:** Send a test email to verify forwarding works
2. **Use specific forwards over catch-all:** More control and easier to manage
3. **Multiple destinations:** Email is sent to all destinations (not round-robin)
4. **Order doesn't matter:** Gandi processes most specific match first
5. **Check spam folders:** Forwarded emails may be filtered by recipient's spam filter

### Example: Complete Domain Email Setup

```bash
# 1. Set up MX records (if not already done)
node add-dns-record.js example.com @ MX "10 spool.mail.gandi.net."
node add-dns-record.js example.com @ MX "50 fb.mail.gandi.net."

# 2. Create specific forwards
node add-email-forward.js example.com hello you@personal.com
node add-email-forward.js example.com support team@example.com
node add-email-forward.js example.com sales sales-team@example.com

# 3. Set up catch-all for everything else
node add-email-forward.js example.com @ admin@example.com

# 4. List all forwards to verify
node list-email-forwards.js example.com
```

## Helper Scripts

All scripts are in `gandi-skill/scripts/`:

### Authentication & Setup
| Script | Purpose |
|--------|---------|
| `test-auth.js` | Verify authentication works |
| `setup-contact.js` | Save contact info for domain registration (run once) |
| `view-contact.js` | View saved contact information |
| `delete-contact.js` | Delete saved contact (with optional --force) |

### Domain & DNS Viewing
| Script | Purpose |
|--------|---------|
| `list-domains.js` | Show all domains in account |
| `list-dns.js <domain>` | Show DNS records for domain |
| `check-domain.js <domain>` | Check single domain availability + pricing |
| `suggest-domains.js <name>` | Smart domain suggestions with variations |
| `check-ssl.js` | Check SSL certificate status for all domains |

### DNS Modification (Phase 2)
| Script | Purpose |
|--------|---------|
| `add-dns-record.js <domain> <name> <type> <value> [ttl]` | Add or update a DNS record |
| `delete-dns-record.js <domain> <name> <type> [--force]` | Delete a DNS record |
| `update-dns-bulk.js <domain> <records.json> [--no-snapshot] [--force]` | Bulk update all DNS records |
| `list-snapshots.js <domain>` | List DNS zone snapshots |
| `create-snapshot.js <domain> [name]` | Create a DNS zone snapshot |
| `restore-snapshot.js <domain> <snapshot-id> [--force]` | Restore DNS zone from snapshot |

### Email Forwarding (Phase 2)
| Script | Purpose |
|--------|---------|
| `list-email-forwards.js <domain>` | List all email forwards for a domain |
| `add-email-forward.js <domain> <mailbox> <destination> [dest2...]` | Create email forward (use @ for catch-all) |
| `update-email-forward.js <domain> <mailbox> <destination> [dest2...]` | Update email forward destinations |
| `delete-email-forward.js <domain> <mailbox> [--force]` | Delete email forward |

### Core Library
| Script | Purpose |
|--------|---------|
| `gandi-api.js` | Core API client (importable) |

## Configuration

### Default Configuration

- **Token file:** `~/.config/gandi/api_token` (API authentication)
- **Contact file:** `~/.config/gandi/contact.json` (domain registration info, optional)
- **API URL:** `https://api.gandi.net` (production)

### Sandbox Testing

To use Gandi's sandbox environment:

```bash
# Create sandbox token at: https://admin.sandbox.gandi.net
echo "YOUR_SANDBOX_TOKEN" > ~/.config/gandi/api_token
echo "https://api.sandbox.gandi.net" > ~/.config/gandi/api_url
```

## Troubleshooting

### Token Not Found

```bash
# Verify file exists
ls -la ~/.config/gandi/api_token

# Should show: -rw------- (600 permissions)
```

### Authentication Failed (401)

- Token is incorrect or expired
- Create new token at Gandi Admin
- Update stored token file

### Permission Denied (403)

- Token doesn't have required scopes
- Create new token with Domain:read and LiveDNS:read
- Verify organization membership

### Domain Not Using LiveDNS

If you get "not using Gandi LiveDNS" error:
1. Log in to Gandi Admin
2. Go to domain management
3. Attach LiveDNS service to the domain

### Rate Limit (429)

Gandi allows 1000 requests/minute. If exceeded:
- Wait 60 seconds
- Reduce frequency of API calls

## API Reference

The skill provides importable functions:

```javascript
import { 
  testAuth,
  listDomains,
  getDomain,
  listDnsRecords,
  getDnsRecord,
  checkAvailability
} from './gandi-api.js';

// Test authentication
const auth = await testAuth();

// List domains
const domains = await listDomains();

// Get domain info
const domain = await getDomain('example.com');

// List DNS records
const records = await listDnsRecords('example.com');

// Get specific DNS record
const record = await getDnsRecord('example.com', '@', 'A');

// Check availability
const available = await checkAvailability(['example.com', 'example.net']);
```

## Security

### Token Storage

✅ **DO:**
- Store at `~/.config/gandi/api_token`
- Use 600 permissions (owner read-only)
- Rotate tokens regularly
- Use minimal required scopes

❌ **DON'T:**
- Commit tokens to repositories
- Share tokens between users
- Give tokens unnecessary permissions
- Store tokens in scripts

### Token Scopes

**Phase 1 (current):**
- Domain: read
- LiveDNS: read

**Phase 2+ (future):**
- Domain: read, write (for registration, renewal)
- LiveDNS: read, write (for DNS modifications)
- Certificate: read (optional, for SSL certs)
- Email: read, write (optional, for email config)

## Architecture

```
gandi-skill/
├── SKILL.md                 # This file
├── references/              # API documentation
│   ├── api-overview.md
│   ├── authentication.md
│   ├── domains.md
│   ├── livedns.md
│   └── setup.md
└── scripts/                 # Helper utilities
    ├── package.json
    ├── gandi-api.js         # Core API client
    ├── test-auth.js         # Test authentication
    ├── list-domains.js      # List domains
    └── list-dns.js          # List DNS records
```

## Development Roadmap

**Phase 1: Read Operations** (✅ Current)
- Authentication with PAT
- List domains
- Get domain details
- List DNS records
- Basic error handling

**Phase 2: DNS Modifications**
- Add DNS records
- Update DNS records
- Delete DNS records
- Bulk DNS operations

**Phase 3: Domain Management**
- Domain registration
- Domain renewal
- Auto-renewal configuration
- Nameserver management

**Phase 4: Multi-Organization** ([#1](https://github.com/chrisagiddings/moltbot-gandi-skill/issues/1))
- Profile-based token management
- Organization selection
- Multiple token support

**Phase 5: Advanced Features**
- DNSSEC management
- Certificate management
- Email/mailbox configuration
- Domain transfer operations

## Contributing

See [Contributing Guide](../../README.md#contributing) in the main README.

## Support

- **Issues:** [GitHub Issues](https://github.com/chrisagiddings/moltbot-gandi-skill/issues)
- **Documentation:** [Reference Guides](./references/)
- **Gandi Support:** [help.gandi.net](https://help.gandi.net/)

## License

MIT License - See [LICENSE](../../LICENSE)

## [Additional Markdown]

### SCRIPTS.md

# Gandi Skill Scripts Reference

Complete documentation of all scripts, their behaviors, network operations, and security implications.

## Quick Reference

| Script | Type | Network | Description |
|--------|------|---------|-------------|
| test-auth.js | ✅ Read-only | Yes | Verify API authentication |
| list-domains.js | ✅ Read-only | Yes | List all domains in account |
| list-dns.js | ✅ Read-only | Yes | Show DNS records for domain |
| check-domain.js | ✅ Read-only | Yes | Check domain availability + pricing |
| suggest-domains.js | ✅ Read-only | Yes | Smart domain suggestions |
| check-ssl.js | ✅ Read-only | Yes | Check SSL certificate status |
| list-snapshots.js | ✅ Read-only | Yes | List DNS zone snapshots |
| list-email-forwards.js | ✅ Read-only | Yes | List email forwards |
| view-contact.js | ✅ Read-only | No | View saved contact info (local file) |
| add-dns-record.js | ⚠️ Destructive | Yes | Add or update DNS record |
| delete-dns-record.js | ⚠️ Destructive | Yes | Delete DNS record |
| update-dns-bulk.js | ⚠️ Destructive | Yes | Replace ALL DNS records |
| create-snapshot.js | ✅ Safe | Yes | Create DNS zone backup |
| restore-snapshot.js | ⚠️ Destructive | Yes | Restore DNS from snapshot |
| add-email-forward.js | ⚠️ Destructive | Yes | Create email forward |
| update-email-forward.js | ⚠️ Destructive | Yes | Update email forward destinations |
| delete-email-forward.js | ⚠️ Destructive | Yes | Delete email forward |
| setup-contact.js | ✅ Safe | No | Save contact info (local file) |
| delete-contact.js | ✅ Safe | No | Delete contact info (local file) |

---

## Script Details

### Read-Only Scripts (Safe)

#### test-auth.js
- **Purpose:** Verify API token authentication
- **Network calls:** GET /v5/organizations (Gandi API)
- **Side effects:** None
- **Usage:** `node test-auth.js`
- **What it does:**
  1. Reads token from ~/.config/gandi/api_token
  2. Calls Gandi API to list organizations
  3. Displays organization names and types
  4. No modifications made

#### list-domains.js
- **Purpose:** List all domains in your account
- **Network calls:** GET /v5/domain/domains (Gandi API)
- **Side effects:** None
- **Usage:** `node list-domains.js`
- **What it does:**
  1. Fetches all domains for authenticated user
  2. Displays domain names, expiration dates, auto-renewal status
  3. Shows active services (LiveDNS, Email, etc.)
  4. No modifications made

#### list-dns.js
- **Purpose:** Show DNS records for a domain
- **Network calls:** GET /v5/livedns/domains/{domain}/records (Gandi API)
- **Side effects:** None
- **Usage:** `node list-dns.js example.com`
- **What it does:**
  1. Fetches all DNS records for specified domain
  2. Groups by record type (A, CNAME, MX, etc.)
  3. Displays names, values, TTLs
  4. Shows nameservers
  5. No modifications made

#### check-domain.js
- **Purpose:** Check if domain is available for registration
- **Network calls:** GET /v5/domain/check (Gandi API)
- **Side effects:** None
- **Usage:** `node check-domain.js example.com`
- **What it does:**
  1. Queries Gandi for domain availability
  2. Shows pricing (registration, renewal, transfer)
  3. Lists supported features (DNSSEC, LiveDNS)
  4. Displays TLD information
  5. No modifications or registrations made

#### suggest-domains.js
- **Purpose:** Find available domain alternatives
- **Network calls:** Multiple GET /v5/domain/check calls (Gandi API)
- **Side effects:** None
- **Usage:** `node suggest-domains.js example [--tlds com,net]`
- **What it does:**
  1. Checks configured TLDs for availability
  2. Generates name variations (hyphenated, abbreviated, prefixes, suffixes)
  3. Queries availability for each
  4. Displays available options with pricing
  5. No registrations or modifications made

#### check-ssl.js
- **Purpose:** Check SSL certificate status for all domains
- **Network calls:** GET /v5/domain/domains (Gandi API)
- **Side effects:** None
- **Usage:** `node check-ssl.js`
- **What it does:**
  1. Fetches all domains
  2. Displays SSL/TLS certificate status
  3. No modifications made

#### list-snapshots.js
- **Purpose:** List DNS zone snapshots for a domain
- **Network calls:** GET /v5/livedns/domains/{domain}/snapshots (Gandi API)
- **Side effects:** None
- **Usage:** `node list-snapshots.js example.com`
- **What it does:**
  1. Fetches all snapshots for domain
  2. Displays snapshot IDs, names, creation dates
  3. No modifications made

#### list-email-forwards.js
- **Purpose:** List email forwards for a domain
- **Network calls:** GET /v5/email/forwards/{domain} (Gandi API)
- **Side effects:** None
- **Usage:** `node list-email-forwards.js example.com`
- **What it does:**
  1. Fetches all email forwards
  2. Displays mailbox → destination mappings
  3. Shows catch-all forwards
  4. No modifications made

#### view-contact.js
- **Purpose:** View locally saved contact information
- **Network calls:** None (local file only)
- **Side effects:** None
- **Usage:** `node view-contact.js`
- **What it does:**
  1. Reads ~/.config/gandi/contact.json
  2. Displays contact information
  3. No network calls or modifications

---

### Destructive Scripts (Caution Required)

#### add-dns-record.js
- **Purpose:** Add or update a DNS record
- **Network calls:** POST /v5/livedns/domains/{domain}/records/{name}/{type} (Gandi API)
- **Side effects:** ⚠️ **MODIFIES DNS** - can break websites/email if misconfigured
- **Usage:** `node add-dns-record.js example.com @ A 192.168.1.1 [ttl]`
- **What it does:**
  1. Creates or updates specified DNS record
  2. If record exists, replaces it
  3. Changes propagate immediately to nameservers
  4. Can break services if incorrect
- **Undo:** Delete the record or change it back manually

#### delete-dns-record.js
- **Purpose:** Delete a DNS record
- **Network calls:** DELETE /v5/livedns/domains/{domain}/records/{name}/{type} (Gandi API)
- **Side effects:** ⚠️ **DELETES DNS RECORD** - can break websites/email
- **Usage:** `node delete-dns-record.js example.com old A [--force]`
- **What it does:**
  1. Permanently deletes specified DNS record
  2. Prompts for confirmation unless --force
  3. Cannot be undone except via snapshot restore
- **Undo:** Manually re-create the record or restore from snapshot

#### update-dns-bulk.js
- **Purpose:** Replace ALL DNS records for a domain
- **Network calls:** PUT /v5/livedns/domains/{domain}/records (Gandi API)
- **Side effects:** ⚠️ **REPLACES ALL DNS** - extremely destructive
- **Usage:** `node update-dns-bulk.js example.com records.json [--no-snapshot] [--force]`
- **What it does:**
  1. **Automatically creates snapshot** (unless --no-snapshot)
  2. Deletes ALL existing DNS records
  3. Creates new records from JSON file
  4. Prompts for confirmation unless --force
  5. Can completely break domain if JSON is incorrect
- **Undo:** Restore from snapshot (restore-snapshot.js)

#### restore-snapshot.js
- **Purpose:** Restore DNS from a snapshot
- **Network calls:** POST /v5/livedns/domains/{domain}/snapshots/{id}/restore (Gandi API)
- **Side effects:** ⚠️ **REPLACES CURRENT DNS** with snapshot state
- **Usage:** `node restore-snapshot.js example.com snapshot-id [--force]`
- **What it does:**
  1. Deletes ALL current DNS records
  2. Restores records from specified snapshot
  3. Prompts for confirmation unless --force
  4. Overwrites any changes made since snapshot
- **Undo:** Create snapshot before restoring, then restore that

#### add-email-forward.js
- **Purpose:** Create email forward
- **Network calls:** POST /v5/email/forwards/{domain} (Gandi API)
- **Side effects:** ⚠️ **CREATES EMAIL FORWARD** - can intercept emails
- **Usage:** `node add-email-forward.js example.com mailbox dest@example.com`
- **What it does:**
  1. Creates email forward from mailbox to destination(s)
  2. Supports multiple destinations
  3. Supports catch-all (@)
  4. Emails start forwarding immediately
- **Undo:** Delete the forward (delete-email-forward.js)

#### update-email-forward.js
- **Purpose:** Update email forward destinations
- **Network calls:** PUT /v5/email/forwards/{domain}/{mailbox} (Gandi API)
- **Side effects:** ⚠️ **CHANGES EMAIL ROUTING** - can break email delivery
- **Usage:** `node update-email-forward.js example.com mailbox new@example.com`
- **What it does:**
  1. Replaces ALL destinations for mailbox
  2. Old destinations no longer receive emails
  3. Changes take effect immediately
- **Undo:** Update again with original destinations

#### delete-email-forward.js
- **Purpose:** Delete email forward
- **Network calls:** DELETE /v5/email/forwards/{domain}/{mailbox} (Gandi API)
- **Side effects:** ⚠️ **STOPS EMAIL FORWARDING** - emails will bounce
- **Usage:** `node delete-email-forward.js example.com mailbox [--force]`
- **What it does:**
  1. Permanently deletes email forward
  2. Emails to that address will bounce
  3. Prompts for confirmation unless --force
- **Undo:** Recreate forward manually (add-email-forward.js)

---

### Safe Scripts (Local Operations)

#### create-snapshot.js
- **Purpose:** Create DNS zone backup
- **Network calls:** POST /v5/livedns/domains/{domain}/snapshots (Gandi API)
- **Side effects:** ✅ **SAFE** - only creates backup, no modifications
- **Usage:** `node create-snapshot.js example.com "Backup before migration"`
- **What it does:**
  1. Creates snapshot of current DNS state
  2. Snapshots stored on Gandi servers
  3. Can be restored later
  4. Does not modify current DNS

#### setup-contact.js
- **Purpose:** Save contact information for domain registration
- **Network calls:** None (local file only)
- **Side effects:** ✅ **SAFE** - only writes local file
- **Usage:** `node setup-contact.js`
- **What it does:**
  1. Prompts for contact details (name, email, address, etc.)
  2. Saves to ~/.config/gandi/contact.json
  3. Sets file permissions to 600
  4. No network calls or Gandi API modifications

#### delete-contact.js
- **Purpose:** Delete locally saved contact information
- **Network calls:** None (local file only)
- **Side effects:** ✅ **SAFE** - only deletes local file
- **Usage:** `node delete-contact.js [--force]`
- **What it does:**
  1. Deletes ~/.config/gandi/contact.json
  2. Prompts for confirmation unless --force
  3. No network calls or Gandi API modifications

---

## Security Best Practices

### Before Running ANY Script:

1. **Review the code:** All scripts are JavaScript - open and read them
2. **Understand the operation:** Use this document to see what will happen
3. **Use read-only tokens:** For list/check/view operations
4. **Create snapshots:** Before ANY DNS modifications
5. **Test on non-production:** Use test domains first
6. **Verify parameters:** Double-check domain names and values
7. **Have backups:** Know how to undo changes

### Audit Workflow:

```bash
# 1. Review what the script does
cat scripts/add-dns-record.js

# 2. Check this documentation
cat SCRIPTS.md | grep -A 20 "add-dns-record.js"

# 3. Create backup if destructive
node scripts/create-snapshot.js example.com "Before adding A record"

# 4. Run with appropriate token (read or write)
node scripts/add-dns-record.js example.com @ A 192.168.1.1

# 5. Verify the change
node scripts/list-dns.js example.com

# 6. Restore if needed
node scripts/restore-snapshot.js example.com snapshot-id
```

### Token Scope Recommendations:

**For these scripts, use READ-ONLY tokens:**
- All test-*, list-*, check-*, view-* scripts
- Never need write permissions

**For these scripts, use WRITE tokens:**
- add-*, delete-*, update-*, restore-* scripts
- Require LiveDNS:write or Email:write

**Keep separate tokens:**
- Read-only token for daily use
- Write token only when making changes
- Rotate both regularly

---

## Network Operations Summary

**All network calls go to:**
- `https://api.gandi.net/v5/*` (Gandi API)
- HTTPS only (encrypted)
- Authenticated with Personal Access Token

**No other external services:**
- No analytics
- No telemetry
- No third-party APIs

**API Rate Limits:**
- Gandi allows 1000 requests/minute
- Scripts implement 200ms delay between requests
- suggest-domains.js limits concurrent requests to 3

---

## File System Operations

**Reads from:**
- `~/.config/gandi/api_token` (API token)
- `~/.config/gandi/contact.json` (contact info, optional)
- `~/.config/gandi/api_url` (API URL override, optional)

**Writes to:**
- `~/.config/gandi/contact.json` (setup-contact.js only)

**Permissions:**
- api_token: 600 (owner read-only)
- contact.json: 600 (owner read-write)

**Never writes to:**
- System directories
- Other users' files
- Outside ~/.config/gandi/

---

## Troubleshooting

**"Error: ENOENT ~/.config/gandi/api_token"**
- Run setup (Step 2 in SKILL.md)
- Verify file exists and is readable

**"Error: 401 Unauthorized"**
- Token is invalid or expired
- Create new token at Gandi Admin

**"Error: 403 Forbidden"**
- Token doesn't have required scopes
- Add LiveDNS:write or Email:write

**"Error: MODULE_NOT_FOUND"**
- Run `npm install` in scripts/ directory
- See Step 3 in SKILL.md

**"Error: Domain not using LiveDNS"**
- Domain must have LiveDNS service attached
- Enable in Gandi Admin → Domain → LiveDNS

---

## Emergency Recovery

**Accidentally deleted DNS records:**
```bash
# List available snapshots
node scripts/list-snapshots.js example.com

# Restore from most recent
node scripts/restore-snapshot.js example.com <snapshot-id>
```

**Broke email forwarding:**
```bash
# List current forwards
node scripts/list-email-forwards.js example.com

# Delete broken forward
node scripts/delete-email-forward.js example.com mailbox --force

# Recreate correctly
node scripts/add-email-forward.js example.com mailbox correct@example.com
```

**Need to revert everything:**
1. Check git history for previous DNS state
2. Restore from snapshot (if available)
3. Contact Gandi support (they have backups)

---

**Last Updated:** February 10, 2026  
**Skill Version:** v0.3.0

### references/api-overview.md

# Gandi API Overview

General documentation for Gandi's v5 Public API.

## Introduction

Gandi provides remote RESTful APIs over HTTPS, making it easy to manage your products and build third-party applications.

**Base Endpoint:** `https://api.gandi.net/v5/`

All connections must be issued over HTTPS.

## RESTful Interface

### Stateless
Gandi's API does not maintain sessions. A request does not depend on previous requests, only its arguments. It only provides object descriptions.

### Rate Limit
- **1000 requests per minute** from the same IP address
- Exceeding this limit will result in rate limiting responses

### Content-Type Header
POST, PUT and PATCH requests must contain the following HTTP header:
```
Content-Type: application/json
```

## Sharing ID

You can pass one of your organization IDs with the `sharing_id` query string parameter for some requests.

**Purpose:**
- **GET requests:** Acts as a filter on returned data
- **POST, PATCH, PUT requests:** Indicates the organization that will pay for the ordered product

Retrieve your organization list using the [Organization API](https://api.gandi.net/docs/organization/#get-v5-organization-organizations)

## Sandbox API

A Sandbox API is available for testing:
- **URL:** https://api.sandbox.gandi.net/docs/
- Use for testing without affecting production data
- Requires separate sandbox account activation

## Available APIs

Gandi's v5 API provides the following modules:

| API | Description |
|-----|-------------|
| **Domain API** | Domain registration, renewal, transfer, management |
| **LiveDNS API** | DNS zone and record management |
| **Certificate API** | SSL/TLS certificate management |
| **Email/Mailbox API** | Email forwarding and mailbox configuration |
| **Billing API** | Billing information and history |
| **Organization API** | Organization and sharing management |
| **Web Hosting API** | Simple hosting management |
| **GandiCloud VPS API** | VPS management |
| **Template API** | Configuration template management |
| **Linked Zone API** | Linked zone management |
| **Comment API** | Product comment management |

## Response Format

All API responses follow standard HTTP status codes:

| Code | Meaning |
|------|---------|
| 200 | OK - Successful request |
| 201 | Created - Resource created successfully |
| 204 | No Content - Successful deletion |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Invalid/missing authentication |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource doesn't exist |
| 422 | Unprocessable Entity - Validation failed |
| 429 | Too Many Requests - Rate limit exceeded |
| 500 | Internal Server Error |

## Error Response Format

```json
{
  "cause": "Error description",
  "code": 403,
  "message": "Human-readable error message",
  "object": "resource_type"
}
```

## Best Practices

1. **Use Personal Access Tokens** - More secure and auditable than API keys
2. **Implement rate limiting** - Stay under 1000 requests/minute
3. **Handle errors gracefully** - Check status codes and parse error responses
4. **Use HTTPS only** - All API calls must use HTTPS
5. **Cache when possible** - Reduce API calls for frequently accessed data
6. **Implement retry logic** - Handle transient failures with exponential backoff
7. **Set proper Content-Type** - Always include `Content-Type: application/json` for POST/PUT/PATCH

## Further Reading

- [Authentication](./authentication.md)
- [Domain Management](./domains.md)
- [DNS Management](./livedns.md)
- [Official API Documentation](https://api.gandi.net/docs/)

### references/authentication.md

# Authentication

Every request to Gandi's API requires authentication using an Authorization header.

## Personal Access Token (Recommended)

Personal Access Tokens (PAT) are the recommended authentication method. They provide:
- **Scoped permissions** - Fine-grained access control
- **Resource restrictions** - Limited to specific resources
- **Auditability** - Organization owners can track token usage
- **Rotation support** - Can be renewed via API

### Creating a Personal Access Token

1. Go to [Gandi Admin application](https://admin.gandi.net/organizations/account/pat)
2. Select an organization
3. Click "Create a token"
4. Choose fine-grained scopes for the token
5. Copy and securely store the token

**For Sandbox testing:** Create tokens at [Gandi Sandbox Admin](https://admin.sandbox.gandi.net/organizations/account/pat)

### Using a Personal Access Token

Include the Bearer scheme in the Authorization header:

```bash
Authorization: Bearer YOUR_PAT_TOKEN
```

**Example:**
```bash
curl -H "Authorization: Bearer pat_abc-123" \\
     -H "Accept-Version: v5" \\
     https://api.gandi.net/v5/domain/domains
```

### Token Renewal

PATs expire for security reasons. To renew:

**Endpoint:** `POST /v5/organization/personal-access-tokens/{pat_id}`

See [Organization API documentation](https://api.gandi.net/docs/organization/) for details.

## API Key (Deprecated)

⚠️ **API Keys are deprecated and should not be used for new integrations.**

**Limitations compared to PATs:**
- Cannot be scoped
- Same permissions as the owner
- Users can only have one API key
- No organization-level auditing
- Cannot create new keys, only regenerate existing ones

### Using an API Key (Legacy)

If you still have an API key:

```bash
Authorization: Apikey YOUR_API_KEY
```

**Example:**
```bash
curl -H "Authorization: Apikey 0123456" \\
     -H "Accept-Version: v5" \\
     https://api.gandi.net/v5/domain/domains
```

### Managing API Keys (Legacy)

- **Production:** [API Key Page](https://account.gandi.net/) (Authentication section)
- **Sandbox:** [Sandbox API Key Page](https://account.sandbox.gandi.net/)

You cannot create a new API key if you don't have one - you can only regenerate an existing one.

## Authentication Setup for Moltbot Skill

The skill will support Personal Access Tokens stored securely in the user's config directory.

**Recommended storage location:**
```bash
~/.config/gandi/api_token
```

**Example setup script:**
```bash
#!/bin/bash
mkdir -p ~/.config/gandi
echo "YOUR_PERSONAL_ACCESS_TOKEN" > ~/.config/gandi/api_token
chmod 600 ~/.config/gandi/api_token
```

## Security Best Practices

1. **Never commit tokens to version control** - Use `.gitignore` to exclude credential files
2. **Use environment variables** - For CI/CD and automated scripts
3. **Rotate tokens regularly** - Implement a token rotation strategy
4. **Use scoped tokens** - Give each token only the permissions it needs
5. **Monitor token usage** - Check organization audit logs for unexpected activity
6. **Revoke unused tokens** - Remove tokens that are no longer needed
7. **Use sandbox for testing** - Never test with production tokens

## Token Scopes

When creating a PAT, you can scope it to specific operations:

**Common scopes:**
- Domain management (read, write)
- DNS management (read, write)
- Certificate management (read, write)
- Email management (read, write)
- Billing (read)
- Organization management (read, write)

Always use the minimum required scopes for your use case.

## Troubleshooting

### 401 Unauthorized
- Check that your token is correctly formatted
- Verify the token hasn't expired
- Ensure you're using the correct authentication scheme (Bearer vs Apikey)

### 403 Forbidden
- Token may have expired
- Token doesn't have sufficient permissions for the requested operation
- Token is scoped to different resources
- Organization membership or permissions changed

### Token Renewal
When approaching expiration, renew your token:

```bash
curl -X POST "https://api.gandi.net/v5/organization/personal-access-tokens/{pat_id}" \\
     -H "Authorization: Bearer YOUR_CURRENT_PAT" \\
     -H "Content-Type: application/json"
```

## Further Reading

- [API Overview](./api-overview.md)
- [Domain Management](./domains.md)
- [Official Authentication Docs](https://api.gandi.net/docs/authentication/)

### references/domains.md

# Domain Management API

Gandi Domain Management API for registering, renewing, transferring, and managing domain names.

**Base Endpoint:** `https://api.gandi.net/v5/domain/`

## Core Operations

### List Domains

**GET** `/v5/domain/domains`

Returns list of domains you have access to.

**Query Parameters:**
- `page` - Page number for pagination
- `per_page` - Items per page (default: 25, max: 100)
- `sort_by` - Sort field (e.g., `fqdn`, `dates.registry_ends_at`)
- `sharing_id` - Filter by organization ID

**Example:**
```bash
curl -H "Authorization: Bearer YOUR_PAT" \\
     https://api.gandi.net/v5/domain/domains
```

### Get Domain Details

**GET** `/v5/domain/domains/{domain}`

Returns detailed information about a specific domain.

**Response includes:**
- FQDN (both ASCII and Unicode for IDN)
- Status (clientHold, clientTransferProhibited, etc.)
- Dates (created, expires, renewal dates)
- Contacts (owner, admin, tech, billing)
- Nameservers
- Services attached (gandilivedns, mailboxv2, etc.)
- Auto-renewal settings
- TLD information
- Transfer lock status

**Example:**
```bash
curl -H "Authorization: Bearer YOUR_PAT" \\
     https://api.gandi.net/v5/domain/domains/example.com
```

## Domain Registration

### Check Availability

**GET** `/v5/domain/check`

Check if domain names are available for registration.

**Query Parameters:**
- `name` - Domain name(s) to check (can be repeated)

**Example:**
```bash
curl -H "Authorization: Bearer YOUR_PAT" \\
     "https://api.gandi.net/v5/domain/check?name=example.com&name=example.net"
```

### Register Domain

**POST** `/v5/domain/domains`

Register a new domain name.

**Request Body:**
```json
{
  "fqdn": "example.com",
  "duration": 1,
  "owner": {
    "email": "owner@example.com",
    "given": "John",
    "family": "Doe",
    "streetaddr": "123 Main St",
    "city": "Paris",
    "zip": "75001",
    "country": "FR",
    "phone": "+33.123456789",
    "type": "individual"
  },
  "admin": "owner",
  "tech": "owner",
  "bill": "owner"
}
```

**Contact shortcuts:**
- Use `"admin": "owner"` to use same contact as owner
- Use `"admin": "bill"` to use same contact as billing

## Domain Renewal

### Renew Domain

**POST** `/v5/domain/domains/{domain}/renew`

Renew an existing domain.

**Request Body:**
```json
{
  "duration": 1
}
```

**Duration:** Number of years (typically 1-10, depends on TLD)

### Auto-Renewal

**GET** `/v5/domain/domains/{domain}/autorenew`

Get auto-renewal settings.

**PUT** `/v5/domain/domains/{domain}/autorenew`

Update auto-renewal settings.

**Request Body:**
```json
{
  "enabled": true,
  "duration": 1,
  "org_id": "your-org-id"
}
```

## Domain Transfer

### Transfer In

**POST** `/v5/domain/domains/{domain}/transfer-in`

Initiate transfer of a domain to Gandi.

**Required:**
- Auth code (from current registrar)
- Contact information
- Transfer lock must be disabled at current registrar

### Get Transfer Status

**GET** `/v5/domain/domains/{domain}/transfer-in/{operation_id}`

Check status of an in-progress transfer.

### Cancel Transfer

**DELETE** `/v5/domain/domains/{domain}/transfer-in/{operation_id}`

Cancel a pending incoming transfer.

## Domain Configuration

### Update Nameservers

**PUT** `/v5/domain/domains/{domain}/nameservers`

Update domain nameservers.

**Request Body:**
```json
{
  "nameservers": [
    "ns1.example.com",
    "ns2.example.com",
    "ns3.example.com"
  ]
}
```

**Requirements:**
- Minimum 1 nameserver
- Maximum depends on TLD (usually 13)
- Must be valid nameserver hostnames

### Update Contacts

**PATCH** `/v5/domain/domains/{domain}/contacts`

Update domain contacts (owner, admin, tech, billing).

**Request Body:**
```json
{
  "owner": {
    "email": "newemail@example.com",
    "given": "Jane",
    "family": "Doe",
    ...
  }
}
```

**Note:** Contact changes may trigger validation emails and registry approval processes.

### Domain Lock

**PUT** `/v5/domain/domains/{domain}`

Enable/disable transfer lock (if supported by TLD).

**Request Body:**
```json
{
  "status": ["clientTransferProhibited"]
}
```

**To unlock:**
```json
{
  "status": []
}
```

## Domain Information

### Contact Information Structure

```json
{
  "given": "John",
  "family": "Doe",
  "email": "john@example.com",
  "streetaddr": "123 Main St",
  "city": "Paris",
  "zip": "75001",
  "country": "FR",
  "phone": "+33.123456789",
  "type": "individual",
  "orgname": "Company Name"
}
```

**Contact types:**
- `individual` - Personal
- `company` - Corporation
- `association` - Association/non-profit
- `publicbody` - Public/government entity

**Optional fields:**
- `mobile` - Mobile phone
- `fax` - Fax number
- `state` - State/province code
- `extra_parameters` - TLD-specific requirements

### Domain Status Codes

Common status codes returned in domain information:

| Status | Meaning |
|--------|---------|
| `clientHold` | Domain suspended by owner |
| `clientUpdateProhibited` | Updates locked |
| `clientTransferProhibited` | Transfer locked |
| `clientDeleteProhibited` | Deletion locked |
| `clientRenewProhibited` | Renewal locked |
| `serverHold` | Suspended by registry/Gandi |
| `pendingTransfer` | Transfer in progress |
| `serverTransferProhibited` | Transfer blocked by registry |

See [Gandi domain status documentation](https://docs.gandi.net/en/domain_names/faq/domain_statuses.html) for details.

### Important Dates

Domain response includes lifecycle dates:

```json
{
  "dates": {
    "registry_created_at": "2019-02-13T10:04:18Z",
    "registry_ends_at": "2021-02-13T10:04:18Z",
    "created_at": "2019-02-13T11:04:18Z",
    "updated_at": "2019-02-25T16:20:49Z",
    "renew_begins_at": "2012-01-01T00:00:00Z",
    "hold_begins_at": "2021-02-13T10:04:18Z",
    "hold_ends_at": "2021-03-30T10:04:18Z",
    "deletes_at": "2021-03-30T00:04:18Z",
    "pending_delete_ends_at": "2021-05-04T10:04:18Z",
    "restore_ends_at": "2021-04-29T10:04:18Z",
    "authinfo_expires_at": "2020-02-25T16:20:49Z"
  }
}
```

**Key dates:**
- `registry_ends_at` - Domain expiration date
- `renew_begins_at` - When renewal becomes available
- `hold_begins_at` - When domain enters hold period
- `deletes_at` - When domain is deleted if not renewed
- `restore_ends_at` - Last date for domain restoration

## TLD-Specific Requirements

Some TLDs have additional requirements:

### Example: .FR domains
```json
{
  "extra_parameters": {
    "birth_date": "1990-01-01",
    "birth_city": "Paris",
    "birth_country": "FR"
  }
}
```

### Example: .EU domains
```json
{
  "extra_parameters": {
    "eu_citizen": true
  }
}
```

Consult [Gandi TLD requirements](https://docs.gandi.net/en/domain_names/common_operations/index.html) for specific TLDs.

## Tags

Add custom tags to domains for organization:

**PUT** `/v5/domain/domains/{domain}`

```json
{
  "tags": ["production", "client-abc", "expires-soon"]
}
```

Tags are useful for filtering and organizing large domain portfolios.

## Best Practices

1. **Check availability** before attempting registration
2. **Validate contact info** - Invalid info causes registration failures
3. **Enable auto-renewal** for critical domains
4. **Set transfer lock** when not transferring
5. **Monitor expiration dates** - Set up reminders
6. **Use tags** for portfolio organization
7. **Keep contacts updated** - Important for renewal notices
8. **Test in sandbox** before production operations

## Common Workflows

### Register a domain
1. Check availability
2. Prepare contact information
3. POST registration request
4. Monitor operation status
5. Verify nameservers

### Transfer a domain
1. Get auth code from current registrar
2. Unlock domain at current registrar
3. Initiate transfer at Gandi
4. Approve transfer email
5. Wait for transfer completion (typically 5-7 days)

### Renew expiring domains
1. List domains with expiration filter
2. Check balance/payment method
3. Renew each domain
4. Verify renewal success

## Error Handling

Common errors and solutions:

| Error | Solution |
|-------|----------|
| 400 - Invalid contact info | Verify all required fields are present and valid |
| 403 - Domain locked | Remove transfer lock before transferring |
| 404 - Domain not found | Verify domain name spelling |
| 409 - Domain unavailable | Domain already registered or reserved |
| 422 - Validation failed | Check TLD-specific requirements |

## Further Reading

- [API Overview](./api-overview.md)
- [Authentication](./authentication.md)
- [LiveDNS Management](./livedns.md)
- [Official Domain API Docs](https://api.gandi.net/docs/domains/)
- [Gandi Domain Name Documentation](https://docs.gandi.net/en/domain_names/)

### references/livedns.md

# LiveDNS Management API

Gandi LiveDNS API for managing DNS zones and records.

**Base Endpoint:** `https://api.gandi.net/v5/livedns/`

## Overview

LiveDNS is Gandi's modern DNS hosting service. The API allows you to:
- Manage DNS zones and records
- Create and update DNS records (A, AAAA, CNAME, MX, TXT, etc.)
- Configure DNSSEC
- Set up zone sharing and AXFR
- Manage DNS snapshots

## Domains & Zones

### List Domains

**GET** `/v5/livedns/domains`

List all domains using Gandi LiveDNS.

**Query Parameters:**
- `per_page` - Items per page (default: 25, max: 100)
- `page` - Page number
- `sharing_id` - Filter by organization

**Example:**
```bash
curl -H "Authorization: Bearer YOUR_PAT" \\
     https://api.gandi.net/v5/livedns/domains
```

### Get Domain Info

**GET** `/v5/livedns/domains/{fqdn}`

Get DNS information for a specific domain.

**Response includes:**
- Zone UUID
- Nameservers
- DNSSEC status
- Automatic snapshots settings

### Attach Domain to Zone

**POST** `/v5/livedns/domains/{fqdn}`

Attach a domain to use Gandi LiveDNS.

**Example:**
```bash
curl -X POST \\
     -H "Authorization: Bearer YOUR_PAT" \\
     -H "Content-Type: application/json" \\
     https://api.gandi.net/v5/livedns/domains/example.com
```

### Detach Domain

**DELETE** `/v5/livedns/domains/{fqdn}`

Detach a domain from LiveDNS (reverts to parked nameservers).

## DNS Records

### List All Records

**GET** `/v5/livedns/domains/{fqdn}/records`

Get all DNS records for a domain.

**Example:**
```bash
curl -H "Authorization: Bearer YOUR_PAT" \\
     https://api.gandi.net/v5/livedns/domains/example.com/records
```

**Response:**
```json
[
  {
    "rrset_type": "A",
    "rrset_name": "@",
    "rrset_ttl": 10800,
    "rrset_values": ["192.168.1.1"]
  },
  {
    "rrset_type": "CNAME",
    "rrset_name": "www",
    "rrset_ttl": 10800,
    "rrset_values": ["@"]
  }
]
```

### Get Records by Type

**GET** `/v5/livedns/domains/{fqdn}/records/{name}/{type}`

Get specific DNS records by name and type.

**Example:**
```bash
curl -H "Authorization: Bearer YOUR_PAT" \\
     https://api.gandi.net/v5/livedns/domains/example.com/records/@/A
```

### Create/Update Records

**PUT** `/v5/livedns/domains/{fqdn}/records/{name}/{type}`

Create or replace DNS records.

**Request Body:**
```json
{
  "rrset_ttl": 10800,
  "rrset_values": ["192.168.1.1", "192.168.1.2"]
}
```

**Example - Add A record:**
```bash
curl -X PUT \\
     -H "Authorization: Bearer YOUR_PAT" \\
     -H "Content-Type: application/json" \\
     -d '{"rrset_ttl": 10800, "rrset_values": ["192.168.1.1"]}' \\
     https://api.gandi.net/v5/livedns/domains/example.com/records/@/A
```

**Example - Add subdomain:**
```bash
curl -X PUT \\
     -H "Authorization: Bearer YOUR_PAT" \\
     -H "Content-Type: application/json" \\
     -d '{"rrset_ttl": 10800, "rrset_values": ["192.168.1.10"]}' \\
     https://api.gandi.net/v5/livedns/domains/example.com/records/blog/A
```

### Update All Records

**PUT** `/v5/livedns/domains/{fqdn}/records`

Replace all DNS records at once (useful for bulk updates).

**Request Body:**
```json
{
  "items": [
    {
      "rrset_type": "A",
      "rrset_name": "@",
      "rrset_ttl": 10800,
      "rrset_values": ["192.168.1.1"]
    },
    {
      "rrset_type": "CNAME",
      "rrset_name": "www",
      "rrset_ttl": 10800,
      "rrset_values": ["@"]
    }
  ]
}
```

### Delete Records

**DELETE** `/v5/livedns/domains/{fqdn}/records/{name}/{type}`

Delete specific DNS records.

**Example:**
```bash
curl -X DELETE \\
     -H "Authorization: Bearer YOUR_PAT" \\
     https://api.gandi.net/v5/livedns/domains/example.com/records/old/A
```

## Record Types

Supported DNS record types:

| Type | Description | Example Value |
|------|-------------|---------------|
| **A** | IPv4 address | `192.168.1.1` |
| **AAAA** | IPv6 address | `2001:db8::1` |
| **CNAME** | Canonical name | `example.com.` |
| **MX** | Mail exchange | `10 mail.example.com.` |
| **TXT** | Text record | `"v=spf1 include:_spf.google.com ~all"` |
| **NS** | Nameserver | `ns1.example.com.` |
| **SRV** | Service locator | `10 20 5060 sipserver.example.com.` |
| **CAA** | Certificate authority | `0 issue "letsencrypt.org"` |
| **PTR** | Pointer | `example.com.` |
| **SPF** | Sender policy | `"v=spf1 ..."` (use TXT instead) |

### Record Name Conventions

- `@` - Root domain (example.com)
- `www` - Subdomain (www.example.com)
- `*` - Wildcard (*.example.com)
- `_service._proto` - Service records (e.g., `_http._tcp`)

### TTL (Time To Live)

- Measured in seconds
- Default: 10800 (3 hours)
- Minimum: 300 (5 minutes)
- Maximum: 2592000 (30 days)
- Lower TTL = faster propagation, more DNS queries
- Higher TTL = slower propagation, fewer DNS queries

## Common Record Examples

### Basic Website Setup

```json
{
  "items": [
    {
      "rrset_type": "A",
      "rrset_name": "@",
      "rrset_ttl": 10800,
      "rrset_values": ["192.168.1.1"]
    },
    {
      "rrset_type": "CNAME",
      "rrset_name": "www",
      "rrset_ttl": 10800,
      "rrset_values": ["@"]
    }
  ]
}
```

### Email Configuration (Google Workspace)

```json
{
  "items": [
    {
      "rrset_type": "MX",
      "rrset_name": "@",
      "rrset_ttl": 10800,
      "rrset_values": [
        "1 ASPMX.L.GOOGLE.COM.",
        "5 ALT1.ASPMX.L.GOOGLE.COM.",
        "5 ALT2.ASPMX.L.GOOGLE.COM.",
        "10 ALT3.ASPMX.L.GOOGLE.COM.",
        "10 ALT4.ASPMX.L.GOOGLE.COM."
      ]
    },
    {
      "rrset_type": "TXT",
      "rrset_name": "@",
      "rrset_ttl": 10800,
      "rrset_values": [
        "v=spf1 include:_spf.google.com ~all"
      ]
    }
  ]
}
```

### DKIM Record

```json
{
  "rrset_type": "TXT",
  "rrset_name": "default._domainkey",
  "rrset_ttl": 10800,
  "rrset_values": [
    "v=DKIM1; k=rsa; p=MIGfMA0GCS..."
  ]
}
```

### CAA Records (Let's Encrypt)

```json
{
  "rrset_type": "CAA",
  "rrset_name": "@",
  "rrset_ttl": 10800,
  "rrset_values": [
    "0 issue \"letsencrypt.org\"",
    "0 issuewild \"letsencrypt.org\""
  ]
}
```

## Snapshots

LiveDNS supports automatic snapshots of your DNS zone configuration.

### List Snapshots

**GET** `/v5/livedns/domains/{fqdn}/snapshots`

Get list of available snapshots.

### Create Snapshot

**POST** `/v5/livedns/domains/{fqdn}/snapshots`

Create a manual snapshot.

**Request Body:**
```json
{
  "name": "Before migration"
}
```

### Restore Snapshot

**POST** `/v5/livedns/domains/{fqdn}/snapshots/{snapshot_id}`

Restore DNS zone from a snapshot.

### Delete Snapshot

**DELETE** `/v5/livedns/domains/{fqdn}/snapshots/{snapshot_id}`

Delete a snapshot.

## DNSSEC

### Get DNSSEC Keys

**GET** `/v5/livedns/domains/{fqdn}/dnskeys`

Get DNSSEC public keys for the domain.

### Enable DNSSEC

**PUT** `/v5/livedns/domains/{fqdn}/dnskeys`

Enable DNSSEC for the domain.

**Note:** DNSSEC must be supported by your TLD and enabled at the registry level.

## AXFR & Zone Transfer

### TSIG Keys

For secure zone transfers, you can create TSIG (Transaction Signature) keys.

### List TSIG Keys

**GET** `/v5/livedns/axfr/tsig`

List your TSIG keys.

### Create TSIG Key

**POST** `/v5/livedns/axfr/tsig`

Create a new TSIG key for zone transfers.

### Get TSIG Key

**GET** `/v5/livedns/axfr/tsig/{id}`

Get details of a specific TSIG key, including configuration samples for:
- BIND
- Knot
- NSD
- PowerDNS

## Best Practices

1. **Use appropriate TTL values**
   - Lower (300s) for testing/migration
   - Higher (10800s+) for stable production

2. **Always test changes**
   - Use `dig` or `nslookup` to verify
   - Wait for TTL to expire before expecting full propagation

3. **Create snapshots before major changes**
   - Easy rollback if something goes wrong

4. **Use DNSSEC when possible**
   - Enhanced security against DNS spoofing

5. **Organize with subdomains**
   - `api.example.com`, `staging.example.com`, etc.

6. **Implement SPF, DKIM, DMARC**
   - Improve email deliverability

7. **Use CAA records**
   - Restrict which CAs can issue certificates

8. **Monitor DNS changes**
   - Keep audit logs of who changed what

## DNS Propagation

After making DNS changes:

1. **Local DNS cache:** ~5 minutes
2. **ISP DNS cache:** Based on TTL
3. **Global propagation:** 24-48 hours (worst case)

**Speed up propagation:**
- Lower TTL before making changes
- Wait for old TTL to expire
- Make your changes
- Raise TTL back to normal

## Troubleshooting

### Changes not visible

1. Check TTL - may need to wait
2. Clear local DNS cache:
   - macOS: `sudo dscacheutil -flushcache`
   - Windows: `ipconfig /flushdns`
   - Linux: `sudo systemd-resolve --flush-caches`
3. Query Gandi's nameservers directly:
   ```bash
   dig @ns1.gandi.net example.com
   ```

### Record validation errors

- Ensure proper formatting
- Include trailing dots for FQDNs (e.g., `mail.example.com.`)
- Check MX priority syntax
- Validate TXT record quotes

### Zone transfer issues

- Verify TSIG key configuration
- Check firewall rules (port 53 TCP)
- Ensure secondary nameserver is authorized

## Further Reading

- [API Overview](./api-overview.md)
- [Authentication](./authentication.md)
- [Domain Management](./domains.md)
- [Official LiveDNS Docs](https://api.gandi.net/docs/livedns/)
- [Gandi DNS Documentation](https://docs.gandi.net/en/domain_names/common_operations/dns_records.html)

### references/setup.md

# Setup Guide

How to set up and configure the Gandi skill for Moltbot.

## Prerequisites

1. **Gandi Account** - Active account at [gandi.net](https://www.gandi.net)
2. **Personal Access Token** - Created from Gandi Admin
3. **Moltbot** - Version 2026.1 or higher

## Step 1: Create Personal Access Token

1. Log in to [Gandi Admin](https://admin.gandi.net)
2. Navigate to **Organizations** → **Account** → **Personal Access Tokens**
3. Click **"Create a token"**
4. Configure token settings:
   - **Name:** Moltbot Gandi Skill
   - **Organization:** Select your organization
   - **Scopes:** Select required permissions:
     - ✅ Domain management (read, write)
     - ✅ DNS management (read, write)
     - ✅ Certificate management (read) - optional
     - ✅ Email management (read, write) - optional
5. Click **Create**
6. **Copy the token immediately** - you won't be able to see it again!

### Recommended Scopes

**Minimum (read-only):**
- Domain: read
- LiveDNS: read

**Standard (full management):**
- Domain: read, write
- LiveDNS: read, write
- Certificate: read
- Email: read, write

**Production (restricted):**
- Create separate tokens for different operations
- Use minimal required scopes
- Rotate tokens regularly

## Step 2: Store API Credentials

Store your Personal Access Token securely in your config directory:

```bash
# Create config directory
mkdir -p ~/.config/gandi

# Store token (replace YOUR_TOKEN with actual token)
echo "YOUR_PERSONAL_ACCESS_TOKEN" > ~/.config/gandi/api_token

# Set secure permissions (owner read-only)
chmod 600 ~/.config/gandi/api_token

# Optionally store API URL (defaults to production)
echo "https://api.gandi.net" > ~/.config/gandi/api_url
```

### File Locations

The skill expects credentials at:

| File | Purpose |
|------|---------|
| `~/.config/gandi/api_token` | Personal Access Token |
| `~/.config/gandi/api_url` | API endpoint (optional) |

### Using Sandbox Environment

For testing without affecting production:

```bash
# Create sandbox token at: https://admin.sandbox.gandi.net
echo "YOUR_SANDBOX_TOKEN" > ~/.config/gandi/api_token
echo "https://api.sandbox.gandi.net" > ~/.config/gandi/api_url
```

## Step 3: Install the Skill

### Via Moltbot (when published)

```bash
moltbot skills install gandi-skill
```

### Manual Installation

```bash
# Clone the repository
git clone https://github.com/chrisagiddings/moltbot-gandi-skill.git

# Copy to Moltbot skills directory
cp -r moltbot-gandi-skill/gandi-skill ~/.local/share/moltbot/skills/

# Restart Moltbot
moltbot restart
```

## Step 4: Verify Setup

Test that authentication works:

```bash
# Test credential loading (manual verification)
cat ~/.config/gandi/api_token
```

Expected output: Your Personal Access Token (should be a long alphanumeric string starting with `pat_`)

## Troubleshooting

### Token Not Found

**Error:** `Cannot find API token`

**Solution:**
```bash
# Verify file exists
ls -la ~/.config/gandi/api_token

# Check permissions
# Should show: -rw------- (600)
ls -l ~/.config/gandi/api_token

# Recreate if needed
echo "YOUR_TOKEN" > ~/.config/gandi/api_token
chmod 600 ~/.config/gandi/api_token
```

### Authentication Failed (401)

**Error:** `401 Unauthorized`

**Causes:**
- Token is incorrect or expired
- Token was deleted from Gandi Admin
- Wrong authentication format

**Solution:**
1. Verify token in Gandi Admin
2. Create new token if expired
3. Update stored token file
4. Restart Moltbot

### Permission Denied (403)

**Error:** `403 Forbidden`

**Causes:**
- Token doesn't have required scopes
- Token is scoped to different organization
- Token has expired

**Solution:**
1. Check token scopes in Gandi Admin
2. Create new token with required permissions
3. Update stored token
4. Verify organization membership

### API Rate Limit (429)

**Error:** `429 Too Many Requests`

**Cause:** Exceeded 1000 requests per minute limit

**Solution:**
- Wait 60 seconds
- Implement request throttling
- Reduce API call frequency
- Consider caching results

## Security Best Practices

### Token Storage

✅ **DO:**
- Store in `~/.config/gandi/` with 600 permissions
- Use different tokens for different environments
- Rotate tokens regularly (monthly/quarterly)
- Revoke unused tokens
- Keep tokens out of version control

❌ **DON'T:**
- Commit tokens to git repositories
- Share tokens between users/systems
- Use API keys (deprecated)
- Store tokens in plain text in scripts
- Give tokens unnecessary scopes

### .gitignore

Ensure your `.gitignore` includes:

```gitignore
# Gandi credentials
**/.config/gandi/
**/api_token
**/api_key
*.key
*.pem
```

### Environment Variables

For CI/CD or scripts, use environment variables:

```bash
export GANDI_API_TOKEN="your_token_here"
```

Then modify the skill to read from `$GANDI_API_TOKEN` if file doesn't exist.

## Multiple Organizations

If you manage multiple Gandi organizations:

### Option 1: Organization Selection

Use `sharing_id` parameter in API calls to specify which organization to use:

```bash
curl -H "Authorization: Bearer YOUR_TOKEN" \\
     "https://api.gandi.net/v5/domain/domains?sharing_id=org-uuid"
```

### Option 2: Multiple Tokens

Create separate tokens for each organization:

```bash
~/.config/gandi/
├── api_token_org1
├── api_token_org2
└── api_token_org3
```

Configure the skill to use the appropriate token file based on context.

### Option 3: Profile System

Create a profile configuration:

```json
{
  "profiles": {
    "personal": {
      "token_file": "~/.config/gandi/personal_token",
      "org_id": "uuid-1"
    },
    "work": {
      "token_file": "~/.config/gandi/work_token",
      "org_id": "uuid-2"
    }
  },
  "default_profile": "personal"
}
```

## Testing

### Test Domain List

```bash
# Should return list of your domains
curl -H "Authorization: Bearer $(cat ~/.config/gandi/api_token)" \\
     https://api.gandi.net/v5/domain/domains
```

### Test DNS Query

```bash
# Replace example.com with your domain
curl -H "Authorization: Bearer $(cat ~/.config/gandi/api_token)" \\
     https://api.gandi.net/v5/livedns/domains/example.com/records
```

### Test Organization Access

```bash
# Should return your organizations
curl -H "Authorization: Bearer $(cat ~/.config/gandi/api_token)" \\
     https://api.gandi.net/v5/organization/organizations
```

## Next Steps

Once setup is complete:

1. Read [Domain Management](./domains.md) guide
2. Read [LiveDNS Management](./livedns.md) guide
3. Explore [API Overview](./api-overview.md)
4. Try example commands with Moltbot

## Support

**Issues:** [GitHub Issues](https://github.com/chrisagiddings/moltbot-gandi-skill/issues)

**Gandi Support:**
- [Help Center](https://help.gandi.net/)
- [API Documentation](https://api.gandi.net/docs/)
- [Community Forum](https://community.gandi.net/)

**Moltbot:**
- [Documentation](https://github.com/openclaw/openclaw)
- [Discord Community](https://discord.gg/clawd)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chrisagiddings",
  "slug": "gandi-skill",
  "displayName": "Gandi - Registrar & DNS",
  "latest": {
    "version": "0.2.5",
    "publishedAt": 1770785344517,
    "commit": "https://github.com/openclaw/skills/commit/27e97b0ac915d33b52098a3306e17a056e8a23c2"
  },
  "history": [
    {
      "version": "0.2.3",
      "publishedAt": 1770774699104,
      "commit": "https://github.com/openclaw/skills/commit/40ada3aeae73cfc9720fc6e1e3c01556ac72d1d3"
    },
    {
      "version": "0.3.0",
      "publishedAt": 1770585363195,
      "commit": "https://github.com/openclaw/skills/commit/2cd5595023063ee715d8ba700dd0a5ad4be3c110"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770089412291,
      "commit": "https://github.com/clawdbot/skills/commit/f9d043cd63c8abbdd53dbf5d59a32038272ea72e"
    }
  ]
}
```

### config.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Gandi Domain Registrar Skill Configuration",
  "description": "Configuration for the Gandi domain registrar integration",
  "type": "object",
  "properties": {
    "apiToken": {
      "type": "string",
      "title": "API Token",
      "description": "Gandi Personal Access Token (PAT) for single-organization use. Supports environment variable references like ${GANDI_API_TOKEN}",
      "sensitive": true,
      "format": "password",
      "minLength": 10,
      "examples": ["${GANDI_API_TOKEN}", "your-personal-access-token-here"]
    },
    "apiUrl": {
      "type": "string",
      "title": "API URL",
      "description": "Gandi API base URL (optional, defaults to production). Use https://api.sandbox.gandi.net for testing",
      "format": "uri",
      "default": "https://api.gandi.net",
      "examples": ["https://api.gandi.net", "https://api.sandbox.gandi.net"]
    },
    "organizations": {
      "type": "array",
      "title": "Organizations",
      "description": "Multi-organization support. Define multiple Gandi organizations with separate tokens. If present, overrides single apiToken",
      "items": {
        "type": "object",
        "required": ["name", "apiToken", "sharingId"],
        "properties": {
          "name": {
            "type": "string",
            "title": "Name",
            "description": "Internal identifier for this organization (e.g., 'personal', 'work')",
            "pattern": "^[a-z0-9_-]+$",
            "minLength": 1,
            "examples": ["personal", "work", "client1"]
          },
          "label": {
            "type": "string",
            "title": "Label",
            "description": "Human-readable label for this organization",
            "minLength": 1,
            "examples": ["Personal Domains", "Work Organization", "Client - Acme Corp"]
          },
          "apiToken": {
            "type": "string",
            "title": "API Token",
            "description": "Gandi Personal Access Token for this organization. Supports environment variables",
            "sensitive": true,
            "format": "password",
            "minLength": 10,
            "examples": ["${GANDI_TOKEN_PERSONAL}", "${GANDI_TOKEN_WORK}"]
          },
          "sharingId": {
            "type": "string",
            "title": "Organization ID",
            "description": "Gandi organization UUID (sharing_id). Found in API response from /v5/organization/organizations",
            "format": "uuid",
            "pattern": "^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
            "examples": ["17672a84-e05e-11e7-b536-00163e6dc886"]
          },
          "default": {
            "type": "boolean",
            "title": "Default",
            "description": "Use this organization as the default when none is specified",
            "default": false
          }
        }
      }
    },
    "domainChecker": {
      "type": "object",
      "title": "Domain Availability Checker",
      "description": "Configuration for domain availability checking and suggestions",
      "properties": {
        "tlds": {
          "type": "object",
          "title": "TLD Configuration",
          "properties": {
            "mode": {
              "type": "string",
              "title": "TLD Mode",
              "description": "How to handle TLD lists",
              "enum": ["extend", "replace"],
              "default": "extend",
              "enumDescriptions": [
                "Merge custom TLDs with defaults",
                "Use only custom TLDs (ignore defaults)"
              ]
            },
            "defaults": {
              "type": "array",
              "title": "Default TLDs",
              "description": "Default TLD list (used when mode is 'extend' or when custom is empty)",
              "items": {
                "type": "string",
                "pattern": "^[a-z0-9-]+$"
              },
              "default": ["com", "net", "org", "info", "io", "dev", "app", "ai", "tech", "co", "biz", "me", "us"],
              "examples": [["com", "net", "org", "io", "dev", "app"]]
            },
            "custom": {
              "type": "array",
              "title": "Custom TLDs",
              "description": "Custom TLD list to add or replace defaults",
              "items": {
                "type": "string",
                "pattern": "^[a-z0-9-]+$"
              },
              "default": [],
              "examples": [["co.uk", "co.ua", "eu", "de"]]
            }
          }
        },
        "variations": {
          "type": "object",
          "title": "Name Variations",
          "description": "Domain name variation generation settings",
          "properties": {
            "enabled": {
              "type": "boolean",
              "title": "Enabled",
              "description": "Enable domain name variation generation",
              "default": true
            },
            "patterns": {
              "type": "array",
              "title": "Variation Patterns",
              "description": "Which types of variations to generate",
              "items": {
                "type": "string",
                "enum": ["hyphenated", "abbreviated", "prefix", "suffix", "numbers"]
              },
              "default": ["hyphenated", "abbreviated", "prefix", "suffix", "numbers"],
              "uniqueItems": true
            },
            "prefixes": {
              "type": "array",
              "title": "Prefixes",
              "description": "Word prefixes for prefix variations",
              "items": {
                "type": "string"
              },
              "default": ["get", "my", "the", "try"],
              "examples": [["get", "my", "the", "try", "use"]]
            },
            "suffixes": {
              "type": "array",
              "title": "Suffixes",
              "description": "Word suffixes for suffix variations",
              "items": {
                "type": "string"
              },
              "default": ["app", "hub", "io", "ly", "ai", "hq"],
              "examples": [["app", "hub", "io", "ly", "ai", "hq", "dev"]]
            },
            "maxNumbers": {
              "type": "integer",
              "title": "Max Numbers",
              "description": "Maximum number suffix to generate (e.g., 3 = domain2, domain3, domain4)",
              "minimum": 1,
              "maximum": 10,
              "default": 3
            }
          }
        },
        "rateLimit": {
          "type": "object",
          "title": "Rate Limiting",
          "description": "API rate limiting configuration for good citizenship",
          "properties": {
            "maxConcurrent": {
              "type": "integer",
              "title": "Max Concurrent Requests",
              "description": "Maximum number of concurrent API requests",
              "minimum": 1,
              "maximum": 10,
              "default": 3
            },
            "delayMs": {
              "type": "integer",
              "title": "Delay Between Requests (ms)",
              "description": "Minimum delay between requests in milliseconds",
              "minimum": 0,
              "maximum": 5000,
              "default": 200
            },
            "maxRequestsPerMinute": {
              "type": "integer",
              "title": "Max Requests Per Minute",
              "description": "Maximum requests per minute (Gandi allows 1000, we use 10%)",
              "minimum": 1,
              "maximum": 1000,
              "default": 100
            }
          }
        },
        "limits": {
          "type": "object",
          "title": "Result Limits",
          "description": "Limits on result counts to prevent excessive API usage",
          "properties": {
            "maxTlds": {
              "type": "integer",
              "title": "Max TLDs to Check",
              "description": "Maximum number of TLDs to check in suggestions",
              "minimum": 1,
              "maximum": 20,
              "default": 5
            },
            "maxVariations": {
              "type": "integer",
              "title": "Max Name Variations",
              "description": "Maximum number of name variations to generate",
              "minimum": 1,
              "maximum": 50,
              "default": 10
            }
          }
        }
      }
    }
  },
  "examples": [
    {
      "apiToken": "${GANDI_API_TOKEN}"
    },
    {
      "apiToken": "${GANDI_API_TOKEN}",
      "domainChecker": {
        "tlds": {
          "mode": "extend",
          "custom": ["co.uk", "eu"]
        },
        "limits": {
          "maxTlds": 5,
          "maxVariations": 10
        }
      }
    },
    {
      "organizations": [
        {
          "name": "personal",
          "label": "Personal Domains",
          "apiToken": "${GANDI_TOKEN_PERSONAL}",
          "sharingId": "17672a84-e05e-11e7-b536-00163e6dc886",
          "default": true
        },
        {
          "name": "work",
          "label": "Work Organization",
          "apiToken": "${GANDI_TOKEN_WORK}",
          "sharingId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
        }
      ]
    }
  ]
}
```

### config/domain-checker-defaults.json

```json
{
  "tlds": {
    "mode": "extend",
    "defaults": [
      "com",
      "net",
      "org",
      "info",
      "io",
      "dev",
      "app",
      "ai",
      "tech",
      "co",
      "biz",
      "me",
      "us"
    ],
    "custom": []
  },
  "variations": {
    "enabled": true,
    "patterns": [
      "hyphenated",
      "abbreviated",
      "prefix",
      "suffix",
      "numbers"
    ],
    "prefixes": ["get", "my", "the", "try"],
    "suffixes": ["app", "hub", "io", "ly", "ai", "hq"],
    "maxNumbers": 3
  },
  "rateLimit": {
    "maxConcurrent": 3,
    "delayMs": 200,
    "maxRequestsPerMinute": 100
  },
  "limits": {
    "maxTlds": 5,
    "maxVariations": 10
  }
}
```

### scripts/add-dns-record.js

```javascript
#!/usr/bin/env node

/**
 * Add or update a DNS record
 * Usage: node add-dns-record.js <domain> <name> <type> <value> [ttl]
 * Examples:
 *   node add-dns-record.js example.com @ A 192.168.1.1
 *   node add-dns-record.js example.com www CNAME @ 300
 *   node add-dns-record.js example.com @ MX "10 mail.example.com." 10800
 */

import { 
  createDnsRecord, 
  validateRecordValue, 
  getDnsRecord,
  sanitizeDomain,
  sanitizeRecordName,
  sanitizeTTL
} from './gandi-api.js';

const [,, rawDomain, rawName, type, ...rest] = process.argv;

// Check required arguments
if (!rawDomain || !rawName || !type || rest.length === 0) {
  console.error('❌ Usage: node add-dns-record.js <domain> <name> <type> <value> [ttl]');
  console.error('');
  console.error('Examples:');
  console.error('  node add-dns-record.js example.com @ A 192.168.1.1');
  console.error('  node add-dns-record.js example.com www CNAME @ 300');
  console.error('  node add-dns-record.js example.com @ MX "10 mail.example.com." 10800');
  console.error('  node add-dns-record.js example.com @ TXT "v=spf1 include:_spf.google.com ~all"');
  console.error('');
  console.error('Record types: A, AAAA, CNAME, MX, TXT, NS, SRV, CAA, PTR');
  console.error('Name: Use @ for root domain, or subdomain name');
  console.error('TTL: Time to live in seconds (300-2592000, default: 10800)');
  process.exit(1);
}

// Sanitize inputs for security
let domain, name, ttl;
try {
  domain = sanitizeDomain(rawDomain);
  name = sanitizeRecordName(rawName);
} catch (error) {
  console.error(`❌ Invalid input: ${error.message}`);
  process.exit(1);
}

// Parse TTL (last argument might be TTL)
let value;
ttl = 10800; // Default 3 hours

if (rest.length > 1) {
  // Check if last arg is a number (TTL)
  const lastArg = rest[rest.length - 1];
  if (!isNaN(parseInt(lastArg))) {
    try {
      ttl = sanitizeTTL(parseInt(lastArg));
      value = rest.slice(0, -1).join(' ');
    } catch (error) {
      console.error(`❌ Invalid TTL: ${error.message}`);
      process.exit(1);
    }
  } else {
    value = rest.join(' ');
  }
} else {
  value = rest[0];
}

async function main() {
  try {
    console.log(`🔄 Adding/updating ${type} record for ${name}.${domain}...`);
    console.log(`   Value: ${value}`);
    console.log(`   TTL: ${ttl}s`);
    console.log('');
    
    // Validate record value
    const validation = validateRecordValue(type, value);
    if (!validation.valid) {
      console.error(`❌ Validation error: ${validation.error}`);
      process.exit(1);
    }
    
    // Check if record already exists
    let existingRecord = null;
    try {
      existingRecord = await getDnsRecord(domain, name, type);
      console.log('ℹ️  Record already exists, will be replaced:');
      console.log(`   Current value(s): ${existingRecord.rrset_values.join(', ')}`);
      console.log(`   Current TTL: ${existingRecord.rrset_ttl}s`);
      console.log('');
    } catch (error) {
      // Record doesn't exist, that's okay
      console.log('ℹ️  Creating new record...');
      console.log('');
    }
    
    // Create/update the record
    const result = await createDnsRecord(domain, name, type, [value], ttl);
    
    if (result.statusCode === 201) {
      console.log('✅ DNS record created successfully!');
    } else if (result.statusCode === 200) {
      console.log('✅ DNS record updated successfully!');
    } else {
      console.log(`✅ DNS record saved (status: ${result.statusCode})`);
    }
    
    console.log('');
    console.log('📋 Record details:');
    console.log(`   Domain: ${domain}`);
    console.log(`   Name: ${name}`);
    console.log(`   Type: ${type}`);
    console.log(`   Value: ${value}`);
    console.log(`   TTL: ${ttl}s (${Math.floor(ttl / 60)} minutes)`);
    console.log('');
    console.log('⏱️  DNS propagation may take a few minutes.');
    console.log('   Verify with: dig @ns1.gandi.net ' + (name === '@' ? domain : `${name}.${domain}`) + ' ' + type);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has LiveDNS write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} not found or not using Gandi LiveDNS.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/add-email-forward.js

```javascript
#!/usr/bin/env node

/**
 * Create an email forward
 * Usage: node add-email-forward.js <domain> <mailbox> <destination> [destination2] [destination3]...
 * Examples:
 *   node add-email-forward.js example.com hello you@example.com
 *   node add-email-forward.js example.com contact support@example.com sales@example.com
 *   node add-email-forward.js example.com @ catchall@example.com  # Catch-all
 */

import { createEmailForward, getEmailForward, sanitizeDomain, sanitizeRecordName } from './gandi-api.js';

const [,, rawDomain, rawMailbox, ...destinations] = process.argv;

if (!rawDomain || !rawMailbox || destinations.length === 0) {
  console.error('❌ Usage: node add-email-forward.js <domain> <mailbox> <destination> [destination2]...');
  console.error('');
  console.error('Examples:');
  console.error('  node add-email-forward.js example.com hello you@example.com');
  console.error('  node add-email-forward.js example.com contact support@example.com sales@example.com');
  console.error('  node add-email-forward.js example.com @ catchall@example.com  # Catch-all');
  console.error('');
  console.error('Mailbox:');
  console.error('  - Use @ for catch-all (forwards all unmatched emails)');
  console.error('  - Use specific name (hello, contact, support, etc.)');
  console.error('');
  console.error('Destinations:');
  console.error('  - One or more email addresses to forward to');
  console.error('  - Multiple destinations = email sent to all');
  process.exit(1);
}

// Sanitize inputs for security
let domain, mailbox;
try {
  domain = sanitizeDomain(rawDomain);
  mailbox = sanitizeRecordName(rawMailbox); // Mailbox names follow same rules as DNS records
} catch (error) {
  console.error(`❌ Invalid input: ${error.message}`);
  process.exit(1);
}

// Validate email addresses
function isValidEmail(email) {
  return email.match(/^[^\s@]+@[^\s@]+\.[^\s@]+$/);
}

async function main() {
  try {
    // Validate destination emails
    const invalidEmails = destinations.filter(email => !isValidEmail(email));
    if (invalidEmails.length > 0) {
      console.error('❌ Invalid email address(es):');
      invalidEmails.forEach(email => console.error(`   - ${email}`));
      process.exit(1);
    }
    
    const sourceDisplay = mailbox === '@' ? '@ (catch-all)' : mailbox;
    console.log(`📧 Creating email forward for ${sourceDisplay}@${domain}...`);
    console.log(`   Forwarding to: ${destinations.join(', ')}`);
    console.log('');
    
    // Check if forward already exists
    try {
      const existing = await getEmailForward(domain, mailbox);
      console.error('❌ Email forward already exists!');
      console.error(`   Current destinations: ${existing.destinations.join(', ')}`);
      console.error('');
      console.error('💡 To update this forward:');
      console.error(`   node update-email-forward.js ${domain} ${mailbox} ${destinations.join(' ')}`);
      console.error('');
      console.error('💡 To delete and recreate:');
      console.error(`   node delete-email-forward.js ${domain} ${mailbox}`);
      process.exit(1);
    } catch (error) {
      if (error.statusCode !== 404) {
        throw error;
      }
      // Forward doesn't exist, proceed with creation
    }
    
    // Create the forward
    const result = await createEmailForward(domain, mailbox, destinations);
    
    console.log('✅ Email forward created successfully!');
    console.log('');
    console.log('📋 Forward details:');
    console.log(`   From: ${sourceDisplay}@${domain}`);
    console.log(`   To:`);
    destinations.forEach(dest => {
      console.log(`   → ${dest}`);
    });
    console.log('');
    console.log('⏱️  Email forwarding should be active immediately.');
    console.log('   Test by sending an email to ' + (mailbox === '@' ? 'any address' : mailbox) + '@' + domain);
    console.log('');
    console.log('💡 To list all forwards:');
    console.log(`   node list-email-forwards.js ${domain}`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has Email write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} not found or email service not enabled.`);
      console.error('   Enable Gandi Mail service in your domain settings.');
    } else if (error.statusCode === 409) {
      console.error('   Email forward already exists. Use update-email-forward.js instead.');
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/cert-details.js

```javascript
#!/usr/bin/env node

/**
 * View detailed SSL certificate information
 * 
 * Usage:
 *   node cert-details.js <certificate-id>
 * 
 * Examples:
 *   node cert-details.js abc123-uuid
 */

import { getCertificate } from './gandi-api.js';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node cert-details.js <certificate-id>');
  console.error('');
  console.error('Examples:');
  console.error('  node cert-details.js abc123-uuid');
  console.error('');
  console.error('💡 To list all certificates:');
  console.error('   node list-certificates.js');
  process.exit(1);
}

const certId = args[0];

// Format date nicely
function formatDate(dateString) {
  if (!dateString) return 'N/A';
  const date = new Date(dateString);
  return date.toLocaleString('en-US', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  });
}

// Main function
async function main() {
  try {
    console.log(`🔒 Fetching certificate details...`);
    console.log('');
    
    const cert = await getCertificate(certId);
    
    console.log('📋 Certificate Details:');
    console.log('');
    console.log('═'.repeat(70));
    
    // Basic info
    console.log(`Common Name: ${cert.cn || 'N/A'}`);
    
    if (cert.id || cert.uuid) {
      console.log(`ID: ${cert.id || cert.uuid}`);
    }
    
    if (cert.status) {
      const statusEmoji = {
        'valid': '✅',
        'pending': '⏳',
        'expired': '❌',
        'revoked': '🚫'
      };
      console.log(`Status: ${statusEmoji[cert.status] || '❓'} ${cert.status.toUpperCase()}`);
    }
    
    console.log('');
    
    // Subject Alternative Names
    if (cert.alt_names && cert.alt_names.length > 0) {
      console.log('Subject Alternative Names (SANs):');
      cert.alt_names.forEach(san => {
        console.log(`  • ${san}`);
      });
      console.log('');
    }
    
    // Dates
    if (cert.dates) {
      console.log('Dates:');
      if (cert.dates.created_at) {
        console.log(`  Created: ${formatDate(cert.dates.created_at)}`);
      }
      if (cert.dates.valid_from) {
        console.log(`  Valid From: ${formatDate(cert.dates.valid_from)}`);
      }
      if (cert.dates.valid_to) {
        console.log(`  Valid Until: ${formatDate(cert.dates.valid_to)}`);
        
        // Calculate expiry
        const validTo = new Date(cert.dates.valid_to);
        const now = new Date();
        const daysUntilExpiry = Math.ceil((validTo - now) / (1000 * 60 * 60 * 24));
        
        if (daysUntilExpiry < 0) {
          console.log(`  ❌ EXPIRED ${Math.abs(daysUntilExpiry)} days ago`);
        } else if (daysUntilExpiry < 30) {
          console.log(`  ⚠️  Expires in ${daysUntilExpiry} days`);
        } else {
          console.log(`  ✅ ${daysUntilExpiry} days remaining`);
        }
      }
      console.log('');
    }
    
    // Certificate details
    if (cert.package) {
      console.log(`Certificate Type: ${cert.package}`);
    }
    
    if (cert.dcv_method) {
      console.log(`Validation Method: ${cert.dcv_method.toUpperCase()}`);
    }
    
    if (cert.auto_renew !== undefined) {
      console.log(`Auto-renewal: ${cert.auto_renew ? '✅ Enabled' : '❌ Disabled'}`);
    }
    
    if (cert.key_size) {
      console.log(`Key Size: ${cert.key_size} bits`);
    }
    
    if (cert.signature_algorithm) {
      console.log(`Signature Algorithm: ${cert.signature_algorithm}`);
    }
    
    console.log('');
    
    // Additional info
    if (cert.csr) {
      console.log('CSR: Present');
    }
    
    if (cert.crt) {
      console.log('Certificate: Issued');
    }
    
    if (cert.chain) {
      console.log('Certificate Chain: Present');
    }
    
    console.log('');
    console.log('═'.repeat(70));
    
    // Actions
    console.log('');
    console.log('💡 Actions:');
    
    if (cert.status === 'valid') {
      console.log('   • Certificate is valid and active');
    } else if (cert.status === 'pending') {
      console.log('   • Certificate is pending validation');
      console.log('   • Complete domain validation to issue certificate');
    } else if (cert.status === 'expired') {
      console.log('   ⚠️  Certificate has expired!');
      console.log('   • Request a new certificate: node request-certificate.js');
    }
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Check token scopes.');
    } else if (error.statusCode === 404) {
      console.error('');
      console.error('Certificate not found. Check the certificate ID.');
      console.error('');
      console.error('💡 To list all certificates:');
      console.error('   node list-certificates.js');
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/check-domain.js

```javascript
#!/usr/bin/env node

/**
 * Check Domain Availability
 * Single domain lookup with pricing and details
 * 
 * Usage:
 *   node check-domain.js example.com
 *   node check-domain.js example  (will add .com if no TLD)
 */

import { checkAvailability, sanitizeDomain } from './gandi-api.js';

const rawDomain = process.argv[2];

if (!rawDomain) {
  console.error('Usage: node check-domain.js <domain>');
  console.error('Example: node check-domain.js example.com');
  process.exit(1);
}

// Add .com if no TLD provided
const domainWithTld = rawDomain.includes('.') ? rawDomain : `${rawDomain}.com`;

// Sanitize domain input for security
let domainToCheck;
try {
  domainToCheck = sanitizeDomain(domainWithTld);
} catch (error) {
  console.error(`❌ Invalid domain: ${error.message}`);
  process.exit(1);
}

console.log(`🔍 Checking availability for: ${domainToCheck}\n`);

try {
  const results = await checkAvailability([domainToCheck]);
  
  if (!results || !results.products || results.products.length === 0) {
    console.log('❌ No results returned from API');
    process.exit(1);
  }
  
  const product = results.products[0];
  const currency = results.currency || 'USD';
  
  // Display results
  console.log('Domain:', product.name);
  console.log('');
  
  if (product.status === 'available') {
    console.log('✅ Status: AVAILABLE');
    
    // Show pricing
    if (product.prices && product.prices.length > 0) {
      console.log('\n💰 Pricing:');
      product.prices.forEach(price => {
        const durationUnit = price.duration_unit === 'y' ? 'year' : price.duration_unit;
        const minDuration = price.min_duration || 1;
        const maxDuration = price.max_duration;
        const durationLabel = maxDuration && maxDuration !== minDuration 
          ? `${minDuration}-${maxDuration} ${durationUnit}s`
          : `${minDuration} ${durationUnit}${minDuration > 1 ? 's' : ''}`;
        
        const priceAmount = price.price_after_taxes.toFixed(2);
        
        // Show discount if available
        if (price.discount && price.normal_price_after_taxes) {
          const normalPrice = price.normal_price_after_taxes.toFixed(2);
          console.log(`  ${durationLabel}: $${priceAmount} ${currency} (normally $${normalPrice})`);
        } else {
          console.log(`  ${durationLabel}: $${priceAmount} ${currency}`);
        }
      });
    }
    
    // Show supported features
    if (product.process) {
      console.log('\n📋 Supported Features:');
      if (Array.isArray(product.process)) {
        product.process.forEach(feature => {
          console.log(`  • ${feature}`);
        });
      } else {
        console.log(`  • ${product.process}`);
      }
    }
    
    // Show TLD info
    if (product.tld) {
      console.log('\n🌐 TLD Information:');
      console.log(`  Extension: ${product.tld}`);
    }
    
  } else if (product.status === 'unavailable') {
    console.log('❌ Status: UNAVAILABLE (already registered)');
    
  } else if (product.status === 'pending') {
    console.log('⏳ Status: PENDING (registration in progress)');
    
  } else if (product.status === 'error') {
    console.log('⚠️  Status: ERROR');
    if (product.message) {
      console.log(`   Message: ${product.message}`);
    }
    
  } else {
    console.log(`ℹ️  Status: ${product.status}`);
  }
  
  // Show additional details
  if (product.taxes_included !== undefined) {
    console.log(`\n💵 Taxes included: ${product.taxes_included ? 'Yes' : 'No'}`);
  }
  
} catch (error) {
  console.error('❌ Error checking domain:', error.message);
  if (error.response) {
    console.error('API Response:', error.response);
  }
  process.exit(1);
}
```

### scripts/check-ssl.js

```javascript
#!/usr/bin/env node

/**
 * Check SSL Certificates
 * Probes all Gandi domains for SSL/TLS certificates
 * Shows which domains have SSL and which don't
 */

import { listDomains } from './gandi-api.js';
import tls from 'tls';

/**
 * Check if a domain has SSL and get certificate info
 */
async function checkSSL(domain) {
  return new Promise((resolve) => {
    const options = {
      host: domain,
      port: 443,
      servername: domain,
      rejectUnauthorized: false, // Don't fail on self-signed/expired
      timeout: 5000
    };

    const socket = tls.connect(options, () => {
      try {
        const cert = socket.getPeerCertificate();
        
        if (!cert || Object.keys(cert).length === 0) {
          socket.destroy();
          resolve({
            domain,
            hasSSL: false,
            error: 'No certificate found'
          });
          return;
        }

        // Parse certificate information
        const validFrom = new Date(cert.valid_from);
        const validTo = new Date(cert.valid_to);
        const now = new Date();
        const daysUntilExpiry = Math.ceil((validTo - now) / (1000 * 60 * 60 * 24));
        const isValid = now >= validFrom && now <= validTo;
        
        // Parse issuer
        let issuer = 'Unknown';
        if (cert.issuer) {
          if (cert.issuer.O) {
            issuer = cert.issuer.O;
          } else if (cert.issuer.CN) {
            issuer = cert.issuer.CN;
          }
        }
        
        // Simplify common issuer names
        if (issuer.includes('Let\'s Encrypt') || issuer.includes('R3') || issuer.includes('R10')) {
          issuer = 'Let\'s Encrypt';
        } else if (issuer.includes('Google')) {
          issuer = 'Google Trust Services';
        } else if (issuer.includes('Cloudflare')) {
          issuer = 'Cloudflare';
        } else if (issuer.includes('DigiCert')) {
          issuer = 'DigiCert';
        } else if (issuer.includes('Sectigo')) {
          issuer = 'Sectigo';
        } else if (issuer.includes('Gandi')) {
          issuer = 'Gandi';
        }

        socket.destroy();
        resolve({
          domain,
          hasSSL: true,
          issuer,
          validFrom,
          validTo,
          daysUntilExpiry,
          isValid,
          subject: cert.subject?.CN || domain,
          altNames: cert.subjectaltname?.split(', ').map(n => n.replace('DNS:', '')) || []
        });
      } catch (error) {
        socket.destroy();
        resolve({
          domain,
          hasSSL: false,
          error: error.message
        });
      }
    });

    socket.on('error', (error) => {
      resolve({
        domain,
        hasSSL: false,
        error: error.message
      });
    });

    socket.on('timeout', () => {
      socket.destroy();
      resolve({
        domain,
        hasSSL: false,
        error: 'Connection timeout'
      });
    });

    socket.setTimeout(5000);
  });
}

console.log('🔒 Checking SSL certificates for all Gandi domains...\n');

try {
  const domains = await listDomains();
  
  if (!domains || domains.length === 0) {
    console.log('No domains found.');
    process.exit(0);
  }

  console.log(`Probing ${domains.length} domains... (this may take a minute)\n`);

  // Check all domains concurrently (with some throttling)
  const batchSize = 10;
  const results = [];
  
  for (let i = 0; i < domains.length; i += batchSize) {
    const batch = domains.slice(i, i + batchSize);
    const batchResults = await Promise.all(
      batch.map(d => checkSSL(d.fqdn))
    );
    results.push(...batchResults);
  }

  // Segment results
  const withoutSSL = results.filter(r => !r.hasSSL);
  const withSSL = results.filter(r => r.hasSSL);
  const expired = withSSL.filter(r => !r.isValid && r.daysUntilExpiry < 0);
  const expiringSoon = withSSL.filter(r => r.isValid && r.daysUntilExpiry < 30);

  // Display results
  console.log('═'.repeat(70));
  console.log('RESULTS');
  console.log('═'.repeat(70));
  console.log('');

  // Critical: No SSL
  if (withoutSSL.length > 0) {
    console.log('⚠️  DOMAINS WITHOUT SSL (CRITICAL)');
    console.log('─'.repeat(70));
    withoutSSL.forEach((r, i) => {
      console.log(`${i + 1}. ${r.domain}`);
      console.log(`   Error: ${r.error}`);
      console.log('');
    });
  }

  // Critical: Expired
  if (expired.length > 0) {
    console.log('❌ EXPIRED SSL CERTIFICATES');
    console.log('─'.repeat(70));
    expired.forEach((r, i) => {
      console.log(`${i + 1}. ${r.domain}`);
      console.log(`   Issuer: ${r.issuer}`);
      console.log(`   Expired: ${r.validTo.toDateString()} (${Math.abs(r.daysUntilExpiry)} days ago)`);
      console.log('');
    });
  }

  // Warning: Expiring soon
  if (expiringSoon.length > 0) {
    console.log('⚠️  SSL CERTIFICATES EXPIRING SOON (<30 days)');
    console.log('─'.repeat(70));
    expiringSoon.forEach((r, i) => {
      console.log(`${i + 1}. ${r.domain}`);
      console.log(`   Issuer: ${r.issuer}`);
      console.log(`   Expires: ${r.validTo.toDateString()} (${r.daysUntilExpiry} days)`);
      console.log('');
    });
  }

  // Good: SSL working
  if (withSSL.length > 0) {
    console.log('✅ DOMAINS WITH VALID SSL');
    console.log('─'.repeat(70));
    
    // Group by issuer
    const byIssuer = {};
    withSSL.filter(r => r.isValid && r.daysUntilExpiry >= 30).forEach(r => {
      if (!byIssuer[r.issuer]) {
        byIssuer[r.issuer] = [];
      }
      byIssuer[r.issuer].push(r);
    });

    Object.keys(byIssuer).sort().forEach(issuer => {
      console.log(`\n${issuer}:`);
      byIssuer[issuer].forEach(r => {
        console.log(`  • ${r.domain}`);
        console.log(`    Expires: ${r.validTo.toDateString()} (${r.daysUntilExpiry} days)`);
      });
    });
    console.log('');
  }

  // Summary
  console.log('═'.repeat(70));
  console.log('SUMMARY');
  console.log('═'.repeat(70));
  console.log(`Total domains: ${domains.length}`);
  console.log(`With SSL: ${withSSL.length}`);
  console.log(`Without SSL: ${withoutSSL.length}`);
  if (expired.length > 0) {
    console.log(`Expired: ${expired.length} ⚠️`);
  }
  if (expiringSoon.length > 0) {
    console.log(`Expiring soon: ${expiringSoon.length} ⚠️`);
  }
  
  // Issuer breakdown
  if (withSSL.length > 0) {
    console.log('\nCertificate Issuers:');
    const issuerCounts = {};
    withSSL.forEach(r => {
      issuerCounts[r.issuer] = (issuerCounts[r.issuer] || 0) + 1;
    });
    Object.entries(issuerCounts)
      .sort((a, b) => b[1] - a[1])
      .forEach(([issuer, count]) => {
        console.log(`  ${issuer}: ${count}`);
      });
  }

} catch (error) {
  console.log('❌ Error:', error.message);
  
  if (error.statusCode === 401 || error.statusCode === 403) {
    console.log('\n💡 Authentication error. Run: node test-auth.js');
  }
  
  process.exit(1);
}
```

### scripts/config-helper.js

```javascript
#!/usr/bin/env node

/**
 * Configuration Helper for Gandi Skill
 * Reads from Gateway Console config with fallback to file-based config
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { loadProfiles } from './profile-manager.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const CONFIG_DIR = path.join(process.env.HOME, '.config', 'gandi');
const LEGACY_TOKEN_FILE = path.join(CONFIG_DIR, 'api_token');
const LEGACY_URL_FILE = path.join(CONFIG_DIR, 'api_url');

/**
 * Try to read Gateway config from Clawdbot
 * This assumes Gateway config is available at a standard location
 */
function readGatewayConfig() {
  // Possible Gateway config locations
  const configPaths = [
    path.join(process.env.HOME, '.clawdbot', 'clawdbot.json'),
    path.join(process.env.HOME, '.moltbot', 'moltbot.json'),
    path.join(process.env.HOME, '.config', 'clawdbot', 'config.json'),
  ];
  
  for (const configPath of configPaths) {
    if (fs.existsSync(configPath)) {
      try {
        const data = fs.readFileSync(configPath, 'utf8');
        const config = JSON.parse(data);
        
        // Extract Gandi skill config
        const gandiConfig = config.skills?.entries?.gandi?.config;
        
        if (gandiConfig) {
          return resolveEnvVars(gandiConfig);
        }
      } catch (error) {
        // Ignore parse errors, try next location
        console.warn(`Warning: Could not parse ${configPath}: ${error.message}`);
      }
    }
  }
  
  return null;
}

/**
 * Resolve environment variable references in config
 * Replaces ${VAR_NAME} with process.env.VAR_NAME
 */
function resolveEnvVars(obj) {
  if (typeof obj === 'string') {
    // Replace ${VAR} with environment variable
    return obj.replace(/\$\{([^}]+)\}/g, (match, varName) => {
      return process.env[varName] || match;
    });
  } else if (Array.isArray(obj)) {
    return obj.map(item => resolveEnvVars(item));
  } else if (obj && typeof obj === 'object') {
    const result = {};
    for (const [key, value] of Object.entries(obj)) {
      result[key] = resolveEnvVars(value);
    }
    return result;
  }
  return obj;
}

/**
 * Get API token from multiple sources (priority order)
 * 1. Gateway config (single token or multi-org)
 * 2. Profile-based config
 * 3. Legacy file-based config
 * 4. Environment variable
 */
export function getApiToken(profileName = null) {
  // 1. Try Gateway config first
  const gatewayConfig = readGatewayConfig();
  
  if (gatewayConfig) {
    // Multi-org mode
    if (gatewayConfig.organizations && gatewayConfig.organizations.length > 0) {
      let org;
      
      if (profileName) {
        // Find by profile name
        org = gatewayConfig.organizations.find(o => o.name === profileName);
      } else {
        // Use default org
        org = gatewayConfig.organizations.find(o => o.default);
        if (!org) {
          org = gatewayConfig.organizations[0]; // Fallback to first
        }
      }
      
      if (org && org.apiToken) {
        return {
          token: org.apiToken,
          sharingId: org.sharingId,
          orgName: org.label || org.name,
          source: 'gateway-multi-org'
        };
      }
    }
    
    // Single token mode
    if (gatewayConfig.apiToken) {
      return {
        token: gatewayConfig.apiToken,
        source: 'gateway-single'
      };
    }
  }
  
  // 2. Try profile-based config
  try {
    const profiles = loadProfiles();
    
    if (Object.keys(profiles.profiles).length > 0) {
      const profile = profileName 
        ? profiles.profiles[profileName]
        : profiles.profiles[profiles.default_profile];
      
      if (profile) {
        const tokenPath = path.join(CONFIG_DIR, profile.token_file);
        if (fs.existsSync(tokenPath)) {
          const token = fs.readFileSync(tokenPath, 'utf8').trim();
          return {
            token,
            sharingId: profile.org_id,
            orgName: profile.org_name,
            source: 'profile'
          };
        }
      }
    }
  } catch (error) {
    // Profile config not available, continue to legacy
  }
  
  // 3. Try legacy file-based config
  if (fs.existsSync(LEGACY_TOKEN_FILE)) {
    try {
      const token = fs.readFileSync(LEGACY_TOKEN_FILE, 'utf8').trim();
      if (token) {
        return {
          token,
          source: 'legacy-file'
        };
      }
    } catch (error) {
      // Ignore
    }
  }
  
  // 4. Try environment variable
  if (process.env.GANDI_API_TOKEN) {
    return {
      token: process.env.GANDI_API_TOKEN,
      source: 'env-var'
    };
  }
  
  throw new Error('No Gandi API token found. Configure via Gateway Console, profiles, or ~/.config/gandi/api_token');
}

/**
 * Get API URL from config or default
 */
export function getApiUrl() {
  // 1. Gateway config
  const gatewayConfig = readGatewayConfig();
  if (gatewayConfig && gatewayConfig.apiUrl) {
    return gatewayConfig.apiUrl;
  }
  
  // 2. Legacy file
  if (fs.existsSync(LEGACY_URL_FILE)) {
    try {
      const url = fs.readFileSync(LEGACY_URL_FILE, 'utf8').trim();
      if (url) return url;
    } catch (error) {
      // Ignore
    }
  }
  
  // 3. Default
  return 'https://api.gandi.net';
}

/**
 * Get domain checker configuration
 */
export function getDomainCheckerConfig() {
  // 1. Gateway config
  const gatewayConfig = readGatewayConfig();
  if (gatewayConfig && gatewayConfig.domainChecker) {
    return gatewayConfig.domainChecker;
  }
  
  // 2. Legacy file-based config
  const defaultConfigPath = path.join(__dirname, '../config/domain-checker-defaults.json');
  
  if (fs.existsSync(defaultConfigPath)) {
    try {
      return JSON.parse(fs.readFileSync(defaultConfigPath, 'utf8'));
    } catch (error) {
      console.warn('Warning: Could not read domain checker config:', error.message);
    }
  }
  
  // 3. Hardcoded defaults
  return {
    tlds: {
      mode: 'extend',
      defaults: ['com', 'net', 'org', 'info', 'io', 'dev', 'app', 'ai', 'tech'],
      custom: []
    },
    variations: {
      enabled: true,
      patterns: ['hyphenated', 'abbreviated', 'prefix', 'suffix', 'numbers'],
      prefixes: ['get', 'my', 'the', 'try'],
      suffixes: ['app', 'hub', 'io', 'ly', 'ai', 'hq'],
      maxNumbers: 3
    },
    rateLimit: {
      maxConcurrent: 3,
      delayMs: 200,
      maxRequestsPerMinute: 100
    },
    limits: {
      maxTlds: 5,
      maxVariations: 10
    }
  };
}

/**
 * List available organizations from config
 */
export function listOrganizations() {
  const gatewayConfig = readGatewayConfig();
  
  if (gatewayConfig && gatewayConfig.organizations) {
    return gatewayConfig.organizations.map(org => ({
      name: org.name,
      label: org.label || org.name,
      sharingId: org.sharingId,
      default: org.default || false
    }));
  }
  
  // Fallback to profile-based
  try {
    const profiles = loadProfiles();
    return Object.entries(profiles.profiles).map(([name, profile]) => ({
      name,
      label: profile.org_name,
      sharingId: profile.org_id,
      default: name === profiles.default_profile
    }));
  } catch (error) {
    return [];
  }
}

/**
 * Get configuration summary for diagnostics
 */
export function getConfigSummary() {
  const summary = {
    gatewayConfig: null,
    profileConfig: null,
    legacyFiles: {
      token: fs.existsSync(LEGACY_TOKEN_FILE),
      url: fs.existsSync(LEGACY_URL_FILE)
    },
    envVars: {
      GANDI_API_TOKEN: !!process.env.GANDI_API_TOKEN
    }
  };
  
  try {
    const gatewayConfig = readGatewayConfig();
    if (gatewayConfig) {
      summary.gatewayConfig = {
        hasApiToken: !!gatewayConfig.apiToken,
        hasOrganizations: !!(gatewayConfig.organizations && gatewayConfig.organizations.length > 0),
        organizationCount: gatewayConfig.organizations?.length || 0,
        hasDomainChecker: !!gatewayConfig.domainChecker
      };
    }
  } catch (error) {
    summary.gatewayConfig = { error: error.message };
  }
  
  try {
    const profiles = loadProfiles();
    summary.profileConfig = {
      profileCount: Object.keys(profiles.profiles).length,
      defaultProfile: profiles.default_profile,
      profiles: Object.keys(profiles.profiles)
    };
  } catch (error) {
    summary.profileConfig = { error: error.message };
  }
  
  return summary;
}
```

### scripts/config-status.js

```javascript
#!/usr/bin/env node

/**
 * Show Gandi skill configuration status
 * Displays configuration from all sources (Gateway, profiles, legacy files)
 */

import {
  getApiToken,
  getApiUrl,
  getDomainCheckerConfig,
  listOrganizations,
  getConfigSummary
} from './config-helper.js';

console.log('🔍 Gandi Skill Configuration Status');
console.log('');
console.log('═'.repeat(70));
console.log('');

// Overall summary
const summary = getConfigSummary();

console.log('📋 Configuration Sources:');
console.log('');

// Gateway Config
if (summary.gatewayConfig) {
  if (summary.gatewayConfig.error) {
    console.log('❌ Gateway Config: Error - ' + summary.gatewayConfig.error);
  } else {
    console.log('✅ Gateway Config: Available');
    console.log(`   Single Token: ${summary.gatewayConfig.hasApiToken ? 'Yes' : 'No'}`);
    console.log(`   Organizations: ${summary.gatewayConfig.organizationCount}`);
    console.log(`   Domain Checker: ${summary.gatewayConfig.hasDomainChecker ? 'Configured' : 'Using defaults'}`);
  }
} else {
  console.log('ℹ️  Gateway Config: Not found');
}
console.log('');

// Profile Config
if (summary.profileConfig) {
  if (summary.profileConfig.error) {
    console.log('❌ Profile Config: Error - ' + summary.profileConfig.error);
  } else if (summary.profileConfig.profileCount > 0) {
    console.log('✅ Profile Config: Available');
    console.log(`   Profiles: ${summary.profileConfig.profileCount} (${summary.profileConfig.profiles.join(', ')})`);
    console.log(`   Default: ${summary.profileConfig.defaultProfile || 'None'}`);
  } else {
    console.log('ℹ️  Profile Config: No profiles configured');
  }
} else {
  console.log('ℹ️  Profile Config: Not available');
}
console.log('');

// Legacy Files
if (summary.legacyFiles.token || summary.legacyFiles.url) {
  console.log('📄 Legacy Files:');
  console.log(`   Token: ${summary.legacyFiles.token ? '~/.config/gandi/api_token' : 'Not found'}`);
  console.log(`   URL: ${summary.legacyFiles.url ? '~/.config/gandi/api_url' : 'Not found'}`);
} else {
  console.log('ℹ️  Legacy Files: Not found');
}
console.log('');

// Environment Variables
if (summary.envVars.GANDI_API_TOKEN) {
  console.log('🌍 Environment Variables:');
  console.log('   GANDI_API_TOKEN: Set');
} else {
  console.log('ℹ️  Environment Variables: GANDI_API_TOKEN not set');
}
console.log('');

console.log('═'.repeat(70));
console.log('');

// Active configuration
console.log('⚙️  Active Configuration:');
console.log('');

try {
  const tokenInfo = getApiToken();
  console.log(`✅ API Token: Found (source: ${tokenInfo.source})`);
  if (tokenInfo.orgName) {
    console.log(`   Organization: ${tokenInfo.orgName}`);
  }
  if (tokenInfo.sharingId) {
    console.log(`   Sharing ID: ${tokenInfo.sharingId}`);
  }
} catch (error) {
  console.log(`❌ API Token: ${error.message}`);
}
console.log('');

const apiUrl = getApiUrl();
console.log(`📡 API URL: ${apiUrl}`);
console.log('');

// Organizations
const orgs = listOrganizations();
if (orgs.length > 0) {
  console.log(`🏢 Organizations (${orgs.length}):`);
  orgs.forEach(org => {
    const defaultMarker = org.default ? ' ✅ DEFAULT' : '';
    console.log(`   • ${org.label || org.name}${defaultMarker}`);
    console.log(`     Name: ${org.name}`);
    console.log(`     ID: ${org.sharingId}`);
  });
  console.log('');
}

// Domain Checker Config
const checkerConfig = getDomainCheckerConfig();
console.log('🔍 Domain Checker Configuration:');
console.log(`   TLD Mode: ${checkerConfig.tlds.mode}`);
console.log(`   Default TLDs: ${checkerConfig.tlds.defaults.length}`);
console.log(`   Custom TLDs: ${checkerConfig.tlds.custom.length}`);
console.log(`   Max TLDs to Check: ${checkerConfig.limits.maxTlds}`);
console.log(`   Max Variations: ${checkerConfig.limits.maxVariations}`);
console.log(`   Rate Limit: ${checkerConfig.rateLimit.maxRequestsPerMinute} req/min`);
console.log('');

console.log('═'.repeat(70));
console.log('');

// Recommendations
console.log('💡 Configuration Recommendations:');
console.log('');

if (!summary.gatewayConfig) {
  console.log('📝 For centralized management, configure via Gateway Console:');
  console.log('   1. Open Gateway Console UI');
  console.log('   2. Navigate to Skills → gandi → Config');
  console.log('   3. Add your API token and preferences');
  console.log('');
}

if (summary.profileConfig && summary.profileConfig.profileCount > 0 && summary.gatewayConfig) {
  console.log('ℹ️  You have both Gateway config and profile config.');
  console.log('   Gateway config takes precedence.');
  console.log('   Consider migrating profiles to Gateway config for consistency.');
  console.log('');
}

if (summary.legacyFiles.token && (summary.gatewayConfig || summary.profileConfig?.profileCount > 0)) {
  console.log('📦 Legacy token file detected alongside newer config.');
  console.log('   Consider removing ~/.config/gandi/api_token after migration.');
  console.log('   Run: node manage-profiles.js migrate');
  console.log('');
}

if (!summary.gatewayConfig && !summary.profileConfig?.profileCount && !summary.legacyFiles.token && !summary.envVars.GANDI_API_TOKEN) {
  console.log('❌ No configuration found!');
  console.log('');
  console.log('To get started:');
  console.log('');
  console.log('Option 1 - Gateway Console (Recommended):');
  console.log('   Configure via Gateway Console UI');
  console.log('');
  console.log('Option 2 - Profile-based:');
  console.log('   node manage-profiles.js add primary YOUR_TOKEN');
  console.log('');
  console.log('Option 3 - Legacy file:');
  console.log('   mkdir -p ~/.config/gandi');
  console.log('   echo "YOUR_TOKEN" > ~/.config/gandi/api_token');
  console.log('   chmod 600 ~/.config/gandi/api_token');
  console.log('');
  console.log('Get your token at: https://admin.gandi.net/organizations/account/pat');
}

console.log('✅ Configuration check complete!');
```

### scripts/configure-autorenew.js

```javascript
#!/usr/bin/env node

/**
 * Configure auto-renewal settings for a domain
 * 
 * Usage:
 *   node configure-autorenew.js <domain> <action> [options]
 * 
 * Actions:
 *   status         - Show current auto-renewal status
 *   enable         - Enable auto-renewal
 *   disable        - Disable auto-renewal
 * 
 * Options:
 *   --years <n>    - Auto-renewal duration (1-10 years, default: 1)
 * 
 * Examples:
 *   node configure-autorenew.js example.com status
 *   node configure-autorenew.js example.com enable
 *   node configure-autorenew.js example.com enable --years 2
 *   node configure-autorenew.js example.com disable
 */

import {
  getDomain,
  getAutoRenewal,
  setAutoRenewal
} from './gandi-api.js';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 2) {
  console.error('Usage: node configure-autorenew.js <domain> <action> [options]');
  console.error('');
  console.error('Actions:');
  console.error('  status         - Show current auto-renewal status');
  console.error('  enable         - Enable auto-renewal');
  console.error('  disable        - Disable auto-renewal');
  console.error('');
  console.error('Options:');
  console.error('  --years <n>    - Auto-renewal duration (1-10 years, default: 1)');
  console.error('');
  console.error('Examples:');
  console.error('  node configure-autorenew.js example.com status');
  console.error('  node configure-autorenew.js example.com enable');
  console.error('  node configure-autorenew.js example.com enable --years 2');
  console.error('  node configure-autorenew.js example.com disable');
  process.exit(1);
}

const domain = args[0];
const action = args[1];
let years = 1;

// Parse options
for (let i = 2; i < args.length; i++) {
  if (args[i] === '--years' && args[i + 1]) {
    years = parseInt(args[i + 1], 10);
    i++;
  }
}

// Validate years
if (isNaN(years) || years < 1 || years > 10) {
  console.error('❌ Error: Years must be between 1 and 10');
  process.exit(1);
}

// Format date nicely
function formatDate(dateString) {
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric' 
  });
}

// Show status
async function showStatus() {
  console.log(`🔍 Checking auto-renewal status for ${domain}...`);
  console.log('');
  
  try {
    const domainInfo = await getDomain(domain);
    
    console.log(`📋 Domain: ${domain}`);
    console.log(`   Expires: ${formatDate(domainInfo.dates.registry_ends_at)}`);
    console.log('');
    
    if (domainInfo.autorenew && domainInfo.autorenew.enabled !== false) {
      console.log('✅ Auto-renewal: ENABLED');
      console.log(`   Duration: ${domainInfo.autorenew.duration || 1} year(s)`);
      if (domainInfo.autorenew.org_id) {
        console.log(`   Organization: ${domainInfo.autorenew.org_id}`);
      }
      console.log('');
      console.log('💡 The domain will automatically renew before expiration.');
      console.log('');
      console.log('To disable auto-renewal:');
      console.log(`   node configure-autorenew.js ${domain} disable`);
    } else {
      console.log('❌ Auto-renewal: DISABLED');
      console.log('');
      console.log('⚠️  Warning: Domain will NOT automatically renew!');
      console.log('   You must manually renew before expiration to prevent losing the domain.');
      console.log('');
      console.log('To enable auto-renewal:');
      console.log(`   node configure-autorenew.js ${domain} enable`);
    }
    
  } catch (error) {
    if (error.statusCode === 404) {
      console.error(`❌ Domain ${domain} not found in your account`);
    } else {
      throw error;
    }
    process.exit(1);
  }
}

// Enable auto-renewal
async function enableAutoRenew() {
  console.log(`⚙️  Enabling auto-renewal for ${domain}...`);
  console.log(`   Duration: ${years} year(s)`);
  console.log('');
  
  try {
    const result = await setAutoRenewal(domain, true, years);
    
    console.log('✅ Auto-renewal enabled successfully!');
    console.log('');
    console.log('📋 Settings:');
    console.log(`   Enabled: ${result.enabled !== false ? 'Yes' : 'No'}`);
    console.log(`   Duration: ${result.duration || years} year(s)`);
    if (result.org_id) {
      console.log(`   Organization: ${result.org_id}`);
    }
    console.log('');
    console.log('💡 Your domain will now automatically renew before expiration.');
    console.log('   You will be charged automatically when renewal occurs.');
    
  } catch (error) {
    if (error.statusCode === 404) {
      console.error(`❌ Domain ${domain} not found in your account`);
    } else if (error.statusCode === 403) {
      console.error('❌ Permission denied. Ensure your API token has Domain: write scope.');
    } else {
      throw error;
    }
    process.exit(1);
  }
}

// Disable auto-renewal
async function disableAutoRenew() {
  console.log(`⚙️  Disabling auto-renewal for ${domain}...`);
  console.log('');
  
  try {
    const result = await setAutoRenewal(domain, false, 1);
    
    console.log('✅ Auto-renewal disabled successfully!');
    console.log('');
    console.log('⚠️  Warning: Domain will NOT automatically renew!');
    console.log('   You must manually renew before expiration to prevent losing the domain.');
    console.log('');
    console.log('💡 To manually renew the domain:');
    console.log(`   node renew-domain.js ${domain}`);
    
  } catch (error) {
    if (error.statusCode === 404) {
      console.error(`❌ Domain ${domain} not found in your account`);
    } else if (error.statusCode === 403) {
      console.error('❌ Permission denied. Ensure your API token has Domain: write scope.');
    } else {
      throw error;
    }
    process.exit(1);
  }
}

// Main function
async function main() {
  try {
    switch (action.toLowerCase()) {
      case 'status':
        await showStatus();
        break;
        
      case 'enable':
        await enableAutoRenew();
        break;
        
      case 'disable':
        await disableAutoRenew();
        break;
        
      default:
        console.error(`❌ Unknown action: ${action}`);
        console.error('Valid actions: status, enable, disable');
        process.exit(1);
    }
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/create-snapshot.js

```javascript
#!/usr/bin/env node

/**
 * Create a DNS zone snapshot
 * Usage: node create-snapshot.js <domain> [name]
 */

import { createSnapshot } from './gandi-api.js';

const args = process.argv.slice(2);
const [domain, ...nameParts] = args;
const name = nameParts.join(' ') || `Manual snapshot ${new Date().toISOString()}`;

if (!domain) {
  console.error('❌ Usage: node create-snapshot.js <domain> [name]');
  console.error('');
  console.error('Examples:');
  console.error('  node create-snapshot.js example.com');
  console.error('  node create-snapshot.js example.com "Before migration"');
  console.error('  node create-snapshot.js example.com Before big changes');
  process.exit(1);
}

async function main() {
  try {
    console.log(`📸 Creating snapshot for ${domain}...`);
    console.log(`   Name: "${name}"`);
    console.log('');
    
    const snapshot = await createSnapshot(domain, name);
    
    console.log('✅ Snapshot created successfully!');
    console.log('');
    console.log('📋 Snapshot details:');
    console.log(`   ID: ${snapshot.uuid || snapshot.id}`);
    console.log(`   Name: ${snapshot.name}`);
    console.log(`   Created: ${new Date(snapshot.created_at).toLocaleString()}`);
    if (snapshot.zone_data) {
      console.log(`   Records: ${snapshot.zone_data.length}`);
    }
    console.log('');
    console.log('💡 To restore this snapshot later:');
    console.log(`   node restore-snapshot.js ${domain} ${snapshot.uuid || snapshot.id}`);
    console.log('');
    console.log('💡 To list all snapshots:');
    console.log(`   node list-snapshots.js ${domain}`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has LiveDNS write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} not found or not using Gandi LiveDNS.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/delete-contact.js

```javascript
#!/usr/bin/env node

/**
 * Delete saved contact information
 * 
 * Usage:
 *   node delete-contact.js [--force]
 */

import fs from 'fs';
import path from 'path';
import os from 'os';
import readline from 'readline';

const CONFIG_DIR = path.join(os.homedir(), '.config', 'gandi');
const CONTACT_FILE = path.join(CONFIG_DIR, 'contact.json');

// Check for --force flag
const forceDelete = process.argv.includes('--force');

function confirm(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question(message, (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'yes');
    });
  });
}

async function main() {
  console.log('🗑️  Delete Saved Contact\n');
  
  if (!fs.existsSync(CONTACT_FILE)) {
    console.log('✅ No contact file found.');
    console.log('');
    console.log(`   Location: ${CONTACT_FILE}`);
    console.log('   Status: Already deleted or never created');
    console.log('');
    return;
  }
  
  // Show what will be deleted
  let contact;
  try {
    contact = JSON.parse(fs.readFileSync(CONTACT_FILE, 'utf8'));
  } catch (err) {
    console.error('⚠️  Warning: Could not read contact file');
  }
  
  if (contact) {
    console.log('📋 Contact to be deleted:');
    console.log(`   Name: ${contact.given} ${contact.family}`);
    console.log(`   Email: ${contact.email}`);
    console.log(`   Location: ${CONTACT_FILE}`);
    console.log('');
  }
  
  // Confirm deletion unless --force
  if (!forceDelete) {
    const shouldDelete = await confirm('Delete this contact? (yes/no): ');
    if (!shouldDelete) {
      console.log('❌ Deletion cancelled.');
      return;
    }
  }
  
  // Delete the file
  try {
    fs.unlinkSync(CONTACT_FILE);
    console.log('');
    console.log('✅ Contact deleted successfully!');
    console.log('');
    console.log('💡 To set up contact again:');
    console.log('   node setup-contact.js');
    console.log('');
  } catch (err) {
    console.error('');
    console.error('❌ Error deleting contact:', err.message);
    process.exit(1);
  }
}

main().catch(err => {
  console.error('❌ Error:', err.message);
  process.exit(1);
});
```

### scripts/delete-dns-record.js

```javascript
#!/usr/bin/env node

/**
 * Delete a DNS record
 * Usage: node delete-dns-record.js <domain> <name> <type> [--force]
 * Examples:
 *   node delete-dns-record.js example.com old A
 *   node delete-dns-record.js example.com test CNAME --force
 */

import { deleteDnsRecord, getDnsRecord, sanitizeDomain, sanitizeRecordName } from './gandi-api.js';
import readline from 'readline';

const args = process.argv.slice(2);
const force = args.includes('--force');
const [rawDomain, rawName, type] = args.filter(arg => !arg.startsWith('--'));

// Check required arguments
if (!rawDomain || !rawName || !type) {
  console.error('❌ Usage: node delete-dns-record.js <domain> <name> <type> [--force]');
  console.error('');
  console.error('Examples:');
  console.error('  node delete-dns-record.js example.com old A');
  console.error('  node delete-dns-record.js example.com test CNAME --force');
  console.error('');
  console.error('Options:');
  console.error('  --force    Skip confirmation prompt');
  process.exit(1);
}

// Sanitize inputs for security
let domain, name;
try {
  domain = sanitizeDomain(rawDomain);
  name = sanitizeRecordName(rawName);
} catch (error) {
  console.error(`❌ Invalid input: ${error.message}`);
  process.exit(1);
}

async function confirmDelete() {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question('⚠️  Are you sure you want to delete this record? (yes/no): ', (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'yes' || answer.toLowerCase() === 'y');
    });
  });
}

async function main() {
  try {
    console.log(`🔍 Checking ${type} record for ${name}.${domain}...`);
    console.log('');
    
    // Check if record exists
    let existingRecord;
    try {
      existingRecord = await getDnsRecord(domain, name, type);
    } catch (error) {
      if (error.statusCode === 404) {
        console.error(`❌ Record not found: ${name} ${type}`);
        console.error('   The record may have already been deleted.');
        process.exit(1);
      }
      throw error;
    }
    
    // Show existing record
    console.log('📋 Record to be deleted:');
    console.log(`   Domain: ${domain}`);
    console.log(`   Name: ${name}`);
    console.log(`   Type: ${type}`);
    console.log(`   Value(s): ${existingRecord.rrset_values.join(', ')}`);
    console.log(`   TTL: ${existingRecord.rrset_ttl}s`);
    console.log('');
    
    // Confirm deletion (unless --force)
    if (!force) {
      const confirmed = await confirmDelete();
      if (!confirmed) {
        console.log('❌ Deletion cancelled.');
        process.exit(0);
      }
      console.log('');
    }
    
    // Delete the record
    console.log('🗑️  Deleting record...');
    await deleteDnsRecord(domain, name, type);
    
    console.log('✅ DNS record deleted successfully!');
    console.log('');
    console.log('⏱️  DNS propagation may take a few minutes.');
    console.log('   The old record may still resolve until TTL expires.');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has LiveDNS write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} not found or not using Gandi LiveDNS.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/delete-email-forward.js

```javascript
#!/usr/bin/env node

/**
 * Delete an email forward
 * Usage: node delete-email-forward.js <domain> <mailbox> [--force]
 * Examples:
 *   node delete-email-forward.js example.com old
 *   node delete-email-forward.js example.com @ --force  # Delete catch-all
 */

import { deleteEmailForward, getEmailForward } from './gandi-api.js';
import readline from 'readline';

const args = process.argv.slice(2);
const force = args.includes('--force');
const [domain, mailbox] = args.filter(arg => !arg.startsWith('--'));

if (!domain || !mailbox) {
  console.error('❌ Usage: node delete-email-forward.js <domain> <mailbox> [--force]');
  console.error('');
  console.error('Examples:');
  console.error('  node delete-email-forward.js example.com old');
  console.error('  node delete-email-forward.js example.com @ --force  # Delete catch-all');
  console.error('');
  console.error('Options:');
  console.error('  --force    Skip confirmation prompt');
  process.exit(1);
}

async function confirmDelete(forward) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    const sourceDisplay = mailbox === '@' ? '@ (catch-all)' : mailbox;
    console.log('');
    console.log('⚠️  Are you sure you want to delete this email forward?');
    console.log(`   From: ${sourceDisplay}@${domain}`);
    console.log(`   To: ${forward.destinations.join(', ')}`);
    console.log('');
    
    rl.question('Type "delete" to confirm: ', (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'delete');
    });
  });
}

async function main() {
  try {
    const sourceDisplay = mailbox === '@' ? '@ (catch-all)' : mailbox;
    console.log(`🔍 Checking email forward for ${sourceDisplay}@${domain}...`);
    console.log('');
    
    // Get current forward
    let forward;
    try {
      forward = await getEmailForward(domain, mailbox);
    } catch (error) {
      if (error.statusCode === 404) {
        console.error(`❌ Email forward not found: ${sourceDisplay}@${domain}`);
        console.error('   The forward may have already been deleted.');
        console.error('');
        console.error('💡 To list all forwards:');
        console.error(`   node list-email-forwards.js ${domain}`);
        process.exit(1);
      }
      throw error;
    }
    
    // Show current forward
    console.log('📋 Email forward to be deleted:');
    console.log(`   From: ${sourceDisplay}@${domain}`);
    console.log(`   To:`);
    forward.destinations.forEach(dest => {
      console.log(`   → ${dest}`);
    });
    
    // Confirm deletion (unless --force)
    if (!force) {
      const confirmed = await confirmDelete(forward);
      if (!confirmed) {
        console.log('');
        console.log('❌ Deletion cancelled.');
        process.exit(0);
      }
    }
    
    // Delete the forward
    console.log('');
    console.log('🗑️  Deleting email forward...');
    await deleteEmailForward(domain, mailbox);
    
    console.log('✅ Email forward deleted successfully!');
    console.log('');
    console.log('⏱️  Changes should be active immediately.');
    console.log(`   Emails to ${sourceDisplay}@${domain} will no longer be forwarded.`);
    console.log('');
    console.log('💡 To list remaining forwards:');
    console.log(`   node list-email-forwards.js ${domain}`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has Email write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} or forward not found.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/dnssec-disable.js

```javascript
#!/usr/bin/env node

/**
 * Disable DNSSEC for a domain
 * 
 * ⚠️  WARNING: Disabling DNSSEC removes cryptographic authentication!
 * 
 * Usage:
 *   node dnssec-disable.js <domain> [--confirm]
 * 
 * Examples:
 *   node dnssec-disable.js example.com
 *   node dnssec-disable.js example.com --confirm
 */

import {
  getDomain,
  getDnssecKeys,
  disableDnssec
} from './gandi-api.js';
import readline from 'readline';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node dnssec-disable.js <domain> [--confirm]');
  console.error('');
  console.error('⚠️  WARNING: Disabling DNSSEC removes cryptographic authentication!');
  console.error('');
  console.error('Examples:');
  console.error('  node dnssec-disable.js example.com');
  console.error('  node dnssec-disable.js example.com --confirm');
  process.exit(1);
}

const domain = args[0];
const autoConfirm = args.includes('--confirm');

// Prompt for confirmation
function confirm(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question(message, (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'yes');
    });
  });
}

// Main function
async function main() {
  try {
    console.log(`🔍 Checking DNSSEC status for ${domain}...`);
    console.log('');
    
    // Get domain info
    let domainInfo;
    try {
      domainInfo = await getDomain(domain);
    } catch (err) {
      if (err.statusCode === 404) {
        console.error(`❌ Domain ${domain} not found in your account`);
        process.exit(1);
      }
      throw err;
    }
    
    // Check if DNSSEC is enabled
    let existingKeys;
    try {
      existingKeys = await getDnssecKeys(domain);
    } catch (err) {
      if (err.statusCode === 404) {
        console.log('ℹ️  DNSSEC is already disabled for this domain.');
        console.log('   No action needed.');
        return;
      }
      throw err;
    }
    
    if (!existingKeys || existingKeys.length === 0) {
      console.log('ℹ️  DNSSEC is already disabled for this domain.');
      console.log('   No keys found.');
      return;
    }
    
    console.log('✅ DNSSEC: Currently ENABLED');
    console.log(`   ${existingKeys.length} key(s) found`);
    console.log('');
    
    // Show what will be deleted
    console.log('📋 Keys to be deleted:');
    existingKeys.forEach((key, index) => {
      const keyType = key.flags === 256 ? 'ZSK' : key.flags === 257 ? 'KSK' : 'Unknown';
      console.log(`   ${index + 1}. Key #${key.id || key.uuid} (${keyType})`);
    });
    console.log('');
    
    // Warning and confirmation
    if (!autoConfirm) {
      console.log('═══════════════════════════════════════════════════════');
      console.log('         ⚠️  DNSSEC DISABLEMENT WARNING ⚠️');
      console.log('═══════════════════════════════════════════════════════');
      console.log('');
      console.log('Disabling DNSSEC will:');
      console.log('  • Remove cryptographic authentication from DNS');
      console.log('  • Delete all DNSSEC keys');
      console.log('  • Require DS record removal at registrar');
      console.log('');
      console.log('⚠️  IMPORTANT: After disabling, you MUST:');
      console.log('  1. Remove DS records from your domain registrar');
      console.log('  2. Wait 24-48 hours for DS record removal to propagate');
      console.log('  3. Verify DNSSEC is fully disabled');
      console.log('');
      console.log('⚠️  WARNING: If DS records remain at the registrar after');
      console.log('   disabling DNSSEC, DNS validation will FAIL and your');
      console.log('   domain will be unreachable for DNSSEC-enabled resolvers!');
      console.log('');
      console.log('═══════════════════════════════════════════════════════');
      console.log('');
      
      const confirmed = await confirm('Type "yes" to disable DNSSEC (or anything else to cancel): ');
      
      if (!confirmed) {
        console.log('❌ DNSSEC disablement cancelled.');
        process.exit(0);
      }
      console.log('');
    }
    
    console.log('⏳ Disabling DNSSEC...');
    console.log('');
    
    // Disable DNSSEC (delete all keys)
    const result = await disableDnssec(domain);
    
    if (!result.success) {
      console.error('⚠️  Some keys could not be deleted:');
      result.results.filter(r => !r.success).forEach(r => {
        console.error(`   - Key ${r.key}: ${r.error}`);
      });
      console.log('');
      console.log('💡 Check current status:');
      console.log(`   node dnssec-status.js ${domain}`);
      process.exit(1);
    }
    
    console.log('✅ DNSSEC disabled successfully!');
    console.log(`   Deleted ${existingKeys.length} key(s)`);
    console.log('');
    console.log('═══════════════════════════════════════════════════════');
    console.log('       📝 CRITICAL: REMOVE DS RECORDS NOW!');
    console.log('═══════════════════════════════════════════════════════');
    console.log('');
    console.log('You MUST now remove DS records from your domain registrar:');
    console.log('');
    console.log('1. Log in to your domain registrar');
    console.log('2. Find DNSSEC settings');
    console.log('3. DELETE all DS records');
    console.log('4. Wait 24-48 hours for propagation');
    console.log('');
    console.log('⚠️  FAILURE TO REMOVE DS RECORDS WILL BREAK DNS!');
    console.log('   If DS records remain at the registrar, DNSSEC validation');
    console.log('   will fail and your domain will be unreachable.');
    console.log('');
    console.log('═══════════════════════════════════════════════════════');
    console.log('');
    console.log('📊 Next steps:');
    console.log('');
    console.log('1. Remove DS records from your registrar (CRITICAL!)');
    console.log('2. Wait 24-48 hours for DS record removal to propagate');
    console.log('3. Verify DNSSEC is disabled:');
    console.log(`   dig ${domain} +dnssec`);
    console.log('   (Should not show RRSIG records)');
    console.log('');
    console.log('4. Use online validators to confirm:');
    console.log('   https://dnssec-debugger.verisignlabs.com/');
    console.log(`   https://dnsviz.net/d/${domain}/dnssec/`);
    console.log('');
    console.log('🎉 DNSSEC disablement complete (pending DS record removal)!');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Ensure your API token has LiveDNS: write scope.');
    } else if (error.statusCode === 404) {
      console.error('');
      console.error('Domain or DNSSEC keys not found.');
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/dnssec-enable.js

```javascript
#!/usr/bin/env node

/**
 * Enable DNSSEC for a domain
 * 
 * ⚠️  WARNING: DNSSEC is complex and can break DNS if misconfigured!
 * 
 * Usage:
 *   node dnssec-enable.js <domain> [options]
 * 
 * Options:
 *   --dry-run    Check status without enabling
 * 
 * Examples:
 *   node dnssec-enable.js example.com --dry-run
 *   node dnssec-enable.js example.com
 */

import {
  getDomain,
  getDnssecKeys,
  enableDnssec
} from './gandi-api.js';
import readline from 'readline';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node dnssec-enable.js <domain> [options]');
  console.error('');
  console.error('Options:');
  console.error('  --dry-run    Check status without enabling');
  console.error('');
  console.error('⚠️  WARNING: DNSSEC is complex and can break DNS if misconfigured!');
  console.error('');
  console.error('Examples:');
  console.error('  node dnssec-enable.js example.com --dry-run');
  console.error('  node dnssec-enable.js example.com');
  process.exit(1);
}

const domain = args[0];
const dryRun = args.includes('--dry-run');

// Prompt for confirmation
function confirm(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question(message, (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'yes');
    });
  });
}

// Main function
async function main() {
  try {
    console.log(`🔍 Checking DNSSEC status for ${domain}...`);
    console.log('');
    
    // Get domain info
    let domainInfo;
    try {
      domainInfo = await getDomain(domain);
    } catch (err) {
      if (err.statusCode === 404) {
        console.error(`❌ Domain ${domain} not found in your account`);
        process.exit(1);
      }
      throw err;
    }
    
    // Check if domain uses LiveDNS
    const usesLiveDns = domainInfo.nameservers?.some(ns => ns.includes('gandi.net'));
    
    if (!usesLiveDns) {
      console.error('❌ Error: Domain does not use Gandi LiveDNS');
      console.error('');
      console.error('DNSSEC management requires Gandi LiveDNS nameservers.');
      console.error('');
      console.error('Current nameservers:');
      domainInfo.nameservers?.forEach(ns => console.error(`   - ${ns}`));
      console.error('');
      console.error('💡 To use Gandi LiveDNS:');
      console.error('   1. Update nameservers to Gandi\'s servers');
      console.error('   2. Wait for DNS propagation');
      console.error('   3. Then enable DNSSEC');
      process.exit(1);
    }
    
    // Check if DNSSEC is already enabled
    let existingKeys;
    try {
      existingKeys = await getDnssecKeys(domain);
    } catch (err) {
      if (err.statusCode !== 404) {
        throw err;
      }
      existingKeys = [];
    }
    
    if (existingKeys && existingKeys.length > 0) {
      console.log('⚠️  DNSSEC is already enabled for this domain!');
      console.log('');
      console.log(`   ${existingKeys.length} key(s) found`);
      console.log('');
      console.log('💡 To view DNSSEC status:');
      console.log(`   node dnssec-status.js ${domain}`);
      console.log('');
      console.log('💡 To disable and re-enable DNSSEC:');
      console.log(`   node dnssec-disable.js ${domain} --confirm`);
      console.log(`   node dnssec-enable.js ${domain}`);
      return;
    }
    
    console.log('❌ DNSSEC: Currently DISABLED');
    console.log('');
    
    // If dry-run, stop here
    if (dryRun) {
      console.log('🏁 Dry run complete. No changes made.');
      console.log('');
      console.log('💡 To enable DNSSEC, run without --dry-run:');
      console.log(`   node dnssec-enable.js ${domain}`);
      return;
    }
    
    // Show warnings and information
    console.log('═══════════════════════════════════════════════════════');
    console.log('           ⚠️  DNSSEC ENABLEMENT WARNING ⚠️');
    console.log('═══════════════════════════════════════════════════════');
    console.log('');
    console.log('DNSSEC (Domain Name System Security Extensions) adds');
    console.log('cryptographic authentication to DNS responses.');
    console.log('');
    console.log('⚠️  IMPORTANT CONSIDERATIONS:');
    console.log('');
    console.log('1. COMPLEXITY:');
    console.log('   DNSSEC is complex and requires careful management.');
    console.log('   Misconfiguration can break DNS resolution entirely.');
    console.log('');
    console.log('2. DS RECORDS REQUIRED:');
    console.log('   After enabling, you MUST submit DS records to your');
    console.log('   domain registrar. Without them, DNSSEC validation fails.');
    console.log('');
    console.log('3. TTL CONSIDERATIONS:');
    console.log('   Lower your DNS TTLs before enabling (to 300-600s).');
    console.log('   This allows faster rollback if something goes wrong.');
    console.log('');
    console.log('4. MONITORING:');
    console.log('   After enabling, monitor DNS resolution carefully.');
    console.log('   Use DNSSEC validators to check configuration.');
    console.log('');
    console.log('5. KEY MANAGEMENT:');
    console.log('   DNSSEC keys need periodic rotation (every 1-3 months).');
    console.log('   Gandi handles automatic key rotation, but you should monitor.');
    console.log('');
    console.log('═══════════════════════════════════════════════════════');
    console.log('');
    console.log('💡 Recommended workflow:');
    console.log('   1. Lower DNS TTLs to 300-600 seconds');
    console.log('   2. Wait for old TTL to expire (old TTL × 2)');
    console.log('   3. Enable DNSSEC (this script)');
    console.log('   4. Get DS records from dnssec-status.js');
    console.log('   5. Submit DS records to your registrar');
    console.log('   6. Wait 24-48 hours for DS propagation');
    console.log('   7. Verify with DNSSEC validators');
    console.log('   8. Raise TTLs back to normal (10800s)');
    console.log('');
    
    // Require explicit "yes" confirmation
    const confirmed = await confirm('Type "yes" to enable DNSSEC (or anything else to cancel): ');
    
    if (!confirmed) {
      console.log('❌ DNSSEC enablement cancelled.');
      process.exit(0);
    }
    
    console.log('');
    console.log('⏳ Enabling DNSSEC...');
    console.log('');
    
    // Enable DNSSEC
    await enableDnssec(domain);
    
    // Wait a moment for keys to be generated
    await new Promise(resolve => setTimeout(resolve, 2000));
    
    // Fetch the generated keys
    let keys;
    try {
      keys = await getDnssecKeys(domain);
    } catch (err) {
      console.log('⚠️  DNSSEC enabled, but could not retrieve keys immediately.');
      console.log('   Keys may take a moment to generate.');
      console.log('');
      console.log('💡 Check status with:');
      console.log(`   node dnssec-status.js ${domain}`);
      return;
    }
    
    console.log('✅ DNSSEC enabled successfully!');
    console.log('');
    console.log(`📋 Generated ${keys.length} key(s)`);
    console.log('');
    
    // Show DS records
    const dsRecords = keys.filter(k => k.ds).map(k => k.ds);
    if (dsRecords.length > 0) {
      console.log('═══════════════════════════════════════════════════════');
      console.log('        📝 CRITICAL: SUBMIT THESE DS RECORDS');
      console.log('═══════════════════════════════════════════════════════');
      console.log('');
      console.log('You MUST submit these DS records to your domain registrar:');
      console.log('');
      dsRecords.forEach((ds, index) => {
        console.log(`${index + 1}. ${ds}`);
      });
      console.log('');
      console.log('═══════════════════════════════════════════════════════');
      console.log('');
      console.log('⚠️  WITHOUT DS RECORDS, DNSSEC VALIDATION WILL FAIL!');
      console.log('   This will break DNS resolution for DNSSEC-enabled resolvers.');
      console.log('');
      console.log('📋 How to submit DS records:');
      console.log('   1. Log in to your domain registrar');
      console.log('   2. Find DNSSEC settings (may be under advanced DNS)');
      console.log('   3. Add the DS record(s) above');
      console.log('   4. Wait 24-48 hours for propagation');
      console.log('');
    } else {
      console.log('⚠️  No DS records returned. Check status:');
      console.log(`   node dnssec-status.js ${domain}`);
      console.log('');
    }
    
    console.log('📊 Next steps:');
    console.log('');
    console.log('1. Submit DS records to your registrar (CRITICAL!)');
    console.log('2. Wait 24-48 hours for DS record propagation');
    console.log('3. Verify DNSSEC with online validators:');
    console.log('   https://dnssec-debugger.verisignlabs.com/');
    console.log(`   https://dnsviz.net/d/${domain}/dnssec/`);
    console.log('');
    console.log('4. Monitor DNS resolution for issues');
    console.log('5. Check status anytime with:');
    console.log(`   node dnssec-status.js ${domain}`);
    console.log('');
    console.log('🎉 DNSSEC enablement complete (pending DS record submission)!');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Ensure your API token has LiveDNS: write scope.');
    } else if (error.statusCode === 409 || error.statusCode === 422) {
      console.error('');
      console.error('DNSSEC enablement failed. Possible reasons:');
      console.error('  - TLD does not support DNSSEC');
      console.error('  - Domain not using Gandi LiveDNS');
      console.error('  - Domain configuration issues');
      if (error.response) {
        console.error('Details:', JSON.stringify(error.response, null, 2));
      }
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/dnssec-status.js

```javascript
#!/usr/bin/env node

/**
 * Check DNSSEC status for a domain
 * 
 * Usage:
 *   node dnssec-status.js <domain>
 * 
 * Examples:
 *   node dnssec-status.js example.com
 */

import {
  getDnssecKeys,
  getDomain
} from './gandi-api.js';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node dnssec-status.js <domain>');
  console.error('');
  console.error('Examples:');
  console.error('  node dnssec-status.js example.com');
  process.exit(1);
}

const domain = args[0];

// Format date nicely
function formatDate(dateString) {
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  });
}

// Main function
async function main() {
  try {
    console.log(`🔍 Checking DNSSEC status for ${domain}...`);
    console.log('');
    
    // Get domain info
    let domainInfo;
    try {
      domainInfo = await getDomain(domain);
    } catch (err) {
      if (err.statusCode === 404) {
        console.error(`❌ Domain ${domain} not found in your account`);
        process.exit(1);
      }
      throw err;
    }
    
    // Check if domain uses LiveDNS
    const usesLiveDns = domainInfo.nameservers?.some(ns => ns.includes('gandi.net'));
    
    if (!usesLiveDns) {
      console.log('⚠️  Warning: Domain does not appear to use Gandi LiveDNS');
      console.log('   DNSSEC management requires Gandi LiveDNS');
      console.log('');
      console.log('Current nameservers:');
      domainInfo.nameservers?.forEach(ns => console.log(`   - ${ns}`));
      console.log('');
    }
    
    // Get DNSSEC keys
    let keys;
    try {
      keys = await getDnssecKeys(domain);
    } catch (err) {
      if (err.statusCode === 404) {
        console.log('❌ DNSSEC: DISABLED');
        console.log('');
        console.log('DNSSEC is not enabled for this domain.');
        console.log('');
        console.log('💡 To enable DNSSEC:');
        console.log(`   node dnssec-enable.js ${domain}`);
        console.log('');
        console.log('⚠️  IMPORTANT: DNSSEC is complex and can break DNS if misconfigured!');
        console.log('   Read the documentation before enabling.');
        return;
      }
      throw err;
    }
    
    // Check if DNSSEC is enabled
    if (!keys || keys.length === 0) {
      console.log('❌ DNSSEC: DISABLED');
      console.log('');
      console.log('No DNSSEC keys found for this domain.');
      console.log('');
      console.log('💡 To enable DNSSEC:');
      console.log(`   node dnssec-enable.js ${domain}`);
      return;
    }
    
    // DNSSEC is enabled
    console.log('✅ DNSSEC: ENABLED');
    console.log('');
    console.log(`📋 DNSSEC Keys (${keys.length} total):`);
    console.log('');
    
    keys.forEach((key, index) => {
      console.log(`${index + 1}. Key #${key.id || key.uuid || 'unknown'}`);
      
      if (key.algorithm) {
        const algoNames = {
          5: 'RSASHA1',
          7: 'RSASHA1-NSEC3-SHA1',
          8: 'RSASHA256',
          10: 'RSASHA512',
          13: 'ECDSAP256SHA256',
          14: 'ECDSAP384SHA384',
          15: 'ED25519',
          16: 'ED448'
        };
        const algoName = algoNames[key.algorithm] || `Unknown (${key.algorithm})`;
        console.log(`   Algorithm: ${key.algorithm} (${algoName})`);
      }
      
      if (key.flags !== undefined) {
        const flagType = key.flags === 256 ? 'ZSK (Zone Signing Key)' : 
                        key.flags === 257 ? 'KSK (Key Signing Key)' : 
                        `Unknown (${key.flags})`;
        console.log(`   Flags: ${key.flags} (${flagType})`);
      }
      
      if (key.public_key) {
        console.log(`   Public Key: ${key.public_key.substring(0, 60)}...`);
      }
      
      if (key.ds) {
        console.log(`   DS Record: ${key.ds}`);
      }
      
      if (key.created_at) {
        console.log(`   Created: ${formatDate(key.created_at)}`);
      }
      
      console.log('');
    });
    
    // Show DS records if available
    const dsRecords = keys.filter(k => k.ds).map(k => k.ds);
    if (dsRecords.length > 0) {
      console.log('📝 DS Records for Registry:');
      console.log('');
      console.log('These DS records should be submitted to your domain registrar:');
      console.log('');
      dsRecords.forEach((ds, index) => {
        console.log(`${index + 1}. ${ds}`);
      });
      console.log('');
      console.log('⚠️  IMPORTANT: DS records must be added at your registrar for DNSSEC to work!');
      console.log('   Without DS records at the registry, DNSSEC validation will fail.');
      console.log('');
    }
    
    console.log('🔍 DNSSEC Validation:');
    console.log('');
    console.log('To verify DNSSEC is working correctly:');
    console.log(`   dig ${domain} +dnssec`);
    console.log(`   dig ${domain} DS`);
    console.log('');
    console.log('Or use online validators:');
    console.log('   https://dnssec-debugger.verisignlabs.com/');
    console.log(`   https://dnsviz.net/d/${domain}/dnssec/`);
    console.log('');
    console.log('💡 To disable DNSSEC:');
    console.log(`   node dnssec-disable.js ${domain} --confirm`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Ensure your API token has LiveDNS: read scope.');
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/gandi-api.js

```javascript
#!/usr/bin/env node

/**
 * Gandi API Client
 * Core functions for interacting with Gandi's v5 API
 */

import https from 'https';
import fs from 'fs';
import path from 'path';

// Configuration
const CONFIG_DIR = path.join(process.env.HOME, '.config', 'gandi');
const TOKEN_FILE = path.join(CONFIG_DIR, 'api_token');
const URL_FILE = path.join(CONFIG_DIR, 'api_url');
const CONTACT_FILE = path.join(CONFIG_DIR, 'contact.json');
const DEFAULT_API_URL = 'https://api.gandi.net';

/**
 * Read API token from environment or config file
 * 
 * Checks in priority order:
 * 1. GANDI_API_TOKEN environment variable (CI/CD friendly)
 * 2. ~/.config/gandi/api_token file (local development)
 */
export function readToken() {
  // Check environment variable first
  if (process.env.GANDI_API_TOKEN) {
    const token = process.env.GANDI_API_TOKEN.trim();
    if (!token) {
      throw new Error('GANDI_API_TOKEN environment variable is empty');
    }
    return token;
  }
  
  // Fall back to file-based credential
  try {
    if (!fs.existsSync(TOKEN_FILE)) {
      throw new Error(
        `GANDI_API_TOKEN not found.\n\n` +
        `Set environment variable:\n` +
        `  export GANDI_API_TOKEN="your-gandi-pat"\n\n` +
        `OR create token file:\n` +
        `  echo "YOUR_PAT" > ${TOKEN_FILE} && chmod 600 ${TOKEN_FILE}`
      );
    }
    
    const token = fs.readFileSync(TOKEN_FILE, 'utf8').trim();
    
    if (!token) {
      throw new Error('Token file is empty');
    }
    
    return token;
  } catch (error) {
    if (error.code === 'EACCES') {
      throw new Error(`Cannot read token file. Check permissions: chmod 600 ${TOKEN_FILE}`);
    }
    throw error;
  }
}

/**
 * Read API URL from config (or use default)
 */
export function readApiUrl() {
  try {
    if (fs.existsSync(URL_FILE)) {
      const url = fs.readFileSync(URL_FILE, 'utf8').trim();
      if (url) return url;
    }
  } catch (error) {
    // Ignore errors, use default
  }
  
  return DEFAULT_API_URL;
}

/**
 * Load saved contact information
 * @returns {Object|null} Contact object or null if not found
 */
export function loadSavedContact() {
  try {
    if (!fs.existsSync(CONTACT_FILE)) {
      return null;
    }
    
    const contact = JSON.parse(fs.readFileSync(CONTACT_FILE, 'utf8'));
    return contact;
  } catch (error) {
    console.error(`⚠️  Error reading saved contact: ${error.message}`);
    return null;
  }
}

/**
 * Rate limiter for API calls
 */
class RateLimiter {
  constructor(config) {
    this.maxConcurrent = config.maxConcurrent || 3;
    this.delayMs = config.delayMs || 200;
    this.maxRequestsPerMinute = config.maxRequestsPerMinute || 100;
    this.activeRequests = 0;
    this.requestTimes = [];
    this.queue = [];
  }
  
  async throttle(fn) {
    // Wait if we're at max concurrent requests
    while (this.activeRequests >= this.maxConcurrent) {
      await new Promise(resolve => setTimeout(resolve, 50));
    }
    
    // Check requests per minute limit
    const now = Date.now();
    const oneMinuteAgo = now - 60000;
    this.requestTimes = this.requestTimes.filter(t => t > oneMinuteAgo);
    
    if (this.requestTimes.length >= this.maxRequestsPerMinute) {
      const oldestRequest = this.requestTimes[0];
      const waitTime = 60000 - (now - oldestRequest);
      if (waitTime > 0) {
        await new Promise(resolve => setTimeout(resolve, waitTime));
      }
    }
    
    // Execute the request
    this.activeRequests++;
    this.requestTimes.push(Date.now());
    
    try {
      const result = await fn();
      return result;
    } finally {
      this.activeRequests--;
      // Delay between requests
      if (this.delayMs > 0) {
        await new Promise(resolve => setTimeout(resolve, this.delayMs));
      }
    }
  }
}

let rateLimiter = null;

/**
 * Get or create rate limiter instance
 */
export function getRateLimiter(config = null) {
  if (!rateLimiter || config) {
    const limiterConfig = config || readDomainCheckerConfig().rateLimit;
    rateLimiter = new RateLimiter(limiterConfig);
  }
  return rateLimiter;
}

/**
 * Read domain checker configuration
 * Checks Gateway config first, then falls back to defaults
 * @returns {Object} Domain checker config
 */
export function readDomainCheckerConfig() {
  const defaultConfigPath = path.join(path.dirname(new URL(import.meta.url).pathname), '../config/domain-checker-defaults.json');
  
  try {
    // TODO: Read from Gateway config when available
    // const gatewayConfig = readGatewayConfig();
    // const config = gatewayConfig.skills?.entries?.gandi?.config?.domainChecker;
    // if (config) return config;
    
    // Fallback to defaults
    if (fs.existsSync(defaultConfigPath)) {
      return JSON.parse(fs.readFileSync(defaultConfigPath, 'utf8'));
    }
  } catch (error) {
    console.warn('Could not read domain checker config, using hardcoded defaults:', error.message);
  }
  
  // Hardcoded fallback
  return {
    tlds: {
      mode: 'extend',
      defaults: ['com', 'net', 'org', 'info', 'io', 'dev', 'app', 'ai', 'tech'],
      custom: []
    },
    variations: {
      enabled: true,
      patterns: ['hyphenated', 'abbreviated', 'prefix', 'suffix', 'numbers'],
      prefixes: ['get', 'my', 'the', 'try'],
      suffixes: ['app', 'hub', 'io', 'ly', 'ai', 'hq'],
      maxNumbers: 3
    },
    rateLimit: {
      maxConcurrent: 3,
      delayMs: 200,
      maxRequestsPerMinute: 100
    },
    limits: {
      maxTlds: 5,
      maxVariations: 10
    }
  };
}

/**
 * Make API request
 * @param {string} endpoint - API endpoint (e.g., '/v5/domain/domains')
 * @param {string} method - HTTP method (GET, POST, PUT, DELETE, PATCH)
 * @param {object} data - Request body (for POST/PUT/PATCH)
 * @param {object} queryParams - Query string parameters
 * @param {string} tokenOverride - Optional token override (for profile support)
 * @returns {Promise<object>} Response data
 */
export function gandiApi(endpoint, method = 'GET', data = null, queryParams = {}, tokenOverride = null) {
  return new Promise((resolve, reject) => {
    const token = tokenOverride || readToken();
    const apiUrl = readApiUrl();
    
    // Build URL with query parameters
    const url = new URL(endpoint, apiUrl);
    Object.entries(queryParams).forEach(([key, value]) => {
      if (value !== undefined && value !== null) {
        url.searchParams.append(key, value);
      }
    });
    
    const options = {
      method,
      headers: {
        'Authorization': `Bearer ${token}`,
        'Accept': 'application/json'
      }
    };
    
    // Add Content-Type for requests with body
    if (data && ['POST', 'PUT', 'PATCH'].includes(method)) {
      options.headers['Content-Type'] = 'application/json';
    }
    
    const req = https.request(url, options, (res) => {
      let responseData = '';
      
      res.on('data', (chunk) => {
        responseData += chunk;
      });
      
      res.on('end', () => {
        // Handle different status codes
        if (res.statusCode >= 200 && res.statusCode < 300) {
          try {
            const parsed = responseData ? JSON.parse(responseData) : {};
            resolve({
              statusCode: res.statusCode,
              data: parsed,
              headers: res.headers
            });
          } catch (error) {
            // Some responses are plain text
            resolve({
              statusCode: res.statusCode,
              data: responseData,
              headers: res.headers
            });
          }
        } else {
          // Parse error response
          let errorData;
          try {
            errorData = JSON.parse(responseData);
          } catch (e) {
            errorData = { message: responseData };
          }
          
          const error = new Error(
            errorData.message || `HTTP ${res.statusCode}: ${res.statusMessage}`
          );
          error.statusCode = res.statusCode;
          error.response = errorData;
          reject(error);
        }
      });
    });
    
    req.on('error', (error) => {
      reject(error);
    });
    
    // Send request body if present
    if (data) {
      req.write(JSON.stringify(data));
    }
    
    req.end();
  });
}

/**
 * Test authentication
 */
export async function testAuth() {
  try {
    const result = await gandiApi('/v5/organization/organizations');
    return {
      success: true,
      organizations: result.data
    };
  } catch (error) {
    return {
      success: false,
      error: error.message,
      statusCode: error.statusCode
    };
  }
}

/**
 * List domains
 * @param {object} options - Query options (page, per_page, sort_by, sharing_id)
 */
export async function listDomains(options = {}) {
  const result = await gandiApi('/v5/domain/domains', 'GET', null, options);
  return result.data;
}

/**
 * Get domain details
 * @param {string} domain - Domain name (FQDN)
 */
export async function getDomain(domain) {
  const result = await gandiApi(`/v5/domain/domains/${domain}`);
  return result.data;
}

/**
 * List DNS records for a domain
 * @param {string} domain - Domain name (FQDN)
 */
export async function listDnsRecords(domain) {
  const result = await gandiApi(`/v5/livedns/domains/${domain}/records`);
  return result.data;
}

/**
 * Get specific DNS records
 * @param {string} domain - Domain name
 * @param {string} name - Record name (e.g., '@', 'www')
 * @param {string} type - Record type (e.g., 'A', 'CNAME')
 */
export async function getDnsRecord(domain, name, type) {
  const result = await gandiApi(`/v5/livedns/domains/${domain}/records/${name}/${type}`);
  return result.data;
}

/**
 * Check domain availability
 * @param {string[]} domains - Array of domain names to check
 */
/**
 * Check availability of one or more domains
 * @param {string[]} domains - Array of domain names to check
 * @returns {Promise<Object>} Availability results for each domain
 */
export async function checkAvailability(domains) {
  if (!Array.isArray(domains)) {
    domains = [domains];
  }
  
  // Build query params with multiple 'name' parameters
  const queryString = domains.map(d => `name=${encodeURIComponent(d)}`).join('&');
  const result = await gandiApi(`/v5/domain/check?${queryString}`, 'GET');
  
  return result.data;
}

/**
 * Generate domain name variations
 * @param {string} baseName - Base domain name (without TLD)
 * @param {Object} config - Variation config
 * @returns {Object} Generated variations grouped by pattern
 */
export function generateVariations(baseName, config = {}) {
  const variations = {
    hyphenated: [],
    abbreviated: [],
    prefix: [],
    suffix: [],
    numbers: []
  };
  
  const patterns = config.patterns || ['hyphenated', 'abbreviated', 'prefix', 'suffix', 'numbers'];
  const prefixes = config.prefixes || ['get', 'my', 'the', 'try'];
  const suffixes = config.suffixes || ['app', 'hub', 'io', 'ly', 'ai', 'hq'];
  const maxNumbers = config.maxNumbers || 3;
  
  // Hyphenated (insert hyphens between likely word boundaries)
  if (patterns.includes('hyphenated')) {
    // Simple strategy: add hyphen before capitals and after common prefixes
    const hyphenated = baseName.replace(/([a-z])([A-Z])/g, '$1-$2').toLowerCase();
    if (hyphenated !== baseName && !hyphenated.includes('--')) {
      variations.hyphenated.push(hyphenated);
    }
    
    // Try splitting at vowel boundaries
    const parts = baseName.match(/[bcdfghjklmnpqrstvwxyz]+[aeiou]+/gi);
    if (parts && parts.length > 1) {
      variations.hyphenated.push(parts.join('-').toLowerCase());
    }
  }
  
  // Abbreviated (remove vowels, keep consonants)
  if (patterns.includes('abbreviated')) {
    const abbreviated = baseName.replace(/[aeiou]/gi, '').toLowerCase();
    if (abbreviated.length >= 3 && abbreviated !== baseName) {
      variations.abbreviated.push(abbreviated);
    }
  }
  
  // Prefix variations
  if (patterns.includes('prefix')) {
    prefixes.forEach(prefix => {
      variations.prefix.push(`${prefix}-${baseName}`);
      variations.prefix.push(`${prefix}${baseName}`);
    });
  }
  
  // Suffix variations
  if (patterns.includes('suffix')) {
    suffixes.forEach(suffix => {
      variations.suffix.push(`${baseName}-${suffix}`);
      variations.suffix.push(`${baseName}${suffix}`);
    });
  }
  
  // Number variations
  if (patterns.includes('numbers')) {
    for (let i = 2; i <= maxNumbers + 1; i++) {
      variations.numbers.push(`${baseName}${i}`);
    }
  }
  
  return variations;
}

/**
 * Create or update a DNS record
 * @param {string} domain - Domain name (FQDN)
 * @param {string} name - Record name (e.g., '@', 'www', 'mail')
 * @param {string} type - Record type (e.g., 'A', 'CNAME', 'MX', 'TXT')
 * @param {string[]} values - Array of record values
 * @param {number} ttl - Time to live in seconds (default: 10800)
 * @returns {Promise<Object>} API response
 */
export async function createDnsRecord(domain, name, type, values, ttl = 10800) {
  // Ensure values is an array
  if (!Array.isArray(values)) {
    values = [values];
  }
  
  const data = {
    rrset_ttl: ttl,
    rrset_values: values
  };
  
  const result = await gandiApi(`/v5/livedns/domains/${domain}/records/${name}/${type}`, 'PUT', data);
  return result;
}

/**
 * Delete a DNS record
 * @param {string} domain - Domain name (FQDN)
 * @param {string} name - Record name
 * @param {string} type - Record type
 * @returns {Promise<Object>} API response
 */
export async function deleteDnsRecord(domain, name, type) {
  const result = await gandiApi(`/v5/livedns/domains/${domain}/records/${name}/${type}`, 'DELETE');
  return result;
}

/**
 * Replace all DNS records for a domain (bulk update)
 * @param {string} domain - Domain name (FQDN)
 * @param {Array} records - Array of record objects with rrset_name, rrset_type, rrset_ttl, rrset_values
 * @returns {Promise<Object>} API response
 */
export async function replaceDnsRecords(domain, records) {
  const data = {
    items: records
  };
  
  const result = await gandiApi(`/v5/livedns/domains/${domain}/records`, 'PUT', data);
  return result;
}

/**
 * Create a DNS zone snapshot
 * @param {string} domain - Domain name (FQDN)
 * @param {string} name - Snapshot name/description
 * @returns {Promise<Object>} Snapshot details
 */
export async function createSnapshot(domain, name) {
  const data = { name };
  const result = await gandiApi(`/v5/livedns/domains/${domain}/snapshots`, 'POST', data);
  return result.data;
}

/**
 * List DNS zone snapshots
 * @param {string} domain - Domain name (FQDN)
 * @returns {Promise<Array>} Array of snapshots
 */
export async function listSnapshots(domain) {
  const result = await gandiApi(`/v5/livedns/domains/${domain}/snapshots`);
  return result.data;
}

/**
 * Restore DNS zone from snapshot
 * @param {string} domain - Domain name (FQDN)
 * @param {string} snapshotId - Snapshot UUID
 * @returns {Promise<Object>} API response
 */
export async function restoreSnapshot(domain, snapshotId) {
  const result = await gandiApi(`/v5/livedns/domains/${domain}/snapshots/${snapshotId}`, 'POST');
  return result.data;
}

/**
 * Domain registration and renewal
 */

/**
 * Register a new domain
 * @param {string} domain - Domain name (FQDN)
 * @param {number} duration - Registration duration in years (1-10)
 * @param {Object} owner - Owner contact information
 * @param {Object} options - Additional options (admin, tech, bill contacts, autorenew)
 * @returns {Promise<Object>} Registration result with operation details
 */
export async function registerDomain(domain, duration, owner, options = {}) {
  const data = {
    fqdn: domain,
    duration: duration,
    owner: owner
  };
  
  // Use shortcuts for other contacts if not provided
  data.admin = options.admin || 'owner';
  data.tech = options.tech || 'owner';
  data.bill = options.bill || 'owner';
  
  // Optional settings
  if (options.nameservers) {
    data.nameservers = options.nameservers;
  }
  
  if (options.extra_parameters) {
    data.extra_parameters = options.extra_parameters;
  }
  
  const result = await gandiApi('/v5/domain/domains', 'POST', data);
  return result.data;
}

/**
 * Renew a domain
 * @param {string} domain - Domain name (FQDN)
 * @param {number} duration - Renewal duration in years (1-10)
 * @returns {Promise<Object>} Renewal result with operation details
 */
export async function renewDomain(domain, duration) {
  const data = {
    duration: duration
  };
  
  const result = await gandiApi(`/v5/domain/domains/${domain}/renew`, 'POST', data);
  return result.data;
}

/**
 * Get auto-renewal settings for a domain
 * @param {string} domain - Domain name (FQDN)
 * @returns {Promise<Object>} Auto-renewal configuration
 */
export async function getAutoRenewal(domain) {
  const result = await gandiApi(`/v5/domain/domains/${domain}/autorenew`);
  return result.data;
}

/**
 * Update auto-renewal settings for a domain
 * @param {string} domain - Domain name (FQDN)
 * @param {boolean} enabled - Enable or disable auto-renewal
 * @param {number} duration - Renewal duration in years (default: 1)
 * @param {string} orgId - Organization ID (optional)
 * @returns {Promise<Object>} Updated auto-renewal settings
 */
export async function setAutoRenewal(domain, enabled, duration = 1, orgId = null) {
  const data = {
    enabled: enabled,
    duration: duration
  };
  
  if (orgId) {
    data.org_id = orgId;
  }
  
  const result = await gandiApi(`/v5/domain/domains/${domain}/autorenew`, 'PUT', data);
  return result.data;
}

/**
 * DNSSEC management
 */

/**
 * Get DNSSEC keys for a domain
 * @param {string} domain - Domain name (FQDN)
 * @returns {Promise<Array>} Array of DNSSEC key objects
 */
export async function getDnssecKeys(domain) {
  const result = await gandiApi(`/v5/livedns/domains/${domain}/dnskeys`);
  return result.data;
}

/**
 * Enable DNSSEC for a domain
 * @param {string} domain - Domain name (FQDN)
 * @param {Object} options - DNSSEC options (algorithm, flags, etc.)
 * @returns {Promise<Object>} DNSSEC configuration result
 */
export async function enableDnssec(domain, options = {}) {
  // Gandi auto-generates keys when you enable DNSSEC
  // The PUT request enables DNSSEC with default or specified settings
  const data = options.keys || {};
  
  const result = await gandiApi(`/v5/livedns/domains/${domain}/dnskeys`, 'PUT', data);
  return result.data;
}

/**
 * Delete a specific DNSSEC key
 * @param {string} domain - Domain name (FQDN)
 * @param {string} keyId - Key UUID to delete
 * @returns {Promise<Object>} Deletion result
 */
export async function deleteDnssecKey(domain, keyId) {
  const result = await gandiApi(`/v5/livedns/domains/${domain}/dnskeys/${keyId}`, 'DELETE');
  return result;
}

/**
 * Disable DNSSEC for a domain (delete all keys)
 * @param {string} domain - Domain name (FQDN)
 * @returns {Promise<Object>} Result of disabling DNSSEC
 */
export async function disableDnssec(domain) {
  // Get all keys and delete them
  const keys = await getDnssecKeys(domain);
  
  if (!keys || keys.length === 0) {
    return { success: true, message: 'DNSSEC already disabled' };
  }
  
  // Delete each key
  const results = [];
  for (const key of keys) {
    try {
      await deleteDnssecKey(domain, key.uuid || key.id);
      results.push({ key: key.uuid || key.id, success: true });
    } catch (error) {
      results.push({ key: key.uuid || key.id, success: false, error: error.message });
    }
  }
  
  return {
    success: results.every(r => r.success),
    results: results
  };
}

/**
 * Email forwarding management
 */

/**
 * List email forwards for a domain
 * @param {string} domain - Domain name (FQDN)
 * @returns {Promise<Array>} Array of email forward objects
 */
export async function listEmailForwards(domain) {
  const result = await gandiApi(`/v5/email/forwards/${domain}`);
  return result.data;
}

/**
 * Get specific email forward
 * @param {string} domain - Domain name (FQDN)
 * @param {string} mailbox - Mailbox/alias name (e.g., 'hello', '@' for catch-all)
 * @returns {Promise<Object>} Email forward details
 */
export async function getEmailForward(domain, mailbox) {
  const result = await gandiApi(`/v5/email/forwards/${domain}/${mailbox}`);
  return result.data;
}

/**
 * Create email forward
 * @param {string} domain - Domain name (FQDN)
 * @param {string} mailbox - Mailbox/alias name (e.g., 'hello', '@' for catch-all)
 * @param {string[]} destinations - Array of destination email addresses
 * @returns {Promise<Object>} Created forward details
 */
export async function createEmailForward(domain, mailbox, destinations) {
  if (!Array.isArray(destinations)) {
    destinations = [destinations];
  }
  
  // Mailbox (source) goes in the body for POST
  const data = {
    source: mailbox,
    destinations: destinations
  };
  
  const result = await gandiApi(`/v5/email/forwards/${domain}`, 'POST', data);
  return result.data;
}

/**
 * Update email forward
 * @param {string} domain - Domain name (FQDN)
 * @param {string} mailbox - Mailbox/alias name
 * @param {string[]} destinations - Array of destination email addresses
 * @returns {Promise<Object>} Updated forward details
 */
export async function updateEmailForward(domain, mailbox, destinations) {
  if (!Array.isArray(destinations)) {
    destinations = [destinations];
  }
  
  const data = {
    destinations: destinations
  };
  
  const result = await gandiApi(`/v5/email/forwards/${domain}/${mailbox}`, 'PUT', data);
  return result.data;
}

/**
 * Delete email forward
 * @param {string} domain - Domain name (FQDN)
 * @param {string} mailbox - Mailbox/alias name
 * @returns {Promise<Object>} Deletion result
 */
export async function deleteEmailForward(domain, mailbox) {
  const result = await gandiApi(`/v5/email/forwards/${domain}/${mailbox}`, 'DELETE');
  return result;
}

/**
 * SSL/TLS certificate management
 */

/**
 * List SSL certificates
 * @returns {Promise<Array>} Array of certificate objects
 */
export async function listCertificates() {
  const result = await gandiApi('/v5/domain/certificates');
  return result.data;
}

/**
 * Get certificate details
 * @param {string} certId - Certificate UUID
 * @returns {Promise<Object>} Certificate details
 */
export async function getCertificate(certId) {
  const result = await gandiApi(`/v5/domain/certificates/${certId}`);
  return result.data;
}

/**
 * Request a new SSL certificate
 * @param {string} cn - Common name (domain)
 * @param {Object} options - Certificate options (dcv_method, csr, etc.)
 * @returns {Promise<Object>} Certificate request result
 */
export async function requestCertificate(cn, options = {}) {
  const data = {
    cn: cn,
    dcv_method: options.dcv_method || 'dns', // dns, email, or http
    ...options
  };
  
  const result = await gandiApi('/v5/domain/certificates', 'POST', data);
  return result.data;
}

/**
 * Update certificate
 * @param {string} certId - Certificate UUID
 * @param {Object} data - Update data
 * @returns {Promise<Object>} Updated certificate
 */
export async function updateCertificate(certId, data) {
  const result = await gandiApi(`/v5/domain/certificates/${certId}`, 'PUT', data);
  return result.data;
}

/**
 * Delete/revoke certificate
 * @param {string} certId - Certificate UUID
 * @returns {Promise<Object>} Deletion result
 */
export async function deleteCertificate(certId) {
  const result = await gandiApi(`/v5/domain/certificates/${certId}`, 'DELETE');
  return result;
}

/**
 * Validation helpers
 */

/**
 * Validate IPv4 address
 * @param {string} ip - IP address to validate
 * @returns {boolean} True if valid
 */
export function isValidIPv4(ip) {
  const ipv4Regex = /^(\d{1,3}\.){3}\d{1,3}$/;
  if (!ipv4Regex.test(ip)) return false;
  
  const parts = ip.split('.');
  return parts.every(part => {
    const num = parseInt(part, 10);
    return num >= 0 && num <= 255;
  });
}

/**
 * Validate IPv6 address
 * @param {string} ip - IPv6 address to validate
 * @returns {boolean} True if valid
 */
export function isValidIPv6(ip) {
  const ipv6Regex = /^([\da-f]{1,4}:){7}[\da-f]{1,4}$/i;
  const ipv6CompressedRegex = /^([\da-f]{1,4}:)*::([\da-f]{1,4}:)*[\da-f]{1,4}$/i;
  const ipv6MixedRegex = /^([\da-f]{1,4}:){6}(\d{1,3}\.){3}\d{1,3}$/i;
  
  return ipv6Regex.test(ip) || ipv6CompressedRegex.test(ip) || ipv6MixedRegex.test(ip);
}

/**
 * Validate domain/hostname (FQDN)
 * @param {string} hostname - Hostname to validate
 * @returns {boolean} True if valid
 */
export function isValidHostname(hostname) {
  // Allow @ for root domain
  if (hostname === '@') return true;
  
  // Allow wildcards
  if (hostname.startsWith('*.')) {
    hostname = hostname.substring(2);
  }
  
  const hostnameRegex = /^([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)*[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.?$/i;
  return hostnameRegex.test(hostname);
}

/**
 * Validate TTL value
 * @param {number} ttl - TTL in seconds
 * @returns {boolean} True if valid
 */
export function isValidTTL(ttl) {
  const num = parseInt(ttl, 10);
  return !isNaN(num) && num >= 300 && num <= 2592000;
}

// ========================================
// Input Sanitization Functions
// ========================================

/**
 * Sanitize domain name
 * Prevents injection and validates format
 * @param {string} domain - Raw domain name
 * @returns {string} Sanitized domain name
 * @throws {Error} If domain is invalid
 */
export function sanitizeDomain(domain) {
  if (!domain || typeof domain !== 'string') {
    throw new Error('Domain name must be a string');
  }
  
  // Remove whitespace and convert to lowercase
  domain = domain.trim().toLowerCase();
  
  // Remove trailing dot if present (we'll add it for FQDN when needed)
  domain = domain.replace(/\.$/, '');
  
  // Check length limits (RFC 1035)
  if (domain.length > 253) {
    throw new Error(`Domain name too long: ${domain.length} characters (max 253)`);
  }
  
  if (domain.length === 0) {
    throw new Error('Domain name cannot be empty');
  }
  
  // Validate domain format (RFC 1035: letters, digits, hyphens, dots)
  const domainRegex = /^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)*[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/;
  if (!domainRegex.test(domain)) {
    throw new Error(`Invalid domain format: "${domain}"`);
  }
  
  // Prevent path traversal attempts
  if (domain.includes('..')) {
    throw new Error(`Invalid domain (path traversal attempt): "${domain}"`);
  }
  
  // Prevent directory separators
  if (domain.includes('/') || domain.includes('\\')) {
    throw new Error(`Invalid domain (contains path separators): "${domain}"`);
  }
  
  // Check individual label length (max 63 chars per label)
  const labels = domain.split('.');
  for (const label of labels) {
    if (label.length > 63) {
      throw new Error(`Domain label too long: "${label}" (max 63 characters)`);
    }
  }
  
  return domain;
}

/**
 * Sanitize DNS record name
 * Prevents injection and validates format
 * @param {string} name - Raw record name
 * @returns {string} Sanitized record name
 * @throws {Error} If name is invalid
 */
export function sanitizeRecordName(name) {
  if (!name || typeof name !== 'string') {
    throw new Error('Record name must be a string');
  }
  
  // Allow @ for root domain (special case)
  if (name === '@') {
    return name;
  }
  
  // Allow * for wildcard (special case)
  if (name === '*') {
    return name;
  }
  
  // Remove whitespace and convert to lowercase
  name = name.trim().toLowerCase();
  
  // Remove trailing dot if present
  name = name.replace(/\.$/, '');
  
  // Check length (max 63 chars per label)
  if (name.length > 63) {
    throw new Error(`Record name too long: ${name.length} characters (max 63)`);
  }
  
  if (name.length === 0) {
    throw new Error('Record name cannot be empty');
  }
  
  // Validate subdomain format (allow wildcards in first position)
  const nameRegex = /^(?:\*\.)?(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)*[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/;
  if (!nameRegex.test(name)) {
    throw new Error(`Invalid record name format: "${name}"`);
  }
  
  // Prevent path traversal
  if (name.includes('..')) {
    throw new Error(`Invalid record name (path traversal): "${name}"`);
  }
  
  // Prevent directory separators
  if (name.includes('/') || name.includes('\\')) {
    throw new Error(`Invalid record name (contains path separators): "${name}"`);
  }
  
  return name;
}

/**
 * Sanitize TTL value
 * Prevents overflow and validates range
 * @param {number|string} ttl - Raw TTL value
 * @returns {number} Sanitized TTL value
 * @throws {Error} If TTL is invalid
 */
export function sanitizeTTL(ttl) {
  // Convert to number
  const ttlNum = parseInt(ttl, 10);
  
  // Check if valid number
  if (isNaN(ttlNum) || !Number.isFinite(ttlNum)) {
    throw new Error(`Invalid TTL (not a number): "${ttl}"`);
  }
  
  // Check if positive
  if (ttlNum <= 0) {
    throw new Error(`TTL must be positive: ${ttlNum}`);
  }
  
  // Gandi's TTL range: 300 (5 min) to 2592000 (30 days)
  if (ttlNum < 300) {
    throw new Error(`TTL too low: ${ttlNum} (min 300 seconds / 5 minutes)`);
  }
  
  if (ttlNum > 2592000) {
    throw new Error(`TTL too high: ${ttlNum} (max 2592000 seconds / 30 days)`);
  }
  
  return ttlNum;
}

/**
 * Sanitize object for logging
 * Redacts sensitive fields
 * @param {Object} obj - Object to sanitize
 * @returns {Object} Sanitized object
 */
export function sanitizeForLog(obj) {
  if (!obj || typeof obj !== 'object') {
    return obj;
  }
  
  const redacted = { ...obj };
  const sensitiveFields = [
    'phone', 'email', 'streetaddr', 'street', 'address',
    'token', 'api_key', 'api_token', 'password', 'secret',
    'authorization', 'bearer'
  ];
  
  for (const field of sensitiveFields) {
    if (redacted[field]) {
      redacted[field] = '[REDACTED]';
    }
  }
  
  return redacted;
}

// ========================================
// Validation Functions
// ========================================

/**
 * Validate DNS record value based on type
 * @param {string} type - Record type
 * @param {string} value - Record value
 * @returns {Object} { valid: boolean, error: string }
 */
export function validateRecordValue(type, value) {
  switch (type.toUpperCase()) {
    case 'A':
      if (!isValidIPv4(value)) {
        return { valid: false, error: 'Invalid IPv4 address' };
      }
      break;
      
    case 'AAAA':
      if (!isValidIPv6(value)) {
        return { valid: false, error: 'Invalid IPv6 address' };
      }
      break;
      
    case 'CNAME':
    case 'NS':
      if (!isValidHostname(value)) {
        return { valid: false, error: 'Invalid hostname (use FQDN with trailing dot, e.g., example.com.)' };
      }
      break;
      
    case 'MX':
      // MX format: "priority hostname" (e.g., "10 mail.example.com.")
      const mxParts = value.split(' ');
      if (mxParts.length !== 2) {
        return { valid: false, error: 'MX record must be: "priority hostname" (e.g., "10 mail.example.com.")' };
      }
      const priority = parseInt(mxParts[0], 10);
      if (isNaN(priority) || priority < 0 || priority > 65535) {
        return { valid: false, error: 'MX priority must be between 0 and 65535' };
      }
      if (!isValidHostname(mxParts[1])) {
        return { valid: false, error: 'Invalid MX hostname' };
      }
      break;
      
    case 'TXT':
      // TXT records should be in quotes, but API accepts them without
      // Just check it's not empty
      if (!value || value.trim().length === 0) {
        return { valid: false, error: 'TXT record cannot be empty' };
      }
      break;
      
    case 'SRV':
      // SRV format: "priority weight port target"
      const srvParts = value.split(' ');
      if (srvParts.length !== 4) {
        return { valid: false, error: 'SRV record must be: "priority weight port target"' };
      }
      const [srvPriority, weight, port, target] = srvParts;
      if (isNaN(parseInt(srvPriority)) || isNaN(parseInt(weight)) || isNaN(parseInt(port))) {
        return { valid: false, error: 'SRV priority, weight, and port must be numbers' };
      }
      if (!isValidHostname(target)) {
        return { valid: false, error: 'Invalid SRV target hostname' };
      }
      break;
      
    case 'CAA':
      // CAA format: "flags tag value" (e.g., "0 issue \"letsencrypt.org\"")
      const caaParts = value.split(' ');
      if (caaParts.length < 3) {
        return { valid: false, error: 'CAA record must be: "flags tag value"' };
      }
      const flags = parseInt(caaParts[0], 10);
      if (isNaN(flags) || flags < 0 || flags > 255) {
        return { valid: false, error: 'CAA flags must be between 0 and 255' };
      }
      const tag = caaParts[1];
      if (!['issue', 'issuewild', 'iodef'].includes(tag)) {
        return { valid: false, error: 'CAA tag must be issue, issuewild, or iodef' };
      }
      break;
      
    default:
      // For other record types, just check it's not empty
      if (!value || value.trim().length === 0) {
        return { valid: false, error: `${type} record value cannot be empty` };
      }
  }
  
  return { valid: true };
}

/**
 * Validate contact information for domain registration
 * @param {Object} contact - Contact object
 * @returns {Object} { valid: boolean, errors: string[] }
 */
export function validateContact(contact) {
  const errors = [];
  
  // Required fields
  const requiredFields = ['given', 'family', 'email', 'streetaddr', 'city', 'zip', 'country', 'phone', 'type'];
  
  requiredFields.forEach(field => {
    if (!contact[field] || contact[field].toString().trim() === '') {
      errors.push(`Missing required field: ${field}`);
    }
  });
  
  // Validate email format
  if (contact.email && !contact.email.match(/^[^\s@]+@[^\s@]+\.[^\s@]+$/)) {
    errors.push('Invalid email address format');
  }
  
  // Validate phone format (basic check for + and digits)
  if (contact.phone && !contact.phone.match(/^\+?[\d\s\.\-()]+$/)) {
    errors.push('Invalid phone number format (use +CC.NNNNNNNN)');
  }
  
  // Validate country code (must be 2 letters)
  if (contact.country && !contact.country.match(/^[A-Z]{2}$/)) {
    errors.push('Country must be 2-letter ISO code (e.g., US, FR, GB)');
  }
  
  // Validate contact type
  const validTypes = ['individual', 'company', 'association', 'publicbody'];
  if (contact.type && !validTypes.includes(contact.type)) {
    errors.push(`Contact type must be one of: ${validTypes.join(', ')}`);
  }
  
  // If type is company, orgname is required
  if (contact.type === 'company' && (!contact.orgname || contact.orgname.trim() === '')) {
    errors.push('Organization name required for company type');
  }
  
  return {
    valid: errors.length === 0,
    errors: errors
  };
}

// If run directly, show usage
if (import.meta.url === `file://${process.argv[1]}`) {
  console.log('Gandi API Client');
  console.log('');
  console.log('This module provides functions for interacting with Gandi API.');
  console.log('Import it in your scripts:');
  console.log('');
  console.log('  import { gandiApi, listDomains, listDnsRecords } from "./gandi-api.js";');
  console.log('');
  console.log('Available functions:');
  console.log('  - readToken()');
  console.log('  - readApiUrl()');
  console.log('  - readDomainCheckerConfig()');
  console.log('  - getRateLimiter(config)');
  console.log('  - gandiApi(endpoint, method, data, queryParams)');
  console.log('  - testAuth()');
  console.log('  - listDomains(options)');
  console.log('  - getDomain(domain)');
  console.log('  - listDnsRecords(domain)');
  console.log('  - getDnsRecord(domain, name, type)');
  console.log('  - createDnsRecord(domain, name, type, values, ttl)');
  console.log('  - deleteDnsRecord(domain, name, type)');
  console.log('  - replaceDnsRecords(domain, records)');
  console.log('  - createSnapshot(domain, name)');
  console.log('  - listSnapshots(domain)');
  console.log('  - restoreSnapshot(domain, snapshotId)');
  console.log('  - checkAvailability(domains)');
  console.log('  - generateVariations(baseName, config)');
  console.log('  - registerDomain(domain, duration, owner, options)');
  console.log('  - renewDomain(domain, duration)');
  console.log('  - getAutoRenewal(domain)');
  console.log('  - setAutoRenewal(domain, enabled, duration, orgId)');
  console.log('  - getDnssecKeys(domain)');
  console.log('  - enableDnssec(domain, options)');
  console.log('  - deleteDnssecKey(domain, keyId)');
  console.log('  - disableDnssec(domain)');
  console.log('  - listEmailForwards(domain)');
  console.log('  - getEmailForward(domain, mailbox)');
  console.log('  - createEmailForward(domain, mailbox, destinations)');
  console.log('  - updateEmailForward(domain, mailbox, destinations)');
  console.log('  - deleteEmailForward(domain, mailbox)');
  console.log('  - listCertificates()');
  console.log('  - getCertificate(certId)');
  console.log('  - requestCertificate(cn, options)');
  console.log('  - updateCertificate(certId, data)');
  console.log('  - deleteCertificate(certId)');
  console.log('  - isValidIPv4(ip)');
  console.log('  - isValidIPv6(ip)');
  console.log('  - isValidHostname(hostname)');
  console.log('  - isValidTTL(ttl)');
  console.log('  - validateRecordValue(type, value)');
  console.log('  - validateContact(contact)');
  console.log('');
  console.log('Configuration:');
  console.log(`  Token: ${TOKEN_FILE}`);
  console.log(`  API URL: ${URL_FILE} (optional)`);
}
```

### scripts/list-certificates.js

```javascript
#!/usr/bin/env node

/**
 * List SSL/TLS certificates managed by Gandi
 * 
 * Note: This lists certificates requested/managed through Gandi's certificate API,
 * not external certificates. Use check-ssl.js to probe actual certificate status.
 * 
 * Usage:
 *   node list-certificates.js
 */

import { listCertificates } from './gandi-api.js';

// Format date nicely
function formatDate(dateString) {
  if (!dateString) return 'N/A';
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric' 
  });
}

// Main function
async function main() {
  try {
    console.log('🔒 Listing SSL/TLS certificates managed by Gandi...');
    console.log('');
    
    const certificates = await listCertificates();
    
    if (!certificates || certificates.length === 0) {
      console.log('📭 No certificates found.');
      console.log('');
      console.log('💡 This lists certificates managed through Gandi\'s certificate API.');
      console.log('   External certificates or Let\'s Encrypt certificates managed');
      console.log('   outside of Gandi won\'t appear here.');
      console.log('');
      console.log('📊 To check actual SSL status of your domains:');
      console.log('   node check-ssl.js');
      console.log('');
      console.log('💡 To request a new certificate:');
      console.log('   node request-certificate.js example.com');
      return;
    }
    
    console.log(`📋 Certificates (${certificates.length} total):`);
    console.log('');
    
    certificates.forEach((cert, index) => {
      console.log(`${index + 1}. ${cert.cn || 'Unknown CN'}`);
      
      if (cert.id || cert.uuid) {
        console.log(`   ID: ${cert.id || cert.uuid}`);
      }
      
      if (cert.status) {
        const statusEmoji = {
          'valid': '✅',
          'pending': '⏳',
          'expired': '❌',
          'revoked': '🚫'
        };
        console.log(`   Status: ${statusEmoji[cert.status] || '❓'} ${cert.status.toUpperCase()}`);
      }
      
      if (cert.alt_names && cert.alt_names.length > 0) {
        console.log(`   SANs: ${cert.alt_names.join(', ')}`);
      }
      
      if (cert.dates) {
        if (cert.dates.created_at) {
          console.log(`   Created: ${formatDate(cert.dates.created_at)}`);
        }
        if (cert.dates.valid_from) {
          console.log(`   Valid From: ${formatDate(cert.dates.valid_from)}`);
        }
        if (cert.dates.valid_to) {
          console.log(`   Expires: ${formatDate(cert.dates.valid_to)}`);
          
          // Calculate days until expiry
          const validTo = new Date(cert.dates.valid_to);
          const now = new Date();
          const daysUntilExpiry = Math.ceil((validTo - now) / (1000 * 60 * 60 * 24));
          
          if (daysUntilExpiry < 0) {
            console.log(`   ❌ Expired ${Math.abs(daysUntilExpiry)} days ago`);
          } else if (daysUntilExpiry < 30) {
            console.log(`   ⚠️  Expires in ${daysUntilExpiry} days`);
          } else {
            console.log(`   ✅ ${daysUntilExpiry} days remaining`);
          }
        }
      }
      
      if (cert.package) {
        console.log(`   Type: ${cert.package}`);
      }
      
      if (cert.dcv_method) {
        console.log(`   Validation: ${cert.dcv_method}`);
      }
      
      if (cert.auto_renew !== undefined) {
        console.log(`   Auto-renew: ${cert.auto_renew ? '✅ Enabled' : '❌ Disabled'}`);
      }
      
      console.log('');
    });
    
    console.log('💡 To view certificate details:');
    console.log('   node cert-details.js <certificate-id>');
    console.log('');
    console.log('💡 To request a new certificate:');
    console.log('   node request-certificate.js example.com');
    console.log('');
    console.log('📊 To check actual SSL status of all domains:');
    console.log('   node check-ssl.js');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Possible causes:');
      console.error('  - API token lacks required scopes');
      console.error('  - Certificate management not available for your account');
      console.error('');
      console.error('💡 This feature may require a Gandi SSL certificate subscription.');
    } else if (error.statusCode === 404) {
      console.error('');
      console.error('Certificate API endpoint not found.');
      console.error('This feature may not be available or may require different permissions.');
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/list-dns.js

```javascript
#!/usr/bin/env node

/**
 * List DNS Records
 * Shows DNS records for a domain
 * 
 * Usage: node list-dns.js <domain>
 */

import { listDnsRecords, getDomain, sanitizeDomain } from './gandi-api.js';

const rawDomain = process.argv[2];

if (!rawDomain) {
  console.log('Usage: node list-dns.js <domain>');
  console.log('Example: node list-dns.js example.com');
  process.exit(1);
}

// Sanitize domain input for security
let domain;
try {
  domain = sanitizeDomain(rawDomain);
} catch (error) {
  console.error(`❌ Invalid domain: ${error.message}`);
  process.exit(1);
}

console.log(`🔍 Fetching DNS records for ${domain}...\n`);

try {
  // First verify domain exists and uses LiveDNS
  let domainInfo;
  try {
    domainInfo = await getDomain(domain);
  } catch (error) {
    if (error.statusCode === 404) {
      console.log(`❌ Domain "${domain}" not found in your account.`);
      console.log('\n💡 Run: node list-domains.js');
      process.exit(1);
    }
    throw error;
  }
  
  // Check if using LiveDNS
  if (!domainInfo.services || !domainInfo.services.includes('gandilivedns')) {
    console.log(`⚠️  Domain "${domain}" is not using Gandi LiveDNS.`);
    console.log('\nCurrent services:', domainInfo.services?.join(', ') || 'none');
    console.log('\n💡 To use LiveDNS, attach it in Gandi admin panel.');
    process.exit(1);
  }
  
  // Get DNS records
  const records = await listDnsRecords(domain);
  
  if (!records || records.length === 0) {
    console.log('No DNS records found.');
    process.exit(0);
  }
  
  console.log(`Found ${records.length} DNS record${records.length === 1 ? '' : 's'}:\n`);
  
  // Group by type for better display
  const recordsByType = {};
  records.forEach(record => {
    if (!recordsByType[record.rrset_type]) {
      recordsByType[record.rrset_type] = [];
    }
    recordsByType[record.rrset_type].push(record);
  });
  
  // Display records grouped by type
  Object.keys(recordsByType).sort().forEach(type => {
    console.log(`\n${type} Records:`);
    console.log('─'.repeat(50));
    
    recordsByType[type].forEach(record => {
      const name = record.rrset_name === '@' ? '@ (root)' : record.rrset_name;
      const ttl = record.rrset_ttl || 10800;
      const ttlStr = formatTTL(ttl);
      
      console.log(`  ${name}`);
      console.log(`    TTL: ${ttlStr}`);
      
      if (record.rrset_values && record.rrset_values.length > 0) {
        record.rrset_values.forEach((value, index) => {
          const prefix = index === 0 ? '    →' : '     ';
          console.log(`${prefix} ${value}`);
        });
      }
      
      console.log('');
    });
  });
  
  // Summary
  console.log('\n' + '═'.repeat(50));
  console.log(`Total: ${records.length} record${records.length === 1 ? '' : 's'} across ${Object.keys(recordsByType).length} type${Object.keys(recordsByType).length === 1 ? '' : 's'}`);
  
  // Show nameservers from domain info
  if (domainInfo.nameservers && domainInfo.nameservers.length > 0) {
    console.log('\nNameservers:');
    domainInfo.nameservers.forEach(ns => {
      console.log(`  • ${ns}`);
    });
  }
  
} catch (error) {
  console.log('❌ Error:', error.message);
  
  if (error.statusCode === 401 || error.statusCode === 403) {
    console.log('\n💡 Authentication error. Run: node test-auth.js');
  } else if (error.statusCode === 404) {
    console.log('\n💡 Domain not found. Check spelling or run: node list-domains.js');
  }
  
  process.exit(1);
}

/**
 * Format TTL value in human-readable form
 */
function formatTTL(seconds) {
  if (seconds < 60) return `${seconds}s`;
  if (seconds < 3600) return `${Math.floor(seconds / 60)}m (${seconds}s)`;
  if (seconds < 86400) return `${Math.floor(seconds / 3600)}h (${seconds}s)`;
  return `${Math.floor(seconds / 86400)}d (${seconds}s)`;
}
```

### scripts/list-domains.js

```javascript
#!/usr/bin/env node

/**
 * List Domains
 * Shows all domains in your Gandi account
 */

import { listDomains } from './gandi-api.js';

console.log('🌐 Listing your Gandi domains...\n');

try {
  const domains = await listDomains();
  
  if (!domains || domains.length === 0) {
    console.log('No domains found in your account.');
    console.log('\nYou can register domains at: https://www.gandi.net');
    process.exit(0);
  }
  
  console.log(`Found ${domains.length} domain${domains.length === 1 ? '' : 's'}:\n`);
  
  domains.forEach((domain, index) => {
    console.log(`${index + 1}. ${domain.fqdn}`);
    
    if (domain.fqdn_unicode !== domain.fqdn) {
      console.log(`   Unicode: ${domain.fqdn_unicode}`);
    }
    
    // Status
    if (domain.status && domain.status.length > 0) {
      console.log(`   Status: ${domain.status.join(', ')}`);
    }
    
    // Expiration
    if (domain.dates && domain.dates.registry_ends_at) {
      const expiresAt = new Date(domain.dates.registry_ends_at);
      const now = new Date();
      const daysUntilExpiry = Math.ceil((expiresAt - now) / (1000 * 60 * 60 * 24));
      
      console.log(`   Expires: ${expiresAt.toDateString()} (${daysUntilExpiry} days)`);
      
      if (daysUntilExpiry < 30) {
        console.log(`   ⚠️  Expires soon!`);
      }
    }
    
    // Auto-renewal (can be boolean or object depending on API response)
    if (domain.autorenew !== undefined) {
      const enabled = typeof domain.autorenew === 'boolean' 
        ? domain.autorenew 
        : domain.autorenew.enabled;
      const status = enabled ? '✅ Enabled' : '❌ Disabled';
      console.log(`   Auto-renew: ${status}`);
    }
    
    // Services
    if (domain.services && domain.services.length > 0) {
      const serviceNames = domain.services
        .map(s => {
          if (s === 'gandilivedns') return 'LiveDNS';
          if (s === 'mailboxv2') return 'Email';
          return s;
        })
        .join(', ');
      console.log(`   Services: ${serviceNames}`);
    }
    
    // Organization
    if (domain.sharing_space && domain.sharing_space.name) {
      console.log(`   Organization: ${domain.sharing_space.name}`);
    }
    
    console.log('');
  });
  
  // Summary
  const expiringSoon = domains.filter(d => {
    if (!d.dates || !d.dates.registry_ends_at) return false;
    const expiresAt = new Date(d.dates.registry_ends_at);
    const now = new Date();
    const days = Math.ceil((expiresAt - now) / (1000 * 60 * 60 * 24));
    return days < 30;
  });
  
  if (expiringSoon.length > 0) {
    console.log(`⚠️  ${expiringSoon.length} domain${expiringSoon.length === 1 ? '' : 's'} expiring within 30 days!`);
  }
  
  const withoutAutorenew = domains.filter(d => {
    if (d.autorenew === undefined) return true; // No autorenew data = disabled
    const enabled = typeof d.autorenew === 'boolean' 
      ? d.autorenew 
      : d.autorenew.enabled;
    return !enabled;
  });
  if (withoutAutorenew.length > 0) {
    console.log(`💡 ${withoutAutorenew.length} domain${withoutAutorenew.length === 1 ? '' : 's'} without auto-renewal`);
  }
  
} catch (error) {
  console.log('❌ Error:', error.message);
  
  if (error.statusCode === 401 || error.statusCode === 403) {
    console.log('\n💡 Authentication error. Run: node test-auth.js');
  }
  
  process.exit(1);
}
```

### scripts/list-email-forwards.js

```javascript
#!/usr/bin/env node

/**
 * List email forwards for a domain
 * Usage: node list-email-forwards.js <domain>
 */

import { listEmailForwards, sanitizeDomain } from './gandi-api.js';

const [,, rawDomain] = process.argv;

if (!rawDomain) {
  console.error('❌ Usage: node list-email-forwards.js <domain>');
  console.error('');
  console.error('Example:');
  console.error('  node list-email-forwards.js example.com');
  process.exit(1);
}

// Sanitize domain input for security
let domain;
try {
  domain = sanitizeDomain(rawDomain);
} catch (error) {
  console.error(`❌ Invalid domain: ${error.message}`);
  process.exit(1);
}

async function main() {
  try {
    console.log(`📧 Fetching email forwards for ${domain}...`);
    console.log('');
    
    const forwards = await listEmailForwards(domain);
    
    if (!forwards || forwards.length === 0) {
      console.log('ℹ️  No email forwards configured for this domain.');
      console.log('');
      console.log('💡 Create an email forward with:');
      console.log(`   node add-email-forward.js ${domain} hello you@example.com`);
      console.log('');
      console.log('💡 Create catch-all forward:');
      console.log(`   node add-email-forward.js ${domain} @ catchall@example.com`);
      return;
    }
    
    console.log(`Found ${forwards.length} email forward(s):\n`);
    
    forwards.forEach((forward, index) => {
      const source = forward.source === '@' ? '@ (catch-all)' : forward.source;
      
      console.log(`${index + 1}. ${source}@${domain}`);
      console.log(`   Forwards to:`);
      forward.destinations.forEach(dest => {
        console.log(`   → ${dest}`);
      });
      console.log('');
    });
    
    console.log('──────────────────────────────────────────────────');
    console.log(`Total: ${forwards.length} forward(s)`);
    console.log('');
    console.log('💡 To add a forward:');
    console.log(`   node add-email-forward.js ${domain} <mailbox> <destination>`);
    console.log('');
    console.log('💡 To delete a forward:');
    console.log(`   node delete-email-forward.js ${domain} <mailbox>`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has Email read access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} not found or email service not enabled.`);
      console.error('   Enable Gandi Mail service in your domain settings.');
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/list-snapshots.js

```javascript
#!/usr/bin/env node

/**
 * List DNS zone snapshots
 * Usage: node list-snapshots.js <domain>
 */

import { listSnapshots, sanitizeDomain } from './gandi-api.js';

const [,, rawDomain] = process.argv;

if (!rawDomain) {
  console.error('❌ Usage: node list-snapshots.js <domain>');
  console.error('');
  console.error('Example:');
  console.error('  node list-snapshots.js example.com');
  process.exit(1);
}

// Sanitize domain input for security
let domain;
try {
  domain = sanitizeDomain(rawDomain);
} catch (error) {
  console.error(`❌ Invalid domain: ${error.message}`);
  process.exit(1);
}

async function main() {
  try {
    console.log(`📸 Fetching snapshots for ${domain}...`);
    console.log('');
    
    const snapshots = await listSnapshots(domain);
    
    if (!snapshots || snapshots.length === 0) {
      console.log('ℹ️  No snapshots found for this domain.');
      console.log('');
      console.log('💡 Create a snapshot with:');
      console.log(`   node create-snapshot.js ${domain} "Snapshot name"`);
      return;
    }
    
    console.log(`Found ${snapshots.length} snapshot(s):\n`);
    
    snapshots.forEach((snapshot, index) => {
      const createdDate = new Date(snapshot.created_at);
      const isAutomatic = snapshot.automatic ? ' (automatic)' : '';
      
      console.log(`${index + 1}. ${snapshot.name}${isAutomatic}`);
      console.log(`   ID: ${snapshot.uuid || snapshot.id}`);
      console.log(`   Created: ${createdDate.toLocaleString()}`);
      console.log(`   Records: ${snapshot.zone_data?.length || 'unknown'}`);
      console.log('');
    });
    
    console.log('💡 To restore a snapshot:');
    console.log(`   node restore-snapshot.js ${domain} <snapshot-id>`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has LiveDNS read access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} not found or not using Gandi LiveDNS.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/manage-profiles.js

```javascript
#!/usr/bin/env node

/**
 * Manage Gandi organization profiles
 * 
 * Usage:
 *   node manage-profiles.js <action> [options]
 * 
 * Actions:
 *   list                          - List all profiles
 *   add <name> <token>            - Add a new profile
 *   remove <name>                 - Remove a profile
 *   default <name>                - Set default profile
 *   show <name>                   - Show profile details
 *   migrate                       - Migrate legacy token to profile
 * 
 * Examples:
 *   node manage-profiles.js list
 *   node manage-profiles.js add personal YOUR_TOKEN
 *   node manage-profiles.js add work YOUR_TOKEN --set-default
 *   node manage-profiles.js default personal
 *   node manage-profiles.js remove old-profile
 */

import {
  listProfiles,
  addProfile,
  removeProfile,
  setDefaultProfile,
  getProfile,
  migrateLegacyToken
} from './profile-manager.js';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node manage-profiles.js <action> [options]');
  console.error('');
  console.error('Actions:');
  console.error('  list                          - List all profiles');
  console.error('  add <name> <token>            - Add a new profile');
  console.error('  remove <name>                 - Remove a profile');
  console.error('  default <name>                - Set default profile');
  console.error('  show <name>                   - Show profile details');
  console.error('  migrate                       - Migrate legacy token');
  console.error('');
  console.error('Examples:');
  console.error('  node manage-profiles.js list');
  console.error('  node manage-profiles.js add personal YOUR_TOKEN');
  console.error('  node manage-profiles.js add work YOUR_TOKEN --set-default');
  console.error('  node manage-profiles.js default personal');
  console.error('  node manage-profiles.js show personal');
  process.exit(1);
}

const action = args[0];

// List profiles
async function listAction() {
  console.log('📋 Gandi Organization Profiles');
  console.log('');
  
  const { profiles, default: defaultProfile } = listProfiles();
  
  if (Object.keys(profiles).length === 0) {
    console.log('No profiles configured.');
    console.log('');
    console.log('💡 To add a profile:');
    console.log('   node manage-profiles.js add <name> <token>');
    console.log('');
    console.log('📝 Get your Personal Access Token at:');
    console.log('   https://admin.gandi.net/organizations/account/pat');
    return;
  }
  
  Object.entries(profiles).forEach(([name, profile]) => {
    const isDefault = name === defaultProfile;
    console.log(`${isDefault ? '✅' : '  '} ${name}`);
    console.log(`   Organization: ${profile.org_name} (${profile.org_type})`);
    console.log(`   ID: ${profile.org_id}`);
    console.log(`   Token: ${profile.token_file}`);
    console.log('');
  });
  
  if (defaultProfile) {
    console.log(`Default profile: ${defaultProfile} ✅`);
  } else {
    console.log('⚠️  No default profile set');
  }
  
  console.log('');
  console.log('💡 To use a specific profile:');
  console.log('   Use --profile <name> flag with any command');
  console.log('   Example: node list-domains.js --profile work');
}

// Add profile
async function addAction(name, token, setDefault = false) {
  if (!name || !token) {
    console.error('❌ Usage: node manage-profiles.js add <name> <token>');
    process.exit(1);
  }
  
  console.log(`📝 Adding profile "${name}"...`);
  console.log('');
  
  try {
    const profile = await addProfile(name, token, { setDefault });
    
    console.log('✅ Profile added successfully!');
    console.log('');
    console.log(`   Name: ${name}`);
    console.log(`   Organization: ${profile.org_name}`);
    console.log(`   Type: ${profile.org_type}`);
    console.log(`   ID: ${profile.org_id}`);
    
    if (setDefault) {
      console.log('   ✅ Set as default profile');
    }
    
    console.log('');
    console.log('💡 To use this profile:');
    console.log(`   node list-domains.js --profile ${name}`);
    console.log('');
    console.log('💡 To set as default:');
    console.log(`   node manage-profiles.js default ${name}`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

// Remove profile
async function removeAction(name) {
  if (!name) {
    console.error('❌ Usage: node manage-profiles.js remove <name>');
    process.exit(1);
  }
  
  console.log(`🗑️  Removing profile "${name}"...`);
  console.log('');
  
  try {
    removeProfile(name);
    
    console.log('✅ Profile removed successfully!');
    console.log('');
    console.log('📋 To see remaining profiles:');
    console.log('   node manage-profiles.js list');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

// Set default profile
async function defaultAction(name) {
  if (!name) {
    console.error('❌ Usage: node manage-profiles.js default <name>');
    process.exit(1);
  }
  
  console.log(`⚙️  Setting default profile to "${name}"...`);
  console.log('');
  
  try {
    setDefaultProfile(name);
    
    console.log('✅ Default profile updated!');
    console.log('');
    console.log(`   All commands will now use the "${name}" profile by default`);
    console.log('   unless you specify --profile <other-name>');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

// Show profile details
async function showAction(name) {
  if (!name) {
    console.error('❌ Usage: node manage-profiles.js show <name>');
    process.exit(1);
  }
  
  try {
    const profile = getProfile(name);
    const { default: defaultProfile } = listProfiles();
    
    console.log(`📋 Profile: ${name}`);
    console.log('');
    console.log(`   Organization: ${profile.org_name}`);
    console.log(`   Type: ${profile.org_type}`);
    console.log(`   ID: ${profile.org_id}`);
    console.log(`   Token File: ${profile.token_file}`);
    
    if (name === defaultProfile) {
      console.log(`   Status: ✅ Default profile`);
    }
    
    console.log('');
    console.log('💡 To use this profile:');
    console.log(`   node list-domains.js --profile ${name}`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

// Migrate legacy token
async function migrateAction() {
  console.log('📦 Checking for legacy token...');
  console.log('');
  
  try {
    const result = await migrateLegacyToken();
    
    if (!result) {
      console.log('ℹ️  No legacy token found or profiles already exist.');
      console.log('');
      console.log('💡 To add a profile manually:');
      console.log('   node manage-profiles.js add <name> <token>');
    }
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

// Main function
async function main() {
  try {
    switch (action.toLowerCase()) {
      case 'list':
        await listAction();
        break;
        
      case 'add':
        const name = args[1];
        const token = args[2];
        const setDefault = args.includes('--set-default');
        await addAction(name, token, setDefault);
        break;
        
      case 'remove':
      case 'delete':
        await removeAction(args[1]);
        break;
        
      case 'default':
      case 'set-default':
        await defaultAction(args[1]);
        break;
        
      case 'show':
      case 'info':
        await showAction(args[1]);
        break;
        
      case 'migrate':
        await migrateAction();
        break;
        
      default:
        console.error(`❌ Unknown action: ${action}`);
        console.error('Valid actions: list, add, remove, default, show, migrate');
        process.exit(1);
    }
    
  } catch (error) {
    console.error('❌ Unexpected error:', error.message);
    process.exit(1);
  }
}

main();
```

### scripts/manage-snapshots.js

```javascript
#!/usr/bin/env node

/**
 * Manage DNS zone snapshots
 * 
 * Usage:
 *   node manage-snapshots.js <domain> list
 *   node manage-snapshots.js <domain> create <name>
 *   node manage-snapshots.js <domain> restore <snapshot-id> [--confirm]
 * 
 * Examples:
 *   node manage-snapshots.js example.com list
 *   node manage-snapshots.js example.com create "Before DNS migration"
 *   node manage-snapshots.js example.com restore abc123 --confirm
 */

import {
  listSnapshots,
  createSnapshot,
  restoreSnapshot,
  listDnsRecords
} from './gandi-api.js';
import readline from 'readline';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 2) {
  console.error('Usage: node manage-snapshots.js <domain> <action> [options]');
  console.error('');
  console.error('Actions:');
  console.error('  list                    - List all snapshots');
  console.error('  create <name>           - Create a new snapshot');
  console.error('  restore <id> [--confirm] - Restore from snapshot');
  console.error('');
  console.error('Examples:');
  console.error('  node manage-snapshots.js example.com list');
  console.error('  node manage-snapshots.js example.com create "Before migration"');
  console.error('  node manage-snapshots.js example.com restore abc123 --confirm');
  process.exit(1);
}

const domain = args[0];
const action = args[1];

// Prompt for confirmation
function confirm(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question(message, (answer) => {
      rl.close();
      resolve(answer.toLowerCase().startsWith('y'));
    });
  });
}

// List snapshots
async function listAction() {
  console.log(`📸 Snapshots for ${domain}`);
  console.log('');
  
  try {
    const snapshots = await listSnapshots(domain);
    
    if (!snapshots || snapshots.length === 0) {
      console.log('No snapshots found.');
      console.log('');
      console.log('💡 Create a snapshot with:');
      console.log(`   node manage-snapshots.js ${domain} create "My snapshot"`);
      return;
    }
    
    console.log(`Found ${snapshots.length} snapshot(s):`);
    console.log('');
    
    snapshots.forEach((snapshot, index) => {
      console.log(`${index + 1}. ${snapshot.name || 'Unnamed snapshot'}`);
      console.log(`   ID: ${snapshot.id || snapshot.uuid}`);
      if (snapshot.created_at) {
        const date = new Date(snapshot.created_at);
        console.log(`   Created: ${date.toLocaleString()}`);
      }
      if (snapshot.automatic !== undefined) {
        console.log(`   Type: ${snapshot.automatic ? 'Automatic' : 'Manual'}`);
      }
      console.log('');
    });
    
    console.log('💡 To restore a snapshot:');
    console.log(`   node manage-snapshots.js ${domain} restore <snapshot-id> --confirm`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    if (error.statusCode === 404) {
      console.error('Domain not found or not using Gandi LiveDNS.');
    }
    process.exit(1);
  }
}

// Create snapshot
async function createAction(name) {
  if (!name) {
    console.error('❌ Error: Snapshot name required');
    console.error('Usage: node manage-snapshots.js <domain> create <name>');
    process.exit(1);
  }
  
  console.log(`📸 Creating snapshot for ${domain}`);
  console.log(`   Name: ${name}`);
  console.log('');
  
  try {
    const snapshot = await createSnapshot(domain, name);
    console.log('✅ Snapshot created successfully!');
    console.log(`   ID: ${snapshot.id || snapshot.uuid || 'N/A'}`);
    console.log('');
    console.log('💡 To restore this snapshot later:');
    console.log(`   node manage-snapshots.js ${domain} restore ${snapshot.id || snapshot.uuid} --confirm`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    if (error.statusCode === 403) {
      console.error('Permission denied. Ensure your API token has LiveDNS: write scope.');
    } else if (error.statusCode === 404) {
      console.error('Domain not found or not using Gandi LiveDNS.');
    }
    process.exit(1);
  }
}

// Restore snapshot
async function restoreAction(snapshotId, autoConfirm) {
  if (!snapshotId) {
    console.error('❌ Error: Snapshot ID required');
    console.error('Usage: node manage-snapshots.js <domain> restore <snapshot-id> [--confirm]');
    console.error('');
    console.error('💡 List available snapshots:');
    console.error(`   node manage-snapshots.js ${domain} list`);
    process.exit(1);
  }
  
  console.log(`🔄 Restoring ${domain} from snapshot`);
  console.log(`   Snapshot ID: ${snapshotId}`);
  console.log('');
  
  try {
    // Show current DNS records
    console.log('📋 Current DNS records will be replaced...');
    const currentRecords = await listDnsRecords(domain);
    console.log(`   Currently: ${currentRecords.length} record(s)`);
    console.log('');
    
    // Warn about replacement
    console.log('⚠️  WARNING: This will REPLACE all current DNS records!');
    console.log('All changes made after the snapshot was created will be lost.');
    console.log('');
    
    // Confirm restore
    if (!autoConfirm) {
      const confirmed = await confirm('Are you sure you want to restore this snapshot? (yes/no): ');
      
      if (!confirmed) {
        console.log('❌ Restore cancelled.');
        process.exit(0);
      }
      console.log('');
    }
    
    // Restore the snapshot
    console.log('🔄 Restoring...');
    await restoreSnapshot(domain, snapshotId);
    
    console.log('✅ Snapshot restored successfully!');
    console.log('');
    console.log('⏱️  DNS Propagation:');
    console.log('   - Gandi nameservers: immediate');
    console.log('   - Local cache: ~5 minutes');
    console.log('   - Global: 24-48 hours (worst case)');
    console.log('');
    console.log('🔍 Verify your DNS records:');
    console.log(`   node list-dns.js ${domain}`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    if (error.statusCode === 403) {
      console.error('Permission denied. Ensure your API token has LiveDNS: write scope.');
    } else if (error.statusCode === 404) {
      console.error('Snapshot or domain not found.');
    }
    process.exit(1);
  }
}

// Main function
async function main() {
  try {
    switch (action) {
      case 'list':
        await listAction();
        break;
        
      case 'create':
        const name = args.slice(2).join(' ');
        await createAction(name);
        break;
        
      case 'restore':
        const snapshotId = args[2];
        const autoConfirm = args.includes('--confirm');
        await restoreAction(snapshotId, autoConfirm);
        break;
        
      default:
        console.error(`❌ Unknown action: ${action}`);
        console.error('Valid actions: list, create, restore');
        process.exit(1);
    }
    
  } catch (error) {
    console.error('❌ Unexpected error:', error.message);
    process.exit(1);
  }
}

main();
```

### scripts/package.json

```json
{
  "name": "gandi-skill-scripts",
  "version": "0.1.0",
  "description": "Helper scripts for Gandi API integration",
  "type": "module",
  "scripts": {
    "test": "node test-auth.js"
  },
  "dependencies": {}
}
```

### scripts/profile-manager.js

```javascript
#!/usr/bin/env node

/**
 * Profile Manager for Multi-Organization Support
 * Manages multiple Gandi organization profiles with separate tokens
 */

import fs from 'fs';
import path from 'path';
import { gandiApi } from './gandi-api.js';

const CONFIG_DIR = path.join(process.env.HOME, '.config', 'gandi');
const PROFILES_FILE = path.join(CONFIG_DIR, 'profiles.json');
const TOKENS_DIR = path.join(CONFIG_DIR, 'tokens');
const LEGACY_TOKEN_FILE = path.join(CONFIG_DIR, 'api_token');

/**
 * Ensure config directories exist
 */
function ensureConfigDirs() {
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
  if (!fs.existsSync(TOKENS_DIR)) {
    fs.mkdirSync(TOKENS_DIR, { recursive: true, mode: 0o700 });
  }
}

/**
 * Load profiles configuration
 */
export function loadProfiles() {
  ensureConfigDirs();
  
  if (!fs.existsSync(PROFILES_FILE)) {
    return {
      profiles: {},
      default_profile: null
    };
  }
  
  try {
    const data = fs.readFileSync(PROFILES_FILE, 'utf8');
    return JSON.parse(data);
  } catch (error) {
    throw new Error(`Failed to load profiles: ${error.message}`);
  }
}

/**
 * Save profiles configuration
 */
export function saveProfiles(config) {
  ensureConfigDirs();
  
  try {
    fs.writeFileSync(PROFILES_FILE, JSON.stringify(config, null, 2), { mode: 0o600 });
  } catch (error) {
    throw new Error(`Failed to save profiles: ${error.message}`);
  }
}

/**
 * Get profile by name
 */
export function getProfile(name) {
  const config = loadProfiles();
  
  if (!name) {
    name = config.default_profile;
  }
  
  if (!name) {
    throw new Error('No profile specified and no default profile set');
  }
  
  const profile = config.profiles[name];
  
  if (!profile) {
    throw new Error(`Profile '${name}' not found`);
  }
  
  return profile;
}

/**
 * Read token for a profile
 */
export function readProfileToken(profileName) {
  const profile = getProfile(profileName);
  const tokenPath = path.join(CONFIG_DIR, profile.token_file);
  
  if (!fs.existsSync(tokenPath)) {
    throw new Error(`Token file not found for profile '${profileName}': ${tokenPath}`);
  }
  
  try {
    const token = fs.readFileSync(tokenPath, 'utf8').trim();
    
    if (!token) {
      throw new Error(`Token file is empty for profile '${profileName}'`);
    }
    
    return token;
  } catch (error) {
    throw new Error(`Failed to read token for profile '${profileName}': ${error.message}`);
  }
}

/**
 * List all profiles
 */
export function listProfiles() {
  const config = loadProfiles();
  return {
    profiles: config.profiles,
    default: config.default_profile
  };
}

/**
 * Add a new profile
 */
export async function addProfile(name, token, options = {}) {
  ensureConfigDirs();
  
  const config = loadProfiles();
  
  // Check if profile already exists
  if (config.profiles[name]) {
    throw new Error(`Profile '${name}' already exists`);
  }
  
  // Save token to file
  const tokenFile = `tokens/${name}.token`;
  const tokenPath = path.join(CONFIG_DIR, tokenFile);
  fs.writeFileSync(tokenPath, token, { mode: 0o600 });
  
  // Fetch organization info
  let orgInfo;
  try {
    // Temporarily use this token to fetch org info
    const result = await gandiApi('/v5/organization/organizations', 'GET', null, {}, token);
    orgInfo = result.data[0]; // Use first org
  } catch (error) {
    // Clean up token file on error
    fs.unlinkSync(tokenPath);
    throw new Error(`Failed to fetch organization info: ${error.message}`);
  }
  
  // Create profile
  config.profiles[name] = {
    token_file: tokenFile,
    org_id: orgInfo.id,
    org_name: orgInfo.name || orgInfo.id,
    org_type: orgInfo.type || 'unknown'
  };
  
  // Set as default if it's the first profile or explicitly requested
  if (Object.keys(config.profiles).length === 1 || options.setDefault) {
    config.default_profile = name;
  }
  
  saveProfiles(config);
  
  return config.profiles[name];
}

/**
 * Remove a profile
 */
export function removeProfile(name) {
  const config = loadProfiles();
  
  if (!config.profiles[name]) {
    throw new Error(`Profile '${name}' not found`);
  }
  
  // Delete token file
  const tokenPath = path.join(CONFIG_DIR, config.profiles[name].token_file);
  if (fs.existsSync(tokenPath)) {
    fs.unlinkSync(tokenPath);
  }
  
  // Remove profile
  delete config.profiles[name];
  
  // Update default if needed
  if (config.default_profile === name) {
    const remaining = Object.keys(config.profiles);
    config.default_profile = remaining.length > 0 ? remaining[0] : null;
  }
  
  saveProfiles(config);
}

/**
 * Set default profile
 */
export function setDefaultProfile(name) {
  const config = loadProfiles();
  
  if (!config.profiles[name]) {
    throw new Error(`Profile '${name}' not found`);
  }
  
  config.default_profile = name;
  saveProfiles(config);
}

/**
 * Migrate legacy single token to profile
 */
export async function migrateLegacyToken() {
  if (!fs.existsSync(LEGACY_TOKEN_FILE)) {
    return null;
  }
  
  const config = loadProfiles();
  
  // Don't migrate if profiles already exist
  if (Object.keys(config.profiles).length > 0) {
    return null;
  }
  
  console.log('📦 Migrating legacy token to profile system...');
  
  try {
    const token = fs.readFileSync(LEGACY_TOKEN_FILE, 'utf8').trim();
    
    // Create default profile
    await addProfile('default', token, { setDefault: true });
    
    // Rename legacy file as backup
    fs.renameSync(LEGACY_TOKEN_FILE, `${LEGACY_TOKEN_FILE}.backup`);
    
    console.log('✅ Migration complete! Legacy token backed up.');
    console.log('   Profile "default" created.');
    console.log('');
    
    return 'default';
  } catch (error) {
    console.error(`⚠️  Migration failed: ${error.message}`);
    return null;
  }
}

// Update gandiApi to support token override
export function gandiApiWithToken(endpoint, method, data, queryParams, token) {
  return gandiApi(endpoint, method, data, queryParams, token);
}
```

### scripts/register-domain.js

```javascript
#!/usr/bin/env node

/**
 * Register a new domain via Gandi Domain API
 * 
 * ⚠️  WARNING: Domain registration costs real money and is NON-REFUNDABLE!
 * 
 * Usage:
 *   node register-domain.js <domain> [options]
 * 
 * Options:
 *   --years <n>              Registration duration (1-10 years, default: 1)
 *   --contact <file>         JSON file with contact info (optional if setup-contact.js run)
 *   --auto-renew             Enable auto-renewal
 *   --purge-contact          Delete saved contact after registration (privacy option)
 *   --dry-run                Check availability and show cost without registering
 * 
 * Examples:
 *   node register-domain.js example.com --dry-run
 *   node register-domain.js example.com --years 1 --auto-renew  (uses saved contact)
 *   node register-domain.js example.com --years 2 --contact owner.json  (custom contact)
 *   node register-domain.js example.com --years 1 --purge-contact  (delete contact after)
 * 
 * Setup:
 *   node setup-contact.js    Save contact info for reuse (run once)
 *   node delete-contact.js   Delete saved contact manually
 */

import {
  checkAvailability,
  registerDomain,
  validateContact,
  setAutoRenewal,
  loadSavedContact
} from './gandi-api.js';
import fs from 'fs';
import path from 'path';
import os from 'os';
import readline from 'readline';

const CONTACT_FILE = path.join(os.homedir(), '.config', 'gandi', 'contact.json');

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node register-domain.js <domain> [options]');
  console.error('');
  console.error('Options:');
  console.error('  --years <n>              Registration duration (1-10 years, default: 1)');
  console.error('  --contact <file>         JSON file with contact info (optional if setup-contact.js run)');
  console.error('  --auto-renew             Enable auto-renewal');
  console.error('  --purge-contact          Delete saved contact after registration (privacy option)');
  console.error('  --dry-run                Check and show cost without registering');
  console.error('');
  console.error('⚠️  WARNING: Domain registration costs real money and is NON-REFUNDABLE!');
  console.error('');
  console.error('Examples:');
  console.error('  node register-domain.js example.com --dry-run');
  console.error('  node register-domain.js example.com --years 1 --auto-renew  (uses saved contact)');
  console.error('  node register-domain.js example.com --years 2 --contact owner.json  (custom)');
  console.error('  node register-domain.js example.com --years 1 --purge-contact  (delete after)');
  console.error('');
  console.error('Setup (run once):');
  console.error('  node setup-contact.js    Save contact info for reuse');
  console.error('  node delete-contact.js   Delete saved contact manually');
  console.error('');
  console.error('Contact JSON format (if not using setup-contact.js):');
  console.error('  {');
  console.error('    "given": "John",');
  console.error('    "family": "Doe",');
  console.error('    "email": "john@example.com",');
  console.error('    "streetaddr": "123 Main St",');
  console.error('    "city": "Paris",');
  console.error('    "state": "US-CA",');
  console.error('    "zip": "75001",');
  console.error('    "country": "US",');
  console.error('    "phone": "+1.5551234567",');
  console.error('    "type": "individual"');
  console.error('  }');
  process.exit(1);
}

const domain = args[0];
let years = 1;
let contactFile = null;
let autoRenew = false;
let dryRun = false;
let purgeContact = false;

// Parse options
for (let i = 1; i < args.length; i++) {
  if (args[i] === '--years' && args[i + 1]) {
    years = parseInt(args[i + 1], 10);
    i++;
  } else if (args[i] === '--contact' && args[i + 1]) {
    contactFile = args[i + 1];
    i++;
  } else if (args[i] === '--auto-renew') {
    autoRenew = true;
  } else if (args[i] === '--dry-run') {
    dryRun = true;
  } else if (args[i] === '--purge-contact') {
    purgeContact = true;
  }
}

// Validate years
if (isNaN(years) || years < 1 || years > 10) {
  console.error('❌ Error: Years must be between 1 and 10');
  process.exit(1);
}

// Prompt for confirmation
function confirm(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question(message, (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'yes');
    });
  });
}

// Main function
async function main() {
  try {
    console.log('🔍 Checking domain availability...');
    console.log('');
    
    // Check availability
    const availability = await checkAvailability([domain]);
    const domainInfo = availability.products?.[0];
    
    if (!domainInfo) {
      console.error('❌ Error: Could not retrieve domain information');
      process.exit(1);
    }
    
    // Check if available
    if (domainInfo.status !== 'available') {
      console.error(`❌ Domain ${domain} is NOT available for registration`);
      console.error(`   Status: ${domainInfo.status}`);
      
      if (domainInfo.status === 'unavailable') {
        console.error('   This domain is already registered.');
      } else if (domainInfo.status === 'pending') {
        console.error('   This domain has a pending registration.');
      }
      
      process.exit(1);
    }
    
    console.log(`✅ ${domain} is AVAILABLE!`);
    console.log('');
    
    // Show pricing
    const prices = domainInfo.prices || [];
    const yearPrice = prices.find(p => p.duration_unit === 'y' && p.min_duration === years);
    const price1Year = prices.find(p => p.duration_unit === 'y' && p.min_duration === 1);
    
    if (!yearPrice && !price1Year) {
      console.error('❌ Error: Pricing information not available');
      process.exit(1);
    }
    
    const registrationPrice = yearPrice || price1Year;
    const pricePerYear = registrationPrice.price_after_taxes;
    const currency = registrationPrice.currency;
    const totalCost = years * pricePerYear;
    
    console.log('💰 Pricing:');
    console.log(`   ${years} year(s): ${totalCost.toFixed(2)} ${currency}`);
    if (years > 1) {
      console.log(`   (${pricePerYear.toFixed(2)} ${currency} per year)`);
    }
    console.log('');
    
    if (domainInfo.discount) {
      console.log(`   💡 Discount applied: ${domainInfo.discount.message}`);
      console.log('');
    }
    
    // If dry-run, stop here
    if (dryRun) {
      console.log('🏁 Dry run complete. No registration performed.');
      console.log('');
      console.log('💡 To register this domain, run without --dry-run and provide contact info:');
      console.log(`   node register-domain.js ${domain} --years ${years} --contact owner.json`);
      return;
    }
    
    // Load and validate contact information
    let contact;
    
    if (contactFile) {
      // Load from specified file
      try {
        const contactData = fs.readFileSync(contactFile, 'utf8');
        contact = JSON.parse(contactData);
      } catch (err) {
        console.error(`❌ Error reading contact file: ${err.message}`);
        process.exit(1);
      }
    } else {
      // Try to load saved contact
      contact = loadSavedContact();
      
      if (!contact) {
        console.error('❌ Error: No contact information found');
        console.error('');
        console.error('Option 1: Setup default contact (recommended)');
        console.error('   node setup-contact.js');
        console.error('');
        console.error('Option 2: Provide contact file for this registration');
        console.error(`   node register-domain.js ${domain} --contact owner.json`);
        console.error('');
        console.error('Contact JSON format:');
        console.error('   {"given":"John","family":"Doe","email":"john@example.com",...}');
        process.exit(1);
      }
      
      console.log('📋 Using saved contact information');
      console.log('');
    }
    
    // Validate contact
    const validation = validateContact(contact);
    if (!validation.valid) {
      console.error('❌ Invalid contact information:');
      validation.errors.forEach(err => console.error(`   - ${err}`));
      console.error('');
      console.error('Required fields:');
      console.error('  given, family, email, streetaddr, city, zip, country, phone, type');
      process.exit(1);
    }
    
    console.log('📋 Contact Information:');
    console.log(`   Name: ${contact.given} ${contact.family}`);
    console.log(`   Email: ${contact.email}`);
    console.log(`   Address: ${contact.streetaddr}, ${contact.city}, ${contact.zip}`);
    console.log(`   Country: ${contact.country}`);
    console.log(`   Phone: ${contact.phone}`);
    console.log(`   Type: ${contact.type}`);
    if (contact.orgname) {
      console.log(`   Organization: ${contact.orgname}`);
    }
    console.log('');
    
    // Show registration summary
    console.log('═══════════════════════════════════════════════════════');
    console.log('                 REGISTRATION SUMMARY');
    console.log('═══════════════════════════════════════════════════════');
    console.log(`   Domain: ${domain}`);
    console.log(`   Duration: ${years} year(s)`);
    console.log(`   Auto-renewal: ${autoRenew ? 'ENABLED' : 'DISABLED'}`);
    console.log(`   TOTAL COST: ${totalCost.toFixed(2)} ${currency}`);
    console.log('═══════════════════════════════════════════════════════');
    console.log('');
    console.log('⚠️  WARNING: DOMAIN REGISTRATION IS NON-REFUNDABLE!');
    console.log('⚠️  You will be charged immediately.');
    console.log('⚠️  This action cannot be undone.');
    console.log('');
    
    // Require explicit "yes" confirmation
    const confirmed = await confirm('Type "yes" to confirm registration: ');
    
    if (!confirmed) {
      console.log('❌ Registration cancelled.');
      process.exit(0);
    }
    
    console.log('');
    console.log('⏳ Registering domain...');
    console.log('');
    
    // Register the domain
    const result = await registerDomain(domain, years, contact);
    
    console.log('✅ Domain registration initiated successfully!');
    console.log('');
    
    if (result.id) {
      console.log(`   Operation ID: ${result.id}`);
    }
    
    if (result.message) {
      console.log(`   Message: ${result.message}`);
    }
    
    console.log('');
    console.log('📧 You should receive a confirmation email shortly.');
    console.log('');
    
    // Set auto-renewal if requested
    if (autoRenew) {
      console.log('⚙️  Enabling auto-renewal...');
      try {
        await setAutoRenewal(domain, true, 1);
        console.log('✅ Auto-renewal enabled');
      } catch (err) {
        console.warn('⚠️  Could not enable auto-renewal:', err.message);
        console.warn('   You can enable it later using configure-autorenew.js');
      }
      console.log('');
    }
    
    // Purge contact if requested or preferred
    const shouldPurge = purgeContact || (contact._purgeAfterUse === true);
    if (shouldPurge && !contactFile) {
      // Only purge if using saved contact (not custom contact file)
      try {
        if (fs.existsSync(CONTACT_FILE)) {
          fs.unlinkSync(CONTACT_FILE);
          console.log('🗑️  Contact information deleted (privacy preference)');
          console.log('');
        }
      } catch (err) {
        console.warn('⚠️  Could not delete contact file:', err.message);
        console.log('');
      }
    }
    
    console.log('🎉 Registration complete!');
    console.log('');
    console.log('📝 Next steps:');
    console.log('   1. Wait for confirmation email');
    console.log('   2. Configure DNS records if needed');
    console.log(`   3. Check domain status: node list-domains.js`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Ensure your API token has Domain: write scope.');
      console.error('Create a new token at: https://admin.gandi.net/organizations/account/pat');
    } else if (error.statusCode === 402) {
      console.error('');
      console.error('Payment failed. Check your Gandi account balance or payment method.');
    } else if (error.statusCode === 409) {
      console.error('');
      console.error('Domain is no longer available. It may have been registered by someone else.');
    } else if (error.statusCode === 422) {
      console.error('');
      console.error('Validation failed. Check contact information and TLD requirements.');
      if (error.response) {
        console.error('Details:', JSON.stringify(error.response, null, 2));
      }
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/renew-domain.js

```javascript
#!/usr/bin/env node

/**
 * Renew an existing domain via Gandi Domain API
 * 
 * ⚠️  WARNING: Domain renewal costs real money and is NON-REFUNDABLE!
 * 
 * Usage:
 *   node renew-domain.js <domain> [options]
 * 
 * Options:
 *   --years <n>      Renewal duration (1-10 years, default: 1)
 *   --dry-run        Check pricing without renewing
 * 
 * Examples:
 *   node renew-domain.js example.com --dry-run
 *   node renew-domain.js example.com --years 2
 */

import {
  getDomain,
  checkAvailability,
  renewDomain
} from './gandi-api.js';
import readline from 'readline';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node renew-domain.js <domain> [options]');
  console.error('');
  console.error('Options:');
  console.error('  --years <n>      Renewal duration (1-10 years, default: 1)');
  console.error('  --dry-run        Check pricing without renewing');
  console.error('');
  console.error('⚠️  WARNING: Domain renewal costs real money and is NON-REFUNDABLE!');
  console.error('');
  console.error('Examples:');
  console.error('  node renew-domain.js example.com --dry-run');
  console.error('  node renew-domain.js example.com --years 2');
  process.exit(1);
}

const domain = args[0];
let years = 1;
let dryRun = false;

// Parse options
for (let i = 1; i < args.length; i++) {
  if (args[i] === '--years' && args[i + 1]) {
    years = parseInt(args[i + 1], 10);
    i++;
  } else if (args[i] === '--dry-run') {
    dryRun = true;
  }
}

// Validate years
if (isNaN(years) || years < 1 || years > 10) {
  console.error('❌ Error: Years must be between 1 and 10');
  process.exit(1);
}

// Prompt for confirmation
function confirm(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question(message, (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'yes');
    });
  });
}

// Format date nicely
function formatDate(dateString) {
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric' 
  });
}

// Main function
async function main() {
  try {
    console.log('🔍 Checking domain information...');
    console.log('');
    
    // Get current domain info
    let domainInfo;
    try {
      domainInfo = await getDomain(domain);
    } catch (err) {
      if (err.statusCode === 404) {
        console.error(`❌ Domain ${domain} not found in your account`);
        console.error('   Make sure you own this domain and it\'s registered with Gandi.');
      } else {
        throw err;
      }
      process.exit(1);
    }
    
    // Show current domain status
    console.log(`📋 Domain: ${domain}`);
    console.log(`   Current expiration: ${formatDate(domainInfo.dates.registry_ends_at)}`);
    
    const daysUntilExpiry = Math.ceil((new Date(domainInfo.dates.registry_ends_at) - new Date()) / (1000 * 60 * 60 * 24));
    console.log(`   Days until expiry: ${daysUntilExpiry}`);
    
    if (domainInfo.autorenew) {
      console.log(`   Auto-renewal: ✅ ENABLED (${domainInfo.autorenew.duration} year(s))`);
    } else {
      console.log('   Auto-renewal: ❌ DISABLED');
    }
    
    console.log('');
    
    // Check if domain is renewable
    if (daysUntilExpiry > 365) {
      console.log('⚠️  Note: Domain expires in more than 1 year.');
      console.log('   Renewal will extend the expiration date from the current expiry,');
      console.log('   not from today\'s date.');
      console.log('');
    }
    
    // Get renewal pricing
    console.log('💰 Checking renewal pricing...');
    const availability = await checkAvailability([domain]);
    const pricingInfo = availability.products?.[0];
    
    if (!pricingInfo || !pricingInfo.prices) {
      console.error('❌ Error: Could not retrieve pricing information');
      process.exit(1);
    }
    
    const prices = pricingInfo.prices;
    const yearPrice = prices.find(p => p.duration_unit === 'y' && p.min_duration === years);
    const price1Year = prices.find(p => p.duration_unit === 'y' && p.min_duration === 1);
    
    if (!yearPrice && !price1Year) {
      console.error('❌ Error: Pricing information not available');
      process.exit(1);
    }
    
    const renewalPrice = yearPrice || price1Year;
    const pricePerYear = renewalPrice.price_after_taxes;
    const currency = renewalPrice.currency;
    const totalCost = years * pricePerYear;
    
    console.log('');
    console.log('💰 Renewal Pricing:');
    console.log(`   ${years} year(s): ${totalCost.toFixed(2)} ${currency}`);
    if (years > 1) {
      console.log(`   (${pricePerYear.toFixed(2)} ${currency} per year)`);
    }
    console.log('');
    
    // Calculate new expiration date
    const currentExpiry = new Date(domainInfo.dates.registry_ends_at);
    const newExpiry = new Date(currentExpiry);
    newExpiry.setFullYear(newExpiry.getFullYear() + years);
    
    console.log('📅 After renewal:');
    console.log(`   New expiration: ${formatDate(newExpiry)}`);
    console.log('');
    
    // If dry-run, stop here
    if (dryRun) {
      console.log('🏁 Dry run complete. No renewal performed.');
      console.log('');
      console.log('💡 To renew this domain, run without --dry-run:');
      console.log(`   node renew-domain.js ${domain} --years ${years}`);
      return;
    }
    
    // Show renewal summary
    console.log('═══════════════════════════════════════════════════════');
    console.log('                   RENEWAL SUMMARY');
    console.log('═══════════════════════════════════════════════════════');
    console.log(`   Domain: ${domain}`);
    console.log(`   Current expiry: ${formatDate(currentExpiry)}`);
    console.log(`   Renewal duration: ${years} year(s)`);
    console.log(`   New expiry: ${formatDate(newExpiry)}`);
    console.log(`   TOTAL COST: ${totalCost.toFixed(2)} ${currency}`);
    console.log('═══════════════════════════════════════════════════════');
    console.log('');
    console.log('⚠️  WARNING: DOMAIN RENEWAL IS NON-REFUNDABLE!');
    console.log('⚠️  You will be charged immediately.');
    console.log('⚠️  This action cannot be undone.');
    console.log('');
    
    // Require explicit "yes" confirmation
    const confirmed = await confirm('Type "yes" to confirm renewal: ');
    
    if (!confirmed) {
      console.log('❌ Renewal cancelled.');
      process.exit(0);
    }
    
    console.log('');
    console.log('⏳ Renewing domain...');
    console.log('');
    
    // Renew the domain
    const result = await renewDomain(domain, years);
    
    console.log('✅ Domain renewal successful!');
    console.log('');
    
    if (result.id) {
      console.log(`   Operation ID: ${result.id}`);
    }
    
    if (result.message) {
      console.log(`   Message: ${result.message}`);
    }
    
    console.log('');
    console.log('📧 You should receive a confirmation email shortly.');
    console.log('');
    console.log('🎉 Renewal complete!');
    console.log('');
    console.log(`   ${domain} is now renewed until ${formatDate(newExpiry)}`);
    console.log('');
    console.log('💡 Consider enabling auto-renewal to prevent accidental expiration:');
    console.log(`   node configure-autorenew.js ${domain} --enable`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Ensure your API token has Domain: write scope.');
      console.error('Create a new token at: https://admin.gandi.net/organizations/account/pat');
    } else if (error.statusCode === 402) {
      console.error('');
      console.error('Payment failed. Check your Gandi account balance or payment method.');
    } else if (error.statusCode === 404) {
      console.error('');
      console.error('Domain not found or not accessible.');
    } else if (error.statusCode === 422) {
      console.error('');
      console.error('Renewal not allowed at this time. Domain may be:');
      console.error('  - Already renewed to maximum duration');
      console.error('  - In grace or redemption period');
      console.error('  - Locked or suspended');
      if (error.response) {
        console.error('Details:', JSON.stringify(error.response, null, 2));
      }
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/request-certificate.js

```javascript
#!/usr/bin/env node

/**
 * Request SSL/TLS certificate via Gandi
 * 
 * ⚠️  WARNING: Gandi SSL certificates may have costs. Check pricing before requesting.
 * 
 * Usage:
 *   node request-certificate.js <domain> [options]
 * 
 * Options:
 *   --method <dns|email|http>   Validation method (default: dns)
 *   --dry-run                   Show what would be requested without requesting
 * 
 * Examples:
 *   node request-certificate.js example.com --dry-run
 *   node request-certificate.js example.com --method dns
 */

import {
  getDomain,
  requestCertificate
} from './gandi-api.js';
import readline from 'readline';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 1) {
  console.error('Usage: node request-certificate.js <domain> [options]');
  console.error('');
  console.error('Options:');
  console.error('  --method <dns|email|http>   Validation method (default: dns)');
  console.error('  --dry-run                   Check setup without requesting');
  console.error('');
  console.error('⚠️  WARNING: Gandi SSL certificates may have costs associated with them.');
  console.error('');
  console.error('Examples:');
  console.error('  node request-certificate.js example.com --dry-run');
  console.error('  node request-certificate.js example.com --method dns');
  console.error('');
  console.error('💡 Note: This requests certificates through Gandi\'s certificate service.');
  console.error('   For free Let\'s Encrypt certificates, consider using certbot or acme.sh');
  console.error('   directly on your web server.');
  process.exit(1);
}

const domain = args[0];
let method = 'dns';
let dryRun = false;

// Parse options
for (let i = 1; i < args.length; i++) {
  if (args[i] === '--method' && args[i + 1]) {
    method = args[i + 1].toLowerCase();
    i++;
  } else if (args[i] === '--dry-run') {
    dryRun = true;
  }
}

// Validate method
if (!['dns', 'email', 'http'].includes(method)) {
  console.error(`❌ Invalid validation method: ${method}`);
  console.error('   Valid methods: dns, email, http');
  process.exit(1);
}

// Prompt for confirmation
function confirm(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    rl.question(message, (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'yes');
    });
  });
}

// Main function
async function main() {
  try {
    console.log(`🔒 SSL Certificate Request for ${domain}`);
    console.log('');
    
    // Check if domain exists
    let domainInfo;
    try {
      domainInfo = await getDomain(domain);
    } catch (err) {
      if (err.statusCode === 404) {
        console.error(`❌ Domain ${domain} not found in your account`);
        process.exit(1);
      }
      throw err;
    }
    
    console.log('📋 Domain verified in your account');
    console.log('');
    
    // Show validation method info
    console.log('🔐 Validation Method:');
    console.log('');
    
    if (method === 'dns') {
      console.log('   Method: DNS Validation (dns-01)');
      console.log('   • You will need to add TXT records to your DNS');
      console.log('   • Records will be provided after request');
      console.log('   • Validation happens automatically once records are added');
      console.log('   • Works with wildcard certificates');
    } else if (method === 'email') {
      console.log('   Method: Email Validation');
      console.log('   • Validation email sent to domain admin addresses');
      console.log('   • Valid addresses: admin@, webmaster@, postmaster@');
      console.log('   • Click link in email to validate');
      console.log('   • Does not work for wildcard certificates');
    } else if (method === 'http') {
      console.log('   Method: HTTP Validation (http-01)');
      console.log('   • File placed on your web server for validation');
      console.log('   • Must be accessible via HTTP on port 80');
      console.log('   • Does not work for wildcard certificates');
    }
    
    console.log('');
    
    // Dry run check
    if (dryRun) {
      console.log('🏁 Dry run complete. No certificate requested.');
      console.log('');
      console.log('💡 To request this certificate, run without --dry-run');
      console.log('');
      console.log('⚠️  IMPORTANT: Gandi SSL certificates may have associated costs.');
      console.log('   Check your Gandi account pricing before proceeding.');
      console.log('   https://www.gandi.net/en-US/domain/ssl');
      return;
    }
    
    // Warning and confirmation
    console.log('═'.repeat(70));
    console.log('         ⚠️  SSL CERTIFICATE REQUEST WARNING ⚠️');
    console.log('═'.repeat(70));
    console.log('');
    console.log('⚠️  IMPORTANT CONSIDERATIONS:');
    console.log('');
    console.log('1. COST:');
    console.log('   Gandi SSL certificates may have associated costs.');
    console.log('   Check pricing at: https://www.gandi.net/en-US/domain/ssl');
    console.log('');
    console.log('2. ALTERNATIVES:');
    console.log('   • Let\'s Encrypt: Free certificates (use certbot/acme.sh)');
    console.log('   • Cloudflare: Free SSL with CDN');
    console.log('   • Your hosting provider may offer free SSL');
    console.log('');
    console.log('3. VALIDATION REQUIRED:');
    console.log('   After requesting, you must complete domain validation');
    console.log(`   using ${method.toUpperCase()} method.`);
    console.log('');
    console.log('4. CERTIFICATE TYPE:');
    console.log('   This will request a certificate through Gandi\'s service.');
    console.log('   Review certificate options in your Gandi account first.');
    console.log('');
    console.log('═'.repeat(70));
    console.log('');
    
    // Require explicit confirmation
    const confirmed = await confirm('Type "yes" to proceed with certificate request: ');
    
    if (!confirmed) {
      console.log('❌ Certificate request cancelled.');
      process.exit(0);
    }
    
    console.log('');
    console.log('⏳ Requesting certificate...');
    console.log('');
    
    // Request certificate
    const result = await requestCertificate(domain, { dcv_method: method });
    
    console.log('✅ Certificate request submitted successfully!');
    console.log('');
    
    if (result.id || result.uuid) {
      console.log(`   Certificate ID: ${result.id || result.uuid}`);
    }
    
    if (result.status) {
      console.log(`   Status: ${result.status}`);
    }
    
    console.log('');
    console.log('📝 Next Steps:');
    console.log('');
    
    if (method === 'dns') {
      console.log('1. Add DNS TXT records for validation');
      console.log('   Records will be provided in the certificate details');
      console.log('2. Wait for validation (usually automated)');
      console.log('3. Certificate will be issued once validated');
    } else if (method === 'email') {
      console.log('1. Check admin email addresses for validation email');
      console.log('   (admin@, webmaster@, postmaster@)');
      console.log('2. Click validation link in email');
      console.log('3. Certificate will be issued once validated');
    } else if (method === 'http') {
      console.log('1. Place validation file on your web server');
      console.log('   File location will be provided in certificate details');
      console.log('2. Ensure file is accessible via HTTP');
      console.log('3. Certificate will be issued once validated');
    }
    
    console.log('');
    console.log('📊 To check certificate status:');
    console.log(`   node cert-details.js ${result.id || result.uuid || '<cert-id>'}`);
    console.log('');
    console.log('📋 To list all certificates:');
    console.log('   node list-certificates.js');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Possible causes:');
      console.error('  - API token lacks required scopes');
      console.error('  - SSL certificate service not available for your account');
      console.error('  - No active SSL certificate subscription');
      console.error('');
      console.error('💡 Gandi SSL certificates require a subscription or purchase.');
      console.error('   Visit: https://www.gandi.net/en-US/domain/ssl');
    } else if (error.statusCode === 402) {
      console.error('');
      console.error('Payment required. SSL certificate requests may have costs.');
      console.error('Check your Gandi account balance or SSL subscription.');
    } else if (error.statusCode === 404) {
      console.error('');
      console.error('Certificate API endpoint not found.');
      console.error('This feature may not be available for your account type.');
    } else if (error.statusCode === 422) {
      console.error('');
      console.error('Validation failed. Possible issues:');
      console.error('  - Domain configuration problems');
      console.error('  - Certificate already exists for this domain');
      console.error('  - Invalid validation method for domain type');
      if (error.response) {
        console.error('Details:', JSON.stringify(error.response, null, 2));
      }
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/restore-snapshot.js

```javascript
#!/usr/bin/env node

/**
 * Restore DNS zone from a snapshot
 * Usage: node restore-snapshot.js <domain> <snapshot-id> [--force]
 */

import { restoreSnapshot, listSnapshots } from './gandi-api.js';
import readline from 'readline';

const args = process.argv.slice(2);
const force = args.includes('--force');
const [domain, snapshotId] = args.filter(arg => !arg.startsWith('--'));

if (!domain || !snapshotId) {
  console.error('❌ Usage: node restore-snapshot.js <domain> <snapshot-id> [--force]');
  console.error('');
  console.error('Examples:');
  console.error('  node restore-snapshot.js example.com abc123-def456-ghi789');
  console.error('  node restore-snapshot.js example.com abc123-def456-ghi789 --force');
  console.error('');
  console.error('Options:');
  console.error('  --force    Skip confirmation prompt');
  console.error('');
  console.error('💡 To list available snapshots:');
  console.error('   node list-snapshots.js ' + (domain || '<domain>'));
  process.exit(1);
}

async function confirmRestore(snapshot) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    console.log('');
    console.log('⚠️  WARNING: This will REPLACE all current DNS records!');
    console.log(`   Restoring snapshot: "${snapshot.name}"`);
    console.log(`   Created: ${new Date(snapshot.created_at).toLocaleString()}`);
    if (snapshot.zone_data) {
      console.log(`   Will restore ${snapshot.zone_data.length} record(s)`);
    }
    console.log('');
    
    rl.question('Are you sure you want to restore? Type "restore" to confirm: ', (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'restore');
    });
  });
}

async function main() {
  try {
    console.log(`🔍 Finding snapshot for ${domain}...`);
    console.log('');
    
    // Get snapshot details
    const snapshots = await listSnapshots(domain);
    const snapshot = snapshots.find(s => (s.uuid || s.id) === snapshotId);
    
    if (!snapshot) {
      console.error(`❌ Snapshot not found: ${snapshotId}`);
      console.error('');
      console.error('💡 List available snapshots with:');
      console.error(`   node list-snapshots.js ${domain}`);
      process.exit(1);
    }
    
    console.log('📋 Snapshot details:');
    console.log(`   ID: ${snapshot.uuid || snapshot.id}`);
    console.log(`   Name: ${snapshot.name}`);
    console.log(`   Created: ${new Date(snapshot.created_at).toLocaleString()}`);
    if (snapshot.zone_data) {
      console.log(`   Records: ${snapshot.zone_data.length}`);
    }
    
    // Confirm restoration (unless --force)
    if (!force) {
      const confirmed = await confirmRestore(snapshot);
      if (!confirmed) {
        console.log('');
        console.log('❌ Restoration cancelled.');
        process.exit(0);
      }
    }
    
    // Restore the snapshot
    console.log('');
    console.log('🔄 Restoring DNS zone from snapshot...');
    await restoreSnapshot(domain, snapshotId);
    
    console.log('✅ DNS zone restored successfully!');
    console.log('');
    console.log('⏱️  DNS propagation may take a few minutes.');
    console.log('   Verify with: node list-dns.js ' + domain);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has LiveDNS write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} or snapshot not found.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/setup-contact.js

```javascript
#!/usr/bin/env node

/**
 * Setup default contact information for domain registration
 * 
 * Saves contact info to ~/.config/gandi/contact.json for reuse in:
 * - Domain registration
 * - Domain renewal
 * - Domain transfers
 * 
 * Usage:
 *   node setup-contact.js
 */

import fs from 'fs';
import path from 'path';
import os from 'os';
import readline from 'readline';

const CONFIG_DIR = path.join(os.homedir(), '.config', 'gandi');
const CONTACT_FILE = path.join(CONFIG_DIR, 'contact.json');

// US state codes (ISO 3166-2 format)
const US_STATES = {
  'AL': 'US-AL', 'AK': 'US-AK', 'AZ': 'US-AZ', 'AR': 'US-AR', 'CA': 'US-CA',
  'CO': 'US-CO', 'CT': 'US-CT', 'DE': 'US-DE', 'FL': 'US-FL', 'GA': 'US-GA',
  'HI': 'US-HI', 'ID': 'US-ID', 'IL': 'US-IL', 'IN': 'US-IN', 'IA': 'US-IA',
  'KS': 'US-KS', 'KY': 'US-KY', 'LA': 'US-LA', 'ME': 'US-ME', 'MD': 'US-MD',
  'MA': 'US-MA', 'MI': 'US-MI', 'MN': 'US-MN', 'MS': 'US-MS', 'MO': 'US-MO',
  'MT': 'US-MT', 'NE': 'US-NE', 'NV': 'US-NV', 'NH': 'US-NH', 'NJ': 'US-NJ',
  'NM': 'US-NM', 'NY': 'US-NY', 'NC': 'US-NC', 'ND': 'US-ND', 'OH': 'US-OH',
  'OK': 'US-OK', 'OR': 'US-OR', 'PA': 'US-PA', 'RI': 'US-RI', 'SC': 'US-SC',
  'SD': 'US-SD', 'TN': 'US-TN', 'TX': 'US-TX', 'UT': 'US-UT', 'VT': 'US-VT',
  'VA': 'US-VA', 'WA': 'US-WA', 'WV': 'US-WV', 'WI': 'US-WI', 'WY': 'US-WY',
  'DC': 'US-DC'
};

function prompt(question, defaultValue = '') {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    const displayQuestion = defaultValue 
      ? `${question} [${defaultValue}]: `
      : `${question}: `;
    
    rl.question(displayQuestion, (answer) => {
      rl.close();
      resolve(answer.trim() || defaultValue);
    });
  });
}

function validateEmail(email) {
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email);
}

function validatePhone(phone) {
  // International format: +1.5551234567
  const regex = /^\+\d{1,3}\.\d{6,15}$/;
  return regex.test(phone);
}

function formatPhone(phone) {
  // Convert common formats to Gandi format
  // +1-513-410-1823 → +1.5134101823
  // (513) 410-1823 → +1.5134101823 (assumes US)
  
  // Remove all non-digit characters except leading +
  let cleaned = phone.replace(/[^\d+]/g, '');
  
  // If no country code, assume +1 (US)
  if (!cleaned.startsWith('+')) {
    cleaned = '+1' + cleaned;
  }
  
  // Split into country code and number
  const match = cleaned.match(/^(\+\d{1,3})(\d+)$/);
  if (match) {
    return `${match[1]}.${match[2]}`;
  }
  
  return phone; // Return original if can't parse
}

function formatState(state, country) {
  if (country === 'US') {
    const upperState = state.toUpperCase();
    // Check if already in ISO format
    if (upperState.startsWith('US-')) {
      return upperState;
    }
    // Convert abbreviation to ISO format
    if (US_STATES[upperState]) {
      return US_STATES[upperState];
    }
  }
  return state;
}

async function main() {
  console.log('🔧 Gandi Contact Setup\n');
  console.log('This will save your contact information for domain registration.');
  console.log('All information is stored locally at: ' + CONTACT_FILE);
  console.log('');
  
  // Check if contact file exists
  let existingContact = null;
  if (fs.existsSync(CONTACT_FILE)) {
    console.log('⚠️  Contact file already exists!\n');
    const overwrite = await prompt('Overwrite existing contact? (yes/no)', 'no');
    if (overwrite.toLowerCase() !== 'yes') {
      console.log('❌ Setup cancelled.');
      process.exit(0);
    }
    console.log('');
    
    // Load existing for defaults
    try {
      existingContact = JSON.parse(fs.readFileSync(CONTACT_FILE, 'utf8'));
    } catch (err) {
      // Ignore parse errors
    }
  }
  
  const contact = {};
  
  // Type
  console.log('📋 Contact Type');
  const typeInput = await prompt('Type (individual/company)', existingContact?.type || 'individual');
  contact.type = typeInput.toLowerCase();
  console.log('');
  
  // Name
  console.log('👤 Name');
  contact.given = await prompt('First name', existingContact?.given);
  contact.family = await prompt('Last name', existingContact?.family);
  console.log('');
  
  // Email
  console.log('📧 Email');
  let email;
  while (true) {
    email = await prompt('Email address', existingContact?.email);
    if (validateEmail(email)) {
      contact.email = email;
      break;
    }
    console.log('❌ Invalid email format. Please try again.');
  }
  console.log('');
  
  // Phone
  console.log('📞 Phone');
  console.log('   Format: +1.5551234567 (international with country code)');
  let phone;
  while (true) {
    const phoneInput = await prompt('Phone number', existingContact?.phone);
    phone = formatPhone(phoneInput);
    if (validatePhone(phone)) {
      contact.phone = phone;
      console.log(`   ✓ Formatted as: ${phone}`);
      break;
    }
    console.log('❌ Invalid phone format. Use international format: +1.5551234567');
  }
  console.log('');
  
  // Address
  console.log('🏠 Address');
  contact.streetaddr = await prompt('Street address', existingContact?.streetaddr);
  contact.city = await prompt('City', existingContact?.city);
  
  // Country
  const country = await prompt('Country (2-letter code, e.g., US)', existingContact?.country || 'US');
  contact.country = country.toUpperCase();
  
  // State (if applicable)
  if (contact.country === 'US') {
    console.log('   Format: 2-letter abbreviation (e.g., OH for Ohio)');
    const stateInput = await prompt('State', existingContact?.state?.replace('US-', ''));
    contact.state = formatState(stateInput, contact.country);
    console.log(`   ✓ Formatted as: ${contact.state}`);
  } else {
    const state = await prompt('State/Province (optional)', existingContact?.state || '');
    if (state) {
      contact.state = state;
    }
  }
  
  contact.zip = await prompt('ZIP/Postal code', existingContact?.zip);
  console.log('');
  
  // Summary
  console.log('═══════════════════════════════════════════════════════');
  console.log('📋 CONTACT SUMMARY');
  console.log('═══════════════════════════════════════════════════════');
  console.log(`   Name: ${contact.given} ${contact.family}`);
  console.log(`   Email: ${contact.email}`);
  console.log(`   Phone: ${contact.phone}`);
  console.log(`   Address: ${contact.streetaddr}`);
  console.log(`            ${contact.city}, ${contact.state || ''} ${contact.zip}`);
  console.log(`            ${contact.country}`);
  console.log(`   Type: ${contact.type}`);
  console.log('═══════════════════════════════════════════════════════');
  console.log('');
  
  const confirm = await prompt('Save this contact? (yes/no)', 'yes');
  if (confirm.toLowerCase() !== 'yes') {
    console.log('❌ Setup cancelled.');
    process.exit(0);
  }
  
  console.log('');
  console.log('🔒 Privacy Preference');
  console.log('');
  console.log('How should contact information be handled after domain registration?');
  console.log('');
  console.log('   RETAIN (recommended): Keep contact saved for future registrations');
  console.log('   PURGE: Delete contact automatically after each registration');
  console.log('');
  const purgeChoice = await prompt('Auto-purge after registration? (yes/no)', 'no');
  contact._purgeAfterUse = (purgeChoice.toLowerCase() === 'yes');
  
  console.log('');
  if (contact._purgeAfterUse) {
    console.log('   ✓ Contact will be deleted after each successful registration');
  } else {
    console.log('   ✓ Contact will be retained for reuse (delete manually with delete-contact.js)');
  }
  
  // Ensure config directory exists
  if (!fs.existsSync(CONFIG_DIR)) {
    fs.mkdirSync(CONFIG_DIR, { recursive: true, mode: 0o700 });
  }
  
  // Save contact
  fs.writeFileSync(CONTACT_FILE, JSON.stringify(contact, null, 2), { mode: 0o600 });
  
  console.log('');
  console.log('✅ Contact saved successfully!');
  console.log('');
  console.log(`   Location: ${CONTACT_FILE}`);
  console.log(`   Permissions: 600 (owner read-write only)`);
  console.log('');
  console.log('💡 This contact will be used automatically for:');
  console.log('   • Domain registration (register-domain.js)');
  console.log('   • Domain renewal (renew-domain.js)');
  console.log('   • Domain transfers');
  console.log('');
  console.log('📝 To view or edit your contact:');
  console.log('   node view-contact.js');
  console.log('   node setup-contact.js  (re-run setup)');
  console.log('');
  console.log('🎉 Setup complete!');
}

main().catch(err => {
  console.error('❌ Error:', err.message);
  process.exit(1);
});
```

### scripts/suggest-domains.js

```javascript
#!/usr/bin/env node

/**
 * Domain Suggestion Tool
 * Smart disambiguation with TLD variations and name alternatives
 * 
 * Usage:
 *   node suggest-domains.js example
 *   node suggest-domains.js example.com  (will extract base name)
 *   node suggest-domains.js example --tlds com,net,org
 *   node suggest-domains.js example --no-variations
 */

import { checkAvailability, generateVariations, readDomainCheckerConfig, getRateLimiter } from './gandi-api.js';

// Parse arguments
const args = process.argv.slice(2);
if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
  console.log('Usage: node suggest-domains.js <domain> [options]');
  console.log('');
  console.log('Options:');
  console.log('  --tlds <list>        Comma-separated TLD list (e.g., com,net,org)');
  console.log('  --no-variations      Skip name variations, only check TLDs');
  console.log('  --variations-only    Skip exact TLD matches, only show variations');
  console.log('  --json               Output as JSON');
  console.log('');
  console.log('Limits (configurable in config/domain-checker-defaults.json):');
  console.log('  • Max TLDs: 5 (default)');
  console.log('  • Max variations: 10 (default)');
  console.log('  • Rate limit: 3 concurrent, 200ms delay, 100 req/min max');
  console.log('');
  console.log('Examples:');
  console.log('  node suggest-domains.js example');
  console.log('  node suggest-domains.js example.com --tlds com,net,io');
  console.log('  node suggest-domains.js example --no-variations');
  process.exit(0);
}

const input = args[0];
const flags = {
  tlds: args.includes('--tlds') ? args[args.indexOf('--tlds') + 1].split(',') : null,
  noVariations: args.includes('--no-variations'),
  variationsOnly: args.includes('--variations-only'),
  json: args.includes('--json')
};

// Extract base name (remove TLD if present)
const baseName = input.includes('.') ? input.split('.')[0] : input;

// Load config
const config = readDomainCheckerConfig();
const rateLimiter = getRateLimiter(config.rateLimit);

// Determine TLD list
let tlds = [];
if (flags.tlds) {
  tlds = flags.tlds;
} else {
  const tldConfig = config.tlds;
  if (tldConfig.mode === 'replace' && tldConfig.custom.length > 0) {
    tlds = tldConfig.custom;
  } else {
    tlds = [...tldConfig.defaults, ...tldConfig.custom];
  }
}

// Apply TLD limit
const maxTlds = config.limits?.maxTlds || 5;
if (tlds.length > maxTlds && !flags.tlds) {
  if (!flags.json) {
    console.log(`ℹ️  Limiting to ${maxTlds} TLDs (configurable in config)`);
  }
  tlds = tlds.slice(0, maxTlds);
}

if (!flags.json) {
  console.log(`🔍 Checking availability for: ${baseName}\n`);
  console.log(`📊 Checking ${tlds.length} TLDs${flags.noVariations ? '' : ' and generating variations'}...\n`);
}

try {
  const results = {
    exact: [],
    variations: {}
  };
  
  // Check exact matches (different TLDs)
  if (!flags.variationsOnly) {
    const exactDomains = tlds.map(tld => `${baseName}.${tld}`);
    
    if (!flags.json) {
      console.log(`Checking ${exactDomains.length} exact TLD matches...`);
    }
    
    // Check each domain individually with rate limiting
    // (batch checking has issues - see #5)
    for (const domain of exactDomains) {
      try {
        const result = await rateLimiter.throttle(async () => {
          return await checkAvailability([domain]);
        });
        
        if (result && result.products && result.products.length > 0) {
          const product = result.products[0];
          const currency = result.currency || 'USD';
          results.exact.push({
            domain: product.name,
            available: product.status === 'available',
            status: product.status,
            price: product.prices ? `${product.prices[0].price_after_taxes.toFixed(2)} ${currency}` : null,
            tld: product.tld
          });
        }
      } catch (error) {
        // Continue on error for individual domains
        if (!flags.json) {
          console.error(`  ⚠️  Error checking ${domain}: ${error.message}`);
        }
      }
    }
  }
  
  // Generate and check variations
  if (!flags.noVariations && config.variations?.enabled) {
    const variations = generateVariations(baseName, config.variations);
    
    // Flatten all variations and cap to maxVariations
    const maxVariations = config.limits?.maxVariations || 10;
    let allVariationNames = [];
    for (const [pattern, names] of Object.entries(variations)) {
      allVariationNames.push(...names.map(name => ({ pattern, name })));
    }
    
    if (allVariationNames.length > maxVariations) {
      if (!flags.json) {
        console.log(`ℹ️  Limiting to ${maxVariations} variations (configurable in config)`);
      }
      allVariationNames = allVariationNames.slice(0, maxVariations);
    }
    
    if (!flags.json && allVariationNames.length > 0) {
      console.log(`Checking ${allVariationNames.length} name variations...`);
    }
    
    // Check variations
    const primaryTlds = flags.tlds ? flags.tlds.slice(0, 2) : config.tlds.defaults.slice(0, 2); // Just com, net
    
    for (const { pattern, name } of allVariationNames) {
      if (!results.variations[pattern]) {
        results.variations[pattern] = [];
      }
      
      // Check each TLD for this variation
      for (const tld of primaryTlds) {
        const domain = `${name}.${tld}`;
        
        try {
          const result = await rateLimiter.throttle(async () => {
            return await checkAvailability([domain]);
          });
          
          if (result && result.products && result.products.length > 0) {
            const product = result.products[0];
            const currency = result.currency || 'USD';
            
            if (product.status === 'available') {
              results.variations[pattern].push({
                domain: product.name,
                available: true,
                status: product.status,
                price: product.prices ? `${product.prices[0].price_after_taxes.toFixed(2)} ${currency}` : null,
                tld: product.tld
              });
            }
          }
        } catch (error) {
          // Continue on error
          if (!flags.json) {
            console.error(`  ⚠️  Error checking ${domain}: ${error.message}`);
          }
        }
      }
    }
  }
  
  // Output results
  if (flags.json) {
    console.log(JSON.stringify(results, null, 2));
  } else {
    displayResults(results, flags);
  }
  
} catch (error) {
  console.error('❌ Error:', error.message);
  if (error.response) {
    console.error('API Response:', error.response);
  }
  process.exit(1);
}

/**
 * Display results in human-readable format
 */
function displayResults(results, flags) {
  // Show exact matches
  if (!flags.variationsOnly && results.exact.length > 0) {
    console.log('═══════════════════════════════════════════════════════');
    console.log('📋 EXACT MATCHES (Different TLDs)');
    console.log('═══════════════════════════════════════════════════════\n');
    
    const available = results.exact.filter(r => r.available);
    const unavailable = results.exact.filter(r => !r.available);
    
    if (available.length > 0) {
      console.log('✅ Available:\n');
      available.forEach(r => {
        console.log(`  ${r.domain.padEnd(30)} ${r.price || 'N/A'}`);
      });
      console.log('');
    }
    
    if (unavailable.length > 0) {
      console.log('❌ Unavailable:\n');
      unavailable.forEach(r => {
        console.log(`  ${r.domain.padEnd(30)} (${r.status})`);
      });
      console.log('');
    }
  }
  
  // Show variations
  if (!flags.noVariations && Object.keys(results.variations).length > 0) {
    console.log('═══════════════════════════════════════════════════════');
    console.log('🎨 NAME VARIATIONS');
    console.log('═══════════════════════════════════════════════════════\n');
    
    for (const [pattern, domains] of Object.entries(results.variations)) {
      if (domains.length === 0) continue;
      
      const patternLabel = pattern.charAt(0).toUpperCase() + pattern.slice(1);
      console.log(`${patternLabel}:\n`);
      
      domains.forEach(r => {
        console.log(`  ✅ ${r.domain.padEnd(30)} ${r.price || 'N/A'}`);
      });
      console.log('');
    }
  }
  
  // Summary
  const totalAvailable = results.exact.filter(r => r.available).length +
                         Object.values(results.variations).flat().length;
  
  console.log('═══════════════════════════════════════════════════════');
  console.log(`📊 SUMMARY: ${totalAvailable} available domains found`);
  console.log('═══════════════════════════════════════════════════════');
}
```

### scripts/test-auth.js

```javascript
#!/usr/bin/env node

/**
 * Test Gandi API Authentication
 * Verifies that your Personal Access Token is configured correctly
 */

import { testAuth, readToken, readApiUrl } from './gandi-api.js';

console.log('🔑 Testing Gandi API Authentication...\n');

try {
  // Show configuration
  console.log('Configuration:');
  console.log(`  API URL: ${readApiUrl()}`);
  
  try {
    const token = readToken();
    const masked = token.substring(0, 8) + '...' + token.substring(token.length - 4);
    console.log(`  Token: ${masked}`);
  } catch (error) {
    console.log(`  Token: ❌ ${error.message}`);
    process.exit(1);
  }
  
  console.log('\n📡 Making API request...\n');
  
  const result = await testAuth();
  
  if (result.success) {
    console.log('✅ Authentication successful!\n');
    console.log('Your organizations:');
    
    if (Array.isArray(result.organizations)) {
      result.organizations.forEach((org, index) => {
        console.log(`  ${index + 1}. ${org.name || 'Unnamed'} (${org.id})`);
        if (org.type) console.log(`     Type: ${org.type}`);
      });
    } else {
      console.log('  (No organization data returned)');
    }
    
    console.log('\n🎉 You\'re ready to use the Gandi skill!');
  } else {
    console.log('❌ Authentication failed\n');
    console.log(`Error: ${result.error}`);
    
    if (result.statusCode === 401) {
      console.log('\n💡 Tips:');
      console.log('  - Check that your token is correct');
      console.log('  - Verify the token hasn\'t expired');
      console.log('  - Create a new token at: https://admin.gandi.net/organizations/account/pat');
    } else if (result.statusCode === 403) {
      console.log('\n💡 Tips:');
      console.log('  - Check that your token has the required permissions');
      console.log('  - Verify you\'re a member of the organization');
      console.log('  - Token may have expired');
    } else if (result.statusCode === 429) {
      console.log('\n💡 Rate limit exceeded. Wait 60 seconds and try again.');
    }
    
    process.exit(1);
  }
  
} catch (error) {
  console.log('❌ Error:', error.message);
  process.exit(1);
}
```

### scripts/update-dns-bulk.js

```javascript
#!/usr/bin/env node

/**
 * Bulk update DNS records from JSON file or stdin
 * Usage: node update-dns-bulk.js <domain> <records.json>
 *        cat records.json | node update-dns-bulk.js <domain>
 * 
 * JSON format:
 * [
 *   {
 *     "rrset_name": "@",
 *     "rrset_type": "A",
 *     "rrset_ttl": 10800,
 *     "rrset_values": ["192.168.1.1"]
 *   },
 *   {
 *     "rrset_name": "www",
 *     "rrset_type": "CNAME",
 *     "rrset_ttl": 10800,
 *     "rrset_values": ["@"]
 *   }
 * ]
 */

import { 
  replaceDnsRecords, 
  listDnsRecords, 
  createSnapshot, 
  validateRecordValue,
  sanitizeDomain,
  sanitizeRecordName,
  sanitizeTTL
} from './gandi-api.js';
import fs from 'fs';
import readline from 'readline';

const args = process.argv.slice(2);
const skipSnapshot = args.includes('--no-snapshot');
const force = args.includes('--force');
const [rawDomain, jsonFile] = args.filter(arg => !arg.startsWith('--'));

if (!rawDomain) {
  console.error('❌ Usage: node update-dns-bulk.js <domain> [records.json] [--no-snapshot] [--force]');
  console.error('');
  console.error('Examples:');
  console.error('  node update-dns-bulk.js example.com records.json');
  console.error('  cat records.json | node update-dns-bulk.js example.com');
  console.error('  node update-dns-bulk.js example.com records.json --no-snapshot --force');
  console.error('');
  console.error('Options:');
  console.error('  --no-snapshot  Skip automatic snapshot creation');
  console.error('  --force        Skip confirmation prompt');
  console.error('');
  console.error('⚠️  WARNING: This replaces ALL DNS records for the domain!');
  console.error('   Records not in the JSON file will be deleted.');
  console.error('   Use --no-snapshot with caution.');
  process.exit(1);
}

// Sanitize domain input for security
let domain;
try {
  domain = sanitizeDomain(rawDomain);
} catch (error) {
  console.error(`❌ Invalid domain: ${error.message}`);
  process.exit(1);
}

async function readInput() {
  if (jsonFile && jsonFile !== '-') {
    // Read from file
    return fs.readFileSync(jsonFile, 'utf8');
  } else {
    // Read from stdin
    const chunks = [];
    for await (const chunk of process.stdin) {
      chunks.push(chunk);
    }
    return Buffer.concat(chunks).toString('utf8');
  }
}

async function confirmReplace(oldCount, newCount) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    console.log('');
    console.log('⚠️  WARNING: This will REPLACE all DNS records!');
    console.log(`   Current records: ${oldCount}`);
    console.log(`   New records: ${newCount}`);
    console.log(`   Records removed: ${Math.max(0, oldCount - newCount)}`);
    console.log('');
    
    rl.question('Are you absolutely sure? Type "replace" to confirm: ', (answer) => {
      rl.close();
      resolve(answer.toLowerCase() === 'replace');
    });
  });
}

function validateRecords(records) {
  const errors = [];
  
  if (!Array.isArray(records)) {
    return ['Records must be an array'];
  }
  
  records.forEach((record, index) => {
    if (!record.rrset_name) {
      errors.push(`Record ${index + 1}: Missing rrset_name`);
    } else {
      // Sanitize record name for security
      try {
        record.rrset_name = sanitizeRecordName(record.rrset_name);
      } catch (error) {
        errors.push(`Record ${index + 1}: Invalid rrset_name - ${error.message}`);
      }
    }
    
    if (!record.rrset_type) {
      errors.push(`Record ${index + 1}: Missing rrset_type`);
    }
    
    if (!record.rrset_values || !Array.isArray(record.rrset_values) || record.rrset_values.length === 0) {
      errors.push(`Record ${index + 1}: Missing or empty rrset_values array`);
    }
    
    // Validate each value
    if (record.rrset_values) {
      record.rrset_values.forEach((value, valueIndex) => {
        const validation = validateRecordValue(record.rrset_type, value);
        if (!validation.valid) {
          errors.push(`Record ${index + 1}, value ${valueIndex + 1}: ${validation.error}`);
        }
      });
    }
    
    // Validate and sanitize TTL if provided
    if (record.rrset_ttl !== undefined) {
      try {
        record.rrset_ttl = sanitizeTTL(record.rrset_ttl);
      } catch (error) {
        errors.push(`Record ${index + 1}: ${error.message}`);
      }
    }
  });
  
  return errors;
}

async function main() {
  try {
    console.log(`📥 Reading DNS records for ${domain}...`);
    
    // Read input JSON
    const inputJson = await readInput();
    let records;
    
    try {
      records = JSON.parse(inputJson);
    } catch (error) {
      console.error('❌ Invalid JSON:', error.message);
      process.exit(1);
    }
    
    // Validate records
    const errors = validateRecords(records);
    if (errors.length > 0) {
      console.error('❌ Validation errors:');
      errors.forEach(err => console.error(`   - ${err}`));
      process.exit(1);
    }
    
    // Get current records for comparison
    console.log('🔍 Fetching current DNS records...');
    const currentRecords = await listDnsRecords(domain);
    
    console.log('');
    console.log('📊 Comparison:');
    console.log(`   Current records: ${currentRecords.length}`);
    console.log(`   New records: ${records.length}`);
    console.log('');
    
    // Show what will change
    console.log('📋 New DNS configuration:');
    records.forEach(record => {
      console.log(`   ${record.rrset_name.padEnd(20)} ${record.rrset_type.padEnd(6)} → ${record.rrset_values.join(', ')}`);
    });
    
    // Create snapshot before making changes (unless --no-snapshot)
    if (!skipSnapshot) {
      console.log('');
      console.log('💾 Creating safety snapshot...');
      const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
      const snapshotName = `Before bulk update ${timestamp}`;
      
      try {
        await createSnapshot(domain, snapshotName);
        console.log(`✅ Snapshot created: "${snapshotName}"`);
      } catch (error) {
        console.error('⚠️  Failed to create snapshot:', error.message);
        console.error('   Continuing anyway...');
      }
    }
    
    // Confirm replacement (unless --force)
    if (!force) {
      const confirmed = await confirmReplace(currentRecords.length, records.length);
      if (!confirmed) {
        console.log('');
        console.log('❌ Bulk update cancelled.');
        process.exit(0);
      }
    }
    
    // Replace all records
    console.log('');
    console.log('🔄 Replacing DNS records...');
    await replaceDnsRecords(domain, records);
    
    console.log('✅ DNS records updated successfully!');
    console.log('');
    console.log('⏱️  DNS propagation may take a few minutes.');
    console.log('   Verify with: node list-dns.js ' + domain);
    
    if (!skipSnapshot) {
      console.log('');
      console.log('💡 To restore previous configuration:');
      console.log('   node list-snapshots.js ' + domain);
      console.log('   node restore-snapshot.js ' + domain + ' <snapshot-id>');
    }
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has LiveDNS write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} not found or not using Gandi LiveDNS.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/update-dns-record.js

```javascript
#!/usr/bin/env node

/**
 * Update DNS record via Gandi LiveDNS API
 * 
 * Note: This is a convenience wrapper around add-dns-record.js
 * The Gandi API uses PUT which creates OR updates records.
 * 
 * Usage:
 *   node update-dns-record.js <domain> <type> <name> <value> [ttl]
 * 
 * Examples:
 *   node update-dns-record.js example.com A www 192.0.2.10
 *   node update-dns-record.js example.com TXT @ "v=spf1 include:_spf.example.com ~all"
 */

import {
  createDnsRecord,
  getDnsRecord,
  validateRecordValue,
  isValidTTL,
  createSnapshot
} from './gandi-api.js';

// Parse command line arguments
const args = process.argv.slice(2);

if (args.length < 4) {
  console.error('Usage: node update-dns-record.js <domain> <type> <name> <value> [ttl]');
  console.error('');
  console.error('Examples:');
  console.error('  node update-dns-record.js example.com A www 192.0.2.10');
  console.error('  node update-dns-record.js example.com CNAME blog newhost.example.com. 3600');
  console.error('  node update-dns-record.js example.com TXT @ "v=spf1 ..."');
  console.error('');
  console.error('💡 This script updates existing records. To add new records, use add-dns-record.js');
  console.error('   (In practice, both work the same - PUT is idempotent)');
  process.exit(1);
}

const domain = args[0];
const type = args[1].toUpperCase();
const name = args[2];
const value = args[3];
const ttl = args[4] ? parseInt(args[4], 10) : 10800;

// Validate inputs
if (!domain || !type || !name || !value) {
  console.error('❌ Error: Missing required arguments');
  process.exit(1);
}

if (!isValidTTL(ttl)) {
  console.error(`❌ Error: Invalid TTL ${ttl}. Must be between 300 and 2592000 seconds.`);
  process.exit(1);
}

const validation = validateRecordValue(type, value);
if (!validation.valid) {
  console.error(`❌ Error: ${validation.error}`);
  process.exit(1);
}

// Main function
async function main() {
  try {
    console.log(`📝 Updating DNS record for ${domain}`);
    console.log(`   Type: ${type}`);
    console.log(`   Name: ${name}`);
    console.log(`   New Value: ${value}`);
    console.log(`   TTL: ${ttl} seconds`);
    console.log('');
    
    // Check if record exists
    let currentRecord;
    try {
      currentRecord = await getDnsRecord(domain, name, type);
      console.log('📋 Current record:');
      console.log(`   Values: ${currentRecord.rrset_values.join(', ')}`);
      console.log(`   TTL: ${currentRecord.rrset_ttl}`);
      console.log('');
      
      // Create automatic snapshot before updating
      const snapshotName = `Before updating ${name}.${domain} ${type} - ${new Date().toISOString()}`;
      console.log('📸 Creating automatic snapshot...');
      try {
        const snapshot = await createSnapshot(domain, snapshotName);
        console.log(`✅ Snapshot created: ${snapshot.id || 'success'}`);
      } catch (snapErr) {
        console.warn('⚠️  Could not create snapshot (continuing anyway):', snapErr.message);
      }
      console.log('');
      
    } catch (err) {
      if (err.statusCode === 404) {
        console.log('⚠️  Record does not exist. Creating new record instead...');
        console.log('');
      } else {
        throw err;
      }
    }
    
    // Update the record
    const result = await createDnsRecord(domain, name, type, [value], ttl);
    
    if (result.statusCode === 201 || result.statusCode === 204) {
      console.log('✅ DNS record successfully updated!');
      console.log('');
      console.log('📋 New record:');
      console.log(`   Value: ${value}`);
      console.log(`   TTL: ${ttl} seconds`);
      console.log('');
      console.log('⏱️  DNS Propagation:');
      console.log('   - Gandi nameservers: immediate');
      console.log('   - Local cache: ~5 minutes');
      const oldTtl = currentRecord ? currentRecord.rrset_ttl : ttl;
      console.log(`   - Global: up to ${oldTtl} seconds (old TTL)`);
      console.log('');
      console.log('🔍 Verify with:');
      console.log(`   dig ${name === '@' ? domain : name + '.' + domain} ${type}`);
      console.log(`   dig @ns1.gandi.net ${name === '@' ? domain : name + '.' + domain} ${type}`);
    } else {
      console.log(`⚠️  Unexpected response: HTTP ${result.statusCode}`);
    }
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('');
      console.error('Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('');
      console.error('Permission denied. Ensure your API token has LiveDNS: write scope.');
      console.error('Create a new token at: https://admin.gandi.net/organizations/account/pat');
    } else if (error.statusCode === 404) {
      console.error('');
      console.error('Domain not found or not using Gandi LiveDNS.');
    } else if (error.response) {
      console.error('API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/update-email-forward.js

```javascript
#!/usr/bin/env node

/**
 * Update an email forward
 * Usage: node update-email-forward.js <domain> <mailbox> <destination> [destination2]...
 * Examples:
 *   node update-email-forward.js example.com hello newemail@example.com
 *   node update-email-forward.js example.com contact support@example.com sales@example.com
 */

import { updateEmailForward, getEmailForward, sanitizeDomain, sanitizeRecordName } from './gandi-api.js';

const [,, rawDomain, rawMailbox, ...destinations] = process.argv;

if (!rawDomain || !rawMailbox || destinations.length === 0) {
  console.error('❌ Usage: node update-email-forward.js <domain> <mailbox> <destination> [destination2]...');
  console.error('');
  console.error('Examples:');
  console.error('  node update-email-forward.js example.com hello newemail@example.com');
  console.error('  node update-email-forward.js example.com contact support@example.com sales@example.com');
  console.error('');
  console.error('This replaces all existing destinations with the new ones.');
  process.exit(1);
}

// Sanitize inputs for security
let domain, mailbox;
try {
  domain = sanitizeDomain(rawDomain);
  mailbox = sanitizeRecordName(rawMailbox);
} catch (error) {
  console.error(`❌ Invalid input: ${error.message}`);
  process.exit(1);
}

// Validate email addresses
function isValidEmail(email) {
  return email.match(/^[^\s@]+@[^\s@]+\.[^\s@]+$/);
}

async function main() {
  try {
    // Validate destination emails
    const invalidEmails = destinations.filter(email => !isValidEmail(email));
    if (invalidEmails.length > 0) {
      console.error('❌ Invalid email address(es):');
      invalidEmails.forEach(email => console.error(`   - ${email}`));
      process.exit(1);
    }
    
    const sourceDisplay = mailbox === '@' ? '@ (catch-all)' : mailbox;
    console.log(`🔄 Updating email forward for ${sourceDisplay}@${domain}...`);
    console.log('');
    
    // Get current forward
    let currentForward;
    try {
      currentForward = await getEmailForward(domain, mailbox);
      console.log('Current destinations:');
      currentForward.destinations.forEach(dest => {
        console.log(`   → ${dest}`);
      });
      console.log('');
      console.log('New destinations:');
      destinations.forEach(dest => {
        console.log(`   → ${dest}`);
      });
      console.log('');
    } catch (error) {
      if (error.statusCode === 404) {
        console.error('❌ Email forward not found!');
        console.error('');
        console.error('💡 To create a new forward:');
        console.error(`   node add-email-forward.js ${domain} ${mailbox} ${destinations.join(' ')}`);
        process.exit(1);
      }
      throw error;
    }
    
    // Update the forward
    await updateEmailForward(domain, mailbox, destinations);
    
    console.log('✅ Email forward updated successfully!');
    console.log('');
    console.log('📋 Updated forward:');
    console.log(`   From: ${sourceDisplay}@${domain}`);
    console.log(`   To:`);
    destinations.forEach(dest => {
      console.log(`   → ${dest}`);
    });
    console.log('');
    console.log('⏱️  Changes should be active immediately.');
    console.log('');
    console.log('💡 To list all forwards:');
    console.log(`   node list-email-forwards.js ${domain}`);
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.statusCode === 401) {
      console.error('   Authentication failed. Check your API token.');
    } else if (error.statusCode === 403) {
      console.error('   Permission denied. Ensure your token has Email write access.');
    } else if (error.statusCode === 404) {
      console.error(`   Domain ${domain} or forward not found.`);
    } else if (error.response) {
      console.error('   API response:', JSON.stringify(error.response, null, 2));
    }
    
    process.exit(1);
  }
}

main();
```

### scripts/view-contact.js

```javascript
#!/usr/bin/env node

/**
 * View saved contact information
 * 
 * Usage:
 *   node view-contact.js
 */

import fs from 'fs';
import path from 'path';
import os from 'os';

const CONFIG_DIR = path.join(os.homedir(), '.config', 'gandi');
const CONTACT_FILE = path.join(CONFIG_DIR, 'contact.json');

function main() {
  console.log('👤 Saved Contact Information\n');
  
  if (!fs.existsSync(CONTACT_FILE)) {
    console.log('❌ No contact information found.');
    console.log('');
    console.log('Run setup to create contact:');
    console.log('   node setup-contact.js');
    console.log('');
    process.exit(1);
  }
  
  let contact;
  try {
    contact = JSON.parse(fs.readFileSync(CONTACT_FILE, 'utf8'));
  } catch (err) {
    console.error('❌ Error reading contact file:', err.message);
    process.exit(1);
  }
  
  console.log('═══════════════════════════════════════════════════════');
  console.log('📋 CONTACT DETAILS');
  console.log('═══════════════════════════════════════════════════════');
  console.log(`   Name: ${contact.given} ${contact.family}`);
  console.log(`   Email: ${contact.email}`);
  console.log(`   Phone: ${contact.phone}`);
  console.log(`   Address: ${contact.streetaddr}`);
  console.log(`            ${contact.city}, ${contact.state || ''} ${contact.zip}`);
  console.log(`            ${contact.country}`);
  console.log(`   Type: ${contact.type}`);
  console.log('═══════════════════════════════════════════════════════');
  console.log('');
  console.log(`📁 Location: ${CONTACT_FILE}`);
  console.log('');
  console.log('✏️  To edit: node setup-contact.js');
  console.log('');
}

main();
```

