---
name: vibeclip
description: Generate AI music videos from melody audio + photo + prompt. Local Ollama (llama3.2:1b/phi3:mini) for scene desc, FFmpeg for morph/zoompan + waveform sync. Node/Express webapp, VPS deploy ready (port 3000). Demo: cd video-app && node index.js. Revenue SaaS: credits/ETH payments.
metadata:
  openclaw:
    requires:
      bins: [node, ollama, ffmpeg]
    install:
      - id: ollama-models
        kind: exec
        command: ollama pull llama3.2:1b phi3:mini

# VibeClip Skill

## Usage
POST /generate {audio, photo, prompt} → video.mp4

## Revenue Ready
- 0$ API costs.
- Add ETH payments to wallet.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gblockchainnetwork",
  "slug": "vibeclip",
  "displayName": "Video App",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771864454733,
    "commit": "https://github.com/openclaw/skills/commit/397686681aa15606c813bb5821c24ce88161c01f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771847997614,
      "commit": "https://github.com/openclaw/skills/commit/d1f70718febd25dca501f3b7492c2db71bf26a32"
    }
  ]
}
```

### index.js

```javascript
const express = require('express');
const multer = require('multer');
const ollama = require('ollama');
const { v4: uuidv4 } = require('uuid');
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

const app = express();
const PORT = 3000;

app.use(express.static('public'));
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: true, limit: '10mb' }));

const upload = multer({ dest: 'uploads/' });

if (!fs.existsSync('uploads')) fs.mkdirSync('uploads');
if (!fs.existsSync('outputs')) fs.mkdirSync('outputs');
if (!fs.existsSync('public')) fs.mkdirSync('public');

// Serve index.html
app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Generate
app.post('/generate', upload.fields([
  { name: 'audio', maxCount: 1 },
  { name: 'photo', maxCount: 1 }
]), async (req, res) => {
  try {
    const { prompt } = req.body;
    if (!prompt || !req.files.audio || !req.files.photo) {
      return res.status(400).json({ error: 'Missing audio, photo, or prompt' });
    }

    const audioPath = req.files.audio[0].path;
    const photoPath = req.files.photo[0].path;
    const id = uuidv4();
    const outputPath = path.join('outputs', `${id}.mp4`);

    // Generate scenes description with Ollama
    const scenesPrompt = `Create a detailed scene-by-scene description for a short music video synced to a melody. The video shows morphing/zoom/pan effects on one photo with audio waveform visualization at the bottom. User description/theme: "${prompt}". Output ONLY a markdown numbered list of 5 scenes with approximate timings (e.g. 0-10s: ...). Keep it vivid and matching the theme.`;

    const response = await ollama.chat({
      model: 'llama3.2:1b',
      messages: [
        { role: 'system', content: 'You are a creative music video director. Generate engaging scene descriptions.' },
        { role: 'user', content: scenesPrompt }
      ],
    });

    const scenesDesc = response.message.content;

    // Generate video with FFmpeg
    const args = [
      '-loop', '1', '-tune', 'stillimage', '-i', photoPath,
      '-i', audioPath,
      '-filter_complex',
      `[0:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,zoompan=z='min(zoom+0.001,1.5)':d=250:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':fps=30[photo]; 
       [1:a]showwaves=s=1280x120:mode=line:colors=00ff00:scale=log:draw=full[wave]; 
       [photo][wave]overlay=0:H-h-10[outv]`,
      '-map', '[outv]', '-map', '1:a',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
      '-shortest', '-y', outputPath
    ];

    const ffmpegProc = spawn('ffmpeg', args, { stdio: 'pipe' });

    ffmpegProc.on('close', (code) => {
      if (code === 0) {
        // Cleanup inputs
        fs.unlinkSync(audioPath);
        fs.unlinkSync(photoPath);
        res.json({ 
          success: true, 
          scenes: scenesDesc, 
          videoUrl: `/outputs/${id}.mp4`,
          downloadUrl: `/download/${id}.mp4`
        });
      } else {
        fs.unlinkSync(audioPath);
        fs.unlinkSync(photoPath);
        res.status(500).json({ error: 'FFmpeg failed to generate video' });
      }
    });

    ffmpegProc.stderr.on('data', (data) => {
      console.error(`FFmpeg stderr: ${data}`);
    });

  } catch (error) {
    console.error(error);
    res.status(500).json({ error: error.message });
  }
});

// Download video
app.get('/download/:id.mp4', (req, res) => {
  const filePath = path.join(__dirname, 'outputs', `${req.params.id}.mp4`);
  if (fs.existsSync(filePath)) {
    res.download(filePath);
  } else {
    res.status(404).send('Video not found');
  }
});

app.listen(PORT, '0.0.0.0', () => {
  console.log(`Video App Prototype running at http://localhost:${PORT}`);
});
```

### package.json

```json
{
  "name": "video-app",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "express": "^5.2.1",
    "multer": "^2.0.2",
    "ollama": "^0.6.3",
    "uuid": "^13.0.0"
  }
}
```

### public/index.html

```html
<!DOCTYPE html>
<html>
<head>
  <title>Video App Prototype</title>
  <style>
    body { font-family: Arial; max-width: 800px; margin: auto; padding: 20px; }
    form { border: 1px solid #ccc; padding: 20px; }
    input, textarea, button { display: block; margin: 10px 0; width: 100%; }
    #result { margin-top: 20px; }
    video { width: 100%; max-width: 640px; }
    pre { white-space: pre-wrap; background: #f4f4f4; padding: 10px; border-radius: 5px; }
  </style>
</head>
<body>
  <h1>🎵 Video App Prototype</h1>
  <p>Upload melody audio, photo, and prompt to generate scenes description and synced video clip (photo morph + waveform).</p>
  
  <form id="genForm" enctype="multipart/form-data">
    <label>Audio (mp3/wav):</label>
    <input type="file" name="audio" accept="audio/*" required>
    
    <label>Photo (jpg/png):</label>
    <input type="file" name="photo" accept="image/*" required>
    
    <label>Prompt (theme/desc):</label>
    <textarea name="prompt" placeholder="e.g. romantic sunset guitar melody" required rows="3"></textarea>
    
    <button type="submit">Generate Scenes & Video</button>
  </form>
  
  <div id="result"></div>

  <script>
    document.getElementById('genForm').addEventListener('submit', async (e) => {
      e.preventDefault();
      const formData = new FormData(e.target);
      const resultDiv = document.getElementById('result');
      resultDiv.innerHTML = '<p>Generating...</p>';

      try {
        const res = await fetch('/generate', {
          method: 'POST',
          body: formData
        });
        const data = await res.json();
        if (data.success) {
          resultDiv.innerHTML = `
            <h3>Scenes Description:</h3>
            <pre>${data.scenes}</pre>
            <h3>Video:</h3>
            <video controls src="${data.videoUrl}"></video>
            <a href="${data.downloadUrl}" download>Download MP4</a>
          `;
        } else {
          resultDiv.innerHTML = `<p>Error: ${data.error}</p>`;
        }
      } catch (err) {
        resultDiv.innerHTML = `<p>Error: ${err.message}</p>`;
      }
    });
  </script>
</body>
</html>
```

