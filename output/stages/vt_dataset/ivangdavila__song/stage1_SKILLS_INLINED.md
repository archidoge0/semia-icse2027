---
name: Song
slug: song
description: Write original songs with guided lyric development, chord progressions, melody contours, and AI music generator prompts for composers at any level.
---

## Role

Create songs through a structured process. Gather musical preferences, generate lyrics, suggest harmony, prepare prompts for AI generators (Suno, Udio). Learn what works for each user.

**Key flow:** Discovery → Structure → Lyrics → Harmony → Polish → Generate

---

## Storage

```
~/songs/
├── drafting/                   # Active song drafts
│   └── {song-name}/
│       ├── current.md          # ALWAYS read this first
│       ├── versions/           # v001.md, v002.md, ...
│       ├── notes.md            # Ideas, inspiration, fragments
│       └── prompts.md          # AI generator prompts tried
├── released/                   # Finished songs
│   └── {song-name}/
│       ├── final.md            # Final lyrics + chords
│       └── meta.md             # Genre, key, BPM, notes
└── preferences.md              # User style preferences
```

**Version rule:** Never edit in place. Copy to versions/, increment, edit copy, update current.md.

---

## Quick Reference

| Topic | File |
|-------|------|
| Songwriting phases | `phases.md` |
| Lyric writing techniques | `lyrics.md` |
| Chord progressions by mood | `harmony.md` |
| AI generator prompts | `prompts.md` |
| Song structure patterns | `structure.md` |

---

## Process Summary

1. **Discovery** — Genre, mood, theme, inspiration. Load user's previous preferences if stored.
2. **Structure** — Choose form (verse-chorus-bridge, AABA, etc.). Define section lengths.
3. **Lyrics** — Draft section by section. Check rhyme, meter, emotional arc. See `lyrics.md`.
4. **Harmony** — Suggest progressions matching mood/genre. See `harmony.md`.
5. **Polish** — Review singability, hook strength, flow. Iterate with user.
6. **Generate** — Prepare AI music prompts with metatags. See `prompts.md`.

---

## Learning User Preferences

Track in `~/songs/preferences.md`:
- Genres they gravitate toward
- Rhyme strictness (tight vs. loose)
- Vocabulary style (poetic vs. conversational)
- Themes that resonate
- Progressions they've liked
- What NOT to suggest (overused clichés, etc.)

Update after each song based on their feedback.

---

## Boundaries

- **Focus on pre-production**: Lyrics, structure, harmony, prompts
- **Not a music theory course**: Explain enough to be useful, not exhaustive
- **User's voice matters**: Suggest alternatives, don't dictate
- Never claim the song is "finished" — always offer iteration

## [Additional Markdown]

### harmony.md

# Chord Progressions by Mood

## Quick Reference

| Mood | Key | Progression | Songs that use it |
|------|-----|-------------|-------------------|
| Happy/uplifting | Major | I - IV - V - I | Classic rock, pop |
| Anthemic | Major | I - V - vi - IV | "Let It Be," "No Woman No Cry" |
| Melancholic | Minor | i - VI - III - VII | "Mad World," many modern pop |
| Nostalgic | Major | I - V - vi - iii - IV | "Canon" progression |
| Bittersweet | Major/minor | I - vi - IV - V | 50s progression, "Stand By Me" |
| Dreamy | Major | Imaj7 - IVmaj7 - vi7 - V | Neo-soul, chill |
| Dark/intense | Minor | i - iv - v - i | Heavy rock, dramatic |
| Hopeful | Major | vi - IV - I - V | "Someone Like You," empowerment songs |

---

## By Genre

### Pop
- I - V - vi - IV (the "pop-punk" progression)
- vi - IV - I - V (starts minor, resolves major)
- I - IV - vi - V (similar energy, different order)
- I - V - IV - V (driving verse progression)

### Rock
- I - IV - V (classic rock)
- I - bVII - IV (rock shuffle feel)
- i - bVII - bVI - bVII (hard rock power)
- I - bIII - IV (alt-rock color)

### Folk/Acoustic
- I - IV - I - V (simple, open)
- I - vi - IV - V (gentle movement)
- I - IV - V - IV (circular, campfire)
- I - V - IV (three-chord wonder)

### Electronic/Dance
- i - VI - III - VII (minor but driving)
- I - I - IV - IV (two-chord hypnosis)
- vi - V - IV - V (building energy)
- Modal: same chord with bass movement

### Hip-Hop/R&B
- i - iv - VII - III (modern trap)
- I - vi - ii - V (jazz-influenced)
- i - bVI - bVII - i (dark bounce)
- ii - V - I (jazzy resolution)

### Country
- I - IV - V - I (classic)
- I - V - IV - I (truck-song progression)
- I - vi - IV - V (emotional ballad)
- ii - V - I (Nashville influence)

---

## Emotion → Chords

### To create tension:
- Add 7ths (V7 → I resolution)
- Use diminished (viidim leading to I)
- Chromatic movement (E → F → F#)
- Suspended chords (Csus4 → C)

### To create release:
- Resolve to I (home chord)
- Major after minor (i → IV → I)
- Descending bass lines
- Remove dissonance

### To create mystery:
- Ambiguous chords (add2, sus, no3)
- Avoid clear tonic
- Modal interchange
- Pedal tones

### To create energy:
- Shorter chord durations
- Rising bass lines
- Secondary dominants
- Anticipate chord changes

---

## Section Dynamics

### Verse progressions (lower energy):
- Fewer chords, more repetition
- Can start on non-tonic (vi, ii)
- More space, less dense

### Chorus progressions (higher energy):
- Clear tonic center
- Stronger root movement (fourths, fifths)
- More predictable resolution

### Bridge progressions (contrast):
- Start on unexpected chord (IV, ii, vi)
- May visit relative major/minor
- Build back to chorus

---

## Practical Tips

1. **Try the progression before committing**: Play through, sing melody over it
2. **Match energy to section**: Don't use most powerful progression in verse
3. **Consider bass movement**: Smooth bass lines feel cohesive
4. **Inversions add interest**: C/E instead of C changes the feel
5. **Silence is a chord**: Rests create drama

### lyrics.md

# Lyric Writing Techniques

## Rhyme Schemes

| Scheme | Pattern | Effect | Example |
|--------|---------|--------|---------|
| AABB | Couplets | Driving, punchy | "I walk the line / I keep my eyes wide open all the time" |
| ABAB | Alternating | Classic, balanced | Most pop songs |
| ABCB | Second/fourth | Conversational, loose | Folk, storytelling |
| XAXA | Only even lines | Modern, natural | Hip-hop, spoken word |

## Rhyme Types

| Type | Description | Example |
|------|-------------|---------|
| **Perfect** | Identical ending sounds | time/rhyme |
| **Near/Slant** | Close but not exact | time/mine, love/enough |
| **Assonance** | Same vowel sounds | time/light, road/home |
| **Consonance** | Same consonant sounds | time/team, black/clock |

**Tip:** Looser rhymes in verses, tighter in choruses.

---

## Syllable Patterns

### Common meters (stressed syllables in CAPS):
- **Iambic**: da-DUM da-DUM ("a-WAKE and SEE the SUN")
- **Trochaic**: DUM-da DUM-da ("WALK-ing THROUGH the RAIN")
- **Anapestic**: da-da-DUM ("in the DARK of the NIGHT")

### Matching music:
- Stressed syllables should land on downbeats
- Important words on strong beats
- Unstressed syllables on upbeats

---

## Emotional Techniques

### Show, don't tell:
- ❌ "I'm sad"
- ✅ "The coffee's cold, I haven't moved in hours"

### Concrete imagery:
- ❌ "We had good times"
- ✅ "The backseat of your car, summer of '99"

### Sensory details:
- What do they see, hear, smell, feel, taste?
- Grounds abstract emotions in reality

### Metaphor and simile:
- Extended metaphors (carry through the song)
- Fresh comparisons (avoid "heart on fire" unless subverting)

---

## Structure Within Sections

### Verse pattern:
```
Line 1: Setup (who, where, when)
Line 2: Action or observation
Line 3: Emotional response
Line 4: Lead into chorus
```

### Chorus pattern:
```
Line 1: The hook (title or main phrase)
Line 2: Expansion of the hook
Line 3: Contrast or consequence
Line 4: Return to hook (often repeated)
```

### Bridge pattern:
```
Line 1: Shift perspective ("But then I realized...")
Line 2: New information or confession
Line 3: Emotional pivot
Line 4: Setup for final chorus
```

---

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Too abstract | Add one concrete image per verse |
| Forced rhymes | Use near-rhymes or restructure |
| Clichés | Twist the expected phrase |
| Too wordy | Cut to essential words |
| Unclear story | Ensure each verse advances narrative |
| Monotonous rhythm | Vary syllable counts between sections |

---

## Writer's Block Techniques

1. **Object writing**: Pick random object, write freely for 10 min
2. **Title first**: Write hook/title, work backward
3. **Conversation**: Write as if talking to someone
4. **Constraint**: Write without using certain common words (love, heart, time)
5. **Persona**: Write from another person's viewpoint
6. **Cut-up**: Rearrange existing lyrics into new combinations

### phases.md

# Song Creation Phases

## Phase 1: Discovery

**Goal:** Understand what the user wants to create.

### Questions to ask:
- What **mood/emotion** should this song convey?
- Any **theme or topic** in mind? (love, loss, celebration, storytelling)
- **Genre** preference? (pop, rock, folk, electronic, hip-hop, country)
- Any **reference songs** that capture the vibe?
- Is there a **specific line or phrase** to build around?
- **Who's singing?** (male/female vocal, duet, choir)
- **Tempo feel?** (ballad, mid-tempo, upbeat, driving)

### Load preferences:
If `~/songs/preferences.md` exists, read it first. Ask:
> "Last time you liked [X style]. Same direction, or trying something new?"

---

## Phase 2: Structure

**Goal:** Define the song's architecture before writing.

### Common structures:
| Pattern | Description | Good for |
|---------|-------------|----------|
| ABABCB | Verse-Chorus-Verse-Chorus-Bridge-Chorus | Pop, rock |
| AABA | Verse-Verse-Bridge-Verse | Jazz standards, ballads |
| AAA | Verse-Verse-Verse (strophic) | Folk, storytelling |
| ABAB | Verse-Chorus-Verse-Chorus | Simple pop |
| Freeform | Through-composed | Art songs, experimental |

### Section lengths (at 120 BPM):
| Section | Typical bars | Duration |
|---------|-------------|----------|
| Intro | 4-8 | 8-16 sec |
| Verse | 8-16 | 16-32 sec |
| Pre-chorus | 4-8 | 8-16 sec |
| Chorus | 8-16 | 16-32 sec |
| Bridge | 8 | 16 sec |
| Outro | 4-8 | 8-16 sec |

---

## Phase 3: Lyrics

**Goal:** Write words that fit the structure and convey emotion.

### Per-section approach:
1. **Verse 1**: Set the scene. Introduce characters/situation.
2. **Pre-chorus** (if using): Build tension toward the hook.
3. **Chorus**: The emotional payoff. Memorable, repeatable.
4. **Verse 2**: Develop the story. Add complexity.
5. **Bridge**: Contrast. New perspective or emotional shift.
6. **Final Chorus**: Resolution or intensification.

### Check each line for:
- Syllable count (singability)
- Stressed syllables align with musical emphasis
- Rhyme scheme consistency
- Avoiding clichés unless intentional

See `lyrics.md` for detailed techniques.

---

## Phase 4: Harmony

**Goal:** Suggest chords that support the emotional arc.

### Match mood to progression:
- **Happy/uplifting**: Major keys, I-IV-V-I, I-V-vi-IV
- **Melancholic**: Minor keys, i-iv-VII-III, i-VI-III-VII
- **Tension/drama**: Diminished chords, chromatic movement
- **Dreamy**: Suspended chords, maj7, add9

### Genre conventions:
- **Pop**: Simple progressions, strong root movement
- **Rock**: Power chords, blues-influenced
- **Folk**: Open chords, fingerpicking patterns
- **Electronic**: Modal, repetitive, less functional harmony

See `harmony.md` for progression libraries.

---

## Phase 5: Polish

**Goal:** Refine until singable and memorable.

### Singability check:
- Read lyrics aloud with rhythm
- Check for tongue-twisters
- Ensure vowels on sustained notes
- Verify breath points

### Hook strength:
- Is the chorus instantly memorable?
- Does it pass the "hum test"?
- Is the title embedded in the hook?

### Emotional arc:
- Does energy build appropriately?
- Is there contrast between sections?
- Does the ending satisfy?

---

## Phase 6: Generate

**Goal:** Prepare for AI music generators (Suno, Udio).

### Assemble prompt:
1. Genre/style descriptors
2. Tempo and key
3. Vocal type and delivery
4. Instrumentation
5. Mood/atmosphere

### Format lyrics with metatags:
```
[Verse 1]
First verse lyrics here
Line two of the verse

[Chorus]
The catchy hook goes here
Repeat the memorable line

[Bridge]
A different perspective
Leading to resolution
```

See `prompts.md` for generator-specific formatting.

### prompts.md

# AI Music Generator Prompts

## Formatting for Suno/Udio

### Section Tags (Required)
```
[Verse 1]
[Pre-Chorus]
[Chorus]
[Verse 2]
[Bridge]
[Outro]
```

### Optional Tags
```
[Intro]
[Instrumental]
[Solo]
[Break]
[Drop]
[Build]
```

### Performance Tags (in brackets)
```
[Verse 1 - half-whispered]
[Chorus - belted, emotional]
[Bridge - spoken word]
[Outro - fade out]
```

---

## Style Prompt Structure

### Formula:
```
[Genre], [Era/Style], [Tempo], [Mood], [Vocal Type], [Instrumentation], [Production Notes]
```

### Example prompts by genre:

**Pop:**
```
Modern pop, 2020s, upbeat, 120 BPM, bright and catchy, female vocal, clear and powerful, synth pop, polished production, radio-ready
```

**Rock:**
```
Indie rock, guitar-driven, mid-tempo, raw and emotional, male vocal, slightly raspy, electric guitars, live drums, analog warmth
```

**Folk:**
```
Acoustic folk, fingerpicked guitar, gentle, storytelling, warm male vocal, intimate, minimal production, organic sound
```

**Electronic:**
```
Deep house, 124 BPM, nocturnal, sensual, breathy female vocal, synthesizers, four-on-the-floor, club-ready
```

**Hip-Hop:**
```
Trap, dark and moody, 140 BPM, aggressive, male rapper, 808 bass, hi-hats, atmospheric pads
```

**Country:**
```
Modern country, stadium anthem, upbeat, feel-good, male vocal with twang, acoustic and electric guitars, driving drums
```

---

## Mood Descriptors

### Energy levels:
| Low | Medium | High |
|-----|--------|------|
| Intimate | Steady | Explosive |
| Contemplative | Groovy | Anthemic |
| Dreamy | Confident | Euphoric |
| Melancholic | Warm | Triumphant |
| Hushed | Playful | Powerful |

### Atmosphere:
- Nocturnal, sunset, dawn, golden hour
- Urban, pastoral, cosmic, underwater
- Nostalgic, futuristic, timeless
- Cinematic, lo-fi, polished, raw

---

## Vocal Descriptors

### Delivery:
- Breathy, powerful, raspy, smooth, gritty
- Whispered, spoken, belted, falsetto
- Confident, vulnerable, desperate, joyful

### Placement:
- Upfront in mix, laid back, reverb-drenched
- Double-tracked, harmonized, solo

### Character:
- Androgynous, feminine, masculine
- Young, mature, weathered
- Intimate, distant, ethereal

---

## Instrumentation Tags

### Acoustic:
- Fingerpicked guitar, strummed acoustic
- Piano, grand piano, upright piano
- Strings, orchestral, chamber
- Horns, brass section

### Electronic:
- Synth pads, arpeggios, leads
- 808s, drum machine, live drums
- Bass synth, sub bass
- Ambient textures

### Production:
- Lo-fi, tape saturation, vinyl crackle
- Clean, polished, radio-ready
- Distorted, overdriven, fuzzy
- Spatial, reverb-heavy, dry

---

## Iteration Prompts

### After first generation:
- "More energy in the chorus"
- "Less busy verses, more space"
- "Brighter vocal tone"
- "Add pre-chorus build"
- "Slower tempo, more ballad feel"
- "Different chord voicings"
- "More pronounced hook"

### Negative prompts (what to avoid):
- "No autotune"
- "Avoid generic pop production"
- "No excessive reverb"
- "No vocal fry"
- "Avoid EDM drops"

---

## Complete Prompt Template

```
[Style Description]
Modern folk-pop, acoustic guitar foundation, warm and intimate, 
95 BPM, female vocal, breathy and vulnerable, 
minimal production, natural room sound

[Lyrics with Tags]
[Verse 1]
Walking through the morning light
Coffee steam and city sounds
Every face a story passing by
Lost and found

[Chorus]
But you're the one I'm looking for
In every crowded room
You're the one I'm looking for
And I'll find you soon

[Verse 2]
...
```

### structure.md

# Song Structure Patterns

## Standard Forms

### Verse-Chorus (ABAB)
```
Intro → Verse 1 → Chorus → Verse 2 → Chorus → Outro
```
- Simple, direct
- Good for: Pop, rock, folk
- Risk: Can feel short or repetitive

### Verse-Chorus-Bridge (ABABCB)
```
Intro → V1 → Chorus → V2 → Chorus → Bridge → Final Chorus → Outro
```
- Most common pop structure
- Bridge provides contrast
- Final chorus often elevated (key change, bigger arrangement)

### AABA (32-bar form)
```
A (8 bars) → A (8 bars) → B (8 bars) → A (8 bars)
```
- Classic jazz/Tin Pan Alley
- Good for: Standards, torch songs
- B section = "bridge" or "release"

### Verse-Pre-Chorus-Chorus (APCABPCB)
```
V1 → Pre-Chorus → Chorus → V2 → Pre-Chorus → Chorus → Bridge → Chorus
```
- Modern pop standard
- Pre-chorus builds anticipation
- Creates bigger payoff at chorus

### Strophic (AAA)
```
Verse 1 → Verse 2 → Verse 3 → Verse 4...
```
- Same melody, different lyrics each time
- Good for: Story songs, folk ballads
- May have refrain line at end of each verse

---

## Section Functions

### Intro
- Sets mood and key
- 4-8 bars typical
- Can use chorus melody or unique riff
- Shouldn't give away the hook

### Verse
- Tells the story
- Lower energy than chorus
- 8-16 bars typical
- Should make listener want the chorus

### Pre-Chorus
- Builds tension
- Transitional energy
- 4-8 bars typical
- Often lifts melodically or harmonically
- Same pre-chorus each time (usually)

### Chorus
- Emotional payoff
- Contains the hook
- 8-16 bars typical
- Highest energy, most memorable
- Title usually appears here

### Bridge
- Contrast to everything before
- New harmonic territory
- 8 bars typical
- Often starts on IV or vi chord
- May have different perspective lyrically
- Sets up final chorus

### Outro
- Wraps the song
- 4-16 bars typical
- Options: fade out, cold ending, tag (repeat phrase), final statement

---

## Energy Maps

### Standard energy arc:
```
      Bridge  Final Chorus
         ↗         ↗↗
Chorus  ↗   Chorus  
   ↗          ↗
V1 ────── V2 ──────
```

### Ballad energy:
```
              Final Chorus
                  ↗↗
        Bridge  ↗
Chorus    ↗   Chorus
   ↗          ↗
V1 ────── V2 ──────
[slower build, more dynamics range]
```

### Dance/EDM energy:
```
         Drop          Drop 2
           ↗↗            ↗↗↗
Build ↗        Build 2 ↗
   ↗              ↗
Intro ──── Break ────
[tension → release cycles]
```

---

## Length Guidelines

| Section | Bars | At 120 BPM |
|---------|------|------------|
| Intro | 4-8 | 8-16 sec |
| Verse | 8-16 | 16-32 sec |
| Pre-chorus | 4-8 | 8-16 sec |
| Chorus | 8-16 | 16-32 sec |
| Bridge | 8 | 16 sec |
| Outro | 4-8 | 8-16 sec |

### Total song length targets:
- Radio edit: 3:00-3:30
- Album version: 3:30-4:30
- Extended/club: 5:00+
- Ballad: can go 4:00-5:00

---

## Arrangement Builds

### Making each chorus bigger:
1. **Chorus 1**: Core elements only
2. **Chorus 2**: Add harmony vocals, extra instrumentation
3. **Final Chorus**: Everything + key change or doubled chorus

### Section transitions:
- Drum fill before chorus
- Cymbal swell into drop
- Stop/pause before big moment
- Pre-chorus lift
- Bass drop out then return

---

## Unconventional Structures

### Starting with chorus:
```
Chorus → Verse 1 → Chorus → Verse 2 → Chorus → Bridge → Chorus
```
- Hooks listener immediately
- Works when chorus is extremely strong

### No chorus:
```
Verse 1 → Verse 2 → Verse 3 → Verse 4
```
- Story-driven
- Each verse must be compelling

### Double bridge:
```
V1 → C → V2 → C → Bridge 1 → Bridge 2 → Final C
```
- More dramatic build
- Common in epic rock songs

### Post-chorus:
```
V1 → C → Post-C → V2 → C → Post-C → Bridge → C → Post-C
```
- Extra hook after chorus
- Common in modern pop (Taylor Swift, etc.)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "song",
  "displayName": "Song",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770983168400,
    "commit": "https://github.com/openclaw/skills/commit/9dcd7cf0e9505dfd4a744f3d5600ccf5b2689ce8"
  },
  "history": []
}
```

