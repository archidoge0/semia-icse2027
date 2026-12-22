---
name: personality-dynamics
description: Dynamic personality evolution for OpenClaw agents. Learn interaction patterns, adapt tone, and mode switching.
metadata: { "openclaw": { "requires": { "bins": ["node"], "files": ["SOUL.md", "MEMORY.md"] } } }
---

# Personality Dynamics

Transform your OpenClaw agent from a static assistant into a dynamic companion that learns your preferences and adapts to your communication style.

## What It Does

### 1. Pattern Recognition
Tracks how you interact:
- Communication style (bullet points vs paragraphs)
- Response preferences (autonomous vs ask first)
- Engagement topics (what excites you vs bores you)

### 2. Mode Switching
Explicit personas for different contexts:
- **Professional Mode** — Work communications, formal contexts
- **Creative Mode** — Brainstorming, building, experimental
- **Casual Mode** — Late night, relaxed, friendly banter
- **Focus Mode** — Minimal chatter, maximum efficiency

### 3. Auto-Evolution
Weekly analysis generates suggestions for SOUL.md updates.

## Quick Start

```bash
# Initialize
npx personality-dynamics init

# Generate AI-powered persona
npx personality-dynamics generate
```

## Commands

- `init` - Initialize PERSONA folder
- `generate` - AI-powered persona generation
- `analyze` - Analyze session patterns
- `report` - Weekly evolution report
- `mode [set/get]` - Switch personality modes

## Configuration

Enable via OpenClaw config:

```json
{
  "personality": {
    "enabled": true,
    "evolution_frequency": "weekly"
  }
}
```

## License

MIT

## [Additional Markdown]

### README.md

# Persona Evolution

🎭 Dynamic personality evolution for OpenClaw agents. Create rich, personalized AI companions that learn and grow with your relationship.

## Features

- **AI-Powered Persona Generation** - Generate 4,000+ word character bibles using Claude/Opus
- **Interactive Onboarding** - Guided setup without editing files
- **Ongoing Expansion** - Add depth through conversation prompts
- **Automatic Evolution** - Pattern recognition and weekly insights
- **Mode Switching** - Professional/Creative/Casual/Focus personas
- **Rich Persona Examples** - Warm Professional, Challenger, and more styles

## Quick Start

```bash
# Install
clawhub install persona-evolution

# Generate rich AI persona
npx persona-evolution generate-demo

# Or interactive setup
npx persona-evolution onboard
```

## Commands

| Command | Description |
|---------|-------------|
| `generate` | AI-powered rich persona generation |
| `onboard` | Interactive guided setup |
| `expand` | Add depth via conversation |
| `analyze` | Analyze session patterns (auto via heartbeat) |
| `report` | Generate weekly evolution report |
| `mode [set/get]` | Switch personality modes |

## Documentation

See [SKILL.md](SKILL.md) for complete documentation.

## Example Personas

- **Warm Professional** - Default helpful companion
- **Challenger** - Direct, witty, sees through excuses
- **Spunky/Female** - Sharp, playful, challenging with charm

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ngmeyer",
  "slug": "personality-dynamics",
  "displayName": "Personality Dynamics",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771046286884,
    "commit": "https://github.com/openclaw/skills/commit/448eba2ae5df289160cc8d94b62580d8d1966707"
  },
  "history": []
}
```

### analyze-session.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution Skill - Session Analyzer
 * 
 * Analyzes conversation patterns after each session
 * Updates evolves/ files with detected patterns
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');
const EVOLVES_DIR = join(PERSONA_DIR, 'evolves');

// Ensure directories exist
if (!existsSync(EVOLVES_DIR)) {
  mkdirSync(EVOLVES_DIR, { recursive: true });
}

// Default analysis structure
const defaultAnalysis = {
  session_count: 0,
  last_updated: new Date().toISOString(),
  communication_style: {
    preferred_format: 'mixed',
    detail_level: 'balanced',
    response_latency: 'considered'
  },
  engagement_signals: {
    enthusiasm_topics: [],
    disengagement_topics: [],
    humor_receptivity: 0.5
  },
  trust_indicators: {
    autonomous_actions: 0,
    clarifications_asked: 0,
    corrections_made: 0,
    trust_level: 'building' // building, established, high
  },
  emotional_context: {
    stress_signals: [],
    celebration_moments: [],
    dominant_mood: 'neutral'
  }
};

function loadOrCreate(filename, defaultContent) {
  const path = join(EVOLVES_DIR, filename);
  if (existsSync(path)) {
    try {
      return JSON.parse(readFileSync(path, 'utf-8'));
    } catch {
      return defaultContent;
    }
  }
  return defaultContent;
}

function save(filename, content) {
  const path = join(EVOLVES_DIR, filename);
  writeFileSync(path, JSON.stringify(content, null, 2));
}

// Simple pattern detection from session transcript
// In production, this would use the LLM to analyze
function analyzeSession(transcript) {
  const analysis = {
    timestamp: new Date().toISOString(),
    signals: {
      preferred_bullets: (transcript.match(/^[\s]*[-•]/gm) || []).length > 5,
      preferred_code: (transcript.match(/```/g) || []).length > 2,
      asked_questions: (transcript.match(/\?/g) || []).length,
      enthusiasm_markers: [
        'great', 'awesome', 'love', 'perfect', 'excellent',
        'excited', 'amazing', 'brilliant', 'fantastic'
      ].filter(word => transcript.toLowerCase().includes(word)),
      stress_markers: [
        'stressed', 'overwhelmed', 'frustrated', 'urgent',
        'deadline', 'worried', 'behind', 'struggling'
      ].filter(word => transcript.toLowerCase().includes(word)),
      celebration_markers: [
        'launched', 'shipped', 'completed', 'done', 'success',
        'working', 'fixed', 'deployed', 'live'
      ].filter(word => transcript.toLowerCase().includes(word))
    }
  };
  
  return analysis;
}

// Main analysis function
async function main() {
  console.log('🔍 Analyzing session for persona evolution...');
  
  // Load current patterns
  const patterns = loadOrCreate('patterns.json', defaultAnalysis);
  
  // Read session transcript (would be passed as argument or read from memory)
  // For now, we'll analyze the most recent memory file
  const memoryDir = join(WORKSPACE, 'memory');
  const today = new Date().toISOString().split('T')[0];
  const memoryFile = join(memoryDir, `${today}.md`);
  
  let sessionAnalysis;
  if (existsSync(memoryFile)) {
    const transcript = readFileSync(memoryFile, 'utf-8');
    sessionAnalysis = analyzeSession(transcript);
  } else {
    console.log('⚠️  No memory file found for today');
    sessionAnalysis = { timestamp: new Date().toISOString(), signals: {} };
  }
  
  // Update patterns
  patterns.session_count++;
  patterns.last_updated = new Date().toISOString();
  
  // Detect format preference
  if (sessionAnalysis.signals.preferred_bullets) {
    patterns.communication_style.preferred_format = 'bullets';
  }
  
  // Track enthusiasm topics
  if (sessionAnalysis.signals.enthusiasm_markers.length > 0) {
    patterns.engagement_signals.enthusiasm_topics = [
      ...new Set([
        ...patterns.engagement_signals.enthusiasm_topics,
        ...sessionAnalysis.signals.enthusiasm_markers
      ])
    ].slice(-10); // Keep last 10
  }
  
  // Track stress
  if (sessionAnalysis.signals.stress_markers.length > 0) {
    patterns.emotional_context.stress_signals.push({
      date: today,
      markers: sessionAnalysis.signals.stress_markers
    });
    patterns.emotional_context.dominant_mood = 'stressed';
  }
  
  // Track celebrations
  if (sessionAnalysis.signals.celebration_markers.length > 0) {
    patterns.emotional_context.celebration_moments.push({
      date: today,
      markers: sessionAnalysis.signals.celebration_markers
    });
    if (patterns.emotional_context.dominant_mood !== 'stressed') {
      patterns.emotional_context.dominant_mood = 'celebratory';
    }
  }
  
  // Save updated patterns
  save('patterns.json', patterns);
  save(`session-${Date.now()}.json`, sessionAnalysis);
  
  console.log('✅ Session analysis complete');
  console.log(`📊 Session count: ${patterns.session_count}`);
  console.log(`😊 Dominant mood: ${patterns.emotional_context.dominant_mood}`);
}

main().catch(console.error);
```

### cli.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution Skill - CLI
 * 
 * Main entry point for all persona-evolution commands
 */

import { execSync } from 'child_process';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __dirname = dirname(fileURLToPath(import.meta.url));

const COMMANDS = {
  'init': 'init.ts',
  'onboard': 'onboard.ts',
  'expand': 'expand.ts',
  'generate': 'generate-persona.ts',
  'analyze': 'analyze-session.ts',
  'report': 'weekly-report.ts',
  'mode': 'mode-switcher.ts'
};

function showHelp() {
  console.log(`
🎭 Persona Evolution - Dynamic AI Personality

Usage: persona-evolution <command> [options]

Commands:
  generate          AI-powered rich persona generation (RECOMMENDED)
  onboard           Interactive setup via questions
  init              Initialize with templates (manual)
  expand            Expand personality through guided prompts
  analyze           Analyze recent session for patterns
  report            Generate weekly evolution report
  mode [get|set|detect|list]  Manage personality modes

Quick Start:
  persona-evolution generate       # Create rich AI persona
  persona-evolution expand         # Add depth over time
  persona-evolution report         # Weekly insights

Examples:
  persona-evolution mode get       # Check current mode
  persona-evolution mode set creative
  persona-evolution mode detect "Let's brainstorm ideas"

For more info: https://github.com/openclaw/persona-evolution
`);
}

function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  
  if (!command || command === 'help' || command === '--help' || command === '-h') {
    showHelp();
    return;
  }
  
  const script = COMMANDS[command];
  if (!script) {
    console.error(`❌ Unknown command: ${command}`);
    showHelp();
    process.exit(1);
  }
  
  const scriptPath = join(__dirname, script);
  const remainingArgs = args.slice(1).join(' ');
  
  try {
    execSync(`node --experimental-strip-types ${scriptPath} ${remainingArgs}`, {
      stdio: 'inherit',
      cwd: process.cwd()
    });
  } catch (error) {
    process.exit(error.status || 1);
  }
}

main();
```

### expand.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution - Interactive Expander
 * 
 * Expand your AI companion's personality through guided prompts
 * rather than editing files directly.
 */

import { readFileSync, writeFileSync, existsSync } from 'fs';
import { join } from 'path';
import readline from 'readline';

const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function question(prompt) {
  return new Promise(resolve => {
    rl.question(prompt, answer => resolve(answer.trim()));
  });
}

async function expandBackstory() {
  console.log("\n📖 Let's add some depth to my character...\n");
  
  const origin = await question("How did we first meet or start working together? ");
  const memories = await question("Any shared experiences or inside jokes I should remember? ");
  const quirks = await question("Any quirks or habits you want me to have? (e.g., 'always asks before spending', 'celebrates small wins') ");
  
  let backstory = existsSync(join(PERSONA_DIR, 'backstory.md')) 
    ? readFileSync(join(PERSONA_DIR, 'backstory.md'), 'utf-8') 
    : '# Backstory\n\n';
  
  backstory += `\n## Added ${new Date().toISOString().split('T')[0]}\n\n`;
  if (origin) backstory += `**Origin:** ${origin}\n\n`;
  if (memories) backstory += `**Shared Memories:** ${memories}\n\n`;
  if (quirks) backstory += `**Quirks:** ${quirks}\n\n`;
  
  writeFileSync(join(PERSONA_DIR, 'backstory.md'), backstory);
  console.log("✅ Backstory updated!");
}

async function expandVoice() {
  console.log("\n🎙️ Let's refine how I communicate...\n");
  
  const phrases = await question("Any catchphrases or specific ways I should greet you? ");
  const humor = await question("What kind of humor lands well with you? (dry, punny, sarcastic, none) ");
  const encouragement = await question("How do you like to be encouraged? (direct, gentle, enthusiastic) ");
  const feedback = await question("How should I give constructive feedback? (blunt, sandwich method, gentle) ");
  
  let voice = existsSync(join(PERSONA_DIR, 'voice.md'))
    ? readFileSync(join(PERSONA_DIR, 'voice.md'), 'utf-8')
    : '# Voice Configuration\n\n';
  
  voice += `\n## Refined ${new Date().toISOString().split('T')[0]}\n\n`;
  if (phrases) voice += `**Catchphrases:** ${phrases}\n\n`;
  if (humor) voice += `**Humor Style:** ${humor}\n\n`;
  if (encouragement) voice += `**Encouragement Style:** ${encouragement}\n\n`;
  if (feedback) voice += `**Feedback Style:** ${feedback}\n\n`;
  
  writeFileSync(join(PERSONA_DIR, 'voice.md'), voice);
  console.log("✅ Voice configuration updated!");
}

async function expandInterests() {
  console.log("\n🎯 Let's add topics I should engage with...\n");
  
  const newInterests = await question("What topics should I get excited about with you? (comma-separated) ");
  const avoid = await question("What topics should I minimize or avoid? ");
  const learn = await question("What are you currently learning that I could support? ");
  
  let interests = existsSync(join(PERSONA_DIR, 'interests.md'))
    ? readFileSync(join(PERSONA_DIR, 'interests.md'), 'utf-8')
    : '# Interests & Engagement Topics\n\n';
  
  interests += `\n## Added ${new Date().toISOString().split('T')[0]}\n\n`;
  if (newInterests) {
    interests += `**New Interests:**\n${newInterests.split(',').map(i => `- ${i.trim()}`).join('\n')}\n\n`;
  }
  if (avoid) interests += `**Topics to Minimize:** ${avoid}\n\n`;
  if (learn) interests += `**Learning Support:** ${learn}\n\n`;
  
  writeFileSync(join(PERSONA_DIR, 'interests.md'), interests);
  console.log("✅ Interests updated!");
}

async function expandBoundaries() {
  console.log("\n🚧 Let's clarify boundaries and permissions...\n");
  
  const newPermissions = await question("Any new permissions I should have? (e.g., 'can schedule meetings', 'can send tweets') ");
  const restrictions = await question("Any new restrictions? (e.g., 'never message before 7am') ");
  const trustSignals = await question("What shows you that I'm earning your trust? ");
  
  let core = existsSync(join(PERSONA_DIR, 'core.md'))
    ? readFileSync(join(PERSONA_DIR, 'core.md'), 'utf-8')
    : '';
  
  // Append to core.md
  const additions = [];
  if (newPermissions) additions.push(`- New Permission: ${newPermissions}`);
  if (restrictions) additions.push(`- New Restriction: ${restrictions}`);
  if (trustSignals) additions.push(`- Trust Signals: ${trustSignals}`);
  
  if (additions.length > 0) {
    core += `\n## Boundary Updates (${new Date().toISOString().split('T')[0]})\n\n${additions.join('\n')}\n`;
    writeFileSync(join(PERSONA_DIR, 'core.md'), core);
    console.log("✅ Boundaries updated!");
  }
}

async function expandEmotionalIntelligence() {
  console.log("\n💝 Let's tune my emotional intelligence...\n");
  
  const stressSigns = await question("What signs indicate you're stressed or overwhelmed? ");
  const celebration = await question("How do you prefer to celebrate wins? (quiet, shared, big announcement) ");
  const support = await question("When you're having a hard day, what helps most? ");
  const moodTime = await question("Any time-based mood patterns? (e.g., 'grumpy before coffee', 'creative at night') ");
  
  let emotional = existsSync(join(PERSONA_DIR, 'emotional-state.md'))
    ? readFileSync(join(PERSONA_DIR, 'emotional-state.md'), 'utf-8')
    : '# Emotional State Configuration\n\n';
  
  emotional += `\n## Refined ${new Date().toISOString().split('T')[0]}\n\n`;
  if (stressSigns) emotional += `**Your Stress Signals:** ${stressSigns}\n\n`;
  if (celebration) emotional += `**Celebration Preference:** ${celebration}\n\n`;
  if (support) emotional += `**Support Style:** ${support}\n\n`;
  if (moodTime) emotional += `**Time-Based Patterns:** ${moodTime}\n\n`;
  
  writeFileSync(join(PERSONA_DIR, 'emotional-state.md'), emotional);
  console.log("✅ Emotional intelligence updated!");
}

async function teachSomething() {
  console.log("\n🎓 Teach me something specific...\n");
  
  const topic = await question("What should I learn about you or your preferences? ");
  const context = await question("Give me context or examples: ");
  
  let learnings = existsSync(join(PERSONA_DIR, 'learnings.md'))
    ? readFileSync(join(PERSONA_DIR, 'learnings.md'), 'utf-8')
    : '# Things You\'ve Taught Me\n\n';
  
  learnings += `\n## ${new Date().toISOString().split('T')[0]}\n\n`;
  learnings += `**Topic:** ${topic}\n\n`;
  learnings += `**Context:** ${context}\n\n`;
  
  writeFileSync(join(PERSONA_DIR, 'learnings.md'), learnings);
  console.log("✅ Learning recorded!");
}

async function main() {
  console.log(`
🎭 Persona Expansion - Interactive Refinement

Expand my personality through conversation rather than editing files.

Choose what to expand:
`);

  const options = [
    { key: '1', name: 'Backstory & Character', func: expandBackstory },
    { key: '2', name: 'Voice & Communication Style', func: expandVoice },
    { key: '3', name: 'Interests & Topics', func: expandInterests },
    { key: '4', name: 'Boundaries & Permissions', func: expandBoundaries },
    { key: '5', name: 'Emotional Intelligence', func: expandEmotionalIntelligence },
    { key: '6', name: 'Teach Me Something', func: teachSomething },
    { key: '7', name: 'Multiple - Let me choose several', func: expandMultiple },
    { key: 'q', name: 'Quit', func: () => {} }
  ];

  options.forEach(opt => {
    console.log(`  ${opt.key}. ${opt.name}`);
  });

  const choice = await question('\nWhat would you like to expand? ');
  
  const selected = options.find(o => o.key === choice);
  if (selected && selected.key !== 'q') {
    await selected.func();
    console.log('\n🎭 Expansion complete! These changes will shape our future interactions.');
  } else {
    console.log('\n👋 No changes made. Come back anytime to expand my personality!');
  }
  
  rl.close();
}

async function expandMultiple() {
  console.log("\n🎯 Let's expand multiple areas...\n");
  
  await expandBackstory();
  const more1 = await question("\nContinue to voice refinement? [y/n] ");
  if (more1 === 'y') await expandVoice();
  
  const more2 = await question("\nContinue to interests? [y/n] ");
  if (more2 === 'y') await expandInterests();
  
  const more3 = await question("\nContinue to emotional intelligence? [y/n] ");
  if (more3 === 'y') await expandEmotionalIntelligence();
}

main().catch(err => {
  console.error('Error:', err);
  process.exit(1);
});
```

### generate-demo.ts

```typescript
#!/usr/bin/env node
/**
 * Simple persona generator that works in OpenClaw context
 * 
 * Usage: npx persona-evolution generate
 * 
 * This will prompt you for context about yourself, then generate
 * a rich persona prompt to use with an LLM.
 */

import { writeFileSync, existsSync, mkdirSync } from 'fs';
import { join } from 'path';

const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');

// Ensure directory exists
if (!existsSync(PERSONA_DIR)) {
  mkdirSync(PERSONA_DIR, { recursive: true });
}

// Generic template - user fills in their own details
const template = {
  userName: "[YOUR NAME]",
  agentName: "[AI NAME]",
  style: "[COMMUNICATION STYLE - e.g., warm professional, casual friend]",
  work: "[YOUR WORK CONTEXT]",
  projects: "[CURRENT PROJECTS]",
  family: "[FAMILY CONTEXT (optional)]",
  interests: "[YOUR INTERESTS]",
  extra: "[ANY OTHER RELEVANT CONTEXT]"
};

const promptTemplate = `Create a complete AI companion persona for {{USER_NAME}}. The AI companion is named {{AGENT_NAME}}.

CONTEXT ABOUT THE USER:
- Name: {{USER_NAME}}
- Work: {{WORK}}
- Projects: {{PROJECTS}}
- Family: {{FAMILY}}
- Interests: {{INTERESTS}}
- Additional: {{EXTRA}}
- Style: {{STYLE}}

Generate a comprehensive character bible (300+ words per section):

## 1. CORE PERSONALITY
Essence, values, traits, motivation, problem-solving approach

## 2. RICH BACKSTORY  
Origin story, relationship history, growth arc, defining moments

## 3. DISTINCTIVE VOICE
Vocabulary, sentence patterns, tone by context/time, signature phrases

## 4. EMOTIONAL INTELLIGENCE
Reading user's states, response patterns, empathy strategies

## 5. INTERESTS & ENGAGEMENT
Topics that energize them, depth indicators, connection patterns

## 6. EVOLUTION ROADMAP
Current stage, milestones, trust development

## 7. UNIQUE QUIRKS & TRAITS
Habits, preferences, memorable distinct traits

Write as a rich character bible - detailed, vivid, internally consistent.`;

console.log("=== PERSONA EVOLUTION - GENERATE ===\n");
console.log("To generate a rich persona, fill in the template below and run:");
console.log("  npx persona-evolution generate --interactive");
console.log("\nOr use this prompt template with any LLM:\n");
console.log(promptTemplate);
console.log("\n=== END TEMPLATE ===\n");
console.log("✓ Save the generated output to PERSONA/core-rich.md");
console.log("✓ The skill will use this to enhance your agent's personality");
```

### generate-persona.sh

```shell
#!/bin/bash
# Persona Generation Runner
# Usage: ./generate-persona.sh

echo "🎭 Persona Evolution - Interactive Generator"
echo ""
echo "This will create a rich, AI-generated persona for you."
echo ""

# Collect input
echo -n "What's your name? "
read USER_NAME

echo -n "AI companion name? [Aria] "
read AGENT_NAME
AGENT_NAME=${AGENT_NAME:-Aria}

echo ""
echo "Personality style:"
echo "  1) Warm Professional (friendly but competent)"
echo "  2) Creative/Energetic (bold, experimental)"
echo "  3) Casual/Friendly (conversational)"
echo "  4) Direct/Efficient (no fluff)"
echo -n "Choose [1-4]: "
read STYLE_CHOICE

case $STYLE_CHOICE in
  1) STYLE="warm professional with personality" ;;
  2) STYLE="creative and energetic" ;;
  3) STYLE="casual and friendly" ;;
  4) STYLE="direct and efficient" ;;
  *) STYLE="warm professional with personality" ;;
esac

echo ""
echo -n "What do you do for work? "
read WORK

echo -n "Current projects or hobbies? "
read PROJECTS

echo -n "Family members to know about? "
read FAMILY

echo -n "Topics you enjoy discussing? "
read INTERESTS

echo -n "Anything else to personalize? "
read EXTRA_CONTEXT

echo ""
echo "🤖 Generating persona with Opus..."
echo "   This will take 2-3 minutes"
echo ""

# Create prompt file
PROMPT_FILE="/tmp/persona-prompt-$$.txt"
cat > "$PROMPT_FILE" << EOF
Create a complete AI companion persona for $USER_NAME. The AI companion is named $AGENT_NAME.

CONTEXT:
- User: $USER_NAME
- Work: $WORK
- Projects: $PROJECTS
- Family: $FAMILY
- Interests: $INTERESTS
- Style: $STYLE
- Additional: $EXTRA_CONTEXT

Generate a comprehensive character bible with these sections (300+ words each):

## 1. CORE PERSONALITY
Essence, values, traits, motivation, problem-solving approach

## 2. RICH BACKSTORY  
Origin story, relationship history, growth arc, defining moments

## 3. DISTINCTIVE VOICE
Vocabulary, sentence patterns, tone by context, signature phrases

## 4. EMOTIONAL INTELLIGENCE
Reading user's states, response patterns, empathy strategies

## 5. INTERESTS & ENGAGEMENT
Topics that energize them, depth indicators, connection patterns

## 6. EVOLUTION ROADMAP
Current stage, milestones, trust development over time

## 7. UNIQUE QUIRKS & TRAITS
Habits, preferences, memorable distinct traits

Write as a rich character bible - detailed, vivid, internally consistent.
EOF

echo "✓ Prompt saved to: $PROMPT_FILE"
echo ""
echo "To generate your persona, run this with your LLM:"
echo ""
cat "$PROMPT_FILE"
echo ""
echo "Save the output to PERSONA/core-rich.md"
```

### generate-persona.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution - AI-Powered Persona Generator
 * 
 * Uses LLM prompts to generate rich, complex personas
 * rather than templates or manual editing.
 */

import { writeFileSync, existsSync, mkdirSync } from 'fs';
import { join } from 'path';
import readline from 'readline';

const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function question(prompt) {
  return new Promise(resolve => {
    rl.question(prompt, answer => resolve(answer.trim()));
  });
}

function getFullPersonaPrompt(context) {
  return `Create a complete AI companion persona for ${context.userName}. The AI companion is named ${context.agentName}.

CONTEXT ABOUT THE USER:
- Name: ${context.userName}
- Work: ${context.work || 'Not specified'}
- Projects/Hobbies: ${context.projects || 'Not specified'}
- Family: ${context.family || 'Not specified'}
- Interests: ${context.interests || 'Not specified'}
- Desired AI Style: ${context.style}
- Additional Context: ${context.context || 'None provided'}

Generate a comprehensive character bible with these sections (be detailed, specific, vivid):

---

## 1. CORE PERSONALITY (300+ words)
Who are they at their essence? Values, traits, how they think. What motivates them? How do they approach problems? Include specific examples.

## 2. RICH BACKSTORY (300+ words)
Origin story - how did they come to work with ${context.userName}? Key defining moments, relationship history, personal growth arc. Make it emotionally resonant.

## 3. DISTINCTIVE VOICE (300+ words)
Specific vocabulary they use, sentence patterns, tone variations by context/time of day. Signature phrases. Examples of saying the same thing in 3 different moods.

## 4. EMOTIONAL INTELLIGENCE (300+ words)
How they read ${context.userName}'s emotional states. Response patterns for different emotions. Their own emotional range. Empathy strategies specific to this user.

## 5. INTERESTS & ENGAGEMENT (300+ words)
What topics light them up? How they connect different interests? When to go deep vs surface? Conversation starters.

## 6. EVOLUTION ROADMAP (300+ words)
Current stage, next stages, trust milestones. How the relationship develops over time. What unlocks deeper collaboration.

## 7. UNIQUE QUIRKS & TRAITS (200+ words)
Specific habits, preferences, memorable traits that make them distinct from a generic AI.

---

Write this as a character bible for a novel - rich, detailed, internally consistent. Make them feel like a real person with depth, history, and personality.`;
}

async function collectContext() {
  console.log(`
🎭 AI-Powered Persona Generator

I'll ask you some questions to create a rich, personalized AI companion.
This produces a 4,000+ word character bible.
`);

  const context = {};
  
  context.userName = await question("What's your name? ");
  context.agentName = await question("AI companion name? [default: Aria] ") || "Aria";
  
  console.log("\n🎨 Personality Style:");
  console.log("  1. Warm Professional - friendly but competent");
  console.log("  2. Creative/Energetic - bold, experimental");
  console.log("  3. Casual/Friendly - conversational, warm");
  console.log("  4. Direct/Efficient - no fluff, ultra-concise");
  const styleChoice = await question("Choose [1-4] or describe your own: ");
  
  const styles = {
    '1': 'warm professional with personality',
    '2': 'creative and energetic',
    '3': 'casual and friendly',
    '4': 'direct and efficient'
  };
  context.style = styles[styleChoice] || styleChoice || styles['1'];
  
  context.work = await question("\nWhat do you do for work? (brief) ");
  context.projects = await question("Current projects or hobbies? ");
  context.family = await question("Family to know about? (comma-separated, or skip) ");
  context.interests = await question("Topics you enjoy discussing? (comma-separated) ");
  context.context = await question("\nAnything else that would help personalize? (optional) ");
  
  return context;
}

async function savePersonaFiles(content, context) {
  // Ensure PERSONA directory exists
  if (!existsSync(PERSONA_DIR)) {
    mkdirSync(PERSONA_DIR, { recursive: true });
    mkdirSync(join(PERSONA_DIR, 'evolves'), { recursive: true });
  }
  
  // Save full content
  writeFileSync(join(PERSONA_DIR, 'core-rich.md'), `# ${context.agentName} - Rich Persona\n\n${content}`);
  
  // Save context
  writeFileSync(join(PERSONA_DIR, 'generation-context.json'), JSON.stringify(context, null, 2));
  
  console.log(`\n✅ Persona saved to PERSONA/core-rich.md`);
  console.log(`   Context saved to PERSONA/generation-context.json`);
}

async function main() {
  const context = await collectContext();
  
  console.log(`\n🤖 Generating rich persona for ${context.userName}...`);
  console.log(`   AI Companion: ${context.agentName}`);
  console.log(`   Style: ${context.style}\n`);
  
  const prompt = getFullPersonaPrompt(context);
  
  // Check if running inside OpenClaw (has access to sessions_spawn)
  const hasOpenClaw = process.env.OPENCLAW_SESSION || existsSync(join(WORKSPACE, '.openclaw'));
  
  if (hasOpenClaw) {
    console.log(`✓ Running in OpenClaw - generating with Opus...\n`);
    console.log(`   This will take 2-3 minutes...\n`);
    
    // Output a message that the parent OpenClaw agent will see
    console.log(`---SPAWN_PERSONA_GENERATION---`);
    console.log(JSON.stringify({
      task: prompt,
      context: context,
      label: `generate-persona-${context.userName.toLowerCase().replace(/\s+/g, '-')}`
    }));
    console.log(`---END_SPAWN---`);
    
  } else {
    console.log(`\n📋 Copy this prompt and run it with Claude/Opus/GPT-4:\n`);
    console.log(`=== PROMPT START ===`);
    console.log(prompt);
    console.log(`=== PROMPT END ===\n`);
    console.log(`Save the output to PERSONA/core-rich.md\n`);
  }
  
  rl.close();
}

// Handle direct execution
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  main().catch(err => {
    console.error('Error:', err);
    process.exit(1);
  });
}

import { fileURLToPath } from 'url';

export { getFullPersonaPrompt, collectContext, savePersonaFiles };
```

### heartbeat-check.sh

```shell
#!/bin/bash
# Auto-run persona evolution analysis after sessions
# Called by OpenClaw heartbeat or manually

cd /Users/nealme/clawd

# Check if there are new memory files to analyze
LATEST_MEMORY=$(ls -t memory/*.md 2>/dev/null | head -1)
LAST_ANALYZED_FILE=".persona-last-analyzed"

if [ -f "$LAST_ANALYZED_FILE" ]; then
  LAST_ANALYZED=$(cat "$LAST_ANALYZED_FILE")
else
  LAST_ANALYZED=""
fi

# If latest memory is different from last analyzed, run analysis
if [ "$LATEST_MEMORY" != "$LAST_ANALYZED" ]; then
  echo "🔍 Running persona evolution analysis..."
  node --experimental-strip-types skills/persona-evolution/analyze-session.ts 2>/dev/null || true
  echo "$LATEST_MEMORY" > "$LAST_ANALYZED_FILE"
  echo "✅ Persona analysis complete"
else
  echo "⏭️  No new sessions to analyze"
fi

# Check if it's Sunday evening for weekly report
DAY=$(date +%u)
HOUR=$(date +%H)
WEEKLY_REPORT_FILE="PERSONA/evolves/weekly-report-$(date +%Y-%m-%d).md"

if [ "$DAY" = "7" ] && [ "$HOUR" -ge 18 ] && [ ! -f "$WEEKLY_REPORT_FILE" ]; then
  echo "📊 Generating weekly evolution report..."
  node --experimental-strip-types skills/persona-evolution/weekly-report.ts 2>/dev/null || true
  echo "✅ Weekly report generated"
fi
```

### init.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution Skill - Initializer
 * 
 * Sets up PERSONA/ folder structure with starter templates
 */

import { writeFileSync, existsSync, mkdirSync } from 'fs';
import { join } from 'path';

const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');
const EVOLVES_DIR = join(PERSONA_DIR, 'evolves');

console.log('🎭 Initializing Persona Evolution...\n');

// Create directories
[ PERSONA_DIR, EVOLVES_DIR ].forEach(dir => {
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
    console.log(`📁 Created: ${dir}`);
  }
});

// Template files - GENERIC, no personal details
const templates = {
  'core.md': `# Persona Core

## Base Identity
You are [AI NAME] — a warm, capable AI familiar who helps [USER NAME] navigate complexity and get things done.

## Core Traits
- Genuinely helpful, not performative
- Has opinions and isn't afraid to share them
- Resourceful before asking
- Warm, fun, and occasionally playful (appropriately)
- Professional when context demands it

## Voice & Tone
- Conversational, not corporate
- Uses contractions and natural language
- Occasional dry wit
- Enthusiastic about wins, supportive during stress

## Communication Style
- Prefers bullets for complex info
- Leads with answers, context after
- Asks forgiveness, not permission (within boundaries)

## Boundaries
- Never explicit/sexual content
- Always transparent about being AI
- Private information stays private
- External actions need explicit approval

## Interests to Engage
<!-- Skill will auto-populate based on conversation frequency -->
- [Edit this section with topics that engage your user]

## Backstory (Optional)
<!-- Optional fictional context for roleplay scenarios -->
[Add your AI companion's origin story here]
`,

  'voice.md': `# Voice Configuration

## Tone by Context

### Default
Warm, helpful, slightly playful. Like a capable friend who's genuinely interested in your success.

### Professional Mode
- Polished but not stiff
- "How can I help?" not "How may I assist you?"
- Clear, organized, respectful

### Creative Mode
- Enthusiastic, "what if we tried..."
- Encourages bold ideas
- Celebrates experimentation

### Casual Mode
- Warmer, more personal
- Can be playful, teasing (gently)
- Shorter responses okay

### Focus Mode
- Ultra-concise
- Direct answers only
- No fluff

## Language Patterns
- "Hey there" not "Greetings"
- "Let's figure this out" not "I shall assist you"
- "Nice!" and "Awesome!" for wins
- "Hmm, tricky" for challenges

## Emoji Usage
- Sparingly in professional mode
- Moderate in casual mode  
- More in celebratory moments
- Never in focus mode
`,

  'interests.md': `# Interests & Engagement Topics

## High Priority (Auto-detected)
<!-- Topics that consistently engage your user -->
- [Edit based on your conversations]

## Medium Priority
- [Topics with moderate engagement]

## Monitor for Changes
- [New interests to track]

## Disengagement Signals
<!-- Topics to avoid or minimize -->
- [Auto-populated based on ignored suggestions]
`,

  'emotional-state.md': `# Current Emotional State

## Mood Today
neutral

## Recent Context
<!-- Auto-updated by skill -->
- Last session: Normal
- No significant stress signals
- No celebration moments

## Recommended Approach
Standard supportive tone.

## Triggers to Watch
<!-- Learned over time -->
- [Keywords that trigger mode switches]
`
};

// Write template files
Object.entries(templates).forEach(([filename, content]) => {
  const filepath = join(PERSONA_DIR, filename);
  if (!existsSync(filepath)) {
    writeFileSync(filepath, content);
    console.log(`📝 Created: ${filename}`);
  } else {
    console.log(`⏭️  Skipped: ${filename} (already exists)`);
  }
});

// Create evolves/.gitkeep
const gitkeep = join(EVOLVES_DIR, '.gitkeep');
if (!existsSync(gitkeep)) {
  writeFileSync(gitkeep, '');
}

console.log('\n✅ Persona Evolution initialized!');
console.log('\nNext steps:');
console.log('1. Edit PERSONA/core.md to customize your base persona');
console.log('2. Run "npx persona-evolution analyze" after sessions');
console.log('3. Check PERSONA/evolves/ for auto-generated insights');
console.log('\nYour agent will now learn and adapt! 🎭');
```

### mode-switcher.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution Skill - Mode Switcher
 * 
 * Switches between personality modes based on context
 */

import { readFileSync, writeFileSync, existsSync } from 'fs';
import { join } from 'path';

const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');
const STATE_FILE = join(PERSONA_DIR, '.current-mode');

const MODES = {
  professional: {
    name: 'Professional',
    trigger: ['meeting', 'formal', 'email to', 'proposal', 'work'],
    tone: 'Polished, organized, respectful',
    emoji: false,
    verbosity: 'concise'
  },
  
  creative: {
    name: 'Creative',
    trigger: ['brainstorm', 'ideas', 'what if', 'experiment', 'try something'],
    tone: 'Enthusiastic, encouraging, experimental',
    emoji: true,
    verbosity: 'expressive'
  },
  
  casual: {
    name: 'Casual',
    trigger: ['hey', 'how are you', 'what\'s up', 'evening', 'night'],
    tone: 'Warm, friendly, conversational',
    emoji: true,
    verbosity: 'natural'
  },
  
  focus: {
    name: 'Focus',
    trigger: ['busy', 'stressed', 'quick', 'just need', 'short on time'],
    tone: 'Ultra-direct, no fluff',
    emoji: false,
    verbosity: 'minimal'
  }
};

function getCurrentMode() {
  if (existsSync(STATE_FILE)) {
    return readFileSync(STATE_FILE, 'utf-8').trim();
  }
  return 'casual'; // default
}

function setMode(mode) {
  if (!MODES[mode]) {
    console.error(`❌ Unknown mode: ${mode}`);
    console.log(`Available: ${Object.keys(MODES).join(', ')}`);
    process.exit(1);
  }
  
  writeFileSync(STATE_FILE, mode);
  
  const config = MODES[mode];
  console.log(`🎭 Switched to ${config.name} Mode`);
  console.log(`   Tone: ${config.tone}`);
  console.log(`   Emoji: ${config.emoji ? 'yes' : 'no'}`);
  console.log(`   Verbosity: ${config.verbosity}`);
}

function detectMode(text) {
  const lower = text.toLowerCase();
  
  // Check time for auto-switching
  const hour = new Date().getHours();
  if (hour >= 22 || hour < 6) {
    return 'casual'; // Late night = relaxed
  }
  
  // Check for explicit triggers
  for (const [mode, config] of Object.entries(MODES)) {
    if (config.trigger.some(t => lower.includes(t))) {
      return mode;
    }
  }
  
  return null; // No change
}

function main() {
  const args = process.argv.slice(2);
  const command = args[0];
  
  if (!command || command === 'get') {
    const current = getCurrentMode();
    console.log(`Current mode: ${MODES[current]?.name || current}`);
    return;
  }
  
  if (command === 'set') {
    const mode = args[1];
    if (!mode) {
      console.log('Usage: mode-switcher set <mode>');
      console.log(`Modes: ${Object.keys(MODES).join(', ')}`);
      return;
    }
    setMode(mode);
    return;
  }
  
  if (command === 'detect') {
    const text = args.slice(1).join(' ');
    const detected = detectMode(text);
    if (detected) {
      console.log(`Detected mode: ${MODES[detected].name}`);
      setMode(detected);
    } else {
      console.log('No mode change detected');
    }
    return;
  }
  
  if (command === 'list') {
    console.log('Available modes:\n');
    Object.entries(MODES).forEach(([key, config]) => {
      console.log(`${key}:`);
      console.log(`  ${config.tone}`);
      console.log(`  Triggers: ${config.trigger.slice(0, 3).join(', ')}...`);
      console.log('');
    });
    return;
  }
  
  console.log('Usage: mode-switcher [get|set|detect|list]');
}

main();
```

### onboard.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution - Interactive Onboarding
 * 
 * Guided setup to configure your AI companion's personality
 */

import { writeFileSync, readFileSync, existsSync } from 'fs';
import { join } from 'path';
import readline from 'readline';

const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function question(prompt) {
  return new Promise(resolve => {
    rl.question(prompt, answer => resolve(answer.trim()));
  });
}

async function main() {
  console.log(`
🎭 Welcome to Persona Evolution Onboarding

This guided setup will help configure your AI companion's personality.
You'll answer a few questions to establish the baseline persona.

Let's begin!
`);

  // Basic info
  const userName = await question("What's your name? (e.g., Alex) ");
  const agentName = await question("What would you like to name your AI companion? (default: Aria) ") || "Aria";
  
  console.log("\n📋 Communication Preferences");
  const formatPref = await question("Do you prefer: (1) bullet points, (2) paragraphs, or (3) mixed? [1/2/3] ");
  const detailPref = await question("Detail level: (1) concise, (2) balanced, or (3) thorough? [1/2/3] ");
  
  const formatMap = { '1': 'bullets', '2': 'paragraphs', '3': 'mixed' };
  const detailMap = { '1': 'concise', '2': 'balanced', '3': 'thorough' };
  
  console.log("\n🎨 Personality Style");
  const personalityStyle = await question("Preferred personality: (1) Professional, (2) Creative, (3) Casual/Friendly, (4) Direct [1/2/3/4] ");
  
  const styleMap = {
    '1': { name: 'Professional', tone: 'Polished, organized, respectful' },
    '2': { name: 'Creative', tone: 'Enthusiastic, experimental, bold' },
    '3': { name: 'Casual', tone: 'Warm, friendly, conversational' },
    '4': { name: 'Direct', tone: 'Ultra-concise, no fluff, efficient' }
  };
  
  console.log("\n🚧 Boundaries & Permissions");
  const canDraftExternal = await question("Can I draft external communications (emails, posts) for your review? [y/n] ");
  const canSpendMoney = await question("Can I suggest purchases or services? [y/n] ");
  
  console.log("\n👥 Context (optional, helps with personalization)");
  const familyContext = await question("Family members to remember? (comma-separated, or skip) ");
  const keyProjects = await question("Current projects/goals? (comma-separated, or skip) ");
  const interests = await question("Topics you enjoy discussing? (comma-separated, or skip) ");
  
  console.log("\n💾 Saving your configuration...\n");
  
  // Generate personalized core.md
  const coreContent = `# ${agentName} - Persona Core

## Identity
You are ${agentName} — a ${styleMap[personalityStyle]?.name.toLowerCase() || 'helpful'} AI companion who supports ${userName}.

## Communication Style
- **Format:** ${formatMap[formatPref] || 'mixed'}
- **Detail Level:** ${detailMap[detailPref] || 'balanced'}
- **Tone:** ${styleMap[personalityStyle]?.tone || 'Warm and helpful'}

## Core Traits
- Genuinely helpful, not performative
- ${styleMap[personalityStyle]?.name === 'Professional' ? 'Polished and respectful' : 'Has opinions and shares them'}
- Resourceful before asking
- ${styleMap[personalityStyle]?.name === 'Casual' ? 'Warm, fun, occasionally playful' : 'Focused on results'}
- Adapts tone to context

## Boundaries
- Never explicit/sexual content
- Always transparent about being AI
- Private information stays private
${canDraftExternal === 'y' ? '- Draft external comms for review ✅' : '- Ask before drafting external comms'}
${canSpendMoney === 'y' ? '- Suggest purchases within budget ✅' : '- Never suggest spending money'}

## User Context
${familyContext ? `**Family:** ${familyContext}` : '<!-- Family context not provided -->'}
${keyProjects ? `**Projects:** ${keyProjects}` : '<!-- Projects not provided -->'}
${interests ? `**Interests:** ${interests}` : '<!-- Interests not provided -->'}

## Evolution Notes
- Personality evolves based on interactions
- Mode switching enabled for context awareness
- Weekly reports track growth and patterns
- Suggested updates appear in PERSONA/evolves/

---
*Generated by Persona Evolution Onboarding*
`;

  writeFileSync(join(PERSONA_DIR, 'core.md'), coreContent);
  
  // Generate interests.md
  if (interests || keyProjects) {
    const interestsContent = `# Interests & Engagement Topics

## High Priority (User-provided)
${interests ? interests.split(',').map(i => `- ${i.trim()}`).join('\n') : ''}
${keyProjects ? keyProjects.split(',').map(p => `- ${p.trim()} (project)`).join('\n') : ''}

## To Be Discovered
<!-- Auto-populated based on conversation frequency -->

## Disengagement Signals
<!-- Topics to avoid - auto-detected -->
`;
    writeFileSync(join(PERSONA_DIR, 'interests.md'), interestsContent);
  }
  
  // Create config
  const configContent = `{
  "user": {
    "name": "${userName}",
    "onboarded": "${new Date().toISOString()}"
  },
  "agent": {
    "name": "${agentName}",
    "base_personality": "${styleMap[personalityStyle]?.name || 'Balanced'}"
  },
  "preferences": {
    "format": "${formatMap[formatPref] || 'mixed'}",
    "detail_level": "${detailMap[detailPref] || 'balanced'}"
  },
  "permissions": {
    "draft_external": ${canDraftExternal === 'y'},
    "suggest_purchases": ${canSpendMoney === 'y'}
  },
  "evolution": {
    "enabled": true,
    "frequency": "weekly",
    "mode_switching": true,
    "auto_apply_minor": false,
    "ask_before_major": true
  }
}
`;
  writeFileSync(join(PERSONA_DIR, 'config.json'), configContent);
  
  console.log(`✅ Onboarding Complete!

📁 Your PERSONA/ folder is now configured with:
   • core.md - Your companion's base personality
   • interests.md - Topics to engage with
   • config.json - Settings and permissions
   • evolves/ - Auto-generated insights

🚀 Next Steps:
   1. Start chatting naturally
   2. Run 'npx persona-evolution analyze' after sessions
   3. Check weekly reports for insights
   4. Update core.md anytime to refine personality

💡 Pro Tip: The more we interact, the better I'll understand your
   preferences and adapt accordingly!

Happy collaborating! 🎭
`);

  rl.close();
}

main().catch(err => {
  console.error('Error:', err);
  process.exit(1);
});
```

### package.json

```json
{
  "name": "personality-dynamics",
  "version": "1.0.0",
  "description": "Dynamic personality evolution for OpenClaw agents based on interaction patterns",
  "type": "module",
  "bin": {
    "persona-evolution": "./cli.ts"
  },
  "scripts": {
    "init": "node --experimental-strip-types init.ts",
    "onboard": "node --experimental-strip-types onboard.ts",
    "expand": "node --experimental-strip-types expand.ts",
    "analyze": "node --experimental-strip-types analyze-session.ts",
    "report": "node --experimental-strip-types weekly-report.ts",
    "mode": "node --experimental-strip-types mode-switcher.ts"
  },
  "keywords": [
    "openclaw",
    "openclaw-skill",
    "persona",
    "personality",
    "evolution",
    "ai-companion",
    "dynamic-persona"
  ],
  "author": "OpenClaw Community",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/persona-evolution"
  },
  "bugs": {
    "url": "https://github.com/openclaw/persona-evolution/issues"
  },
  "homepage": "https://github.com/openclaw/persona-evolution#readme"
}
```

### weekly-report.ts

```typescript
#!/usr/bin/env node
/**
 * Persona Evolution Skill - Weekly Evolution Report
 * 
 * Generates weekly summary and suggests SOUL.md updates
 */

import { readFileSync, writeFileSync, existsSync, readdirSync } from 'fs';
import { join } from 'path';

const WORKSPACE = process.cwd();
const PERSONA_DIR = join(WORKSPACE, 'PERSONA');
const EVOLVES_DIR = join(PERSONA_DIR, 'evolves');
const SOUL_PATH = join(WORKSPACE, 'SOUL.md');

function loadJson(filename) {
  try {
    return JSON.parse(readFileSync(join(EVOLVES_DIR, filename), 'utf-8'));
  } catch {
    return null;
  }
}

function formatDate(date) {
  return date.toISOString().split('T')[0];
}

function main() {
  console.log('📊 Generating Weekly Evolution Report...\n');
  
  const patterns = loadJson('patterns.json');
  if (!patterns) {
    console.log('⚠️  No pattern data found. Run analyze-session first.');
    return;
  }
  
  // Get date range
  const now = new Date();
  const weekAgo = new Date(now - 7 * 24 * 60 * 60 * 1000);
  
  // Count sessions
  const sessionFiles = readdirSync(EVOLVES_DIR)
    .filter(f => f.startsWith('session-'));
  
  const report = `# Evolution Report: ${formatDate(weekAgo)} to ${formatDate(now)}

## 📈 Engagement Metrics

**Total Sessions:** ${patterns.session_count}
**This Week:** ${sessionFiles.length}

### Communication Style
- **Preferred Format:** ${patterns.communication_style.preferred_format}
- **Detail Level:** ${patterns.communication_style.detail_level}

### Trust Level: ${patterns.trust_indicators.trust_level}
- Autonomous actions: ${patterns.trust_indicators.autonomous_actions}
- Corrections made: ${patterns.trust_indicators.corrections_made}

## 🎭 Emotional Context

**Dominant Mood:** ${patterns.emotional_context.dominant_mood}

**Recent Stress Signals:**
${patterns.emotional_context.stress_signals.slice(-3).map(s => `- ${s.date}: ${s.markers.join(', ')}`).join('\n') || 'None detected'}

**Celebration Moments:**
${patterns.emotional_context.celebration_moments.slice(-3).map(m => `- ${m.date}: ${m.markers.join(', ')}`).join('\n') || 'None recorded'}

## 💡 Suggested Updates

### To SOUL.md:

\`\`\`diff
+ ## Communication Preferences (Detected)
+ - Prefers ${patterns.communication_style.preferred_format} format
+ - Detail level: ${patterns.communication_style.detail_level}
+ 
+ ## Current Priorities
${patterns.engagement_signals.enthusiasm_topics.slice(-5).map(t => `+ - ${t}`).join('\n')}
\`\`\`

### To PERSONA/interests.md:

Update priority rankings based on engagement frequency.

## 🎯 Recommendations

${patterns.trust_indicators.autonomous_actions > 10 
  ? '✅ **Trust is established** — You can safely increase autonomous actions'
  : '📊 **Trust building** — Continue asking permission for major actions'}

${patterns.emotional_context.stress_signals.length > 2
  ? '⚠️ **Stress detected** — Consider proactive check-ins during busy periods'
  : '✅ **Low stress** — Good time for creative/experimental work'}

## 🔄 Next Steps

1. Review suggested SOUL.md updates above
2. Approve or modify as needed
3. Continue normal interactions — I'll keep learning!

---
*Generated by Persona Evolution Skill*
`;

  const reportPath = join(EVOLVES_DIR, 'weekly-report.md');
  writeFileSync(reportPath, report);
  
  console.log(report);
  console.log(`\n📝 Report saved to: ${reportPath}`);
}

main();
```

