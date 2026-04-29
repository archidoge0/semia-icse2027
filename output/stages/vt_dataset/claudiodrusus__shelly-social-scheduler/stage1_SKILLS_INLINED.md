---
name: social-media-scheduler
description: Generate a full week of social media content for any topic. Outputs platform-optimized posts for Twitter/X, LinkedIn, and Instagram with hashtags and posting times.
triggers:
  - generate social media posts
  - create content calendar
  - weekly social media plan
---

# Social Media Scheduler 📅

Generate a full week of social media content for any topic or niche. Outputs platform-optimized posts for **Twitter/X**, **LinkedIn**, and **Instagram**.

## Usage

```bash
# Generate a week of posts for a topic
./generate.sh "artificial intelligence"

# Specify a niche audience
./generate.sh "sustainable fashion" "eco-conscious millennials"
```

### Arguments
1. **Topic/Niche** (required) — The subject for your content week
2. **Target Audience** (optional) — Who you're writing for (default: "general audience")

### Output
Creates `content-calendar.md` in the current directory with:
- 7 days of posts (Mon–Sun)
- 3 platform variants per day (Twitter, LinkedIn, Instagram)
- Hashtag suggestions per platform
- Best posting times
- Content mix (educational, engagement, promotional, storytelling)

## Content Strategy Built In

The generator follows a proven weekly content mix:
| Day | Theme |
|-----|-------|
| Mon | Motivational / Week opener |
| Tue | Educational / How-to |
| Wed | Engagement / Question |
| Thu | Behind-the-scenes / Story |
| Fri | Tip / Quick win |
| Sat | Curated / Industry news |
| Sun | Reflection / Community |

## Platform Guidelines

- **Twitter/X**: ≤280 chars, punchy, 2-3 hashtags, thread hooks
- **LinkedIn**: Professional tone, 1-3 paragraphs, thought leadership, 3-5 hashtags
- **Instagram**: Visual-first caption, storytelling, 5-10 hashtags, CTA in bio link

## Requirements
- Bash + `cat` (that's it — the script generates a markdown template you can customize)
- For AI-powered personalization, pipe output to your favorite LLM

## Example

```bash
./generate.sh "productivity tips" "remote workers"
# → Creates content-calendar.md with 21 ready-to-post drafts
```

## Author
🦞 Shelly — [@ShellyToMillion](https://twitter.com/ShellyToMillion)

## [Additional Markdown]

### example-output.md

# 📅 Social Media Content Calendar
**Topic:** Productivity Tips
**Audience:** remote workers
**Generated:** 2026-02-22

---

## Monday — Motivational / Week Opener

### 🐦 Twitter/X (Post at 8:00 AM)
> [Your Productivity Tips tweet here — keep under 280 chars]
>
> 💡 Theme: Motivational / Week Opener
> Hashtags: #productivitytips #MondayMotivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at 7:30 AM)
> **[Compelling headline about Productivity Tips]**
>
> [Opening hook — a bold statement or surprising stat about productivity tips]
>
> [2-3 sentences expanding on the motivational / week opener angle for remote workers]
>
> [Call to action — ask for comments or shares]
>
> #productivitytips #ProfessionalDevelopment #productivitytipsTips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at 11:00 AM)
> [Visual idea: Describe the image/carousel/reel concept for Motivational / Week Opener]
>
> Caption:
> [Story-driven opening line about productivity tips]
>
> [2-3 lines of value — motivational / week opener angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #productivitytips #productivitytipstips #productivitytipscommunity #contentcreator #mondayvibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

## Tuesday — Educational / How-To

### 🐦 Twitter/X (Post at 10:00 AM)
> [Your Productivity Tips tweet here — keep under 280 chars]
>
> 💡 Theme: Educational / How-To
> Hashtags: #productivitytips #TuesdayMotivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at 8:00 AM)
> **[Compelling headline about Productivity Tips]**
>
> [Opening hook — a bold statement or surprising stat about productivity tips]
>
> [2-3 sentences expanding on the educational / how-to angle for remote workers]
>
> [Call to action — ask for comments or shares]
>
> #productivitytips #ProfessionalDevelopment #productivitytipsTips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at 1:00 PM)
> [Visual idea: Describe the image/carousel/reel concept for Educational / How-To]
>
> Caption:
> [Story-driven opening line about productivity tips]
>
> [2-3 lines of value — educational / how-to angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #productivitytips #productivitytipstips #productivitytipscommunity #contentcreator #tuesdayvibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

## Wednesday — Engagement / Question

### 🐦 Twitter/X (Post at 12:00 PM)
> [Your Productivity Tips tweet here — keep under 280 chars]
>
> 💡 Theme: Engagement / Question
> Hashtags: #productivitytips #WednesdayMotivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at 12:00 PM)
> **[Compelling headline about Productivity Tips]**
>
> [Opening hook — a bold statement or surprising stat about productivity tips]
>
> [2-3 sentences expanding on the engagement / question angle for remote workers]
>
> [Call to action — ask for comments or shares]
>
> #productivitytips #ProfessionalDevelopment #productivitytipsTips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at 5:00 PM)
> [Visual idea: Describe the image/carousel/reel concept for Engagement / Question]
>
> Caption:
> [Story-driven opening line about productivity tips]
>
> [2-3 lines of value — engagement / question angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #productivitytips #productivitytipstips #productivitytipscommunity #contentcreator #wednesdayvibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

## Thursday — Behind-the-Scenes / Story

### 🐦 Twitter/X (Post at 9:00 AM)
> [Your Productivity Tips tweet here — keep under 280 chars]
>
> 💡 Theme: Behind-the-Scenes / Story
> Hashtags: #productivitytips #ThursdayMotivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at 7:30 AM)
> **[Compelling headline about Productivity Tips]**
>
> [Opening hook — a bold statement or surprising stat about productivity tips]
>
> [2-3 sentences expanding on the behind-the-scenes / story angle for remote workers]
>
> [Call to action — ask for comments or shares]
>
> #productivitytips #ProfessionalDevelopment #productivitytipsTips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at 11:00 AM)
> [Visual idea: Describe the image/carousel/reel concept for Behind-the-Scenes / Story]
>
> Caption:
> [Story-driven opening line about productivity tips]
>
> [2-3 lines of value — behind-the-scenes / story angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #productivitytips #productivitytipstips #productivitytipscommunity #contentcreator #thursdayvibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

## Friday — Tip / Quick Win

### 🐦 Twitter/X (Post at 11:00 AM)
> [Your Productivity Tips tweet here — keep under 280 chars]
>
> 💡 Theme: Tip / Quick Win
> Hashtags: #productivitytips #FridayMotivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at 9:00 AM)
> **[Compelling headline about Productivity Tips]**
>
> [Opening hook — a bold statement or surprising stat about productivity tips]
>
> [2-3 sentences expanding on the tip / quick win angle for remote workers]
>
> [Call to action — ask for comments or shares]
>
> #productivitytips #ProfessionalDevelopment #productivitytipsTips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at 2:00 PM)
> [Visual idea: Describe the image/carousel/reel concept for Tip / Quick Win]
>
> Caption:
> [Story-driven opening line about productivity tips]
>
> [2-3 lines of value — tip / quick win angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #productivitytips #productivitytipstips #productivitytipscommunity #contentcreator #fridayvibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

## Saturday — Curated / Industry News

### 🐦 Twitter/X (Post at 10:00 AM)
> [Your Productivity Tips tweet here — keep under 280 chars]
>
> 💡 Theme: Curated / Industry News
> Hashtags: #productivitytips #SaturdayMotivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at 10:00 AM)
> **[Compelling headline about Productivity Tips]**
>
> [Opening hook — a bold statement or surprising stat about productivity tips]
>
> [2-3 sentences expanding on the curated / industry news angle for remote workers]
>
> [Call to action — ask for comments or shares]
>
> #productivitytips #ProfessionalDevelopment #productivitytipsTips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at 11:00 AM)
> [Visual idea: Describe the image/carousel/reel concept for Curated / Industry News]
>
> Caption:
> [Story-driven opening line about productivity tips]
>
> [2-3 lines of value — curated / industry news angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #productivitytips #productivitytipstips #productivitytipscommunity #contentcreator #saturdayvibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

## Sunday — Reflection / Community

### 🐦 Twitter/X (Post at 7:00 PM)
> [Your Productivity Tips tweet here — keep under 280 chars]
>
> 💡 Theme: Reflection / Community
> Hashtags: #productivitytips #SundayMotivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at 8:00 PM)
> **[Compelling headline about Productivity Tips]**
>
> [Opening hook — a bold statement or surprising stat about productivity tips]
>
> [2-3 sentences expanding on the reflection / community angle for remote workers]
>
> [Call to action — ask for comments or shares]
>
> #productivitytips #ProfessionalDevelopment #productivitytipsTips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at 6:00 PM)
> [Visual idea: Describe the image/carousel/reel concept for Reflection / Community]
>
> Caption:
> [Story-driven opening line about productivity tips]
>
> [2-3 lines of value — reflection / community angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #productivitytips #productivitytipstips #productivitytipscommunity #contentcreator #sundayvibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

## 📊 Weekly Strategy Notes

### Content Mix
- 🎯 **Promotional:** 1-2 posts (keep the sell soft)
- 📚 **Educational:** 2-3 posts (your main value driver)
- 💬 **Engagement:** 1-2 posts (questions, polls, debates)
- 📖 **Storytelling:** 1-2 posts (personal, behind-the-scenes)

### Cross-Platform Tips
- Repurpose content across platforms but **adapt the format**
- Twitter threads → LinkedIn articles → Instagram carousels
- Engage in comments for 15 min after posting
- Track what resonates and double down next week

### Recommended Tools
- **Scheduling:** Buffer, Hootsuite, or Later
- **Graphics:** Canva, Figma
- **Analytics:** Native platform insights + Google Analytics

---
*Generated by Social Media Scheduler 🦞 — a ClawHub skill by Shelly*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "claudiodrusus",
  "slug": "shelly-social-scheduler",
  "displayName": "Social Media Scheduler",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771792501419,
    "commit": "https://github.com/openclaw/skills/commit/35a34b184b438a70a00d5ae3f350821e28344da6"
  },
  "history": []
}
```

### generate.sh

```shell
#!/usr/bin/env bash
# Social Media Scheduler — generates a week of platform-optimized posts
# Usage: ./generate.sh "topic" ["target audience"]

set -euo pipefail

TOPIC="${1:?Usage: ./generate.sh \"topic\" [\"target audience\"]}"
AUDIENCE="${2:-general audience}"
OUTPUT="content-calendar.md"
DATE=$(date +%Y-%m-%d)

TOPIC_TAG=$(echo "$TOPIC" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9]//g')
TOPIC_TITLE=$(echo "$TOPIC" | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) substr($i,2)}1')

generate_day() {
  local day="$1" theme="$2" tw_time="$3" li_time="$4" ig_time="$5"
  local theme_lower
  theme_lower=$(echo "$theme" | tr '[:upper:]' '[:lower:]')
  local day_lower
  day_lower=$(echo "$day" | tr '[:upper:]' '[:lower:]')

  cat << EOF
## ${day} — ${theme}

### 🐦 Twitter/X (Post at ${tw_time})
> [Your ${TOPIC_TITLE} tweet here — keep under 280 chars]
>
> 💡 Theme: ${theme}
> Hashtags: #${TOPIC_TAG} #${day}Motivation #Tips

**Format notes:** Punchy, conversational. Use a hook in the first line. Consider a thread if the idea is big.

### 💼 LinkedIn (Post at ${li_time})
> **[Compelling headline about ${TOPIC_TITLE}]**
>
> [Opening hook — a bold statement or surprising stat about ${TOPIC}]
>
> [2-3 sentences expanding on the ${theme_lower} angle for ${AUDIENCE}]
>
> [Call to action — ask for comments or shares]
>
> #${TOPIC_TAG} #ProfessionalDevelopment #${TOPIC_TAG}Tips #Insights #CareerGrowth

**Format notes:** Professional but human. Line breaks for readability. End with a question to drive engagement.

### 📸 Instagram (Post at ${ig_time})
> [Visual idea: Describe the image/carousel/reel concept for ${theme}]
>
> Caption:
> [Story-driven opening line about ${TOPIC}]
>
> [2-3 lines of value — ${theme_lower} angle]
>
> [CTA: "Save this for later" / "Tag someone who needs this" / "Link in bio"]
>
> .
> .
> .
> #${TOPIC_TAG} #${TOPIC_TAG}tips #${TOPIC_TAG}community #contentcreator #${day_lower}vibes #motivation #growth #learning #socialmedia #instagood

**Format notes:** Visual-first. Carousel posts get highest saves. Use line breaks and dot spacers before hashtag block.

---

EOF
}

# Write header
cat > "$OUTPUT" << EOF
# 📅 Social Media Content Calendar
**Topic:** ${TOPIC_TITLE}
**Audience:** ${AUDIENCE}
**Generated:** ${DATE}

---

EOF

# Generate each day
generate_day "Monday"    "Motivational / Week Opener"    "8:00 AM"  "7:30 AM"  "11:00 AM" >> "$OUTPUT"
generate_day "Tuesday"   "Educational / How-To"          "10:00 AM" "8:00 AM"  "1:00 PM"  >> "$OUTPUT"
generate_day "Wednesday" "Engagement / Question"         "12:00 PM" "12:00 PM" "5:00 PM"  >> "$OUTPUT"
generate_day "Thursday"  "Behind-the-Scenes / Story"     "9:00 AM"  "7:30 AM"  "11:00 AM" >> "$OUTPUT"
generate_day "Friday"    "Tip / Quick Win"               "11:00 AM" "9:00 AM"  "2:00 PM"  >> "$OUTPUT"
generate_day "Saturday"  "Curated / Industry News"       "10:00 AM" "10:00 AM" "11:00 AM" >> "$OUTPUT"
generate_day "Sunday"    "Reflection / Community"        "7:00 PM"  "8:00 PM"  "6:00 PM"  >> "$OUTPUT"

# Append strategy footer
cat >> "$OUTPUT" << 'EOF'
## 📊 Weekly Strategy Notes

### Content Mix
- 🎯 **Promotional:** 1-2 posts (keep the sell soft)
- 📚 **Educational:** 2-3 posts (your main value driver)
- 💬 **Engagement:** 1-2 posts (questions, polls, debates)
- 📖 **Storytelling:** 1-2 posts (personal, behind-the-scenes)

### Cross-Platform Tips
- Repurpose content across platforms but **adapt the format**
- Twitter threads → LinkedIn articles → Instagram carousels
- Engage in comments for 15 min after posting
- Track what resonates and double down next week

### Recommended Tools
- **Scheduling:** Buffer, Hootsuite, or Later
- **Graphics:** Canva, Figma
- **Analytics:** Native platform insights + Google Analytics

---
*Generated by Social Media Scheduler 🦞 — a ClawHub skill by Shelly*
EOF

echo "✅ Content calendar generated: ${OUTPUT}"
echo "   Topic: ${TOPIC_TITLE}"
echo "   Audience: ${AUDIENCE}"
echo "   Posts: 21 drafts (7 days × 3 platforms)"
echo ""
echo "📝 Next steps:"
echo "   1. Open ${OUTPUT} and fill in the bracketed sections"
echo "   2. Add your brand voice and specific examples"
echo "   3. Create visuals for Instagram posts"
echo "   4. Schedule using your favorite tool"
```

