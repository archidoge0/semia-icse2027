---
name: dropbox-integration
description: Read-only Dropbox integration for browsing, searching, and downloading files from your Dropbox account. Includes automatic OAuth token refresh, secure credential storage, and comprehensive setup guide. Perfect for accessing your Dropbox files from OpenClaw without giving write access.
---

# Dropbox Integration

## Overview

This skill provides **read-only** access to your Dropbox account, allowing you to browse folders, search files, and download content from OpenClaw. It uses OAuth 2.0 authentication with automatic token refresh for seamless long-term access.

**Perfect for:** Safely accessing your Dropbox files without worrying about accidental modifications or deletions.

## Capabilities

### Browse Files & Folders
- List contents of any folder in your Dropbox
- View file sizes and modification dates
- Navigate folder hierarchies

### Search Files
- Full-text search across file names
- Find files anywhere in your Dropbox
- Get file metadata and locations

### Download Files
- Download any file from your Dropbox
- Save to local filesystem
- Batch download support

### Automatic Token Management
- OAuth 2.0 authentication with refresh tokens
- Automatic token refresh (no manual re-authentication)
- Secure credential storage
- Token expiration handling with 5-minute buffer

## Security & Permissions

This skill is configured for **read-only access** with the following Dropbox scopes:

- `files.metadata.read` - Read file/folder metadata
- `files.content.read` - Read file content
- `account_info.read` - Read account information

**NOT included:**
- ❌ `files.content.write` - Cannot upload or modify files
- ❌ `files.metadata.write` - Cannot rename or move files
- ❌ `files.permanent_delete` - Cannot delete files

This ensures your Dropbox content remains safe from accidental modifications.

## Prerequisites

Before using this skill, you need:

1. A **Dropbox account** (free or paid)
2. A **Dropbox App** registration (takes 5 minutes)
3. **App key** and **App secret** from your Dropbox App
4. Node.js with `dropbox` package (auto-installed)

**Setup time: ~10 minutes**

See [Setup Guide](references/setup-guide.md) for step-by-step instructions.

## Quick Start

### 1. Create Dropbox App

Visit https://www.dropbox.com/developers/apps/create and create a new app:

- **API:** Scoped access
- **Access type:** Full Dropbox (or App folder for restricted access)
- **App name:** Something unique like "OpenClaw-YourName"

### 2. Configure OAuth

In your app's settings:
1. Add redirect URI: `http://localhost:3000/callback`
2. Copy your **App key** and **App secret**
3. Under **Permissions** tab, enable:
   - `files.metadata.read`
   - `files.content.read`
   - `account_info.read`

### 3. Save Credentials

Create `credentials.json` in the skill directory:

```json
{
  "app_key": "your_dropbox_app_key_here",
  "app_secret": "your_dropbox_app_secret_here"
}
```

**Important:** This file is gitignored and will never be committed.

### 4. Run OAuth Setup

```bash
node setup-oauth.js
```

This will:
1. Open your browser for Dropbox authorization
2. Start a local server to capture the authorization code
3. Exchange the code for access + refresh tokens
4. Save tokens securely to `token.json`

### 5. Test Connection

```bash
node test-connection.js
```

If successful, you'll see your Dropbox account information!

## Usage Examples

### Browse a Folder

```bash
# List root folder
node browse.js

# List specific folder
node browse.js "/Documents"
node browse.js "/Photos/2024"
```

Output:
```
📁 Listing: /Documents

📄 report.pdf (2.3 MB) - 2024-02-01
📄 presentation.pptx (5.1 MB) - 2024-01-28
📁 Projects
📁 Archive

Total: 4 items
```

### Search Files

```bash
node search-files.js "budget 2024"
node search-files.js "contract"
```

Output:
```
🔍 Searching for: "budget 2024"

✅ Found 3 matches:

📄 /Finance/budget-2024-q1.xlsx
   Size: 156.3 KB
   Modified: 2024-01-15T10:30:00Z

📄 /Reports/budget-2024-summary.pdf
   Size: 2.1 MB
   Modified: 2024-02-01T14:22:00Z
```

### Download Files

```bash
# Download to local file
node download.js "/Documents/report.pdf" "./downloads/report.pdf"

# Download to current directory
node download.js "/Photos/vacation.jpg" "./vacation.jpg"
```

Output:
```
📥 Downloading: /Documents/report.pdf
✅ Saved to: ./downloads/report.pdf (2.3 MB)
```

## Integration with OpenClaw

From OpenClaw, you can use the `exec` tool to run these scripts:

**Browse files:**
```
Run: node /path/to/dropbox-integration/browse.js "/Documents"
```

**Search for files:**
```
Run: node /path/to/dropbox-integration/search-files.js "contract"
```

**Download a file:**
```
Run: node /path/to/dropbox-integration/download.js "/path/in/dropbox" "./local/path"
```

Or create custom automation workflows that use the `dropbox-helper.js` module directly.

## How It Works

### Authentication Flow

1. **Initial Setup:** User authorizes the app via OAuth 2.0
2. **Token Storage:** Access token + refresh token saved to `token.json`
3. **Auto-Refresh:** Before each API call, checks if token needs refresh
4. **Seamless Access:** Automatically refreshes tokens 5 minutes before expiration

### Token Lifecycle

- **Access Token:** Short-lived (typically 4 hours)
- **Refresh Token:** Long-lived (doesn't expire unless revoked)
- **Auto-refresh:** Happens transparently in `dropbox-helper.js`
- **Refresh Buffer:** 5 minutes before expiration to prevent edge cases

### File Structure

```
dropbox-integration/
├── SKILL.md                 # This file
├── dropbox-helper.js        # Auto-refresh Dropbox client
├── setup-oauth.js           # OAuth setup script
├── browse.js                # Browse folders
├── search-files.js          # Search files
├── download.js              # Download files
├── test-connection.js       # Test authentication
├── credentials.json.example # Template for credentials
├── .gitignore               # Excludes credentials.json and token.json
└── references/
    └── setup-guide.md       # Detailed setup instructions
```

## Troubleshooting

### "credentials.json not found"
Create `credentials.json` with your Dropbox app key and secret (see Quick Start step 3).

### "Token refresh failed"
Your refresh token may have been revoked. Re-run `node setup-oauth.js` to re-authenticate.

### "Permission denied" errors
Check that you enabled the required permissions in your Dropbox App settings under the Permissions tab.

### "redirect_uri_mismatch"
Make sure you added `http://localhost:3000/callback` to your app's redirect URIs in Dropbox App Console.

### OAuth setup gets stuck
If the local server doesn't catch the redirect, manually copy the full URL from your browser after authorization and look for the `code=` parameter.

## Limitations

- **Read-only:** Cannot upload, modify, or delete files (by design)
- **File size:** Practical limit ~150MB per download (Dropbox API constraint)
- **Rate limits:** Dropbox API has rate limits (typically not an issue for personal use)
- **Shared folders:** Access depends on your Dropbox account permissions

## Security Best Practices

1. **Never commit credentials:** `credentials.json` and `token.json` are gitignored
2. **File permissions:** Tokens are saved with mode 0600 (user read/write only)
3. **App-specific tokens:** Each app has its own tokens (easily revokable)
4. **Scope limitation:** Only request permissions you actually need
5. **Token rotation:** Refresh tokens are rotated automatically

## Resources

### References

- [Setup Guide](references/setup-guide.md) - Detailed step-by-step instructions with screenshots
- [Dropbox API Documentation](https://www.dropbox.com/developers/documentation)
- [OAuth 2.0 Guide](https://www.dropbox.com/developers/reference/oauth-guide)

### Dropbox Developer Resources

- [App Console](https://www.dropbox.com/developers/apps) - Manage your apps
- [API Explorer](https://dropbox.github.io/dropbox-api-v2-explorer/) - Test API calls
- [SDK Documentation](https://dropbox.github.io/dropbox-sdk-js/) - JavaScript SDK reference

## Advanced Usage

### Using the Helper Module

For custom integrations, import the helper directly:

```javascript
const { getDropboxClient } = require('./dropbox-helper');

async function myCustomFunction() {
  const dbx = await getDropboxClient(); // Auto-refreshing client
  
  // Use any Dropbox SDK method
  const response = await dbx.filesListFolder({ path: '/Photos' });
  console.log(response.result.entries);
}
```

The helper automatically handles token refresh, so you never need to worry about expiration.

### Batch Operations

Download multiple files in sequence:

```javascript
const { getDropboxClient } = require('./dropbox-helper');
const fs = require('fs').promises;

async function downloadMultiple(files) {
  const dbx = await getDropboxClient();
  
  for (const file of files) {
    const response = await dbx.filesDownload({ path: file.dropboxPath });
    await fs.writeFile(file.localPath, response.result.fileBinary);
    console.log(`Downloaded: ${file.dropboxPath}`);
  }
}
```

## Dependencies

This skill requires the `dropbox` npm package:

```bash
npm install dropbox
```

The package is automatically installed when you install this skill via ClawHub.

## License

MIT - Free to use, modify, and distribute.

## Support

For issues or questions:
- Check the [Setup Guide](references/setup-guide.md) for detailed instructions
- Review Dropbox API errors in the [API documentation](https://www.dropbox.com/developers/documentation)
- Open an issue on the skill repository

---

**Note:** This skill is designed for personal use. For production applications with multiple users, consider implementing proper OAuth flow with state management and error handling for concurrent users.

## [Additional Markdown]

### references/setup-guide.md

# Dropbox Integration Setup Guide

Complete step-by-step instructions for setting up read-only Dropbox access in OpenClaw.

## Overview

This guide will walk you through:
1. Creating a Dropbox App
2. Configuring OAuth settings and permissions
3. Getting your credentials
4. Running the OAuth flow
5. Testing your connection

**Estimated time:** 10 minutes

## Prerequisites

- A Dropbox account (free or paid)
- Node.js installed
- Terminal/command line access

## Step 1: Create a Dropbox App

### 1.1 Visit Dropbox App Console

Go to: https://www.dropbox.com/developers/apps/create

If you're not logged in, log in with your Dropbox account.

### 1.2 Choose API

Select **"Scoped access"** (the modern, recommended API)

❌ Don't choose "App folder access" or "Full Dropbox" here yet

### 1.3 Choose Access Type

Select **"Full Dropbox"** to access all your files

- **Full Dropbox:** Access all files and folders in your account
- **App folder:** Only access a dedicated folder (more restrictive)

For most use cases, choose **Full Dropbox**.

### 1.4 Name Your App

Enter a unique app name. Examples:
- `OpenClaw-JohnDoe`
- `MyDropboxIntegration`
- `PersonalFileAccess`

The name must be unique across all Dropbox apps.

### 1.5 Create App

Click **"Create app"** button.

You'll be taken to your app's settings page.

## Step 2: Configure OAuth Settings

### 2.1 Add Redirect URI

On the app settings page, scroll to the **"OAuth 2"** section.

In the **"Redirect URIs"** field, add:

```
http://localhost:3000/callback
```

Click **"Add"** button.

**Why this matters:** This tells Dropbox where to send users after they authorize your app. The OAuth setup script runs a local server on port 3000 to catch this redirect.

### 2.2 Copy App Credentials

Still in the **"OAuth 2"** section, you'll see:

- **App key:** A string like `abc123xyz456`
- **App secret:** Click **"Show"** to reveal, looks like `xyz789abc123`

**Important:** Keep these secret! Don't share them or commit them to git.

Copy both values - you'll need them in Step 3.

## Step 3: Configure Permissions

### 3.1 Navigate to Permissions Tab

Click the **"Permissions"** tab at the top of your app settings page.

### 3.2 Enable Read-Only Scopes

Find and **enable** these permissions:

**Files and folders:**
- ✅ `files.metadata.read` - View files and folders in your Dropbox
- ✅ `files.content.read` - Download files

**Account:**
- ✅ `account_info.read` - View your account information

### 3.3 Verify Write Permissions Are Disabled

Make sure these are **NOT enabled** (for safety):

- ❌ `files.metadata.write` - Create, edit, and delete files
- ❌ `files.content.write` - Upload files
- ❌ `files.permanent_delete` - Permanently delete files

### 3.4 Save Changes

Click **"Submit"** button at the bottom of the permissions page.

**Important:** If you add or remove permissions later, users will need to re-authorize the app.

## Step 4: Install Dependencies

### 4.1 Navigate to Skill Directory

```bash
cd /path/to/skills/dropbox-integration
```

### 4.2 Install Dropbox SDK

```bash
npm install dropbox
```

This installs the official Dropbox JavaScript SDK.

## Step 5: Save Your Credentials

### 5.1 Create credentials.json

In the skill directory, create a file named `credentials.json`:

```json
{
  "app_key": "YOUR_APP_KEY_HERE",
  "app_secret": "YOUR_APP_SECRET_HERE"
}
```

Replace `YOUR_APP_KEY_HERE` and `YOUR_APP_SECRET_HERE` with the values from Step 2.2.

**Example:**

```json
{
  "app_key": "abc123xyz456",
  "app_secret": "xyz789abc123def456"
}
```

### 5.2 Verify .gitignore

Make sure `credentials.json` and `token.json` are in your `.gitignore`:

```
credentials.json
token.json
node_modules/
```

This prevents accidental commits of sensitive data.

## Step 6: Run OAuth Setup

### 6.1 Start Setup Script

```bash
node setup-oauth.js
```

You'll see output like:

```
📦 Dropbox OAuth Setup

1. Open this URL in your browser:

   https://www.dropbox.com/oauth2/authorize?client_id=...

2. Authorize the app
3. You'll be redirected to localhost (may show an error - that's OK)
4. Copy the full URL from your browser and paste it here

🌐 Local server started on http://localhost:3000
   Waiting for authorization...
```

### 6.2 Open Authorization URL

Copy the URL from step 1 and open it in your browser.

### 6.3 Review Permissions

Dropbox will show you what the app can access:

- View files in your Dropbox
- View information about your Dropbox account

These match the permissions you configured in Step 3.

### 6.4 Authorize the App

Click **"Allow"** or **"Continue"** button.

### 6.5 Complete Redirect

Your browser will be redirected to `http://localhost:3000/callback?code=...`

The local server will automatically catch this and exchange the code for tokens.

You should see:

```
✅ Authorization successful!
Your access token has been saved to token.json
You can close this window and return to your terminal.
```

### 6.6 Verify Token Storage

Back in your terminal, you should see:

```
✅ Success! Token saved to token.json

Token details:
  - Access token: sl.B3g5xyz...
  - Refresh token: abc123xyz...
  - This token will not expire (use refresh token to get new access tokens)
```

Your `token.json` file now contains:

```json
{
  "access_token": "sl.B3g5xyz...",
  "token_type": "bearer",
  "expires_in": 14400,
  "refresh_token": "abc123xyz...",
  "uid": "123456789",
  "account_id": "dbid:..."
}
```

**Important:** This file is gitignored and should never be committed.

## Step 7: Test Your Connection

### 7.1 Run Test Script

```bash
node test-connection.js
```

### 7.2 Verify Success

You should see your Dropbox account information:

```
🔐 Testing Dropbox connection...

✅ Connected successfully!

Account: John Doe (john@example.com)
Account ID: dbid:AAH4f99T0taONIb-OurWxbNQ6ywGRopQngc
Locale: en
Team: (none)
```

If you see errors, check the Troubleshooting section below.

## Step 8: Try Basic Operations

### 8.1 Browse Root Folder

```bash
node browse.js
```

### 8.2 Browse Specific Folder

```bash
node browse.js "/Documents"
```

### 8.3 Search for Files

```bash
node search-files.js "report"
```

### 8.4 Download a File

```bash
node download.js "/path/to/file.pdf" "./local-file.pdf"
```

## Troubleshooting

### Problem: "credentials.json not found"

**Solution:** Create `credentials.json` in the skill directory with your app key and secret (see Step 5).

### Problem: "redirect_uri_mismatch" error

**Solution:** Make sure you added `http://localhost:3000/callback` to your app's redirect URIs (see Step 2.1).

### Problem: "invalid_scope" error

**Solution:** You may have requested permissions that weren't enabled in your app. Go back to Step 3 and verify permissions are submitted.

### Problem: Browser shows "This site can't be reached"

**Solution:** This is normal! The local server is running on port 3000. Make sure the setup script is still running, and check that the URL contains a `code=` parameter. Copy the full URL if needed.

### Problem: "Token refresh failed"

**Solution:** Your refresh token may have been revoked. Re-run `node setup-oauth.js` to re-authenticate.

### Problem: "Permission denied" when accessing files

**Solution:** 
1. Verify permissions are enabled in your Dropbox App settings
2. Make sure you clicked "Submit" after changing permissions
3. Re-run OAuth setup to get tokens with the updated permissions

### Problem: Port 3000 already in use

**Solution:** Another process is using port 3000. Either stop that process or edit `setup-oauth.js` to use a different port (make sure to update the redirect URI in your Dropbox App settings too).

## Advanced Configuration

### Using App Folder Instead of Full Dropbox

If you only want to give the app access to a specific folder:

1. When creating the app (Step 1.3), choose **"App folder"**
2. The app will only see files in `/Apps/YourAppName/` folder
3. This is more restrictive but safer

### Custom Redirect URI

If you need to use a different port or domain:

1. Update the redirect URI in your Dropbox App settings
2. Edit `setup-oauth.js` and change the `REDIRECT_URI` constant
3. Update the server port if needed

### Revoking Access

To revoke the app's access to your Dropbox:

1. Go to https://www.dropbox.com/account/connected_apps
2. Find your app in the list
3. Click **"Revoke access"**

Your `token.json` will stop working, and you'll need to re-authenticate.

## Security Best Practices

1. **Never commit credentials:** Always keep `credentials.json` and `token.json` gitignored
2. **Use read-only permissions:** Only enable write permissions if absolutely necessary
3. **Rotate tokens regularly:** Consider re-authenticating periodically
4. **Monitor app usage:** Check the Dropbox App Console for usage stats
5. **Revoke unused apps:** Regularly audit connected apps in your Dropbox account

## Next Steps

Now that setup is complete:

1. ✅ Browse your files with `browse.js`
2. ✅ Search for specific files with `search-files.js`
3. ✅ Download files with `download.js`
4. ✅ Integrate with OpenClaw using the `exec` tool
5. ✅ Build custom automation using `dropbox-helper.js`

## Additional Resources

- [Dropbox API Documentation](https://www.dropbox.com/developers/documentation)
- [OAuth 2.0 Guide](https://www.dropbox.com/developers/reference/oauth-guide)
- [JavaScript SDK Reference](https://dropbox.github.io/dropbox-sdk-js/)
- [App Console](https://www.dropbox.com/developers/apps) - Manage your apps

---

**Having issues?** Check the troubleshooting section above or review the Dropbox API documentation for error codes.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tirandagan",
  "slug": "dropbox-integration",
  "displayName": "Dropbox Integration",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770547240304,
    "commit": "https://github.com/openclaw/skills/commit/6189d880902fe34b8b503473ce3bfbe138e4d722"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770513665885,
      "commit": "https://github.com/openclaw/skills/commit/a836b6cb62174cf67e32f8317c85187ccafceab0"
    }
  ]
}
```

### browse.js

```javascript
#!/usr/bin/env node

/**
 * Browse Dropbox folders with auto-refresh
 */

const { getDropboxClient } = require('./dropbox-helper');

async function main() {
  const folderPath = process.argv[2] || '';
  console.log(`\n📁 Listing: ${folderPath || '(root)'}\n`);
  
  try {
    // Get auto-refreshing client
    const dbx = await getDropboxClient();
    
    const response = await dbx.filesListFolder({
      path: folderPath,
      recursive: false,
      include_deleted: false,
      limit: 2000,
    });
    
    const entries = response.result.entries;
    
    entries.forEach(entry => {
      const icon = entry['.tag'] === 'folder' ? '📁' : '📄';
      const size = entry.size ? ` (${formatBytes(entry.size)})` : '';
      const modified = entry.server_modified ? ` - ${entry.server_modified.split('T')[0]}` : '';
      console.log(`${icon} ${entry.name}${size}${modified}`);
    });
    
    console.log(`\nTotal: ${entries.length} items\n`);
    
  } catch (error) {
    console.error('Error:', error.message);
    if (error.error) {
      console.error(JSON.stringify(error.error, null, 2));
    }
    process.exit(1);
  }
}

function formatBytes(bytes) {
  if (bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return `${(bytes / Math.pow(k, i)).toFixed(1)} ${sizes[i]}`;
}

main();
```

### download.js

```javascript
#!/usr/bin/env node

/**
 * Download a file from Dropbox with auto-refresh
 */

const { getDropboxClient } = require('./dropbox-helper');
const fs = require('fs').promises;
const path = require('path');

async function downloadFile(dropboxPath, localPath) {
  try {
    console.log(`📥 Downloading: ${dropboxPath}`);
    
    // Get auto-refreshing client
    const dbx = await getDropboxClient();
    
    const response = await dbx.filesDownload({ path: dropboxPath });
    const buffer = response.result.fileBinary;
    
    // Create directory if needed
    const dir = path.dirname(localPath);
    await fs.mkdir(dir, { recursive: true });
    
    await fs.writeFile(localPath, buffer);
    console.log(`✅ Saved to: ${localPath} (${formatBytes(buffer.length)})\n`);
    
  } catch (error) {
    console.error(`❌ Error downloading ${dropboxPath}:`, error.message);
    if (error.error) {
      console.error(JSON.stringify(error.error, null, 2));
    }
    process.exit(1);
  }
}

function formatBytes(bytes) {
  if (bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return `${(bytes / Math.pow(k, i)).toFixed(1)} ${sizes[i]}`;
}

// Usage: node download.js "/path/in/dropbox" "./local/path"
const dropboxPath = process.argv[2];
const localPath = process.argv[3];

if (!dropboxPath || !localPath) {
  console.error('Usage: node download.js "/path/in/dropbox" "./local/path"');
  process.exit(1);
}

downloadFile(dropboxPath, localPath);
```

### dropbox-helper.js

```javascript
/**
 * Dropbox Helper with Auto-Refresh
 * Automatically refreshes access tokens when they expire
 */

const { Dropbox } = require('dropbox');
const fs = require('fs').promises;
const path = require('path');

const CREDENTIALS_PATH = path.join(__dirname, 'credentials.json');
const TOKEN_PATH = path.join(__dirname, 'token.json');

// Buffer time: refresh 5 minutes before actual expiration
const REFRESH_BUFFER_MS = 5 * 60 * 1000;

class DropboxHelper {
  constructor() {
    this.dbx = null;
    this.tokenData = null;
    this.credentials = null;
    this.tokenExpiresAt = null;
  }

  /**
   * Initialize and return a valid Dropbox instance
   * Automatically refreshes token if needed
   */
  async getClient() {
    // Load credentials and tokens on first use
    if (!this.credentials) {
      this.credentials = JSON.parse(await fs.readFile(CREDENTIALS_PATH, 'utf8'));
    }
    
    if (!this.tokenData) {
      this.tokenData = JSON.parse(await fs.readFile(TOKEN_PATH, 'utf8'));
      // Calculate when token expires (current time would be when token.json was last written)
      // Since we don't have that, we'll check on first API call and refresh if needed
      this.tokenExpiresAt = Date.now(); // Will trigger immediate check
    }

    // Check if token needs refresh
    if (this.needsRefresh()) {
      await this.refreshAccessToken();
    }

    // Create or update Dropbox client
    if (!this.dbx || this.dbx.auth.getAccessToken() !== this.tokenData.access_token) {
      this.dbx = new Dropbox({
        accessToken: this.tokenData.access_token,
        clientId: this.credentials.app_key,
        clientSecret: this.credentials.app_secret,
        refreshToken: this.tokenData.refresh_token
      });
    }

    return this.dbx;
  }

  /**
   * Check if token needs refresh
   */
  needsRefresh() {
    if (!this.tokenExpiresAt) return true;
    return Date.now() >= (this.tokenExpiresAt - REFRESH_BUFFER_MS);
  }

  /**
   * Refresh the access token using the refresh token
   */
  async refreshAccessToken() {
    console.error('Refreshing Dropbox access token...');
    
    const response = await fetch('https://api.dropboxapi.com/oauth2/token', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: new URLSearchParams({
        grant_type: 'refresh_token',
        refresh_token: this.tokenData.refresh_token,
        client_id: this.credentials.app_key,
        client_secret: this.credentials.app_secret
      })
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`Token refresh failed: ${response.status} ${errorText}`);
    }

    const data = await response.json();
    
    // Update token data
    this.tokenData.access_token = data.access_token;
    this.tokenData.expires_in = data.expires_in;
    
    // Note: refresh_token is NOT returned in refresh response - it stays the same
    // Calculate expiration time
    this.tokenExpiresAt = Date.now() + (data.expires_in * 1000);

    // Save updated token
    await fs.writeFile(TOKEN_PATH, JSON.stringify(this.tokenData, null, 2));
    
    console.error(`Token refreshed! Valid for ${data.expires_in} seconds`);
  }

  /**
   * Force a token refresh (useful for testing)
   */
  async forceRefresh() {
    this.tokenExpiresAt = 0; // Force immediate refresh
    await this.getClient();
  }
}

// Singleton instance
let helperInstance = null;

/**
 * Get the Dropbox helper singleton
 */
function getDropboxHelper() {
  if (!helperInstance) {
    helperInstance = new DropboxHelper();
  }
  return helperInstance;
}

/**
 * Quick function to get a ready-to-use Dropbox client
 */
async function getDropboxClient() {
  const helper = getDropboxHelper();
  return await helper.getClient();
}

module.exports = {
  getDropboxHelper,
  getDropboxClient
};
```

### package.json

```json
{
  "name": "dropbox-integration",
  "version": "1.0.1",
  "description": "Read-only Dropbox integration with OAuth authentication and automatic token refresh",
  "main": "dropbox-helper.js",
  "scripts": {
    "setup": "node setup-oauth.js",
    "test": "node test-connection.js",
    "browse": "node browse.js",
    "search": "node search-files.js"
  },
  "keywords": [
    "dropbox",
    "oauth",
    "file-storage",
    "cloud-storage",
    "read-only",
    "openclaw",
    "automation"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "dropbox": "^10.34.0"
  }
}
```

### search-files.js

```javascript
#!/usr/bin/env node

const { getDropboxClient } = require('./dropbox-helper');

const searchTerm = process.argv[2];

if (!searchTerm) {
  console.error('Usage: node search-files.js <search-term>');
  console.error('Example: node search-files.js "Emma Butin"');
  process.exit(1);
}

(async () => {
  try {
    console.log(`🔍 Searching for: "${searchTerm}"\n`);
    
    // Get auto-refreshing Dropbox client
    const dbx = await getDropboxClient();
    
    const response = await dbx.filesSearchV2({
      query: searchTerm,
      options: {
        max_results: 100,
      }
    });
    
    if (response.result.matches.length === 0) {
      console.log('❌ No matches found');
      return;
    }
    
    console.log(`✅ Found ${response.result.matches.length} matches:\n`);
    
    for (const match of response.result.matches) {
      const metadata = match.metadata.metadata;
      const icon = metadata['.tag'] === 'folder' ? '📁' : '📄';
      console.log(`${icon} ${metadata.path_display}`);
      if (metadata['.tag'] === 'file') {
        const sizeKB = (metadata.size / 1024).toFixed(1);
        console.log(`   Size: ${sizeKB} KB`);
        console.log(`   Modified: ${metadata.client_modified}`);
      }
      console.log('');
    }
    
  } catch (error) {
    console.error('❌ Search failed:', error.message);
    if (error.error) {
      console.error(JSON.stringify(error.error, null, 2));
    }
    process.exit(1);
  }
})();
```

### setup-oauth.js

```javascript
#!/usr/bin/env node

/**
 * Dropbox OAuth 2.0 Setup Script
 * 
 * This script helps you get an access token for your Dropbox account.
 * 
 * Usage:
 *   1. Create credentials.json with your app key and secret
 *   2. Run: node setup-oauth.js
 *   3. Follow the authorization URL in your browser
 *   4. Paste the authorization code when prompted
 */

const http = require('http');
const { URL } = require('url');
const fs = require('fs');
const path = require('path');
const readline = require('readline');

// Load credentials
const credsPath = path.join(__dirname, 'credentials.json');
if (!fs.existsSync(credsPath)) {
  console.error('❌ credentials.json not found!');
  console.error('\nCreate credentials.json with:');
  console.error(JSON.stringify({
    app_key: 'your_app_key_here',
    app_secret: 'your_app_secret_here'
  }, null, 2));
  process.exit(1);
}

const credentials = JSON.parse(fs.readFileSync(credsPath, 'utf8'));
const { app_key, app_secret } = credentials;

if (!app_key || !app_secret) {
  console.error('❌ Invalid credentials.json - missing app_key or app_secret');
  process.exit(1);
}

const REDIRECT_URI = 'http://localhost:3000/callback';
const TOKEN_PATH = path.join(__dirname, 'token.json');

// Step 1: Generate authorization URL
const authUrl = new URL('https://www.dropbox.com/oauth2/authorize');
authUrl.searchParams.append('client_id', app_key);
authUrl.searchParams.append('response_type', 'code');
authUrl.searchParams.append('redirect_uri', REDIRECT_URI);
authUrl.searchParams.append('token_access_type', 'offline'); // Get refresh token

console.log('\n📦 Dropbox OAuth Setup\n');
console.log('1. Open this URL in your browser:\n');
console.log(`   ${authUrl.toString()}\n`);
console.log('2. Authorize the app');
console.log('3. You\'ll be redirected to localhost (may show an error - that\'s OK)');
console.log('4. Copy the full URL from your browser and paste it here\n');

// Step 2: Start local server to capture redirect
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  
  if (url.pathname === '/callback') {
    const code = url.searchParams.get('code');
    const error = url.searchParams.get('error');
    
    if (error) {
      res.writeHead(400, { 'Content-Type': 'text/html' });
      res.end(`<h1>❌ Authorization failed</h1><p>Error: ${error}</p>`);
      console.error(`\n❌ Authorization failed: ${error}`);
      server.close();
      process.exit(1);
    }
    
    if (!code) {
      res.writeHead(400, { 'Content-Type': 'text/html' });
      res.end('<h1>❌ No authorization code received</h1>');
      console.error('\n❌ No authorization code received');
      server.close();
      process.exit(1);
    }
    
    // Exchange code for token
    try {
      const tokenResponse = await fetch('https://api.dropboxapi.com/oauth2/token', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: new URLSearchParams({
          code,
          grant_type: 'authorization_code',
          client_id: app_key,
          client_secret: app_secret,
          redirect_uri: REDIRECT_URI,
        }),
      });
      
      if (!tokenResponse.ok) {
        const errorText = await tokenResponse.text();
        throw new Error(`Token exchange failed: ${errorText}`);
      }
      
      const tokenData = await tokenResponse.json();
      
      // Save token
      fs.writeFileSync(TOKEN_PATH, JSON.stringify(tokenData, null, 2), { mode: 0o600 });
      
      res.writeHead(200, { 'Content-Type': 'text/html' });
      res.end(`
        <h1>✅ Authorization successful!</h1>
        <p>Your access token has been saved to token.json</p>
        <p>You can close this window and return to your terminal.</p>
      `);
      
      console.log('\n✅ Success! Token saved to token.json');
      console.log('\nToken details:');
      console.log(`  - Access token: ${tokenData.access_token.substring(0, 20)}...`);
      if (tokenData.refresh_token) {
        console.log(`  - Refresh token: ${tokenData.refresh_token.substring(0, 20)}...`);
        console.log('  - This token will not expire (use refresh token to get new access tokens)');
      } else {
        console.log(`  - Expires in: ${tokenData.expires_in} seconds`);
      }
      
      server.close();
    } catch (error) {
      console.error('\n❌ Error exchanging code for token:', error.message);
      res.writeHead(500, { 'Content-Type': 'text/html' });
      res.end(`<h1>❌ Error</h1><p>${error.message}</p>`);
      server.close();
      process.exit(1);
    }
  } else {
    res.writeHead(404);
    res.end('Not found');
  }
});

server.listen(3000, () => {
  console.log('🌐 Local server started on http://localhost:3000');
  console.log('   Waiting for authorization...\n');
});

// Handle Ctrl+C
process.on('SIGINT', () => {
  console.log('\n\n⚠️  Setup cancelled');
  server.close();
  process.exit(0);
});
```

### test-connection.js

```javascript
#!/usr/bin/env node

/**
 * Test Dropbox Connection
 * 
 * Verifies that the OAuth token works by fetching account info and listing root folder.
 */

const fs = require('fs');
const path = require('path');

const TOKEN_PATH = path.join(__dirname, 'token.json');

if (!fs.existsSync(TOKEN_PATH)) {
  console.error('❌ token.json not found! Run setup-oauth.js first.');
  process.exit(1);
}

const tokenData = JSON.parse(fs.readFileSync(TOKEN_PATH, 'utf8'));
const accessToken = tokenData.access_token;

async function testConnection() {
  console.log('🧪 Testing Dropbox connection...\n');
  
  try {
    // Get account info
    console.log('1️⃣ Fetching account info...');
    const accountResponse = await fetch('https://api.dropboxapi.com/2/users/get_current_account', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(null),
    });
    
    if (!accountResponse.ok) {
      const error = await accountResponse.text();
      throw new Error(`Failed to get account info: ${error}`);
    }
    
    const accountInfo = await accountResponse.json();
    console.log(`   ✅ Connected as: ${accountInfo.name.display_name}`);
    console.log(`   📧 Email: ${accountInfo.email}`);
    console.log(`   🆔 Account ID: ${accountInfo.account_id}\n`);
    
    // List root folder
    console.log('2️⃣ Listing root folder...');
    const listResponse = await fetch('https://api.dropboxapi.com/2/files/list_folder', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        path: '',
        limit: 10,
      }),
    });
    
    if (!listResponse.ok) {
      const error = await listResponse.text();
      throw new Error(`Failed to list folder: ${error}`);
    }
    
    const listData = await listResponse.json();
    console.log(`   ✅ Found ${listData.entries.length} items (showing first 10):\n`);
    
    listData.entries.forEach(entry => {
      const icon = entry['.tag'] === 'folder' ? '📁' : '📄';
      const size = entry.size ? ` (${formatBytes(entry.size)})` : '';
      console.log(`   ${icon} ${entry.name}${size}`);
    });
    
    if (listData.has_more) {
      console.log(`   ... and ${listData.entries.length} more items`);
    }
    
    console.log('\n✅ Connection test successful!');
    
  } catch (error) {
    console.error('\n❌ Connection test failed:', error.message);
    process.exit(1);
  }
}

function formatBytes(bytes) {
  if (bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return `${(bytes / Math.pow(k, i)).toFixed(1)} ${sizes[i]}`;
}

testConnection();
```

