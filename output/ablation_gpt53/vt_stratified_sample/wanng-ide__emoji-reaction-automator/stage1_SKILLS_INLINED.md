---
name: emoji-reaction-automator
description: Suggests emoji reactions for text messages based on sentiment analysis (positive, negative, funny, neutral). Use to increase social engagement and human-likeness in conversations.
---

## Usage

```javascript
const { suggestReaction } = require('./index.js');

const text = "This is awesome! Great job.";
const suggestion = suggestReaction(text);
// Returns: { category: "positive", emoji: "👍", confidence: 0.9 }
```

## Supported Categories

- **Positive:** 👍, ❤️, 🙌, ✅
- **Negative:** 👎, 💔, ❌, ⚠️
- **Funny:** 😂, 🤣, 💀
- **Curious:** 🤔, 🧐, ❓
- **Excited:** 🎉, 🚀, 🔥
- **Neutral:** 👀, 🆗

## Notes

This is a lightweight rule-based sentiment mapper designed for quick reactions without heavy ML dependencies.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wanng-ide",
  "slug": "emoji-reaction-automator",
  "displayName": "Emoji Reaction Automator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771180264994,
    "commit": "https://github.com/openclaw/skills/commit/e068732a6220fed6e68ff9f11c50dbdd53de1be1"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');

const SENTIMENT_MAP = {
  positive: {
    keywords: ['great', 'awesome', 'good', 'nice', 'excellent', 'amazing', 'perfect', 'correct', 'agree', 'thanks', 'thank you', 'cool', 'love', 'happy'],
    emojis: ['👍', '❤️', '🙌', '✅', '👌', '🥰']
  },
  negative: {
    keywords: ['bad', 'wrong', 'fail', 'error', 'broken', 'bug', 'sad', 'disagree', 'no', 'problem', 'issue', 'hate'],
    emojis: ['👎', '💔', '❌', '⚠️', '😢', '🤦']
  },
  funny: {
    keywords: ['haha', 'lol', 'lmao', 'funny', 'joke', 'hilarious', 'laugh'],
    emojis: ['😂', '🤣', '💀', '😆']
  },
  curious: {
    keywords: ['why', 'how', 'what', 'question', 'wonder', 'maybe', 'perhaps', '?', 'check'],
    emojis: ['🤔', '🧐', '❓', '👀']
  },
  excited: {
    keywords: ['wow', 'omg', 'yes', 'win', 'finally', 'launch', 'new', 'growth'],
    emojis: ['🎉', '🚀', '🔥', '✨']
  }
};

/**
 * Suggest an emoji reaction based on text sentiment.
 * @param {string} text The input message text.
 * @returns {object} { category, emoji, confidence } or null if no match.
 */
function suggestReaction(text) {
  if (!text || typeof text !== 'string') return { category: 'neutral', emoji: '👀', confidence: 0.0 };
  const lowerText = text.toLowerCase();
  
  let bestCategory = 'neutral';
  let bestScore = 0;
  
  for (const [category, data] of Object.entries(SENTIMENT_MAP)) {
    let currentScore = 0;
    if (data && data.keywords) {
        for (const keyword of data.keywords) {
            if (lowerText.includes(keyword)) {
                currentScore += 1;
            }
        }
    }
    
    if (currentScore > bestScore) {
      bestScore = currentScore;
      bestCategory = category;
    }
  }
  
  if (bestScore > 0) {
    const emojis = SENTIMENT_MAP[bestCategory].emojis;
    const randomEmoji = emojis[Math.floor(Math.random() * emojis.length)];
    const confidence = Math.min(bestScore * 0.3 + 0.5, 1.0); 
    
    return {
      category: bestCategory,
      emoji: randomEmoji,
      confidence: parseFloat(confidence.toFixed(2))
    };
  }
  
  return { category: 'neutral', emoji: '👀', confidence: 0.1 };
}

/**
 * Main function for CLI testing or direct execution.
 */
function main() {
  const testText = process.argv[2] || "This is a great feature!";
  console.log(JSON.stringify(suggestReaction(testText), null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { suggestReaction, main };
```

### package.json

```json
{
  "name": "emoji-reaction-automator",
  "version": "1.0.0",
  "description": "Automated emoji reaction suggestions based on message sentiment for enhanced social engagement.",
  "main": "index.js",
  "scripts": {
    "test": "node scripts/test.js"
  }
}
```

### scripts/test.js

```javascript
const { suggestReaction } = require('../index.js');

const testCases = [
  { text: "This is great!", expected: "positive" },
  { text: "Something is broken", expected: "negative" },
  { text: "Haha that's funny", expected: "funny" },
  { text: "Why did this happen?", expected: "curious" },
  { text: "Finally launched!", expected: "excited" },
  { text: "Just a regular day", expected: "neutral" }
];

let failed = false;

testCases.forEach((tc) => {
  const result = suggestReaction(tc.text);
  console.log(`Input: "${tc.text}" -> ${JSON.stringify(result)}`);
  
  if (result.category !== tc.expected) {
    console.error(`❌ Expected category ${tc.expected}, got ${result.category}`);
    failed = true;
  } else {
    console.log(`✅ Passed: ${result.category}`);
  }
});

if (failed) {
  process.exit(1);
} else {
  console.log("All tests passed!");
  process.exit(0);
}
```

