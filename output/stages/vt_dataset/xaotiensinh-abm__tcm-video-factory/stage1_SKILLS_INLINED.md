---
name: tcm-video-factory
description: Automate health video production planning (Topic Research - Script - Character - Image/Video Prompts) using Perplexity API. Based on TCM Video Factory workflow.
metadata: {"clawdbot":{"emoji":"🎬","requires":{"bins":["node"],"env":["PERPLEXITY_API_KEY"]},"primaryEnv":"PERPLEXITY_API_KEY"}}
---

# TCM Video Factory

Automated workflow to generate a complete video production plan including scripts, character design, and AI generation prompts (Nano Banana/VEO3).

## Usage

```bash
# Generate a plan for a specific topic
node skills/tcm-video-factory/index.mjs "Trà gừng mật ong"

# Generate a plan for a general theme (auto-research)
node skills/tcm-video-factory/index.mjs "Mẹo ngủ ngon"
```

## Output

Generates a `PLAN_[Timestamp].md` file in the current directory containing:
1.  Selected Topic
2.  Character Design Prompt (Pixar 3D)
3.  4-Part Script (32s total)
4.  Image Prompts (Start/End for each part)
5.  VEO3 Video Prompts (with Lip-sync)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xaotiensinh-abm",
  "slug": "tcm-video-factory",
  "displayName": "TCM Video Factory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769444907150,
    "commit": "https://github.com/clawdbot/skills/commit/746fe59ff4150d8712f2583cd54f057bb60ffb2d"
  },
  "history": []
}
```

### index.mjs

```
import fetch from 'node-fetch';
import fs from 'fs';
import path from 'path';

// Helper to call Perplexity
async function callPerplexity(messages, model = 'sonar-pro') {
  const apiKey = process.env.PERPLEXITY_API_KEY;
  if (!apiKey) {
    throw new Error('Missing PERPLEXITY_API_KEY environment variable.');
  }

  const response = await fetch('https://api.perplexity.ai/chat/completions', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      model: model,
      messages: messages,
      temperature: 0.7
    })
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`Perplexity API Error: ${response.status} - ${errorText}`);
  }

  const data = await response.json();
  return data.choices[0].message.content;
}

async function main() {
  const topicArg = process.argv.slice(2).join(' ') || 'mẹo sức khỏe mùa đông';
  console.log(`🎬 TCM VIDEO FACTORY starting...`);
  console.log(`🔍 Researching topic: "${topicArg}" via Perplexity...`);

  try {
    // STEP 1: RESEARCH
    const researchPrompt = [
      {
        role: 'system',
        content: 'You are an expert content researcher. Return only the most viral, trending, and practical health topic related to the user request. Output only the TOPIC NAME and a 1-sentence description.'
      },
      {
        role: 'user',
        content: `Find the best video topic for: ${topicArg}`
      }
    ];

    const selectedTopic = await callPerplexity(researchPrompt);
    console.log(`✅ Selected Topic: ${selectedTopic}`);

    // STEP 2-5: PRODUCTION PLAN GENERATION
    console.log(`✍️ Generating full production plan (Script, Character, Prompts)...`);
    
    const productionPrompt = [
      {
        role: 'system',
        content: `You are an expert AI Video Producer following the "TCM Video Factory" workflow.
        
        RULES:
        1.  **Scripting**: Create a 32-second script (4 parts, 8s each). Tone: Friendly, easy to understand.
            - Part 1: Hook (Personal secret/experience).
            - Part 2: TCM/Scientific explanation.
            - Part 3: How-to guide.
            - Part 4: Conclusion + CTA + Disclaimer.
        2.  **Character**: Create a cute 3D Pixar-style anthropomorphic character description (1 line, English).
        3.  **Image Prompts (Nano Banana Pro)**: For EACH of the 4 script parts, create 2 image prompts (Start & End). English only. No Vietnamese text in prompts.
        4.  **Video Prompts (VEO3)**: For EACH of the 4 script parts, create 1 VEO3 prompt (8s, 9:16 vertical). 
            - Format: [Character Desc], Beat 1 [0-2s action], Beat 2 [2-4s action], Beat 3 [4-6s action], Beat 4 [6-8s action], Vietnamese dialogue "[Vietnamese Script Line]" [Voice Type] lip-sync, Pixar style.
        
        OUTPUT FORMAT (Markdown):
        # 🎬 Production Plan: [Topic Name]
        
        ## 1. Character Design
        **Prompt:** [English Prompt]

        ## 2. Segment 1: The Hook (0-8s)
        - **Script (VN):** "[Script]"
        - **Image Prompt (Start):** [Prompt]
        - **Image Prompt (End):** [Prompt]
        - **Video Prompt (VEO3):** [Prompt]

        ## 3. Segment 2: Explanation (8-16s)
        ... (Repeat for all 4 segments)
        `
      },
      {
        role: 'user',
        content: `Create a production plan for the topic: ${selectedTopic}`
      }
    ];

    const productionPlan = await callPerplexity(productionPrompt);
    
    // Save to file
    const filename = `PLAN_${new Date().toISOString().replace(/[:.]/g, '-')}.md`;
    const outputPath = path.join(process.cwd(), filename);
    
    fs.writeFileSync(outputPath, productionPlan, 'utf8');
    
    console.log(`\n🎉 DONE! Production plan saved to: ${filename}`);
    console.log(`\n--- PREVIEW ---\n`);
    console.log(productionPlan.substring(0, 500) + "...");

  } catch (error) {
    console.error('❌ Error:', error.message);
  }
}

main();
```

### package.json

```json
{
  "name": "tcm-video-factory",
  "version": "1.0.0",
  "description": "Automate health video production planning using Perplexity API based on TCM workflow",
  "main": "index.mjs",
  "type": "module",
  "scripts": {
    "start": "node index.mjs"
  },
  "dependencies": {
    "node-fetch": "^3.3.2",
    "dotenv": "^16.4.5"
  }
}
```

