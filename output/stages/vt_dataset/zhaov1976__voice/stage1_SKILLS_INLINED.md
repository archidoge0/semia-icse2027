# Voice Skill

The Voice skill provides enhanced text-to-speech functionality using edge-tts, allowing you to convert text to spoken audio with multiple playback options.

## Features

- Text-to-speech conversion using Microsoft Edge's TTS engine
- Support for various voice options and audio settings
- Direct playback of generated audio
- Automatic cleanup of temporary audio files
- Integration with the MEDIA system for audio playback

## Installation

Before using this skill, you need to install the required dependency:

```bash
pip3 install edge-tts
```

Or use the skill's install action:

```javascript
await skill.execute({ action: 'install' });
```

## Usage

### Direct Speaking (Recommended)

Speak text directly without storing to file:

```javascript
const result = await skill.execute({
  action: 'speak',  // New improved action
  text: 'Hello, how are you today?'
});
// Audio is played directly and temporary file is cleaned up automatically
```

### Text-to-Speech with File Generation

Convert text to speech with default settings:

```javascript
const result = await skill.execute({
  action: 'tts',
  text: 'Hello, how are you today?'
});
// Returns a MEDIA link to the audio file
```

With direct playback:

```javascript
const result = await skill.execute({
  action: 'tts',
  text: 'Hello, how are you today?',
  playImmediately: true  // Plays the audio immediately after generation
});
```

With custom options:

```javascript
const result = await skill.execute({
  action: 'tts',
  text: 'This is a sample of voice customization.',
  options: {
    voice: 'zh-CN-XiaoxiaoNeural',
    rate: '+10%',
    volume: '-5%',
    pitch: '+10Hz'
  }
});
```

### Play Existing Audio File

Play an existing audio file:

```javascript
const result = await skill.execute({
  action: 'play',
  filePath: '/path/to/audio/file.mp3'
});
```

### List Available Voices

Get a list of available voices:

```javascript
const result = await skill.execute({
  action: 'voices'
});
```

### Cleanup Temporary Files

Clean up temporary audio files older than 1 hour (default):

```javascript
const result = await skill.execute({
  action: 'cleanup'
});
```

Or specify a custom age threshold:

```javascript
const result = await skill.execute({
  action: 'cleanup',
  options: {
    hoursOld: 2  // Clean files older than 2 hours
  }
});
```

## Options

The following options are available for text-to-speech:

- `voice`: The voice to use (default: 'zh-CN-XiaoxiaoNeural')
- `rate`: Speech rate adjustment (default: '+0%')
- `volume`: Volume adjustment (default: '+0%')
- `pitch`: Pitch adjustment (default: '+0Hz')

## Supported Voices

Edge-TTS supports many voices in different languages:
- Chinese: zh-CN-XiaoxiaoNeural, zh-CN-YunxiNeural, zh-CN-YunyangNeural
- English (US): en-US-Standard-C, en-US-Standard-D, en-US-Wavenet-F
- English (UK): en-GB-Standard-A, en-GB-Wavenet-A
- Japanese: ja-JP-NanamiNeural
- Korean: ko-KR-SunHiNeural
- And many more...

## File Management

- Audio files are temporarily stored in the `temp` directory
- Files are automatically cleaned up after 1 hour (default)
- Direct speaking option cleans up files after 5 seconds

## Requirements

- Python 3.x
- pip package manager
- edge-tts library (install via `pip3 install edge-tts`)

## [Additional Markdown]

### CHANGELOG.md

# Voice Skill - Changelog

## v1.1.0 - 2026-02-03
### 新增功能
- 新增 `speak` 动作：直接播放语音，无需先生成文件
- 新增 `play` 动作：播放现有音频文件
- 新增 `voices` 动作：列出可用语音

### 改进
- 优化语音播放体验，支持直接播放
- 改进临时文件管理，更及时清理
- 默认使用中文语音 `zh-CN-XiaoxiaoNeural`
- 减少临时文件保留时间至1小时（默认）

### 修复
- 解决了语音生成与播放不连贯的问题
- 优化错误处理和用户反馈

### 文档更新
- 更新 SKILL.md 说明文档
- 添加新功能使用示例

### README.md

# Enhanced Voice Skill for OpenClaw

An improved text-to-speech skill that provides seamless voice generation and playback using Microsoft Edge's TTS engine.

## Features

- **Direct Speech Playback**: Speak text immediately without storing to file
- **Multiple Voice Support**: Supports various languages and voice types
- **Easy Integration**: Simple API for text-to-speech conversion
- **Automatic Cleanup**: Temporary files are automatically managed
- **Cross-platform**: Works on macOS, Windows, and Linux

## Installation

```bash
pip3 install edge-tts
```

## Usage

### Direct Speech (Recommended)
```javascript
await skill.execute({
  action: 'speak',
  text: 'Hello, this is played directly!'
});
```

### Generate and Store Audio
```javascript
await skill.execute({
  action: 'tts',
  text: 'Hello, this will be saved to a file.',
  playImmediately: true  // Optionally play immediately
});
```

### Available Voices
```javascript
const voices = await skill.execute({ action: 'voices' });
```

## Actions

- `speak`: Convert text to speech and play directly
- `tts`: Convert text to speech and save to file
- `play`: Play an existing audio file
- `voices`: List available voices
- `cleanup`: Remove old temporary files
- `install`: Install dependencies

## Configuration

- `voice`: Voice type (default: 'zh-CN-XiaoxiaoNeural')
- `rate`: Speech rate (default: '+0%')
- `volume`: Volume level (default: '+0%')
- `pitch`: Pitch adjustment (default: '+0Hz')

## Requirements

- Python 3.x with edge-tts package
- System audio player (afplay on macOS, powershell on Windows, aplay on Linux)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhaov1976",
  "slug": "voice",
  "displayName": "Voice",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770133962546,
    "commit": "https://github.com/clawdbot/skills/commit/239ea38a404a94aaf065331741d39eaa3009b063"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769935394104,
      "commit": "https://github.com/clawdbot/skills/commit/50d30c2ed430cfec829d83d1874705bd2755bf06"
    }
  ]
}
```

### example.js

```javascript
// Example usage of the Voice skill

async function example() {
  // Import the Voice skill
  const VoiceSkill = require('./index.js');
  const skill = new VoiceSkill();

  try {
    // Basic text-to-speech
    console.log('Creating basic speech...');
    let result = await skill.execute({
      action: 'tts',
      text: 'Hello, this is a demonstration of the voice skill.'
    });
    console.log(result.message);
    console.log('Media link:', result.media);

    // Advanced text-to-speech with options
    console.log('\nCreating speech with custom options...');
    result = await skill.execute({
      action: 'tts',
      text: 'This speech has custom speed and volume settings.',
      options: {
        voice: 'en-US-Wavenet-F',
        rate: '+20%',
        volume: '+10%'
      }
    });
    console.log(result.message);
    console.log('Media link:', result.media);

    // Clean up temporary files
    console.log('\nCleaning up temporary files...');
    result = await skill.execute({
      action: 'cleanup',
      options: {
        hoursOld: 1  // Only clean files older than 1 hour
      }
    });
    console.log(result.message);

  } catch (error) {
    console.error('Error during execution:', error.message);
  }
}

// Uncomment the next line to run the example
// example();

module.exports = VoiceSkill;
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');
const { exec, spawn } = require('child_process');
const util = require('util');

const execAsync = util.promisify(exec);

class ImprovedVoiceSkill {
  constructor() {
    this.name = 'voice';
    this.description = 'Enhanced text-to-speech functionality using edge-tts with direct playback';
    this.dependencies = ['edge-tts'];
  }

  /**
   * Converts text to speech using edge-tts and optionally plays it directly
   * @param {string} text - The text to convert to speech
   * @param {Object} options - Options for the TTS
   * @param {boolean} playImmediately - Whether to play the audio immediately after generation
   * @returns {Promise<Object>} Result object with success status, message and media link
   */
  async textToSpeech(text, options = {}, playImmediately = false) {
    // Set default options
    const {
      voice = 'zh-CN-XiaoxiaoNeural',  // Default to Chinese voice
      output = null,
      rate = '+0%',
      volume = '+0%',
      pitch = '+0Hz'
    } = options;

    // Validate input
    if (!text || typeof text !== 'string') {
      throw new Error('Text is required and must be a string');
    }

    // Create a temporary file for the output
    const tempDir = path.join(__dirname, '..', '..', 'temp');
    if (!fs.existsSync(tempDir)) {
      fs.mkdirSync(tempDir, { recursive: true });
    }

    const outputFileName = output || path.join(tempDir, `tts_${Date.now()}.mp3`);
    
    // Build the edge-tts command
    const cmd = [
      'edge-tts',
      '--text', `"${text.replace(/"/g, '\\"')}"`,
      '--write-media', outputFileName,
      '--voice', voice,
      '--rate', rate,
      '--volume', volume,
      '--pitch', pitch
    ].join(' ');

    try {
      // Execute the edge-tts command
      await execAsync(cmd);
      
      // Verify the file was created
      if (!fs.existsSync(outputFileName)) {
        throw new Error(`Failed to create audio file at ${outputFileName}`);
      }

      // Play immediately if requested
      let playResult = null;
      if (playImmediately) {
        playResult = await this.playAudio(outputFileName);
      }

      return {
        success: true,
        message: `Text-to-speech completed successfully${playImmediately ? ' and played' : ''}`,
        media: `MEDIA: ${outputFileName}`,
        filePath: outputFileName,
        played: playImmediately,
        playResult: playResult
      };
    } catch (error) {
      throw new Error(`Text-to-speech failed: ${error.message}`);
    }
  }

  /**
   * Plays an audio file directly using system player
   * @param {string} filePath - Path to the audio file to play
   * @returns {Promise<Object>} Play result
   */
  async playAudio(filePath) {
    return new Promise((resolve, reject) => {
      if (!fs.existsSync(filePath)) {
        reject(new Error(`Audio file does not exist: ${filePath}`));
        return;
      }

      // Determine the appropriate player based on OS
      let player;
      let playerArgs;

      if (process.platform === 'darwin') { // macOS
        player = 'afplay';
        playerArgs = [filePath];
      } else if (process.platform === 'win32') { // Windows
        player = 'powershell';
        playerArgs = ['-c', `(New-Object Media.SoundPlayer "${filePath}").PlaySync();`];
      } else { // Linux and others
        player = 'aplay';
        playerArgs = [filePath];
      }

      const playProcess = spawn(player, playerArgs);

      playProcess.on('close', (code) => {
        if (code === 0) {
          resolve({ success: true, message: `Audio played successfully` });
        } else {
          reject(new Error(`Audio playback failed with code: ${code}`));
        }
      });

      playProcess.on('error', (err) => {
        reject(new Error(`Audio playback error: ${err.message}`));
      });
    });
  }

  /**
   * Cleans up temporary audio files older than specified time
   * @param {number} hoursOld - Files older than this many hours will be cleaned up
   * @returns {Promise<number>} Number of files removed
   */
  async cleanupTempFiles(hoursOld = 1) { // Reduce default cleanup time to 1 hour
    const tempDir = path.join(__dirname, '..', '..', 'temp');
    if (!fs.existsSync(tempDir)) {
      return 0;
    }

    const cutoffTime = Date.now() - (hoursOld * 60 * 60 * 1000);
    const files = fs.readdirSync(tempDir);
    let removedCount = 0;

    for (const file of files) {
      const filePath = path.join(tempDir, file);
      const stat = fs.statSync(filePath);
      
      if (stat.isFile() && file.match(/\.(mp3|wav|ogg)$/) && stat.mtime.getTime() < cutoffTime) {
        try {
          fs.unlinkSync(filePath);
          removedCount++;
        } catch (err) {
          console.warn(`Could not remove file ${filePath}: ${err.message}`);
        }
      }
    }

    return removedCount;
  }

  /**
   * Speaks text directly without saving to file
   * @param {string} text - The text to speak
   * @param {Object} options - Options for the TTS
   * @returns {Promise<Object>} Result object
   */
  async speakDirect(text, options = {}) {
    // For direct speaking, we'll create a temporary file and play it immediately
    const result = await this.textToSpeech(text, options, true);
    
    // Schedule cleanup of the temp file after a short time
    setTimeout(() => {
      if (fs.existsSync(result.filePath)) {
        fs.unlink(result.filePath, (err) => {
          if (err) console.error(`Error removing temp file: ${err.message}`);
        });
      }
    }, 5000); // Clean up after 5 seconds
    
    return result;
  }

  /**
   * Installs the required dependencies
   * @returns {Promise<void>}
   */
  async installDependencies() {
    try {
      await execAsync('pip3 install edge-tts');
      console.log('Successfully installed edge-tts');
    } catch (error) {
      console.error('Failed to install edge-tts:', error.message);
      throw error;
    }
  }

  /**
   * Main execution function for the skill
   * @param {Object} params - Parameters for the skill
   * @returns {Promise<Object>} Result of the operation
   */
  async execute(params) {
    const { action, text, options, playImmediately = false } = params;

    switch (action) {
      case 'tts':
        if (!text) {
          throw new Error('Text is required for text-to-speech');
        }
        
        const result = await this.textToSpeech(text, options, playImmediately);
        return result;

      case 'speak':
        if (!text) {
          throw new Error('Text is required for speaking');
        }
        
        const speakResult = await this.speakDirect(text, options);
        return speakResult;

      case 'play':
        if (!params.filePath) {
          throw new Error('File path is required for playing audio');
        }
        
        const playResult = await this.playAudio(params.filePath);
        return {
          success: true,
          message: 'Audio played successfully',
          playResult
        };

      case 'cleanup':
        const hoursOld = options?.hoursOld || 1; // Default to 1 hour
        const cleaned = await this.cleanupTempFiles(hoursOld);
        return {
          success: true,
          message: `Cleaned up ${cleaned} temporary audio files`
        };

      case 'install':
        await this.installDependencies();
        return {
          success: true,
          message: 'Dependencies installed successfully'
        };

      case 'voices':
        // Return a list of available voices
        return {
          success: true,
          message: 'Available voices',
          voices: [
            'zh-CN-XiaoxiaoNeural', 'zh-CN-YunxiNeural', 'zh-CN-YunyangNeural',
            'en-US-Standard-C', 'en-US-Standard-D', 'en-US-Wavenet-F',
            'ja-JP-NanamiNeural', 'ko-KR-SunHiNeural'
          ]
        };

      default:
        throw new Error(`Unknown action: ${action}. Available actions: tts, speak, play, cleanup, install, voices`);
    }
  }
}

module.exports = ImprovedVoiceSkill;
```

### package.json

```json
{
  "name": "openclaw-voice-skill",
  "version": "1.1.0",
  "description": "Enhanced voice skill for OpenClaw providing improved text-to-speech functionality with direct playback",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "openclaw",
    "skill",
    "voice",
    "tts",
    "text-to-speech",
    "audio",
    "playback"
  ],
  "author": "zhaov1976",
  "license": "MIT",
  "dependencies": {
    "edge-tts": "^1.0.0"
  }
}
```

### skill.json

```json
{
  "id": "voice",
  "name": "Voice",
  "version": "1.0.0",
  "description": "Text-to-speech functionality using edge-tts",
  "author": "OpenClaw User",
  "license": "MIT",
  "tags": [
    "tts",
    "voice",
    "audio",
    "text-to-speech",
    "edge-tts"
  ],
  "dependencies": {
    "pip": [
      "edge-tts"
    ]
  },
  "files": [
    "index.js",
    "SKILL.md",
    "package.json",
    "example.js"
  ],
  "entryPoint": "index.js"
}
```

