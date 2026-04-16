# Feishu Group Manager

Manage Feishu group chats (settings, names, metadata).

## Tools

### Toggle Busy Status
Marks the group name with a prefix (e.g., `[⏳]`) to indicate the bot is busy processing a long task.

```bash
node skills/feishu-group-manager/toggle_busy.js --chat-id <chat_id> --mode <busy|idle>
```

### Update Settings
Update group name, description (announcement area), and permissions.

```bash
node skills/feishu-group-manager/update_settings.js --chat-id <chat_id> [options]
```

**Options:**
- `-n, --name <text>`: New Group Name
- `-d, --description <text>`: New Group Description
- `--edit-permission <all_members|only_owner>`: Who can edit group info
- `--at-all-permission <all_members|only_owner>`: Who can @All
- `--invite-permission <all_members|only_owner>`: Who can invite others

## Usage Protocol
See `MEMORY.md` -> "Busy Status Protocol".
- Trigger: Long-running tasks (>30s) in 1-on-1 control groups.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "feishu-group-manager",
  "displayName": "feishu-group-manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771155440392,
    "commit": "https://github.com/openclaw/skills/commit/dec96a7e87dc6a8c7ba91404a9d7d3beabc354de"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770791659953,
      "commit": "https://github.com/openclaw/skills/commit/bcd250929508337cc6e1eb72f5295074b7078a58"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770317581897,
      "commit": "https://github.com/openclaw/skills/commit/d1533a1a8199289f0f213b8171930a8a90f93868"
    }
  ]
}
```

### package.json

```json
{
  "name": "feishu-group-manager",
  "version": "1.0.0",
  "description": "Manage Feishu group chats (settings, names, permissions).",
  "main": "toggle_busy.js",
  "dependencies": {
    "commander": "^14.0.3",
    "dotenv": "^17.2.3"
  }
}
```

### toggle_busy.js

```javascript
const { fetchWithAuth } = require('../feishu-common/index.js');

const BUSY_PREFIX = '[⏳] ';

async function toggleBusy(chatId, mode = null) {
    if (!chatId) throw new Error('Chat ID is required');

    // 1. Get Current Chat Info
    console.log(`Fetching info for chat ${chatId}...`);
    const infoUrl = `https://open.feishu.cn/open-apis/im/v1/chats/${chatId}`;
    const infoRes = await fetchWithAuth(infoUrl, { method: 'GET' });
    const infoData = await infoRes.json();

    if (infoData.code !== 0) {
        throw new Error(`Failed to get chat info: ${infoData.msg}`);
    }

    const currentName = infoData.data.name;
    const isBusy = currentName.startsWith(BUSY_PREFIX);
    
    console.log(`Current Name: "${currentName}" (Busy: ${isBusy})`);

    let newName = currentName;
    let action = 'none';

    // 2. Determine Action
    if (mode === 'busy') {
        if (!isBusy) {
            newName = BUSY_PREFIX + currentName;
            action = 'set_busy';
        }
    } else if (mode === 'idle') {
        if (isBusy) {
            newName = currentName.substring(BUSY_PREFIX.length);
            action = 'set_idle';
        }
    } else {
        // Toggle
        if (isBusy) {
            newName = currentName.substring(BUSY_PREFIX.length);
            action = 'set_idle';
        } else {
            newName = BUSY_PREFIX + currentName;
            action = 'set_busy';
        }
    }

    if (action === 'none') {
        console.log('No change needed.');
        return;
    }

    // 3. Update Chat Name
    console.log(`Updating name to: "${newName}"...`);
    const updateUrl = `https://open.feishu.cn/open-apis/im/v1/chats/${chatId}`;
    const updateRes = await fetchWithAuth(updateUrl, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: newName })
    });
    const updateData = await updateRes.json();

    if (updateData.code !== 0) {
        // Common error: 1061046 (No permission to update)
        throw new Error(`Failed to update chat name: ${updateData.code} - ${updateData.msg}`);
    }

    console.log('Success.');
    return { oldName: currentName, newName: newName, action };
}

// CLI Wrapper
if (require.main === module) {
    const { program } = require('commander');
    program
        .requiredOption('-c, --chat-id <id>', 'Chat ID')
        .option('-m, --mode <mode>', 'busy | idle (default: toggle)')
        .parse(process.argv);
    
    const opts = program.opts();
    toggleBusy(opts.chatId, opts.mode).catch(e => {
        console.error(e.message);
        process.exit(1);
    });
}

module.exports = { toggleBusy };
```

### update_settings.js

```javascript
const { fetchWithAuth } = require('../feishu-common/index.js');

async function updateSettings(chatId, options) {
    if (!chatId) throw new Error('Chat ID is required');

    const body = {};

    // 1. Basic Info
    if (options.name) body.name = options.name;
    if (options.description) body.description = options.description;
    
    // 2. Permissions (Moderation)
    // edit_permission: all_members | only_owner (Who can edit group info)
    if (options.editPermission) body.edit_permission = options.editPermission;
    
    // at_all_permission: all_members | only_owner (Who can @all)
    if (options.atAllPermission) body.at_all_permission = options.atAllPermission;
    
    // user_invitation_permission: all_members | only_owner (Who can invite)
    if (options.invitePermission) body.user_invitation_permission = options.invitePermission;

    // The API for "Muting" is actually implied by permissions or separate settings.
    // Feishu v1 API doesn't have a simple "mute_all" boolean in the update endpoint,
    // but controlling who can post is often what's wanted. 
    // However, looking at standard API, 'post_permission' isn't always directly exposed in v1 update-chat for all app types.
    // Let's stick to what we know works for "Settings".
    
    // Note: True "Mute All" (Post Permission) might be restricted or require different scope.
    // We will implement what's available in the standard PUT /chats/:chat_id endpoint.

    if (Object.keys(body).length === 0) {
        console.log('No settings to update.');
        return;
    }

    console.log(`Updating settings for chat ${chatId}...`, body);

    const url = `https://open.feishu.cn/open-apis/im/v1/chats/${chatId}`;
    const res = await fetchWithAuth(url, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body)
    });
    const data = await res.json();

    if (data.code !== 0) {
        throw new Error(`Failed to update chat: ${data.code} - ${data.msg}`);
    }

    console.log('Success: Settings updated.');
    return data.data;
}

// CLI Wrapper
if (require.main === module) {
    const { program } = require('commander');
    program
        .requiredOption('-c, --chat-id <id>', 'Chat ID')
        .option('-n, --name <text>', 'New Chat Name')
        .option('-d, --description <text>', 'New Description (Info/Notice)')
        .option('--edit-permission <type>', 'all_members | only_owner')
        .option('--at-all-permission <type>', 'all_members | only_owner')
        .option('--invite-permission <type>', 'all_members | only_owner')
        .parse(process.argv);
    
    updateSettings(program.opts().chatId, program.opts()).catch(e => {
        console.error(e.message);
        process.exit(1);
    });
}

module.exports = { updateSettings };
```

