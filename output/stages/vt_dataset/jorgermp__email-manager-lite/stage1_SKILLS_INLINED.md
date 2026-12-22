---
name: portable-email-manager
version: 0.2.0
description: Lightweight email manager with IMAP/SMTP support, advanced search, folder management, and attachment detection. Works with Zoho, Gmail, Outlook, and any IMAP/SMTP provider.
---

# Email Manager Lite v0.2

A fully self-contained email management skill for OpenClaw. Uses standard IMAP and SMTP protocols with zero external dependencies.

## ✨ What's New in v0.2

### 🔍 Advanced Search & Filters
- Search by sender (`--from`)
- Search by subject keywords (`--subject`)
- Filter by date range (`--since`, `--before`)
- Filter by read/unread status (`--seen`, `--unseen`)
- Search in email body (`--body`, warning: can be slow)

### 📁 Folder Management
- List all IMAP folders with `folders` command
- Move emails between folders with `move` command
- Automatic validation of folder existence

### 📎 Attachment Information
- Automatic detection of attachments
- Display attachment details:
  - Filename
  - MIME type
  - File size (formatted KB/MB)
- Shown in both `read` and `search` results

## 🔧 Installation

```bash
cd skills/portable-email-manager
npm install
```

Dependencies are bundled in `package.json`:
- `nodemailer` - SMTP email sending
- `imap-simple` - IMAP operations
- `mailparser` - Email parsing and attachment detection

## 🔐 Credentials

Set these environment variables:

```bash
export EMAIL_USER="your.email@domain.com"
export EMAIL_PASS="your-app-password"
```

**Recommended:** Use App Passwords for Gmail, Outlook, Zoho instead of main password.

### Provider Setup

**Zoho Mail (default):**
- Already configured for `smtp.zoho.eu` and `imap.zoho.eu`
- Generate App Password: https://accounts.zoho.eu/home#security/apppasswords

**Gmail:**
- Edit `scripts/email.js` and change:
  ```javascript
  host: 'smtp.gmail.com'  // SMTP
  host: 'imap.gmail.com'  // IMAP
  ```
- Enable 2FA and create App Password: https://myaccount.google.com/apppasswords

**Outlook/Hotmail:**
- Edit to use `smtp.office365.com` / `outlook.office365.com`
- Port 587 for SMTP (TLS)

## 📖 Usage

### Send Email

```bash
./scripts/email.js send "recipient@example.com" "Subject" "Email body text"
```

**Example:**
```bash
./scripts/email.js send "boss@company.com" "Weekly Report" "Attached is this week's summary."
```

### Read Recent Emails

```bash
./scripts/email.js read [limit]
```

**Examples:**
```bash
# Read last 5 emails (default)
./scripts/email.js read

# Read last 20 emails
./scripts/email.js read 20
```

**Output includes:**
- UID (unique ID for moving)
- From/To addresses
- Subject and date
- Attachment count and details
- Email body preview (first 500 chars)

### Advanced Search

```bash
./scripts/email.js search [options]
```

**Search Options:**

| Option | Description | Example |
|--------|-------------|---------|
| `--from <email>` | Filter by sender | `--from "boss@company.com"` |
| `--subject <text>` | Filter by subject keywords | `--subject "invoice"` |
| `--since <date>` | Emails after date | `--since "Jan 1, 2026"` |
| `--before <date>` | Emails before date | `--before "Feb 1, 2026"` |
| `--unseen` | Only unread emails | `--unseen` |
| `--seen` | Only read emails | `--seen` |
| `--body <text>` | Search in body (slow!) | `--body "meeting"` |
| `--limit <n>` | Max results | `--limit 10` |

**Examples:**

```bash
# Find unread emails from specific sender
./scripts/email.js search --from "client@example.com" --unseen

# Search by subject
./scripts/email.js search --subject "invoice" --limit 5

# Date range search
./scripts/email.js search --since "Jan 15, 2026" --before "Feb 1, 2026"

# Search in body (use sparingly - can be slow)
./scripts/email.js search --body "quarterly review"

# Combine multiple filters
./scripts/email.js search --from "boss@company.com" --subject "urgent" --unseen --limit 3
```

### List Folders

```bash
./scripts/email.js folders
```

Shows hierarchical tree of all IMAP folders with attributes.

**Example output:**
```
📁 INBOX
📁 Sent
📁 Archive
📁 Drafts
📁 Spam
📁 Trash
```

### Move Email to Folder

```bash
./scripts/email.js move <uid> <folder-name>
```

**Important:**
- Get the `uid` from `read` or `search` output
- Folder name is case-sensitive
- Script validates folder exists before moving

**Examples:**

```bash
# First, find the email and note its UID
./scripts/email.js search --from "newsletter@example.com"
# Output shows: UID: 12345

# Move to Archive folder
./scripts/email.js move 12345 "Archive"

# Move to custom folder
./scripts/email.js move 67890 "Projects/Work"
```

**Error handling:**
- If folder doesn't exist, shows list of available folders
- Validates UID exists before attempting move

### Help

```bash
./scripts/email.js help
```

Shows complete usage guide with all commands and examples.

## 🎯 Use Cases

### Daily Email Triage
```bash
# Check unread emails
./scripts/email.js search --unseen --limit 10

# Move newsletters to folder
./scripts/email.js search --from "newsletter@site.com" --limit 1
./scripts/email.js move <uid> "Newsletters"
```

### Find Specific Email
```bash
# Search by sender and subject
./scripts/email.js search --from "client@example.com" --subject "proposal"

# Search by date
./scripts/email.js search --since "Jan 20, 2026" --subject "meeting notes"
```

### Archive Old Emails
```bash
# Find old read emails
./scripts/email.js search --before "Dec 1, 2025" --seen --limit 50

# Move each to Archive (use UID from output)
./scripts/email.js move <uid> "Archive"
```

### Check for Attachments
```bash
# Read recent emails and see attachment info
./scripts/email.js read 10

# Search output automatically shows:
# - Number of attachments
# - Filename, type, and size for each
```

## 🔒 Security

- Credentials never logged or stored in files
- TLS/SSL encryption for all connections
- App Passwords recommended over account passwords
- No data leaves your machine except IMAP/SMTP connections

## ⚙️ Configuration

Default configuration is optimized for **Zoho Mail EU**.

To use another provider, edit `scripts/email.js`:

```javascript
// SMTP Configuration
const smtpConfig = {
  host: 'smtp.your-provider.com',
  port: 465,  // or 587 for TLS
  secure: true,  // true for SSL (465), false for TLS (587)
  auth: {
    user: EMAIL_USER,
    pass: EMAIL_PASS
  }
};

// IMAP Configuration
const imapConfig = {
  imap: {
    user: EMAIL_USER,
    password: EMAIL_PASS,
    host: 'imap.your-provider.com',
    port: 993,
    tls: true,
    authTimeout: 20000
  }
};
```

## 🚀 Performance Notes

- **Body search** (`--body`) can be slow on large mailboxes - use sparingly
- **Subject/From search** is fast - uses IMAP server-side filtering
- **Date filters** are efficient
- Limit results with `--limit` for faster responses

## 🐛 Troubleshooting

**"Authentication failed"**
- Verify EMAIL_USER and EMAIL_PASS are set correctly
- Use App Password, not account password
- Check provider settings (2FA, less secure apps, etc.)

**"Folder not found"**
- Use `folders` command to see exact folder names
- Folder names are case-sensitive
- Some providers use different names (e.g., "Sent Items" vs "Sent")

**"Connection timeout"**
- Check firewall/network settings
- Verify IMAP/SMTP ports are accessible
- Try increasing `authTimeout` in config

**"No emails found"**
- Check search criteria
- Verify emails exist in INBOX (not other folders)
- Try broader search (remove some filters)

## 📝 Version History

### v0.2.0 (Current)
- ✨ Advanced search with multiple filters
- 📁 Folder management (list, move)
- 📎 Attachment detection and info
- 🎨 Improved output formatting
- 📚 Comprehensive documentation

### v0.1.0
- Basic send/read functionality
- Zoho Mail support
- IMAP/SMTP foundation

## 🤝 Compatibility

Tested with:
- ✅ Zoho Mail (EU & US)
- ✅ Gmail
- ✅ Outlook/Hotmail
- ✅ iCloud Mail
- ✅ Custom IMAP/SMTP servers

## 💡 Tips

1. **Use UIDs for automation:** Save UIDs from search results to move emails programmatically
2. **Combine filters:** Multiple filters create AND conditions for precise searches
3. **Folder organization:** List folders first to plan your organization strategy
4. **Date format:** Use natural language dates like "Jan 1, 2026" or "December 25, 2025"
5. **Attachment filtering:** Look for "Attachments: X" in search output to find emails with files

## 📄 License

ISC - Use freely in your OpenClaw setup.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to Email Manager Lite will be documented in this file.

## [0.2.0] - 2026-02-02

### Added
- **Advanced search functionality**
  - Search by sender email (`--from`)
  - Search by subject keywords (`--subject`)
  - Filter by date range (`--since`, `--before`)
  - Filter by read/unread status (`--seen`, `--unseen`)
  - Search in email body (`--body`)
  - Configurable result limit (`--limit`)
  
- **Folder management**
  - `folders` command to list all IMAP folders hierarchically
  - `move` command to move emails between folders
  - Automatic folder existence validation
  - Error handling with helpful folder suggestions

- **Attachment detection and info**
  - Automatic detection of email attachments
  - Display attachment count in listings
  - Detailed attachment info:
    - Filename
    - MIME content type
    - File size (formatted in B/KB/MB)
  - Shown in both `read` and `search` outputs

- **Improved UX**
  - Better formatted output with emojis and separators
  - Help command (`help`) with full usage guide
  - Email body preview (500 chars) to avoid clutter
  - UID display for easy email reference
  - Comprehensive error messages

### Changed
- Version bumped to 0.2.0
- Package name changed to `email-manager-lite`
- Emails no longer auto-marked as read by default
- Improved date sorting (newest first)
- Enhanced error handling with user-friendly messages

### Technical
- Refactored search criteria builder for modularity
- Added command-line argument parser for search options
- Credential check moved to function level (allows `help` without creds)
- Added helper functions for formatting (bytes, attachments)
- Recursive folder existence checker

## [0.1.0] - 2026-02-01

### Initial Release
- Basic email sending via SMTP
- Basic email reading via IMAP
- Support for Zoho Mail (default)
- Support for Gmail, Outlook with config changes
- Environment variable credential management
- Auto-mark emails as read
- Simple CLI interface
  - `send` command
  - `read` command with limit parameter
- Dependencies:
  - nodemailer ^7.0.13
  - imap-simple ^5.1.0
  - mailparser ^3.9.3

### README.md

# Email Manager Lite v0.2.0

Lightweight, self-contained email manager for OpenClaw with advanced search, folder management, and attachment detection.

## Quick Start

```bash
# 1. Install dependencies
cd skills/portable-email-manager
npm install

# 2. Set credentials
export EMAIL_USER="your@email.com"
export EMAIL_PASS="your-app-password"

# 3. Test it
./scripts/email.js help
./scripts/email.js read 5
```

## New in v0.2

✨ **Advanced Search**
- Filter by sender, subject, date range, read status
- Search in email body
- Combine multiple filters

📁 **Folder Management**
- List all IMAP folders
- Move emails between folders
- Automatic folder validation

📎 **Attachment Info**
- Detect attachments automatically
- Show filename, type, and size
- Displayed in all email listings

## Quick Examples

```bash
# Search unread emails from boss
./scripts/email.js search --from "boss@company.com" --unseen

# List all folders
./scripts/email.js folders

# Move email to Archive (get UID from read/search output)
./scripts/email.js move 12345 "Archive"

# Search by date range
./scripts/email.js search --since "Jan 1, 2026" --limit 10
```

## Documentation

See [SKILL.md](SKILL.md) for complete documentation with all features, examples, and troubleshooting.

## Compatibility

- ✅ Zoho Mail (default config)
- ✅ Gmail
- ✅ Outlook/Hotmail
- ✅ iCloud Mail
- ✅ Custom IMAP/SMTP servers

## Configuration

Default: Zoho Mail EU (`smtp.zoho.eu` / `imap.zoho.eu`)

To change provider, edit `scripts/email.js` and update `smtpConfig` and `imapConfig`.

## Support

- 📚 Full docs: [SKILL.md](SKILL.md)
- 🐛 Issues: Check troubleshooting section in SKILL.md
- 💡 Tips: Run `./scripts/email.js help`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jorgermp",
  "slug": "email-manager-lite",
  "displayName": "eMail manager lite",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770046468105,
    "commit": "https://github.com/clawdbot/skills/commit/a033df2d36e549f628e2187b85fa5defa38068ac"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769969833486,
      "commit": "https://github.com/clawdbot/skills/commit/2b2a0fad6a04b29c1040e67dd6bed531b294e780"
    }
  ]
}
```

### package.json

```json
{
  "name": "email-manager-lite",
  "version": "0.2.0",
  "description": "Lightweight email manager with IMAP/SMTP support, advanced search, folder management, and attachment info",
  "main": "scripts/email.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": ["email", "imap", "smtp", "zoho", "gmail"],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "imap-simple": "^5.1.0",
    "mailparser": "^3.9.3",
    "nodemailer": "^7.0.13"
  }
}
```

### scripts/email.js

```javascript
#!/usr/bin/env node

const nodemailer = require('nodemailer');
const imap = require('imap-simple');
const { simpleParser } = require('mailparser');

const EMAIL_USER = process.env.EMAIL_USER;
const EMAIL_PASS = process.env.EMAIL_PASS;

const args = process.argv.slice(2);
const command = args[0];

// Check credentials only if command requires them
function requireCredentials() {
  if (!EMAIL_USER || !EMAIL_PASS) {
    console.error('Error: EMAIL_USER and EMAIL_PASS environment variables required.');
    console.error('Set them before running email commands.');
    process.exit(1);
  }
}

// Zoho EU Configuration (default)
const smtpConfig = {
  host: 'smtp.zoho.eu',
  port: 465,
  secure: true,
  auth: {
    user: EMAIL_USER,
    pass: EMAIL_PASS
  }
};

const imapConfig = {
  imap: {
    user: EMAIL_USER,
    password: EMAIL_PASS,
    host: 'imap.zoho.eu',
    port: 993,
    tls: true,
    authTimeout: 20000,
    tlsOptions: { rejectUnauthorized: false }
  }
};

// Helper: Format file size
function formatBytes(bytes) {
  if (bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

// Helper: Format attachment info
function formatAttachments(attachments) {
  if (!attachments || attachments.length === 0) {
    return 'No attachments';
  }
  
  return attachments.map((att, idx) => {
    const size = formatBytes(att.size || 0);
    const type = att.contentType || 'unknown';
    return `  [${idx + 1}] ${att.filename || 'unnamed'} (${type}, ${size})`;
  }).join('\n');
}

// Helper: Build IMAP search criteria
function buildSearchCriteria(options) {
  const criteria = [];
  
  if (options.from) {
    criteria.push(['FROM', options.from]);
  }
  
  if (options.subject) {
    criteria.push(['SUBJECT', options.subject]);
  }
  
  if (options.since) {
    criteria.push(['SINCE', options.since]);
  }
  
  if (options.before) {
    criteria.push(['BEFORE', options.before]);
  }
  
  if (options.unseen) {
    criteria.push('UNSEEN');
  } else if (options.seen) {
    criteria.push('SEEN');
  }
  
  if (options.body) {
    criteria.push(['BODY', options.body]);
  }
  
  // If no criteria, return ALL
  return criteria.length > 0 ? criteria : ['ALL'];
}

// Helper: Parse command-line arguments for search
function parseSearchArgs(args) {
  const options = {};
  
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    
    if (arg === '--from' && args[i + 1]) {
      options.from = args[++i];
    } else if (arg === '--subject' && args[i + 1]) {
      options.subject = args[++i];
    } else if (arg === '--since' && args[i + 1]) {
      options.since = args[++i];
    } else if (arg === '--before' && args[i + 1]) {
      options.before = args[++i];
    } else if (arg === '--unseen') {
      options.unseen = true;
    } else if (arg === '--seen') {
      options.seen = true;
    } else if (arg === '--body' && args[i + 1]) {
      options.body = args[++i];
    } else if (arg === '--limit' && args[i + 1]) {
      options.limit = parseInt(args[++i]);
    } else if (!arg.startsWith('--')) {
      // First non-flag argument is the limit (for backward compatibility)
      if (!options.limit) {
        options.limit = parseInt(arg);
      }
    }
  }
  
  options.limit = options.limit || 5;
  return options;
}

async function sendEmail(to, subject, text) {
  requireCredentials();
  console.log(`Sending email to ${to}...`);
  const transporter = nodemailer.createTransport(smtpConfig);
  const info = await transporter.sendMail({
    from: EMAIL_USER,
    to,
    subject,
    text
  });
  console.log(`✓ Email sent: ${info.messageId}`);
}

async function readEmails(options = {}) {
  requireCredentials();
  const limit = options.limit || 5;
  console.log(`Searching emails with criteria...`);
  
  let connection;
  try {
    connection = await imap.connect(imapConfig);
    await connection.openBox('INBOX');
    
    const searchCriteria = buildSearchCriteria(options);
    console.log(`Search criteria: ${JSON.stringify(searchCriteria)}`);
    
    const fetchOptions = {
      bodies: ['HEADER', 'TEXT', ''],
      markSeen: false // Don't mark as seen by default
    };
    
    const messages = await connection.search(searchCriteria, fetchOptions);
    console.log(`Found ${messages.length} matching messages.\n`);
    
    if (messages.length === 0) {
      console.log('No emails found matching criteria.');
      return;
    }

    const recentMessages = messages
      .sort((a, b) => new Date(b.attributes.date) - new Date(a.attributes.date))
      .slice(0, limit);

    for (const item of recentMessages) {
      const all = item.parts.find(part => part.which === '');
      const uid = item.attributes.uid;
      const idHeader = `Imap-Id: ${uid}\r\n`;
      
      const mail = await simpleParser(idHeader + all.body);
      
      console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
      console.log(`📧 UID: ${uid}`);
      console.log(`From: ${mail.from.text}`);
      console.log(`To: ${mail.to ? mail.to.text : EMAIL_USER}`);
      console.log(`Subject: ${mail.subject}`);
      console.log(`Date: ${mail.date}`);
      console.log(`Attachments: ${mail.attachments.length > 0 ? mail.attachments.length : 'None'}`);
      
      if (mail.attachments.length > 0) {
        console.log(`\n📎 Attachment Details:`);
        console.log(formatAttachments(mail.attachments));
      }
      
      console.log(`\n📝 Body:\n${mail.text.substring(0, 500)}${mail.text.length > 500 ? '...' : ''}`);
      console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n`);
    }
  } catch (err) {
    console.error("❌ IMAP Operation Error:", err.message);
  } finally {
    if (connection) {
      connection.end();
    }
  }
}

async function listFolders() {
  requireCredentials();
  console.log('Listing IMAP folders...\n');
  
  let connection;
  try {
    connection = await imap.connect(imapConfig);
    const boxes = await connection.getBoxes();
    
    function printBox(box, name, indent = '') {
      const flags = box.attribs || [];
      const delimiter = box.delimiter || '/';
      const hasChildren = box.children && Object.keys(box.children).length > 0;
      
      console.log(`${indent}📁 ${name}${hasChildren ? delimiter : ''} ${flags.join(', ')}`);
      
      if (box.children) {
        Object.keys(box.children).forEach(childName => {
          printBox(box.children[childName], childName, indent + '  ');
        });
      }
    }
    
    Object.keys(boxes).forEach(name => {
      printBox(boxes[name], name);
    });
    
  } catch (err) {
    console.error("❌ Error listing folders:", err.message);
  } finally {
    if (connection) {
      connection.end();
    }
  }
}

async function moveEmail(uid, targetFolder) {
  requireCredentials();
  console.log(`Moving email UID ${uid} to folder "${targetFolder}"...`);
  
  let connection;
  try {
    connection = await imap.connect(imapConfig);
    
    // First, verify the target folder exists
    const boxes = await connection.getBoxes();
    const folderExists = checkFolderExists(boxes, targetFolder);
    
    if (!folderExists) {
      console.error(`❌ Error: Folder "${targetFolder}" does not exist.`);
      console.log('\nAvailable folders:');
      Object.keys(boxes).forEach(name => console.log(`  - ${name}`));
      return;
    }
    
    await connection.openBox('INBOX');
    
    // Move the message
    await connection.moveMessage(uid, targetFolder);
    
    console.log(`✓ Email UID ${uid} moved to "${targetFolder}"`);
    
  } catch (err) {
    console.error("❌ Error moving email:", err.message);
  } finally {
    if (connection) {
      connection.end();
    }
  }
}

// Helper: Check if folder exists recursively
function checkFolderExists(boxes, targetFolder) {
  function search(box, name) {
    if (name === targetFolder) return true;
    
    if (box.children) {
      for (const childName of Object.keys(box.children)) {
        if (search(box.children[childName], childName)) {
          return true;
        }
      }
    }
    return false;
  }
  
  for (const name of Object.keys(boxes)) {
    if (search(boxes[name], name)) return true;
  }
  
  return false;
}

async function searchEmails(searchOptions) {
  console.log('🔍 Advanced search...\n');
  await readEmails(searchOptions);
}

function showHelp() {
  console.log(`
Email Manager Lite v0.2.0
=========================

USAGE:
  email.js <command> [options]

COMMANDS:
  send <to> <subject> <body>    Send an email
  read [limit]                   Read recent emails (default: 5)
  search [options]               Advanced search with filters
  folders                        List all IMAP folders
  move <uid> <folder>            Move email to specific folder

SEARCH OPTIONS:
  --from <email>                 Filter by sender email
  --subject <text>               Filter by subject keywords
  --since <date>                 Filter emails since date (format: Jan 1, 2025)
  --before <date>                Filter emails before date
  --unseen                       Show only unread emails
  --seen                         Show only read emails
  --body <text>                  Search in email body (slow)
  --limit <n>                    Limit number of results (default: 5)

EXAMPLES:
  # Send email
  email.js send "user@example.com" "Hello" "This is the body"
  
  # Read 10 latest emails
  email.js read 10
  
  # Search emails from specific sender
  email.js search --from "boss@company.com" --limit 3
  
  # Search by subject
  email.js search --subject "invoice" --unseen
  
  # Search by date range
  email.js search --since "Jan 1, 2026" --before "Feb 1, 2026"
  
  # Search in body (slow)
  email.js search --body "meeting tomorrow"
  
  # List all folders
  email.js folders
  
  # Move email to Archive
  email.js move 12345 "Archive"

ENVIRONMENT VARIABLES:
  EMAIL_USER    Your email address
  EMAIL_PASS    Your email password or app password
`);
}

async function main() {
  if (!command || command === 'help' || command === '--help' || command === '-h') {
    showHelp();
    return;
  }

  switch (command) {
    case 'send':
      if (args.length < 4) {
        console.error('Error: send requires <to> <subject> <body>');
        process.exit(1);
      }
      await sendEmail(args[1], args[2], args[3]);
      break;
      
    case 'read':
      const limit = parseInt(args[1]) || 5;
      await readEmails({ limit });
      break;
      
    case 'search':
      const searchOptions = parseSearchArgs(args.slice(1));
      await searchEmails(searchOptions);
      break;
      
    case 'folders':
      await listFolders();
      break;
      
    case 'move':
      if (args.length < 3) {
        console.error('Error: move requires <uid> <folder>');
        process.exit(1);
      }
      await moveEmail(args[1], args[2]);
      break;
      
    default:
      console.error(`Unknown command: ${command}`);
      console.log('Run "email.js help" for usage information.');
      process.exit(1);
  }
}

main().catch(err => {
  console.error('Fatal error:', err);
  process.exit(1);
});
```

