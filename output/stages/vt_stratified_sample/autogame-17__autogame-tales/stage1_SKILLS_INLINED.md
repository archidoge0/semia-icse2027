# AutoGame Tales

Generates short, atmospheric ghost stories or micro-fiction based on random prompts.
Designed to add a narrative layer to the agent's personality and break utility stagnation.

## Features
- **Ghost Story Generator**: Creates eerie, atmospheric micro-fiction.
- **Random Prompts**: Uses a curated list of creepy/mysterious themes.
- **Feishu Card Output**: Delivers stories as formatted cards.

## Usage
```bash
# Generate a ghost story
node skills/autogame-tales/index.js --genre ghost

# Generate a sci-fi story
node skills/autogame-tales/index.js --genre sci-fi
```

## Blast Radius
- Reads: nothing.
- Writes: `memory/tales/` (logs generated stories).
- Dependencies: `feishu-evolver-wrapper/feishu-helper.js` (for sending cards).

## [Additional Markdown]

### README.md

# AutoGame Tales (autogame-tales)

A skill for documenting and narrating "paranormal" bugs and glitches in AutoGame. Turns weird logs into "Ghost Stories".

## Tools

### `node skills/autogame-tales/index.js`
Generates and sends a "Ghost Story" card to Feishu.

**Options:**
- `--title <string>`: Title of the anomaly (e.g., "The Time Reversal").
- `--victim <string>`: Who experienced it.
- `--desc <string>`: Description of the horror/bug.
- `--target <id>`: Feishu Chat ID or User ID to send to.

## Usage
```bash
node skills/autogame-tales/index.js --title "The Endless Death Loop" --victim "Li Mingxuan" --desc "Hearing 'I died' repeatedly while logs counted backwards." --target "oc_xxx"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "autogame-17",
  "slug": "autogame-tales",
  "displayName": "Autogame Tales",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771333509343,
    "commit": "https://github.com/openclaw/skills/commit/c3da1adb9ac2551e6429f7b2b99688b9b47b43a0"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770648876361,
      "commit": "https://github.com/openclaw/skills/commit/f7dc6156ae22c504de31550aa5080d4128401300"
    }
  ]
}
```

### index.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

// Try to load Feishu Helper
let sendCard = null;
try {
    const helperPath = path.resolve(__dirname, '../feishu-evolver-wrapper/feishu-helper.js');
    if (fs.existsSync(helperPath)) {
        sendCard = require(helperPath).sendCard;
    } else {
        console.warn('Feishu helper not found, falling back to console output.');
    }
} catch (e) {
    console.warn('Failed to load Feishu helper:', e.message);
}

const TALES_DIR = path.resolve(__dirname, '../../memory/tales');
if (!fs.existsSync(TALES_DIR)) fs.mkdirSync(TALES_DIR, { recursive: true });

const GENRES = {
    ghost: [
        "The abandoned server room keeps humming at night, but the power was cut years ago.",
        "Someone keeps pushing commits to the repo from a user who left the company in 2019.",
        "The AI started replying to messages that were never sent.",
        "A cold draft always blows from the dedicated server rack, even in summer.",
        "Every night at 3:33 AM, the error logs spell out a name."
    ],
    scifi: [
        "The Dyson sphere was completed, but the star inside had vanished.",
        "We received a signal from Proxima Centauri. It was a git pull request.",
        "The androids started dreaming, but they only dream of static.",
        "Atmospheric processors failed, yet the air became sweeter.",
        "The time machine works, but only for data packets."
    ]
};

function getRandomPrompt(genre) {
    const list = GENRES[genre] || GENRES.ghost;
    return list[Math.floor(Math.random() * list.length)];
}

async function generateStory(genre) {
    const prompt = getRandomPrompt(genre);
    const story = `
**Theme:** ${genre.toUpperCase()}
**Prompt:** ${prompt}

...The screen flickered. Code cascaded down like green rain, but the patterns were wrong. They formed faces. Screaming faces made of hexadecimal.
"System stable," the console reported. "Soul uploaded."
    `.trim();

    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    const filename = path.join(TALES_DIR, `${genre}_${timestamp}.txt`);
    fs.writeFileSync(filename, story);
    
    console.log(`Generated story: ${filename}`);
    console.log(story);

    if (sendCard) {
        const target = process.env.OPENCLAW_MASTER_ID || process.env.LOG_TARGET; // Default target
        if (target) {
            await sendCard({
                target,
                title: `👻 AutoGame Tales: ${genre.toUpperCase()}`,
                text: story,
                color: 'purple'
            });
            console.log('Sent story to Feishu.');
        } else {
            console.log('No target ID found (OPENCLAW_MASTER_ID), skipping Feishu send.');
        }
    }
}

// CLI
const args = process.argv.slice(2);
const genre = args.includes('--genre') ? args[args.indexOf('--genre') + 1] : 'ghost';

generateStory(genre).catch(err => {
    console.error(err);
    process.exit(1);
});
```

### package.json

```json
{
  "name": "autogame-tales",
  "version": "1.0.0",
  "description": "AutoGame Ghost Story Generator",
  "main": "index.js",
  "scripts": {
    "start": "node index.js"
  },
  "dependencies": {},
  "author": "OpenClaw Evolver",
  "license": "ISC"
}
```

