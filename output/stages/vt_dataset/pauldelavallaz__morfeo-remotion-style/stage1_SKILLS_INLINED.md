---
name: morfeo-remotion-style
description: Morfeo Academy's Remotion video style guide. Use when creating Remotion videos, stories, or animations for Paul/Morfeo Academy. Triggers on "estilo Morfeo", "mi estilo Remotion", "video para Morfeo", "story estilo Morfeo", or any Remotion video request from Paul.
---

# Morfeo Remotion Style

Style guide for Remotion videos matching Morfeo Academy's brand.

## Brand Colors

```typescript
export const colors = {
  lime: "#cdff3d",      // Primary accent - VERY IMPORTANT
  black: "#050508",     // Background
  darkGray: "#111111",  // Secondary bg
  white: "#FFFFFF",     // Text
  gray: "#888888",      // Muted text
};
```

## Typography

```typescript
import { loadFont as loadDMSans } from "@remotion/google-fonts/DMSans";
import { loadFont as loadInstrumentSerif } from "@remotion/google-fonts/InstrumentSerif";
import { loadFont as loadJetBrainsMono } from "@remotion/google-fonts/JetBrainsMono";

export const fonts = {
  heading: `${instrumentSerif}, serif`,  // Títulos - ALWAYS italic
  body: `${dmSans}, sans-serif`,         // Cuerpo
  mono: `${jetBrainsMono}, monospace`,   // Código
};
```

**Rules:**
- Headings: Instrument Serif, **always italic**, weight 400
- Body: DM Sans, weight 400-600
- Code/tech: JetBrains Mono

## Emojis

Use Apple emojis via CDN (Remotion can't render system emojis):

```typescript
// See references/AppleEmoji.tsx for full component
<AppleEmoji emoji="🤖" size={28} />
<InlineEmoji emoji="🎙️" size={38} />  // For inline with text
```

## Brand Icons (WhatsApp, Telegram, etc.)

Use inline SVGs, not icon libraries (they don't work in Remotion):

```typescript
// See references/BrandIcon.tsx for full component
<BrandIcon brand="whatsapp" size={44} />
<BrandIcon brand="telegram" size={44} />
```

## Animation Style

### Spring Config
```typescript
spring({ 
  frame, 
  fps, 
  from: 0, 
  to: 1, 
  config: { damping: 15 }  // Standard damping
});
```

### Entry Sequence (staggered reveals)
1. **Tag** (frame 0-15): Fade in + slide from top
2. **Emoji** (frame 15+): Scale spring from 0
3. **Title** (frame 30-50): Fade + slide from bottom
4. **Lines** (frame 60, 90, 120): Staggered fade in

### Pulsing Effect (for emojis)
```typescript
const pulse = interpolate(
  frame % 60,
  [0, 30, 60],
  [1, 1.1, 1],
  { extrapolateRight: "clamp" }
);
```

## Common Elements

### Lime Tag (top of screen)
```typescript
<div style={{
  position: "absolute",
  top: 80,
  fontSize: 28,
  fontWeight: 600,
  fontFamily: fonts.body,
  color: colors.black,
  backgroundColor: colors.lime,
  padding: "12px 28px",
  borderRadius: 30,
  display: "flex",
  alignItems: "center",
  gap: 8,
}}>
  <AppleEmoji emoji="🤖" size={28} /> TEXT HERE
</div>
```

### Big Emoji (center)
```typescript
<AppleEmoji emoji="🗣️" size={140} />
```

### Title (Instrument Serif italic)
```typescript
<h1 style={{
  fontSize: 68,
  fontWeight: 400,
  fontFamily: fonts.heading,
  fontStyle: "italic",  // ALWAYS
  color: colors.white,
  textAlign: "center",
  lineHeight: 1.15,
}}>
  Text with <span style={{ color: colors.lime }}>lime accent</span>
</h1>
```

## Video Specs

- **Format:** 1080x1920 (9:16 vertical stories)
- **FPS:** 30
- **Duration:** 5 seconds (150 frames) per story
- **Background:** Always `colors.black` (#050508)

## Project Setup

```bash
npx create-video@latest --template blank
npm i @remotion/google-fonts
```

## File Structure

```
src/
├── styles.ts          # Colors & fonts exports
├── AppleEmoji.tsx     # Emoji component
├── BrandIcon.tsx      # Brand icons (WhatsApp, Telegram, etc.)
├── [StoryName].tsx    # Individual stories
└── Root.tsx           # Composition setup
```

## References

- `references/styles.ts` - Complete styles file
- `references/AppleEmoji.tsx` - Apple emoji component
- `references/BrandIcon.tsx` - Brand icons component
- `references/MorfeoStory-example.tsx` - Full story example

## DO NOT

- ❌ Use system fonts (won't render)
- ❌ Use icon libraries like simple-icons (won't work)
- ❌ Use non-italic headings
- ❌ Use colors outside the palette
- ❌ Forget the lime accent color

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pauldelavallaz",
  "slug": "morfeo-remotion-style",
  "displayName": "Morfeo Remotion Style",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770276640657,
    "commit": "https://github.com/clawdbot/skills/commit/f922ad4de695aa2ab01b2ffdecbd084e559e4db3"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "morfeo-remotion-style",
  "version": "1.0.0",
  "description": "Morfeo Academy's Remotion video style guide - colors, fonts, animations, and component patterns for creating branded video content",
  "keywords": [
    "remotion",
    "video",
    "style-guide",
    "morfeo",
    "clawdbot-skill",
    "animation",
    "react"
  ],
  "author": "Paul de Lavallaz",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/PauldeLavallaz/morfeo-remotion-style"
  },
  "files": [
    "SKILL.md",
    "references/"
  ]
}
```

### references/AppleEmoji.tsx

```typescript
import React from "react";

// Convert emoji to unified codepoint for Apple emoji CDN
// Some emojis need the variation selector (fe0f) in the filename
const emojiToCodepoint = (emoji: string): string => {
  const codepoints: string[] = [];
  for (const char of emoji) {
    const code = char.codePointAt(0);
    if (code) {
      codepoints.push(code.toString(16));
    }
  }
  return codepoints.join("-");
};

interface AppleEmojiProps {
  emoji: string;
  size?: number;
  style?: React.CSSProperties;
}

export const AppleEmoji: React.FC<AppleEmojiProps> = ({ 
  emoji, 
  size = 64,
  style = {} 
}) => {
  const codepoint = emojiToCodepoint(emoji);
  // Apple emoji images from jsDelivr CDN
  const url = `https://cdn.jsdelivr.net/npm/emoji-datasource-apple@15.1.2/img/apple/64/${codepoint}.png`;
  
  return (
    <img
      src={url}
      alt={emoji}
      style={{
        width: size,
        height: size,
        display: "inline-block",
        verticalAlign: "middle",
        ...style,
      }}
    />
  );
};

// Inline emoji for text (smaller, inline with text)
export const InlineEmoji: React.FC<AppleEmojiProps> = ({ 
  emoji, 
  size = 32,
  style = {} 
}) => {
  return (
    <AppleEmoji 
      emoji={emoji} 
      size={size} 
      style={{ 
        marginLeft: 4, 
        marginRight: 4,
        ...style 
      }} 
    />
  );
};
```

### references/BrandIcon.tsx

```typescript
import React from "react";

interface BrandIconProps {
  brand: "telegram" | "whatsapp";
  size?: number;
  color?: string;
  style?: React.CSSProperties;
}

const brandColors = {
  telegram: "#26A5E4",
  whatsapp: "#25D366",
};

// SVG paths from Simple Icons
const svgPaths = {
  whatsapp: "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z",
  telegram: "M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z",
};

export const BrandIcon: React.FC<BrandIconProps> = ({
  brand,
  size = 32,
  color,
  style = {},
}) => {
  const iconColor = color || brandColors[brand];

  return (
    <svg
      viewBox="0 0 24 24"
      width={size}
      height={size}
      fill={iconColor}
      style={{
        display: "inline-block",
        verticalAlign: "middle",
        ...style,
      }}
    >
      <path d={svgPaths[brand]} />
    </svg>
  );
};
```

### references/MorfeoStory-example.tsx

```typescript
import React from "react";
import {
  useCurrentFrame,
  useVideoConfig,
  interpolate,
  spring,
  AbsoluteFill,
} from "remotion";
import { colors, fonts } from "./styles";
import { AppleEmoji, InlineEmoji } from "./AppleEmoji";
import { BrandIcon } from "./BrandIcon";

export const MorfeoStory1: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Animation timings
  const tagOpacity = interpolate(frame, [0, 15], [0, 1], { extrapolateRight: "clamp" });
  const tagY = spring({ frame, fps, from: -50, to: 0, config: { damping: 15 } });

  const emojiScale = spring({ frame: frame - 15, fps, from: 0, to: 1, config: { damping: 10 } });
  
  const titleOpacity = interpolate(frame, [30, 50], [0, 1], { extrapolateRight: "clamp" });
  const titleY = spring({ frame: frame - 30, fps, from: 30, to: 0, config: { damping: 15 } });

  const line1Opacity = interpolate(frame, [60, 80], [0, 1], { extrapolateRight: "clamp" });
  const line2Opacity = interpolate(frame, [90, 110], [0, 1], { extrapolateRight: "clamp" });
  const line3Opacity = interpolate(frame, [120, 140], [0, 1], { extrapolateRight: "clamp" });

  // Pulsing effect for emoji
  const pulse = interpolate(
    frame % 60,
    [0, 30, 60],
    [1, 1.1, 1],
    { extrapolateRight: "clamp" }
  );

  return (
    <AbsoluteFill
      style={{
        backgroundColor: colors.black,
        display: "flex",
        flexDirection: "column",
        justifyContent: "center",
        alignItems: "center",
        padding: 60,
        fontFamily: fonts.body,
      }}
    >
      {/* Top tag */}
      <div
        style={{
          position: "absolute",
          top: 80,
          opacity: tagOpacity,
          transform: `translateY(${tagY}px)`,
          fontSize: 28,
          fontWeight: 600,
          fontFamily: fonts.body,
          color: colors.black,
          backgroundColor: colors.lime,
          padding: "12px 28px",
          borderRadius: 30,
          display: "flex",
          alignItems: "center",
          gap: 8,
        }}
      >
        <AppleEmoji emoji="🤖" size={28} /> ESTO ES BLACK MIRROR
      </div>

      {/* Emoji */}
      <div
        style={{
          marginBottom: 40,
          transform: `scale(${emojiScale * pulse})`,
        }}
      >
        <AppleEmoji emoji="🗣️" size={140} />
      </div>

      {/* Title - Instrument Serif */}
      <h1
        style={{
          fontSize: 68,
          fontWeight: 400,
          fontFamily: fonts.heading,
          fontStyle: "italic",
          color: colors.white,
          textAlign: "center",
          lineHeight: 1.15,
          margin: 0,
          opacity: titleOpacity,
          transform: `translateY(${titleY}px)`,
        }}
      >
        Todo el mundo habla de{" "}
        <span style={{ color: colors.lime }}>OpenClaw</span>
      </h1>

      {/* Subtitle lines - DM Sans */}
      <div
        style={{
          marginTop: 50,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 20,
        }}
      >
        <p
          style={{
            fontSize: 38,
            fontFamily: fonts.body,
            color: colors.gray,
            margin: 0,
            opacity: line1Opacity,
          }}
        >
          El asistente de IA por
        </p>
        <div
          style={{
            display: "flex",
            gap: 30,
            opacity: line2Opacity,
            alignItems: "center",
          }}
        >
          {/* WhatsApp */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: 12,
            }}
          >
            <BrandIcon brand="whatsapp" size={44} />
            <span
              style={{
                fontSize: 36,
                fontFamily: fonts.body,
                fontWeight: 500,
                color: "#25D366",
              }}
            >
              WhatsApp
            </span>
          </div>

          <span style={{ color: colors.gray, fontSize: 36 }}>y</span>

          {/* Telegram */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: 12,
            }}
          >
            <BrandIcon brand="telegram" size={44} />
            <span
              style={{
                fontSize: 36,
                fontFamily: fonts.body,
                fontWeight: 500,
                color: "#26A5E4",
              }}
            >
              Telegram
            </span>
          </div>
        </div>
        <p
          style={{
            fontSize: 38,
            fontFamily: fonts.body,
            color: colors.gray,
            margin: 0,
            opacity: line3Opacity,
            marginTop: 10,
            display: "flex",
            alignItems: "center",
          }}
        >
          Le mandás un audio y te responde <InlineEmoji emoji="🎙️" size={38} />
        </p>
      </div>
    </AbsoluteFill>
  );
};
```

### references/styles.ts

```typescript
import { loadFont as loadDMSans } from "@remotion/google-fonts/DMSans";
import { loadFont as loadInstrumentSerif } from "@remotion/google-fonts/InstrumentSerif";
import { loadFont as loadJetBrainsMono } from "@remotion/google-fonts/JetBrainsMono";

// Load fonts - Morfeo Academy brand
const { fontFamily: dmSans } = loadDMSans();
const { fontFamily: instrumentSerif } = loadInstrumentSerif();
const { fontFamily: jetBrainsMono } = loadJetBrainsMono();

// Morfeo Academy Brand Colors & Styles
export const colors = {
  lime: "#cdff3d",
  black: "#050508", // Morfeo's actual black
  darkGray: "#111111",
  white: "#FFFFFF",
  gray: "#888888",
};

export const fonts = {
  heading: `${instrumentSerif}, serif`, // Títulos
  body: `${dmSans}, sans-serif`,        // Cuerpo
  mono: `${jetBrainsMono}, monospace`,  // Código
};
```

