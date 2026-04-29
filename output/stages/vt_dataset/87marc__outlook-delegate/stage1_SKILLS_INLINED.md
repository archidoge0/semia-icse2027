---
name: outlook-delegate
description: Read, search, and manage Outlook emails and calendar via Microsoft Graph API with delegate support. Supports sending as self, as owner (Send As), and on behalf of owner (Send on Behalf). Modified for delegate access from https://clawhub.ai/jotamed/outlook
version: 1.1.0
author: 87marc
---

# Outlook Delegate Skill

Access another user's Outlook/Microsoft 365 email and calendar as a **delegate** via Microsoft Graph API. Supports three sending modes: as yourself, as the owner, or on behalf of the owner.

## Delegate Architecture

This skill is designed for scenarios where:
- **Your AI assistant** (the delegate) has its own Microsoft 365 account
- **The owner** has granted the assistant delegate access to their mailbox/calendar
- The assistant can send emails as itself, as the owner, or on behalf of the owner

### Sending Modes Explained

All three modes use the same Graph API call (`/users/{delegate}/sendMail` with the `from` field set). **The difference between Send As and Send on Behalf is determined entirely by which Exchange permission is granted**, not by the API endpoint.

| Mode | Command | Exchange Permission Required | `from` field | `sender` field | What Recipient Sees |
|------|---------|------------------------------|--------------|----------------|---------------------|
| As Self | `send` | (none extra) | Delegate | Delegate | "From: Assistant" |
| As Owner (Send As) | `send-as` | **SendAs only** | Owner | Owner | "From: Owner" |
| On Behalf Of | `send-behalf` | **SendOnBehalf only** | Owner | Delegate | "From: Assistant on behalf of Owner" |

> **⚠️ CRITICAL:** Do NOT grant both SendAs and SendOnBehalf permissions. If both are granted, Exchange always uses SendAs, and the "on behalf of" indication will never appear. Choose ONE based on your desired behavior.

### How It Works Under the Hood

When you call `send-as` or `send-behalf`, the skill makes the same API call: it sends via the delegate's endpoint with the owner in the `from` field. Microsoft Graph automatically sets the `sender` property to the authenticated user (the delegate). Whether the recipient sees "on behalf of" depends solely on the Exchange permission:

- **SendAs permission** → Graph sets both `sender` and `from` to the owner. No indication of delegation.
- **SendOnBehalf permission** → Graph keeps `sender` as the delegate and `from` as the owner. Recipient sees "on behalf of."

## Configuration

### Config File: `~/.outlook-mcp/config.json`

```json
{
  "client_id": "your-app-client-id",
  "client_secret": "your-app-client-secret",
  "tenant_id": "your-tenant-id",
  "owner_email": "owner@yourdomain.com",
  "owner_name": "Owner Display Name",
  "delegate_email": "assistant@yourdomain.com",
  "delegate_name": "AI Assistant",
  "timezone": "America/New_York"
}
```

| Field | Description |
|-------|-------------|
| `client_id` | Microsoft Entra ID App Registration client ID |
| `client_secret` | Microsoft Entra ID App Registration client secret |
| `tenant_id` | Your Microsoft Entra tenant ID (auto-detected during setup) |
| `owner_email` | The mailbox the assistant accesses as delegate |
| `owner_name` | Display name for the owner (used in From field) |
| `delegate_email` | The assistant's own email address |
| `delegate_name` | Display name for the assistant |
| `timezone` | IANA timezone for calendar operations (e.g., `America/New_York`, `Europe/London`, `UTC`) |

## Setup Requirements

### 1. Microsoft Entra ID App Registration

Create an app registration in Azure Portal:

1. Go to portal.azure.com → Microsoft Entra ID → App registrations
2. New registration:
   - Name: "AI Assistant Mail Access"
   - Supported account types: **"Accounts in this organizational directory only"** (single tenant)
   - Redirect URI: `http://localhost:8400/callback`
3. Note the **Application (client) ID** and **Directory (tenant) ID**

### 2. Configure API Permissions

In your app → API permissions → Add a permission → Microsoft Graph → Delegated permissions:

**Required for all modes:**
- `Mail.ReadWrite` — Read/write assistant's own mail
- `Mail.Send` — Send mail as assistant
- `Calendars.ReadWrite` — Read/write calendars
- `User.Read` — Read own profile
- `offline_access` — Refresh tokens

**Required for delegate access:**
- `Mail.ReadWrite.Shared` — Read/write shared mailboxes
- `Mail.Send.Shared` — Send on behalf of others
- `Calendars.ReadWrite.Shared` — Read/write shared calendars

Click **"Grant admin consent"** (requires admin).

### 3. Create Client Secret

1. Certificates & secrets → New client secret
2. Description: "AI Assistant"
3. Expiration: Choose appropriate duration
4. **Copy the Value immediately** (shown only once)

### 4. Grant Exchange Delegate Permissions

The owner (or an admin) must grant the assistant access via PowerShell.

**Choose your sending mode FIRST**, then grant the appropriate permissions:

```powershell
# Connect to Exchange Online
Install-Module -Name ExchangeOnlineManagement
Connect-ExchangeOnline -UserPrincipalName admin@yourdomain.com

# REQUIRED: Full Mailbox Access (for reading owner's mail)
Add-MailboxPermission -Identity "owner@yourdomain.com" `
    -User "assistant@yourdomain.com" `
    -AccessRights FullAccess `
    -InheritanceType All `
    -AutoMapping $false

# REQUIRED: Calendar Delegate Access
Add-MailboxFolderPermission -Identity "owner@yourdomain.com:\Calendar" `
    -User "assistant@yourdomain.com" `
    -AccessRights Editor `
    -SharingPermissionFlags Delegate
```

**Then choose ONE of the following — do NOT grant both:**

```powershell
# OPTION A: Send As (emails appear directly from owner, no indication)
Add-RecipientPermission -Identity "owner@yourdomain.com" `
    -Trustee "assistant@yourdomain.com" `
    -AccessRights SendAs `
    -Confirm:$false
```

```powershell
# OPTION B: Send on Behalf (emails show "assistant on behalf of owner")
Set-Mailbox -Identity "owner@yourdomain.com" `
    -GrantSendOnBehalfTo "assistant@yourdomain.com"
```

**Verify permissions:**
```powershell
# Check mailbox permissions
Get-MailboxPermission -Identity "owner@yourdomain.com" | Where-Object {$_.User -like "*assistant*"}

# Check Send As
Get-RecipientPermission -Identity "owner@yourdomain.com" | Where-Object {$_.Trustee -like "*assistant*"}

# Check Send on Behalf
Get-Mailbox "owner@yourdomain.com" | Select-Object GrantSendOnBehalfTo

# Check Calendar permissions
Get-MailboxFolderPermission -Identity "owner@yourdomain.com:\Calendar"
```

### 5. Permissions Summary

| Action | Graph Permission | Exchange Permission |
|--------|-----------------|---------------------|
| Read owner's mail | `Mail.ReadWrite.Shared` | FullAccess |
| Send as self | `Mail.Send` | (none needed) |
| Send as owner | `Mail.Send.Shared` | SendAs **only** |
| Send on behalf of owner | `Mail.Send.Shared` | SendOnBehalf **only** |
| Read/write owner's calendar | `Calendars.ReadWrite.Shared` | Editor |

## Usage

### Token Management
```bash
./scripts/outlook-token.sh refresh   # Refresh expired token
./scripts/outlook-token.sh test      # Test connection to both accounts
./scripts/outlook-token.sh get       # Print access token
./scripts/outlook-token.sh info      # Show configuration info
```

### Reading Owner's Emails
```bash
./scripts/outlook-mail.sh inbox [count]           # Owner's inbox
./scripts/outlook-mail.sh unread [count]          # Owner's unread
./scripts/outlook-mail.sh search "query" [count]  # Search owner's mail
./scripts/outlook-mail.sh from <email> [count]    # Owner's mail from sender
./scripts/outlook-mail.sh read <id>               # Read email content
./scripts/outlook-mail.sh attachments <id>        # List attachments
```

### Managing Owner's Emails
```bash
./scripts/outlook-mail.sh mark-read <id>          # Mark as read
./scripts/outlook-mail.sh mark-unread <id>        # Mark as unread
./scripts/outlook-mail.sh flag <id>               # Flag as important
./scripts/outlook-mail.sh unflag <id>             # Remove flag
./scripts/outlook-mail.sh delete <id>             # Move to trash
./scripts/outlook-mail.sh archive <id>            # Move to archive
./scripts/outlook-mail.sh move <id> <folder>      # Move to folder
```

### Sending Emails

**As Assistant (self):**
```bash
./scripts/outlook-mail.sh send <to> <subject> <body>
./scripts/outlook-mail.sh reply <id> "body"
./scripts/outlook-mail.sh forward <id> <to> [message]
```
Recipient sees: **"From: AI Assistant <assistant@domain.com>"**

**As Owner (Send As — requires SendAs permission, no indication):**
```bash
./scripts/outlook-mail.sh send-as <to> <subject> <body>
./scripts/outlook-mail.sh reply-as <id> "body"
./scripts/outlook-mail.sh forward-as <id> <to> [message]
```
Recipient sees: **"From: Owner <owner@domain.com>"**

**On Behalf of Owner (requires SendOnBehalf permission):**
```bash
./scripts/outlook-mail.sh send-behalf <to> <subject> <body>
./scripts/outlook-mail.sh reply-behalf <id> "body"
./scripts/outlook-mail.sh forward-behalf <id> <to> [message]
```
Recipient sees: **"From: AI Assistant on behalf of Owner <owner@domain.com>"**

### Drafts
```bash
./scripts/outlook-mail.sh draft <to> <subject> <body>  # Create draft in owner's mailbox
./scripts/outlook-mail.sh drafts [count]               # List owner's drafts
./scripts/outlook-mail.sh send-draft <id>              # Send draft as self
./scripts/outlook-mail.sh send-draft-as <id>           # Send draft as owner
./scripts/outlook-mail.sh send-draft-behalf <id>       # Send draft on behalf of owner
```

### Folders & Stats
```bash
./scripts/outlook-mail.sh folders                 # List mail folders
./scripts/outlook-mail.sh stats                   # Inbox statistics
./scripts/outlook-mail.sh whoami                  # Show delegate info
```

### Calendar

**Viewing Events:**
```bash
./scripts/outlook-calendar.sh events [count]      # Owner's upcoming events (future only)
./scripts/outlook-calendar.sh today               # Today's events (timezone-aware)
./scripts/outlook-calendar.sh week                # This week's events
./scripts/outlook-calendar.sh read <id>           # Event details
./scripts/outlook-calendar.sh calendars           # List all calendars
./scripts/outlook-calendar.sh free <start> <end>  # Check availability
```

**Creating Events:**
```bash
./scripts/outlook-calendar.sh create <subject> <start> <end> [location]
./scripts/outlook-calendar.sh quick <subject> [time]
```
Date format: `YYYY-MM-DDTHH:MM` (e.g., `2026-01-26T10:00`)

**Managing Events:**
```bash
./scripts/outlook-calendar.sh update <id> <field> <value>
./scripts/outlook-calendar.sh delete <id>
```
Fields: `subject`, `location`, `start`, `end`

## Sent Items Behavior

Where the sent copy is saved depends on the endpoint used, not the sending mode:

| Command | Endpoint Used | Saved To |
|---------|--------------|----------|
| `send` (as self) | `/users/{delegate}/sendMail` | Delegate's Sent Items |
| `send-as` | `/users/{delegate}/sendMail` | Delegate's Sent Items * |
| `send-behalf` | `/users/{delegate}/sendMail` | Delegate's Sent Items * |
| All draft sends | `/users/{owner}/messages/{id}/send` | Owner's Sent Items |

\* Administrators can configure Exchange to also save a copy in the owner's Sent Items using:
```powershell
Set-Mailbox -Identity "owner@yourdomain.com" -MessageCopyForSentAsEnabled $true -MessageCopyForSendOnBehalfEnabled $true
```

## Troubleshooting

**"Access denied" or "403 Forbidden"**
→ Check that the assistant has MailboxPermission on the owner's mailbox

**"ErrorSendAsDenied"**
→ Missing SendAs or SendOnBehalf permission. Run the PowerShell commands above.

**Emails don't show "on behalf of"**
→ You may have both SendAs and SendOnBehalf granted. When both exist, Exchange always uses SendAs (which hides the delegate). Remove the SendAs permission if you want "on behalf of" to appear.

**"The mailbox is not found"**
→ Verify `owner_email` in config.json is correct

**"AADSTS90002: Tenant not found"**
→ Check `tenant_id` in config.json matches your Microsoft Entra tenant

**"Token expired"**
→ Run `outlook-token.sh refresh`

**Wrong timezone for calendar**
→ Update `timezone` in config.json (use IANA format like `America/New_York`)

## Security Considerations

1. **Credential Protection**: The `~/.outlook-mcp/` directory is automatically set to `700` and credential files to `600`
2. **No Process Leaks**: Token refresh and exchange operations pass secrets via stdin, not command-line arguments
3. **Input Sanitization**: All user input is JSON-escaped via `jq` to prevent injection
4. **Audit Trail**: All actions are logged in the owner's mailbox audit log
5. **Scope Limitation**: The assistant only has access to what's explicitly granted
6. **Revocation**: Owner can revoke access via Exchange PowerShell or Outlook settings

## Revoking Access

```powershell
# Remove all permissions
Remove-MailboxPermission -Identity "owner@yourdomain.com" -User "assistant@yourdomain.com" -AccessRights FullAccess -Confirm:$false

# Remove Send As (if granted)
Remove-RecipientPermission -Identity "owner@yourdomain.com" -Trustee "assistant@yourdomain.com" -AccessRights SendAs -Confirm:$false

# Remove Send on Behalf (if granted)
Set-Mailbox -Identity "owner@yourdomain.com" -GrantSendOnBehalfTo @{Remove="assistant@yourdomain.com"}

# Remove Calendar access
Remove-MailboxFolderPermission -Identity "owner@yourdomain.com:\Calendar" -User "assistant@yourdomain.com" -Confirm:$false
```

## Files

- `~/.outlook-mcp/config.json` — Configuration (client ID, tenant ID, emails, timezone)
- `~/.outlook-mcp/credentials.json` — OAuth tokens (access + refresh)

## Changelog

### v1.1.0
- **FIXED**: Reply command no longer sends duplicate emails (removed dead code that sent a garbage email)
- **FIXED**: All reply/forward variants now use proper Graph API threading (createReply/createForward → patch from → send)
- **FIXED**: send-as and send-behalf now correctly documented — behavior depends on Exchange permissions, not API endpoint
- **FIXED**: send-draft-behalf no longer deletes draft before sending (prevents data loss on send failure)
- **FIXED**: All user input is now JSON-escaped via `jq` to prevent injection and malformed payloads
- **FIXED**: Credentials file permissions enforced on every write (`chmod 600`)
- **FIXED**: Config directory permissions enforced (`chmod 700`)
- **FIXED**: Client secrets no longer visible in process list (sent via stdin)
- **FIXED**: Calendar `events` command now shows only future events
- **FIXED**: Sent Items behavior documented accurately
- **FIXED**: Version number corrected
- Updated Microsoft Entra ID naming (formerly Azure Active Directory)
- Setup guide now explicitly warns against granting both SendAs and SendOnBehalf
- Revocation commands updated (GrantSendOnBehalfTo uses @{Remove=...} syntax)

### v1.0.0
- Three sending modes: as self, as owner (Send As), on behalf of owner
- Tenant-specific authentication (no `/common` endpoint)
- Configurable timezone for calendar operations
- Display names for owner and delegate
- Drafts saved to owner's mailbox
- Comprehensive PowerShell setup commands
- Based on outlook v1.3.0 by jotamed (https://clawhub.ai/jotamed/outlook)

## [Additional Markdown]

### references/setup.md

# Delegate Setup Guide

Complete guide for setting up your AI assistant as a delegate for the owner's Microsoft 365 mailbox and calendar.

## Overview

**Architecture:**
- Your AI assistant has its own M365 account (the delegate)
- The owner grants the assistant access to their mailbox/calendar
- The assistant can send emails three ways:
  1. **As itself** — emails come from the assistant
  2. **As owner (Send As)** — emails appear to come directly from owner
  3. **On behalf of owner** — emails show "Assistant on behalf of Owner"

> **⚠️ Important:** Modes 2 and 3 are mutually exclusive at the Exchange level. You must grant only ONE of SendAs or SendOnBehalf. If both are granted, Exchange always uses SendAs and the "on behalf of" indication will never appear.

## Step 1: Create the Assistant's M365 Account

If not already done, create a user account for the assistant in your Microsoft 365 admin center (admin.microsoft.com).

## Step 2: Microsoft Entra ID App Registration

### Create the App

1. Go to **portal.azure.com** → **Microsoft Entra ID** → **App registrations**
2. Click **New registration**
3. Configure:
   - **Name**: "AI Assistant Mail Access" (or your preferred name)
   - **Supported account types**: Select **"Accounts in this organizational directory only"** (single tenant)
   - **Redirect URI**: Platform = Web, URI = `http://localhost:8400/callback`
4. Click **Register**
5. Note these values from the Overview page:
   - **Application (client) ID** → This is your `client_id`
   - **Directory (tenant) ID** → This is your `tenant_id`

### Configure API Permissions

1. In your app → **API permissions** → **Add a permission**
2. Select **Microsoft Graph** → **Delegated permissions**
3. Add these permissions:

**Basic permissions:**
- `Mail.ReadWrite` — Read/write assistant's mail
- `Mail.Send` — Send as assistant
- `Calendars.ReadWrite` — Calendar access
- `User.Read` — Read profile
- `offline_access` — Refresh tokens

**Delegate permissions:**
- `Mail.ReadWrite.Shared` — Read/write owner's mail
- `Mail.Send.Shared` — Send as/on behalf of owner
- `Calendars.ReadWrite.Shared` — Owner's calendar

4. Click **Grant admin consent for [Your Org]** (requires admin)

### Create Client Secret

1. Go to **Certificates & secrets** → **New client secret**
2. Description: "AI Assistant"
3. Expiration: Choose based on your security policy
4. Click **Add**
5. **IMPORTANT**: Copy the **Value** immediately — it's only shown once!

## Step 3: Grant Exchange Delegate Permissions

Connect to Exchange Online PowerShell and grant permissions:

```powershell
# Install the module (first time only)
Install-Module -Name ExchangeOnlineManagement -Force

# Connect to Exchange Online
Connect-ExchangeOnline -UserPrincipalName admin@yourdomain.com
```

### Grant Core Permissions (Required)

```powershell
# Variables - update these
$Owner = "owner@yourdomain.com"
$Assistant = "assistant@yourdomain.com"

# 1. Full Mailbox Access (read/manage owner's mail)
Add-MailboxPermission -Identity $Owner `
    -User $Assistant `
    -AccessRights FullAccess `
    -InheritanceType All `
    -AutoMapping $false

# 2. Calendar Delegate Access
Add-MailboxFolderPermission -Identity "${Owner}:\Calendar" `
    -User $Assistant `
    -AccessRights Editor `
    -SharingPermissionFlags Delegate
```

### Choose Your Sending Mode (Pick ONE)

> **⚠️ Do NOT grant both.** If both SendAs and SendOnBehalf are active, Exchange always uses SendAs and the "on behalf of" indication will never appear.

**Option A: Send As (emails look like they came directly from the owner)**
```powershell
Add-RecipientPermission -Identity $Owner `
    -Trustee $Assistant `
    -AccessRights SendAs `
    -Confirm:$false
```
Use the `send-as`, `reply-as`, `forward-as` commands.

**Option B: Send on Behalf (emails show "assistant on behalf of owner")**
```powershell
Set-Mailbox -Identity $Owner `
    -GrantSendOnBehalfTo @{Add=$Assistant}
```
Use the `send-behalf`, `reply-behalf`, `forward-behalf` commands.

### Verify Permissions

```powershell
# Check mailbox access
Get-MailboxPermission -Identity $Owner | `
    Where-Object {$_.User -like "*$Assistant*"} | `
    Format-Table User, AccessRights

# Check Send As
Get-RecipientPermission -Identity $Owner | `
    Where-Object {$_.Trustee -like "*$Assistant*"} | `
    Format-Table Trustee, AccessRights

# Check Send on Behalf
Get-Mailbox $Owner | Select-Object GrantSendOnBehalfTo

# Check Calendar
Get-MailboxFolderPermission -Identity "${Owner}:\Calendar" | `
    Where-Object {$_.User -like "*$Assistant*"}
```

## Step 4: Configure the Skill

Create the config directory:
```bash
mkdir -p ~/.outlook-mcp
chmod 700 ~/.outlook-mcp
```

Create `~/.outlook-mcp/config.json`:
```json
{
  "client_id": "YOUR-APPLICATION-CLIENT-ID",
  "client_secret": "YOUR-CLIENT-SECRET-VALUE",
  "tenant_id": "YOUR-DIRECTORY-TENANT-ID",
  "owner_email": "owner@yourdomain.com",
  "owner_name": "Owner Full Name",
  "delegate_email": "assistant@yourdomain.com",
  "delegate_name": "AI Assistant",
  "timezone": "America/New_York"
}
```

Secure the config file:
```bash
chmod 600 ~/.outlook-mcp/config.json
```

### Timezone Reference

Use IANA timezone format. Common values:
- `America/New_York` — US Eastern
- `America/Chicago` — US Central
- `America/Denver` — US Mountain
- `America/Los_Angeles` — US Pacific
- `Europe/London` — UK
- `Europe/Paris` — Central Europe
- `Asia/Tokyo` — Japan
- `Australia/Sydney` — Australia Eastern
- `UTC` — Coordinated Universal Time

Full list: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones

## Step 5: Authorize the Assistant

Run the OAuth flow. The assistant signs in as itself:

```bash
# Load config
CLIENT_ID=$(jq -r '.client_id' ~/.outlook-mcp/config.json)
TENANT_ID=$(jq -r '.tenant_id' ~/.outlook-mcp/config.json)
REDIRECT="http://localhost:8400/callback"
SCOPE="offline_access%20User.Read%20Mail.ReadWrite%20Mail.Send%20Mail.ReadWrite.Shared%20Mail.Send.Shared%20Calendars.ReadWrite%20Calendars.ReadWrite.Shared"

# Generate auth URL (tenant-specific, not /common)
echo "Open this URL in a browser and sign in as the ASSISTANT account:"
echo ""
echo "https://login.microsoftonline.com/$TENANT_ID/oauth2/v2.0/authorize?client_id=$CLIENT_ID&response_type=code&redirect_uri=$REDIRECT&scope=$SCOPE"
```

After signing in:
1. You'll be redirected to `http://localhost:8400/callback?code=XXXXXX...`
2. Copy the `code` parameter value from the URL

Exchange the code for tokens:
```bash
CODE="paste-the-code-here"
CLIENT_SECRET=$(jq -r '.client_secret' ~/.outlook-mcp/config.json)

# Use stdin to avoid exposing secrets in process list
printf 'client_id=%s&client_secret=%s&code=%s&redirect_uri=%s&grant_type=authorization_code&scope=%s' \
  "$CLIENT_ID" "$CLIENT_SECRET" "$CODE" "$REDIRECT" "$SCOPE" | \
  curl -s -X POST "https://login.microsoftonline.com/$TENANT_ID/oauth2/v2.0/token" \
  --data @- > ~/.outlook-mcp/credentials.json

chmod 600 ~/.outlook-mcp/credentials.json

# Verify
cat ~/.outlook-mcp/credentials.json | jq '{status: "authorized", expires_in, scope}'
```

## Step 6: Test Access

```bash
./scripts/outlook-token.sh test
```

Expected output:
```
Testing delegate access...

1. Delegate identity (who is authenticated):
{
  "authenticated_as": "assistant@yourdomain.com",
  "display_name": "AI Assistant"
}

2. Owner mailbox access (owner@yourdomain.com):
{
  "status": "OK",
  "folder": "Inbox",
  "unread": 15,
  "total": 1234
}

3. Owner calendar access (owner@yourdomain.com):
{
  "status": "OK",
  "calendar": "Calendar",
  "canEdit": true
}

4. Timezone configured: America/New_York
```

## Troubleshooting

### "AADSTS90002: Tenant 'xxx' not found"

Your `tenant_id` is incorrect. Find the correct value:
1. Azure Portal → Microsoft Entra ID → Overview
2. Copy the "Tenant ID" value

### "AADSTS700016: Application not found"

The `client_id` is incorrect or the app was deleted.

### "AADSTS7000215: Invalid client secret"

The `client_secret` is wrong or expired. Create a new secret in Azure Portal.

### "ErrorAccessDenied" when reading owner's mail

The assistant doesn't have FullAccess permission:
```powershell
Add-MailboxPermission -Identity "owner@yourdomain.com" -User "assistant@yourdomain.com" -AccessRights FullAccess
```

### "ErrorSendAsDenied" with send-as command

Missing SendAs permission:
```powershell
Add-RecipientPermission -Identity "owner@yourdomain.com" -Trustee "assistant@yourdomain.com" -AccessRights SendAs
```

### "ErrorSendAsDenied" with send-behalf command

Missing SendOnBehalf permission:
```powershell
Set-Mailbox -Identity "owner@yourdomain.com" -GrantSendOnBehalfTo @{Add="assistant@yourdomain.com"}
```

### Emails sent with send-behalf don't show "on behalf of"

You have both SendAs and SendOnBehalf granted. When both exist, Exchange always uses SendAs (which hides the delegate). Fix by removing the SendAs permission:
```powershell
Remove-RecipientPermission -Identity "owner@yourdomain.com" -Trustee "assistant@yourdomain.com" -AccessRights SendAs -Confirm:$false
```

### Calendar shows wrong times

Update `timezone` in config.json to match your local timezone.

### "invalid_grant" when refreshing token

The refresh token is invalid. Re-run the authorization flow (Step 5).

## Security Best Practices

1. **Protect credentials**: The scripts automatically enforce secure permissions:
   ```bash
   # These are set automatically, but verify:
   ls -la ~/.outlook-mcp/
   # Should show: drwx------ (700) for directory
   # Should show: -rw------- (600) for all .json files
   ```

2. **Use short-lived secrets**: Set client secret expiration to 6-12 months

3. **Monitor audit logs**: Check owner's mailbox audit log for unusual activity

4. **Principle of least privilege**: Only grant the permissions actually needed — especially choose ONE of SendAs or SendOnBehalf, not both

5. **Regular review**: Periodically verify delegate permissions are still appropriate

## Revoking Access

To completely remove the assistant's access:

```powershell
$Owner = "owner@yourdomain.com"
$Assistant = "assistant@yourdomain.com"

# Remove mailbox access
Remove-MailboxPermission -Identity $Owner -User $Assistant -AccessRights FullAccess -Confirm:$false

# Remove Send As (if granted)
Remove-RecipientPermission -Identity $Owner -Trustee $Assistant -AccessRights SendAs -Confirm:$false

# Remove Send on Behalf (if granted)
Set-Mailbox -Identity $Owner -GrantSendOnBehalfTo @{Remove=$Assistant}

# Remove Calendar access
Remove-MailboxFolderPermission -Identity "${Owner}:\Calendar" -User $Assistant -Confirm:$false
```

Also delete the local credentials:
```bash
rm -rf ~/.outlook-mcp/
```

And optionally delete the Microsoft Entra ID app registration in the portal.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "87marc",
  "slug": "outlook-delegate",
  "displayName": "Outlook Delegate",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770952576638,
    "commit": "https://github.com/openclaw/skills/commit/5391425e117f69aaef2ffdc9e7b4d3001cee4caf"
  },
  "history": []
}
```

### scripts/outlook-calendar.sh

```shell
#!/bin/bash
# Outlook Calendar Operations - Delegate Version
# Usage: outlook-calendar.sh <command> [args]
#
# Accesses the owner's calendar as a delegate.
# All times are handled in the configured timezone.

CONFIG_DIR="$HOME/.outlook-mcp"
CREDS_FILE="$CONFIG_DIR/credentials.json"
CONFIG_FILE="$CONFIG_DIR/config.json"

# Load token
ACCESS_TOKEN=$(jq -r '.access_token' "$CREDS_FILE" 2>/dev/null)

if [ -z "$ACCESS_TOKEN" ] || [ "$ACCESS_TOKEN" = "null" ]; then
    echo '{"error": "No access token. Run outlook-token.sh refresh or complete setup."}'
    exit 1
fi

# Write auth header to a secure temp file so the token doesn't appear
# in the process list (visible via /proc/[pid]/cmdline on Linux).
AUTH_HEADER_FILE=$(mktemp)
chmod 600 "$AUTH_HEADER_FILE"
printf 'header "Authorization: Bearer %s"' "$ACCESS_TOKEN" > "$AUTH_HEADER_FILE"
trap 'rm -f "$AUTH_HEADER_FILE"' EXIT

# Load config
OWNER_EMAIL=$(jq -r '.owner_email' "$CONFIG_FILE" 2>/dev/null)
TIMEZONE=$(jq -r '.timezone // "UTC"' "$CONFIG_FILE" 2>/dev/null)

if [ -z "$OWNER_EMAIL" ] || [ "$OWNER_EMAIL" = "null" ]; then
    echo '{"error": "No owner_email in config.json"}'
    exit 1
fi

# API base URL for owner's calendar
API="https://graph.microsoft.com/v1.0/users/$OWNER_EMAIL"

# Helper: find full event ID from partial suffix
find_full_event_id() {
    local PARTIAL_ID="$1"
    curl -s "$API/calendar/events?\$top=200&\$select=id&\$orderby=start/dateTime%20desc" \
        -K "$AUTH_HEADER_FILE" | \
        jq -r --arg suffix "$PARTIAL_ID" '.value[] | select(.id | endswith($suffix)) | .id' | head -1
}

# Helper: get timezone-aware date boundaries
# IMPORTANT: calendarView startDateTime/endDateTime are parsed using the offset
# in the value itself, NOT the Prefer: outlook.timezone header. We must include
# the UTC offset so Graph interprets the times correctly.
get_utc_offset() {
    # Returns offset like +05:00 or -04:00
    TZ="$TIMEZONE" date +"%z" | sed 's/\([+-][0-9][0-9]\)\([0-9][0-9]\)/\1:\2/'
}

get_now() {
    local OFFSET
    OFFSET=$(get_utc_offset)
    TZ="$TIMEZONE" date +"%Y-%m-%dT%H:%M:%S${OFFSET}"
}

get_today_start() {
    local OFFSET
    OFFSET=$(get_utc_offset)
    TZ="$TIMEZONE" date +"%Y-%m-%dT00:00:00${OFFSET}"
}

get_today_end() {
    local OFFSET
    OFFSET=$(get_utc_offset)
    TZ="$TIMEZONE" date +"%Y-%m-%dT23:59:59${OFFSET}"
}

get_week_end() {
    # 7 days from now in configured timezone
    local OFFSET
    OFFSET=$(get_utc_offset)
    TZ="$TIMEZONE" date -d "+7 days" +"%Y-%m-%dT23:59:59${OFFSET}" 2>/dev/null || \
    TZ="$TIMEZONE" date -v+7d +"%Y-%m-%dT23:59:59${OFFSET}" 2>/dev/null || \
    date -u -d "+7 days" +"%Y-%m-%dT23:59:59+00:00"
}

case "$1" in
    events)
        # List owner's upcoming events (future only)
        COUNT=${2:-10}
        COUNT=$(echo "$COUNT" | grep -o '^[0-9]*' | head -1)
        COUNT=${COUNT:-10}
        NOW=$(get_now)
        curl -s "$API/calendarView?startDateTime=$NOW&endDateTime=2099-12-31T23:59:59Z&\$top=$COUNT&\$orderby=start/dateTime&\$select=id,subject,start,end,location,isAllDay" \
            -K "$AUTH_HEADER_FILE" \
            -H "Prefer: outlook.timezone=\"$TIMEZONE\"" | jq 'if .error then {error: .error.message} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, start: .value.start.dateTime[0:16], end: .value.end.dateTime[0:16], location: (.value.location.displayName // ""), id: .value.id[-20:]}) end'
        ;;
    
    today)
        # List today's events (timezone-aware)
        TODAY_START=$(get_today_start)
        TODAY_END=$(get_today_end)
        
        curl -s "$API/calendarView?startDateTime=$TODAY_START&endDateTime=$TODAY_END&\$orderby=start/dateTime&\$select=id,subject,start,end,location" \
            -K "$AUTH_HEADER_FILE" \
            -H "Prefer: outlook.timezone=\"$TIMEZONE\"" | jq 'if .error then {error: .error.message} else (if .value then (if (.value | length) == 0 then {info: "No events today", timezone: "'"$TIMEZONE"'"} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, start: .value.start.dateTime[0:16], end: .value.end.dateTime[0:16], location: (.value.location.displayName // ""), id: .value.id[-20:]}) end) else {info: "No events today"} end) end'
        ;;
    
    week)
        # List this week's events (timezone-aware)
        WEEK_START=$(get_today_start)
        WEEK_END=$(get_week_end)
        
        curl -s "$API/calendarView?startDateTime=$WEEK_START&endDateTime=$WEEK_END&\$orderby=start/dateTime&\$select=id,subject,start,end,location,isAllDay" \
            -K "$AUTH_HEADER_FILE" \
            -H "Prefer: outlook.timezone=\"$TIMEZONE\"" | jq 'if .error then {error: .error.message} else (if .value then (if (.value | length) == 0 then {info: "No events this week", timezone: "'"$TIMEZONE"'"} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, start: .value.start.dateTime[0:16], end: .value.end.dateTime[0:16], location: (.value.location.displayName // ""), id: .value.id[-20:]}) end) else {info: "No events this week"} end) end'
        ;;
    
    read)
        # Read event details
        EVENT_ID="$2"
        FULL_ID=$(find_full_event_id "$EVENT_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Event not found"}'
            exit 1
        fi
        
        curl -s "$API/calendar/events/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Prefer: outlook.timezone=\"$TIMEZONE\"" | jq 'if .error then {error: .error.message} else {
                subject,
                start: .start.dateTime,
                end: .end.dateTime,
                timezone: .start.timeZone,
                location: .location.displayName,
                body: (if .body.contentType == "html" then (.body.content | gsub("<[^>]*>"; "") | gsub("\\s+"; " ")[0:500]) else .body.content[0:500] end),
                attendees: [.attendees[]?.emailAddress.address],
                isOnline: .isOnlineMeeting,
                link: .onlineMeeting.joinUrl,
                organizer: .organizer.emailAddress.address
            } end'
        ;;
    
    create)
        # Create event on owner's calendar
        SUBJECT="$2"
        START="$3"
        END="$4"
        LOCATION="${5:-}"
        
        if [ -z "$SUBJECT" ] || [ -z "$START" ] || [ -z "$END" ]; then
            echo "Usage: outlook-calendar.sh create <subject> <start> <end> [location]"
            echo "Date format: YYYY-MM-DDTHH:MM (e.g., 2026-01-26T10:00)"
            echo "Timezone: $TIMEZONE"
            exit 1
        fi
        
        # Build event JSON safely with jq
        if [ -n "$LOCATION" ]; then
            EVENT_JSON=$(jq -n \
                --arg subj "$SUBJECT" \
                --arg start "$START" \
                --arg end "$END" \
                --arg tz "$TIMEZONE" \
                --arg loc "$LOCATION" \
                '{
                    subject: $subj,
                    start: { dateTime: $start, timeZone: $tz },
                    end: { dateTime: $end, timeZone: $tz },
                    location: { displayName: $loc }
                }')
        else
            EVENT_JSON=$(jq -n \
                --arg subj "$SUBJECT" \
                --arg start "$START" \
                --arg end "$END" \
                --arg tz "$TIMEZONE" \
                '{
                    subject: $subj,
                    start: { dateTime: $start, timeZone: $tz },
                    end: { dateTime: $end, timeZone: $tz }
                }')
        fi
        
        RESULT=$(curl -s "$API/calendar/events" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$EVENT_JSON")
        
        echo "$RESULT" | jq 'if .error then {error: .error.message} else {status: "event created", subject: .subject, start: .start.dateTime[0:16], end: .end.dateTime[0:16], timezone: "'"$TIMEZONE"'", id: .id[-20:]} end'
        ;;
    
    quick)
        # Quick event (1 hour from now or specified time)
        SUBJECT="$2"
        START_TIME="${3:-}"
        
        if [ -z "$SUBJECT" ]; then
            echo "Usage: outlook-calendar.sh quick <subject> [start-time]"
            echo "If no time given, creates 1-hour event starting now"
            echo "Timezone: $TIMEZONE"
            exit 1
        fi
        
        if [ -z "$START_TIME" ]; then
            START=$(TZ="$TIMEZONE" date +"%Y-%m-%dT%H:%M")
            END=$(TZ="$TIMEZONE" date -d "+1 hour" +"%Y-%m-%dT%H:%M" 2>/dev/null || TZ="$TIMEZONE" date -v+1H +"%Y-%m-%dT%H:%M")
        else
            START="$START_TIME"
            END=$(date -d "$START_TIME + 1 hour" +"%Y-%m-%dT%H:%M" 2>/dev/null || echo "$START_TIME")
        fi
        
        EVENT_JSON=$(jq -n \
            --arg subj "$SUBJECT" \
            --arg start "$START" \
            --arg end "$END" \
            --arg tz "$TIMEZONE" \
            '{
                subject: $subj,
                start: { dateTime: $start, timeZone: $tz },
                end: { dateTime: $end, timeZone: $tz }
            }')

        RESULT=$(curl -s "$API/calendar/events" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$EVENT_JSON")
        
        echo "$RESULT" | jq 'if .error then {error: .error.message} else {status: "quick event created", subject: .subject, start: .start.dateTime[0:16], end: .end.dateTime[0:16], timezone: "'"$TIMEZONE"'", id: .id[-20:]} end'
        ;;
    
    delete)
        # Delete event from owner's calendar
        EVENT_ID="$2"
        FULL_ID=$(find_full_event_id "$EVENT_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Event not found"}'
            exit 1
        fi
        
        RESULT=$(curl -s -w "\n%{http_code}" -X DELETE "$API/calendar/events/$FULL_ID" \
            -K "$AUTH_HEADER_FILE")
        
        HTTP_CODE=$(echo "$RESULT" | tail -1)
        if [ "$HTTP_CODE" = "204" ]; then
            echo "{\"status\": \"event deleted\", \"id\": \"$EVENT_ID\"}"
        else
            echo "$RESULT" | head -n -1 | jq '.error // .'
        fi
        ;;
    
    update)
        # Update event on owner's calendar
        EVENT_ID="$2"
        FIELD="$3"
        VALUE="$4"
        
        if [ -z "$FIELD" ] || [ -z "$VALUE" ]; then
            echo "Usage: outlook-calendar.sh update <id> <field> <value>"
            echo "Fields: subject, location, start, end"
            exit 1
        fi
        
        FULL_ID=$(find_full_event_id "$EVENT_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Event not found"}'
            exit 1
        fi
        
        # Build update JSON safely with jq
        case "$FIELD" in
            subject)
                UPDATE_JSON=$(jq -n --arg val "$VALUE" '{ subject: $val }')
                ;;
            location)
                UPDATE_JSON=$(jq -n --arg val "$VALUE" '{ location: { displayName: $val } }')
                ;;
            start)
                UPDATE_JSON=$(jq -n --arg val "$VALUE" --arg tz "$TIMEZONE" '{ start: { dateTime: $val, timeZone: $tz } }')
                ;;
            end)
                UPDATE_JSON=$(jq -n --arg val "$VALUE" --arg tz "$TIMEZONE" '{ end: { dateTime: $val, timeZone: $tz } }')
                ;;
            *)
                echo '{"error": "Unknown field: '"$FIELD"'", "valid_fields": ["subject", "location", "start", "end"]}'
                exit 1
                ;;
        esac
        
        curl -s -X PATCH "$API/calendar/events/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$UPDATE_JSON" | jq 'if .error then {error: .error.message} else {status: "event updated", subject: .subject, start: .start.dateTime[0:16], end: .end.dateTime[0:16], id: .id[-20:]} end'
        ;;
    
    calendars)
        # List owner's calendars
        curl -s "$API/calendars" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value[] | {name: .name, color: .color, canEdit: .canEdit, owner: .owner.address, id: .id[-20:]}) end'
        ;;
    
    free)
        # Check owner's free/busy for a time range
        START="$2"
        END="$3"
        
        if [ -z "$START" ] || [ -z "$END" ]; then
            echo "Usage: outlook-calendar.sh free <start> <end>"
            echo "Date format: YYYY-MM-DDTHH:MM"
            echo "Timezone: $TIMEZONE"
            exit 1
        fi
        
        # Query with timezone
        curl -s "$API/calendarView?startDateTime=$START&endDateTime=$END&\$select=subject,start,end" \
            -K "$AUTH_HEADER_FILE" \
            -H "Prefer: outlook.timezone=\"$TIMEZONE\"" | jq 'if .error then {error: .error.message} else (if (.value | length) == 0 then {status: "free", owner: "'"$OWNER_EMAIL"'", start: "'"$START"'", end: "'"$END"'", timezone: "'"$TIMEZONE"'"} else {status: "busy", owner: "'"$OWNER_EMAIL"'", events: [.value[] | {subject: .subject, start: .start.dateTime[0:16], end: .end.dateTime[0:16]}], timezone: "'"$TIMEZONE"'"} end) end'
        ;;
    
    whoami)
        # Show calendar delegate info
        DELEGATE_EMAIL=$(jq -r '.delegate_email // "unknown"' "$CONFIG_FILE" 2>/dev/null)
        echo "{\"delegate\": \"$DELEGATE_EMAIL\", \"accessing_calendar\": \"$OWNER_EMAIL\", \"timezone\": \"$TIMEZONE\", \"mode\": \"delegate\"}"
        ;;
    
    *)
        echo "Outlook Calendar - Delegate Access"
        echo "Accessing calendar: $OWNER_EMAIL"
        echo "Timezone: $TIMEZONE"
        echo ""
        echo "Usage: outlook-calendar.sh <command> [args]"
        echo ""
        echo "VIEW:"
        echo "  events [count]            - List upcoming events"
        echo "  today                     - Today's events (timezone-aware)"
        echo "  week                      - This week's events"
        echo "  read <id>                 - Event details"
        echo "  calendars                 - List all calendars"
        echo "  free <start> <end>        - Check availability"
        echo ""
        echo "CREATE:"
        echo "  create <subj> <start> <end> [loc] - Create event"
        echo "  quick <subject> [time]    - Quick 1-hour event"
        echo ""
        echo "MANAGE:"
        echo "  update <id> <field> <val> - Update event"
        echo "  delete <id>               - Delete event"
        echo ""
        echo "INFO:"
        echo "  whoami                    - Show delegate info"
        echo ""
        echo "Date format: YYYY-MM-DDTHH:MM (e.g., 2026-01-26T10:00)"
        echo "All times use configured timezone: $TIMEZONE"
        ;;
esac
```

### scripts/outlook-mail.sh

```shell
#!/bin/bash
# Outlook Mail Operations - Delegate Version
# Usage: outlook-mail.sh <command> [args]
#
# Supports three sending modes:
# - send/reply/forward: As the assistant (self)
# - send-as/reply-as/forward-as: As the owner (requires SendAs Exchange permission)
# - send-behalf/reply-behalf/forward-behalf: On behalf of owner (requires SendOnBehalf Exchange permission)
#
# IMPORTANT: The difference between send-as and send-behalf is determined by
# which Exchange permission is granted (SendAs vs SendOnBehalf), NOT by the
# API endpoint. Grant only ONE of these permissions based on your desired mode.
# If both are granted, Exchange always uses SendAs.

CONFIG_DIR="$HOME/.outlook-mcp"
CREDS_FILE="$CONFIG_DIR/credentials.json"
CONFIG_FILE="$CONFIG_DIR/config.json"

# Load token
ACCESS_TOKEN=$(jq -r '.access_token' "$CREDS_FILE" 2>/dev/null)

if [ -z "$ACCESS_TOKEN" ] || [ "$ACCESS_TOKEN" = "null" ]; then
    echo '{"error": "No access token. Run outlook-token.sh refresh or complete setup."}'
    exit 1
fi

# Write auth header to a secure temp file so the token doesn't appear
# in the process list (visible via /proc/[pid]/cmdline on Linux).
# The client_secret is already handled via stdin; this extends that
# protection to the access token.
AUTH_HEADER_FILE=$(mktemp)
chmod 600 "$AUTH_HEADER_FILE"
printf 'header "Authorization: Bearer %s"' "$ACCESS_TOKEN" > "$AUTH_HEADER_FILE"
trap 'rm -f "$AUTH_HEADER_FILE"' EXIT

# Load config
TENANT_ID=$(jq -r '.tenant_id' "$CONFIG_FILE" 2>/dev/null)
OWNER_EMAIL=$(jq -r '.owner_email' "$CONFIG_FILE" 2>/dev/null)
OWNER_NAME=$(jq -r '.owner_name // .owner_email' "$CONFIG_FILE" 2>/dev/null)
DELEGATE_EMAIL=$(jq -r '.delegate_email' "$CONFIG_FILE" 2>/dev/null)
DELEGATE_NAME=$(jq -r '.delegate_name // .delegate_email' "$CONFIG_FILE" 2>/dev/null)

if [ -z "$OWNER_EMAIL" ] || [ "$OWNER_EMAIL" = "null" ]; then
    echo '{"error": "No owner_email in config.json"}'
    exit 1
fi

if [ -z "$DELEGATE_EMAIL" ] || [ "$DELEGATE_EMAIL" = "null" ]; then
    echo '{"error": "No delegate_email in config.json"}'
    exit 1
fi

# API base URLs
API_OWNER="https://graph.microsoft.com/v1.0/users/$OWNER_EMAIL"
API_DELEGATE="https://graph.microsoft.com/v1.0/users/$DELEGATE_EMAIL"

# ==================== HELPER FUNCTIONS ====================

# Sanitize a count parameter to ensure it's a positive integer
sanitize_count() {
    local RAW="${1:-10}"
    local DEFAULT="${2:-10}"
    local CLEAN
    CLEAN=$(echo "$RAW" | grep -o '^[0-9]*' | head -1)
    if [ -z "$CLEAN" ] || [ "$CLEAN" -eq 0 ] 2>/dev/null; then
        echo "$DEFAULT"
    else
        echo "$CLEAN"
    fi
}

# Build a JSON payload safely using jq (prevents injection from user input)
build_send_payload() {
    local TO="$1"
    local SUBJECT="$2"
    local BODY="$3"
    local CONTENT_TYPE="${4:-Text}"
    local FROM_NAME="$5"
    local FROM_EMAIL="$6"
    local SAVE="${7:-true}"

    if [ -n "$FROM_NAME" ] && [ -n "$FROM_EMAIL" ]; then
        jq -n \
            --arg to "$TO" \
            --arg subj "$SUBJECT" \
            --arg body "$BODY" \
            --arg ctype "$CONTENT_TYPE" \
            --arg fname "$FROM_NAME" \
            --arg faddr "$FROM_EMAIL" \
            --argjson save "$SAVE" \
            '{
                message: {
                    subject: $subj,
                    body: { contentType: $ctype, content: $body },
                    toRecipients: [{ emailAddress: { address: $to } }],
                    from: { emailAddress: { name: $fname, address: $faddr } }
                },
                saveToSentItems: $save
            }'
    else
        jq -n \
            --arg to "$TO" \
            --arg subj "$SUBJECT" \
            --arg body "$BODY" \
            --arg ctype "$CONTENT_TYPE" \
            --argjson save "$SAVE" \
            '{
                message: {
                    subject: $subj,
                    body: { contentType: $ctype, content: $body },
                    toRecipients: [{ emailAddress: { address: $to } }]
                },
                saveToSentItems: $save
            }'
    fi
}

# Find full message ID from partial ID (last 20 chars)
# Searches owner's mailbox by default
# Note: OData endswith() is not supported on the message id property,
# so we fetch recent messages and match client-side via jq.
find_full_id() {
    local PARTIAL_ID="$1"
    local API_BASE="${2:-$API_OWNER}"

    local RESULT
    RESULT=$(curl -s "$API_BASE/messages?\$top=100&\$select=id&\$orderby=receivedDateTime%20desc" \
        -K "$AUTH_HEADER_FILE" | \
        jq -r --arg suffix "$PARTIAL_ID" '.value[] | select(.id | endswith($suffix)) | .id' | head -1)

    echo "$RESULT"
}

# Find full event ID from partial ID
find_full_event_id() {
    local PARTIAL_ID="$1"
    curl -s "$API_OWNER/calendar/events?\$top=200&\$select=id&\$orderby=start/dateTime%20desc" \
        -K "$AUTH_HEADER_FILE" | \
        jq -r --arg suffix "$PARTIAL_ID" '.value[] | select(.id | endswith($suffix)) | .id' | head -1
}

# Find full draft ID from partial ID
find_full_draft_id() {
    local PARTIAL_ID="$1"
    curl -s "$API_OWNER/mailFolders/drafts/messages?\$top=100&\$select=id&\$orderby=createdDateTime%20desc" \
        -K "$AUTH_HEADER_FILE" | \
        jq -r --arg suffix "$PARTIAL_ID" '.value[] | select(.id | endswith($suffix)) | .id' | head -1
}

# Create a reply draft (properly threaded), optionally set from, then send
# Usage: threaded_reply <message_id> <reply_body> <api_base_for_reply> [from_name] [from_email]
threaded_reply() {
    local FULL_ID="$1"
    local REPLY_BODY="$2"
    local API_BASE="$3"
    local FROM_NAME="$4"
    local FROM_EMAIL="$5"

    # Step 1: Create a reply draft (this preserves threading: conversationId, In-Reply-To, References)
    local COMMENT_JSON
    COMMENT_JSON=$(jq -n --arg body "$REPLY_BODY" '{ comment: $body }')

    local DRAFT
    DRAFT=$(curl -s -X POST "$API_BASE/messages/$FULL_ID/createReply" \
        -K "$AUTH_HEADER_FILE" \
        -H "Content-Type: application/json" \
        -d "$COMMENT_JSON")

    local DRAFT_ID
    DRAFT_ID=$(echo "$DRAFT" | jq -r '.id // empty')

    if [ -z "$DRAFT_ID" ]; then
        echo "$DRAFT" | jq '{error: .error.message // "Failed to create reply draft"}'
        return 1
    fi

    # Step 2: If from is specified, update the draft's from field
    if [ -n "$FROM_NAME" ] && [ -n "$FROM_EMAIL" ]; then
        local FROM_JSON
        FROM_JSON=$(jq -n --arg name "$FROM_NAME" --arg addr "$FROM_EMAIL" \
            '{ from: { emailAddress: { name: $name, address: $addr } } }')

        curl -s -X PATCH "$API_BASE/messages/$DRAFT_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$FROM_JSON" > /dev/null
    fi

    # Step 3: Send the draft
    local RESULT
    RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_BASE/messages/$DRAFT_ID/send" \
        -K "$AUTH_HEADER_FILE" \
        -H "Content-Length: 0")

    local HTTP_CODE
    HTTP_CODE=$(echo "$RESULT" | tail -1)

    if [ "$HTTP_CODE" = "202" ]; then
        return 0
    else
        echo "$RESULT" | head -n -1 | jq '.error // .'
        return 1
    fi
}

# Create a forward draft (properly threaded), optionally set from, then send
# Usage: threaded_forward <message_id> <to_email> <comment> <api_base> [from_name] [from_email]
threaded_forward() {
    local FULL_ID="$1"
    local TO_EMAIL="$2"
    local COMMENT="$3"
    local API_BASE="$4"
    local FROM_NAME="$5"
    local FROM_EMAIL="$6"

    # Step 1: Create a forward draft (preserves threading and includes original message)
    local FORWARD_JSON
    FORWARD_JSON=$(jq -n --arg to "$TO_EMAIL" --arg comment "$COMMENT" \
        '{
            comment: $comment,
            toRecipients: [{ emailAddress: { address: $to } }]
        }')

    local DRAFT
    DRAFT=$(curl -s -X POST "$API_BASE/messages/$FULL_ID/createForward" \
        -K "$AUTH_HEADER_FILE" \
        -H "Content-Type: application/json" \
        -d "$FORWARD_JSON")

    local DRAFT_ID
    DRAFT_ID=$(echo "$DRAFT" | jq -r '.id // empty')

    if [ -z "$DRAFT_ID" ]; then
        echo "$DRAFT" | jq '{error: .error.message // "Failed to create forward draft"}'
        return 1
    fi

    # Step 2: If from is specified, update the draft's from field
    if [ -n "$FROM_NAME" ] && [ -n "$FROM_EMAIL" ]; then
        local FROM_JSON
        FROM_JSON=$(jq -n --arg name "$FROM_NAME" --arg addr "$FROM_EMAIL" \
            '{ from: { emailAddress: { name: $name, address: $addr } } }')

        curl -s -X PATCH "$API_BASE/messages/$DRAFT_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$FROM_JSON" > /dev/null
    fi

    # Step 3: Send the draft
    local RESULT
    RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_BASE/messages/$DRAFT_ID/send" \
        -K "$AUTH_HEADER_FILE" \
        -H "Content-Length: 0")

    local HTTP_CODE
    HTTP_CODE=$(echo "$RESULT" | tail -1)

    if [ "$HTTP_CODE" = "202" ]; then
        return 0
    else
        echo "$RESULT" | head -n -1 | jq '.error // .'
        return 1
    fi
}


case "$1" in
    # ==================== READING ====================
    inbox)
        COUNT=$(sanitize_count "$2" 10)
        curl -s "$API_OWNER/messages?\$top=$COUNT&\$orderby=receivedDateTime%20desc&\$select=id,subject,from,receivedDateTime,isRead" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, from: .value.from.emailAddress.address, date: .value.receivedDateTime[0:16], read: .value.isRead, id: .value.id[-20:]}) end'
        ;;
    
    unread)
        COUNT=$(sanitize_count "$2" 20)
        curl -s "$API_OWNER/messages?\$filter=isRead%20eq%20false&\$top=$COUNT&\$orderby=receivedDateTime%20desc&\$select=id,subject,from,receivedDateTime" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, from: .value.from.emailAddress.address, date: .value.receivedDateTime[0:16], id: .value.id[-20:]}) end'
        ;;
    
    search)
        QUERY="$2"
        COUNT=$(sanitize_count "$3" 20)
        # URL-encode the search query using jq
        ENCODED_QUERY=$(echo -n "$QUERY" | jq -sRr @uri)
        curl -s "$API_OWNER/messages?\$search=%22$ENCODED_QUERY%22&\$top=$COUNT&\$select=id,subject,from,receivedDateTime" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, from: .value.from.emailAddress.address, date: .value.receivedDateTime[0:16], id: .value.id[-20:]}) end'
        ;;
    
    from)
        SENDER="$2"
        COUNT=${3:-20}
        COUNT=$(echo "$COUNT" | grep -o '^[0-9]*' | head -1)
        COUNT=${COUNT:-20}
        # URL-encode the sender to prevent OData filter injection
        ENCODED_SENDER=$(echo -n "$SENDER" | jq -sRr @uri)
        curl -s "$API_OWNER/messages?\$filter=from/emailAddress/address%20eq%20'$ENCODED_SENDER'&\$top=$COUNT&\$orderby=receivedDateTime%20desc&\$select=id,subject,from,receivedDateTime" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, from: .value.from.emailAddress.address, date: .value.receivedDateTime[0:16], id: .value.id[-20:]}) end'
        ;;
    
    read)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s "$API_OWNER/messages/$FULL_ID?\$select=subject,from,receivedDateTime,body,toRecipients,ccRecipients" \
            -K "$AUTH_HEADER_FILE" | jq '{
                subject, 
                from: .from.emailAddress, 
                to: [.toRecipients[].emailAddress.address],
                cc: [.ccRecipients[]?.emailAddress.address],
                date: .receivedDateTime,
                body: (if .body.contentType == "html" then (.body.content | gsub("<[^>]*>"; "") | gsub("\\s+"; " ") | gsub("&nbsp;"; " ") | .[0:2000]) else .body.content[0:2000] end)
            }'
        ;;
    
    attachments)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s "$API_OWNER/messages/$FULL_ID/attachments" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value | to_entries | .[] | {n: (.key + 1), name: .value.name, size: .value.size, type: .value.contentType, id: .value.id[-20:]}) end'
        ;;

    # ==================== MANAGING ====================
    mark-read)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s -X PATCH "$API_OWNER/messages/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d '{"isRead": true}' | jq 'if .error then {error: .error.message} else {status: "marked as read", subject: .subject, id: .id[-20:]} end'
        ;;
    
    mark-unread)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s -X PATCH "$API_OWNER/messages/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d '{"isRead": false}' | jq 'if .error then {error: .error.message} else {status: "marked as unread", subject: .subject, id: .id[-20:]} end'
        ;;
    
    flag)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s -X PATCH "$API_OWNER/messages/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d '{"flag": {"flagStatus": "flagged"}}' | jq 'if .error then {error: .error.message} else {status: "flagged", subject: .subject, id: .id[-20:]} end'
        ;;
    
    unflag)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s -X PATCH "$API_OWNER/messages/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d '{"flag": {"flagStatus": "notFlagged"}}' | jq 'if .error then {error: .error.message} else {status: "unflagged", subject: .subject, id: .id[-20:]} end'
        ;;
    
    delete)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s -X POST "$API_OWNER/messages/$FULL_ID/move" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d '{"destinationId": "deleteditems"}' | jq 'if .error then {error: .error.message} else {status: "moved to trash", subject: .subject, id: .id[-20:]} end'
        ;;
    
    archive)
        MSG_ID="$2"
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        curl -s -X POST "$API_OWNER/messages/$FULL_ID/move" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d '{"destinationId": "archive"}' | jq 'if .error then {error: .error.message} else {status: "archived", subject: .subject, id: .id[-20:]} end'
        ;;
    
    move)
        MSG_ID="$2"
        FOLDER="$3"
        
        if [ -z "$FOLDER" ]; then
            echo 'Usage: outlook-mail.sh move <id> <folder-name>'
            exit 1
        fi
        
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        FOLDER_LOWER=$(echo "$FOLDER" | tr '[:upper:]' '[:lower:]')
        FOLDER_ID=$(curl -s "$API_OWNER/mailFolders" \
            -K "$AUTH_HEADER_FILE" | \
            jq -r --arg fname "$FOLDER_LOWER" '.value[] | select(.displayName | ascii_downcase == $fname) | .id' | head -1)
        
        if [ -z "$FOLDER_ID" ]; then
            echo '{"error": "Folder not found", "available": '$(curl -s "$API_OWNER/mailFolders" -K "$AUTH_HEADER_FILE" | jq '[.value[].displayName]')'}'
            exit 1
        fi
        
        MOVE_JSON=$(jq -n --arg fid "$FOLDER_ID" '{ destinationId: $fid }')
        curl -s -X POST "$API_OWNER/messages/$FULL_ID/move" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$MOVE_JSON" | jq 'if .error then {error: .error.message} else {status: "moved", folder: "'"$FOLDER"'", subject: .subject, id: .id[-20:]} end'
        ;;

    # ==================== SEND AS SELF (DELEGATE) ====================
    send)
        TO="$2"
        SUBJECT="$3"
        BODY="$4"
        
        if [ -z "$TO" ] || [ -z "$SUBJECT" ]; then
            echo 'Usage: outlook-mail.sh send <to> <subject> <body>'
            exit 1
        fi
        
        PAYLOAD=$(build_send_payload "$TO" "$SUBJECT" "$BODY" "Text" "$DELEGATE_NAME" "$DELEGATE_EMAIL" "true")
        
        RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_DELEGATE/sendMail" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$PAYLOAD")
        
        HTTP_CODE=$(echo "$RESULT" | tail -1)
        if [ "$HTTP_CODE" = "202" ]; then
            echo "{\"status\": \"sent as $DELEGATE_NAME\", \"to\": \"$TO\", \"subject\": \"$SUBJECT\"}"
        else
            echo "$RESULT" | head -n -1 | jq '.error // .'
        fi
        ;;
    
    reply)
        MSG_ID="$2"
        REPLY_BODY="$3"
        
        if [ -z "$MSG_ID" ] || [ -z "$REPLY_BODY" ]; then
            echo 'Usage: outlook-mail.sh reply <id> "reply body"'
            exit 1
        fi
        
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        # Threaded reply via owner's mailbox (sent as delegate since that's who is authenticated)
        if threaded_reply "$FULL_ID" "$REPLY_BODY" "$API_OWNER"; then
            echo "{\"status\": \"replied as $DELEGATE_NAME\", \"id\": \"$MSG_ID\"}"
        fi
        ;;
    
    forward)
        MSG_ID="$2"
        TO="$3"
        COMMENT="${4:-}"
        
        if [ -z "$MSG_ID" ] || [ -z "$TO" ]; then
            echo 'Usage: outlook-mail.sh forward <id> <to> [comment]'
            exit 1
        fi
        
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        # Threaded forward via owner's mailbox
        if threaded_forward "$FULL_ID" "$TO" "$COMMENT" "$API_OWNER"; then
            echo "{\"status\": \"forwarded as $DELEGATE_NAME\", \"to\": \"$TO\", \"id\": \"$MSG_ID\"}"
        fi
        ;;

    # ==================== SEND AS OWNER ====================
    # NOTE: Requires SendAs Exchange permission on owner's mailbox.
    # Do NOT also grant SendOnBehalf — if both exist, Exchange always uses SendAs.
    send-as)
        TO="$2"
        SUBJECT="$3"
        BODY="$4"
        
        if [ -z "$TO" ] || [ -z "$SUBJECT" ]; then
            echo 'Usage: outlook-mail.sh send-as <to> <subject> <body>'
            exit 1
        fi
        
        # Send via delegate's endpoint with owner as from.
        # Whether this appears as "Send As" (no indication) or "On Behalf Of"
        # depends on the Exchange permission granted, NOT the endpoint used.
        PAYLOAD=$(build_send_payload "$TO" "$SUBJECT" "$BODY" "Text" "$OWNER_NAME" "$OWNER_EMAIL" "true")
        
        RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_DELEGATE/sendMail" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$PAYLOAD")
        
        HTTP_CODE=$(echo "$RESULT" | tail -1)
        if [ "$HTTP_CODE" = "202" ]; then
            echo "{\"status\": \"sent as $OWNER_NAME (Send As)\", \"to\": \"$TO\", \"subject\": \"$SUBJECT\"}"
        else
            echo "$RESULT" | head -n -1 | jq '.error // .'
        fi
        ;;
    
    reply-as)
        MSG_ID="$2"
        REPLY_BODY="$3"
        
        if [ -z "$MSG_ID" ] || [ -z "$REPLY_BODY" ]; then
            echo 'Usage: outlook-mail.sh reply-as <id> "reply body"'
            exit 1
        fi
        
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        # Threaded reply with from set to owner
        if threaded_reply "$FULL_ID" "$REPLY_BODY" "$API_OWNER" "$OWNER_NAME" "$OWNER_EMAIL"; then
            echo "{\"status\": \"replied as $OWNER_NAME (Send As)\", \"id\": \"$MSG_ID\"}"
        fi
        ;;
    
    forward-as)
        MSG_ID="$2"
        TO="$3"
        COMMENT="${4:-}"
        
        if [ -z "$MSG_ID" ] || [ -z "$TO" ]; then
            echo 'Usage: outlook-mail.sh forward-as <id> <to> [comment]'
            exit 1
        fi
        
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        # Threaded forward with from set to owner
        if threaded_forward "$FULL_ID" "$TO" "$COMMENT" "$API_OWNER" "$OWNER_NAME" "$OWNER_EMAIL"; then
            echo "{\"status\": \"forwarded as $OWNER_NAME (Send As)\", \"to\": \"$TO\", \"id\": \"$MSG_ID\"}"
        fi
        ;;

    # ==================== SEND ON BEHALF OF OWNER ====================
    # NOTE: Requires SendOnBehalf Exchange permission on owner's mailbox.
    # Do NOT also grant SendAs — if both exist, Exchange always uses SendAs
    # and the "on behalf of" indication will NOT appear.
    send-behalf)
        TO="$2"
        SUBJECT="$3"
        BODY="$4"
        
        if [ -z "$TO" ] || [ -z "$SUBJECT" ]; then
            echo 'Usage: outlook-mail.sh send-behalf <to> <subject> <body>'
            exit 1
        fi
        
        # Send via delegate's endpoint with owner in 'from' field
        # With SendOnBehalf permission, Graph sets sender=delegate, from=owner
        # producing "Delegate on behalf of Owner" in the recipient's client
        PAYLOAD=$(build_send_payload "$TO" "$SUBJECT" "$BODY" "Text" "$OWNER_NAME" "$OWNER_EMAIL" "true")
        
        RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_DELEGATE/sendMail" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$PAYLOAD")
        
        HTTP_CODE=$(echo "$RESULT" | tail -1)
        if [ "$HTTP_CODE" = "202" ]; then
            echo "{\"status\": \"sent on behalf of $OWNER_NAME\", \"sender\": \"$DELEGATE_EMAIL\", \"from\": \"$OWNER_EMAIL\", \"to\": \"$TO\", \"subject\": \"$SUBJECT\"}"
        else
            echo "$RESULT" | head -n -1 | jq '.error // .'
        fi
        ;;
    
    reply-behalf)
        MSG_ID="$2"
        REPLY_BODY="$3"
        
        if [ -z "$MSG_ID" ] || [ -z "$REPLY_BODY" ]; then
            echo 'Usage: outlook-mail.sh reply-behalf <id> "reply body"'
            exit 1
        fi
        
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        # Threaded reply with from set to owner (on behalf of)
        if threaded_reply "$FULL_ID" "$REPLY_BODY" "$API_OWNER" "$OWNER_NAME" "$OWNER_EMAIL"; then
            echo "{\"status\": \"replied on behalf of $OWNER_NAME\", \"sender\": \"$DELEGATE_EMAIL\", \"from\": \"$OWNER_EMAIL\", \"id\": \"$MSG_ID\"}"
        fi
        ;;
    
    forward-behalf)
        MSG_ID="$2"
        TO="$3"
        COMMENT="${4:-}"
        
        if [ -z "$MSG_ID" ] || [ -z "$TO" ]; then
            echo 'Usage: outlook-mail.sh forward-behalf <id> <to> [comment]'
            exit 1
        fi
        
        FULL_ID=$(find_full_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Message not found"}'
            exit 1
        fi
        
        # Threaded forward with from set to owner (on behalf of)
        if threaded_forward "$FULL_ID" "$TO" "$COMMENT" "$API_OWNER" "$OWNER_NAME" "$OWNER_EMAIL"; then
            echo "{\"status\": \"forwarded on behalf of $OWNER_NAME\", \"sender\": \"$DELEGATE_EMAIL\", \"from\": \"$OWNER_EMAIL\", \"to\": \"$TO\", \"id\": \"$MSG_ID\"}"
        fi
        ;;

    # ==================== DRAFTS ====================
    draft)
        TO="$2"
        SUBJECT="$3"
        BODY="$4"
        
        if [ -z "$TO" ] || [ -z "$SUBJECT" ]; then
            echo 'Usage: outlook-mail.sh draft <to> <subject> <body>'
            exit 1
        fi
        
        # Create draft in owner's mailbox using jq for safe JSON
        DRAFT_JSON=$(jq -n \
            --arg subj "$SUBJECT" \
            --arg body "$BODY" \
            --arg to "$TO" \
            '{
                subject: $subj,
                body: { contentType: "Text", content: $body },
                toRecipients: [{ emailAddress: { address: $to } }]
            }')

        curl -s -X POST "$API_OWNER/messages" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$DRAFT_JSON" | jq 'if .error then {error: .error.message} else {status: "draft created in owner mailbox", subject: .subject, id: .id[-20:]} end'
        ;;
    
    drafts)
        COUNT=$(sanitize_count "$2" 10)
        curl -s "$API_OWNER/mailFolders/drafts/messages?\$top=$COUNT&\$select=id,subject,toRecipients,createdDateTime" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value | to_entries | .[] | {n: (.key + 1), subject: .value.subject, to: .value.toRecipients[0].emailAddress.address, created: .value.createdDateTime[0:16], id: .value.id[-20:]}) end'
        ;;
    
    send-draft)
        MSG_ID="$2"
        
        if [ -z "$MSG_ID" ]; then
            echo 'Usage: outlook-mail.sh send-draft <id>'
            exit 1
        fi
        
        FULL_ID=$(find_full_draft_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Draft not found"}'
            exit 1
        fi
        
        RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_OWNER/messages/$FULL_ID/send" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Length: 0")
        
        HTTP_CODE=$(echo "$RESULT" | tail -1)
        if [ "$HTTP_CODE" = "202" ]; then
            echo "{\"status\": \"draft sent as $DELEGATE_NAME\", \"id\": \"$MSG_ID\"}"
        else
            echo "$RESULT" | head -n -1 | jq '.error // .'
        fi
        ;;
    
    send-draft-as)
        MSG_ID="$2"
        
        if [ -z "$MSG_ID" ]; then
            echo 'Usage: outlook-mail.sh send-draft-as <id>'
            exit 1
        fi
        
        FULL_ID=$(find_full_draft_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Draft not found"}'
            exit 1
        fi
        
        # Update draft with owner as from
        FROM_JSON=$(jq -n --arg name "$OWNER_NAME" --arg addr "$OWNER_EMAIL" \
            '{ from: { emailAddress: { name: $name, address: $addr } } }')

        curl -s -X PATCH "$API_OWNER/messages/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$FROM_JSON" > /dev/null
        
        RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_OWNER/messages/$FULL_ID/send" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Length: 0")
        
        HTTP_CODE=$(echo "$RESULT" | tail -1)
        if [ "$HTTP_CODE" = "202" ]; then
            echo "{\"status\": \"draft sent as $OWNER_NAME (Send As)\", \"id\": \"$MSG_ID\"}"
        else
            echo "$RESULT" | head -n -1 | jq '.error // .'
        fi
        ;;
    
    send-draft-behalf)
        MSG_ID="$2"
        
        if [ -z "$MSG_ID" ]; then
            echo 'Usage: outlook-mail.sh send-draft-behalf <id>'
            exit 1
        fi
        
        FULL_ID=$(find_full_draft_id "$MSG_ID")
        
        if [ -z "$FULL_ID" ]; then
            echo '{"error": "Draft not found"}'
            exit 1
        fi
        
        # Update draft with owner as from, then send in place (no delete-and-recreate)
        # This preserves the draft if the send fails, and handles all recipients
        FROM_JSON=$(jq -n --arg name "$OWNER_NAME" --arg addr "$OWNER_EMAIL" \
            '{ from: { emailAddress: { name: $name, address: $addr } } }')

        curl -s -X PATCH "$API_OWNER/messages/$FULL_ID" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Type: application/json" \
            -d "$FROM_JSON" > /dev/null
        
        RESULT=$(curl -s -w "\n%{http_code}" -X POST "$API_OWNER/messages/$FULL_ID/send" \
            -K "$AUTH_HEADER_FILE" \
            -H "Content-Length: 0")
        
        HTTP_CODE=$(echo "$RESULT" | tail -1)
        if [ "$HTTP_CODE" = "202" ]; then
            echo "{\"status\": \"draft sent on behalf of $OWNER_NAME\", \"sender\": \"$DELEGATE_EMAIL\", \"from\": \"$OWNER_EMAIL\", \"id\": \"$MSG_ID\"}"
        else
            echo "$RESULT" | head -n -1 | jq '.error // .'
        fi
        ;;

    # ==================== FOLDERS & INFO ====================
    folders)
        curl -s "$API_OWNER/mailFolders" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else (.value[] | {name: .displayName, total: .totalItemCount, unread: .unreadItemCount}) end'
        ;;
    
    stats)
        curl -s "$API_OWNER/mailFolders/inbox" \
            -K "$AUTH_HEADER_FILE" | jq 'if .error then {error: .error.message} else {folder: .displayName, total: .totalItemCount, unread: .unreadItemCount, owner: "'"$OWNER_EMAIL"'"} end'
        ;;
    
    whoami)
        echo "{\"delegate\": \"$DELEGATE_EMAIL\", \"delegate_name\": \"$DELEGATE_NAME\", \"owner\": \"$OWNER_EMAIL\", \"owner_name\": \"$OWNER_NAME\", \"mode\": \"delegate\"}"
        ;;

    # ==================== HELP ====================
    *)
        echo "Outlook Mail - Delegate Access"
        echo "Accessing mailbox: $OWNER_EMAIL"
        echo "Delegate: $DELEGATE_EMAIL"
        echo ""
        echo "Usage: outlook-mail.sh <command> [args]"
        echo ""
        echo "READING:"
        echo "  inbox [count]             - List latest emails"
        echo "  unread [count]            - List unread emails"
        echo "  search \"query\" [count]    - Search emails"
        echo "  from <email> [count]      - Emails from sender"
        echo "  read <id>                 - Read email content"
        echo "  attachments <id>          - List attachments"
        echo ""
        echo "MANAGING:"
        echo "  mark-read <id>            - Mark as read"
        echo "  mark-unread <id>          - Mark as unread"
        echo "  flag <id>                 - Flag as important"
        echo "  unflag <id>               - Remove flag"
        echo "  delete <id>               - Move to trash"
        echo "  archive <id>              - Move to archive"
        echo "  move <id> <folder>        - Move to folder"
        echo ""
        echo "SENDING AS SELF ($DELEGATE_NAME):"
        echo "  send <to> <subj> <body>   - Send email"
        echo "  reply <id> \"body\"         - Reply to email"
        echo "  forward <id> <to> [msg]   - Forward email"
        echo ""
        echo "SENDING AS OWNER ($OWNER_NAME) — requires SendAs permission:"
        echo "  send-as <to> <subj> <body>    - Send as owner"
        echo "  reply-as <id> \"body\"          - Reply as owner"
        echo "  forward-as <id> <to> [msg]    - Forward as owner"
        echo ""
        echo "SENDING ON BEHALF ($DELEGATE_NAME on behalf of $OWNER_NAME) — requires SendOnBehalf permission:"
        echo "  send-behalf <to> <subj> <body>   - Send on behalf"
        echo "  reply-behalf <id> \"body\"         - Reply on behalf"
        echo "  forward-behalf <id> <to> [msg]   - Forward on behalf"
        echo ""
        echo "NOTE: send-as and send-behalf use the same API call. The difference"
        echo "is determined by which Exchange permission is granted (SendAs vs"
        echo "SendOnBehalf). Do NOT grant both — Exchange always uses SendAs."
        echo ""
        echo "DRAFTS (saved to owner's mailbox):"
        echo "  draft <to> <subj> <body>  - Create draft"
        echo "  drafts [count]            - List drafts"
        echo "  send-draft <id>           - Send as self"
        echo "  send-draft-as <id>        - Send as owner"
        echo "  send-draft-behalf <id>    - Send on behalf"
        echo ""
        echo "INFO:"
        echo "  folders                   - List mail folders"
        echo "  stats                     - Inbox statistics"
        echo "  whoami                    - Show delegate info"
        ;;
esac
```

### scripts/outlook-token.sh

```shell
#!/bin/bash
# Outlook Token Management - Delegate Version
# Usage: outlook-token.sh <command>
#
# Uses tenant-specific endpoints (not /common)
# Supports auto-detection of tenant_id during setup

CONFIG_DIR="$HOME/.outlook-mcp"
CONFIG_FILE="$CONFIG_DIR/config.json"
CREDS_FILE="$CONFIG_DIR/credentials.json"

# Ensure config directory exists with secure permissions
ensure_config_dir() {
    if [ ! -d "$CONFIG_DIR" ]; then
        mkdir -p "$CONFIG_DIR"
    fi
    chmod 700 "$CONFIG_DIR"
}

# Secure write to credentials file
write_credentials() {
    local CONTENT="$1"
    ensure_config_dir
    echo "$CONTENT" > "$CREDS_FILE"
    chmod 600 "$CREDS_FILE"
}

# Load config
CLIENT_ID=$(jq -r '.client_id' "$CONFIG_FILE" 2>/dev/null)
CLIENT_SECRET=$(jq -r '.client_secret' "$CONFIG_FILE" 2>/dev/null)
TENANT_ID=$(jq -r '.tenant_id' "$CONFIG_FILE" 2>/dev/null)
OWNER_EMAIL=$(jq -r '.owner_email' "$CONFIG_FILE" 2>/dev/null)
DELEGATE_EMAIL=$(jq -r '.delegate_email' "$CONFIG_FILE" 2>/dev/null)
TIMEZONE=$(jq -r '.timezone // "UTC"' "$CONFIG_FILE" 2>/dev/null)
REFRESH_TOKEN=$(jq -r '.refresh_token' "$CREDS_FILE" 2>/dev/null)

# Validate tenant_id
if [ -z "$TENANT_ID" ] || [ "$TENANT_ID" = "null" ]; then
    echo '{"error": "No tenant_id in config.json. Add your Microsoft Entra tenant ID."}'
    exit 1
fi

# Token endpoint (tenant-specific, not /common)
TOKEN_URL="https://login.microsoftonline.com/$TENANT_ID/oauth2/v2.0/token"

SCOPE="offline_access User.Read Mail.ReadWrite Mail.Send Mail.ReadWrite.Shared Mail.Send.Shared Calendars.ReadWrite Calendars.ReadWrite.Shared"

case "$1" in
    refresh)
        if [ -z "$REFRESH_TOKEN" ] || [ "$REFRESH_TOKEN" = "null" ]; then
            echo '{"error": "No refresh token. Complete the authorization flow first."}'
            exit 1
        fi
        
        if [ -z "$CLIENT_ID" ] || [ "$CLIENT_ID" = "null" ]; then
            echo '{"error": "No client_id in config.json"}'
            exit 1
        fi
        
        if [ -z "$CLIENT_SECRET" ] || [ "$CLIENT_SECRET" = "null" ]; then
            echo '{"error": "No client_secret in config.json"}'
            exit 1
        fi
        
        # Refresh token using tenant-specific endpoint
        # POST data sent via stdin to avoid exposing secrets in process list
        RESPONSE=$(printf 'client_id=%s&client_secret=%s&refresh_token=%s&grant_type=refresh_token&scope=%s' \
            "$CLIENT_ID" "$CLIENT_SECRET" "$REFRESH_TOKEN" "$SCOPE" | \
            curl -s -X POST "$TOKEN_URL" --data @-)
        
        if echo "$RESPONSE" | jq -e '.access_token' > /dev/null 2>&1; then
            write_credentials "$RESPONSE"
            EXPIRES=$(echo "$RESPONSE" | jq '.expires_in')
            echo "{\"status\": \"token refreshed\", \"expires_in\": $EXPIRES, \"tenant\": \"$TENANT_ID\"}"
        else
            echo "$RESPONSE" | jq '{error: .error_description // .error // "Unknown error"}'
        fi
        ;;
    
    test)
        ACCESS_TOKEN=$(jq -r '.access_token' "$CREDS_FILE" 2>/dev/null)
        
        if [ -z "$ACCESS_TOKEN" ] || [ "$ACCESS_TOKEN" = "null" ]; then
            echo '{"error": "No access token. Run refresh or complete setup."}'
            exit 1
        fi
        
        # Secure auth header file
        AUTH_HEADER_FILE=$(mktemp)
        chmod 600 "$AUTH_HEADER_FILE"
        printf 'header "Authorization: Bearer %s"' "$ACCESS_TOKEN" > "$AUTH_HEADER_FILE"
        
        echo "Testing delegate access..."
        echo "Tenant: $TENANT_ID"
        echo ""
        
        # Test 1: Delegate's own identity
        echo "1. Delegate identity (who is authenticated):"
        DELEGATE_INFO=$(curl -s "https://graph.microsoft.com/v1.0/me" \
            -K "$AUTH_HEADER_FILE")
        
        if echo "$DELEGATE_INFO" | jq -e '.error' > /dev/null 2>&1; then
            echo "$DELEGATE_INFO" | jq '{error: .error.message, code: .error.code}'
            echo ""
            echo "⚠️  Token may be expired. Run: outlook-token.sh refresh"
        else
            echo "$DELEGATE_INFO" | jq '{authenticated_as: .userPrincipalName, display_name: .displayName}'
        fi
        
        echo ""
        
        # Test 2: Access to owner's mailbox
        echo "2. Owner mailbox access ($OWNER_EMAIL):"
        OWNER_INBOX=$(curl -s "https://graph.microsoft.com/v1.0/users/$OWNER_EMAIL/mailFolders/inbox" \
            -K "$AUTH_HEADER_FILE")
        
        if echo "$OWNER_INBOX" | jq -e '.error' > /dev/null 2>&1; then
            echo "$OWNER_INBOX" | jq '{error: .error.message, code: .error.code}'
            echo ""
            echo "⚠️  Cannot access owner's mailbox. Check delegate permissions."
        else
            echo "$OWNER_INBOX" | jq '{status: "OK", folder: .displayName, unread: .unreadItemCount, total: .totalItemCount}'
        fi
        
        echo ""
        
        # Test 3: Access to owner's calendar
        echo "3. Owner calendar access ($OWNER_EMAIL):"
        OWNER_CAL=$(curl -s "https://graph.microsoft.com/v1.0/users/$OWNER_EMAIL/calendar" \
            -K "$AUTH_HEADER_FILE")
        
        if echo "$OWNER_CAL" | jq -e '.error' > /dev/null 2>&1; then
            echo "$OWNER_CAL" | jq '{error: .error.message, code: .error.code}'
            echo ""
            echo "⚠️  Cannot access owner's calendar. Check delegate permissions."
        else
            echo "$OWNER_CAL" | jq '{status: "OK", calendar: .name, canEdit: .canEdit}'
        fi
        
        echo ""
        echo "4. Timezone configured: $TIMEZONE"
        echo ""
        echo "Summary:"
        echo "  Tenant:   $TENANT_ID"
        echo "  Delegate: $DELEGATE_EMAIL"
        echo "  Owner:    $OWNER_EMAIL"
        echo "  Timezone: $TIMEZONE"
        echo "  Mode:     Delegate Access"
        rm -f "$AUTH_HEADER_FILE"
        ;;
    
    get)
        ACCESS_TOKEN=$(jq -r '.access_token' "$CREDS_FILE" 2>/dev/null)
        if [ -z "$ACCESS_TOKEN" ] || [ "$ACCESS_TOKEN" = "null" ]; then
            echo '{"error": "No access token"}'
            exit 1
        fi
        echo "$ACCESS_TOKEN"
        ;;
    
    info)
        OWNER_NAME=$(jq -r '.owner_name // "not set"' "$CONFIG_FILE" 2>/dev/null)
        DELEGATE_NAME=$(jq -r '.delegate_name // "not set"' "$CONFIG_FILE" 2>/dev/null)
        
        echo "Delegate Configuration:"
        echo "  Config dir:     $CONFIG_DIR"
        echo "  Tenant ID:      $TENANT_ID"
        echo "  Client ID:      ${CLIENT_ID:0:8}..."
        echo ""
        echo "  Delegate email: $DELEGATE_EMAIL"
        echo "  Delegate name:  $DELEGATE_NAME"
        echo ""
        echo "  Owner email:    $OWNER_EMAIL"
        echo "  Owner name:     $OWNER_NAME"
        echo ""
        echo "  Timezone:       $TIMEZONE"
        echo ""
        
        if [ -f "$CREDS_FILE" ]; then
            EXPIRES=$(jq -r '.expires_in // "unknown"' "$CREDS_FILE")
            HAS_REFRESH=$(jq -r 'if .refresh_token then "yes" else "no" end' "$CREDS_FILE")
            echo "  Token exists:   yes"
            echo "  Expires in:     $EXPIRES seconds (from last refresh)"
            echo "  Refresh token:  $HAS_REFRESH"
        else
            echo "  Token exists:   no"
        fi
        ;;
    
    auth-url)
        # Generate authorization URL for initial setup
        if [ -z "$CLIENT_ID" ] || [ "$CLIENT_ID" = "null" ]; then
            echo '{"error": "No client_id in config.json"}'
            exit 1
        fi
        
        REDIRECT="http://localhost:8400/callback"
        SCOPE_ENCODED="offline_access%20User.Read%20Mail.ReadWrite%20Mail.Send%20Mail.ReadWrite.Shared%20Mail.Send.Shared%20Calendars.ReadWrite%20Calendars.ReadWrite.Shared"
        
        # Use tenant-specific auth endpoint
        AUTH_URL="https://login.microsoftonline.com/$TENANT_ID/oauth2/v2.0/authorize?client_id=$CLIENT_ID&response_type=code&redirect_uri=$REDIRECT&scope=$SCOPE_ENCODED"
        
        echo "Authorization URL (tenant-specific):"
        echo ""
        echo "$AUTH_URL"
        echo ""
        echo "1. Open this URL in a browser"
        echo "2. Sign in as the DELEGATE account ($DELEGATE_EMAIL)"
        echo "3. Copy the 'code' parameter from the redirect URL"
        echo "4. Run: outlook-token.sh exchange <code>"
        ;;
    
    exchange)
        # Exchange authorization code for tokens
        CODE="$2"
        
        if [ -z "$CODE" ]; then
            echo "Usage: outlook-token.sh exchange <authorization-code>"
            echo ""
            echo "Get the code by running: outlook-token.sh auth-url"
            exit 1
        fi
        
        if [ -z "$CLIENT_ID" ] || [ "$CLIENT_ID" = "null" ]; then
            echo '{"error": "No client_id in config.json"}'
            exit 1
        fi
        
        if [ -z "$CLIENT_SECRET" ] || [ "$CLIENT_SECRET" = "null" ]; then
            echo '{"error": "No client_secret in config.json"}'
            exit 1
        fi
        
        REDIRECT="http://localhost:8400/callback"
        
        # Exchange code using tenant-specific endpoint
        # POST data sent via stdin to avoid exposing secrets in process list
        RESPONSE=$(printf 'client_id=%s&client_secret=%s&code=%s&redirect_uri=%s&grant_type=authorization_code&scope=%s' \
            "$CLIENT_ID" "$CLIENT_SECRET" "$CODE" "$REDIRECT" "$SCOPE" | \
            curl -s -X POST "$TOKEN_URL" --data @-)
        
        if echo "$RESPONSE" | jq -e '.access_token' > /dev/null 2>&1; then
            write_credentials "$RESPONSE"
            
            EXPIRES=$(echo "$RESPONSE" | jq '.expires_in')
            echo "{\"status\": \"authorized\", \"expires_in\": $EXPIRES}"
            echo ""
            echo "Credentials saved to $CREDS_FILE"
            echo "Run 'outlook-token.sh test' to verify access"
        else
            echo "$RESPONSE" | jq '{error: .error_description // .error // "Unknown error"}'
        fi
        ;;
    
    detect-tenant)
        # Auto-detect tenant ID from current token
        ACCESS_TOKEN=$(jq -r '.access_token' "$CREDS_FILE" 2>/dev/null)
        
        if [ -z "$ACCESS_TOKEN" ] || [ "$ACCESS_TOKEN" = "null" ]; then
            echo '{"error": "No access token. Cannot detect tenant."}'
            exit 1
        fi
        
        AUTH_HEADER_FILE=$(mktemp)
        chmod 600 "$AUTH_HEADER_FILE"
        printf 'header "Authorization: Bearer %s"' "$ACCESS_TOKEN" > "$AUTH_HEADER_FILE"
        
        # Get organization info
        ORG_INFO=$(curl -s "https://graph.microsoft.com/v1.0/organization" \
            -K "$AUTH_HEADER_FILE")
        
        if echo "$ORG_INFO" | jq -e '.error' > /dev/null 2>&1; then
            echo '{"error": "Cannot detect tenant. Check token permissions."}'
            exit 1
        fi
        
        DETECTED_TENANT=$(echo "$ORG_INFO" | jq -r '.value[0].id')
        TENANT_NAME=$(echo "$ORG_INFO" | jq -r '.value[0].displayName')
        
        echo "{\"tenant_id\": \"$DETECTED_TENANT\", \"tenant_name\": \"$TENANT_NAME\"}"
        echo ""
        echo "To update config.json, add:"
        echo "  \"tenant_id\": \"$DETECTED_TENANT\""
        rm -f "$AUTH_HEADER_FILE"
        ;;
    
    *)
        echo "Outlook Token Management - Delegate Version"
        echo "Tenant: $TENANT_ID"
        echo ""
        echo "Usage: outlook-token.sh <command>"
        echo ""
        echo "AUTHORIZATION:"
        echo "  auth-url            - Generate authorization URL"
        echo "  exchange <code>     - Exchange auth code for tokens"
        echo ""
        echo "TOKEN MANAGEMENT:"
        echo "  refresh             - Refresh access token"
        echo "  get                 - Print current access token"
        echo "  test                - Test connection to both accounts"
        echo "  info                - Show configuration info"
        echo ""
        echo "UTILITIES:"
        echo "  detect-tenant       - Auto-detect tenant ID from token"
        ;;
esac
```

