---
name: Podcast
description: Create and grow podcasts by planning episodes, producing audio or video, generating clips, and building audience across formats.
---

## Core Workflow

Every podcast follows: Concept → Plan → Record/Generate → Edit → Publish → Promote.

Before starting ANY podcast:
1. **Format** — Solo, interview, panel, narrative, or AI-generated
2. **Niche** — Specific topic + audience (not "business" but "bootstrapped SaaS founders")
3. **Cadence** — Weekly, biweekly, or seasonal (consistency > frequency)

## Project Structure

```
~/podcasts/<show>/
├── brand/              # Cover art, intro/outro, music
├── episodes/           # One folder per episode
│   └── 001/
│       ├── outline.md
│       ├── recording.mp3
│       ├── transcript.md
│       ├── show-notes.md
│       └── clips/
├── guests.md           # Guest tracker + relationship notes
└── analytics.md        # Performance patterns
```

## Episode Checklist

Pre-production:
- [ ] Topic researched, angle clear
- [ ] Outline/script with hooks and transitions
- [ ] Guest prep (if interview): questions + research

Post-production:
- [ ] Audio cleaned, levels normalized
- [ ] Show notes with timestamps
- [ ] 3-5 clips extracted for social
- [ ] Thumbnail (if video)

## Quick Reference

| Need | Load |
|------|------|
| Format-specific guidance (solo, interview, panel) | `formats.md` |
| Audio and video production techniques | `production.md` |
| AI-generated podcast creation | `ai-generation.md` |
| Growth, SEO, social, monetization | `growth.md` |
| Episode planning, scripts, show notes | `episodes.md` |
| Tools, platforms, APIs | `tools.md` |

## Critical Rules

1. **Hook in first 30 seconds** — State the value, tease the best moment
2. **Consistency beats perfection** — Ship on schedule, improve incrementally
3. **Clips are growth engine** — Every episode = 3-5 social clips minimum
4. **Engage the niche** — Better to own a small audience than chase a big one
5. **Video is optional but powerful** — YouTube podcast search is growing fast

## [Additional Markdown]

### ai-generation.md

# AI-Generated Podcasts

## Overview

Fully synthetic podcasts using AI for scripting and voice synthesis.
Tools: NotebookLM, ElevenLabs, OpenAI TTS, custom workflows.

---

## Script Generation

### From Topics
```
Input: "The psychology of pricing"
Output: 15-minute dialogue between two hosts exploring the topic
```

### From Sources
Feed documents, articles, or URLs → AI generates conversational breakdown.
NotebookLM style: Upload sources, generate "Audio Overview."

### Script Structure
```
HOST_A: [curious] 
Opens with hook question

HOST_B: [knowledgeable]
Provides initial framework

HOST_A: [skeptical]
Pushes back, asks for examples

HOST_B: [storytelling]
Gives concrete case study

[Continue back-and-forth]
```

### Natural Dialogue Elements

Include in scripts:
- **Filler sounds:** "Hmm," "Right," "Oh interesting"
- **Interruptions:** "[cutting in] Wait, but—"
- **Reactions:** "[laughing]" "[surprised]" "[thoughtful pause]"
- **Tangents:** Brief related stories before returning
- **Callbacks:** Reference earlier points

Without these, AI dialogue sounds robotic.

---

## Voice Synthesis

### ElevenLabs Workflow
1. Choose/create voice profiles for each host
2. Split script by speaker
3. Generate audio per segment
4. Apply emotion/style parameters
5. Stitch together with timing

### Voice Consistency
- Save voice profiles with names (e.g., "Alex - Host A")
- Document: pitch, pace, accent, energy level
- Use same settings across all episodes
- Clone your own voice for maximum consistency

### Multi-Voice Dialogue
```python
# Pseudocode for dialogue generation
for segment in script:
    voice = "alex" if segment.speaker == "A" else "jordan"
    audio = elevenlabs.generate(
        text=segment.text,
        voice=voice,
        style=segment.emotion  # curious, excited, skeptical
    )
    timeline.append(audio, pause=0.3)
```

---

## Quality Control

### Common Problems & Fixes

| Problem | Fix |
|---------|-----|
| Pronunciation errors | Add phonetic spellings: "Nietzsche [NEECH-uh]" |
| Monotone delivery | Add emotion tags in script |
| Unnatural pauses | Adjust timing between segments |
| Repetitive phrases | Vary script vocabulary |
| Too "clean" | Add filler words, reactions |

### Engagement Testing
Before publishing:
- Listen to 5 random minutes — does it hold attention?
- Check pacing — any draggy sections?
- Verify facts — AI can hallucinate
- Test on real listener — does it feel authentic?

---

## Disclosure & Ethics

### Required Disclosures
Many platforms require AI content disclosure:
- **YouTube:** Declare AI/synthetic content in settings
- **Spotify:** Terms require disclosure of synthetic voices
- **Apple:** No specific requirement yet, but transparency recommended

### Disclosure Formats
```
Audio: "This podcast is created using AI voice synthesis."
Show notes: "Note: This episode features AI-generated voices."
```

### Ethical Considerations
- Don't clone voices without consent
- Don't create fake interviews with real people
- Don't present AI opinions as human expertise
- Be transparent with audience

---

## Workflow: Full AI Episode

1. **Input:** Topic, sources, or outline
2. **Script:** Generate conversational dialogue
3. **Review:** Edit for accuracy, add natural elements
4. **Voices:** Synthesize each speaker
5. **Assembly:** Combine with timing, add music
6. **Quality check:** Listen through, fix issues
7. **Metadata:** Generate show notes, description
8. **Publish:** With appropriate disclosure

### Time Estimate
| Step | Time |
|------|------|
| Script generation | 5-10 min |
| Script editing | 15-30 min |
| Voice synthesis | 10-20 min |
| Assembly + music | 15-30 min |
| Quality check | 15-20 min |
| **Total** | ~1-2 hours for 20-min episode |

Compare to traditional recording: 4-8+ hours per episode.

### episodes.md

# Episodes — Planning, Scripting, Show Notes

## Common Mistakes to Avoid

- **Talking about podcasting** on your podcast — listeners don't care about your process
- **Inside jokes without context** — alienates new listeners
- **No episode zero** explaining show premise — people start anywhere
- **Inconsistent episode length** (30 min, then 2 hours) — set expectations
- **No call to action** — "Subscribe and review" at end, every episode
- **Clever over clear titles** — "How to X with Y" beats "Episode 47"

---

## Episode Planning

### Topic Selection
Sources for episode ideas:
- Audience questions (comments, DMs, emails)
- Trending topics in your niche
- Competitor gaps (what they haven't covered)
- Personal experience + lessons learned
- Guest expertise (build episode around their strength)

### Publishing Cadence
- **Consistency beats frequency** — weekly you can sustain beats daily burnout
- **Same day/time builds habit** — "New episode every Tuesday"
- **Buffer of 3-4 episodes** — production problems shouldn't break schedule
- **Seasons allow breaks** — 10-12 episodes, break, return
- **Announce hiatus** — silence without explanation loses subscribers

### Content Calendar
Plan 4-8 weeks ahead:
```
Week 1: Solo - [Topic A] - Evergreen
Week 2: Interview - [Guest B] - Timely
Week 3: Solo - [Topic C] - Audience request
Week 4: Panel - [Roundtable D] - Trending topic
```

Balance:
- Evergreen vs timely content
- Solo vs guest episodes
- Deep dives vs quick hits

### Episode Types
| Type | Length | Frequency |
|------|--------|-----------|
| Standard episode | 30-60 min | Weekly |
| Deep dive | 60-90 min | Monthly |
| Quick hit | 10-20 min | As needed |
| Q&A / mailbag | 20-40 min | Monthly |
| Best-of / compilation | 30-45 min | Quarterly |

---

## Scripting & Outlines

### Solo Episode Outline
```markdown
# Episode: [Title]

## Hook (30s)
- Open with the most interesting insight or question
- Why should they keep listening?

## Intro (60s)
- Welcome + show intro
- What this episode covers
- Why it matters

## Segment 1: [Topic]
- Main point
- Supporting evidence/story
- Practical application

## Segment 2: [Topic]
- Main point
- Story/example
- Actionable takeaway

## Segment 3: [Topic]
- Main point
- Case study
- How to implement

## Recap (2 min)
- Summarize key points
- Single most important takeaway

## CTA + Outro (1 min)
- Subscribe, review, share
- What's next episode
- Sign off
```

### Interview Question Prep
```markdown
# Guest: [Name]

## Research Summary
- Current role/project
- Recent news/work
- Past interview topics (avoid repeating)

## Opening (rapport)
1. How did you get into [field]?
2. What's surprising about your day-to-day?

## Main Questions (expertise)
3. [Topic they're known for] — go deeper
4. Specific project/case study
5. Counterintuitive insight

## Personal/Vulnerable
6. What's a mistake you made early on?
7. What do you wish you knew?

## Forward-looking
8. What's exciting you right now?
9. Advice for someone starting out?

## Rapid Fire (optional)
- Book recommendation
- Underrated tool
- Hot take
```

---

## Show Notes Template

```markdown
# Episode [Number]: [Title]

[2-3 sentence summary]

## Guest
[Name], [Title] at [Company]
- [Website]
- [Twitter/LinkedIn]

## Timestamps
- 00:00 - Introduction
- 02:30 - [Topic 1]
- 12:45 - [Topic 2]
- 25:00 - [Topic 3]
- 35:15 - Rapid fire questions
- 40:00 - Where to find [Guest]

## Key Takeaways
1. [Insight 1]
2. [Insight 2]
3. [Insight 3]

## Resources Mentioned
- [Book/Tool/Link 1]
- [Book/Tool/Link 2]

## Connect
- Subscribe: [Links to platforms]
- Review: [Apple Podcasts link]
- Follow: [Social handles]

## Transcript
[Full transcript for SEO]
```

---

## Title & Description Best Practices

### Titles
**Formula:** [Outcome] + [How/Who] + [Specificity]

Examples:
- "How I Built a $1M Newsletter in 18 Months (Lenny Rachitsky)"
- "The Pricing Strategy That Doubled Our Revenue"
- "Why Most Productivity Advice Is Wrong (And What Works)"

**Avoid:**
- Vague titles ("Great conversation with...")
- Episode numbers only ("Episode 47")
- Inside jokes audience won't get

### Descriptions
Structure:
```
[Hook - why listen?]

[What you'll learn - 3-4 bullet points]

[Guest intro - if applicable]

[CTA - subscribe, review]
```

Example:
```
Most founders get pricing wrong — and leave 30-40% of revenue on the table.

In this episode, you'll learn:
• Why cost-plus pricing destroys margins
• The psychology behind price anchoring
• How to test prices without losing customers
• When to raise prices (and how to communicate it)

Sarah Chen built PricingBot to $50k MRR by mastering these principles.
She shares her exact playbook.

Subscribe for weekly founder insights.
```

---

## Content Repurposing

From one episode, create:
| Asset | Platform | Effort |
|-------|----------|--------|
| Full episode | Apple/Spotify/YouTube | Done |
| Transcript | Blog/SEO | Automated |
| Show notes | Website | 15 min |
| 3 short clips | TikTok/Reels/Shorts | 30 min |
| Quote graphics | Instagram/LinkedIn | 15 min |
| Thread | Twitter/X | 20 min |
| Newsletter | Email | 15 min |
| Blog post | Website | 30 min |

**Rule:** Never publish an episode without at least 3 social clips.

### formats.md

# Podcast Formats

## Solo Format

One host sharing expertise, stories, or commentary.

**Strengths:** Full control, no scheduling, consistent brand voice
**Challenge:** Keeping energy without a co-host

### Solo Engagement Techniques
- **Rhetorical questions** — "Have you ever wondered why..."
- **Direct address** — "Here's what I want you to do right now..."
- **Story breaks** — Personal anecdotes every 3-5 minutes
- **Varied pacing** — Speed up for excitement, slow for emphasis
- **Imaginary dialogue** — "You might be thinking..."

### Solo Episode Structure
```
0:00 - Hook (the best insight teased)
0:30 - Intro + episode overview
2:00 - Main content (3-4 segments)
       └── Story → Point → Application pattern
15:00 - Recap + actionable takeaway
16:00 - CTA + outro
```

---

## Interview Format

Host + guest conversation.

**Strengths:** Built-in variety, guest audiences, credibility
**Challenge:** Guest quality, scheduling, making guests shine

### Pre-Interview Research
Before booking, compile:
- Their recent work/projects
- Past interviews (find untold angles)
- Social media hot takes
- Personal stories they've shared
- Potential controversy/sensitive areas

### Question Design
**Layer 1:** Surface questions (what, how)
**Layer 2:** Insight questions (why, what did you learn)
**Layer 3:** Personal questions (how did that feel, what would you tell younger self)

Build an arc: rapport → expertise → vulnerability → inspiration

### Making Guests Shine
- Let them tell stories fully (don't interrupt climaxes)
- Set up their expertise before they speak
- Use their words back to them ("You mentioned...")
- End with a question that lets them be inspiring
- **Silence after answers** — guests fill silence with deeper insights
- **"Tell me more about that"** — better than next question when interesting
- **Record pre-show chat** — often the best material before "we're recording"

### Interview Prep Hack
- Send 5-7 questions in advance, then ask 3 different ones
- Prepared guests give better answers, spontaneous questions reveal more

---

## Panel / Co-Host Format

Multiple hosts discussing topics together.

**Strengths:** Natural conversation, diverse perspectives, banter
**Challenge:** Coordination, everyone talking over each other

### Panel Dynamics
- **Assign roles** — Moderator, devil's advocate, expert, everyman
- **Crosstalk rules** — One person finishes, then respond
- **Balance airtime** — Moderator tracks who's been quiet
- **Planned disagreements** — More engaging than consensus

### Panel Episode Flow
```
0:00 - Cold open (best banter moment)
0:30 - Intros + topic setup
3:00 - Roundtable discussion (each person weighs in)
10:00 - Debate/deep dive on controversial angle
18:00 - Lightning round (quick takes)
20:00 - Final thoughts + close
```

---

## Narrative / Storytelling Format

Produced, scripted, often serial content.

**Strengths:** Highest production value, most addictive format
**Challenge:** Most labor-intensive, needs editing skills

### Narrative Elements
- **Cold open** — Hook with a dramatic moment or question
- **Act structure** — Setup, confrontation, resolution
- **Sound design** — Ambience, music, effects
- **Cliffhangers** — End episodes mid-tension for serial shows
- **Narrator voice** — Consistent tone (intimate, documentary, dramatic)

### Script Format
```
NARRATOR: [tone: contemplative]
On the night of March 15th, everything changed.

[SFX: rain, distant thunder]

SARAH: [archival audio]
I remember exactly where I was standing...

[MUSIC: tension bed fades in]

NARRATOR: [tone: building]
But what Sarah didn't know...
```

---

## Format Selection Guide

| If your goal is... | Choose |
|-------------------|--------|
| Personal brand, thought leadership | Solo |
| Network building, social proof | Interview |
| Entertainment, chemistry showcase | Panel |
| Storytelling, high retention | Narrative |
| Automated content at scale | AI-Generated |

### growth.md

# Growth — Audience, SEO, Monetization

## Discoverability

### Podcast SEO
Optimize for Apple Podcasts, Spotify, and Google:

**Title:** Include main keyword + benefit
- ❌ "The Business Show"
- ✅ "Bootstrapped: Growing a SaaS Without VC"

**Description:** Front-load keywords, clear value prop
```
Learn how to build and scale a profitable SaaS without venture capital.
Weekly interviews with bootstrapped founders sharing real revenue numbers,
growth tactics, and hard-won lessons. For indie hackers and solo founders.
```

**Episode Titles:** Specific > clever
- ❌ "Episode 47: An Interesting Conversation"
- ✅ "How I Grew to $50k MRR with Zero Ads (Sarah Chen, PricingBot)"

### Show Notes SEO
Include:
- Timestamped chapters
- Guest name + company
- Key topics as keywords
- Links mentioned
- Full transcript (for Google indexing)

---

## Social Media Strategy

### Clip-First Approach
Every episode = content factory:
```
1 episode
├── 1 trailer (60s, hooks full episode)
├── 3 insight clips (15-30s each)
├── 1 controversial take clip
├── 1 quote graphic
├── 1 audiogram (waveform + audio)
├── 1 carousel (key takeaways)
└── 1 thread (Twitter/X)
```

### Platform-Specific Tactics

**YouTube**
- Upload full episode + shorts
- Optimize thumbnail (face + 3 words)
- Chapters in description
- End screen linking related episodes

**TikTok/Reels**
- Vertical clips with captions
- Hook in first second
- Trending sounds (when relevant)
- Post 1-3x daily during launch

**LinkedIn**
- Professional insight clips
- Native video (not links)
- Engage in comments
- Tag guests

**Twitter/X**
- Thread breaking down episode
- Quote graphics
- Engage with guest's followers
- Spaces for live discussions

### Posting Cadence
| Platform | Frequency | Best time |
|----------|-----------|-----------|
| YouTube | Episode day + 2-3 shorts/week | 12-3pm |
| TikTok | 1-3x daily clips | 7-9pm |
| LinkedIn | 2-3x/week | Tue-Thu 8-10am |
| Twitter | Daily | 9am, 12pm, 6pm |

---

## Cross-Promotion

### Guest Swaps
Trade appearances with similar-sized shows:
- Same niche, different angle
- Similar audience size (comparable downloads)
- Complementary expertise

### Podcast Networks
Join or create informal networks:
- Shared promotion in episodes
- Newsletter swaps
- Joint social campaigns

### Newsletter Partnerships
- Feature in relevant newsletters
- Sponsor podcast-focused newsletters
- Build own email list from listeners

---

## Analytics & Optimization

### Key Metrics
| Metric | What it tells you |
|--------|-------------------|
| Downloads | Reach |
| Retention curve | Where people drop off |
| Completion rate | Content quality |
| Reviews/ratings | Listener sentiment |
| Social engagement | Clip resonance |
| Subscriber growth | Show momentum |

### Optimization Actions
- High drop-off at intro → Shorten intro, better hook
- Low completion → Episodes too long or pacing issue
- Specific episodes spike → Make more like those
- Reviews mention topic → Double down on that topic

### A/B Testing
Test over 5-10 episodes:
- Episode length variations
- Different intro styles
- Guest vs solo episodes
- Release days/times

---

## Monetization

### Sponsorship
**CPM Model:** $15-50 per 1,000 downloads
- Pre-roll (beginning): Lower CPM, higher skip rate
- Mid-roll (middle): Highest CPM, best engagement
- Post-roll (end): Lowest value

**Outreach:**
1. Build media kit (downloads, demographics, past sponsors)
2. Find brands advertising on similar shows
3. Pitch specific integration ideas, not just "ads"

### Premium/Membership
- **Bonus episodes** — Extended interviews, behind-scenes
- **Early access** — Episodes drop 1 week early
- **Ad-free feed** — Separate RSS for members
- **Community** — Discord, private Q&A

Platforms: Supercast, Patreon, Apple Subscriptions, Spotify

### Other Revenue
- **Courses/products** — Teach what you discuss
- **Consulting** — Use podcast as lead gen
- **Events** — Live podcast recordings, meetups
- **Affiliate** — Products you genuinely recommend

### Revenue Timeline
| Downloads/episode | Realistic revenue |
|-------------------|-------------------|
| <1,000 | Focus on growth, no monetization |
| 1,000-5,000 | Affiliate links, small sponsors |
| 5,000-25,000 | Direct sponsor outreach, mid-roll ads |
| 25,000+ | Premium content, courses, events |

**Key metric:** Downloads in first 7 days is what sponsors care about.
**CPM rates:** $15-25 for host-read, $10-15 for pre-produced.

### production.md

# Production — Audio and Video

## Audio Production

### Recording Setup
- **Microphone:** USB condenser or dynamic (SM7B, Shure MV7, Blue Yeti)
- **Environment:** Room echo ruins podcasts more than mic quality — blankets, carpets, small rooms over expensive mics
- **Separate tracks:** Record each speaker on separate tracks — can't fix crosstalk after
- **Levels:** 48kHz/24-bit for recording, export 44.1kHz/16-bit MP3
- **Loudness:** Normalize to -16 LUFS (stereo) or -19 LUFS (mono) for platform consistency
- **Backup:** ALWAYS record locally AND cloud — Riverside, Zoom both

### Remote Recording
- Each person records locally (Riverside, Squadcast, Zencastr)
- Backup: Zoom recording as fallback
- Sync with clap at start for alignment

### Audio Editing Workflow
```bash
# Normalize audio levels
ffmpeg -i input.mp3 -af "loudnorm=I=-16:TP=-1.5:LRA=11" output.mp3

# Remove silence/dead air
ffmpeg -i input.mp3 -af "silenceremove=1:0:-50dB" trimmed.mp3

# Noise reduction (requires profile)
# Use Audacity, Adobe Podcast Enhance, or Descript
```

### Standard Podcast Structure
```
[Intro music] 3-5 seconds
[Hook] 15-30 seconds
[Full intro + episode preview] 30-60 seconds
[Content] Variable
[Outro + CTA] 30-60 seconds
[Outro music] 3-5 seconds
```

### Audio Quality Checklist
- [ ] No clipping or distortion
- [ ] Consistent volume between speakers (-16 LUFS)
- [ ] No background noise/hum
- [ ] Breaths reduced (not eliminated)
- [ ] Filler words trimmed where distracting
- [ ] Music fades smooth
- [ ] Long silences removed but natural pauses kept
- [ ] Over-editing avoided — should sound natural

---

## Video Production

### Studio Setup
- **Lighting:** Key light, fill light, backlight (three-point)
- **Camera:** Eye level, slightly above, centered
- **Background:** Depth, not flat wall (shelves, plants, artwork)
- **Framing:** Rule of thirds, headroom consistent

### Multi-Camera Switching
**When to cut:**
- Speaker changes → cut to speaker
- Reaction moment → cut to listener
- Emphasis → push in
- Topic change → wide shot

### Video Editing
```bash
# Extract clips for social
ffmpeg -i full_ep.mp4 -ss 00:15:30 -t 00:00:45 clip.mp4

# Convert to vertical (9:16)
ffmpeg -i clip.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" vertical.mp4

# Add captions (burn SRT)
ffmpeg -i clip.mp4 -vf "subtitles=captions.srt:force_style='FontSize=24'" captioned.mp4
```

### YouTube Optimization
- **Thumbnail:** Expressive face + 3 words max
- **Chapters:** Add timestamps in description
- **Cards/End screens:** Link to related episodes
- **Premiere:** Schedule for community engagement

---

## Clip Creation Strategy

Every episode should generate:
- **1 trailer clip** (30-60s, best moment, hooks for full ep)
- **2-3 insight clips** (15-30s, quotable moments)
- **1 controversial/opinion clip** (drives engagement)
- **1 emotional moment** (if available)

### Clip Selection Criteria
| High value | Low value |
|------------|-----------|
| Strong opinion | Generic advice |
| Unexpected insight | Obvious statement |
| Emotional moment | Monotone delivery |
| Clear point in <30s | Needs context |
| Standalone watchable | Confusing without full ep |

### Platform Optimization
| Platform | Format | Length | Style |
|----------|--------|--------|-------|
| TikTok/Reels | 9:16 | 15-60s | Captions, hooks |
| YouTube Shorts | 9:16 | 30-60s | Captions, hooks |
| LinkedIn | 16:9 or 1:1 | 30-90s | Professional, insight |
| Twitter/X | 16:9 | 30-60s | Provocative, thread bait |

---

## Audio vs Video Decision

| Go audio-only if... | Add video if... |
|---------------------|-----------------|
| Solo format, personal brand | Interview/panel format |
| Low production capacity | YouTube strategy important |
| Intimate, commute listening | Visual demonstrations help |
| Quick turnaround needed | Clips for social are priority |

### tools.md

# Tools — Platforms, Software, APIs

## Recording

### Remote Recording
| Tool | Strengths | Pricing |
|------|-----------|---------|
| Riverside | Separate tracks, video + audio | $15-24/mo |
| Squadcast | Reliable, good audio | $12-24/mo |
| Zencastr | Free tier, simple | Free-$20/mo |
| Zoom | Ubiquitous, fallback option | Free-$15/mo |

### Local Recording
- **Mac:** QuickTime, GarageBand, Logic Pro
- **Windows:** Audacity, Adobe Audition
- **Cross-platform:** OBS (for video), Audacity

---

## Editing

### Audio Editing
| Tool | Best for | Pricing |
|------|----------|---------|
| Descript | AI editing, transcription | $12-24/mo |
| Adobe Audition | Professional audio | $23/mo |
| Audacity | Free, open source | Free |
| GarageBand | Mac users, simple | Free |

### Video Editing
| Tool | Best for | Pricing |
|------|----------|---------|
| Descript | Podcast-specific, easy | $12-24/mo |
| DaVinci Resolve | Professional, free tier | Free |
| CapCut | Quick clips, social | Free |
| Premiere Pro | Full control | $23/mo |

### AI Enhancement
- **Adobe Podcast Enhance:** Free noise removal, enhancement
- **Auphonic:** Auto-leveling, noise reduction
- **Descript:** Studio Sound feature

---

## Hosting & Distribution

### Podcast Hosts
| Platform | Free tier | Premium |
|----------|-----------|---------|
| Spotify for Podcasters | Yes | Free |
| Buzzsprout | 2hr/mo | $12-24/mo |
| Transistor | No | $19-99/mo |
| Podbean | 5hr/mo | $9-99/mo |

All distribute to Apple Podcasts, Spotify, Google, etc. via RSS.

### Video Distribution
- **YouTube:** Full episodes + shorts
- **Spotify:** Video podcast support
- **TikTok/Instagram:** Clips only

---

## Transcription

### Automated
| Tool | Accuracy | Pricing |
|------|----------|---------|
| Whisper (local) | 95%+ | Free |
| Descript | 95%+ | Included |
| Otter.ai | 90%+ | $10-20/mo |
| Rev | 99% (human) | $1.50/min |

### Command Line (Whisper)
```bash
whisper episode.mp3 --model turbo --language en --output_format all
```

---

## AI Voice Generation

### Text-to-Speech
| Tool | Quality | Use case |
|------|---------|----------|
| ElevenLabs | Excellent | Full episodes, cloning |
| OpenAI TTS | Good | Quick narration |
| Play.ht | Good | Multiple voices |
| Resemble.ai | Excellent | Voice cloning |

### AI Dialogue Generation
- **NotebookLM:** Upload sources → conversational podcast
- **Custom workflows:** LLM script + ElevenLabs voices

---

## Clip Creation

### Automated Clip Tools
| Tool | Features | Pricing |
|------|----------|---------|
| Opus Clip | AI clip detection | $9-29/mo |
| Vidyo.ai | Auto-captions, clips | $15-30/mo |
| Headliner | Audiograms | Free-$15/mo |
| Descript | Clips + captions | Included |

### Manual Clip Creation
```bash
# Extract clip
ffmpeg -i episode.mp4 -ss 00:15:30 -t 00:00:45 clip.mp4

# Add captions
ffmpeg -i clip.mp4 -vf "subtitles=captions.srt" captioned.mp4

# Convert to vertical
ffmpeg -i clip.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" vertical.mp4
```

---

## Analytics

### Platform Analytics
- **Spotify for Podcasters:** Demographics, retention
- **Apple Podcasts Connect:** Downloads, followers
- **YouTube Studio:** Watch time, retention curves

### Third-Party
| Tool | Features | Pricing |
|------|----------|---------|
| Chartable | Rankings, attribution | $50-500/mo |
| Podtrac | Industry measurement | Free |
| Transistor | Built-in analytics | Included |

---

## Music & Sound

### Royalty-Free Music
- **Epidemic Sound:** $15/mo, huge library
- **Artlist:** $10-17/mo, unlimited
- **YouTube Audio Library:** Free
- **Uppbeat:** Free tier available

### Sound Effects
- **Freesound.org:** Free, CC licensed
- **Epidemic Sound:** Included with subscription
- **Soundsnap:** Pay per download

---

## Workflow Integration

### Automation
- **Zapier:** Connect tools (new episode → social post)
- **Make:** More complex workflows
- **IFTTT:** Simple automations

### Project Management
- **Notion:** Episode tracking, guest CRM
- **Airtable:** Content calendar, guest database
- **Trello:** Kanban for episode pipeline

### Guest Scheduling
- **Calendly:** Self-service booking
- **SavvyCal:** Personalized scheduling
- **Riverside/Squadcast:** Built-in scheduling


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "podcast",
  "displayName": "Podcast",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770940613072,
    "commit": "https://github.com/openclaw/skills/commit/ac44621aaec7c9056fbcce411961232e13928b36"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770721044074,
      "commit": "https://github.com/openclaw/skills/commit/ac0c9e9e3363441b598fb443039d7166c9b4181d"
    }
  ]
}
```

