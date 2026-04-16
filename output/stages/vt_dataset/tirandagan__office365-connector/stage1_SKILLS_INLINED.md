---
name: office365-connector
description: Office 365 / Outlook connector for email (read/send), calendar (read/write), and contacts (read/write) using resilient OAuth authentication. NOW WITH MULTI-ACCOUNT SUPPORT! Manage multiple Microsoft 365 identities from a single skill. Solves the difficulty connecting to Office 365 email, calendar, and contacts. Uses Microsoft Graph API with comprehensive Azure App Registration setup guide. Perfect for accessing your Microsoft 365/Outlook data from OpenClaw.
---

# Office 365 Connector (Multi-Account Enhanced)

## Overview

This skill provides resilient, production-ready connection to **Office 365 / Outlook** services including email, calendar, and contacts. **Now with multi-account support** (v2.0.0), you can manage multiple Microsoft 365 identities (work, personal, consulting, etc.) from a single skill installation.

It solves the common challenge of connecting to Office 365 from automation tools by providing OAuth authentication, automatic token refresh, per-account isolation, and comprehensive Azure App Registration setup guidance.

**Perfect for:**
- Managing multiple work identities across organizations
- Separating personal and professional email/calendar
- Accessing shared mailboxes and delegated calendars
- Consultants and freelancers working across multiple clients

**New in v2.0.0:** Multi-account support! See [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md) for complete usage guide.

**Attribution:** Enhanced by **Matthew Gordon** ([matt@workandthrive.ai](mailto:matt@workandthrive.ai)) - See [CREDITS.md](CREDITS.md) for full attribution.

## What's New in v2.0.0

**Major Enhancements by Matthew Gordon:**

- ✨ **Multi-Account Management** - Handle multiple Microsoft 365 identities from one skill
- 🔐 **Per-Account Token Isolation** - Separate, secure token storage for each account
- 🔄 **Easy Account Switching** - Use `--account=name` flag across all operations
- ⚙️ **Default Account Selection** - Set your preferred account for convenience
- 📦 **Legacy Import Tool** - Migrate existing single-account setups seamlessly
- 🎯 **Account Management CLI** - Simple add/remove/list/default commands
- ✅ **Full Backward Compatibility** - Existing single-account setups work unchanged

See [CHANGELOG.md](CHANGELOG.md) for complete version history.

## Capabilities

### Email Operations
- Read emails (inbox, sent items, folders)
- Send emails (with attachments, HTML formatting)
- Search emails by sender, subject, date range
- Manage folders and move messages
- Mark as read/unread, flag messages
- Delete messages

### Calendar Operations
- Read calendar events
- Create/update/delete events
- Check availability
- Manage meeting invitations
- Support for recurring events
- Time zone handling

### Contact Operations
- Read contacts and contact folders
- Create/update/delete contacts
- Search contacts by name, email, company
- Manage contact groups
- Sync contact information

## Quick Start - Multi-Account

### Add Your First Account

```bash
cd skills/office365-connector

# Add account
node accounts.js add work <tenant-id> <client-id> <client-secret> you@work.com "Work account"

# Authenticate
node auth.js login --account=work
```

### Add More Accounts

```bash
# Add personal account
node accounts.js add personal <tenant> <client> <secret> you@outlook.com "Personal"

# Add consulting account
node accounts.js add consulting <tenant> <client> <secret> you@client.com "Consulting"

# Set default
node accounts.js default work

# List all accounts
node accounts.js list
```

### Use Your Accounts

```bash
# Check work calendar
node calendar.js today --account=work

# Read personal emails
node email.js recent 10 --account=personal

# Send from consulting account
node send-email.js send client@example.com "Subject" "Body" --account=consulting
```

### Migrate from Single-Account Setup

Already using v1.0.0? No problem!

```bash
# Import your existing setup
node accounts.js import-legacy

# Continue using without changes (environment variables still work)
# OR add additional accounts
node accounts.js add secondary <tenant> <client> <secret>
```

## Prerequisites

Before using this skill, you **must** complete the Azure App Registration setup to obtain:

1. **Tenant ID** - Your Azure AD tenant identifier
2. **Client ID** - Your application (client) ID
3. **Client Secret** - Your application secret value

**Setup time: ~10-15 minutes per account**

See [Setup Guide](references/setup-guide.md) for complete step-by-step instructions.

## Permission Validation

This skill requires the following **delegated permissions** (user consent required):

### Email Permissions
- `Mail.Read` - Read user email
- `Mail.ReadWrite` - Read and write access to user email
- `Mail.Send` - Send email as the user

### Calendar Permissions
- `Calendars.Read` - Read user calendars
- `Calendars.ReadWrite` - Read and write access to user calendars

### Contact Permissions
- `Contacts.Read` - Read user contacts
- `Contacts.ReadWrite` - Read and write access to user contacts

### Profile Permissions (required for authentication)
- `User.Read` - Sign in and read user profile
- `offline_access` - Maintain access to data (refresh tokens)

**IMPORTANT:** Before proceeding with setup, confirm that you understand and approve these permissions. Each permission grants specific access to your Microsoft 365 data.

See [Permissions Reference](references/permissions.md) for detailed information about what each permission allows.

## Configuration

### Multi-Account Configuration (v2.0.0+)

Accounts are stored in `~/.openclaw/auth/office365-accounts.json` with tokens in `~/.openclaw/auth/office365/`.

Use the `accounts.js` CLI to manage:

```bash
node accounts.js list                # List all accounts
node accounts.js add <name> ...      # Add account
node accounts.js remove <name>       # Remove account
node accounts.js default <name>      # Set default
```

### Legacy Single-Account (Backward Compatible)

Environment variables still work for single-account use:

```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

Or in OpenClaw config:

```json
{
  "env": {
    "vars": {
      "AZURE_TENANT_ID": "your-tenant-id",
      "AZURE_CLIENT_ID": "your-client-id",
      "AZURE_CLIENT_SECRET": "your-client-secret"
    }
  }
}
```

## Authentication Flow

This skill uses **OAuth 2.0 Device Code Flow** for resilient authentication:

1. Request device code from Microsoft
2. Display user code and verification URL
3. User visits URL and enters code
4. Poll for token completion
5. Store access + refresh tokens (per-account)
6. Automatically refresh tokens when expired

**Token storage:** Tokens are securely stored in `~/.openclaw/auth/office365/<account-name>.json` with mode 0600 (owner read/write only).

## Usage Examples

### Multi-Account Email Operations

```bash
# Read from default account
node email.js recent 10

# Read from specific account
node email.js recent 10 --account=work

# Search in consulting account
node email.js search "proposal" --account=consulting

# Send from appropriate identity
node send-email.js send client@example.com "Update" "..." --account=consulting
```

### Multi-Account Calendar Operations

```bash
# Check work calendar
node calendar.js today --account=work

# Check personal calendar
node calendar.js week --account=personal
```

### Account Management

```bash
# List all configured accounts
node accounts.js list

# Check authentication status
node auth.js status --account=work

# Re-authenticate if needed
node auth.js login --account=work
```

## Real-World Use Cases

### Multiple Work Identities

Perfect when working across multiple organizations:

```bash
# Morning: Check all calendars
node calendar.js today --account=work
node calendar.js today --account=consulting
node calendar.js today --account=startup

# Process emails by identity
node email.js recent --account=work
node email.js recent --account=consulting

# Send from appropriate account
node send-email.js send client@bigcorp.com "Proposal" "..." --account=work
```

### Personal + Professional Separation

```bash
# Work hours: Work account
node calendar.js today --account=work
node email.js recent --account=work

# After hours: Personal account
node email.js recent --account=personal
```

## Error Handling

The skill includes robust error handling for:

- **Token expiration** - Automatic refresh with exponential backoff
- **Rate limiting** - Retry logic with appropriate delays
- **Network errors** - Connection timeout handling
- **Permission errors** - Clear messages about missing scopes
- **API errors** - Detailed error messages from Microsoft Graph
- **Account not found** - Helpful error messages with suggestions

## Rate Limits

Microsoft Graph API has rate limits:

- **Per-app limit**: 130,000 requests per hour
- **Per-user limit**: Variable based on workload
- **Throttling**: 429 status code triggers automatic retry

The skill automatically handles throttling with exponential backoff.

## Security Considerations

1. **Token Security**: Tokens stored with restricted file permissions (0600)
2. **Per-Account Isolation**: Each account has separate token storage
3. **Scope Limitation**: Request only the minimum required permissions
4. **Refresh Tokens**: Rotated automatically, old tokens invalidated
5. **Client Secret**: Never logged or exposed; stored with mode 0600
6. **Multi-tenant**: This setup is single-tenant (your organization only)

## Troubleshooting

### Multi-Account Issues

**"No account specified and no default account set"**
```bash
# Set a default account
node accounts.js default work

# Or always specify --account=
node calendar.js today --account=work
```

**"Account not found"**
```bash
# List available accounts
node accounts.js list

# Add the missing account
node accounts.js add <name> <tenant> <client> <secret>
```

**Authentication expired**
```bash
# Check status
node auth.js status --account=work

# Re-authenticate
node auth.js login --account=work
```

### Common Issues

**"AADSTS700016: Application not found in directory"**
- Verify Tenant ID matches your Azure AD tenant
- Ensure app registration wasn't deleted

**"AADSTS65001: User did not consent"**
- Complete the device code flow authentication
- Check Admin Consent if required by organization

**"AADSTS700082: Expired refresh token"**
- Re-authenticate using device code flow
- Check token storage file permissions

**"403 Forbidden"**
- Verify API permissions are granted in Azure
- Check if admin consent is required

See [Setup Guide](references/setup-guide.md) and [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md) for detailed troubleshooting.

## Limitations

- **Attachment size**: Max 4MB per attachment (API limit)
- **Email recipients**: Max 500 recipients per email
- **Calendar events**: Limited to 1,095 days in the future
- **Batch operations**: Max 20 requests per batch

## Command Reference

### Account Management
```bash
node accounts.js list                           # List all accounts
node accounts.js add <name> <tenant> <client> <secret> [email] [desc]
node accounts.js remove <name>                  # Remove account
node accounts.js default <name>                 # Set default
node accounts.js import-legacy                  # Import v1.0.0 setup
```

### Authentication
```bash
node auth.js login [--account=name]            # Authenticate
node auth.js status [--account=name]           # Check status
node auth.js token [--account=name]            # Get access token
```

### Email
```bash
node email.js recent [count] [--account=name]
node email.js search "query" [--account=name]
node email.js from email@domain [--account=name]
node email.js read <id> [--account=name]
```

### Calendar
```bash
node calendar.js today [--account=name]
node calendar.js week [--account=name]
```

### Send & Manage
```bash
node send-email.js send <to> <subject> <body> [--account=name]
node send-email.js reply <message-id> <body> [--account=name]
node cancel-event.js <event-id> [comment] [--account=name]
```

## Resources

### Documentation Files

- [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md) - Complete multi-account usage guide
- [CHANGELOG.md](CHANGELOG.md) - Version history and changes
- [CREDITS.md](CREDITS.md) - Attribution and acknowledgments
- [references/setup-guide.md](references/setup-guide.md) - Azure App Registration walkthrough
- [references/permissions.md](references/permissions.md) - Security and permissions reference

### Microsoft Resources

- **Microsoft Graph API Documentation**: https://learn.microsoft.com/en-us/graph/api/overview
- **Delegated vs Application Permissions**: https://learn.microsoft.com/en-us/graph/auth/auth-concepts
- **Rate Limiting**: https://learn.microsoft.com/en-us/graph/throttling

## Credits

**Original Skill:** office365-connector v1.0.0 from ClawHub Community

**Multi-Account Enhancement (v2.0.0):** Matthew Gordon ([matt@workandthrive.ai](mailto:matt@workandthrive.ai))

Thank you to Matthew Gordon for contributing the multi-account enhancement that makes this skill significantly more useful for consultants, freelancers, and anyone managing multiple work identities!

See [CREDITS.md](CREDITS.md) for complete attribution.

## License

Maintains compatibility with the original skill's licensing. See [CREDITS.md](CREDITS.md) for details.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [2.0.0] - 2026-02-09

### Added - Multi-Account Support

**New Features:**
- Multi-account configuration system
- Per-account authentication and token management
- Account switching via `--account=<name>` flag
- Default account selection
- Legacy single-account import tool
- Comprehensive multi-account documentation

**New Files:**
- `accounts.js` - Account management CLI
- `MULTI-ACCOUNT.md` - Complete usage guide
- `CREDITS.md` - Attribution and acknowledgments
- `CHANGELOG.md` - This file

**Enhanced Files:**
- `auth.js` - Now supports multiple accounts with `--account=` flag
- `email.js` - Multi-account email operations
- `calendar.js` - Multi-account calendar operations
- `send-email.js` - Send from specific accounts
- `cancel-event.js` - Cancel events from specific accounts

### Changed

- Token storage moved from single file to per-account files in `~/.openclaw/auth/office365/`
- Account configuration stored in `~/.openclaw/auth/office365-accounts.json`
- All CLI scripts now accept `--account=<name>` parameter

### Maintained

- Full backward compatibility with v1.0.0
- Environment variable fallback (AZURE_TENANT_ID, AZURE_CLIENT_ID, AZURE_CLIENT_SECRET)
- All original functionality preserved
- No breaking changes for existing single-account users

### Migration

Existing users can:
1. Continue using without changes (environment variables still work)
2. Import existing setup: `node accounts.js import-legacy`
3. Add additional accounts: `node accounts.js add <name> ...`

## [1.0.0] - Original Release

Original Office 365 Connector skill with single-account support.

**Features:**
- OAuth 2.0 Device Code Flow authentication
- Email operations (read, search, send, reply)
- Calendar operations (read events, cancel)
- Contact operations (read, search)
- Automatic token refresh
- Azure App Registration setup guide

### CREDITS.md

# Credits & Attribution

## Original Skill

This skill is an enhanced version of the **Office 365 Connector** skill originally published on ClawHub.

- **Original Skill**: office365-connector v1.0.0
- **Original Author**: ClawHub Community
- **Source**: https://clawhub.com
- **Installed From**: ClawHub Registry

## Enhancements by Matt Gordon

**Version**: 2.0.0 (Multi-Account Enhanced)  
**Date**: February 2026  
**Author**: Matt Gordon (matt@workandthrive.ai)

### What's New in 2.0.0

This enhanced version adds comprehensive multi-account support, allowing users to manage multiple Microsoft 365 identities from a single skill installation.

**Major Additions:**
- Multi-account management system (`accounts.js`)
- Per-account token storage and isolation
- Account switching with `--account=` flag across all operations
- Default account selection
- Legacy single-account import
- Backward compatibility with environment-based configuration

**Enhanced Scripts:**
- `auth.js` - Multi-account authentication
- `email.js` - Multi-account email operations
- `calendar.js` - Multi-account calendar operations
- `send-email.js` - Send from specific accounts
- `cancel-event.js` - Cancel events from specific accounts

**New Documentation:**
- `MULTI-ACCOUNT.md` - Complete multi-account usage guide
- `CREDITS.md` - This file

### Original Code Preserved

All original functionality remains intact and fully compatible. Single-account users can continue using the skill exactly as before, with multi-account features available as optional enhancements.

## License

This enhanced version maintains compatibility with the original skill's licensing and adds no additional restrictions. All enhancements are provided as-is for the OpenClaw community.

## Acknowledgments

Thanks to the original skill creator for providing the foundation for Microsoft Graph API integration with OpenClaw, making this multi-account enhancement possible.

### MULTI-ACCOUNT.md

# Office 365 Multi-Account Guide

The Office 365 connector now supports multiple Microsoft 365 accounts! This lets you manage email, calendar, and contacts across different work identities from a single skill.

## Quick Start

### Import Your Existing Account

If you were already using the Office 365 connector, import your existing setup:

```bash
node accounts.js import-legacy
```

This creates a "primary" account with your existing authentication.

### Add a New Account

```bash
node accounts.js add <name> <tenant-id> <client-id> <client-secret> [email] [description]
```

**Example:**
```bash
node accounts.js add work \
  aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee \
  11111111-2222-3333-4444-555555555555 \
  "YourClientSecretHere~1234567890abcdefghijklmnopqrstuvwxyz" \
  matt@workandthrive.ai \
  "Work and Thrive account"
```

Each account needs its own Azure App Registration (same setup process as before).

### Authenticate Each Account

```bash
node auth.js login --account=work
```

Follow the device code flow to authenticate. The default account doesn't require `--account=`:

```bash
node auth.js login
```

## Account Management

### List All Accounts

```bash
node accounts.js list
```

Output:
```
📧 Office 365 Accounts:

primary [DEFAULT]
  Email: matt@example.com
  Description: Primary work account
  Added: 2/9/2026

work
  Email: matt@workandthrive.ai
  Description: Work and Thrive account
  Added: 2/9/2026
```

### Set Default Account

The default account is used when you don't specify `--account=`:

```bash
node accounts.js default work
```

### Remove an Account

```bash
node accounts.js remove <name>
```

This deletes the account configuration and authentication tokens.

## Using Multiple Accounts

All Office 365 commands now support `--account=<name>`:

### Email

```bash
# Read emails from default account
node email.js recent 10

# Read emails from specific account
node email.js recent 10 --account=work

# Search in specific account
node email.js search "project proposal" --account=primary

# Send from specific account
node send-email.js send to@example.com "Subject" "Body" --account=work
```

### Calendar

```bash
# Today's events (default account)
node calendar.js today

# Today's events (specific account)
node calendar.js today --account=work

# This week (specific account)
node calendar.js week --account=primary
```

### Authentication Status

```bash
# Check default account
node auth.js status

# Check specific account
node auth.js status --account=work
```

## Configuration Files

### Account Configuration
`~/.openclaw/auth/office365-accounts.json`

```json
{
  "default": "primary",
  "accounts": {
    "primary": {
      "tenantId": "e1a61901-e43e-4f6e-96d8-6888de2ceed0",
      "clientId": "72945084-85a2-4845-95f2-50131fc4e615",
      "clientSecret": "...",
      "email": "matt@example.com",
      "description": "Primary work account",
      "addedAt": "2026-02-09T16:00:00.000Z"
    },
    "work": {
      "tenantId": "...",
      "clientId": "...",
      "clientSecret": "...",
      "email": "matt@workandthrive.ai",
      "description": "Work and Thrive account",
      "addedAt": "2026-02-09T17:00:00.000Z"
    }
  }
}
```

### Token Storage
Each account has its own token file:
- `~/.openclaw/auth/office365/primary.json`
- `~/.openclaw/auth/office365/work.json`

Tokens are auto-refreshed when expired.

## Use Cases

### Multiple Work Identities

Perfect when you work across multiple organizations:

```bash
# Check calendar for consulting work
node calendar.js today --account=consulting

# Check emails for startup work
node email.js recent --account=startup

# Send from appropriate identity
node send-email.js send client@example.com "Update" "..." --account=consulting
```

### Personal + Work

Keep personal and work separate:

```bash
# Morning: Check work calendar
node calendar.js today --account=work

# Evening: Check personal email
node email.js recent --account=personal
```

### Delegate Access

Set up separate accounts for:
- Your own mailbox
- Shared mailboxes
- Delegated calendars

Each can be authenticated independently.

## Security

- **Client secrets** are stored in `~/.openclaw/auth/office365-accounts.json` with mode `0600` (owner read/write only)
- **Tokens** are stored in separate files per account with mode `0600`
- **Never commit** these files to version control
- **Rotate secrets** regularly (set calendar reminder for expiration)

## Azure App Registration

Each account needs its own Azure App Registration **OR** you can reuse the same app registration across accounts if they're in the same Azure AD tenant.

### Same Tenant, Multiple Accounts

If both accounts are in the same organization (same tenant ID), you can use the same Client ID and Client Secret for both.

### Different Tenants

If accounts are in different organizations, each needs its own Azure App Registration following the setup guide.

## Backward Compatibility

The skill automatically falls back to environment variables if no account is configured:

- `AZURE_TENANT_ID`
- `AZURE_CLIENT_ID`
- `AZURE_CLIENT_SECRET`

This means existing single-account setups continue working without changes.

## Troubleshooting

### "No account specified and no default account set"

```bash
# Set a default account
node accounts.js default primary

# Or always specify --account=
node calendar.js today --account=work
```

### "Account not found"

```bash
# List available accounts
node accounts.js list

# Add the missing account
node accounts.js add <name> ...
```

### Authentication expired

```bash
# Re-authenticate
node auth.js login --account=work
```

### Token refresh fails

```bash
# Check status
node auth.js status --account=work

# If expired, re-authenticate
node auth.js login --account=work
```

## Commands Reference

### Account Management
```bash
node accounts.js list                           # List all accounts
node accounts.js add <name> <tenant> <client> <secret> [email] [desc]
node accounts.js remove <name>                  # Remove account
node accounts.js default <name>                 # Set default
node accounts.js import-legacy                  # Import old setup
```

### Authentication
```bash
node auth.js login [--account=name]            # Authenticate
node auth.js status [--account=name]           # Check status
node auth.js token [--account=name]            # Get access token
```

### Email
```bash
node email.js recent [count] [--account=name]
node email.js search "query" [--account=name]
node email.js from email@domain [--account=name]
node email.js read <id> [--account=name]
```

### Calendar
```bash
node calendar.js today [--account=name]
node calendar.js week [--account=name]
```

### Send Mail
```bash
node send-email.js send <to> <subject> <body> [--account=name]
node send-email.js reply <message-id> <body> [--account=name]
```

### Cancel Event
```bash
node cancel-event.js <event-id> [comment] [--account=name]
```

---

## Next Steps

1. **Import or add your accounts**
2. **Authenticate each account**
3. **Set a default** for convenience
4. **Test with calendar/email commands**
5. **Update your scripts/workflows** to use `--account=` where needed

Need help? Check the main [SKILL.md](SKILL.md) and [Setup Guide](references/setup-guide.md).

### references/permissions.md

# Microsoft Graph Permissions Reference

This document provides detailed information about each permission requested by the Microsoft Graph skill, what data each permission can access, and security considerations.

## Permission Types

Microsoft Graph supports two permission types:

- **Delegated permissions**: Used by apps with a signed-in user. The app acts on behalf of the user.
- **Application permissions**: Used by apps without a signed-in user (background services).

**This skill uses DELEGATED permissions only** - all operations are performed on behalf of the authenticated user, not as a background service.

## Required Permissions

### User.Read (Default/Required)

**What it does:**
- Sign in and read user profile information
- Required for authentication to work

**Data accessed:**
- Display name
- Email address
- Profile photo
- User ID
- Job title
- Department
- Office location

**Security considerations:**
- Minimum permission required for any Microsoft Graph integration
- Read-only access to basic profile
- Cannot modify user profile

**Example use cases:**
- Displaying "Signed in as: user@example.com"
- Personalizing email signatures

**Risk level:** ⬛️ Low

---

### offline_access (Required)

**What it does:**
- Maintains access to data you have given it access to
- Enables refresh tokens for long-term access without re-authentication

**Data accessed:**
- No direct data access
- Allows token refresh without user interaction

**Security considerations:**
- Essential for production apps to avoid constant re-authentication
- Refresh tokens expire after 90 days of inactivity
- Tokens can be revoked at any time by user or admin

**Example use cases:**
- Checking email without signing in every time
- Background calendar synchronization

**Risk level:** ⬛️ Low

---

### Mail.Read

**What it does:**
- Read emails in all folders
- View email metadata (sender, subject, date)
- Access email body content and attachments

**Data accessed:**
- All emails in user's mailbox
- Email headers (from, to, cc, bcc, subject, date)
- Email body (text and HTML)
- Attachments
- Folder structure
- Message properties (read status, importance, categories)

**Security considerations:**
- **Read-only** - Cannot modify, send, or delete emails
- Provides access to potentially sensitive information
- Includes deleted items and archive folders

**Example use cases:**
- "Show me unread emails from today"
- "Search for emails about the project"
- "What attachments did I receive this week?"

**Risk level:** ⬛️⬛️ Medium

---

### Mail.ReadWrite

**What it does:**
- All capabilities of Mail.Read PLUS:
- Modify email properties (mark as read, flag, categorize)
- Move or copy emails between folders
- Delete emails (moves to Deleted Items)
- Create and update draft emails

**Data accessed:**
- Same as Mail.Read
- Write access to email properties and folder locations

**Security considerations:**
- **Cannot send emails** - requires separate Mail.Send permission
- Can permanently delete from Deleted Items folder
- Can modify email metadata and organization
- Cannot access or modify admin/security controls

**Example use cases:**
- "Mark all emails from sender@example.com as read"
- "Move emails about Project X to a folder"
- "Delete emails older than 6 months"
- "Create a draft email to save for later"

**Risk level:** ⬛️⬛️⬛️ Medium-High

---

### Mail.Send

**What it does:**
- Send emails as the signed-in user
- Send emails with attachments
- Reply to and forward existing emails

**Data accessed:**
- No additional read access
- Only provides send capability

**Security considerations:**
- **Highest impact permission** - can send emails on user's behalf
- No safeguards against sending to wrong recipients
- Sent emails appear to come from the user
- Cannot send as other users or distribution lists
- Subject to same sending limits as user account

**Example use cases:**
- "Send a summary email to team@company.com"
- "Reply to the latest email from john@example.com"
- "Forward this PDF to sarah@example.com"

**Risk level:** ⬛️⬛️⬛️⬛️ High

---

### Calendars.Read

**What it does:**
- View all calendar events
- Read event details (title, location, attendees, time)
- Access calendar properties

**Data accessed:**
- All calendars user has access to
- Event details (subject, location, start, end, time zone)
- Attendee information
- Meeting organizer
- Recurrence patterns
- Event categories and properties

**Security considerations:**
- **Read-only** - Cannot create, modify, or delete events
- Includes private/confidential event details
- Access to meeting attendee email addresses
- Can view events from shared calendars

**Example use cases:**
- "What meetings do I have tomorrow?"
- "Check my availability next Tuesday"
- "Show me all events with Jane this month"

**Risk level:** ⬛️⬛️ Medium

---

### Calendars.ReadWrite

**What it does:**
- All capabilities of Calendars.Read PLUS:
- Create new calendar events
- Update existing events
- Delete events
- Respond to meeting invitations
- Manage calendar permissions

**Data accessed:**
- Same as Calendars.Read
- Write access to all calendar operations

**Security considerations:**
- Can create/modify/delete any event user has access to
- Can accept or decline meetings on user's behalf
- Changes to recurring events affect all instances
- Can make events private or public
- Cannot access other users' private calendars without permission

**Example use cases:**
- "Schedule a meeting with john@example.com for next Monday at 2pm"
- "Cancel my 3pm meeting tomorrow"
- "Move my Friday meeting to Thursday"
- "Accept all meeting invitations from this week"

**Risk level:** ⬛️⬛️⬛️ Medium-High

---

### Contacts.Read

**What it does:**
- Read contacts from user's contact folders
- View contact details (name, email, phone, address)
- Access contact groups

**Data accessed:**
- All contacts user has access to
- Contact properties (name, emails, phones, addresses)
- Company information
- Job titles
- Notes and custom fields
- Contact photos

**Security considerations:**
- **Read-only** - Cannot create, modify, or delete contacts
- Access to potentially sensitive personal information
- Includes business and personal contact details
- Can view contacts from shared contact folders

**Example use cases:**
- "Find contact information for Sarah Johnson"
- "Show me all contacts from Microsoft"
- "What's John's phone number?"

**Risk level:** ⬛️⬛️ Medium

---

### Contacts.ReadWrite

**What it does:**
- All capabilities of Contacts.Read PLUS:
- Create new contacts
- Update existing contacts
- Delete contacts
- Manage contact folders
- Update contact photos

**Data accessed:**
- Same as Contacts.Read
- Write access to all contact operations

**Security considerations:**
- Can modify or delete any contact user has access to
- Can create contacts with any information
- Changes are permanent (no built-in undo)
- Cannot access other users' private contacts without permission

**Example use cases:**
- "Add Mike Williams as a contact: mike@example.com"
- "Update Sarah's phone number to 555-1234"
- "Delete all contacts from Contoso company"
- "Create a contact group for my project team"

**Risk level:** ⬛️⬛️⬛️ Medium-High

---

## Permission Combinations

### Minimal Setup (Read-Only)
If you only need to **read** data without making changes:
- User.Read
- offline_access
- Mail.Read
- Calendars.Read
- Contacts.Read

**Use cases:** Reporting, search, analytics, dashboards

---

### Standard Setup (Read + Write)
For full functionality including creating/modifying data:
- User.Read
- offline_access
- Mail.Read
- Mail.ReadWrite
- Mail.Send
- Calendars.Read
- Calendars.ReadWrite
- Contacts.Read
- Contacts.ReadWrite

**Use cases:** Full email/calendar/contact management, automation, workflows

---

### Email-Only Setup
If you only need email capabilities:
- User.Read
- offline_access
- Mail.Read
- Mail.ReadWrite (optional)
- Mail.Send (optional)

**Use cases:** Email monitoring, automated replies, email organization

---

### Calendar-Only Setup
If you only need calendar capabilities:
- User.Read
- offline_access
- Calendars.Read
- Calendars.ReadWrite (optional)

**Use cases:** Meeting scheduling, availability checking, calendar synchronization

---

## Security Best Practices

### 1. Principle of Least Privilege
Only request permissions you actually need:
- Need read-only access? Don't request ReadWrite
- Only using email? Don't request Calendar/Contacts permissions
- Review periodically and remove unused permissions

### 2. User Transparency
- Clearly explain why each permission is needed
- Show users what data will be accessed
- Provide opt-out for optional features

### 3. Data Handling
- Don't store sensitive email/calendar/contact data unnecessarily
- Encrypt data at rest if storing locally
- Follow data retention policies
- Delete tokens when no longer needed

### 4. Monitoring & Auditing
- Monitor Azure AD sign-in logs regularly
- Review Microsoft Graph API usage
- Alert on unusual access patterns
- Keep audit trail of operations

### 5. Token Security
- Store tokens securely (encrypted, restricted permissions)
- Never expose tokens in logs or error messages
- Rotate client secrets regularly
- Revoke tokens immediately if compromised

## Permission Comparison: Delegated vs Application

**This skill uses DELEGATED permissions**, but here's the key difference:

| Aspect | Delegated (This Skill) | Application (Not Used) |
|--------|------------------------|------------------------|
| User context | Acts as signed-in user | Acts as application itself |
| Data access | Only user's own data | All users' data in organization |
| Authentication | User signs in | No user sign-in required |
| Consent | User consent required | Admin consent required |
| Risk level | Medium | High |
| Use case | Personal automation | Background services, admin tools |

**Why delegated is safer:**
- Scoped to individual user's data only
- User explicitly authorizes access
- No access to other users' data
- Easier to revoke (user or admin can remove access)

## Revoking Access

Users can revoke access at any time:

1. Visit https://myaccount.microsoft.com/
2. Click **Privacy** → **Apps and services**
3. Find the app (e.g., "OpenClaw Microsoft Graph Integration")
4. Click **Revoke access**

Alternatively, administrators can revoke access in Azure AD.

## Admin Consent Requirements

Some organizations require **admin consent** for apps to access Microsoft Graph:

**When admin consent is needed:**
- Organization has configured Azure AD to require admin approval
- App requests sensitive permissions (varies by org policy)
- App is published to app gallery

**How to check if needed:**
- Azure Portal → App registrations → Your app → API permissions
- Look for "Admin consent required" in Status column

**Getting admin consent:**
- Request IT admin to grant consent via Azure Portal
- Or send admin consent URL (see setup guide)

## Additional Resources

- **Microsoft Graph permissions reference**: https://learn.microsoft.com/en-us/graph/permissions-reference
- **Best practices for permissions**: https://learn.microsoft.com/en-us/graph/permissions-overview
- **Delegated vs application permissions**: https://learn.microsoft.com/en-us/graph/auth/auth-concepts
- **Consent framework**: https://learn.microsoft.com/en-us/azure/active-directory/develop/consent-framework

## FAQ

**Q: Can this app read other users' emails?**
A: No. Delegated permissions only grant access to the signed-in user's own data.

**Q: Can the app send emails without my knowledge?**
A: The app can send emails on your behalf, but only when you explicitly ask it to. All sent emails appear in your Sent Items folder.

**Q: What happens if I revoke access?**
A: The app immediately loses access to your data. Stored tokens become invalid. You'll need to re-authenticate if you want to use the app again.

**Q: Can this app access my OneDrive or SharePoint files?**
A: No. This skill only requests email, calendar, and contact permissions. File access requires separate permissions (Files.Read, Files.ReadWrite, etc.).

**Q: How long do tokens last?**
A: Access tokens expire after 1 hour. Refresh tokens typically last 90 days but are automatically refreshed as long as you use the app regularly.

**Q: Is this secure?**
A: When configured properly, yes. The OAuth 2.0 protocol is industry-standard and secure. Follow the security best practices in this document and the setup guide.

**Q: Can my IT admin see what the app is doing?**
A: Yes. Administrators can view sign-in logs and API usage in Azure AD. This is actually a security feature that helps detect unauthorized access.

### references/setup-guide.md

# Microsoft Graph Azure App Registration Setup Guide

This guide provides step-by-step instructions for creating and configuring an Azure App Registration to use with the Microsoft Graph skill.

## Time Required

**Estimated time:** 10-15 minutes

## Prerequisites

- Microsoft account with access to Azure Portal
- Azure Active Directory (Azure AD) tenant
  - If you have Microsoft 365, you already have this
  - Personal Microsoft accounts need an Azure AD tenant (free tier available)
- Administrator permissions (or ability to request admin consent)

## Step 1: Access Azure Portal

1. Navigate to https://portal.azure.com
2. Sign in with your Microsoft account
3. Confirm you're in the correct directory (top-right corner)
   - If managing multiple tenants, switch to the correct one

## Step 2: Create App Registration

1. In Azure Portal, search for "App registrations" in the top search bar
2. Click **+ New registration**

3. **Configure the registration:**
   - **Name**: Enter a descriptive name
     - Example: "OpenClaw Microsoft Graph Integration"
   - **Supported account types**: Select one:
     - ✅ **"Accounts in this organizational directory only (Single tenant)"** (Recommended for most users)
     - "Accounts in any organizational directory (Multi-tenant)" (For cross-organization)
     - ❌ "Personal Microsoft accounts" (Not compatible with this skill)
   - **Redirect URI**: Leave blank (not needed for device code flow)
   
4. Click **Register**

## Step 3: Copy Application IDs

After registration, you'll see the Overview page.

**Copy these values** (you'll need them later):

1. **Application (client) ID**
   - Example: `12345678-1234-1234-1234-123456789abc`
   - This is your `AZURE_CLIENT_ID`

2. **Directory (tenant) ID**
   - Example: `87654321-4321-4321-4321-cba987654321`
   - This is your `AZURE_TENANT_ID`

**Store these safely** - you'll add them to OpenClaw configuration later.

## Step 4: Create Client Secret

1. In the left sidebar, click **Certificates & secrets**
2. Click **+ New client secret**
3. **Configure the secret:**
   - **Description**: Enter a description
     - Example: "OpenClaw production secret"
   - **Expires**: Choose expiration
     - ✅ **24 months** (Recommended - balance of security and maintenance)
     - 6 months / 12 months / Custom (More secure, requires more frequent renewal)
4. Click **Add**

**⚠️ IMPORTANT:** The secret **Value** is displayed ONLY ONCE!

- **Copy the "Value" immediately** (not the "Secret ID")
- Example: `AbC1~dEf2GhI3jKl4MnO5pQr6StU7vWx8YzA9bCd0`
- This is your `AZURE_CLIENT_SECRET`
- If you lose it, you must create a new secret

## Step 5: Configure API Permissions

1. In the left sidebar, click **API permissions**
2. You'll see `User.Read` already granted by default
3. Click **+ Add a permission**

**Add each of the following permissions:**

### For Email Support:
1. Click **Microsoft Graph** → **Delegated permissions**
2. Search for and select:
   - `Mail.Read`
   - `Mail.ReadWrite`
   - `Mail.Send`
3. Click **Add permissions**

### For Calendar Support:
1. Click **+ Add a permission** → **Microsoft Graph** → **Delegated permissions**
2. Search for and select:
   - `Calendars.Read`
   - `Calendars.ReadWrite`
3. Click **Add permissions**

### For Contacts Support:
1. Click **+ Add a permission** → **Microsoft Graph** → **Delegated permissions**
2. Search for and select:
   - `Contacts.Read`
   - `Contacts.ReadWrite`
3. Click **Add permissions**

### For Token Refresh (Required):
1. Click **+ Add a permission** → **Microsoft Graph** → **Delegated permissions**
2. Search for and select:
   - `offline_access`
3. Click **Add permissions**

**Final permission list should include:**
- User.Read (default)
- Mail.Read
- Mail.ReadWrite
- Mail.Send
- Calendars.Read
- Calendars.ReadWrite
- Contacts.Read
- Contacts.ReadWrite
- offline_access

## Step 6: Grant Admin Consent (If Required)

**Check if admin consent is needed:**

Look at the "Status" column for each permission:
- ✅ Green checkmark = Consent granted
- ⚠️ "Not granted" = Admin consent required

**If admin consent is required:**

### Option A: You have admin rights
1. Click **Grant admin consent for [Your Organization]**
2. Click **Yes** to confirm
3. All permissions should now show green checkmarks

### Option B: Request admin consent
1. Copy the app's consent URL:
   - Format: `https://login.microsoftonline.com/{tenant-id}/adminconsent?client_id={client-id}`
   - Replace `{tenant-id}` with your Directory (tenant) ID
   - Replace `{client-id}` with your Application (client) ID
2. Send this URL to your IT administrator
3. Wait for admin approval
4. Refresh the API permissions page to check status

**Note:** If your organization requires admin consent, the app won't work until consent is granted.

## Step 7: Enable Public Client Flow

1. In the left sidebar, click **Authentication**
2. Scroll down to **Advanced settings** → **Allow public client flows**
3. Toggle **Enable the following mobile and desktop flows** to **Yes**
4. Click **Save** at the top

**Why this is needed:** The device code flow requires public client flow to be enabled.

## Step 8: Configure OpenClaw

Now that Azure setup is complete, configure OpenClaw with your credentials.

### Option A: Environment Variables

```bash
export AZURE_TENANT_ID="your-tenant-id-here"
export AZURE_CLIENT_ID="your-client-id-here"
export AZURE_CLIENT_SECRET="your-client-secret-here"
```

### Option B: OpenClaw Config File

Edit your OpenClaw configuration (`~/.openclaw/openclaw.json` or via `/config` command):

```json
{
  "env": {
    "vars": {
      "AZURE_TENANT_ID": "your-tenant-id-here",
      "AZURE_CLIENT_ID": "your-client-id-here",
      "AZURE_CLIENT_SECRET": "your-client-secret-here"
    }
  }
}
```

**⚠️ Security note:** 
- Client secrets are sensitive - treat them like passwords
- Don't commit secrets to version control
- Restrict file permissions: `chmod 600 ~/.openclaw/openclaw.json`

## Step 9: First Authentication

When you first use the Microsoft Graph skill:

1. OpenClaw will display a device code and URL
2. Open the URL in your browser: https://microsoft.com/devicelogin
3. Enter the device code shown
4. Sign in with your Microsoft account
5. Review and accept the permission consent screen
6. Return to OpenClaw - authentication complete!

**Token storage:** Tokens are saved to `~/.openclaw/auth/microsoft-graph.json` and automatically refreshed.

## Verification Checklist

Before testing, verify:

- ✅ App registration created in Azure Portal
- ✅ Application (client) ID copied
- ✅ Directory (tenant) ID copied
- ✅ Client secret created and value copied
- ✅ All 9 permissions added (User.Read, Mail.*, Calendars.*, Contacts.*, offline_access)
- ✅ Admin consent granted (if required)
- ✅ Public client flow enabled
- ✅ Credentials added to OpenClaw config
- ✅ First authentication completed successfully

## Troubleshooting

### "AADSTS700016: Application not found in directory"

**Cause:** Tenant ID doesn't match the app registration tenant.

**Solution:**
1. Verify you're signed in to the correct Azure AD tenant
2. Check the Directory (tenant) ID matches
3. Ensure the app wasn't deleted

### "AADSTS7000215: Invalid client secret provided"

**Cause:** Client secret is incorrect or expired.

**Solution:**
1. Generate a new client secret in Azure Portal
2. Update OpenClaw configuration with new secret
3. Verify you copied the secret "Value", not "Secret ID"

### "AADSTS65001: The user or administrator has not consented"

**Cause:** Permissions haven't been granted yet.

**Solution:**
1. Complete the device code flow authentication
2. Accept the consent screen
3. If admin consent is required, request it from your IT admin

### "AADSTS700082: The refresh token has expired"

**Cause:** Refresh token validity expired (typical after 90 days of inactivity).

**Solution:**
1. Delete `~/.openclaw/auth/microsoft-graph.json`
2. Re-authenticate using device code flow

### "AADSTS50020: User account from identity provider does not exist in tenant"

**Cause:** Trying to use a personal Microsoft account with single-tenant app.

**Solution:**
1. Either use a work/school account
2. Or re-create the app registration with multi-tenant support

### "Insufficient privileges to complete the operation"

**Cause:** One or more required permissions are missing.

**Solution:**
1. Go to Azure Portal → App registrations → API permissions
2. Verify all required permissions are listed
3. Check that admin consent is granted (green checkmarks)
4. Re-authenticate if permissions were added after initial login

### "Request rate is large"

**Cause:** Hitting Microsoft Graph rate limits.

**Solution:**
- Wait for rate limit to reset (typically 1 hour)
- The skill automatically retries with exponential backoff
- Consider reducing request frequency

## Security Best Practices

1. **Rotate secrets regularly**
   - Set calendar reminder for secret expiration
   - Generate new secret before old one expires
   - Update OpenClaw config with new secret

2. **Use least privilege**
   - Only request permissions you actually need
   - Remove unused permissions

3. **Monitor app usage**
   - Azure Portal → App registrations → Your app → Sign-in logs
   - Review for suspicious activity

4. **Secure token storage**
   - Tokens stored at `~/.openclaw/auth/microsoft-graph.json`
   - File permissions should be 600 (owner read/write only)
   - Never commit token file to version control

5. **Use Azure AD Conditional Access** (if available)
   - Require MFA for sensitive operations
   - Restrict access by IP range
   - Monitor sign-in risk

## Additional Resources

- **Azure App Registration docs**: https://learn.microsoft.com/en-us/azure/active-directory/develop/quickstart-register-app
- **Microsoft Graph permissions reference**: https://learn.microsoft.com/en-us/graph/permissions-reference
- **Device code flow**: https://learn.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-device-code
- **Token lifetime**: https://learn.microsoft.com/en-us/azure/active-directory/develop/active-directory-configurable-token-lifetimes

## Support

If you encounter issues not covered in this guide:

1. Check Azure Portal → Azure Active Directory → Sign-in logs for error details
2. Review Microsoft Graph API error codes: https://learn.microsoft.com/en-us/graph/errors
3. Consult OpenClaw documentation
4. Reach out to your organization's IT support for admin consent issues


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tirandagan",
  "slug": "office365-connector",
  "displayName": "Office 365 Connector",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1770703158657,
    "commit": "https://github.com/openclaw/skills/commit/5970715fefb33484d748e0b6039966f8d3760dc1"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770513326341,
      "commit": "https://github.com/openclaw/skills/commit/cbab8caf6e0f9a6a2fa9a15d83d22ed04b23f2de"
    }
  ]
}
```

### accounts.js

```javascript
#!/usr/bin/env node
/**
 * Office 365 Multi-Account Management
 * Handles configuration and switching between multiple Microsoft 365 accounts
 */

const fs = require('fs');
const path = require('path');

const ACCOUNTS_CONFIG_PATH = path.join(process.env.HOME, '.openclaw', 'auth', 'office365-accounts.json');
const ACCOUNTS_DIR = path.join(process.env.HOME, '.openclaw', 'auth', 'office365');

// Ensure directories exist
function ensureDirectories() {
  const authDir = path.dirname(ACCOUNTS_CONFIG_PATH);
  if (!fs.existsSync(authDir)) {
    fs.mkdirSync(authDir, { recursive: true, mode: 0o700 });
  }
  if (!fs.existsSync(ACCOUNTS_DIR)) {
    fs.mkdirSync(ACCOUNTS_DIR, { recursive: true, mode: 0o700 });
  }
}

/**
 * Load accounts configuration
 */
function loadAccounts() {
  ensureDirectories();
  
  if (!fs.existsSync(ACCOUNTS_CONFIG_PATH)) {
    return {
      default: null,
      accounts: {}
    };
  }
  
  try {
    const data = fs.readFileSync(ACCOUNTS_CONFIG_PATH, 'utf8');
    return JSON.parse(data);
  } catch (e) {
    console.error('Failed to load accounts config:', e.message);
    return {
      default: null,
      accounts: {}
    };
  }
}

/**
 * Save accounts configuration
 */
function saveAccounts(config) {
  ensureDirectories();
  fs.writeFileSync(ACCOUNTS_CONFIG_PATH, JSON.stringify(config, null, 2), { mode: 0o600 });
}

/**
 * Get account token path
 */
function getAccountTokenPath(accountName) {
  return path.join(ACCOUNTS_DIR, `${accountName}.json`);
}

/**
 * Add or update account
 */
function addAccount(name, tenantId, clientId, clientSecret, options = {}) {
  const config = loadAccounts();
  
  config.accounts[name] = {
    tenantId,
    clientId,
    clientSecret,
    email: options.email || null,
    description: options.description || null,
    addedAt: config.accounts[name]?.addedAt || new Date().toISOString()
  };
  
  // Set as default if it's the first account
  if (!config.default) {
    config.default = name;
  }
  
  saveAccounts(config);
  return config.accounts[name];
}

/**
 * Remove account
 */
function removeAccount(name) {
  const config = loadAccounts();
  
  if (!config.accounts[name]) {
    throw new Error(`Account "${name}" not found`);
  }
  
  // Remove token file
  const tokenPath = getAccountTokenPath(name);
  if (fs.existsSync(tokenPath)) {
    fs.unlinkSync(tokenPath);
  }
  
  // Remove from config
  delete config.accounts[name];
  
  // Clear default if it was this account
  if (config.default === name) {
    config.default = Object.keys(config.accounts)[0] || null;
  }
  
  saveAccounts(config);
}

/**
 * Set default account
 */
function setDefault(name) {
  const config = loadAccounts();
  
  if (!config.accounts[name]) {
    throw new Error(`Account "${name}" not found`);
  }
  
  config.default = name;
  saveAccounts(config);
}

/**
 * Get account details
 */
function getAccount(name) {
  const config = loadAccounts();
  
  // If no name provided, use default
  if (!name) {
    name = config.default;
  }
  
  if (!name) {
    throw new Error('No account specified and no default account set');
  }
  
  const account = config.accounts[name];
  if (!account) {
    throw new Error(`Account "${name}" not found`);
  }
  
  return {
    name,
    ...account,
    tokenPath: getAccountTokenPath(name)
  };
}

/**
 * List all accounts
 */
function listAccounts() {
  const config = loadAccounts();
  return {
    default: config.default,
    accounts: Object.keys(config.accounts).map(name => ({
      name,
      isDefault: name === config.default,
      ...config.accounts[name]
    }))
  };
}

/**
 * Import from legacy single-account setup
 */
function importLegacy() {
  const legacyTokenPath = path.join(process.env.HOME, '.openclaw', 'auth', 'microsoft-graph.json');
  
  if (!fs.existsSync(legacyTokenPath)) {
    return null;
  }
  
  const config = loadAccounts();
  
  // Check if already imported
  if (Object.keys(config.accounts).length > 0) {
    return null;
  }
  
  // Get credentials from environment
  const tenantId = process.env.AZURE_TENANT_ID;
  const clientId = process.env.AZURE_CLIENT_ID;
  const clientSecret = process.env.AZURE_CLIENT_SECRET;
  
  if (!tenantId || !clientId || !clientSecret) {
    console.log('⚠️  Legacy token file found but no credentials in environment');
    return null;
  }
  
  // Add as "primary" account
  addAccount('primary', tenantId, clientId, clientSecret, {
    description: 'Imported from legacy setup'
  });
  
  // Move token file
  const newTokenPath = getAccountTokenPath('primary');
  fs.copyFileSync(legacyTokenPath, newTokenPath);
  fs.unlinkSync(legacyTokenPath);
  
  console.log('✅ Imported legacy account as "primary"');
  return 'primary';
}

// CLI usage
if (require.main === module) {
  const command = process.argv[2];
  const args = process.argv.slice(3);
  
  try {
    if (command === 'list') {
      const result = listAccounts();
      console.log('📧 Office 365 Accounts:\n');
      
      if (result.accounts.length === 0) {
        console.log('No accounts configured.');
        console.log('\nAdd an account with:');
        console.log('  node accounts.js add <name> <tenant-id> <client-id> <client-secret>');
      } else {
        result.accounts.forEach(acc => {
          const defaultMarker = acc.isDefault ? ' [DEFAULT]' : '';
          console.log(`${acc.name}${defaultMarker}`);
          if (acc.email) console.log(`  Email: ${acc.email}`);
          if (acc.description) console.log(`  Description: ${acc.description}`);
          console.log(`  Added: ${new Date(acc.addedAt).toLocaleDateString()}`);
          console.log('');
        });
      }
      
    } else if (command === 'add') {
      if (args.length < 4) {
        console.log('Usage: node accounts.js add <name> <tenant-id> <client-id> <client-secret> [email] [description]');
        process.exit(1);
      }
      
      const [name, tenantId, clientId, clientSecret, email, description] = args;
      addAccount(name, tenantId, clientId, clientSecret, { email, description });
      console.log(`✅ Added account "${name}"`);
      
    } else if (command === 'remove') {
      if (args.length < 1) {
        console.log('Usage: node accounts.js remove <name>');
        process.exit(1);
      }
      
      removeAccount(args[0]);
      console.log(`✅ Removed account "${args[0]}"`);
      
    } else if (command === 'default') {
      if (args.length < 1) {
        console.log('Usage: node accounts.js default <name>');
        process.exit(1);
      }
      
      setDefault(args[0]);
      console.log(`✅ Set "${args[0]}" as default account`);
      
    } else if (command === 'import-legacy') {
      const result = importLegacy();
      if (!result) {
        console.log('No legacy setup found or already imported');
      }
      
    } else {
      console.log('Office 365 Multi-Account Management\n');
      console.log('Commands:');
      console.log('  list                      - List all accounts');
      console.log('  add <name> ...            - Add new account');
      console.log('  remove <name>             - Remove account');
      console.log('  default <name>            - Set default account');
      console.log('  import-legacy             - Import from single-account setup');
      process.exit(1);
    }
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

module.exports = {
  loadAccounts,
  saveAccounts,
  addAccount,
  removeAccount,
  setDefault,
  getAccount,
  listAccounts,
  getAccountTokenPath,
  importLegacy
};
```

### auth.js

```javascript
#!/usr/bin/env node
/**
 * Microsoft Graph OAuth 2.0 Device Code Flow Authentication
 * Handles token acquisition, refresh, and storage
 * Supports multiple accounts
 */

const https = require('https');
const fs = require('fs');
const path = require('path');
const { getAccount } = require('./accounts.js');

const SCOPES = [
  'User.Read',
  'Mail.Read',
  'Mail.ReadWrite',
  'Mail.Send',
  'Calendars.Read',
  'Calendars.ReadWrite',
  'Contacts.Read',
  'Contacts.ReadWrite',
  'offline_access'
].join(' ');

/**
 * Get account configuration
 */
function getAccountConfig(accountName) {
  try {
    return getAccount(accountName);
  } catch (error) {
    // Fallback to environment variables for backward compatibility
    const tenantId = process.env.AZURE_TENANT_ID;
    const clientId = process.env.AZURE_CLIENT_ID;
    const clientSecret = process.env.AZURE_CLIENT_SECRET;
    
    if (!tenantId || !clientId || !clientSecret) {
      throw new Error('No account configured and no credentials in environment. Run: node accounts.js add <name> ...');
    }
    
    // Return legacy format
    return {
      name: 'legacy',
      tenantId,
      clientId,
      clientSecret,
      tokenPath: path.join(process.env.HOME, '.openclaw', 'auth', 'microsoft-graph.json')
    };
  }
}

/**
 * Make HTTPS request
 */
function httpsRequest(url, options = {}) {
  return new Promise((resolve, reject) => {
    const urlObj = new URL(url);
    const reqOptions = {
      hostname: urlObj.hostname,
      path: urlObj.pathname + urlObj.search,
      method: options.method || 'GET',
      headers: options.headers || {}
    };

    const req = https.request(reqOptions, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', () => {
        try {
          const parsed = JSON.parse(data);
          if (res.statusCode >= 400) {
            reject(new Error(`HTTP ${res.statusCode}: ${parsed.error_description || parsed.error || data}`));
          } else {
            resolve(parsed);
          }
        } catch (e) {
          reject(new Error(`Failed to parse response: ${data}`));
        }
      });
    });

    req.on('error', reject);
    
    if (options.body) {
      req.write(options.body);
    }
    
    req.end();
  });
}

/**
 * Request device code
 */
async function requestDeviceCode(accountConfig) {
  const authority = `https://login.microsoftonline.com/${accountConfig.tenantId}`;
  const url = `${authority}/oauth2/v2.0/devicecode`;
  const body = new URLSearchParams({
    client_id: accountConfig.clientId,
    scope: SCOPES
  }).toString();

  return httpsRequest(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
      'Content-Length': Buffer.byteLength(body)
    },
    body
  });
}

/**
 * Poll for token
 */
async function pollForToken(deviceCode, accountConfig) {
  const authority = `https://login.microsoftonline.com/${accountConfig.tenantId}`;
  const url = `${authority}/oauth2/v2.0/token`;
  const body = new URLSearchParams({
    grant_type: 'urn:ietf:params:oauth:grant-type:device_code',
    client_id: accountConfig.clientId,
    device_code: deviceCode
  }).toString();

  return httpsRequest(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
      'Content-Length': Buffer.byteLength(body)
    },
    body
  });
}

/**
 * Refresh access token
 */
async function refreshAccessToken(refreshToken, accountConfig) {
  const authority = `https://login.microsoftonline.com/${accountConfig.tenantId}`;
  const url = `${authority}/oauth2/v2.0/token`;
  
  // Build request params - only include client_secret for confidential clients
  const params = {
    grant_type: 'refresh_token',
    client_id: accountConfig.clientId,
    refresh_token: refreshToken,
    scope: SCOPES
  };
  
  // Only include client_secret if it exists (for confidential client apps)
  // Public clients (device code flow) should NOT include it
  if (accountConfig.clientSecret && accountConfig.clientSecret !== '') {
    // Don't include it - public clients fail with client_secret
  }
  
  const body = new URLSearchParams(params).toString();

  return httpsRequest(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
      'Content-Length': Buffer.byteLength(body)
    },
    body
  });
}

/**
 * Save tokens to file
 */
function saveTokens(tokens, accountConfig) {
  const data = {
    access_token: tokens.access_token,
    refresh_token: tokens.refresh_token,
    expires_at: Date.now() + (tokens.expires_in * 1000),
    scope: tokens.scope
  };
  
  const tokenDir = path.dirname(accountConfig.tokenPath);
  if (!fs.existsSync(tokenDir)) {
    fs.mkdirSync(tokenDir, { recursive: true, mode: 0o700 });
  }
  
  fs.writeFileSync(accountConfig.tokenPath, JSON.stringify(data, null, 2), { mode: 0o600 });
  return data;
}

/**
 * Load tokens from file
 */
function loadTokens(accountConfig) {
  if (!fs.existsSync(accountConfig.tokenPath)) {
    return null;
  }
  
  try {
    const data = fs.readFileSync(accountConfig.tokenPath, 'utf8');
    return JSON.parse(data);
  } catch (e) {
    console.error('Failed to load tokens:', e.message);
    return null;
  }
}

/**
 * Get valid access token (with auto-refresh)
 */
async function getAccessToken(accountName = null) {
  const accountConfig = getAccountConfig(accountName);
  const tokens = loadTokens(accountConfig);
  
  if (!tokens) {
    throw new Error(`Not authenticated for account "${accountConfig.name}". Run authentication first.`);
  }
  
  // Check if token is expired (with 5 minute buffer)
  if (tokens.expires_at < Date.now() + (5 * 60 * 1000)) {
    console.error('Token expired, refreshing...');
    const refreshed = await refreshAccessToken(tokens.refresh_token, accountConfig);
    return saveTokens(refreshed, accountConfig).access_token;
  }
  
  return tokens.access_token;
}

/**
 * Main authentication flow
 */
async function authenticate(accountName = null) {
  const accountConfig = getAccountConfig(accountName);
  
  console.log(`Starting Microsoft Graph authentication for account "${accountConfig.name}"...\n`);
  
  // Check for existing valid tokens
  const existingTokens = loadTokens(accountConfig);
  if (existingTokens && existingTokens.expires_at > Date.now()) {
    console.log('✅ Already authenticated! Token is valid.');
    return existingTokens;
  }
  
  // Request device code
  console.log('Requesting device code...');
  const deviceCodeResponse = await requestDeviceCode(accountConfig);
  
  console.log('\n' + '='.repeat(60));
  console.log('📱 AUTHENTICATION REQUIRED');
  console.log('='.repeat(60));
  console.log(`\n1. Open this URL: ${deviceCodeResponse.verification_uri}`);
  console.log(`\n2. Enter this code: ${deviceCodeResponse.user_code}`);
  console.log(`\n3. Sign in with your Microsoft account`);
  console.log(`\n4. Approve the requested permissions`);
  console.log('\n' + '='.repeat(60) + '\n');
  console.log('Waiting for authentication...');
  
  // Poll for token
  const interval = deviceCodeResponse.interval * 1000;
  const expiresAt = Date.now() + (deviceCodeResponse.expires_in * 1000);
  
  while (Date.now() < expiresAt) {
    await new Promise(resolve => setTimeout(resolve, interval));
    
    try {
      const tokenResponse = await pollForToken(deviceCodeResponse.device_code, accountConfig);
      const saved = saveTokens(tokenResponse, accountConfig);
      
      console.log('\n✅ Authentication successful!');
      console.log(`Token expires: ${new Date(saved.expires_at).toLocaleString()}`);
      console.log(`Tokens saved to: ${accountConfig.tokenPath}\n`);
      
      return saved;
    } catch (error) {
      if (error.message.includes('authorization_pending') || error.message.includes('AADSTS70016')) {
        // Still waiting...
        process.stderr.write('.');
      } else if (error.message.includes('authorization_declined')) {
        throw new Error('User declined authorization');
      } else if (error.message.includes('expired_token') || error.message.includes('AADSTS70019')) {
        throw new Error('Device code expired - please try again');
      } else {
        throw error;
      }
    }
  }
  
  throw new Error('Authentication timed out');
}

// CLI usage
if (require.main === module) {
  const command = process.argv[2];
  const accountArg = process.argv.find(arg => arg.startsWith('--account='));
  const accountName = accountArg ? accountArg.split('=')[1] : null;
  
  if (command === 'login') {
    authenticate(accountName).catch(err => {
      console.error('\n❌ Authentication failed:', err.message);
      process.exit(1);
    });
  } else if (command === 'status') {
    try {
      const accountConfig = getAccountConfig(accountName);
      const tokens = loadTokens(accountConfig);
      
      console.log(`Account: ${accountConfig.name}`);
      
      if (!tokens) {
        console.log('Status: ❌ Not authenticated');
        process.exit(1);
      }
      
      const expired = tokens.expires_at < Date.now();
      console.log(`Status: ${expired ? '⚠️  Expired' : '✅ Valid'}`);
      console.log(`Expires: ${new Date(tokens.expires_at).toLocaleString()}`);
      console.log(`Scopes: ${tokens.scope}`);
      process.exit(expired ? 1 : 0);
    } catch (err) {
      console.error('❌ Error:', err.message);
      process.exit(1);
    }
  } else if (command === 'token') {
    getAccessToken(accountName)
      .then(token => {
        console.log(token);
        process.exit(0);
      })
      .catch(err => {
        console.error('❌ Failed to get token:', err.message);
        process.exit(1);
      });
  } else {
    console.log('Usage:');
    console.log('  node auth.js login [--account=name]   - Authenticate with Microsoft');
    console.log('  node auth.js status [--account=name]  - Check authentication status');
    console.log('  node auth.js token [--account=name]   - Get current access token');
    console.log('\nIf --account is not specified, the default account is used.');
    process.exit(1);
  }
}

module.exports = {
  authenticate,
  getAccessToken,
  loadTokens,
  saveTokens,
  refreshAccessToken
};
```

### calendar.js

```javascript
#!/usr/bin/env node
/**
 * Microsoft Graph Calendar Operations
 */

const https = require('https');
const { getAccessToken } = require('./auth.js');

/**
 * Make Graph API request
 */
function graphRequest(path, accessToken, options = {}) {
  return new Promise((resolve, reject) => {
    const reqOptions = {
      hostname: 'graph.microsoft.com',
      path: path,
      method: options.method || 'GET',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json',
        ...options.headers
      }
    };

    const req = https.request(reqOptions, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', () => {
        try {
          const parsed = JSON.parse(data);
          if (res.statusCode >= 400) {
            reject(new Error(`HTTP ${res.statusCode}: ${parsed.error?.message || data}`));
          } else {
            resolve(parsed);
          }
        } catch (e) {
          reject(new Error(`Failed to parse response: ${data}`));
        }
      });
    });

    req.on('error', reject);
    
    if (options.body) {
      req.write(JSON.stringify(options.body));
    }
    
    req.end();
  });
}

/**
 * Get calendar events for a date range
 */
async function getEvents(startDate, endDate, accountName = null) {
  const token = await getAccessToken(accountName);
  
  const startISO = startDate.toISOString();
  const endISO = endDate.toISOString();
  
  const path = `/v1.0/me/calendarview?startDateTime=${encodeURIComponent(startISO)}&endDateTime=${encodeURIComponent(endISO)}&$orderby=start/dateTime&$top=50`;
  
  const response = await graphRequest(path, token);
  return response.value || [];
}

/**
 * Format event for display
 */
function formatEvent(event) {
  const start = new Date(event.start.dateTime + 'Z');
  const end = new Date(event.end.dateTime + 'Z');
  
  const timeStr = event.isAllDay 
    ? 'All Day'
    : `${start.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' })} - ${end.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' })}`;
  
  let output = `${timeStr} | ${event.subject}`;
  
  if (event.location?.displayName) {
    output += ` | 📍 ${event.location.displayName}`;
  }
  
  if (event.organizer?.emailAddress?.name) {
    output += ` | 👤 ${event.organizer.emailAddress.name}`;
  }
  
  if (event.attendees && event.attendees.length > 0) {
    const attendeeNames = event.attendees
      .filter(a => a.emailAddress.address !== event.organizer?.emailAddress?.address)
      .map(a => a.emailAddress.name)
      .slice(0, 3);
    if (attendeeNames.length > 0) {
      output += ` | +${attendeeNames.join(', ')}`;
    }
  }
  
  return output;
}

/**
 * Get today's events
 */
async function getToday(accountName = null) {
  const now = new Date();
  const startOfDay = new Date(now.getFullYear(), now.getMonth(), now.getDate(), 0, 0, 0);
  const endOfDay = new Date(now.getFullYear(), now.getMonth(), now.getDate(), 23, 59, 59);
  
  const events = await getEvents(startOfDay, endOfDay, accountName);
  
  if (events.length === 0) {
    console.log('📅 No events scheduled for today');
    return;
  }
  
  console.log(`📅 Today's Calendar (${now.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' })})\n`);
  
  events.forEach(event => {
    console.log(formatEvent(event));
  });
  
  console.log(`\nTotal: ${events.length} event${events.length !== 1 ? 's' : ''}`);
}

/**
 * Get this week's events
 */
async function getWeek(accountName = null) {
  const now = new Date();
  const startOfWeek = new Date(now.getFullYear(), now.getMonth(), now.getDate() - now.getDay());
  const endOfWeek = new Date(startOfWeek);
  endOfWeek.setDate(endOfWeek.getDate() + 7);
  
  const events = await getEvents(startOfWeek, endOfWeek, accountName);
  
  if (events.length === 0) {
    console.log('📅 No events scheduled this week');
    return;
  }
  
  console.log(`📅 This Week's Calendar\n`);
  
  let currentDay = null;
  events.forEach(event => {
    const eventDate = new Date(event.start.dateTime + 'Z');
    const dayStr = eventDate.toLocaleDateString('en-US', { weekday: 'long', month: 'short', day: 'numeric' });
    
    if (dayStr !== currentDay) {
      if (currentDay !== null) console.log('');
      console.log(`\n${dayStr}:`);
      currentDay = dayStr;
    }
    
    console.log('  ' + formatEvent(event));
  });
  
  console.log(`\nTotal: ${events.length} event${events.length !== 1 ? 's' : ''}`);
}

// CLI usage
if (require.main === module) {
  const command = process.argv[2] || 'today';
  const accountArg = process.argv.find(arg => arg.startsWith('--account='));
  const accountName = accountArg ? accountArg.split('=')[1] : null;
  
  if (command === 'today') {
    getToday(accountName).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else if (command === 'week') {
    getWeek(accountName).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else {
    console.log('Usage:');
    console.log('  node calendar.js today [--account=name]  - Show today\'s events');
    console.log('  node calendar.js week [--account=name]   - Show this week\'s events');
    console.log('\nIf --account is not specified, the default account is used.');
    process.exit(1);
  }
}

module.exports = {
  getEvents,
  getToday,
  getWeek,
  formatEvent
};
```

### cancel-event.js

```javascript
#!/usr/bin/env node
/**
 * Microsoft Graph - Cancel Calendar Event
 */

const https = require('https');
const { getAccessToken } = require('./auth.js');

/**
 * Make Graph API request
 */
function graphRequest(path, accessToken, options = {}) {
  return new Promise((resolve, reject) => {
    const url = new URL(path, 'https://graph.microsoft.com');
    const reqOptions = {
      hostname: url.hostname,
      path: url.pathname + url.search,
      method: options.method || 'GET',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json',
        ...options.headers
      }
    };

    const req = https.request(reqOptions, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', () => {
        if (res.statusCode === 204 || res.statusCode === 202 || res.statusCode === 200) {
          resolve({ success: true, statusCode: res.statusCode });
        } else {
          try {
            const parsed = JSON.parse(data);
            reject(new Error(`HTTP ${res.statusCode}: ${parsed.error?.message || data}`));
          } catch (e) {
            reject(new Error(`HTTP ${res.statusCode}: ${data}`));
          }
        }
      });
    });

    req.on('error', reject);
    
    if (options.body) {
      req.write(JSON.stringify(options.body));
    }
    
    req.end();
  });
}

/**
 * Cancel event
 */
async function cancelEvent(eventId, comment = '', accountName = null) {
  const token = await getAccessToken(accountName);
  
  const payload = {
    comment: comment
  };
  
  const path = `/v1.0/me/events/${eventId}/cancel`;
  return await graphRequest(path, token, {
    method: 'POST',
    body: payload
  });
}

// CLI usage
if (require.main === module) {
  const args = process.argv.slice(2);
  const accountArg = args.find(arg => arg.startsWith('--account='));
  const accountName = accountArg ? accountArg.split('=')[1] : null;
  const filteredArgs = args.filter(arg => !arg.startsWith('--account='));
  
  const eventId = filteredArgs[0];
  const comment = filteredArgs[1] || '';
  
  if (!eventId) {
    console.log('Usage: node cancel-event.js <event-id> [comment] [--account=name]');
    console.log('\nIf --account is not specified, the default account is used.');
    process.exit(1);
  }
  
  cancelEvent(eventId, comment, accountName).then(() => {
    console.log('✅ Event cancelled successfully');
  }).catch(err => {
    console.error('❌ Error:', err.message);
    process.exit(1);
  });
}

module.exports = {
  cancelEvent
};
```

### email.js

```javascript
#!/usr/bin/env node
/**
 * Microsoft Graph Email Operations
 */

const https = require('https');
const { getAccessToken } = require('./auth.js');

/**
 * Make Graph API request
 */
function graphRequest(path, accessToken, options = {}) {
  return new Promise((resolve, reject) => {
    const url = new URL(path, 'https://graph.microsoft.com');
    const reqOptions = {
      hostname: url.hostname,
      path: url.pathname + url.search,
      method: options.method || 'GET',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json',
        ...options.headers
      }
    };

    const req = https.request(reqOptions, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', () => {
        try {
          const parsed = JSON.parse(data);
          if (res.statusCode >= 400) {
            reject(new Error(`HTTP ${res.statusCode}: ${parsed.error?.message || data}`));
          } else {
            resolve(parsed);
          }
        } catch (e) {
          reject(new Error(`Failed to parse response: ${data}`));
        }
      });
    });

    req.on('error', reject);
    
    if (options.body) {
      req.write(JSON.stringify(options.body));
    }
    
    req.end();
  });
}

/**
 * Search emails
 */
async function searchEmails(query, top = 10, accountName = null) {
  const token = await getAccessToken(accountName);
  const path = `/v1.0/me/messages?$search="${encodeURIComponent(query)}"&$top=${top}&$orderby=receivedDateTime desc`;
  const response = await graphRequest(path, token);
  return response.value || [];
}

/**
 * Get emails from sender
 */
async function getFromSender(senderEmail, top = 10, accountName = null) {
  const token = await getAccessToken(accountName);
  const path = `/v1.0/me/messages?$search="from:${encodeURIComponent(senderEmail)}"&$top=${top}&$orderby=receivedDateTime desc`;
  const response = await graphRequest(path, token);
  return response.value || [];
}

/**
 * Get recent emails
 */
async function getRecent(top = 10, accountName = null) {
  const token = await getAccessToken(accountName);
  const path = `/v1.0/me/messages?$top=${top}&$orderby=receivedDateTime desc`;
  const response = await graphRequest(path, token);
  return response.value || [];
}

/**
 * Format email for display
 */
function formatEmail(email, includeBody = false) {
  const date = new Date(email.receivedDateTime);
  const from = email.from?.emailAddress?.name || email.from?.emailAddress?.address || 'Unknown';
  
  let output = `📧 ${email.subject}\n`;
  output += `   From: ${from}\n`;
  output += `   Date: ${date.toLocaleString('en-US')}\n`;
  
  if (email.isRead === false) {
    output += `   Status: 🔵 Unread\n`;
  }
  
  if (includeBody) {
    const body = email.body?.content || email.bodyPreview || '';
    const plainText = body.replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').trim();
    output += `\n${plainText}\n`;
  } else if (email.bodyPreview) {
    output += `   Preview: ${email.bodyPreview.substring(0, 150)}...\n`;
  }
  
  return output;
}

/**
 * Get email by ID
 */
async function getEmailById(emailId, accountName = null) {
  const token = await getAccessToken(accountName);
  const path = `/v1.0/me/messages/${emailId}`;
  return await graphRequest(path, token);
}

// CLI usage
if (require.main === module) {
  const command = process.argv[2];
  const arg = process.argv[3];
  const accountArg = process.argv.find(arg => arg.startsWith('--account='));
  const accountName = accountArg ? accountArg.split('=')[1] : null;
  
  if (command === 'search' && arg) {
    searchEmails(arg, 10, accountName).then(emails => {
      if (emails.length === 0) {
        console.log('No emails found');
        return;
      }
      console.log(`Found ${emails.length} email(s):\n`);
      emails.forEach(email => console.log(formatEmail(email)));
    }).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else if (command === 'from' && arg) {
    getFromSender(arg, 10, accountName).then(emails => {
      if (emails.length === 0) {
        console.log('No emails found from that sender');
        return;
      }
      console.log(`Found ${emails.length} email(s) from ${arg}:\n`);
      emails.forEach(email => console.log(formatEmail(email)));
    }).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else if (command === 'recent') {
    const count = arg ? parseInt(arg) : 10;
    getRecent(count, accountName).then(emails => {
      if (emails.length === 0) {
        console.log('No emails found');
        return;
      }
      console.log(`${emails.length} most recent email(s):\n`);
      emails.forEach(email => console.log(formatEmail(email)));
    }).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else if (command === 'read' && arg) {
    getEmailById(arg, accountName).then(email => {
      console.log(formatEmail(email, true));
    }).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else {
    console.log('Usage:');
    console.log('  node email.js search "query" [--account=name]       - Search emails');
    console.log('  node email.js from email@domain [--account=name]    - Get emails from sender');
    console.log('  node email.js recent [count] [--account=name]       - Get recent emails');
    console.log('  node email.js read <id> [--account=name]            - Read full email');
    console.log('\nIf --account is not specified, the default account is used.');
    process.exit(1);
  }
}

module.exports = {
  searchEmails,
  getFromSender,
  getRecent,
  getEmailById,
  formatEmail
};
```

### filter-emails.js

```javascript
#!/usr/bin/env node
const { getRecent } = require('./email.js');

const sinceDate = process.argv[2] || '2026-02-07T08:00:00Z';

getRecent(30).then(emails => {
  const cutoff = new Date(sinceDate);
  const recentEmails = emails.filter(e => new Date(e.receivedDateTime) >= cutoff);
  
  console.log(`Emails since ${cutoff.toLocaleString('en-US')}:\n`);
  
  recentEmails.forEach(e => {
    const date = new Date(e.receivedDateTime);
    const isUnread = e.isRead === false ? '🔵 ' : '';
    const from = e.from?.emailAddress?.name || e.from?.emailAddress?.address || 'Unknown';
    
    console.log(`${isUnread}${e.subject}`);
    console.log(`  From: ${from}`);
    console.log(`  Date: ${date.toLocaleString('en-US')}`);
    
    if (e.bodyPreview) {
      console.log(`  Preview: ${e.bodyPreview.substring(0, 100)}...`);
    }
    console.log('');
  });
  
  console.log(`Total: ${recentEmails.length} emails`);
});
```

### send-email.js

```javascript
#!/usr/bin/env node
/**
 * Microsoft Graph - Send Email
 */

const https = require('https');
const { getAccessToken } = require('./auth.js');

/**
 * Make Graph API request
 */
function graphRequest(path, accessToken, options = {}) {
  return new Promise((resolve, reject) => {
    const url = new URL(path, 'https://graph.microsoft.com');
    const reqOptions = {
      hostname: url.hostname,
      path: url.pathname + url.search,
      method: options.method || 'GET',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json',
        ...options.headers
      }
    };

    const req = https.request(reqOptions, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', () => {
        if (res.statusCode === 202 || res.statusCode === 201 || res.statusCode === 200) {
          resolve({ success: true, statusCode: res.statusCode });
        } else {
          try {
            const parsed = JSON.parse(data);
            reject(new Error(`HTTP ${res.statusCode}: ${parsed.error?.message || data}`));
          } catch (e) {
            reject(new Error(`HTTP ${res.statusCode}: ${data}`));
          }
        }
      });
    });

    req.on('error', reject);
    
    if (options.body) {
      req.write(JSON.stringify(options.body));
    }
    
    req.end();
  });
}

/**
 * Send email
 */
async function sendEmail(to, subject, body, options = {}) {
  const token = await getAccessToken(options.accountName);
  
  const message = {
    message: {
      subject: subject,
      body: {
        contentType: options.html ? 'HTML' : 'Text',
        content: body
      },
      toRecipients: Array.isArray(to) 
        ? to.map(email => ({ emailAddress: { address: email } }))
        : [{ emailAddress: { address: to } }]
    }
  };
  
  if (options.cc) {
    message.message.ccRecipients = Array.isArray(options.cc)
      ? options.cc.map(email => ({ emailAddress: { address: email } }))
      : [{ emailAddress: { address: options.cc } }];
  }
  
  if (options.replyTo) {
    message.message.replyTo = [{ emailAddress: { address: options.replyTo } }];
  }
  
  const path = '/v1.0/me/sendMail';
  return await graphRequest(path, token, {
    method: 'POST',
    body: message
  });
}

/**
 * Reply to email
 */
async function replyToEmail(messageId, body, options = {}) {
  const token = await getAccessToken(options.accountName);
  
  const payload = {
    comment: body
  };
  
  const path = `/v1.0/me/messages/${messageId}/reply`;
  return await graphRequest(path, token, {
    method: 'POST',
    body: payload
  });
}

// CLI usage
if (require.main === module) {
  const args = process.argv.slice(2);
  const accountArg = args.find(arg => arg.startsWith('--account='));
  const accountName = accountArg ? accountArg.split('=')[1] : null;
  const filteredArgs = args.filter(arg => !arg.startsWith('--account='));
  
  if (filteredArgs[0] === 'send' && filteredArgs.length >= 3) {
    const to = filteredArgs[1];
    const subject = filteredArgs[2];
    const body = filteredArgs[3] || '';
    
    sendEmail(to, subject, body, { accountName }).then(() => {
      console.log('✅ Email sent successfully');
    }).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else if (filteredArgs[0] === 'reply' && filteredArgs.length >= 2) {
    const messageId = filteredArgs[1];
    const body = filteredArgs[2] || '';
    
    replyToEmail(messageId, body, { accountName }).then(() => {
      console.log('✅ Reply sent successfully');
    }).catch(err => {
      console.error('❌ Error:', err.message);
      process.exit(1);
    });
  } else {
    console.log('Usage:');
    console.log('  node send-email.js send <to> <subject> <body> [--account=name]');
    console.log('  node send-email.js reply <message-id> <body> [--account=name]');
    console.log('\nIf --account is not specified, the default account is used.');
    process.exit(1);
  }
}

module.exports = {
  sendEmail,
  replyToEmail
};
```

