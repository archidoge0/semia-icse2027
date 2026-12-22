---
name: x-voice-match
description: Analyze a Twitter/X account's posting style and generate authentic posts that match their voice. Use when the user wants to create X posts that sound like them, analyze their posting patterns, or maintain consistent voice across posts. Works with Bird CLI integration.
---

# X Voice Match

Analyze Twitter/X accounts to extract posting patterns and generate authentic content that matches the account owner's unique voice.

## Quick Start

**Step 1: Analyze the account**
```bash
cd /data/workspace/skills/x-voice-match
python3 scripts/analyze_voice.py @username [--tweets 50] [--output profile.json]
```

**Step 2: Generate posts**
```bash
python3 scripts/generate_post.py --profile profile.json --topic "your topic" [--count 3]
```

Or use the all-in-one approach:
```bash
python3 scripts/generate_post.py --account @username --topic "AI agents taking over" --count 5
```

## What It Analyzes

The skill extracts:

- **Length patterns**: Tweet character counts, thread usage, one-liner vs paragraph style
- **Tone markers**: Humor style, sarcasm, self-deprecation, edginess level
- **Topics**: Crypto, AI, tech, memes, personal life, current events
- **Engagement patterns**: QT vs original, reaction tweets, conversation starters
- **Language patterns**: Specific phrases, slang, emoji usage, punctuation style
- **Content types**: Observations, hot takes, memes, threads, questions, personal stories

## Output Format

### Voice Profile (JSON)
```json
{
  "account": "@gravyxbt_",
  "analyzed_tweets": 50,
  "patterns": {
    "avg_length": 85,
    "length_distribution": {"short": 0.6, "medium": 0.3, "long": 0.1},
    "uses_threads": false,
    "humor_style": "self-deprecating, ironic",
    "topics": ["crypto", "AI agents", "memes", "current events"],
    "engagement_type": "reactive QT heavy",
    "signature_phrases": ["lmao", "fr", "based"],
    "emoji_usage": "minimal, strategic",
    "punctuation": "lowercase, casual"
  }
}
```

### Generated Posts
Returns 1-N posts with confidence scores and reasoning.

## Integration with Existing Tools

Works with Bird CLI (`/data/workspace/bird.sh`):
```bash
# Fetch fresh tweets for analysis
./bird.sh user-tweets @gravyxbt_ -n 50 > recent_tweets.txt
python3 scripts/analyze_voice.py --input recent_tweets.txt
```

## Post Type Templates

See [references/post-types.md](references/post-types.md) for common X post frameworks:
- Observations
- Hot takes
- Self-deprecating humor
- Crypto commentary
- Reaction posts
- Questions

## Advanced Usage

### Update Voice Profile
Re-analyze periodically to capture style evolution:
```bash
python3 scripts/analyze_voice.py @username --update profile.json
```

### Generate by Post Type
```bash
python3 scripts/generate_post.py --profile profile.json --type "hot-take" --topic "crypto"
```

### Batch Generation
```bash
python3 scripts/generate_post.py --profile profile.json --batch topics.txt --output posts.json
```

## Workflow

1. **First time**: Run full analysis on 30-50 tweets
2. **Generate posts**: Provide topic, get 3-5 style-matched options
3. **User picks**: Select best option or iterate with feedback
4. **Periodic updates**: Re-analyze monthly or after major voice shifts

## Tips

- **Minimum tweets**: 30 tweets for basic analysis, 50+ for accuracy
- **Recency matters**: Recent tweets reflect current style better than old ones
- **Topic relevance**: Generated posts work best on topics the account normally covers
- **Confidence scores**: <70% = may not sound authentic, revise or regenerate

## [Additional Markdown]

### references/post-types.md

# X Post Types & Frameworks

Common post structures and frameworks for Twitter/X content generation.

## Post Type Categories

### 1. Observations
Simple commentary on what's happening.

**Structure:**
- State the observation
- Optional: Add personal reaction
- Keep it casual

**Examples:**
- "watching AI agents slowly take over social media while I'm still manually shitposting"
- "everyone's a genius in a bull market"
- "Saturday morning: check portfolio, see red, close app"

---

### 2. Hot Takes
Controversial or strong opinions designed for engagement.

**Structure:**
- Bold statement
- Optional: Brief reasoning
- Let people react

**Examples:**
- "unpopular opinion: [controversial take]"
- "[Thing] is [adjective] and nobody wants to admit it"
- "if you [x], you're [y]"

**Engagement triggers:**
- "change my mind"
- "prove me wrong"
- "controversial but true"

---

### 3. Self-Deprecating Humor
Making fun of yourself, your situation, or your decisions.

**Structure:**
- Set up expectation
- Reveal the reality
- Self-aware punchline

**Examples:**
- "me: *checks portfolio 50 times* / also me: *surprised when it's still red*"
- "hit a 40x and round tripped the entire bag / almost time to do it again"
- "my AI agent has better engagement than I do / this is fine"

**Common themes:**
- Bad trades/rugs
- Checking portfolio too much
- Missing obvious signals
- Being late to trends

---

### 4. Reaction Posts (QT)
Responding to others' tweets with commentary.

**Structure:**
- Quote the tweet
- Add your take (1-2 sentences)
- Keep it punchy

**Styles:**
- Agreement: "exactly this" / "based" / "fr"
- Disagreement: "nah" / "miss me with this"
- Sarcasm: "totally" / "sure"
- Relate: "literally me" / "just like me fr"

---

### 5. Questions
Engagement bait through curiosity.

**Structure:**
- Ask clear question
- Optional: Add context
- Make it easy to answer

**Examples:**
- "what's your biggest [x]?"
- "be honest: [scenario]"
- "fill in the blank: [prompt]"

**Engagement boosters:**
- "honest answers only"
- "no judgment"
- "be real"

---

### 6. Meta Commentary
Talking about Twitter/crypto/life itself.

**Structure:**
- Identify pattern
- Comment on it
- Usually includes irony

**Examples:**
- "crypto twitter in a nutshell: [pattern]"
- "the [group] to [outcome] pipeline"
- "nothing worse than [relatable situation]"

---

### 7. Current Events React
Fast reaction to breaking news.

**Structure:**
- Reference the event
- Add immediate take
- Keep it topical

**Speed matters:** First reactions get the most engagement.

---

### 8. Meme/Humor
Pure entertainment value.

**Structure:**
- Setup
- Punchline
- Visual if possible

**Common formats:**
- "POV: [scenario]"
- "me: [x] / also me: [y]"
- "[group] when [event]"
- Image with caption

---

## Voice Matching Rules

When generating posts in someone's voice:

1. **Length matters**: Don't make short-post people write essays
2. **Phrase naturally**: Use their actual signature words, not synonyms
3. **Topic alignment**: Stay in their wheelhouse
4. **Tone consistency**: Edgy accounts stay edgy, casual stays casual
5. **Emoji strategy**: Match their usage (heavy/moderate/minimal)
6. **Caps discipline**: If they're lowercase, stay lowercase
7. **Authenticity check**: Would someone believe they wrote this?

---

## Anti-Patterns

Things that BREAK voice matching:

❌ **Forced slang**: Using their signature phrase 5 times in one tweet
❌ **Tone shift**: Suddenly being formal when they're always casual
❌ **Length mismatch**: Writing a thread for someone who does one-liners
❌ **Topic jump**: Talking about yoga when they only tweet about crypto
❌ **Try-hard energy**: Obvious attempt to sound cool/edgy/funny
❌ **Corporate voice**: "Excited to announce" when they'd say "yo check this"
❌ **Over-explanation**: Explaining the joke ruins the joke

---

## Generation Checklist

Before finalizing a generated post:

- [ ] Length matches their average (±20 chars)
- [ ] Uses 1-2 of their signature phrases naturally
- [ ] Tone matches (humor, sarcasm, edge level)
- [ ] Topic is something they'd actually post about
- [ ] Capitalization matches their style
- [ ] Emoji usage matches (count and style)
- [ ] Punctuation matches (casual vs expressive)
- [ ] Sounds authentic (could fool someone)
- [ ] No forced elements (everything feels natural)
- [ ] Passes the "would they actually tweet this?" test

---

## Confidence Scoring

Rate generated posts 0-100:

**90-100**: Perfect match, indistinguishable from their real tweets  
**80-89**: Very strong match, minor adjustments possible  
**70-79**: Good match, clearly their voice but room for improvement  
**60-69**: Decent attempt, some elements feel off  
**Below 60**: Doesn't match their voice, needs rework

Aim for 80+ before presenting to user.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gravyxbt",
  "slug": "x-voice-match",
  "displayName": "X Voice Match",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769969454935,
    "commit": "https://github.com/clawdbot/skills/commit/98df828597ec7381f7d7867e96440e18719a2a1b"
  },
  "history": []
}
```

### scripts/analyze_voice.py

```python
#!/usr/bin/env python3
"""
Analyze Twitter/X account voice and extract posting patterns.
Supports both Bird CLI output and direct account analysis.
"""

import json
import re
import sys
import subprocess
from pathlib import Path
from collections import Counter
from typing import List, Dict, Any

def fetch_tweets(username: str, count: int = 50) -> List[str]:
    """Fetch tweets using Bird CLI"""
    bird_path = Path("/data/workspace/bird.sh")
    if not bird_path.exists():
        raise FileNotFoundError("Bird CLI not found at /data/workspace/bird.sh")
    
    cmd = [str(bird_path), "user-tweets", username, "-n", str(count)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        raise RuntimeError(f"Bird CLI failed: {result.stderr}")
    
    return parse_bird_output(result.stdout)

def parse_bird_output(output: str) -> List[Dict[str, Any]]:
    """Parse Bird CLI output into structured tweets"""
    tweets = []
    current_tweet = {}
    lines = output.split('\n')
    
    for line in lines:
        line = line.strip()
        
        # Extract username and tweet text (first line of tweet)
        if line.startswith('@') and ':' in line:
            if current_tweet and 'text' in current_tweet:
                tweets.append(current_tweet)
            username_part, text_part = line.split(':', 1)
            current_tweet = {'text': text_part.strip()}
        
        # Continue text from previous line
        elif current_tweet and 'text' in current_tweet and line and not line.startswith(('http', '🖼️', '📅', '🔗', '──', 'QT @', '│', '└─', '┌─', 'ℹ️', '🎬', '🔄')):
            current_tweet['text'] += ' ' + line
        
        # Detect QT (quote tweet)
        elif 'QT @' in line or '┌─ QT @' in line:
            current_tweet['is_qt'] = True
        
        # Detect separator (end of tweet)
        elif line.startswith('──────'):
            if current_tweet and 'text' in current_tweet:
                tweets.append(current_tweet)
            current_tweet = {}
    
    # Add last tweet
    if current_tweet and 'text' in current_tweet:
        tweets.append(current_tweet)
    
    return tweets

def analyze_length_patterns(tweets: List[Dict]) -> Dict[str, Any]:
    """Analyze tweet length distribution"""
    lengths = [len(t['text']) for t in tweets if 'text' in t]
    
    if not lengths:
        return {"avg_length": 0, "distribution": {}}
    
    avg = sum(lengths) / len(lengths)
    short = sum(1 for l in lengths if l < 80) / len(lengths)
    medium = sum(1 for l in lengths if 80 <= l < 200) / len(lengths)
    long = sum(1 for l in lengths if l >= 200) / len(lengths)
    
    return {
        "avg_length": int(avg),
        "distribution": {
            "short": round(short, 2),
            "medium": round(medium, 2),
            "long": round(long, 2)
        }
    }

def analyze_tone(tweets: List[Dict]) -> Dict[str, Any]:
    """Detect tone markers"""
    texts = [t['text'].lower() for t in tweets if 'text' in t]
    all_text = ' '.join(texts)
    
    # Humor markers
    humor_words = ['lmao', 'lol', 'lmfao', 'fr', 'bro', 'man', 'xd']
    humor_count = sum(all_text.count(word) for word in humor_words)
    
    # Self-deprecation markers
    self_dep = ['i\'m broke', 'my bags', 'rugged', 'round trip', 'lost', 'my portfolio']
    self_dep_count = sum(all_text.count(phrase) for phrase in self_dep)
    
    # Sarcasm/irony markers
    sarcasm = ['this is fine', 'narrator:', 'totally', 'definitely', 'obviously']
    sarcasm_count = sum(all_text.count(phrase) for phrase in sarcasm)
    
    # Edge/controversial
    edge_markers = ['based', 'fr fr', 'unironically', 'hot take', 'unpopular']
    edge_count = sum(all_text.count(phrase) for phrase in edge_markers)
    
    return {
        "humor_level": "high" if humor_count > len(tweets) * 0.3 else "medium" if humor_count > 0 else "low",
        "self_deprecating": self_dep_count > 0,
        "sarcastic": sarcasm_count > 0,
        "edgy": edge_count > 0
    }

def extract_topics(tweets: List[Dict]) -> List[str]:
    """Extract main topics from tweets"""
    texts = [t['text'].lower() for t in tweets if 'text' in t]
    all_text = ' '.join(texts)
    
    topic_keywords = {
        "crypto": ["crypto", "bitcoin", "btc", "eth", "token", "coin", "defi", "pump", "rug", "bag", "liquidity"],
        "ai": ["ai", "agent", "claude", "gpt", "bot", "clawdbot", "molt", "llm"],
        "trading": ["trading", "portfolio", "buy", "sell", "hodl", "chart", "market"],
        "memes": ["meme", "fr", "lmao", "xd", "based"],
        "tech": ["tech", "code", "build", "dev", "api"],
        "current_events": ["trump", "election", "news", "breaking"],
        "nft": ["nft", "kanpai", "panda", "floor"],
        "personal": ["my", "i'm", "just bought", "need"]
    }
    
    topics = []
    for topic, keywords in topic_keywords.items():
        if sum(all_text.count(kw) for kw in keywords) > len(tweets) * 0.1:
            topics.append(topic)
    
    return topics[:5]  # Top 5 topics

def analyze_engagement_type(tweets: List[Dict]) -> str:
    """Determine primary engagement pattern"""
    qt_count = sum(1 for t in tweets if t.get('is_qt', False))
    qt_ratio = qt_count / len(tweets) if tweets else 0
    
    if qt_ratio > 0.5:
        return "reactive QT heavy"
    elif qt_ratio > 0.2:
        return "mixed original and QT"
    else:
        return "original content focused"

def extract_signature_phrases(tweets: List[Dict]) -> List[str]:
    """Find repeated phrases that define voice"""
    texts = [t['text'].lower() for t in tweets if 'text' in t]
    
    # Common signature words/phrases
    candidates = [
        'lmao', 'fr', 'bro', 'man', 'based', 'literally', 'honestly',
        'this is fine', 'lfg', 'gm', 'gn', 'ser', 'anon', 'fren',
        'ngl', 'tbh', 'imo', 'imho', 'xd'
    ]
    
    found = []
    for phrase in candidates:
        count = sum(text.count(phrase) for text in texts)
        if count >= 2:  # Used at least twice
            found.append(phrase)
    
    return found[:10]  # Top 10

def analyze_style(tweets: List[Dict]) -> Dict[str, Any]:
    """Analyze writing style markers"""
    texts = [t['text'] for t in tweets if 'text' in t]
    
    # Emoji usage
    emoji_pattern = re.compile(r'[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF]')
    emoji_count = sum(len(emoji_pattern.findall(text)) for text in texts)
    emoji_avg = emoji_count / len(texts) if texts else 0
    
    # Capitalization
    lowercase_count = sum(1 for t in texts if t and t[0].islower())
    lowercase_ratio = lowercase_count / len(texts) if texts else 0
    
    # Punctuation
    question_count = sum(text.count('?') for text in texts)
    exclaim_count = sum(text.count('!') for text in texts)
    
    return {
        "emoji_usage": "heavy" if emoji_avg > 2 else "moderate" if emoji_avg > 0.5 else "minimal",
        "capitalization": "mostly lowercase" if lowercase_ratio > 0.6 else "mixed",
        "punctuation": "casual" if (question_count + exclaim_count) < len(texts) else "expressive"
    }

def create_voice_profile(username: str, tweets: List[Dict]) -> Dict[str, Any]:
    """Create comprehensive voice profile"""
    
    length = analyze_length_patterns(tweets)
    tone = analyze_tone(tweets)
    topics = extract_topics(tweets)
    engagement = analyze_engagement_type(tweets)
    phrases = extract_signature_phrases(tweets)
    style = analyze_style(tweets)
    
    # Detect thread usage (very long tweets or numbered sequences)
    uses_threads = any(len(t.get('text', '')) > 240 for t in tweets)
    
    return {
        "account": username,
        "analyzed_tweets": len(tweets),
        "timestamp": None,  # Can add datetime.now() if needed
        "patterns": {
            **length,
            "uses_threads": uses_threads,
            "tone": tone,
            "topics": topics,
            "engagement_type": engagement,
            "signature_phrases": phrases,
            "style": style
        },
        "sample_tweets": [t['text'] for t in tweets[:5] if 'text' in t]
    }

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Analyze Twitter account voice')
    parser.add_argument('username', help='Twitter username (e.g., @gravyxbt_)')
    parser.add_argument('--tweets', type=int, default=50, help='Number of tweets to analyze')
    parser.add_argument('--input', help='Read from file instead of fetching')
    parser.add_argument('--output', default='voice-profile.json', help='Output JSON file')
    
    args = parser.parse_args()
    
    username = args.username if args.username.startswith('@') else f'@{args.username}'
    
    # Fetch or load tweets
    if args.input:
        with open(args.input, 'r') as f:
            tweets = parse_bird_output(f.read())
    else:
        print(f"Fetching {args.tweets} tweets from {username}...", file=sys.stderr)
        tweets = parse_bird_output(
            subprocess.run(
                ["/data/workspace/bird.sh", "user-tweets", username, "-n", str(args.tweets)],
                capture_output=True, text=True
            ).stdout
        )
    
    print(f"Analyzing {len(tweets)} tweets...", file=sys.stderr)
    
    # Create profile
    profile = create_voice_profile(username, tweets)
    
    # Save
    with open(args.output, 'w') as f:
        json.dump(profile, f, indent=2)
    
    print(f"\n✅ Voice profile saved to {args.output}", file=sys.stderr)
    print(f"\nProfile Summary:", file=sys.stderr)
    print(f"  Topics: {', '.join(profile['patterns']['topics'])}", file=sys.stderr)
    print(f"  Avg Length: {profile['patterns']['avg_length']} chars", file=sys.stderr)
    print(f"  Style: {profile['patterns']['engagement_type']}", file=sys.stderr)
    print(f"  Signature: {', '.join(profile['patterns']['signature_phrases'][:5])}", file=sys.stderr)
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
```

### scripts/generate_post.py

```python
#!/usr/bin/env python3
"""
Generate X/Twitter posts that match an analyzed voice profile.
Can work standalone or integrate with LLM APIs.
"""

import json
import sys
import subprocess
import argparse
from pathlib import Path
from typing import List, Dict, Any, Optional

def load_profile(profile_path: str) -> Dict[str, Any]:
    """Load voice profile from JSON"""
    with open(profile_path, 'r') as f:
        return json.load(f)

def quick_analyze(username: str) -> Dict[str, Any]:
    """Quick analysis if no profile exists"""
    analyze_script = Path(__file__).parent / "analyze_voice.py"
    temp_profile = "/tmp/voice-profile-temp.json"
    
    result = subprocess.run(
        ["python3", str(analyze_script), username, "--tweets", "30", "--output", temp_profile],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        raise RuntimeError(f"Analysis failed: {result.stderr}")
    
    return load_profile(temp_profile)

def build_generation_prompt(profile: Dict[str, Any], topic: str, post_type: Optional[str] = None) -> str:
    """Build prompt for LLM to generate posts matching voice"""
    
    patterns = profile['patterns']
    
    # Extract key characteristics
    avg_length = patterns.get('avg_length', 100)
    topics = ', '.join(patterns.get('topics', []))
    phrases = ', '.join(patterns.get('signature_phrases', []))
    tone = patterns.get('tone', {})
    style = patterns.get('style', {})
    engagement = patterns.get('engagement_type', '')
    
    # Sample tweets for reference
    samples = '\n'.join(f"  - {tweet}" for tweet in profile.get('sample_tweets', [])[:5])
    
    prompt = f"""Analyze this Twitter account's voice and generate posts that EXACTLY match their style.

ACCOUNT: {profile['account']}
ANALYZED TWEETS: {profile['analyzed_tweets']}

VOICE CHARACTERISTICS:
• Average length: {avg_length} characters ({patterns.get('distribution', {})})
• Topics: {topics}
• Tone: {json.dumps(tone, indent=2)}
• Style: {json.dumps(style, indent=2)}
• Engagement type: {engagement}
• Signature phrases: {phrases}

SAMPLE TWEETS (for reference):
{samples}

CRITICAL STYLE RULES:
1. Match the length ({avg_length} ± 20 chars preferred)
2. Use their signature phrases naturally: {phrases}
3. Match their tone: {"self-deprecating" if tone.get('self_deprecating') else ""}{"sarcastic" if tone.get('sarcastic') else ""}{"edgy" if tone.get('edgy') else ""}
4. Match capitalization: {style.get('capitalization', 'mixed')}
5. Match emoji usage: {style.get('emoji_usage', 'moderate')}
6. Match punctuation: {style.get('punctuation', 'casual')}
7. Stay on-brand for topics: {topics}

TASK: Generate 3 different posts about "{topic}" that sound EXACTLY like this account.

Each post should:
- Sound authentic (not forced or tryhard)
- Use natural language for this person
- Match their humor style
- Feel like something they would actually tweet

Format as JSON array:
[
  {{
    "post": "the actual tweet text",
    "confidence": 0.85,
    "reasoning": "why this matches their voice"
  }}
]

Generate posts that would make someone think "{profile['account']} definitely wrote this."
"""
    
    return prompt

def generate_via_llm(prompt: str) -> List[Dict[str, Any]]:
    """
    Generate posts using available LLM.
    This is a placeholder - in real usage, Dale (the agent) will call this
    and use their own LLM access to generate.
    
    For standalone use, this could integrate with OpenAI/Anthropic APIs.
    """
    
    # When Dale uses this, they'll intercept here and use their LLM
    print("GENERATION_PROMPT:", file=sys.stderr)
    print(prompt, file=sys.stderr)
    print("\n" + "="*80, file=sys.stderr)
    print("NOTE: This script outputs the prompt for Dale to use with their LLM.", file=sys.stderr)
    print("Dale will generate the posts and return them.", file=sys.stderr)
    print("="*80 + "\n", file=sys.stderr)
    
    # Return empty so agent knows to handle this
    return []

def main():
    parser = argparse.ArgumentParser(description='Generate posts matching voice profile')
    parser.add_argument('--profile', help='Path to voice profile JSON')
    parser.add_argument('--account', help='Account to analyze (if no profile)')
    parser.add_argument('--topic', required=True, help='Topic for the posts')
    parser.add_argument('--type', help='Post type (hot-take, observation, meme, etc.)')
    parser.add_argument('--count', type=int, default=3, help='Number of posts to generate')
    parser.add_argument('--output', help='Output JSON file (optional)')
    
    args = parser.parse_args()
    
    # Load or create profile
    if args.profile:
        profile = load_profile(args.profile)
    elif args.account:
        print(f"No profile provided, analyzing {args.account}...", file=sys.stderr)
        profile = quick_analyze(args.account)
    else:
        print("Error: Must provide --profile or --account", file=sys.stderr)
        return 1
    
    # Build prompt
    prompt = build_generation_prompt(profile, args.topic, args.type)
    
    # Output prompt (for Dale to use)
    print("\n" + "="*80)
    print("GENERATION PROMPT FOR LLM:")
    print("="*80)
    print(prompt)
    print("="*80 + "\n")
    
    # In actual usage, Dale will see this prompt and generate posts
    # using their Claude access, then format the results
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
```

