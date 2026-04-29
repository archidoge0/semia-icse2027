---
name: vk
description: "Manage VK.com (Vkontakte) community: post content (text, photos, videos) and handle messages. Use for automating community management via VK API."
---

# VK Community Management

This skill allows you to manage a VK community using the VK API.

## Requirements
- VK Access Token. **Важно:** Используйте **User Token** для полных прав (удаление постов, простая загрузка фото). См. [references/api.md](references/api.md) для деталей.
- Node.js environment.

## Core Workflows

### 1. Posting to the Wall
To post to a community wall:
1. Если есть медиафайлы, загрузите их:
   - `node scripts/vk_cli.js upload-photo $TOKEN $GROUP_ID "./image.jpg"`
2. Используйте `post` с полученным ID вложения:
   - `node scripts/vk_cli.js post $TOKEN -$GROUP_ID "Текст поста" $ATTACH_ID`

### 2. Handling Messages
To respond to user messages:
1. Fetch history with `get-messages`.
2. Send a reply with `message`.

### 3. Real-time Monitoring (Long Poll)
To receive and process messages instantly:
1. Ensure **Long Poll API** is enabled in your group settings (Manage → API Interaction → Long Poll API).
2. Use the `poll` command:
   - `node scripts/vk_cli.js poll $TOKEN $GROUP_ID 1` (where `1` means auto-mark as read).

**Note:** This skill works best with a **User Token** that has `messages,wall,groups,offline` permissions. Use [VK Host](https://vkhost.github.io/) to get a permanent token.

## Advanced Features
For details on setting up Long Poll and specialized API methods, refer to [references/api.md](references/api.md).

## [Additional Markdown]

### references/api.md

# VK API & CLI Guide

This reference explains how to use the `vk_cli.js` script and the VK API for community management.

## Типы токенов (User Token vs. Community Token)

Для полноценной работы навыка рекомендуется использовать **User Token (Токен пользователя)**.

### В чем разница:
- **Community Token (Токен сообщества):** Имеет много ограничений. Не может удалять записи со стены, ограничен в методах загрузки медиа. Подходит только для простых ботов в сообщениях.
- **User Token (Токен пользователя):** Дает полные права администратора. Позволяет загружать контент любым способом, редактировать и удалять любые записи.

### Как получить правильный токен:
Токен должен иметь следующие права (scope): `wall,groups,photos,video,messages,offline`.
- `wall, groups, photos, video, messages` — для публикации и управления контентом и сообщениями.
- `offline` — чтобы токен не истекал и его не нужно было обновлять.

**Где взять:**
Используйте [VK Host](https://vkhost.github.io/) или создайте свое приложение на [dev.vk.com](https://dev.vk.com).

## Setup

To use this skill, you need a VK Access Token with the following scopes:
- `wall`
- `groups`
- `photos`
- `video`
- `messages`

## CLI Usage

The CLI is located at `scripts/vk_cli.js`.

### Posting to Wall

```bash
node scripts/vk_cli.js post <token> <owner_id> "Message text" [attachments]
```
- `owner_id`: For communities, this is `-GROUP_ID` (e.g., `-123456`).

### Uploading Photos

```bash
node scripts/vk_cli.js upload-photo <token> <group_id> <file_path>
```
Returns an attachment string like `photo-123456_789012`.

### Uploading Videos

```bash
node scripts/vk_cli.js upload-video <token> <group_id> <file_path> "Title" "Description"
```
Returns an attachment string like `video-123456_789012`.

### Messaging

```bash
node skills/vk/scripts/vk_cli.js message <token> <peer_id> "Hello!" [group_id]
node skills/vk/scripts/vk_cli.js get-messages <token> <peer_id> [count] [group_id]
```
- `group_id`: Optional. Use this to send/read messages as a community when using a User Token.

### Real-time Monitoring (Long Poll)

To receive messages instantly, you must enable Long Poll API in your VK community settings.

#### How to enable Long Poll:
1. Go to your VK Community page.
2. Navigate to **Manage (Управление)** → **API Interaction (Работа с API)** → **Long Poll API**.
3. Set status to **Enabled (Включен)**.
4. Go to **Event Types (Типы событий)** tab.
5. Check **Incoming messages (Входящие сообщения)** and any other events you want to track (e.g., comments).
6. Click **Save**.

#### Using the CLI for Polling:
```bash
node scripts/vk_cli.js poll <token> <group_id> [mark_read] [wait_seconds]
```
- `mark_read`: Set to `1` to automatically mark incoming messages as read.
- `wait_seconds`: Optional limit for the polling session.

## VK API Methods

If the CLI doesn't support a specific method, you can use `fetch` in Node.js or `curl`:

```bash
curl "https://api.vk.com/method/METHOD_NAME?access_token=TOKEN&v=5.131&PARAM1=VALUE1"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ruslanlanket",
  "slug": "vk",
  "displayName": "Вконтакте - публикация постов, фото и видео. Диалоги с посетителями. NodeJS",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770051026824,
    "commit": "https://github.com/clawdbot/skills/commit/7fdd62033317996223b6e99e0df9acb40b51df83"
  },
  "history": []
}
```

### scripts/vk_cli.js

```javascript
#!/usr/bin/env node

/**
 * VK CLI - A simple tool to interact with VK API
 * Supports posting to community wall and messaging.
 */

const fs = require('fs');
const path = require('path');

const API_VERSION = '5.131';

async function callVk(method, params, token) {
  const url = new URL(`https://api.vk.com/method/${method}`);
  url.searchParams.append('access_token', token);
  url.searchParams.append('v', API_VERSION);
  for (const [key, value] of Object.entries(params)) {
    url.searchParams.append(key, value);
  }

  const response = await fetch(url.toString());
  const data = await response.json();
  
  if (data.error) {
    throw new Error(`VK API Error: [${data.error.error_code}] ${data.error.error_msg}`);
  }
  
  return data.response;
}

async function uploadFile(uploadUrl, filePath) {
  const formData = new FormData();
  const fileBuffer = fs.readFileSync(filePath);
  const blob = new Blob([fileBuffer]);
  formData.append('file1', blob, path.basename(filePath));

  const response = await fetch(uploadUrl, {
    method: 'POST',
    body: formData,
  });
  
  return await response.json();
}

const args = process.argv.slice(2);
const command = args[0];

if (!command || command === 'help') {
  console.log(`
Usage:
  vk-cli <command> [options]

Commands:
  post <token> <owner_id> <message> [attachments]
    Post to wall. owner_id should be negative for groups.
  
  message <token> <peer_id> <text> [group_id]
    Send a message. Optional group_id for community replies.
    
  get-messages <token> <peer_id> [count] [group_id]
    Get message history. Optional group_id for community messages.

  get-conversations <token> [count]
    Get list of recent conversations.
    
  mark-as-read <token> <peer_id>
    Mark messages from peer_id as read.
    
  poll <token> <group_id> [mark_read] [wait_seconds]
    Listen for new messages. If mark_read is 1, marks them as read automatically.
    If wait_seconds is provided, runs for that duration then exits.
    
  upload-photo <token> <group_id> <file_path>
    Upload a photo to community wall and return attachment string.
    
  upload-photo-msg <token> <peer_id> <file_path>
    Upload a photo as a message attachment.
    
  upload-video <token> <group_id> <file_path> <name> <description>
    Upload a video to community and return attachment string.
`);
  process.exit(0);
}

(async () => {
  try {
    if (command === 'post') {
      const [token, ownerId, message, attachments] = args.slice(1);
      const res = await callVk('wall.post', {
        owner_id: ownerId,
        message: message,
        from_group: 1,
        attachments: attachments || '',
      }, token);
      console.log(JSON.stringify(res, null, 2));
    } 
    else if (command === 'message') {
      const [token, peerId, text, groupId] = args.slice(1);
      const params = {
        peer_id: peerId,
        message: text,
        random_id: Math.floor(Math.random() * 2147483647),
      };
      if (groupId) params.group_id = groupId;
      const res = await callVk('messages.send', params, token);
      console.log(JSON.stringify(res, null, 2));
    }
    else if (command === 'get-messages') {
      const [token, peerId, count, groupId] = args.slice(1);
      const params = {
        peer_id: peerId,
        count: count || 20,
      };
      if (groupId) params.group_id = groupId;
      const res = await callVk('messages.getHistory', params, token);
      console.log(JSON.stringify(res, null, 2));
    }
    else if (command === 'get-conversations') {
      const [token, count] = args.slice(1);
      const res = await callVk('messages.getConversations', {
        count: count || 20,
        filter: 'all',
      }, token);
      console.log(JSON.stringify(res, null, 2));
    }
    else if (command === 'mark-as-read') {
      const [token, peerId] = args.slice(1);
      const res = await callVk('messages.markAsRead', {
        peer_id: peerId,
      }, token);
      console.log(JSON.stringify(res, null, 2));
    }
    else if (command === 'poll') {
      const [token, groupId, markRead, waitSeconds] = args.slice(1);
      const startTime = Date.now();
      const maxMs = waitSeconds ? parseInt(waitSeconds) * 1000 : null;
      
      console.log(`Getting Long Poll server for group ${groupId}...`);
      const serverData = await callVk('groups.getLongPollServer', { group_id: groupId }, token);
      let { key, server, ts } = serverData;
      
      console.log('Listening for events...');
      
      while (true) {
        if (maxMs && (Date.now() - startTime > maxMs)) {
          console.log('Time limit reached. Exiting.');
          break;
        }

        try {
          const waitParam = maxMs ? Math.min(25, Math.ceil((maxMs - (Date.now() - startTime)) / 1000)) : 25;
          if (waitParam <= 0 && maxMs) break;

          const pollUrl = `${server}?act=a_check&key=${key}&ts=${ts}&wait=${waitParam}`;
          const response = await fetch(pollUrl);
          const data = await response.json();
          
          if (data.failed) {
            if (data.failed === 1) {
              ts = data.ts;
            } else {
              const newData = await callVk('groups.getLongPollServer', { group_id: groupId }, token);
              key = newData.key;
              server = newData.server;
              ts = newData.ts;
            }
            continue;
          }
          
          ts = data.ts;
          
          for (const update of data.updates) {
            if (update.type === 'message_new') {
              const msg = update.object.message;
              console.log(`\n[NEW MESSAGE] From: ${msg.from_id}`);
              console.log(`Text: ${msg.text}`);
              if (msg.attachments && msg.attachments.length > 0) {
                console.log(`Attachments: ${msg.attachments.length}`);
              }
              
              if (markRead === '1') {
                await callVk('messages.markAsRead', { peer_id: msg.peer_id }, token);
                console.log(`[READ] Marked as read.`);
              }
            }
          }
        } catch (err) {
          console.error('Polling error:', err.message);
          await new Promise(resolve => setTimeout(resolve, 5000));
        }
      }
    }
    else if (command === 'upload-photo') {
      const [token, groupId, filePath] = args.slice(1);
      const serverData = await callVk('photos.getWallUploadServer', { group_id: groupId }, token);
      const uploadRes = await uploadFile(serverData.upload_url, filePath);
      const saveRes = await callVk('photos.saveWallPhoto', {
        group_id: groupId,
        photo: uploadRes.photo,
        server: uploadRes.server,
        hash: uploadRes.hash,
      }, token);
      const photo = saveRes[0];
      console.log(`photo${photo.owner_id}_${photo.id}`);
    }
    else if (command === 'upload-photo-msg') {
      const [token, peerId, filePath] = args.slice(1);
      const serverData = await callVk('photos.getMessagesUploadServer', { peer_id: peerId || 0 }, token);
      const uploadRes = await uploadFile(serverData.upload_url, filePath);
      const saveRes = await callVk('photos.saveMessagesPhoto', {
        photo: uploadRes.photo,
        server: uploadRes.server,
        hash: uploadRes.hash,
      }, token);
      const photo = saveRes[0];
      console.log(`photo${photo.owner_id}_${photo.id}`);
    }
    else if (command === 'upload-video') {
      const [token, groupId, filePath, name, description] = args.slice(1);
      const saveRes = await callVk('video.save', {
        name: name,
        description: description,
        group_id: groupId,
      }, token);
      await uploadFile(saveRes.upload_url, filePath);
      console.log(`video${saveRes.owner_id}_${saveRes.video_id}`);
    }
    else {
      console.error('Unknown command:', command);
      process.exit(1);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
})();
```

