---
name: microsoft365
description: Microsoft 365 integration for Outlook, Calendar, Contacts, and OneDrive via Microsoft Graph API. Supports reading/sending emails, managing calendar events, and accessing files.
metadata:
  {
    "openclaw": {
      "emoji": "🟦",
      "requires": { 
        "bins": ["node"],
        "env": ["MICROSOFT_CLIENT_ID", "MICROSOFT_TENANT_ID"]
      }
    }
  }
---

# Microsoft 365 (Custom)

This skill provides a direct integration with Microsoft 365 services using the Device Code Flow.

## Usage

The skill is executed via `node index.js`. Use the `--account <name>` flag to specify which account to use (e.g., `--account personal`).

### Calendar
- **Fetch events**: `node index.js --account personal --calendar`
- **Create event**: Use interactive mode or automated scripts.

### Email
- **Read emails**: Interactive mode (option 1).
- **Send email**: Interactive mode (option 5).

### Contacts & OneDrive
- **Contacts**: Interactive mode (option 3).
- **OneDrive files**: Interactive mode (option 4).

## Configuration & Security

This skill uses centralized credential management to keep the skill directory clean and safe for sharing.

### File Locations
- **Tokens**: Saved in `~/.openclaw/credentials/ms365.tokens.<account>.json`.
- **Environment**: Automatically loads secrets from `~/.openclaw/credentials/ms365.env` if present.
- **Config**: Expects `config.<account>.json` in the skill directory (or environment variables).

### Setup
1. Register an application in Azure (Public Client Flow, Device Code enabled).
2. Set `MICROSOFT_CLIENT_ID` and `MICROSOFT_TENANT_ID` in your environment or `~/.openclaw/credentials/ms365.env`.
3. Run `node index.js --account <name>` and follow the device login instructions.

## [Additional Markdown]

### README.md

# Custom Microsoft Integration (Device Code Flow)

Dit script biedt een veilige, lokale integratie met Microsoft Graph (Outlook, Agenda, Contacten, OneDrive) zonder externe servers of complexe redirects.

## Veiligheid

- **Lokaal**: Alle tokens worden lokaal opgeslagen in `tokens.json`.
- **Transparant**: De code is open source en maakt directe calls naar Microsoft Graph.
- **Geen externe proxy**: Gebruikt de Device Code Flow, direct tussen uw machine en Microsoft.

## Installatie

1. Zorg dat Node.js geïnstalleerd is.
2. Ga naar deze map:
   ```bash
   cd custom-ms
   npm install  # (optioneel, voor eventuele dependencies, maar script is self-contained)
   ```

## Configuratie (Eenmalig)

Om dit script te gebruiken, moet u een eigen applicatie registreren in Azure (gratis). Dit zorgt dat u de volledige controle heeft over de toegang.

1. Ga naar [Azure Portal > App registrations](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/RegisteredApps).
2. Klik op **New registration**.
   - Name: `MyOpenClawIntegratie` (of iets anders)
   - Supported account types: **Accounts in any organizational directory (Any Azure AD directory - Multitenant) and personal Microsoft accounts (e.g. Skype, Xbox)**.
   - Redirect URI: Laat leeg (niet nodig voor Device Code Flow).
   - Klik **Register**.
3. In het overzicht, kopieer de **Application (client) ID**.
4. Ga in het linkermenu naar **Authentication**.
   - Onder "Advanced settings" > "Allow public client flows", zet "Enable the following mobile and desktop flows" op **Yes**.
   - Klik **Save**.
5. Maak een bestand `config.json` in de `custom-ms` map met de volgende inhoud (vervang `YOUR_CLIENT_ID`):

   ```json
   {
     "clientId": "YOUR_CLIENT_ID_HERE",
     "tenantId": "common"
   }
   ```

## Gebruik

Start het script:

```bash
node index.js
```

1. De eerste keer zal het script een code tonen (bijv. `ABC1234`).
2. Ga naar [https://microsoft.com/devicelogin](https://microsoft.com/devicelogin).
3. Voer de code in.
4. Log in met uw Microsoft account en geef toestemming.
5. Het script pikt automatisch de login op en slaat de tokens veilig op in `tokens.json`.

## Functies

Het script ondersteunt momenteel:
- Recente e-mails lezen
- Agenda-items ophalen
- Contacten inzien
- Bestanden in de root van OneDrive bekijken

## Troubleshooting

- **Token expired**: Verwijder `tokens.json` en log opnieuw in.
- **Geen toegang**: Controleer of de App Registration in Azure de juiste rechten heeft (hoewel `User.Read` etc. standaard dynamisch worden aangevraagd).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robert-janssen",
  "slug": "microsoft365",
  "displayName": "Microsoft 365",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771541867187,
    "commit": "https://github.com/openclaw/skills/commit/0bafa6b9bd90fe752e051030d97450629e26edf6"
  },
  "history": []
}
```

### index.js

```javascript
// custom-ms/index.js
const { getAccessToken } = require('./src/auth');
const { normalizeAccount } = require('./src/config');
const {
  setAccount,
  getEmails,
  getCalendarEvents,
  getContacts,
  listDriveRoot,
  sendEmail,
  createEvent,
  createContact,
  uploadFile
} = require('./src/api');
const readline = require('readline');

async function main() {
  // Parse --account flag
  let account = 'default';
  const args = process.argv.slice(2);
  const accountIdx = args.indexOf('--account');
  if (accountIdx !== -1 && args[accountIdx + 1]) {
    account = normalizeAccount(args[accountIdx + 1]);
  }

  setAccount(account);
  console.log(`Using account: ${account}`);

  try {
    const token = await getAccessToken(account); // triggert auth flow indien nodig
    if (!token) {
      console.error('Geen toegangstoken ontvangen. Stoppen.');
      process.exit(1);
    }
  } catch (err) {
    console.error('Authenticatie mislukt:', err.message);
    process.exit(1);
  }

  console.log('✅ Authenticated successfully!');

  if (args.includes('--calendar')) {
    console.log('Fetching calendar...');
    try {
      const events = await getCalendarEvents();
      console.log('\n--- Calendar Events ---');
      if (events && events.length > 0) {
        events.forEach(e => console.log(`- ${e.subject} (${e.start.dateTime} - ${e.end.dateTime})`));
      } else {
        console.log('No upcoming events found.');
      }
      process.exit(0);
    } catch (err) {
      console.error('Kon kalender niet ophalen:', err.message);
      process.exit(1);
    }
  }

  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });

  function menu() {
    console.log(`\n--- Custom Microsoft Integration [${account}] ---`);
    console.log('1. List recent emails');
    console.log('2. List upcoming calendar events');
    console.log('3. List contacts');
    console.log('4. List OneDrive root files');
    console.log('5. Send Email');
    console.log('6. Create Calendar Event');
    console.log('7. Create Contact');
    console.log('8. Upload File (Sample)');
    console.log('9. Exit');

    rl.question('Select an option: ', async (answer) => {
      try {
        switch (answer.trim()) {
          case '1': {
            const emails = await getEmails();
            console.log('\n--- Recent Emails ---');
            emails.forEach(e => console.log(`- [${e.from?.emailAddress?.name || 'Unknown'}] ${e.subject}`));
            break;
          }
          case '2': {
            const events = await getCalendarEvents();
            console.log('\n--- Calendar Events ---');
            events.forEach(e => console.log(`- ${e.subject} (${e.start.dateTime} - ${e.end.dateTime})`));
            break;
          }
          case '3': {
            const contacts = await getContacts();
            console.log('\n--- Contacts ---');
            contacts.forEach(c => console.log(`- ${c.displayName} (${c.emailAddresses?.[0]?.address || 'No email'})`));
            break;
          }
          case '4': {
            const files = await listDriveRoot();
            console.log('\n--- OneDrive Root ---');
            files.forEach(f => console.log(`- ${f.name} (${f.folder ? 'Folder' : 'File'})`));
            break;
          }
          case '5':
            rl.question('To: ', (to) => {
              rl.question('Subject: ', (sub) => {
                rl.question('Body: ', async (body) => {
                  try {
                    await sendEmail(to, sub, body);
                    console.log('Email sent!');
                  } catch (err) {
                    console.error('Versturen mislukt:', err.message);
                  }
                  menu();
                });
              });
            });
            return;
          case '6':
            rl.question('Subject: ', (sub) => {
              rl.question('Start (YYYY-MM-DDTHH:MM): ', (start) => {
                rl.question('End (YYYY-MM-DDTHH:MM): ', async (end) => {
                  try {
                    await createEvent(sub, `${start}:00Z`, `${end}:00Z`, 'Meeting Room');
                    console.log('Event created!');
                  } catch (err) {
                    console.error('Event maken mislukt:', err.message);
                  }
                  menu();
                });
              });
            });
            return;
          case '7':
            rl.question('Name: ', (name) => {
              rl.question('Email: ', async (email) => {
                try {
                  await createContact(name, email, '555-0100');
                  console.log('Contact created!');
                } catch (err) {
                  console.error('Contact maken mislukt:', err.message);
                }
                menu();
              });
            });
            return;
          case '8':
            rl.question('Filename: ', async (name) => {
              try {
                await uploadFile(name, 'This is a test file content uploaded from CLI.');
                console.log('File uploaded!');
              } catch (err) {
                console.error('Upload mislukt:', err.message);
              }
              menu();
            });
            return;
          case '9':
            rl.close();
            return;
          default:
            console.log('Invalid option');
        }
      } catch (err) {
        console.error('Error:', err.message);
      }

      menu();
    });
  }

  menu();
}

main();
```

### package.json

```json
{
  "name": "custom-ms",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs"
}
```

### setup.js

```javascript
const fs = require('fs');
const path = require('path');
const readline = require('readline');

const CONFIG_PATH = path.join(__dirname, 'config.json');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

console.log('--- Custom Microsoft Integration Setup ---');
console.log('Dit script helpt u bij het configureren van uw Entra ID (Azure AD) App.');
console.log('\nZorg ervoor dat in uw App Registratie onder "Authentication" > "Advanced settings"');
console.log('de optie "Allow public client flows" op "Yes" staat.\n');

rl.question('Voer uw Application (client) ID in: ', (clientId) => {
  rl.question('Voer uw Directory (tenant) ID in (of druk op Enter voor "common"): ', (tenantId) => {
    
    const config = {
      clientId: clientId.trim(),
      tenantId: tenantId.trim() || 'common',
      scopes: 'User.Read Mail.Read Calendars.Read Contacts.Read Files.Read.All offline_access'
    };

    fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2));
    console.log(`\n✅ Configuratie opgeslagen in ${CONFIG_PATH}`);
    console.log('U kunt nu de integratie starten met: node index.js');
    rl.close();
  });
});
```

### src/api.js

```javascript
// custom-ms/src/api.js
const { getAccessToken } = require('./auth');
const { normalizeAccount } = require('./config');

const GRAPH_BASE = 'https://graph.microsoft.com/v1.0';

// Default account for backward compatibility if not specified
let currentAccount = 'default';

function setAccount(account) {
  currentAccount = normalizeAccount(account);
}

async function callGraph(endpoint, method = 'GET', body = null) {
  const token = await getAccessToken(currentAccount);
  if (!token) throw new Error('No access token available. Login required.');

  const headers = {
    Authorization: `Bearer ${token}`,
    'Content-Type': 'application/json'
  };

  const options = { method, headers };
  if (body) options.body = JSON.stringify(body);

  const url = endpoint.startsWith('http') ? endpoint : `${GRAPH_BASE}${endpoint}`;
  const res = await fetch(url, options);

  if (!res.ok) {
    const errText = await res.text();
    throw new Error(`Graph API Error (${res.status}): ${errText}`);
  }

  // Some endpoints return 204 No Content or 202 Accepted
  if (res.status === 204 || res.status === 202) return null;

  try {
    return await res.json();
  } catch (e) {
    return null;
  }
}

async function callGraphAllPages(endpoint) {
  let next = endpoint;
  const all = [];

  while (next) {
    const data = await callGraph(next);
    if (Array.isArray(data?.value)) all.push(...data.value);
    next = data?.['@odata.nextLink'] || null;
  }

  return all;
}

// === Email ===
async function getEmails(top = 10, { includeAllFolders = true } = {}) {
  const select = '$select=id,subject,from,receivedDateTime,isRead,bodyPreview,parentFolderId';

  // /me/messages is mailbox-breed en ondersteunt server-side sortering/filtering.
  if (!includeAllFolders) {
    const query = `?$top=${top}&${select}&$orderby=receivedDateTime desc`;
    const res = await callGraph(`/me/messages${query}`);
    return res?.value || [];
  }

  // Haal meerdere pagina's op voor een betrouwbare set uit alle folders en beperk daarna lokaal.
  const pageSize = Math.max(top, 25);
  const endpoint = `/me/messages?$top=${pageSize}&${select}&$orderby=receivedDateTime desc`;
  const messages = await callGraphAllPages(endpoint);
  return messages
    .sort((a, b) => new Date(b.receivedDateTime) - new Date(a.receivedDateTime))
    .slice(0, top);
}

async function searchEmails(query, { top = 25, includeAllFolders = true } = {}) {
  const safeQuery = String(query || '').replace(/'/g, "''");
  const select = '$select=id,subject,from,receivedDateTime,isRead,bodyPreview,parentFolderId';
  const searchParam = `$search="${safeQuery}"`;

  const endpoint = `/me/messages?${searchParam}&$top=${Math.max(top, 25)}&${select}`;

  if (!includeAllFolders) {
    const res = await callGraph(endpoint);
    return (res?.value || []).slice(0, top);
  }

  const all = await callGraphAllPages(endpoint);
  return all.slice(0, top);
}

async function sendEmail(to, subject, content) {
  const message = {
    message: {
      subject,
      body: {
        contentType: 'Text',
        content
      },
      toRecipients: [{ emailAddress: { address: to } }]
    }
  };
  return await callGraph('/me/sendMail', 'POST', message);
}

// === Calendar ===
async function listCalendars() {
  const calendars = await callGraphAllPages('/me/calendars?$select=id,name,color,canEdit,isDefaultCalendar');
  return calendars;
}

async function getCalendarEvents(days = 7, { includeAllCalendars = true, topPerCalendar = 100 } = {}) {
  const start = new Date().toISOString();
  const end = new Date(Date.now() + days * 24 * 60 * 60 * 1000).toISOString();
  const filter = `$filter=start/dateTime ge '${start}' and end/dateTime le '${end}'`;
  const select = '$select=id,subject,start,end,location,calendar';

  if (!includeAllCalendars) {
    const query = `?${filter}&${select}&$top=${topPerCalendar}`;
    const res = await callGraph(`/me/calendar/events${query}`);
    return res?.value || [];
  }

  const calendars = await listCalendars();
  const events = [];

  for (const cal of calendars) {
    const endpoint = `/me/calendars/${cal.id}/events?${filter}&${select}&$top=${topPerCalendar}`;
    const calEvents = await callGraphAllPages(endpoint);

    for (const event of calEvents) {
      events.push({
        ...event,
        calendar: event.calendar || { id: cal.id, name: cal.name }
      });
    }
  }

  return events.sort((a, b) => new Date(a.start?.dateTime || 0) - new Date(b.start?.dateTime || 0));
}

async function createEvent(subject, startStr, endStr, location, { calendarId = null } = {}) {
  const event = {
    subject,
    body: {
      contentType: 'HTML',
      content: 'Created via Custom MS Agent'
    },
    start: {
      dateTime: startStr,
      timeZone: 'UTC'
    },
    end: {
      dateTime: endStr,
      timeZone: 'UTC'
    },
    location: {
      displayName: location
    }
  };

  const endpoint = calendarId ? `/me/calendars/${calendarId}/events` : '/me/events';
  return await callGraph(endpoint, 'POST', event);
}

async function updateEvent(eventId, updates, { calendarId = null } = {}) {
  const endpoint = calendarId
    ? `/me/calendars/${calendarId}/events/${eventId}`
    : `/me/events/${eventId}`;
  return await callGraph(endpoint, 'PATCH', updates);
}

// === Contacts ===
async function getContactFoldersRecursive() {
  const folders = [];

  async function walk(folderId = null) {
    const endpoint = folderId
      ? `/me/contactFolders/${folderId}/childFolders?$select=id,displayName,parentFolderId`
      : '/me/contactFolders?$select=id,displayName,parentFolderId';

    const currentLevel = await callGraphAllPages(endpoint);
    for (const folder of currentLevel) {
      folders.push(folder);
      await walk(folder.id);
    }
  }

  await walk(null);
  return folders;
}

async function getContacts(top = 20, { includeAllFolders = true } = {}) {
  const select = '$select=id,displayName,emailAddresses,mobilePhone,parentFolderId';

  if (!includeAllFolders) {
    const res = await callGraph(`/me/contacts?$top=${top}&${select}`);
    return res?.value || [];
  }

  const byId = new Map();

  // Root/default contacts
  const rootContacts = await callGraphAllPages(`/me/contacts?$top=${Math.max(top, 100)}&${select}`);
  for (const c of rootContacts) byId.set(c.id, c);

  // Contacts in all folders (incl. mobile sync folders)
  const folders = await getContactFoldersRecursive();
  for (const folder of folders) {
    const folderContacts = await callGraphAllPages(
      `/me/contactFolders/${folder.id}/contacts?$top=${Math.max(top, 100)}&${select}`
    );

    for (const c of folderContacts) {
      byId.set(c.id, { ...c, folder: { id: folder.id, displayName: folder.displayName } });
    }
  }

  return Array.from(byId.values()).slice(0, top);
}

async function createContact(displayName, email, mobilePhone, { folderId = null } = {}) {
  const contact = {
    displayName,
    emailAddresses: email ? [{ address: email, name: displayName }] : [],
    mobilePhone
  };

  const endpoint = folderId ? `/me/contactFolders/${folderId}/contacts` : '/me/contacts';
  return await callGraph(endpoint, 'POST', contact);
}

async function updateContact(contactId, updates) {
  return await callGraph(`/me/contacts/${contactId}`, 'PATCH', updates);
}

// === OneDrive ===
async function listDriveRoot() {
  const res = await callGraph('/me/drive/root/children?$select=id,name,size,webUrl,folder,file,parentReference');
  return res?.value || [];
}

async function listDriveChildrenRecursive(folderId = 'root') {
  const allItems = [];

  async function walk(id) {
    const endpoint =
      id === 'root'
        ? '/me/drive/root/children?$select=id,name,size,webUrl,folder,file,parentReference'
        : `/me/drive/items/${id}/children?$select=id,name,size,webUrl,folder,file,parentReference`;

    const children = await callGraphAllPages(endpoint);
    for (const item of children) {
      allItems.push(item);
      if (item.folder) {
        await walk(item.id);
      }
    }
  }

  await walk(folderId);
  return allItems;
}

async function searchDrive(query, { recursive = true, folderId = 'root' } = {}) {
  const safeQuery = String(query || '').toLowerCase();

  if (!recursive && folderId === 'root') {
    const res = await callGraph(
      `/me/drive/root/search(q='${String(query || '').replace(/'/g, "''")}')?$select=id,name,webUrl,parentReference,file,folder`
    );
    return res?.value || [];
  }

  const items = await listDriveChildrenRecursive(folderId);
  return items.filter((item) => (item.name || '').toLowerCase().includes(safeQuery));
}

async function uploadFile(fileName, content) {
  const endpoint = `/me/drive/root:/${fileName}:/content`;
  const token = await getAccessToken(currentAccount);

  const res = await fetch(`https://graph.microsoft.com/v1.0${endpoint}`, {
    method: 'PUT',
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'text/plain'
    },
    body: content
  });

  if (!res.ok) {
    throw new Error(`Upload failed: ${res.statusText}`);
  }

  return await res.json();
}

module.exports = {
  setAccount,
  getEmails,
  searchEmails,
  sendEmail,
  listCalendars,
  getCalendarEvents,
  createEvent,
  updateEvent,
  getContacts,
  createContact,
  updateContact,
  listDriveRoot,
  listDriveChildrenRecursive,
  searchDrive,
  uploadFile
};
```

### src/auth.js

```javascript
// custom-ms/src/auth.js
const { loadConfig, saveTokens, loadTokens, normalizeAccount } = require('./config');

const fetchFn = globalThis.fetch;

const SCOPES = 'User.Read Mail.Read Mail.Send Calendars.ReadWrite Contacts.ReadWrite Files.ReadWrite.All offline_access';
const PERSONAL_TENANT_ID = '9188040d-6c67-4c5b-b112-36a304b66dad';

function toAccountLabel(value, fallback = 'personal') {
  const normalized = normalizeAccount(String(value || '').toLowerCase());
  return normalized || normalizeAccount(fallback);
}

function looksPersonalTenant(jwtPayload = {}) {
  const tid = String(jwtPayload.tid || '').toLowerCase();
  return tid === PERSONAL_TENANT_ID;
}

function decodeJwtPayload(token) {
  try {
    const parts = String(token || '').split('.');
    if (parts.length < 2) return null;
    const payloadB64 = parts[1].replace(/-/g, '+').replace(/_/g, '/');
    const padded = payloadB64 + '='.repeat((4 - (payloadB64.length % 4)) % 4);
    const decoded = Buffer.from(padded, 'base64').toString('utf8');
    return JSON.parse(decoded);
  } catch {
    return null;
  }
}

async function discoverAccountLabel(accessToken, fallbackAccountName) {
  const fallback = toAccountLabel(fallbackAccountName, 'personal');

  const jwtPayload = decodeJwtPayload(accessToken) || {};
  if (looksPersonalTenant(jwtPayload)) {
    return 'personal';
  }

  try {
    const orgRes = await fetchFn('https://graph.microsoft.com/v1.0/organization?$select=displayName', {
      headers: { Authorization: `Bearer ${accessToken}` }
    });

    if (orgRes.ok) {
      const orgData = await orgRes.json();
      const orgName = orgData?.value?.[0]?.displayName;
      if (orgName) return toAccountLabel(orgName, fallback);
    }
  } catch (err) {
    console.warn(`[auth][discoverAccountLabel] organisatie lookup mislukt: ${err.message}`);
  }

  try {
    const meRes = await fetchFn('https://graph.microsoft.com/v1.0/me?$select=userPrincipalName,mail', {
      headers: { Authorization: `Bearer ${accessToken}` }
    });

    if (meRes.ok) {
      const meData = await meRes.json();
      const identity = String(meData?.userPrincipalName || meData?.mail || '').toLowerCase();

      // Niet-perfecte fallback, maar voor MSA is dit vrijwel altijd personal.
      if (identity.endsWith('@outlook.com') || identity.endsWith('@hotmail.com') || identity.endsWith('@live.com') || identity.endsWith('@msn.com')) {
        return 'personal';
      }
    }
  } catch (err) {
    console.warn(`[auth][discoverAccountLabel] user lookup mislukt: ${err.message}`);
  }

  return fallback;
}

if (!fetchFn) {
  throw new Error('global fetch is niet beschikbaar. Gebruik Node.js 18+ of voeg een fetch polyfill toe.');
}

async function startDeviceFlow(account = 'default') {
  const accountName = normalizeAccount(account);
  const config = loadConfig(accountName);

  if (!config.clientId) {
    throw new Error(`Geen Client ID gevonden voor account '${accountName}'. Controleer je .env of config.${accountName}.json.`);
  }

  const tokenEndpoint = `https://login.microsoftonline.com/${config.tenantId}/oauth2/v2.0/devicecode`;
  console.log(`[DEBUG] Auth Endpoint: ${tokenEndpoint}`); // Toegevoegd voor diagnose
  const body = new URLSearchParams({
    client_id: config.clientId,
    scope: SCOPES
  });

  const res = await fetchFn(tokenEndpoint, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body
  });

  if (!res.ok) {
    throw new Error(`Auth request faalde: ${res.status} ${res.statusText} - ${await res.text()}`);
  }

  const data = await res.json();
  console.log('\n========================================');
  console.log(`[Account: ${accountName}]`);
  console.log('Log in via je browser op:');
  console.log(`>>> ${data.verification_uri} <<<`);
  console.log(`Code: >>> ${data.user_code} <<<`);
  console.log('========================================\n');

  return pollForToken(data.device_code, data.interval, config, accountName);
}

async function pollForToken(deviceCode, interval, config, accountName) {
  const tokenEndpoint = `https://login.microsoftonline.com/${config.tenantId}/oauth2/v2.0/token`;
  let pollInterval = Number(interval || 5);
  let attempt = 0;

  while (true) {
    attempt += 1;
    await new Promise(resolve => setTimeout(resolve, pollInterval * 1000));

    const params = {
      grant_type: 'urn:ietf:params:oauth:grant-type:device_code',
      client_id: config.clientId,
      device_code: deviceCode
    };

    if (config.clientSecret) params.client_secret = config.clientSecret;

    const body = new URLSearchParams(params);
    const res = await fetchFn(tokenEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body
    });

    const responseText = await res.text();

    let data;
    try {
      data = JSON.parse(responseText);
    } catch {
      console.error(`\n[auth][pollForToken] Ongeldige JSON in token response (attempt ${attempt})`);
      console.error(`[auth][pollForToken] HTTP ${res.status} ${res.statusText}`);
      console.error(`[auth][pollForToken] Body: ${responseText}`);
      throw new Error(`Token endpoint gaf geen JSON terug (${res.status} ${res.statusText}).`);
    }

    if (data.error) {
      if (data.error === 'authorization_pending') {
        process.stdout.write('.');
        continue;
      }
      if (data.error === 'slow_down') {
        pollInterval += 5;
        console.warn(`\n[auth][pollForToken] Microsoft vroeg om vertraging. Nieuw interval: ${pollInterval}s (attempt ${attempt})`);
        continue;
      }
      if (data.error === 'expired_token') {
        console.error('\nCode verlopen. Start opnieuw.');
        return null;
      }

      console.error('\n[auth][pollForToken] Token aanvraag mislukt na login. Details:');
      console.error({
        attempt,
        status: res.status,
        error: data.error,
        description: data.error_description,
        trace_id: data.trace_id,
        correlation_id: data.correlation_id,
      });

      throw new Error(`Token fout: ${data.error_description || data.error}`);
    }

    const discoveredAccountName = await discoverAccountLabel(data.access_token, accountName);

    console.log(`\nSucces! Authenticatie klaar.`);
    if (discoveredAccountName !== accountName) {
      console.log(`[auth] Account auto-discovered: '${accountName}' -> '${discoveredAccountName}'`);
    } else {
      console.log(`[auth] Account label: '${discoveredAccountName}'`);
    }

    // Tokens pas opslaan nadat het accountlabel bekend is.
    saveTokens(data, discoveredAccountName);
    console.log(`Tokens opgeslagen voor account '${discoveredAccountName}'.`);
    return data.access_token;
  }
}

function tokenIsExpiring(tokens) {
  const bufferMs = 300000; // 5 min buffer

  if (!tokens || typeof tokens !== 'object') return true;

  if (Number.isFinite(tokens.expires_at)) {
    return Date.now() > (tokens.expires_at - bufferMs);
  }

  // Als expires_at er niet is, bereken het op basis van expires_in (als aanwezig)
  if (tokens.expires_in) {
      // Als we geen created_at hebben, kunnen we het niet berekenen, dus dwing refresh af voor de zekerheid
      // Tenzij we net ingelogd zijn, maar dan zou saveTokens expires_at gezet moeten hebben.
      return true; 
  }

  return true;
}

async function getAccessToken(account = 'default') {
  const accountName = normalizeAccount(account);
  const tokens = loadTokens(accountName);
  const config = loadConfig(accountName);

  if (!config.clientId) {
    throw new Error(`Geen Client ID gevonden voor account '${accountName}'.`);
  }

  if (!tokens) {
    console.log(`Geen tokens voor account '${accountName}'. Start login...`);
    return startDeviceFlow(accountName);
  }

  if (tokenIsExpiring(tokens)) {
    console.log(`Token verlopen voor account '${accountName}'. Vernieuwen...`);
    return refreshAccessToken(tokens, config, accountName);
  }

  return tokens.access_token;
}

async function refreshAccessToken(existingTokens, config, accountName) {
  const tokenEndpoint = `https://login.microsoftonline.com/${config.tenantId}/oauth2/v2.0/token`;

  const params = {
    grant_type: 'refresh_token',
    client_id: config.clientId,
    refresh_token: existingTokens.refresh_token,
    scope: SCOPES
  };

  if (config.clientSecret) params.client_secret = config.clientSecret;

  const body = new URLSearchParams(params);

  try {
    const res = await fetchFn(tokenEndpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body
    });

    if (!res.ok) {
      const errText = await res.text();
      console.error('Refresh mislukt:', errText);
      console.log('Forceer nieuwe login...');
      return startDeviceFlow(accountName);
    }

    const data = await res.json();

    const mergedTokens = {
      ...existingTokens,
      ...data,
      refresh_token: data.refresh_token || existingTokens.refresh_token
    };

    saveTokens(mergedTokens, accountName);
    return mergedTokens.access_token;
  } catch (error) {
    console.error('Fout bij token refresh:', error.message);
    return null;
  }
}

module.exports = { startDeviceFlow, getAccessToken };
```

### src/config.js

```javascript
// custom-ms/src/config.js
const fs = require('fs');
const path = require('path');

const os = require('os');

let dotEnvLoaded = false;

function getOpenClawPath() {
  return process.env.OPENCLAW_HOME || path.join(os.homedir(), '.openclaw');
}

function parseDotEnv(content) {
  const env = {};
  const lines = String(content || '').split(/\r?\n/);

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) continue;

    const eq = trimmed.indexOf('=');
    if (eq === -1) continue;

    const key = trimmed.slice(0, eq).trim();
    if (!key) continue;

    let value = trimmed.slice(eq + 1).trim();
    if (
      (value.startsWith('"') && value.endsWith('"')) ||
      (value.startsWith("'") && value.endsWith("'"))
    ) {
      value = value.slice(1, -1);
    }

    env[key] = value;
  }

  return env;
}

function loadDotEnvOnce() {
  if (dotEnvLoaded) return;
  dotEnvLoaded = true;

  const envPath = path.join(getOpenClawPath(), 'credentials/ms365.env');
  if (!fs.existsSync(envPath)) return;

  try {
    const raw = fs.readFileSync(envPath, 'utf8');
    const parsed = parseDotEnv(raw);

    for (const [key, value] of Object.entries(parsed)) {
      if (process.env[key] !== value) {
        process.env[key] = value;
      }
    }
  } catch (err) {
    console.error(`[config] Kon .env niet laden (${envPath}):`, err.message);
  }
}

function normalizeAccount(account = 'default') {
  const raw = String(account || '').trim().toLowerCase();
  const safe = raw.replace(/[^a-z0-9._-]/g, '');
  return safe || 'default';
}

function getPaths(account = 'default') {
  const accountName = normalizeAccount(account);
  const credentialsDir = path.join(getOpenClawPath(), 'credentials');
  
  return {
    config: path.join(__dirname, `../config.${accountName}.json`), // Config blijft in skill map (niet gevoelig)
    tokens: path.join(credentialsDir, `ms365.tokens.${accountName}.json`)
  };
}

function safeReadJson(filePath, fallback = null) {
  try {
    if (!fs.existsSync(filePath)) return fallback;
    const raw = fs.readFileSync(filePath, 'utf8');
    return JSON.parse(raw);
  } catch (err) {
    console.error(`Kon JSON niet lezen/parsen (${filePath}):`, err.message);
    return fallback;
  }
}

function loadConfig(account = 'default') {
  loadDotEnvOnce();

  const accountName = normalizeAccount(account);
  const { config: configPath } = getPaths(accountName);

  // 1) Account-specifiek configbestand (optioneel)
  const fileConfig = safeReadJson(configPath, null);
  if (fileConfig && typeof fileConfig === 'object') {
    return fileConfig;
  }

  // 2) Fallback naar env (account-specifiek => globaal)
  // Ondersteunt dynamische namen zoals saxion/personal.
  const envPrefix = `MICROSOFT_${accountName.toUpperCase()}_`;

  const clientId = process.env[`${envPrefix}CLIENT_ID`] || process.env.MICROSOFT_CLIENT_ID || null;
  const tenantId = process.env[`${envPrefix}TENANT_ID`] || process.env.MICROSOFT_TENANT_ID || 'common';
  const clientSecret = process.env[`${envPrefix}CLIENT_SECRET`] || process.env.MICROSOFT_CLIENT_SECRET;

  if (clientId) {
    return {
      clientId,
      tenantId,
      clientSecret,
      scopes: 'User.Read Mail.Read Calendars.Read Contacts.Read Files.Read.All offline_access'
    };
  }

  // 3) Geen credentials gevonden
  // Tenant blijft accountspecifiek (bijv. personal=consumers) voor consistente diagnostiek.
  return { clientId: null, tenantId, scopes: '' };
}

function loadTokens(account = 'default') {
  const { tokens: tokenPath } = getPaths(account);
  return safeReadJson(tokenPath, null);
}

function saveTokens(tokens, account = 'default') {
  if (!tokens || typeof tokens !== 'object') {
    throw new Error('saveTokens verwacht een tokens-object.');
  }

  const { tokens: tokenPath } = getPaths(account);
  const toSave = { ...tokens };

  // Houd refresh_token vast als provider hem niet altijd terugstuurt,
  // deze merge gebeurt in auth.js bij refresh.
  if (!toSave.expires_at) {
    const expiresIn = Number(toSave.expires_in || 0);
    if (Number.isFinite(expiresIn) && expiresIn > 0) {
      toSave.expires_at = Date.now() + (expiresIn * 1000);
    }
  }

  fs.writeFileSync(tokenPath, JSON.stringify(toSave, null, 2));
}

module.exports = { loadConfig, loadTokens, saveTokens, normalizeAccount };
```

