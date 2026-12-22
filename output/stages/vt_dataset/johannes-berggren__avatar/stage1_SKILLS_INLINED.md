---
name: avatar
description: Interactive AI avatar with Simli video rendering and ElevenLabs TTS
emoji: "\U0001F9D1\u200D\U0001F4BB"
homepage: https://github.com/Johannes-Berggren/openclaw-avatar
metadata:
  clawdis:
    skillKey: avatar
    os: [macos, linux, windows]
    requires:
      bins: [node, npm]
      env: [SIMLI_API_KEY, ELEVENLABS_API_KEY]
    install:
      - npm install -g openclaw-avatar
    config:
      requiredEnv:
        - SIMLI_API_KEY
        - ELEVENLABS_API_KEY
      example: |
        SIMLI_API_KEY=your-simli-api-key
        ELEVENLABS_API_KEY=your-elevenlabs-api-key
    cliHelp: |
      openclaw-avatar - Interactive AI avatar frontend

      Usage: openclaw-avatar [options]

      Starts the avatar server at http://localhost:5173
      Requires SIMLI_API_KEY and ELEVENLABS_API_KEY environment variables.
---

# Avatar Skill

Interactive AI avatar interface for OpenClaw with real-time lip-synced video and text-to-speech.

## Features

- **Voice Responses**: Speaks conversational summaries using ElevenLabs TTS
- **Visual Avatar**: Realistic lip-synced video via Simli
- **Detail Panel**: Shows formatted markdown alongside spoken responses
- **Multi-language**: Supports multiple languages for speech and TTS
- **Slack/Email**: Forward responses to Slack DMs or email (when configured)
- **Stream Deck**: Optional hardware control with Elgato Stream Deck

## Setup

1. Get API keys:
   - [Simli](https://simli.com) - Avatar rendering
   - [ElevenLabs](https://elevenlabs.io) - Text-to-speech

2. Set environment variables:
   ```bash
   export SIMLI_API_KEY=your-key
   export ELEVENLABS_API_KEY=your-key
   ```

3. Start the avatar:
   ```bash
   openclaw-avatar
   ```

4. Open http://localhost:5173

## Response Format

When responding to avatar queries, use this format:

```
<spoken>
A short conversational summary (1-3 sentences). NO markdown, NO formatting. Plain speech only.
</spoken>
<detail>
Full detailed response with markdown formatting (bullet points, headers, bold, etc).
</detail>
```

### Guidelines

1. **spoken**: Brief, natural, conversational. This is read aloud.
2. **detail**: Comprehensive information with proper markdown.
3. Always include both sections.

## Example

User: "What meetings do I have today?"

```
<spoken>
You have three meetings today. Your first one is a team standup at 9 AM, then a product review at 2 PM, and finally a 1-on-1 with Sarah at 4 PM.
</spoken>
<detail>
## Today's Meetings

### 9:00 AM - Team Standup
- **Duration**: 15 minutes
- **Attendees**: Engineering team

### 2:00 PM - Product Review
- **Duration**: 1 hour
- **Attendees**: Product, Design, Engineering leads

### 4:00 PM - 1:1 with Sarah
- **Duration**: 30 minutes
- **Notes**: Follow up on project timeline
</detail>
```

## Session Key

Avatar responses use session key: `agent:main:avatar`

## [Additional Markdown]

### README.md

# OpenClaw Avatar

Interactive AI avatar frontend for OpenClaw Hub with Simli video rendering and ElevenLabs text-to-speech.

## Quick Start

1. **Install dependencies**
   ```bash
   npm install
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

3. **Start the server**
   ```bash
   npm run dev
   ```

Open http://localhost:5173 to see your avatar.

## Configuration

### Environment Variables (`.env`)

| Variable | Required | Description |
|----------|----------|-------------|
| `SIMLI_API_KEY` | Yes | API key from [Simli](https://simli.com) |
| `ELEVENLABS_API_KEY` | Yes | API key from [ElevenLabs](https://elevenlabs.io) |
| `ELEVENLABS_VOICE_ID` | No | Override default voice ID |
| `SLACK_BOT_TOKEN` | No | Enable Slack integration |
| `OPENCLAW_TOKEN` | No | OpenClaw gateway auth token |

### Configuration File (`avatar.config.json`)

Copy the example and customize:

```bash
cp avatar.config.example.json avatar.config.json
```

```json
{
  "app": {
    "name": "My Avatar",
    "port": 5173
  },
  "avatars": [
    {
      "id": "default",
      "name": "Assistant",
      "faceId": "your-simli-face-id",
      "voiceId": "your-elevenlabs-voice-id",
      "default": true
    }
  ],
  "languages": [
    { "code": "en-US", "name": "English", "flag": "gb", "default": true }
  ]
}
```

## Getting API Keys

### Simli

1. Sign up at [simli.com](https://simli.com)
2. Create a new face or use a stock face
3. Copy your API key and face ID

### ElevenLabs

1. Sign up at [elevenlabs.io](https://elevenlabs.io)
2. Go to Profile Settings > API Keys
3. Copy your API key
4. (Optional) Create a custom voice and copy its ID

## Features

- Real-time avatar video with lip sync
- Text-to-speech responses
- Speech recognition input
- Multi-language support
- Markdown detail panel
- Slack/email forwarding
- Optional Stream Deck control

## Stream Deck (Optional)

To enable Stream Deck hardware control:

1. Install optional dependencies:
   ```bash
   npm install @elgato-stream-deck/node canvas
   ```

2. Enable in config:
   ```json
   {
     "integrations": {
       "streamDeck": { "enabled": true }
     }
   }
   ```

3. Connect your Stream Deck and restart the server

## Development

```bash
# Run in development mode
npm run dev

# Type check
npm run typecheck

# Build for production
npm run build

# Start production server
npm start
```

## Project Structure

```
openclaw-avatar/
├── src/
│   ├── config/        # Configuration system
│   ├── client/        # Browser client (Vite)
│   ├── server.ts      # Express server
│   └── streamdeck.ts  # Stream Deck integration
├── skills/avatar/     # OpenClaw skill definition
├── public/            # Static assets
└── index.html         # Entry point
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "johannes-berggren",
  "slug": "avatar",
  "displayName": "Avatar",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770503967734,
    "commit": "https://github.com/openclaw/skills/commit/29f1b8ef1fc63fd457824fd86967de113cf38535"
  },
  "history": []
}
```

### avatar.config.example.json

```json
{
  "app": {
    "name": "Avatar Assistant",
    "port": 5173
  },
  "openclaw": {
    "gatewayUrl": "ws://127.0.0.1:18789"
  },
  "avatars": [
    {
      "id": "default",
      "name": "Assistant",
      "faceId": "your-simli-face-id",
      "voiceId": "21m00Tcm4TlvDq8ikWAM",
      "default": true
    }
  ],
  "languages": [
    {
      "code": "en-US",
      "name": "English",
      "flag": "gb",
      "default": true
    },
    {
      "code": "nb-NO",
      "name": "Norsk",
      "flag": "no"
    }
  ],
  "integrations": {
    "slack": {
      "enabled": false,
      "dmTargets": [],
      "alertChannel": ""
    },
    "email": {
      "enabled": false,
      "recipient": ""
    },
    "streamDeck": {
      "enabled": false
    }
  }
}
```

### index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Avatar Assistant</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      background: #0a0a0f;
      color: #e2e8f0;
      font-family: 'Inter', -apple-system, sans-serif;
      height: 100vh;
      width: 100vw;
      overflow: hidden;
      position: relative;
    }

    /* Avatar fills the entire screen */
    #avatar-container {
      position: absolute;
      inset: 0;
      overflow: hidden;
      background: linear-gradient(180deg, #0a0a0f 0%, #0f0f1a 100%);
    }

    #avatar-container video {
      width: 100%;
      height: 120%;
      object-fit: cover;
      object-position: center top;
      position: absolute;
      top: -10%;
      left: 0;
    }

    #avatar-container audio {
      display: none;
    }

    /* Subtle vignette overlay */
    #avatar-container::after {
      content: '';
      position: absolute;
      inset: 0;
      background: radial-gradient(ellipse at center, transparent 50%, rgba(10, 10, 15, 0.4) 100%);
      pointer-events: none;
    }

    /* Thinking overlay - orbital ring */
    #thinking-overlay {
      position: absolute;
      bottom: 12%;
      left: 50%;
      transform: translateX(-50%);
      z-index: 5;
      pointer-events: none;
      opacity: 0;
      transition: opacity 0.5s ease;
    }

    #thinking-overlay.active {
      opacity: 1;
    }

    .orbit-container {
      width: 160px;
      height: 160px;
      position: relative;
    }

    /* Spinning arcs */
    .orbit-ring {
      position: absolute;
      inset: 0;
      border-radius: 50%;
      border: 3px solid transparent;
      border-top-color: rgba(129, 140, 248, 0.9);
      border-right-color: rgba(129, 140, 248, 0.3);
      animation: spin 1.2s cubic-bezier(0.5, 0, 0.5, 1) infinite;
      filter: drop-shadow(0 0 10px rgba(129, 140, 248, 0.5));
    }

    .orbit-ring:nth-child(2) {
      inset: 14px;
      border-top-color: rgba(167, 139, 250, 0.7);
      border-right-color: rgba(167, 139, 250, 0.2);
      border-width: 2.5px;
      animation-duration: 1.8s;
      animation-direction: reverse;
    }

    .orbit-ring:nth-child(3) {
      inset: 28px;
      border-top-color: rgba(196, 181, 253, 0.6);
      border-right-color: transparent;
      border-width: 2px;
      animation-duration: 2.4s;
    }

    .orbit-ring:nth-child(4) {
      inset: 40px;
      border-top-color: rgba(224, 210, 255, 0.4);
      border-left-color: rgba(224, 210, 255, 0.15);
      border-width: 1.5px;
      animation-duration: 3.2s;
      animation-direction: reverse;
    }

    /* Center glow dot */
    .orbit-center {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      width: 14px;
      height: 14px;
      border-radius: 50%;
      background: #a78bfa;
      box-shadow: 0 0 20px rgba(167, 139, 250, 0.8), 0 0 40px rgba(167, 139, 250, 0.4), 0 0 60px rgba(129, 140, 248, 0.2);
      animation: centerPulse 1.5s ease-in-out infinite;
    }

    @keyframes spin {
      to { transform: rotate(360deg); }
    }

    @keyframes centerPulse {
      0%, 100% { opacity: 0.6; transform: translate(-50%, -50%) scale(0.8); }
      50% { opacity: 1; transform: translate(-50%, -50%) scale(1.3); }
    }

    /* Ambient glow behind the indicator */
    #thinking-glow {
      position: absolute;
      bottom: 8%;
      left: 50%;
      transform: translateX(-50%);
      width: 400px;
      height: 400px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(99, 102, 241, 0.15) 0%, rgba(129, 140, 248, 0.05) 40%, transparent 70%);
      z-index: 4;
      pointer-events: none;
      opacity: 0;
      transition: opacity 0.5s ease;
      animation: glowBreath 3s ease-in-out infinite;
    }

    #thinking-glow.active {
      opacity: 1;
    }

    @keyframes glowBreath {
      0%, 100% { transform: translateX(-50%) scale(1); }
      50% { transform: translateX(-50%) scale(1.2); }
    }

    /* Top bar - kept for settings overlay anchor */
    #top-bar {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      z-index: 10;
    }

    /* Bottom status bar */
    #bottom-status-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 10px 8px 0;
    }

    #identity {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    #identity .name {
      font-size: 0.85rem;
      font-weight: 500;
      color: #94a3b8;
      letter-spacing: 0.3px;
    }

    #identity .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #34d399;
      animation: pulse 2s ease-in-out infinite;
    }

    #identity .dot.thinking {
      background: #fbbf24;
      animation: pulse 0.6s ease-in-out infinite;
    }

    #identity .dot.speaking {
      background: #818cf8;
      animation: pulse 0.4s ease-in-out infinite;
    }

    #status {
      font-size: 0.8rem;
      font-weight: 300;
      color: #64748b;
      letter-spacing: 0.3px;
    }

    /* Bottom input area — overlays avatar */
    #bottom-bar {
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      padding: 20px 24px 28px;
      background: linear-gradient(180deg, transparent, rgba(10, 10, 15, 0.85) 30%, rgba(10, 10, 15, 0.95) 100%);
      z-index: 10;
    }

    /* Detail panel */
    #detail-panel {
      max-height: 60vh;
      overflow-y: auto;
      padding: 0 8px 16px;
      animation: fadeIn 0.4s ease;
    }

    #detail-panel:empty {
      display: none;
    }

    #detail-panel::-webkit-scrollbar { width: 4px; }
    #detail-panel::-webkit-scrollbar-track { background: transparent; }
    #detail-panel::-webkit-scrollbar-thumb { background: #334155; border-radius: 2px; }

    #detail-content {
      font-size: 0.85rem;
      line-height: 1.6;
      color: #cbd5e1;
    }

    #detail-content h1, #detail-content h2, #detail-content h3 {
      color: #e2e8f0;
      font-size: 0.95rem;
      font-weight: 600;
      margin: 12px 0 6px;
    }

    #detail-content ul, #detail-content ol {
      padding-left: 20px;
      margin: 6px 0;
    }

    #detail-content li {
      margin: 3px 0;
    }

    #detail-content strong {
      color: #e2e8f0;
    }

    #detail-content code {
      background: rgba(99, 102, 241, 0.15);
      padding: 1px 5px;
      border-radius: 4px;
      font-size: 0.8rem;
    }

    #detail-content p {
      margin: 6px 0;
    }

    /* Spoken text display */
    #spoken-text {
      font-size: 0.95rem;
      color: #94a3b8;
      font-style: italic;
      padding: 0 8px 8px;
      min-height: 0;
      transition: opacity 0.3s;
    }

    #spoken-text:empty {
      display: none;
    }

    /* Input */
    #input-row {
      display: flex;
      gap: 10px;
      align-items: center;
    }

    #msg {
      flex: 1;
      padding: 14px 20px;
      border-radius: 16px;
      border: 1px solid #1e293b;
      background: rgba(15, 23, 42, 0.8);
      color: #e2e8f0;
      font-size: 1rem;
      font-family: 'Inter', sans-serif;
      outline: none;
      transition: border-color 0.2s, box-shadow 0.2s;
      backdrop-filter: blur(10px);
    }

    #msg:focus {
      border-color: #6366f1;
      box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15);
    }

    #msg::placeholder {
      color: #475569;
    }

    #send {
      width: 48px;
      height: 48px;
      border-radius: 14px;
      border: none;
      background: #6366f1;
      color: white;
      font-size: 1.2rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: background 0.2s, transform 0.1s;
      flex-shrink: 0;
    }

    #send:hover { background: #4f46e5; }
    #send:active { transform: scale(0.95); }
    #send:disabled { opacity: 0.3; cursor: not-allowed; transform: none; }

    #send-slack {
      width: 48px;
      height: 48px;
      border-radius: 14px;
      border: none;
      background: #4A154B;
      color: white;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: background 0.2s, transform 0.1s;
      flex-shrink: 0;
    }

    #send-slack:hover { background: #611f69; }
    #send-slack:active { transform: scale(0.95); }
    #send-slack:disabled { opacity: 0.3; cursor: not-allowed; transform: none; }

    #send-slack svg {
      width: 20px;
      height: 20px;
      fill: currentColor;
      stroke: none;
    }

    #send svg {
      width: 20px;
      height: 20px;
      fill: none;
      stroke: currentColor;
      stroke-width: 2;
      stroke-linecap: round;
      stroke-linejoin: round;
    }

    /* Animations */
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.5; }
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Settings button */
    #settings-btn {
      background: none;
      border: none;
      font-size: 1.3rem;
      cursor: pointer;
      opacity: 0.4;
      transition: opacity 0.2s;
      padding: 4px 8px;
      filter: grayscale(1) brightness(2);
    }
    #settings-btn:hover { opacity: 0.8; }

    /* Settings page */
    #settings-page {
      position: absolute;
      inset: 0;
      background: rgba(10, 10, 20, 0.97);
      z-index: 50;
      padding: 32px;
      display: none;
      flex-direction: column;
      gap: 24px;
      overflow-y: auto;
    }
    #settings-page.active { display: flex; }

    .settings-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .settings-header h2 {
      font-size: 1.4rem;
      font-weight: 600;
    }
    .settings-close {
      background: none;
      border: none;
      color: #94a3b8;
      font-size: 1.5rem;
      cursor: pointer;
      padding: 4px 8px;
    }
    .settings-close:hover { color: #e2e8f0; }

    .settings-section h3 {
      font-size: 0.9rem;
      font-weight: 500;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 1px;
      margin-bottom: 12px;
    }

    .avatar-options {
      display: flex;
      gap: 16px;
      flex-wrap: wrap;
    }

    .avatar-option {
      background: rgba(30, 41, 59, 0.6);
      border: 2px solid #1e293b;
      border-radius: 16px;
      padding: 20px 28px;
      cursor: pointer;
      transition: all 0.2s;
      color: #e2e8f0;
      text-align: center;
    }
    .avatar-option:hover {
      border-color: #475569;
      background: rgba(30, 41, 59, 0.9);
    }
    .avatar-option.active {
      border-color: #6366f1;
      background: rgba(99, 102, 241, 0.15);
      box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15);
    }
    .avatar-label {
      font-weight: 500;
      font-size: 0.95rem;
    }
  </style>
</head>
<body>
  <div id="avatar-container">
    <video id="simli-video" autoplay playsinline></video>
    <audio id="simli-audio" autoplay></audio>
    <div id="thinking-glow"></div>
    <div id="thinking-overlay">
      <div class="orbit-container">
        <div class="orbit-ring"></div>
        <div class="orbit-ring"></div>
        <div class="orbit-ring"></div>
        <div class="orbit-ring"></div>
        <div class="orbit-center"></div>
      </div>
    </div>

    <div id="top-bar">
    </div>

    <!-- Settings Page -->
    <div id="settings-page">
      <div class="settings-header">
        <h2>Settings</h2>
        <button class="settings-close" onclick="document.getElementById('settings-page').classList.remove('active')">X</button>
      </div>
      <div class="settings-section">
        <h3>Language</h3>
        <div class="avatar-options" id="lang-options">
          <!-- Populated dynamically from config -->
        </div>
      </div>
      <div class="settings-section">
        <h3>Avatar</h3>
        <div class="avatar-options" id="avatar-options">
          <!-- Populated dynamically from config -->
        </div>
      </div>
    </div>
  </div>

  <div id="bottom-bar">
    <div id="spoken-text"></div>
    <div id="detail-panel"><div id="detail-content"></div></div>
    <div id="input-row">
      <input id="msg" type="text" placeholder="Ask me anything..." autocomplete="off" />
      <button id="send">
        <svg viewBox="0 0 24 24"><path d="M22 2L11 13"/><path d="M22 2L15 22L11 13L2 9L22 2Z"/></svg>
      </button>
      <button id="send-slack" title="Send to Slack DM" style="display:none;">
        <svg viewBox="0 0 24 24"><path d="M14.5 2a2.5 2.5 0 0 0 0 5H17V4.5A2.5 2.5 0 0 0 14.5 2z"/><path d="M7 7h5v5H7z"/><path d="M4.5 7A2.5 2.5 0 0 0 2 9.5A2.5 2.5 0 0 0 4.5 12H7V7z"/><path d="M7 14.5A2.5 2.5 0 0 0 9.5 17V14.5z"/><path d="M12 12h5v5h-5z"/><path d="M9.5 22a2.5 2.5 0 0 0 0-5H7v2.5A2.5 2.5 0 0 0 9.5 22z"/><path d="M17 12h2.5a2.5 2.5 0 0 0 0-5H17z"/><path d="M19.5 17a2.5 2.5 0 0 0-2.5-2.5h-5V17a2.5 2.5 0 0 0 5 0z"/></svg>
      </button>
    </div>
    <div id="bottom-status-bar">
      <div id="identity">
        <div class="dot" id="statusDot"></div>
        <span class="name" id="app-name">Avatar Assistant</span>
      </div>
      <div id="status">Ready</div>
      <button id="settings-btn" title="Settings" onclick="document.getElementById('settings-page').classList.toggle('active')">
        &#x2699;
      </button>
    </div>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <script type="module" src="./src/client/app.ts"></script>
</body>
</html>
```

### package.json

```json
{
  "name": "openclaw-avatar",
  "version": "1.0.0",
  "description": "Interactive AI avatar frontend for OpenClaw",
  "type": "module",
  "main": "dist/server.js",
  "bin": {
    "openclaw-avatar": "dist/cli.js"
  },
  "scripts": {
    "build": "tsc && vite build",
    "build:server": "tsc",
    "start": "node dist/server.js",
    "dev": "tsx src/server.ts",
    "dev:client": "vite",
    "typecheck": "tsc --noEmit",
    "prepublishOnly": "npm run build"
  },
  "keywords": [
    "openclaw",
    "avatar",
    "ai",
    "simli",
    "elevenlabs",
    "tts",
    "voice"
  ],
  "author": "Johannes Berggren",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/Johannes-Berggren/openclaw-avatar.git"
  },
  "homepage": "https://github.com/Johannes-Berggren/openclaw-avatar#readme",
  "bugs": {
    "url": "https://github.com/Johannes-Berggren/openclaw-avatar/issues"
  },
  "dependencies": {
    "dotenv": "^16.4.0",
    "express": "^5.2.1",
    "simli-client": "latest",
    "ws": "^8.19.0"
  },
  "optionalDependencies": {
    "@elgato-stream-deck/node": "^7.5.2",
    "canvas": "^3.2.1"
  },
  "devDependencies": {
    "@types/express": "^5.0.0",
    "@types/node": "^22.0.0",
    "@types/ws": "^8.5.0",
    "tsx": "^4.0.0",
    "typescript": "^5.7.0",
    "vite": "^5"
  },
  "files": [
    "dist",
    "public",
    "SKILL.md",
    "avatar.config.example.json",
    ".env.example"
  ],
  "engines": {
    "node": ">=18"
  }
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node
/**
 * OpenClaw Avatar CLI
 *
 * Usage: openclaw-avatar [options]
 */

import { loadConfig } from './config/index.js';

// Simple CLI - just starts the server
async function main(): Promise<void> {
  const args = process.argv.slice(2);

  if (args.includes('--help') || args.includes('-h')) {
    console.log(`
OpenClaw Avatar - Interactive AI avatar frontend

Usage: openclaw-avatar [options]

Options:
  --help, -h     Show this help message
  --version, -v  Show version number

Configuration:
  - Copy .env.example to .env and add your API keys
  - Optionally copy avatar.config.example.json to avatar.config.json

For more information, see: https://github.com/openclaw/avatar
`);
    process.exit(0);
  }

  if (args.includes('--version') || args.includes('-v')) {
    // Read version from package.json
    const pkg = await import('../package.json', { assert: { type: 'json' } });
    console.log(pkg.default.version);
    process.exit(0);
  }

  // Validate config before starting
  try {
    loadConfig();
  } catch (err) {
    console.error('Configuration error:', (err as Error).message);
    console.error('\nMake sure you have:');
    console.error('  1. Copied .env.example to .env');
    console.error('  2. Added your SIMLI_API_KEY and ELEVENLABS_API_KEY');
    process.exit(1);
  }

  // Import and run the server
  await import('./server.js');
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
```

### src/client/app.ts

```typescript
/**
 * OpenClaw Avatar - Client Application
 *
 * Handles the browser-side avatar rendering, speech recognition,
 * and user interaction.
 */

import { SimliClient } from 'simli-client';

// Types
interface ClientConfig {
  app: {
    name: string;
    port: number;
  };
  avatars: Array<{
    id: string;
    name: string;
    faceId: string;
    voiceId: string;
    default?: boolean;
    zoom?: number;
    top?: number;
  }>;
  languages: Array<{
    code: string;
    name: string;
    flag?: string;
    default?: boolean;
  }>;
  fillers: {
    [lang: string]: {
      [category: string]: string[];
    };
  };
  simliApiKey: string;
}

interface ChatResponse {
  spoken: string;
  detail: string | null;
}

declare global {
  interface Window {
    avatarLang: string;
    marked: {
      parse(text: string): string;
    };
    SpeechRecognition: typeof SpeechRecognition;
    webkitSpeechRecognition: typeof SpeechRecognition;
  }
}

// DOM elements
const statusEl = document.getElementById('status') as HTMLElement;
const statusDot = document.getElementById('statusDot') as HTMLElement;
const msgEl = document.getElementById('msg') as HTMLInputElement;
const sendBtn = document.getElementById('send') as HTMLButtonElement;
const videoEl = document.getElementById('simli-video') as HTMLVideoElement;
const audioEl = document.getElementById('simli-audio') as HTMLAudioElement;
const spokenTextEl = document.getElementById('spoken-text') as HTMLElement;
const detailContentEl = document.getElementById('detail-content') as HTMLElement;
const thinkingOverlay = document.getElementById('thinking-overlay') as HTMLElement;
const thinkingGlow = document.getElementById('thinking-glow') as HTMLElement;
const sendSlackBtn = document.getElementById('send-slack') as HTMLButtonElement;
const settingsPage = document.getElementById('settings-page') as HTMLElement;
const langOptions = document.getElementById('lang-options') as HTMLElement;
const avatarOptions = document.getElementById('avatar-options') as HTMLElement;
const appNameEl = document.getElementById('app-name') as HTMLElement;

// State
let simli: SimliClient | null = null;
let audioUnlocked = false;
let clientConfig: ClientConfig | null = null;
let currentFaceId: string = '';
let currentVoiceId: string = '';

function setStatus(text: string, state: 'ready' | 'thinking' | 'speaking' = 'ready'): void {
  statusEl.textContent = text;
  statusDot.className = 'dot';
  if (state === 'thinking') statusDot.classList.add('thinking');
  if (state === 'speaking') statusDot.classList.add('speaking');

  if (state === 'thinking') {
    thinkingOverlay.classList.add('active');
    thinkingGlow.classList.add('active');
  } else {
    thinkingOverlay.classList.remove('active');
    thinkingGlow.classList.remove('active');
  }
}

// --- Load configuration ---

async function loadClientConfig(): Promise<ClientConfig> {
  const res = await fetch('/api/client-config');
  if (!res.ok) throw new Error('Failed to load config');
  return res.json();
}

// --- Ask Avatar ---

async function askAvatar(message: string): Promise<ChatResponse> {
  const res = await fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, lang: window.avatarLang || 'en-US' }),
  });
  if (!res.ok) throw new Error(`Chat error: ${res.status}`);
  return res.json();
}

// --- Audio unlock ---

async function unlockAudio(): Promise<void> {
  if (audioUnlocked) return;
  try {
    const ctx = new AudioContext();
    await ctx.resume();
    ctx.close();
    audioEl.muted = false;
    await audioEl.play().catch(() => {});
    audioUnlocked = true;
  } catch {
    // Ignore
  }
}

// --- Simli ---

async function initSimli(): Promise<void> {
  if (!clientConfig) throw new Error('Config not loaded');

  simli = new SimliClient();

  simli.Initialize({
    apiKey: clientConfig.simliApiKey,
    faceID: currentFaceId,
    handleSilence: true,
    maxSessionLength: 3600,
    maxIdleTime: 600,
    videoRef: videoEl,
    audioRef: audioEl,
    enableConsoleLogs: false,
  });

  simli.on('connected', () => console.log('Simli connected'));

  setStatus('Starting...', 'thinking');
  await simli.start();
  setStatus('Ready', 'ready');
}

// --- TTS ---

async function fetchTTSAudio(text: string): Promise<Uint8Array> {
  const res = await fetch('/api/tts', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      text,
      lang: window.avatarLang || 'en-US',
      voiceId: currentVoiceId,
    }),
  });
  if (!res.ok) throw new Error(`TTS error: ${res.status}`);
  return new Uint8Array(await res.arrayBuffer());
}

function sendAudioToSimli(pcm16Data: Uint8Array): void {
  if (!simli) return;
  const CHUNK = 4096;
  for (let i = 0; i < pcm16Data.length; i += CHUNK) {
    simli.sendAudioData(pcm16Data.slice(i, i + CHUNK));
  }
}

// --- Fillers ---

function pickFiller(text: string): string {
  if (!clientConfig) return 'One moment...';

  const t = text.toLowerCase();
  let key = 'default';

  if (t.includes('email') || t.includes('inbox')) key = 'email';
  else if (t.includes('calendar') || t.includes('schedule') || t.includes('meeting')) {
    key = t.includes('pipeline') ? 'pipeline' : t.includes('meeting') ? 'meetings' : 'calendar';
  } else if (t.includes('hubspot')) key = 'hubspot';
  else if (t.includes('notion')) key = 'notion';
  else if (t.includes('slack') || t.includes('message') || t.includes('mention')) key = 'slack';
  else if (t.includes('customer') || t.includes('health score')) key = 'customers';
  else if (t.includes('pipeline') || t.includes('deal')) key = 'pipeline';
  else if (t.includes('briefing') || t.includes('brief')) key = 'brief';
  else if (t.includes('follow-up') || t.includes('followup') || t.includes('overdue')) key = 'followups';
  else if (t.includes('churn') || t.includes('at risk')) key = 'churn';
  else if (t.includes('prep')) key = 'prep';

  const lang = window.avatarLang || 'en-US';
  const fillers = clientConfig.fillers[lang] || clientConfig.fillers['en-US'] || {};
  const arr = fillers[key] || fillers['default'] || ['One moment...'];
  return arr[Math.floor(Math.random() * arr.length)];
}

// --- Main flow ---

async function handleSend(): Promise<void> {
  const text = msgEl.value.trim();
  console.log('handleSend called, text:', text, 'sendBtn.disabled:', sendBtn.disabled);
  setStatus(`Sending: "${text.substring(0, 20)}..."`, 'thinking');
  if (!text) return;

  msgEl.value = '';
  sendBtn.disabled = true;
  detailContentEl.innerHTML = '';
  setStatus('Thinking...', 'thinking');

  try {
    setStatus('Thinking...', 'thinking');

    const filler = pickFiller(text);

    const fillerPromise = fetchTTSAudio(filler)
      .then((pcm) => {
        sendAudioToSimli(pcm);
        return (pcm.length / 2 / 16000) * 1000;
      })
      .catch((e) => {
        console.warn('Filler TTS failed:', e);
        return 0;
      });

    const responsePromise = askAvatar(text);

    const fillerDuration = await fillerPromise;
    const [{ spoken, detail }] = await Promise.all([
      responsePromise,
      new Promise((r) => setTimeout(r, fillerDuration + 300)),
    ]);

    setStatus('Working...', 'thinking');

    if (detail) {
      detailContentEl.innerHTML = window.marked.parse(detail);
      sendSlackBtn.style.display = 'flex';
      sendSlackBtn.dataset.text = detail;
    } else {
      sendSlackBtn.style.display = 'none';
    }

    const spokenText = spoken || 'Here you go.';
    setStatus('Speaking...', 'speaking');
    const pcmData = await fetchTTSAudio(spokenText);
    sendAudioToSimli(pcmData);

    const durationMs = (pcmData.length / 2 / 16000) * 1000;
    setTimeout(() => {
      setStatus('Ready', 'ready');
      fetch('/api/speaking-done', { method: 'POST' }).catch(() => {});
    }, durationMs + 500);
  } catch (err) {
    console.error(err);
    setStatus('Error', 'ready');
    spokenTextEl.textContent = `Error: ${(err as Error).message}`;
  } finally {
    sendBtn.disabled = false;
    msgEl.focus();
  }
}

sendBtn.addEventListener('click', handleSend);

sendSlackBtn.addEventListener('click', async () => {
  const text = sendSlackBtn.dataset.text;
  if (!text) return;
  sendSlackBtn.disabled = true;
  try {
    await fetch('/api/send-slack', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    });
    sendSlackBtn.style.background = '#10b981';
    setTimeout(() => {
      sendSlackBtn.style.background = '';
      sendSlackBtn.disabled = false;
    }, 2000);
  } catch (e) {
    console.error('Slack send failed:', e);
    sendSlackBtn.disabled = false;
  }
});

msgEl.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') handleSend();
});

// --- Stream Deck events ---

function initStreamDeckEvents(): void {
  const evtSource = new EventSource('/api/streamdeck-events');

  evtSource.onmessage = (event) => {
    const data = JSON.parse(event.data);
    console.log('Stream Deck event:', data);

    if (data.action === 'query' && data.prompt) {
      console.log('Stream Deck query received:', data.prompt);
      msgEl.value = data.prompt;
      sendBtn.disabled = false;
      handleSend().catch((e) => console.error('Stream Deck handleSend error:', e));
    }

    if (data.action === 'push_to_talk') {
      startListening();
    }

    if (data.action === 'stop') {
      stopListening();
    }

    if (data.action === 'send_slack') {
      sendSlackBtn.click();
    }

    if (data.action === 'clear') {
      detailContentEl.innerHTML = '';
      sendSlackBtn.style.display = 'none';
    }

    if (data.action === 'send_email') {
      const text = sendSlackBtn.dataset.text;
      if (text) {
        fetch('/api/send-email', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text }),
        }).catch((e) => console.error('Email send failed:', e));
      }
    }

    if (data.action === 'interrupt') {
      if (simli) simli.ClearBuffer();
      setStatus('Ready', 'ready');
      fetch('/api/speaking-done', { method: 'POST' }).catch(() => {});
    }

    if (data.action === 'speak' && data.text) {
      (async () => {
        try {
          setStatus('Speaking...', 'speaking');
          const pcm = await fetchTTSAudio(data.text);
          sendAudioToSimli(pcm);
          setTimeout(() => {
            setStatus('Ready', 'ready');
            fetch('/api/speaking-done', { method: 'POST' }).catch(() => {});
          }, 3000);
        } catch (e) {
          console.error('Speak error:', e);
          setStatus('Ready', 'ready');
        }
      })();
    }

    if (data.action === 'mute') {
      audioEl.muted = true;
    }

    if (data.action === 'unmute') {
      audioEl.muted = false;
    }
  };

  evtSource.onerror = () => {
    console.log('Stream Deck SSE reconnecting...');
  };
}

// --- Audio unlock on first user interaction ---

function unlockOnGesture(): void {
  unlockAudio();
  document.removeEventListener('click', unlockOnGesture);
  document.removeEventListener('keydown', unlockOnGesture);
}
document.addEventListener('click', unlockOnGesture);
document.addEventListener('keydown', unlockOnGesture);

// --- Speech Recognition ---

let recognition: SpeechRecognition | null = null;
let isListening = false;

function startListening(): void {
  if (isListening) return;

  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    console.error('Speech recognition not supported');
    setStatus('Speech not supported', 'ready');
    return;
  }

  recognition = new SpeechRecognition();
  recognition.lang = window.avatarLang || 'en-US';
  recognition.interimResults = true;
  recognition.continuous = true;
  recognition.maxAlternatives = 1;

  isListening = true;
  setStatus('Listening...', 'speaking');
  msgEl.placeholder = 'Listening...';
  msgEl.value = '';

  let finalTranscript = '';
  let silenceTimer: ReturnType<typeof setTimeout> | null = null;

  recognition.onresult = (event) => {
    let interim = '';
    finalTranscript = '';

    for (let i = 0; i < event.results.length; i++) {
      if (event.results[i].isFinal) {
        finalTranscript += event.results[i][0].transcript;
      } else {
        interim += event.results[i][0].transcript;
      }
    }

    msgEl.value = finalTranscript + interim;

    if (silenceTimer) clearTimeout(silenceTimer);
    silenceTimer = setTimeout(() => {
      if (finalTranscript.trim()) {
        stopListening();
        msgEl.value = finalTranscript.trim();
        handleSend();
      }
    }, 2000);
  };

  recognition.onerror = (event) => {
    console.error('Speech error:', event.error);
    stopListening();
  };

  recognition.onend = () => {
    if (isListening) {
      if (finalTranscript.trim()) {
        isListening = false;
        msgEl.value = finalTranscript.trim();
        msgEl.placeholder = 'Ask me anything...';
        setStatus('Ready', 'ready');
        handleSend();
      } else {
        stopListening();
      }
    }
  };

  recognition.start();
}

function stopListening(): void {
  if (recognition) {
    isListening = false;
    try {
      recognition.stop();
    } catch {
      // Ignore
    }
    recognition = null;
  }
  msgEl.placeholder = 'Ask me anything...';
  setStatus('Ready', 'ready');
}

// --- Dynamic UI rendering ---

function renderLanguageOptions(): void {
  if (!clientConfig) return;
  langOptions.innerHTML = '';

  for (const lang of clientConfig.languages) {
    const btn = document.createElement('button');
    btn.className = 'avatar-option';
    btn.dataset.lang = lang.code;
    if (lang.code === window.avatarLang) {
      btn.classList.add('active');
    }

    const flag = lang.flag ? getFlagEmoji(lang.flag) : '';
    btn.innerHTML = `<div class="avatar-label">${flag} ${lang.name}</div>`;
    langOptions.appendChild(btn);
  }
}

function renderAvatarOptions(): void {
  if (!clientConfig) return;
  avatarOptions.innerHTML = '';

  for (const avatar of clientConfig.avatars) {
    const btn = document.createElement('button');
    btn.className = 'avatar-option';
    btn.dataset.faceId = avatar.faceId;
    btn.dataset.voiceId = avatar.voiceId;
    if (avatar.zoom) btn.dataset.zoom = String(avatar.zoom);
    if (avatar.top) btn.dataset.top = String(avatar.top);

    if (avatar.faceId === currentFaceId) {
      btn.classList.add('active');
    }

    btn.innerHTML = `<div class="avatar-label">${avatar.name}</div>`;
    avatarOptions.appendChild(btn);
  }
}

function getFlagEmoji(countryCode: string): string {
  const flags: Record<string, string> = {
    gb: '\u{1F1EC}\u{1F1E7}',
    us: '\u{1F1FA}\u{1F1F8}',
    no: '\u{1F1F3}\u{1F1F4}',
    de: '\u{1F1E9}\u{1F1EA}',
    fr: '\u{1F1EB}\u{1F1F7}',
    es: '\u{1F1EA}\u{1F1F8}',
    it: '\u{1F1EE}\u{1F1F9}',
    jp: '\u{1F1EF}\u{1F1F5}',
    cn: '\u{1F1E8}\u{1F1F3}',
  };
  return flags[countryCode.toLowerCase()] || '';
}

// --- Settings: Language selection ---

langOptions.addEventListener('click', (e) => {
  const btn = (e.target as HTMLElement).closest('.avatar-option') as HTMLElement | null;
  if (!btn) return;
  const lang = btn.dataset.lang;
  if (!lang) return;

  document.querySelectorAll('#lang-options .avatar-option').forEach((b) => b.classList.remove('active'));
  btn.classList.add('active');

  window.avatarLang = lang;
  localStorage.setItem('avatar-lang', lang);

  if (recognition) {
    try {
      recognition.stop();
    } catch {
      // Ignore
    }
  }
});

// --- Settings: Avatar selection ---

avatarOptions.addEventListener('click', async (e) => {
  const btn = (e.target as HTMLElement).closest('.avatar-option') as HTMLElement | null;
  if (!btn) return;
  const faceId = btn.dataset.faceId;
  const voiceId = btn.dataset.voiceId;
  if (!faceId) return;

  document.querySelectorAll('#avatar-options .avatar-option').forEach((b) => b.classList.remove('active'));
  btn.classList.add('active');

  localStorage.setItem('avatar-faceId', faceId);
  if (voiceId) localStorage.setItem('avatar-voiceId', voiceId);

  const zoom = btn.dataset.zoom || '120';
  const top = btn.dataset.top || '-10';
  videoEl.style.height = zoom + '%';
  videoEl.style.top = top + '%';

  settingsPage.classList.remove('active');

  setStatus('Switching avatar...', 'thinking');
  try {
    if (simli) simli.close();
  } catch (e) {
    console.warn('Simli close error:', e);
  }

  currentFaceId = faceId;
  currentVoiceId = voiceId || currentVoiceId;
  await initSimli();
});

// --- Boot ---

async function boot(): Promise<void> {
  try {
    // Load config
    clientConfig = await loadClientConfig();

    // Update app name
    if (appNameEl) {
      appNameEl.textContent = clientConfig.app.name;
    }
    document.title = clientConfig.app.name;

    // Restore saved language or use default
    const savedLang = localStorage.getItem('avatar-lang');
    const defaultLang = clientConfig.languages.find((l) => l.default)?.code || clientConfig.languages[0]?.code || 'en-US';
    window.avatarLang = savedLang || defaultLang;

    // Restore saved avatar or use default
    const savedFaceId = localStorage.getItem('avatar-faceId');
    const savedVoiceId = localStorage.getItem('avatar-voiceId');
    const defaultAvatar = clientConfig.avatars.find((a) => a.default) || clientConfig.avatars[0];

    currentFaceId = savedFaceId || defaultAvatar?.faceId || '';
    currentVoiceId = savedVoiceId || defaultAvatar?.voiceId || '';

    // Apply saved zoom/position
    if (savedFaceId) {
      const avatar = clientConfig.avatars.find((a) => a.faceId === savedFaceId);
      if (avatar) {
        videoEl.style.height = (avatar.zoom || 120) + '%';
        videoEl.style.top = (avatar.top || -10) + '%';
      }
    }

    // Render dynamic UI
    renderLanguageOptions();
    renderAvatarOptions();

    // Start SSE for Stream Deck events
    initStreamDeckEvents();

    // Initialize Simli
    await initSimli();
  } catch (err) {
    console.error('Boot error:', err);
    setStatus(`Error: ${(err as Error).message}`, 'ready');
  }
}

boot();
```

### src/config/defaults.ts

```typescript
/**
 * Default configuration values for OpenClaw Avatar
 */

import type { Config, FillerConfig, StreamDeckColors, StreamDeckButtonPrompt } from './schema.js';

export const DEFAULT_FILLERS: FillerConfig = {
  'en-US': {
    email: ['Let me check your inbox.', 'Checking your emails now.', "Let me see what's come in."],
    calendar: ['Let me pull up your calendar.', 'Checking your schedule.', "Let me see what's coming up."],
    hubspot: ['Let me check HubSpot for you.', 'Pulling up HubSpot now.', "Let me see what's happening in HubSpot."],
    notion: ['Let me check Notion.', 'Looking through Notion now.', "Let me see what's been updated."],
    slack: ['Let me check Slack.', 'Checking your messages now.', "Let me see if there's anything important."],
    customers: ['Let me pull up your customer list.', 'Checking customer health now.', 'Let me see how your customers are doing.'],
    meetings: ['Let me check your meetings.', "Pulling up today's schedule.", 'Let me see what meetings you have.'],
    pipeline: ['Let me check the pipeline.', 'Pulling up the deals now.', 'Let me see where things stand.'],
    brief: ['Let me pull together your briefing.', 'Getting your morning brief ready.', 'Let me check everything for you.'],
    followups: ['Let me check your follow-ups.', "Checking what's due today.", 'Let me see who needs attention.'],
    churn: ['Let me check for churn risks.', 'Looking at customer health now.', "Let me see who's at risk."],
    prep: ['Let me prep you for your next meeting.', 'Pulling up meeting details now.', 'Let me get you ready.'],
    default: ['Let me check that for you.', 'One moment, let me look into that.', 'On it, give me a second.', 'Good question, let me find out.', 'Hmm, let me check.'],
  },
  'nb-NO': {
    email: ['La meg sjekke innboksen din.', 'Sjekker e-postene dine nå.', 'La meg se hva som har kommet inn.'],
    calendar: ['La meg sjekke kalenderen din.', 'Sjekker timeplanen din.', 'La meg se hva som kommer.'],
    hubspot: ['La meg sjekke HubSpot.', 'Henter opp HubSpot nå.', 'La meg se hva som skjer i HubSpot.'],
    notion: ['La meg sjekke Notion.', 'Ser gjennom Notion nå.', 'La meg se hva som er oppdatert.'],
    slack: ['La meg sjekke Slack.', 'Sjekker meldingene dine nå.', 'La meg se om det er noe viktig.'],
    customers: ['La meg hente kundelisten din.', 'Sjekker kundehelse nå.', 'La meg se hvordan det går med kundene dine.'],
    meetings: ['La meg sjekke møtene dine.', 'Henter dagens plan.', 'La meg se hvilke møter du har.'],
    pipeline: ['La meg sjekke pipelinen.', 'Henter opp avtalene nå.', 'La meg se hvor ting står.'],
    brief: ['La meg sette sammen briefingen din.', 'Gjør klar morgenbriefingen.', 'La meg sjekke alt for deg.'],
    followups: ['La meg sjekke oppfølgingene dine.', 'Sjekker hva som er på gang i dag.', 'La meg se hvem som trenger oppmerksomhet.'],
    churn: ['La meg sjekke churn-risiko.', 'Ser på kundehelsen nå.', 'La meg se hvem som er i faresonen.'],
    prep: ['La meg forberede deg til neste møte.', 'Henter møtedetaljer nå.', 'La meg gjøre deg klar.'],
    default: ['La meg sjekke det for deg.', 'Et øyeblikk, la meg se.', 'Jeg er på saken.', 'Godt spørsmål, la meg finne ut av det.', 'Hmm, la meg sjekke.'],
  },
};

export const DEFAULT_STREAMDECK_COLORS: StreamDeckColors = {
  blue: '#2563eb',
  green: '#059669',
  orange: '#d97706',
  teal: '#0d9488',
  purple: '#7c3aed',
  indigo: '#4f46e5',
  slate: '#475569',
  red: '#dc2626',
  slack: '#4A154B',
  dark: '#1e1e2e',
};

export const DEFAULT_BUTTON_PROMPTS: StreamDeckButtonPrompt = {
  check_email: 'Check my unread emails from today and summarize what needs attention.',
  check_calendar: "What's on my calendar today and tomorrow?",
  check_hubspot: 'Give me a quick overview of my HubSpot — any at-risk customers or active deals I should know about?',
  search_notion: "What's been updated in Notion in the last 2 days that's relevant to me?",
  check_slack: 'Check if there are any important Slack messages or mentions I should know about.',
  customer_health: 'Show me my customers sorted by health score, focusing on the ones that need attention.',
  todays_meetings: 'What meetings do I have today? Help me prep for the next one.',
  deal_pipeline: "What's the current deal pipeline looking like? Any deals close to closing?",
  morning_brief: "Give me a full morning briefing: unread emails, today's calendar, any important Slack messages, and customer updates. Hit all the highlights.",
  followups: "What customer follow-ups are due today or overdue? Check HubSpot for any tasks, scheduled emails, or customers I haven't contacted recently.",
  churn_risk: 'Which of my customers are at risk of churning? Look at engagement, recent activity, and any red flags in HubSpot.',
  prep_meeting: "Help me prep for my next upcoming meeting. Who's attending, what's the context, and what should I know going in?",
};

export const DEFAULT_CONFIG: Omit<Config, 'secrets'> = {
  app: {
    name: 'Avatar Assistant',
    port: 5173,
  },
  openclaw: {
    gatewayUrl: 'ws://127.0.0.1:18789',
  },
  avatars: [
    {
      id: 'default',
      name: 'Assistant',
      faceId: 'tmp_s-c5f82c46-7e9e-4eb7-95fd-8c994cca496f',
      voiceId: '21m00Tcm4TlvDq8ikWAM',
      default: true,
    },
  ],
  languages: [
    {
      code: 'en-US',
      name: 'English',
      flag: 'gb',
      default: true,
    },
  ],
  fillers: DEFAULT_FILLERS,
  integrations: {
    slack: {
      enabled: false,
    },
    email: {
      enabled: false,
    },
    streamDeck: {
      enabled: false,
      colors: DEFAULT_STREAMDECK_COLORS,
      buttonPrompts: DEFAULT_BUTTON_PROMPTS,
    },
  },
};
```

### src/config/index.ts

```typescript
/**
 * Configuration loader for OpenClaw Avatar
 *
 * Loads configuration from:
 * 1. Environment variables (.env) for secrets
 * 2. avatar.config.json for user configuration
 * 3. Default values for anything not specified
 */

import { readFileSync, existsSync } from 'fs';
import { resolve } from 'path';
import type { Config, ClientConfig } from './schema.js';
import { validateConfig } from './schema.js';
import { DEFAULT_CONFIG, DEFAULT_FILLERS, DEFAULT_STREAMDECK_COLORS, DEFAULT_BUTTON_PROMPTS } from './defaults.js';

// Load dotenv if available
try {
  const dotenv = await import('dotenv');
  dotenv.config();
} catch {
  // dotenv not installed, use process.env directly
}

function loadConfigFile(configPath: string): Partial<Config> {
  if (!existsSync(configPath)) {
    return {};
  }

  try {
    const content = readFileSync(configPath, 'utf8');
    return JSON.parse(content);
  } catch (err) {
    console.warn(`Warning: Failed to parse ${configPath}:`, (err as Error).message);
    return {};
  }
}

function deepMerge<T extends Record<string, unknown>>(target: T, source: Partial<T>): T {
  const result = { ...target };

  for (const key of Object.keys(source) as Array<keyof T>) {
    const sourceValue = source[key];
    const targetValue = target[key];

    if (sourceValue !== undefined) {
      if (
        typeof sourceValue === 'object' &&
        sourceValue !== null &&
        !Array.isArray(sourceValue) &&
        typeof targetValue === 'object' &&
        targetValue !== null &&
        !Array.isArray(targetValue)
      ) {
        result[key] = deepMerge(
          targetValue as Record<string, unknown>,
          sourceValue as Record<string, unknown>
        ) as T[keyof T];
      } else {
        result[key] = sourceValue as T[keyof T];
      }
    }
  }

  return result;
}

export function loadConfig(configPath?: string): Config {
  // Determine config file path
  const configFilePath = configPath || resolve(process.cwd(), 'avatar.config.json');

  // Load user config file
  const userConfig = loadConfigFile(configFilePath);

  // Build secrets from environment variables
  const secrets = {
    simliApiKey: process.env.SIMLI_API_KEY || '',
    elevenLabsApiKey: process.env.ELEVENLABS_API_KEY || '',
    elevenLabsVoiceId: process.env.ELEVENLABS_VOICE_ID,
    slackBotToken: process.env.SLACK_BOT_TOKEN,
    openclawToken: process.env.OPENCLAW_TOKEN,
  };

  // Merge configs: defaults <- user config <- secrets
  const config: Config = {
    ...deepMerge(DEFAULT_CONFIG, userConfig as Partial<typeof DEFAULT_CONFIG>),
    secrets,
  };

  // Apply default fillers if not provided
  if (!userConfig.fillers) {
    config.fillers = DEFAULT_FILLERS;
  }

  // Apply default StreamDeck colors and prompts
  if (config.integrations.streamDeck.enabled) {
    config.integrations.streamDeck.colors = {
      ...DEFAULT_STREAMDECK_COLORS,
      ...config.integrations.streamDeck.colors,
    };
    config.integrations.streamDeck.buttonPrompts = {
      ...DEFAULT_BUTTON_PROMPTS,
      ...config.integrations.streamDeck.buttonPrompts,
    };
  }

  // Validate configuration
  validateConfig(config);

  return config;
}

/**
 * Get configuration safe to send to the client (no secrets)
 */
export function getClientConfig(config: Config): ClientConfig {
  return {
    app: config.app,
    avatars: config.avatars,
    languages: config.languages,
    fillers: config.fillers,
    simliApiKey: config.secrets.simliApiKey,
  };
}

// Export types
export * from './schema.js';
export { DEFAULT_CONFIG, DEFAULT_FILLERS, DEFAULT_STREAMDECK_COLORS, DEFAULT_BUTTON_PROMPTS } from './defaults.js';
```

### src/config/schema.ts

```typescript
/**
 * Configuration schema and types for OpenClaw Avatar
 */

export interface AvatarConfig {
  id: string;
  name: string;
  faceId: string;
  voiceId: string;
  default?: boolean;
  zoom?: number;
  top?: number;
}

export interface LanguageConfig {
  code: string;
  name: string;
  flag: string;
  default?: boolean;
}

export interface FillerConfig {
  [language: string]: {
    [category: string]: string[];
  };
}

export interface StreamDeckColors {
  blue: string;
  green: string;
  orange: string;
  teal: string;
  purple: string;
  indigo: string;
  slate: string;
  red: string;
  slack: string;
  dark: string;
}

export interface StreamDeckButtonPrompt {
  [action: string]: string;
}

export interface SlackIntegrationConfig {
  enabled: boolean;
  dmTargets?: string[];
  alertChannel?: string;
}

export interface EmailIntegrationConfig {
  enabled: boolean;
  recipient?: string;
}

export interface StreamDeckIntegrationConfig {
  enabled: boolean;
  colors?: Partial<StreamDeckColors>;
  buttonPrompts?: StreamDeckButtonPrompt;
}

export interface IntegrationsConfig {
  slack: SlackIntegrationConfig;
  email: EmailIntegrationConfig;
  streamDeck: StreamDeckIntegrationConfig;
}

export interface AppConfig {
  name: string;
  port: number;
}

export interface OpenClawConfig {
  gatewayUrl: string;
}

export interface SecretsConfig {
  simliApiKey: string;
  elevenLabsApiKey: string;
  elevenLabsVoiceId?: string;
  slackBotToken?: string;
  openclawToken?: string;
}

export interface Config {
  app: AppConfig;
  openclaw: OpenClawConfig;
  avatars: AvatarConfig[];
  languages: LanguageConfig[];
  fillers: FillerConfig;
  integrations: IntegrationsConfig;
  secrets: SecretsConfig;
}

export interface ClientConfig {
  app: AppConfig;
  avatars: AvatarConfig[];
  languages: LanguageConfig[];
  fillers: FillerConfig;
  simliApiKey: string;
}

/**
 * Validate that required configuration values are present
 */
export function validateConfig(config: Config): void {
  const errors: string[] = [];

  // Required secrets
  if (!config.secrets.simliApiKey) {
    errors.push('SIMLI_API_KEY environment variable is required');
  }
  if (!config.secrets.elevenLabsApiKey) {
    errors.push('ELEVENLABS_API_KEY environment variable is required');
  }

  // Must have at least one avatar
  if (!config.avatars || config.avatars.length === 0) {
    errors.push('At least one avatar must be configured');
  }

  // Must have at least one language
  if (!config.languages || config.languages.length === 0) {
    errors.push('At least one language must be configured');
  }

  // Validate avatars have required fields
  config.avatars?.forEach((avatar, i) => {
    if (!avatar.id) errors.push(`Avatar ${i}: id is required`);
    if (!avatar.name) errors.push(`Avatar ${i}: name is required`);
    if (!avatar.faceId) errors.push(`Avatar ${i}: faceId is required`);
    if (!avatar.voiceId) errors.push(`Avatar ${i}: voiceId is required`);
  });

  // Validate languages have required fields
  config.languages?.forEach((lang, i) => {
    if (!lang.code) errors.push(`Language ${i}: code is required`);
    if (!lang.name) errors.push(`Language ${i}: name is required`);
  });

  if (errors.length > 0) {
    throw new Error(`Configuration errors:\n  - ${errors.join('\n  - ')}`);
  }
}
```

### src/server.ts

```typescript
import express, { Request, Response } from 'express';
import type { Server } from 'http';
import { WebSocket } from 'ws';
import crypto from 'crypto';
import { readFileSync, writeFileSync, existsSync } from 'fs';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';
import { loadConfig, getClientConfig, Config, ClientConfig } from './config/index.js';
import { initStreamDeck, BUTTON_PROMPTS, setHasDetail, setLoading, setSpeaking } from './streamdeck.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const isDev = process.env.NODE_ENV !== 'production' && process.argv[1]?.includes('tsx');

// Load configuration
const config: Config = loadConfig();

const PORT = config.app.port;
const GW_URL = config.openclaw.gatewayUrl;

// Generate a stable keypair for device identity
const KEYPAIR_PATH = './device-key.json';

let privateKey: crypto.KeyObject;
let publicKeyRaw: Buffer;
let publicKeyBase64url: string;

function toBase64url(buf: Buffer): string {
  return Buffer.from(buf).toString('base64').replaceAll('+', '-').replaceAll('/', '_').replace(/=+$/g, '');
}

function loadOrCreateKeypair(): void {
  if (existsSync(KEYPAIR_PATH)) {
    const data = JSON.parse(readFileSync(KEYPAIR_PATH, 'utf8'));
    privateKey = crypto.createPrivateKey({
      key: Buffer.from(data.privateDer, 'base64'),
      format: 'der',
      type: 'pkcs8',
    });
    publicKeyRaw = Buffer.from(data.publicRaw, 'base64');
    publicKeyBase64url = toBase64url(publicKeyRaw);
  } else {
    const pair = crypto.generateKeyPairSync('ed25519');
    privateKey = pair.privateKey;
    // Extract raw 32-byte public key from SPKI (last 32 bytes of the DER)
    const spki = pair.publicKey.export({ format: 'der', type: 'spki' });
    publicKeyRaw = spki.subarray(spki.length - 32);
    publicKeyBase64url = toBase64url(publicKeyRaw);
    const privDer = pair.privateKey.export({ format: 'der', type: 'pkcs8' });
    writeFileSync(
      KEYPAIR_PATH,
      JSON.stringify({
        privateDer: privDer.toString('base64'),
        publicRaw: publicKeyRaw.toString('base64'),
      })
    );
  }
}

function signChallenge(nonce: string, signedAt: number): string {
  const deviceId = getDeviceId();
  const token = config.secrets.openclawToken || '';
  const payload = [
    'v2',
    deviceId,
    'webchat',
    'webchat',
    'operator',
    'operator.read,operator.write',
    String(signedAt),
    token,
    nonce,
  ].join('|');
  const sig = crypto.sign(null, Buffer.from(payload), privateKey);
  return toBase64url(sig);
}

function getDeviceId(): string {
  return crypto.createHash('sha256').update(publicKeyRaw).digest('hex');
}

let gwWs: WebSocket | null = null;
let msgId = 1;
let chatResponseResolve: ((value: string) => void) | null = null;
let chatResponseText = '';
let lastDetail: string | null = null;
let lastAlertTs: string | null = null;
let lastAlertChannel: string | null = null;
let isShuttingDown = false;
let gwConnected = false;
let reconnectAttempts = 0;
const MAX_RECONNECT_ATTEMPTS = 10;
const RECONNECT_DELAY_MS = 3000;

function connectGateway(): Promise<void> {
  return new Promise((resolve, reject) => {
    if (isShuttingDown) {
      reject(new Error('Server is shutting down'));
      return;
    }

    gwWs = new WebSocket(GW_URL, { headers: { origin: `http://localhost:${PORT}` } });

    gwWs.on('open', () => {
      console.log('GW WS opened, waiting for challenge...');
    });

    let connected = false;
    let challengeNonce: string | null = null;

    gwWs.on('message', (raw) => {
      const data = JSON.parse(raw.toString());

      // Handle challenge
      if (data.type === 'event' && data.event === 'connect.challenge') {
        challengeNonce = data.payload.nonce;
        console.log('Got challenge, signing and connecting...');

        const now = Date.now();
        const signature = signChallenge(challengeNonce!, now);
        const deviceId = getDeviceId();
        const token = config.secrets.openclawToken || '';

        const id = msgId++;
        gwWs!.send(
          JSON.stringify({
            type: 'req',
            id: String(id),
            method: 'connect',
            params: {
              minProtocol: 3,
              maxProtocol: 3,
              client: {
                id: 'webchat',
                version: '1.0.0',
                platform: 'macos',
                mode: 'webchat',
              },
              role: 'operator',
              scopes: ['operator.read', 'operator.write'],
              caps: [],
              commands: [],
              permissions: {},
              auth: { token },
              locale: 'en-US',
              userAgent: `${config.app.name}/1.0`,
              device: {
                id: deviceId,
                publicKey: publicKeyBase64url,
                signature: signature,
                signedAt: now,
                nonce: challengeNonce,
              },
            },
          })
        );
        return;
      }

      // Log all responses
      if (data.type === 'res') {
        console.log('GW response:', JSON.stringify(data).substring(0, 300));
      }

      // Connect response
      if (data.type === 'res' && !connected) {
        if (data.ok) {
          connected = true;
          gwConnected = true;
          reconnectAttempts = 0;
          console.log('Gateway connected!', data.payload?.auth ? '(got device token)' : '');
          resolve();
        } else {
          console.error('Connect failed:', data.error);
          reject(new Error(data.error?.message || 'Connect failed'));
        }
        return;
      }

      // Log all events for debugging
      if (data.type === 'event') {
        console.log('Event:', data.event, JSON.stringify(data.payload || {}).substring(0, 200));
      }

      // Collect text from agent streaming events (avatar session only)
      if (data.type === 'event' && data.event === 'agent') {
        const p = data.payload || {};

        // Streaming text from assistant
        if (p.stream === 'assistant' && p.sessionKey === 'agent:main:avatar' && p.data?.text) {
          chatResponseText = p.data.text;
        }

        // Agent run ended
        const phase = p.data?.phase;
        if (phase === 'end' && p.sessionKey === 'agent:main:avatar' && chatResponseResolve) {
          console.log('Resolving with:', chatResponseText.substring(0, 100));
          chatResponseResolve(chatResponseText);
          chatResponseResolve = null;
          chatResponseText = '';
        }
      }

      // Also catch final chat message as fallback
      if (data.type === 'event' && data.event === 'chat') {
        const p = data.payload || {};
        if (p.state === 'final' && p.sessionKey === 'agent:main:avatar' && p.message?.content) {
          let text = '';
          for (const block of p.message.content) {
            if (block.type === 'text') text += block.text;
          }
          if (text && chatResponseResolve) {
            console.log('Resolving from final chat:', text.substring(0, 100));
            chatResponseResolve(text);
            chatResponseResolve = null;
            chatResponseText = '';
          }
        }
      }
    });

    gwWs.on('error', (err) => {
      console.error('GW WS error:', err.message);
      gwConnected = false;
      reject(err);
    });

    gwWs.on('close', (code, reason) => {
      console.log('GW WS closed:', code, reason.toString());
      gwConnected = false;

      // Attempt reconnection if not shutting down
      if (!isShuttingDown && reconnectAttempts < MAX_RECONNECT_ATTEMPTS) {
        reconnectAttempts++;
        console.log(`Reconnecting to gateway (attempt ${reconnectAttempts}/${MAX_RECONNECT_ATTEMPTS})...`);
        setTimeout(() => {
          connectGateway()
            .then(() => {
              reconnectAttempts = 0;
              console.log('Reconnected to gateway');
            })
            .catch((err) => {
              console.error('Reconnection failed:', err.message);
            });
        }, RECONNECT_DELAY_MS);
      }
    });
  });
}

function sendChat(text: string): Promise<string> {
  return new Promise((resolve) => {
    chatResponseText = '';
    chatResponseResolve = resolve;

    setTimeout(() => {
      if (chatResponseResolve === resolve) {
        console.log('Chat timeout! No response after 60s. Accumulated text:', chatResponseText.substring(0, 200));
        chatResponseResolve = null;
        resolve(chatResponseText || "Sorry, I couldn't respond in time.");
      }
    }, 60000);

    const id = msgId++;
    const payload = {
      type: 'req',
      id: String(id),
      method: 'chat.send',
      params: {
        sessionKey: 'agent:main:avatar',
        message: text,
        idempotencyKey: crypto.randomUUID(),
      },
    };
    console.log('Sending chat.send:', JSON.stringify(payload).substring(0, 200));
    gwWs!.send(JSON.stringify(payload));
  });
}

async function main(): Promise<void> {
  loadOrCreateKeypair();
  console.log('Device ID:', getDeviceId());
  console.log('Connecting to OpenClaw gateway...');

  await connectGateway();

  const app = express();
  app.use(express.json());

  // Health check endpoint
  app.get('/health', (_req: Request, res: Response) => {
    const status = {
      status: gwConnected ? 'healthy' : 'degraded',
      gateway: gwConnected ? 'connected' : 'disconnected',
      uptime: process.uptime(),
      timestamp: new Date().toISOString(),
    };
    res.status(gwConnected ? 200 : 503).json(status);
  });

  // Readiness check (for k8s)
  app.get('/ready', (_req: Request, res: Response) => {
    if (gwConnected && !isShuttingDown) {
      res.status(200).json({ ready: true });
    } else {
      res.status(503).json({ ready: false, reason: isShuttingDown ? 'shutting_down' : 'gateway_disconnected' });
    }
  });

  // Client config endpoint - safe to expose (no secrets except simli key)
  app.get('/api/client-config', (_req: Request, res: Response) => {
    const clientConfig: ClientConfig = getClientConfig(config);
    res.json(clientConfig);
  });

  app.post('/api/speaking-done', async (_req: Request, res: Response) => {
    await setSpeaking(false);
    res.json({ ok: true });
  });

  app.post('/api/chat', async (req: Request, res: Response) => {
    const { message, lang } = req.body;
    if (!message) {
      res.status(400).json({ error: 'No message' });
      return;
    }

    const isNorwegian = lang && lang.startsWith('nb');
    const langInstruction = isNorwegian
      ? 'LANGUAGE: You MUST respond in Norwegian bokmål (nb-NO). NOT Danish, NOT Swedish — Norwegian bokmål only. Both the <spoken> and <detail> sections must be entirely in Norwegian bokmål.'
      : 'LANGUAGE: Respond in English.';

    try {
      setLoading(true);
      const augmented = `[AVATAR MODE] The user is talking to you through a voice avatar. Read AVATAR-CONTEXT.md for your available tools if you haven't already. Use them to answer questions — you have full access to HubSpot, Gmail, Calendar, Notion, and Slack.

${langInstruction}

RESPONSE FORMAT (MANDATORY — always follow this exactly):

<spoken>
A short conversational summary (1-3 sentences). NO markdown, NO bullet points, NO formatting, NO emoji. Plain speech only.
</spoken>
<detail>
The full detailed response with markdown formatting (bullet points, headers, bold, etc). Always include this section — even for simple answers, provide a clean formatted version.
</detail>

User message: ${message}`;

      const response = await sendChat(augmented);

      // Parse spoken and detail from tagged response
      console.log('Raw response length:', response?.length, 'first 200:', response?.substring(0, 200));
      const spokenMatch = response.match(/<spoken>([\s\S]*?)<\/spoken>/);
      const detailMatch = response.match(/<detail>([\s\S]*?)<\/detail>/);
      const spoken = spokenMatch ? spokenMatch[1].trim() : (response || 'Sorry, I had trouble with that.').trim();
      const detail = detailMatch ? detailMatch[1].trim() : null;

      lastDetail = detail;
      // Stop loading animation
      setLoading(false);
      await new Promise((r) => setTimeout(r, 100));
      setHasDetail(!!detail);
      await new Promise((r) => setTimeout(r, 100));
      setSpeaking(true);
      res.json({ spoken, detail });
    } catch (err) {
      setLoading(false);
      console.error('Chat error:', (err as Error).message);
      res.status(500).json({ error: (err as Error).message });
    }
  });

  // Send to Slack DM
  app.post('/api/send-slack', async (req: Request, res: Response) => {
    const { text } = req.body;
    if (!text) {
      res.status(400).json({ error: 'No text' });
      return;
    }

    if (!config.integrations.slack.enabled) {
      res.status(400).json({ error: 'Slack integration not enabled' });
      return;
    }

    const targets = config.integrations.slack.dmTargets || [];
    const targetStr = targets.join(', ');

    try {
      const response = await sendChat(
        `[SYSTEM] Send the following message via Slack DM to targets: ${targetStr}. Do NOT modify the content, just send it as-is. Reply with just "Sent!" after.\n\n${text}`
      );
      res.json({ ok: true, response });
    } catch (err) {
      res.status(500).json({ error: (err as Error).message });
    }
  });

  // TTS proxy — keeps API key server-side
  app.post('/api/tts', async (req: Request, res: Response) => {
    const { text, lang, voiceId: customVoiceId } = req.body;
    if (!text || !text.trim()) {
      res.status(400).json({ error: 'No text' });
      return;
    }

    // Get voice ID from request, config, or default
    const voiceId = customVoiceId || config.secrets.elevenLabsVoiceId || config.avatars[0]?.voiceId || '21m00Tcm4TlvDq8ikWAM';

    try {
      const isNorwegian = lang && lang.startsWith('nb');
      const ttsBody = isNorwegian
        ? { text, model_id: 'eleven_turbo_v2_5', language_code: 'no' }
        : { text, model_id: 'eleven_multilingual_v2' };

      const ttsRes = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}?output_format=pcm_16000`, {
        method: 'POST',
        headers: {
          'xi-api-key': config.secrets.elevenLabsApiKey,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(ttsBody),
      });

      if (!ttsRes.ok) throw new Error(`TTS error: ${ttsRes.status}`);
      const buffer = Buffer.from(await ttsRes.arrayBuffer());
      res.set('Content-Type', 'application/octet-stream');
      res.send(buffer);
    } catch (err) {
      res.status(500).json({ error: (err as Error).message });
    }
  });

  // Send to self via email
  app.post('/api/send-email', async (req: Request, res: Response) => {
    const { text } = req.body;
    if (!text) {
      res.status(400).json({ error: 'No text' });
      return;
    }

    if (!config.integrations.email.enabled || !config.integrations.email.recipient) {
      res.status(400).json({ error: 'Email integration not enabled' });
      return;
    }

    try {
      const response = await sendChat(
        `[SYSTEM] Send the following content to ${config.integrations.email.recipient} as an email from ${config.app.name}. Use a suitable subject line based on the content. Do NOT modify the content. Reply with just "Sent!" after.\n\n${text}`
      );
      res.json({ ok: true, response });
    } catch (err) {
      res.status(500).json({ error: (err as Error).message });
    }
  });

  // Stream Deck integration
  let streamDeckClients: Response[] = [];

  // SSE endpoint for Stream Deck events to reach the browser
  app.get('/api/streamdeck-events', (req: Request, res: Response) => {
    res.writeHead(200, {
      'Content-Type': 'text/event-stream',
      'Cache-Control': 'no-cache',
      Connection: 'keep-alive',
    });
    streamDeckClients.push(res);
    req.on('close', () => {
      streamDeckClients = streamDeckClients.filter((c) => c !== res);
    });
  });

  function sendStreamDeckEvent(data: Record<string, unknown>): void {
    console.log(`Sending SSE to ${streamDeckClients.length} client(s):`, JSON.stringify(data));
    for (const client of streamDeckClients) {
      client.write(`data: ${JSON.stringify(data)}\n\n`);
    }
  }

  // Initialize Stream Deck if enabled
  if (config.integrations.streamDeck.enabled) {
    try {
      await initStreamDeck(async (action) => {
        if (!action) return;

        // Send actions — handle server-side using lastDetail
        if (action === 'send_slack' && lastDetail && config.integrations.slack.enabled) {
          sendStreamDeckEvent({ action });
          const targets = config.integrations.slack.dmTargets || [];
          sendChat(
            `[SYSTEM] Send the following message via Slack DM to targets: ${targets.join(', ')}. Do NOT modify the content, just send it as-is. Reply with just "Sent!" after.\n\n${lastDetail}`
          );
          return;
        }

        if (action === 'send_email' && lastDetail && config.integrations.email.enabled) {
          sendStreamDeckEvent({ action });
          sendChat(
            `[SYSTEM] Send the following content to ${config.integrations.email.recipient} as an email from ${config.app.name}. Use a suitable subject line based on the content. Do NOT modify the content. Reply with just "Sent!" after.\n\n${lastDetail}`
          );
          return;
        }

        // Clear detail
        if (action === 'clear') {
          lastDetail = null;
          setHasDetail(false);
          sendStreamDeckEvent({ action: 'clear' });
          return;
        }

        // Follow up on current detail
        if (action === 'followup_detail' && lastDetail) {
          sendStreamDeckEvent({
            action: 'query',
            prompt: 'Based on what you just told me, what should I do next? What are the follow-up actions?',
          });
          return;
        }

        // Draft response based on detail
        if (action === 'draft_detail' && lastDetail) {
          sendStreamDeckEvent({
            action: 'query',
            prompt: 'Based on what you just told me, draft a response or action plan I can send out.',
          });
          return;
        }

        // Alert actions
        if (action === 'interrupt') {
          sendStreamDeckEvent({ action: 'interrupt' });
          setSpeaking(false);
          return;
        }

        if (action === 'alert_send' && config.integrations.slack.enabled && config.secrets.slackBotToken) {
          const alertChannel = config.integrations.slack.alertChannel;
          if (alertChannel) {
            try {
              const slackRes = await fetch('https://slack.com/api/chat.postMessage', {
                method: 'POST',
                headers: {
                  Authorization: `Bearer ${config.secrets.slackBotToken}`,
                  'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                  channel: alertChannel,
                  text: `Alert from ${config.app.name}! Someone needs help.\nReact with a checkmark when handled.`,
                }),
              });
              const slackData = (await slackRes.json()) as { ok: boolean; ts?: string; channel?: string; error?: string };
              if (slackData.ok) {
                lastAlertTs = slackData.ts || null;
                lastAlertChannel = slackData.channel || null;
                console.log('Alert sent, ts:', lastAlertTs);
              } else {
                console.error('Alert send failed:', slackData.error);
              }
            } catch (e) {
              console.error('Alert error:', e);
            }
          }
          sendStreamDeckEvent({ action: 'speak', text: "Alright, I've alerted the team. Help is on the way!" });
          return;
        }

        if (action === 'alert_resolved' && config.secrets.slackBotToken) {
          if (lastAlertTs && lastAlertChannel) {
            try {
              await fetch('https://slack.com/api/reactions.add', {
                method: 'POST',
                headers: {
                  Authorization: `Bearer ${config.secrets.slackBotToken}`,
                  'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                  channel: lastAlertChannel,
                  timestamp: lastAlertTs,
                  name: 'white_check_mark',
                }),
              });
              await fetch('https://slack.com/api/chat.postMessage', {
                method: 'POST',
                headers: {
                  Authorization: `Bearer ${config.secrets.slackBotToken}`,
                  'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                  channel: lastAlertChannel,
                  text: 'Alert resolved — thanks!',
                  thread_ts: lastAlertTs,
                }),
              });
              console.log('Alert resolved');
            } catch (e) {
              console.error('Resolve error:', e);
            }
            lastAlertTs = null;
            lastAlertChannel = null;
          }
          return;
        }

        // Control actions — forward to browser
        if (['stop', 'push_to_talk', 'mute', 'unmute'].includes(action)) {
          sendStreamDeckEvent({ action });
          return;
        }

        // Query actions — send prompt to browser
        const prompt = BUTTON_PROMPTS[action];
        if (prompt) {
          sendStreamDeckEvent({ action: 'query', prompt });
        }
      });
    } catch (err) {
      console.log('Stream Deck init skipped:', (err as Error).message);
    }
  } else {
    console.log('Stream Deck disabled in config');
  }

  // Serve client files
  let vite: { close: () => Promise<void> } | null = null;

  if (isDev) {
    // Development: use Vite dev server with HMR
    const { createServer } = await import('vite');
    const viteServer = await createServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(viteServer.middlewares);
    vite = viteServer;
    console.log('Running in development mode with Vite HMR');
  } else {
    // Production: serve static files from dist/client
    const clientDir = join(__dirname, 'client');
    if (existsSync(clientDir)) {
      app.use(express.static(clientDir));
      // SPA fallback - serve index.html for all non-API routes
      app.get('*', (_req, res) => {
        res.sendFile(join(clientDir, 'index.html'));
      });
      console.log('Running in production mode, serving static files');
    } else {
      console.warn('Warning: dist/client not found. Run "npm run build" first.');
    }
  }

  const server: Server = app.listen(PORT, () => {
    console.log(`${config.app.name} running at http://localhost:${PORT}`);
  });

  // Graceful shutdown handling
  const shutdown = async (signal: string): Promise<void> => {
    if (isShuttingDown) return;
    isShuttingDown = true;
    console.log(`\n${signal} received, shutting down gracefully...`);

    // Close WebSocket connection
    if (gwWs) {
      try {
        gwWs.close();
      } catch {
        // Ignore errors during shutdown
      }
    }

    // Close Vite server if running
    if (vite) {
      try {
        await vite.close();
      } catch {
        // Ignore errors during shutdown
      }
    }

    // Close HTTP server with timeout
    const forceShutdownTimeout = setTimeout(() => {
      console.log('Forcing shutdown after timeout');
      process.exit(1);
    }, 10000);

    server.close((err) => {
      clearTimeout(forceShutdownTimeout);
      if (err) {
        console.error('Error during shutdown:', err);
        process.exit(1);
      }
      console.log('Server closed');
      process.exit(0);
    });
  };

  process.on('SIGTERM', () => shutdown('SIGTERM'));
  process.on('SIGINT', () => shutdown('SIGINT'));
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
```

### src/streamdeck.ts

```typescript
/**
 * Stream Deck integration for OpenClaw Avatar
 *
 * This module is optional - if Stream Deck hardware is not available
 * or the dependencies are not installed, it gracefully disables itself.
 */

import { loadConfig } from './config/index.js';
import type { StreamDeckColors, StreamDeckButtonPrompt } from './config/schema.js';
import { DEFAULT_STREAMDECK_COLORS, DEFAULT_BUTTON_PROMPTS } from './config/defaults.js';

// Load configuration
const config = loadConfig();

// Types for dynamic imports
type StreamDeckInstance = {
  ICON_SIZE?: number;
  NUM_KEYS?: number;
  clearPanel(): Promise<void>;
  fillKeyBuffer(keyIndex: number, buffer: Buffer): Promise<void>;
  on(event: string, callback: (data: unknown) => void): void;
};

type Canvas = {
  getContext(type: '2d'): CanvasRenderingContext2D;
  toBuffer(type: 'raw'): Buffer;
};

type CanvasRenderingContext2D = {
  fillStyle: string;
  strokeStyle: string;
  lineWidth: number;
  lineCap: string;
  lineJoin: string;
  globalAlpha: number;
  font: string;
  textAlign: string;
  textBaseline: string;
  shadowColor: string;
  shadowBlur: number;
  save(): void;
  restore(): void;
  beginPath(): void;
  closePath(): void;
  moveTo(x: number, y: number): void;
  lineTo(x: number, y: number): void;
  arc(x: number, y: number, r: number, start: number, end: number, ccw?: boolean): void;
  fill(): void;
  stroke(): void;
  fillRect(x: number, y: number, w: number, h: number): void;
  fillText(text: string, x: number, y: number): void;
  roundRect(x: number, y: number, w: number, h: number, r: number): void;
  scale(x: number, y: number): void;
  translate(x: number, y: number): void;
  drawImage(image: Canvas, sx: number, sy: number, sw: number, sh: number, dx: number, dy: number, dw: number, dh: number): void;
  measureText(text: string): { width: number };
  createRadialGradient(x0: number, y0: number, r0: number, x1: number, y1: number, r1: number): { addColorStop(offset: number, color: string): void };
};

type CreateCanvasFn = (w: number, h: number) => Canvas;
type ButtonCallback = (action: string | null) => void | Promise<void>;

// Dynamic imports - using any for optional dependencies
// eslint-disable-next-line @typescript-eslint/no-explicit-any
let listStreamDecks: (() => Promise<Array<{ path: string; model: string }>>) | null = null;
// eslint-disable-next-line @typescript-eslint/no-explicit-any
let openStreamDeck: ((path: string, options?: unknown) => Promise<StreamDeckInstance>) | null = null;
let createCanvas: CreateCanvasFn | null = null;

// State
let deck: StreamDeckInstance | null = null;
let onButtonPress: ButtonCallback | null = null;
let iconSize = 72;
let currentPage = 'main';
let talkActive = false;
let muteActive = false;
let hasDetail = false;
let alertActive = false;
let isSpeaking = false;
let alertMessageId: string | null = null;

// Get colors from config or defaults
const COLORS: StreamDeckColors = {
  ...DEFAULT_STREAMDECK_COLORS,
  ...(config.integrations.streamDeck.colors || {}),
};

// Icon drawing functions
type IconDrawFn = (ctx: CanvasRenderingContext2D, s: number) => void;

const ICONS: Record<string, IconDrawFn> = {
  mic: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36, w = s * 0.12, h = s * 0.18;
    ctx.beginPath();
    ctx.roundRect(cx - w, cy - h, w * 2, h * 2, w);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx, cy + h * 0.3, w * 1.5, 0, Math.PI);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx, cy + h * 0.3 + w * 1.5);
    ctx.lineTo(cx, cy + h * 0.3 + w * 2.2);
    ctx.moveTo(cx - w, cy + h * 0.3 + w * 2.2);
    ctx.lineTo(cx + w, cy + h * 0.3 + w * 2.2);
    ctx.stroke();
  },
  stop: (ctx, s) => {
    const sz = s * 0.26;
    ctx.fillRect(s / 2 - sz / 2, s * 0.36 - sz / 2, sz, sz);
  },
  mute: (ctx, s) => {
    const cx = s * 0.38, cy = s * 0.36;
    ctx.beginPath();
    ctx.moveTo(cx - s * 0.08, cy - s * 0.06);
    ctx.lineTo(cx + s * 0.02, cy - s * 0.06);
    ctx.lineTo(cx + s * 0.1, cy - s * 0.14);
    ctx.lineTo(cx + s * 0.1, cy + s * 0.14);
    ctx.lineTo(cx + s * 0.02, cy + s * 0.06);
    ctx.lineTo(cx - s * 0.08, cy + s * 0.06);
    ctx.closePath();
    ctx.stroke();
    const xx = s * 0.58;
    ctx.beginPath();
    ctx.moveTo(xx, cy - s * 0.08);
    ctx.lineTo(xx + s * 0.12, cy + s * 0.08);
    ctx.moveTo(xx + s * 0.12, cy - s * 0.08);
    ctx.lineTo(xx, cy + s * 0.08);
    ctx.stroke();
  },
  unmute: (ctx, s) => {
    const cx = s * 0.35, cy = s * 0.36;
    ctx.beginPath();
    ctx.moveTo(cx - s * 0.08, cy - s * 0.06);
    ctx.lineTo(cx + s * 0.02, cy - s * 0.06);
    ctx.lineTo(cx + s * 0.1, cy - s * 0.14);
    ctx.lineTo(cx + s * 0.1, cy + s * 0.14);
    ctx.lineTo(cx + s * 0.02, cy + s * 0.06);
    ctx.lineTo(cx - s * 0.08, cy + s * 0.06);
    ctx.closePath();
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx + s * 0.12, cy, s * 0.08, -0.6, 0.6);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx + s * 0.12, cy, s * 0.14, -0.6, 0.6);
    ctx.stroke();
  },
  status: (ctx, s) => {
    const x = s * 0.22, y = s * 0.2, w = s * 0.56, h = s * 0.42;
    const gap = s * 0.04;
    const bw = (w - gap) / 2, bh = (h - gap) / 2;
    ctx.fillRect(x, y, bw, bh);
    ctx.fillRect(x + bw + gap, y, bw, bh);
    ctx.fillRect(x, y + bh + gap, bw, bh);
    ctx.fillRect(x + bw + gap, y + bh + gap, bw, bh);
  },
  back: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36;
    ctx.beginPath();
    ctx.moveTo(cx + s * 0.12, cy - s * 0.12);
    ctx.lineTo(cx - s * 0.06, cy);
    ctx.lineTo(cx + s * 0.12, cy + s * 0.12);
    ctx.stroke();
  },
  email: (ctx, s) => {
    const x = s * 0.2, y = s * 0.22, w = s * 0.6, h = s * 0.36;
    ctx.beginPath();
    ctx.roundRect(x, y, w, h, 3);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(s / 2, y + h * 0.5);
    ctx.lineTo(x + w, y);
    ctx.stroke();
  },
  calendar: (ctx, s) => {
    const x = s * 0.2, y = s * 0.2, w = s * 0.6, h = s * 0.44;
    ctx.beginPath();
    ctx.roundRect(x, y + h * 0.15, w, h * 0.85, 3);
    ctx.stroke();
    ctx.fillRect(x, y + h * 0.15, w, h * 0.22);
    ctx.beginPath();
    ctx.moveTo(s * 0.35, y); ctx.lineTo(s * 0.35, y + h * 0.25);
    ctx.moveTo(s * 0.65, y); ctx.lineTo(s * 0.65, y + h * 0.25);
    ctx.stroke();
    const dotR = 1.5;
    for (let r = 0; r < 2; r++) {
      for (let c = 0; c < 3; c++) {
        ctx.beginPath();
        ctx.arc(x + w * 0.25 + c * w * 0.25, y + h * 0.55 + r * h * 0.2, dotR, 0, Math.PI * 2);
        ctx.fill();
      }
    }
  },
  hubspot: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36, r = s * 0.16;
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx, cy, r * 0.45, 0, Math.PI * 2);
    ctx.fill();
    for (let i = 0; i < 6; i++) {
      const a = (i * Math.PI) / 3;
      ctx.beginPath();
      ctx.moveTo(cx + Math.cos(a) * r * 0.8, cy + Math.sin(a) * r * 0.8);
      ctx.lineTo(cx + Math.cos(a) * r * 1.3, cy + Math.sin(a) * r * 1.3);
      ctx.stroke();
    }
  },
  notion: (ctx, s) => {
    const x = s * 0.25, y = s * 0.18, w = s * 0.5, h = s * 0.46;
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + w * 0.65, y);
    ctx.lineTo(x + w, y + h * 0.2);
    ctx.lineTo(x + w, y + h);
    ctx.lineTo(x, y + h);
    ctx.closePath();
    ctx.stroke();
    for (let i = 0; i < 3; i++) {
      ctx.beginPath();
      ctx.moveTo(x + w * 0.15, y + h * 0.4 + i * h * 0.17);
      ctx.lineTo(x + w * 0.75, y + h * 0.4 + i * h * 0.17);
      ctx.stroke();
    }
  },
  slack: (ctx, s) => {
    const cx = s / 2, cy = s * 0.34, w = s * 0.28, h = s * 0.22;
    ctx.beginPath();
    ctx.roundRect(cx - w, cy - h, w * 2, h * 2, 6);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - w * 0.3, cy + h);
    ctx.lineTo(cx - w * 0.6, cy + h * 1.5);
    ctx.lineTo(cx + w * 0.1, cy + h);
    ctx.stroke();
    for (let i = 0; i < 3; i++) {
      ctx.beginPath();
      ctx.arc(cx - w * 0.5 + i * w * 0.5, cy, 2, 0, Math.PI * 2);
      ctx.fill();
    }
  },
  customers: (ctx, s) => {
    const cx = s / 2;
    ctx.beginPath();
    ctx.arc(cx, s * 0.26, s * 0.08, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx, s * 0.56, s * 0.16, Math.PI, 0);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx - s * 0.16, s * 0.29, s * 0.06, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx - s * 0.16, s * 0.52, s * 0.12, Math.PI, 0);
    ctx.stroke();
  },
  meetings: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36, r = s * 0.18;
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.lineTo(cx, cy - r * 0.65);
    ctx.moveTo(cx, cy);
    ctx.lineTo(cx + r * 0.5, cy + r * 0.2);
    ctx.stroke();
  },
  pipeline: (ctx, s) => {
    const x = s * 0.2, bw = s * 0.12, gap = s * 0.05, base = s * 0.6;
    const heights = [0.25, 0.4, 0.55, 0.35];
    for (let i = 0; i < 4; i++) {
      const bx = x + i * (bw + gap);
      const bh = s * heights[i];
      ctx.fillRect(bx, base - bh, bw, bh);
    }
  },
  brief: (ctx, s) => {
    const x = s * 0.25, y = s * 0.18, w = s * 0.5, h = s * 0.46;
    ctx.beginPath();
    ctx.roundRect(x, y + h * 0.1, w, h * 0.9, 3);
    ctx.stroke();
    ctx.beginPath();
    ctx.roundRect(x + w * 0.25, y, w * 0.5, h * 0.2, 2);
    ctx.stroke();
    for (let i = 0; i < 3; i++) {
      ctx.beginPath();
      ctx.moveTo(x + w * 0.15, y + h * 0.4 + i * h * 0.18);
      ctx.lineTo(x + w * 0.85, y + h * 0.4 + i * h * 0.18);
      ctx.stroke();
    }
  },
  followups: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36;
    ctx.beginPath();
    ctx.arc(cx, cy, s * 0.14, Math.PI, 0, true);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx + s * 0.14 - s * 0.06, cy - s * 0.06);
    ctx.lineTo(cx + s * 0.14, cy);
    ctx.lineTo(cx + s * 0.14 + s * 0.06, cy - s * 0.06);
    ctx.stroke();
  },
  churn: (ctx, s) => {
    const cx = s / 2, top = s * 0.2, bot = s * 0.56, hw = s * 0.2;
    ctx.beginPath();
    ctx.moveTo(cx, top);
    ctx.lineTo(cx + hw, bot);
    ctx.lineTo(cx - hw, bot);
    ctx.closePath();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx, top + (bot - top) * 0.35);
    ctx.lineTo(cx, top + (bot - top) * 0.65);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(cx, top + (bot - top) * 0.8, 1.5, 0, Math.PI * 2);
    ctx.fill();
  },
  alert: (ctx, s) => {
    const cx = s / 2, cy = s * 0.34;
    ctx.lineWidth = 2;
    ctx.globalAlpha = 0.5;
    const rays: [number, number, number, number][] = [
      [-0.28, -0.12, -0.20, -0.06],
      [0.28, -0.12, 0.20, -0.06],
      [-0.24, 0.02, -0.17, 0.04],
      [0.24, 0.02, 0.17, 0.04],
    ];
    for (const [x1, y1, x2, y2] of rays) {
      ctx.beginPath();
      ctx.moveTo(cx + s * x1, cy + s * y1);
      ctx.lineTo(cx + s * x2, cy + s * y2);
      ctx.stroke();
    }
    ctx.globalAlpha = 1.0;
    ctx.lineWidth = 2.5;
    const r = s * 0.18;
    ctx.beginPath();
    ctx.arc(cx, cy - r * 0.15, r, Math.PI * 0.82, Math.PI * 0.18, true);
    ctx.lineTo(cx + r * 1.4, cy + r * 1.1);
    ctx.lineTo(cx - r * 1.4, cy + r * 1.1);
    ctx.closePath();
    ctx.fill();
    ctx.fillRect(cx - r * 1.6, cy + r * 1.1, r * 3.2, s * 0.04);
    ctx.beginPath();
    ctx.arc(cx, cy + r * 1.45, r * 0.28, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = '#dc2626';
    ctx.beginPath();
    ctx.roundRect(cx - 1.5, cy - r * 0.55, 3, r * 0.7, 1);
    ctx.fill();
    ctx.beginPath();
    ctx.arc(cx, cy + r * 0.4, 1.8, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = '#ffffff';
  },
  alertDone: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36, r = s * 0.18;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.stroke();
    ctx.lineWidth = 3.5;
    ctx.beginPath();
    ctx.moveTo(cx - r * 0.5, cy);
    ctx.lineTo(cx - r * 0.1, cy + r * 0.45);
    ctx.lineTo(cx + r * 0.55, cy - r * 0.35);
    ctx.stroke();
  },
  clear: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36, r = s * 0.14;
    ctx.beginPath();
    ctx.moveTo(cx - r, cy - r);
    ctx.lineTo(cx + r, cy + r);
    ctx.moveTo(cx + r, cy - r);
    ctx.lineTo(cx - r, cy + r);
    ctx.stroke();
  },
  interrupt: (ctx, s) => {
    const cx = s / 2, cy = s * 0.36, r = s * 0.15;
    ctx.beginPath();
    ctx.roundRect(cx - r, cy - r, r * 2, r * 2, 3);
    ctx.fill();
  },
  prepMtg: (ctx, s) => {
    const cx = s / 2, cy = s * 0.32, r = s * 0.12;
    ctx.beginPath();
    ctx.arc(cx, cy, r, Math.PI * 0.8, Math.PI * 0.2, true);
    ctx.lineTo(cx + r * 0.5, cy + r * 1.5);
    ctx.lineTo(cx - r * 0.5, cy + r * 1.5);
    ctx.closePath();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(cx - r * 0.35, cy + r * 1.7);
    ctx.lineTo(cx + r * 0.35, cy + r * 1.7);
    ctx.moveTo(cx - r * 0.25, cy + r * 1.95);
    ctx.lineTo(cx + r * 0.25, cy + r * 1.95);
    ctx.stroke();
  },
};

async function drawButton(keyIndex: number, iconFn: IconDrawFn, label: string, bgColor: string): Promise<void> {
  if (!deck || !createCanvas) return;
  try {
    const canvas = createCanvas(iconSize, iconSize);
    const ctx = canvas.getContext('2d');
    const s = iconSize;

    ctx.fillStyle = bgColor;
    ctx.beginPath();
    ctx.roundRect(0, 0, s, s, 8);
    ctx.fill();

    ctx.save();
    ctx.strokeStyle = '#ffffff';
    ctx.fillStyle = '#ffffff';
    ctx.lineWidth = 2.5;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    iconFn(ctx, s);
    ctx.restore();

    ctx.fillStyle = '#ffffff';
    ctx.font = `bold ${Math.floor(s * 0.15)}px sans-serif`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(label, s / 2, s * 0.82);

    const rgba = canvas.toBuffer('raw');
    const rgb = Buffer.alloc(s * s * 3);
    for (let i = 0, j = 0; i < rgba.length; i += 4, j += 3) {
      rgb[j] = rgba[i];
      rgb[j + 1] = rgba[i + 1];
      rgb[j + 2] = rgba[i + 2];
    }
    await deck.fillKeyBuffer(keyIndex, rgb);
  } catch (err) {
    console.error(`Failed to draw button ${keyIndex}:`, (err as Error).message);
  }
}

async function drawLabel(keyIndex: number, text: string, bgColor: string): Promise<void> {
  if (!deck || !createCanvas) return;
  try {
    const canvas = createCanvas(iconSize, iconSize);
    const ctx = canvas.getContext('2d');
    const s = iconSize;
    ctx.fillStyle = bgColor;
    ctx.beginPath();
    ctx.roundRect(0, 0, s, s, 8);
    ctx.fill();
    ctx.fillStyle = '#94a3b8';
    ctx.font = `${Math.floor(s * 0.18)}px sans-serif`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(text, s / 2, s / 2);
    const rgba = canvas.toBuffer('raw');
    const rgb = Buffer.alloc(s * s * 3);
    for (let i = 0, j = 0; i < rgba.length; i += 4, j += 3) {
      rgb[j] = rgba[i];
      rgb[j + 1] = rgba[i + 1];
      rgb[j + 2] = rgba[i + 2];
    }
    await deck.fillKeyBuffer(keyIndex, rgb);
  } catch {
    // Ignore errors
  }
}

async function drawMainPage(): Promise<void> {
  currentPage = 'main';
  if (!deck) return;
  await deck.clearPanel();
  await drawButton(2, ICONS.status, 'Check...', COLORS.indigo);
  if (isSpeaking) {
    await drawButton(7, ICONS.interrupt, 'Stop', COLORS.red);
  } else {
    await drawButton(7, talkActive ? ICONS.stop : ICONS.mic, talkActive ? 'Stop' : 'Talk', talkActive ? COLORS.red : COLORS.purple);
  }
  await drawButton(10, muteActive ? ICONS.unmute : ICONS.mute, muteActive ? 'Unmute' : 'Mute', muteActive ? COLORS.red : COLORS.slate);

  if (alertActive) {
    await drawButton(4, ICONS.alertDone, 'Resolved', COLORS.green);
  } else {
    await drawButton(4, ICONS.alert, 'HELP', COLORS.orange);
  }

  if (hasDetail) {
    await drawButton(0, ICONS.followups, 'Follow up', COLORS.teal);
    await drawButton(1, ICONS.brief, 'Draft', COLORS.green);
    await drawButton(9, ICONS.clear, 'Clear', COLORS.slate);
    await drawLabel(11, 'Send to...', COLORS.dark);
    await drawButton(12, ICONS.slack, 'Slack', COLORS.slack);
    await drawButton(13, ICONS.email, 'Email', COLORS.blue);
  }
}

async function drawStatusPage(): Promise<void> {
  currentPage = 'status';
  if (!deck) return;
  await deck.clearPanel();
  await drawButton(0, ICONS.email, 'Email', COLORS.blue);
  await drawButton(1, ICONS.calendar, 'Calendar', COLORS.green);
  await drawButton(2, ICONS.hubspot, 'HubSpot', COLORS.orange);
  await drawButton(3, ICONS.notion, 'Notion', COLORS.slate);
  await drawButton(4, ICONS.slack, 'Slack', COLORS.blue);
  await drawButton(5, ICONS.customers, 'Customers', COLORS.teal);
  await drawButton(6, ICONS.meetings, 'Meetings', COLORS.green);
  await drawButton(7, ICONS.pipeline, 'Pipeline', COLORS.orange);
  await drawButton(8, ICONS.brief, 'Brief', COLORS.indigo);
  await drawButton(9, ICONS.followups, 'Follow-ups', COLORS.teal);
  await drawButton(10, ICONS.churn, 'Churn Risk', COLORS.orange);
  await drawButton(11, ICONS.prepMtg, 'Prep Mtg', COLORS.green);
  await drawButton(14, ICONS.back, 'Back', COLORS.slate);
}

function handleButton(keyIndex: number): string | null {
  if (currentPage === 'main') {
    if (keyIndex === 2) {
      drawStatusPage();
      return null;
    }
    if (keyIndex === 7) {
      if (isSpeaking) {
        isSpeaking = false;
        drawButton(7, talkActive ? ICONS.stop : ICONS.mic, talkActive ? 'Stop' : 'Talk', talkActive ? COLORS.red : COLORS.purple);
        return 'interrupt';
      }
      talkActive = !talkActive;
      drawButton(7, talkActive ? ICONS.stop : ICONS.mic, talkActive ? 'Stop' : 'Talk', talkActive ? COLORS.red : COLORS.purple);
      return talkActive ? 'push_to_talk' : 'stop';
    }
    if (keyIndex === 4) {
      alertActive = !alertActive;
      if (alertActive) {
        playAlertAnimation();
      } else {
        drawMainPage();
      }
      return alertActive ? 'alert_send' : 'alert_resolved';
    }
    if (keyIndex === 10) {
      muteActive = !muteActive;
      drawButton(10, muteActive ? ICONS.unmute : ICONS.mute, muteActive ? 'Unmute' : 'Mute', muteActive ? COLORS.red : COLORS.slate);
      return muteActive ? 'mute' : 'unmute';
    }
    if (!hasDetail) return null;
    if (keyIndex === 0) return 'followup_detail';
    if (keyIndex === 1) return 'draft_detail';
    if (keyIndex === 9) return 'clear';
    if (keyIndex === 12) return 'send_slack';
    if (keyIndex === 13) return 'send_email';
    return null;
  }

  if (currentPage === 'status') {
    if (keyIndex === 14) {
      drawMainPage();
      return null;
    }
    const statusActions: Record<number, string> = {
      0: 'check_email',
      1: 'check_calendar',
      2: 'check_hubspot',
      3: 'search_notion',
      4: 'check_slack',
      5: 'customer_health',
      6: 'todays_meetings',
      7: 'deal_pipeline',
      8: 'morning_brief',
      9: 'followups',
      10: 'churn_risk',
      11: 'prep_meeting',
    };
    const action = statusActions[keyIndex];
    if (action) {
      setTimeout(() => drawMainPage(), 500);
    }
    return action || null;
  }

  return null;
}

// Animation state
let alertInterval: ReturnType<typeof setInterval> | null = null;
let alertFrame = 0;
let loadingInterval: ReturnType<typeof setInterval> | null = null;
let loadingFrame = 0;

const FULL_W = 5;
const FULL_H = 3;

async function playAlertAnimation(): Promise<void> {
  if (!deck || !createCanvas) return;
  alertFrame = 0;
  const totalFrames = 40;

  return new Promise((resolve) => {
    alertInterval = setInterval(async () => {
      if (alertFrame >= totalFrames) {
        if (alertInterval) clearInterval(alertInterval);
        alertInterval = null;
        await drawMainPage();
        resolve();
        return;
      }

      const s = iconSize;
      const t = alertFrame / totalFrames;
      const fullW = s * FULL_W;
      const fullH = s * FULL_H;
      const canvas = createCanvas!(fullW, fullH);
      const ctx = canvas.getContext('2d');

      ctx.fillStyle = '#0a0a1a';
      ctx.fillRect(0, 0, fullW, fullH);

      const cx = fullW / 2;
      const cy = fullH / 2;
      const maxR = Math.sqrt(cx * cx + cy * cy);

      for (let ring = 0; ring < 4; ring++) {
        const ringT = (t * 2 + ring * 0.25) % 1;
        const r = ringT * maxR;
        const alpha = Math.max(0, 1 - ringT) * 0.6;
        ctx.strokeStyle = `rgba(249, 115, 22, ${alpha})`;
        ctx.lineWidth = 6 + (1 - ringT) * 10;
        ctx.beginPath();
        ctx.arc(cx, cy, r, 0, Math.PI * 2);
        ctx.stroke();
      }

      const bellScale = 1 + Math.sin(alertFrame * 0.5) * 0.15;
      const shake = Math.sin(alertFrame * 1.5) * 4;
      ctx.save();
      ctx.translate(cx + shake, cy);
      ctx.scale(bellScale, bellScale);
      ctx.fillStyle = '#ffffff';
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 3;
      const br = s * 0.35;
      ctx.beginPath();
      ctx.arc(0, -br * 0.15, br, Math.PI * 0.82, Math.PI * 0.18, true);
      ctx.lineTo(br * 1.4, br * 1.1);
      ctx.lineTo(-br * 1.4, br * 1.1);
      ctx.closePath();
      ctx.fill();
      ctx.fillRect(-br * 1.6, br * 1.1, br * 3.2, s * 0.06);
      ctx.beginPath();
      ctx.arc(0, br * 1.45, br * 0.28, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = '#f97316';
      ctx.beginPath();
      ctx.roundRect(-2.5, -br * 0.55, 5, br * 0.7, 2);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(0, br * 0.4, 3, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();

      const textAlpha = Math.min(1, t * 3);
      ctx.fillStyle = `rgba(255, 255, 255, ${textAlpha})`;
      ctx.font = `bold ${Math.floor(s * 0.5)}px sans-serif`;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('HELP', cx, fullH - s * 0.4);

      for (let key = 0; key < 15; key++) {
        const col = key % 5;
        const row = Math.floor(key / 5);
        const tileCanvas = createCanvas!(s, s);
        const tileCtx = tileCanvas.getContext('2d');
        tileCtx.drawImage(canvas, col * s, row * s, s, s, 0, 0, s, s);
        const rgba = tileCanvas.toBuffer('raw');
        const rgb = Buffer.alloc(s * s * 3);
        for (let j = 0, k = 0; j < rgba.length; j += 4, k += 3) {
          rgb[k] = rgba[j];
          rgb[k + 1] = rgba[j + 1];
          rgb[k + 2] = rgba[j + 2];
        }
        try {
          await deck!.fillKeyBuffer(key, rgb);
        } catch {
          // Ignore
        }
      }

      alertFrame++;
    }, 50);
  });
}

async function animateLoading(): Promise<void> {
  if (!deck || !createCanvas) return;
  loadingFrame++;
  const s = iconSize;
  const t = loadingFrame * 0.04;

  const fullW = s * FULL_W;
  const fullH = s * FULL_H;
  const canvas = createCanvas(fullW, fullH);
  const ctx = canvas.getContext('2d');

  ctx.fillStyle = '#0a0a1a';
  ctx.fillRect(0, 0, fullW, fullH);

  for (let x = 0; x < fullW; x += 4) {
    for (let y = 0; y < fullH; y += 4) {
      const nx = x / fullW;
      const ny = y / fullH;
      const d = Math.sqrt((nx - 0.5) ** 2 + (ny - 0.5) ** 2);
      const wave = Math.sin(d * 10 - t * 3) * 0.5 + 0.5;
      const b = wave * 0.25;
      ctx.fillStyle = `rgb(${Math.floor(20 + b * 60)}, ${Math.floor(10 + b * 30)}, ${Math.floor(40 + b * 120)})`;
      ctx.fillRect(x, y, 4, 4);
    }
  }

  const text = config.app.name.toUpperCase();
  const fontSize = Math.floor(s * 0.7);
  ctx.font = `bold ${fontSize}px sans-serif`;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  const centerX = fullW / 2;
  const centerY = fullH / 2;

  const floatX = Math.sin(t * 1.2) * s * 0.3;
  const floatY = Math.cos(t * 0.9) * s * 0.15;

  const metrics = ctx.measureText(text);
  const totalW = metrics.width;
  let charX = centerX - totalW / 2 + floatX;

  for (let i = 0; i < text.length; i++) {
    const char = text[i];
    const charW = ctx.measureText(char).width;
    const cx = charX + charW / 2;

    const letterFloat = Math.sin(t * 2.5 + i * 0.8) * s * 0.12;
    const letterScale = 1 + Math.sin(t * 2 + i * 0.6) * 0.08;

    const hue = (t * 30 + i * 25) % 360;
    const r = Math.floor(150 + Math.sin((hue) * Math.PI / 180) * 105);
    const g = Math.floor(120 + Math.sin((hue + 120) * Math.PI / 180) * 80);
    const b = Math.floor(200 + Math.sin((hue + 240) * Math.PI / 180) * 55);

    ctx.save();
    ctx.translate(cx, centerY + floatY + letterFloat);
    ctx.scale(letterScale, letterScale);

    ctx.shadowColor = `rgb(${r}, ${g}, ${b})`;
    ctx.shadowBlur = 20;
    ctx.fillStyle = `rgb(${r}, ${g}, ${b})`;
    ctx.fillText(char, 0, 0);

    ctx.shadowBlur = 8;
    ctx.fillStyle = `rgb(${Math.min(255, r + 60)}, ${Math.min(255, g + 60)}, ${Math.min(255, b + 30)})`;
    ctx.fillText(char, 0, 0);

    ctx.restore();
    charX += charW;
  }

  for (let p = 0; p < 8; p++) {
    const px = (Math.sin(t * 1.3 + p * 2.1) * 0.4 + 0.5) * fullW;
    const py = (Math.cos(t * 1.7 + p * 1.7) * 0.4 + 0.5) * fullH;
    const sparkle = Math.sin(t * 4 + p * 3) * 0.5 + 0.5;
    if (sparkle > 0.7) {
      const sr = 2 + sparkle * 3;
      const grad = ctx.createRadialGradient(px, py, 0, px, py, sr);
      grad.addColorStop(0, `rgba(220, 200, 255, ${sparkle})`);
      grad.addColorStop(1, 'rgba(220, 200, 255, 0)');
      ctx.fillStyle = grad as unknown as string;
      ctx.beginPath();
      ctx.arc(px, py, sr, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  for (let key = 0; key < 15; key++) {
    const col = key % 5;
    const row = Math.floor(key / 5);

    const tileCanvas = createCanvas(s, s);
    const tileCtx = tileCanvas.getContext('2d');
    tileCtx.drawImage(canvas, col * s, row * s, s, s, 0, 0, s, s);

    const rgba = tileCanvas.toBuffer('raw');
    const rgb = Buffer.alloc(s * s * 3);
    for (let j = 0, k = 0; j < rgba.length; j += 4, k += 3) {
      rgb[k] = rgba[j];
      rgb[k + 1] = rgba[j + 1];
      rgb[k + 2] = rgba[j + 2];
    }
    try {
      await deck!.fillKeyBuffer(key, rgb);
    } catch {
      // Ignore
    }
  }
}

export function setLoading(active: boolean): void {
  if (active && !loadingInterval) {
    loadingFrame = 0;
    loadingInterval = setInterval(() => animateLoading(), 50);
  } else if (!active) {
    if (loadingInterval) {
      clearInterval(loadingInterval);
      loadingInterval = null;
    }
    drawMainPage();
  }
}

export function setHasDetail(value: boolean): void {
  hasDetail = value;
  if (currentPage === 'main') {
    drawMainPage();
  }
}

export function setAlertMessageId(id: string | null): void {
  alertMessageId = id;
}

export async function setSpeaking(active: boolean): Promise<void> {
  isSpeaking = active;
  if (!deck || currentPage !== 'main') return;
  if (active) {
    await drawButton(7, ICONS.interrupt, 'Stop', COLORS.red);
  } else {
    await drawButton(7, talkActive ? ICONS.stop : ICONS.mic, talkActive ? 'Stop' : 'Talk', talkActive ? COLORS.red : COLORS.purple);
  }
}

export function getAlertMessageId(): string | null {
  return alertMessageId;
}

// Button prompts from config
export const BUTTON_PROMPTS: StreamDeckButtonPrompt = {
  ...DEFAULT_BUTTON_PROMPTS,
  ...(config.integrations.streamDeck.buttonPrompts || {}),
};

export function getButtonAction(action: string): string {
  return action;
}

/**
 * Initialize Stream Deck with graceful failure
 */
export async function initStreamDeck(callback: ButtonCallback): Promise<StreamDeckInstance | null> {
  if (!config.integrations.streamDeck.enabled) {
    console.log('Stream Deck disabled in config');
    return null;
  }

  onButtonPress = callback;

  try {
    // Dynamic import of optional dependencies
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const streamDeckModule = await import('@elgato-stream-deck/node') as any;
    listStreamDecks = streamDeckModule.listStreamDecks;
    openStreamDeck = streamDeckModule.openStreamDeck as (path: string, options?: unknown) => Promise<StreamDeckInstance>;

    const canvasModule = await import('canvas');
    createCanvas = canvasModule.createCanvas as CreateCanvasFn;
  } catch (e) {
    console.warn('Stream Deck dependencies not available:', (e as Error).message);
    console.log('Install optional dependencies with: npm install @elgato-stream-deck/node canvas');
    return null;
  }

  try {
    const devices = await listStreamDecks!();
    if (devices.length === 0) {
      console.log('No Stream Deck found');
      return null;
    }

    deck = await openStreamDeck!(devices[0].path);
    iconSize = deck.ICON_SIZE || 72;
    console.log(`Stream Deck connected: ${devices[0].model} (${deck.NUM_KEYS || 15} keys, ${iconSize}px icons)`);

    await drawMainPage();

    deck.on('down', (evt) => {
      const keyIndex = typeof evt === 'number' ? evt : (evt as { index?: number; key?: number })?.index ?? (evt as { key?: number })?.key ?? evt;
      console.log(`Stream Deck key ${keyIndex} pressed (page: ${currentPage})`);
      const action = handleButton(keyIndex as number);
      if (action && onButtonPress) onButtonPress(action);
    });

    deck.on('error', (err) => {
      console.error('Stream Deck error:', (err as Error).message);
    });

    return deck;
  } catch (e) {
    console.warn('Stream Deck init failed:', (e as Error).message);
    return null;
  }
}

export { drawButton, ICONS };
```

### start-kiosk.sh

```shell
#!/bin/bash
# LotBot Avatar Kiosk Launcher
# Starts the avatar server and opens Chrome in kiosk mode

AVATAR_DIR="$(cd "$(dirname "$0")" && pwd)"
LOG_FILE="$AVATAR_DIR/kiosk.log"

echo "$(date) — Starting LotBot Avatar Kiosk" >> "$LOG_FILE"

# Start the avatar server in background
cd "$AVATAR_DIR"
npm start >> "$LOG_FILE" 2>&1 &
SERVER_PID=$!
echo "$(date) — Server started (PID: $SERVER_PID)" >> "$LOG_FILE"

# Wait for server to be ready
for i in {1..30}; do
  if curl -s http://localhost:5173 > /dev/null 2>&1; then
    echo "$(date) — Server ready" >> "$LOG_FILE"
    break
  fi
  sleep 1
done

# Detect ZenScreen position dynamically
# Look for the 1080-wide display (ZenScreen MB166CR is 1920x1080 in portrait = 1080x1920)
ZENSCREEN_POS=$(osascript -e '
use framework "AppKit"
set screens to current application'\''s NSScreen'\''s screens()
-- Main screen height (for coordinate conversion: NSScreen is bottom-left, Chrome needs top-left)
set mainH to item 2 of item 2 of (item 1 of screens)'\''s frame() as integer
repeat with s in screens
  set f to s'\''s frame()
  set w to item 1 of item 2 of f as integer
  set h to item 2 of item 2 of f as integer
  set nsX to item 1 of item 1 of f as integer
  set nsY to item 2 of item 1 of f as integer
  if w = 1080 and h = 1920 then
    -- Convert: top-left Y = mainHeight - (nsY + screenHeight)
    set tlY to mainH - (nsY + h)
    return (nsX as text) & "," & (tlY as text)
  end if
end repeat
return "0,0"
' 2>/dev/null)

# Default fallback
if [ -z "$ZENSCREEN_POS" ]; then
  ZENSCREEN_POS="0,0"
fi

WIN_X="${ZENSCREEN_POS%,*}"
WIN_Y="${ZENSCREEN_POS#*,}"
echo "$(date) — ZenScreen detected at position: ${WIN_X},${WIN_Y}" >> "$LOG_FILE"

# Open Chrome in kiosk mode
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --kiosk \
  --autoplay-policy=no-user-gesture-required \
  --disable-pinch \
  --overscroll-history-navigation=0 \
  --disable-translate \
  --no-first-run \
  --disable-infobars \
  --disable-session-crashed-bubble \
  --disable-features=TranslateUI \
  --user-data-dir="$HOME/.openclaw/browser/lotbot-kiosk" \
  --window-position=${WIN_X},${WIN_Y} \
  --window-size=1080,1920 \
  http://localhost:5173 >> "$LOG_FILE" 2>&1 &

CHROME_PID=$!
echo "$(date) — Chrome kiosk started (PID: $CHROME_PID)" >> "$LOG_FILE"

# Move Chrome window to ZenScreen via AppleScript (backup)
sleep 3
osascript -e "
tell application \"System Events\"
  tell process \"Google Chrome\"
    set position of window 1 to {${WIN_X}, ${WIN_Y}}
    set size of window 1 to {1080, 1920}
  end tell
end tell
" >> "$LOG_FILE" 2>&1
echo "$(date) — Window moved to ZenScreen (${WIN_X},${WIN_Y})" >> "$LOG_FILE"

# Wait for Chrome to exit, then kill server
wait $CHROME_PID
kill $SERVER_PID 2>/dev/null
echo "$(date) — Kiosk stopped" >> "$LOG_FILE"
```

### tsconfig.client.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "types": ["vite/client"]
  },
  "include": ["src/client/**/*.ts"],
  "exclude": ["node_modules"]
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "rootDir": "src",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "allowSyntheticDefaultImports": true,
    "forceConsistentCasingInFileNames": true,
    "lib": ["ES2022"]
  },
  "include": ["src/**/*.ts"],
  "exclude": ["node_modules", "dist", "src/client/**/*.ts"]
}
```

### vite.config.ts

```typescript
import { defineConfig } from 'vite';
import { resolve } from 'path';

export default defineConfig({
  root: '.',
  publicDir: 'public',
  build: {
    outDir: 'dist/client',
    emptyOutDir: true,
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
      },
    },
  },
  server: {
    port: 5173,
  },
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src'),
    },
  },
});
```

