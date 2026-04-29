# TogetherAI TTS

Text-to-speech using TogetherAI API with MiniMax speech-2.6-turbo model.

## Usage

```bash
cd /home/marc/clawd/skills/togetherai_tts
node index.js "your text here" output.mp3
```

## Configuration

Set these in `.env`:
- `TOGETHERAI_API_KEY`: Your TogetherAI API key
- `TOGETHERAI_MODEL`: Model to use (default: minimax/speech-2.6-turbo)
- `TTS_FORMAT`: Output format (default: mp3)
- `TTS_VOICE`: Voice to use (default: default)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "marcus20232023",
  "slug": "togetherai-tts",
  "displayName": "Togetherai Tts",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771646605342,
    "commit": "https://github.com/openclaw/skills/commit/4d5776936d6bfb0a843a52a1f29754cefeaa1bef"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771646579353,
      "commit": "https://github.com/openclaw/skills/commit/17c85883740b67b97ba8216a6331ba1648fdb94b"
    }
  ]
}
```

### index.js

```javascript
const axios = require('axios');
const fs = require('fs');
const dotenv = require('dotenv');
dotenv.config();

const apiKey = process.env.TOGETHERAI_API_KEY;
const model = process.env.TOGETHERAI_MODEL;
const format = process.env.TTS_FORMAT;
const voice = process.env.TTS_VOICE;

async function generateTTS(text, outputFile) {
  try {
    const response = await axios.post(
      'https://api.together.ai/v1/audio/speech',
      {
        text,
        model,
        voice,
        format,
      },
      {
        headers: {
          'Authorization': `Bearer ${apiKey}`,
        },
      }
    );

    const audioData = response.data.audio;
    fs.writeFileSync(outputFile, Buffer.from(audioData, 'base64'));

    console.log(`TTS generated and saved to ${outputFile}`);
  } catch (error) {
    console.error('Error generating TTS:', error);
  }
}

if (process.argv.length < 4) {
  console.error('Usage: node index.js <text> <output_file>');
  process.exit(1);
}

const text = process.argv[2];
const outputFile = process.argv[3];

generateTTS(text, outputFile);
```

### package.json

```json
{"name":"togetherai_tts","version":"1.0.1","description":"Text-to-speech using TogetherAI API with MiniMax speech-2.6-turbo model","main":"index.js","scripts":{},"keywords":["tts","speech","togetherai","minimax"],"author":"Marc","license":"MIT","dependencies":{"axios":"^1.6.0","dotenv":"^16.3.1"}}
```

