---
name: happy-hues
description: Get curated color palettes from Happy Hues for design projects. Use when the user asks for color schemes, palette recommendations, design colors, UI colors, or mentions "配色", "color palette", "happy hues", "颜色方案". Supports filtering by mood (warm, dark, bold, minimal, etc.) and provides role-based colors (background, headline, button, highlight, etc.).
---

# Happy Hues — Curated Color Palettes

17 curated color palettes from [happyhues.co](https://www.happyhues.co), each with role-based colors for real design use.

## Data

Load `references/palettes.json` — array of 17 palettes, each with:

| Field | Description |
|-------|-------------|
| `id` | Palette number (1-17) |
| `name` | Short name (e.g. "Dark Mode", "Clean Blue") |
| `mood` | Comma-separated mood tags for filtering |
| `background` | Page/section background |
| `headline` | Heading text color |
| `paragraph` | Body text color |
| `button` | Primary button/CTA background |
| `buttonText` | Button text color |
| `stroke` | Border/stroke color |
| `main` | Card/container background |
| `highlight` | Accent/highlight color |
| `secondary` | Secondary accent |
| `tertiary` | Tertiary accent |

## Usage

1. Read `references/palettes.json`
2. Match user's mood/vibe to palette `mood` tags
3. Return palette with colors and their design roles
4. Link to `https://www.happyhues.co/palettes/{id}` for live preview

## Mood Quick Reference

- **Light/clean**: 3 (Clean Blue), 6 (Minimal Purple), 8 (Teal Minimal), 14 (Sunny Blue)
- **Dark**: 4 (Dark Mode), 10 (Forest Green), 12 (Deep Purple), 13 (Fire Dark), 16 (Dark Peach)
- **Warm/cozy**: 1 (Default), 5 (Earthy Green), 9 (Orange Pop), 15 (Warm Rose), 17 (Vintage Pink)
- **Bold/vibrant**: 2 (Bold Pop), 9 (Orange Pop), 13 (Fire Dark)
- **Soft/feminine**: 7 (Soft Pink), 15 (Warm Rose), 12 (Deep Purple)
- **Professional**: 3 (Clean Blue), 8 (Teal Minimal), 11 (Luxury Dark)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rikouu",
  "slug": "happy-hues",
  "displayName": "Happy Hues",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770874020178,
    "commit": "https://github.com/openclaw/skills/commit/b8ac408d722ea73739c605d49857a4f8d7ea017d"
  },
  "history": []
}
```

### references/palettes.json

```json
[
  {"id":1,"name":"Default","mood":"warm, soft, vintage","background":"#fef6e4","headline":"#001858","paragraph":"#172c66","button":"#f582ae","buttonText":"#001858","stroke":"#001858","main":"#fffffe","highlight":"#f582ae","secondary":"#8bd3dd","tertiary":"#f3d2c1"},
  {"id":2,"name":"Bold Pop","mood":"bold, vibrant, modern","background":"#fffffe","headline":"#00214d","paragraph":"#1b2d45","button":"#00ebc7","buttonText":"#00214d","stroke":"#00214d","main":"#f2f4f6","highlight":"#00ebc7","secondary":"#ff5470","tertiary":"#fde24f"},
  {"id":3,"name":"Clean Blue","mood":"clean, professional, trustworthy","background":"#fffffe","headline":"#094067","paragraph":"#5f6c7b","button":"#3da9fc","buttonText":"#fffffe","stroke":"#094067","main":"#d8eefe","highlight":"#3da9fc","secondary":"#ef4565","tertiary":"#90b4ce"},
  {"id":4,"name":"Dark Mode","mood":"dark, futuristic, sleek","background":"#16161a","headline":"#fffffe","paragraph":"#94a1b2","button":"#7f5af0","buttonText":"#fffffe","stroke":"#010101","main":"#242629","highlight":"#7f5af0","secondary":"#72757e","tertiary":"#2cb67d"},
  {"id":5,"name":"Earthy Green","mood":"earthy, natural, organic","background":"#f2f7f5","headline":"#00332c","paragraph":"#00473e","button":"#faae2b","buttonText":"#00332c","stroke":"#00332c","main":"#00473e","highlight":"#faae2b","secondary":"#fa5246","tertiary":"#ffc0ad"},
  {"id":6,"name":"Minimal Purple","mood":"minimal, creative, elegant","background":"#fffffe","headline":"#2b2c34","paragraph":"#2b2c34","button":"#6246ea","buttonText":"#fffffe","stroke":"#2b2c34","main":"#fffffe","highlight":"#6246ea","secondary":"#d1d1e9","tertiary":"#e45858"},
  {"id":7,"name":"Soft Pink","mood":"soft, feminine, romantic","background":"#fec7d7","headline":"#0e172c","paragraph":"#0e172c","button":"#0e172c","buttonText":"#fffffe","stroke":"#0e172c","main":"#fffffe","highlight":"#0e172c","secondary":"#a786df","tertiary":"#e8d1c5"},
  {"id":8,"name":"Teal Minimal","mood":"clean, focused, balanced","background":"#f8f5f2","headline":"#232323","paragraph":"#222525","button":"#078080","buttonText":"#fffffe","stroke":"#232323","main":"#fffffe","highlight":"#078080","secondary":"#f45d48","tertiary":"#f8f5f2"},
  {"id":9,"name":"Orange Pop","mood":"energetic, playful, warm","background":"#eff0f3","headline":"#0d0d0d","paragraph":"#2a2a2a","button":"#ff8e3c","buttonText":"#0d0d0d","stroke":"#0d0d0d","main":"#fffffe","highlight":"#ff8e3c","secondary":"#d9376e","tertiary":"#f2f2f2"},
  {"id":10,"name":"Forest Green","mood":"nature, serene, organic","background":"#004643","headline":"#fffffe","paragraph":"#abd1c6","button":"#f9bc60","buttonText":"#001e1d","stroke":"#001e1d","main":"#abd1c6","highlight":"#f9bc60","secondary":"#e16162","tertiary":"#abd1c6"},
  {"id":11,"name":"Luxury Dark","mood":"luxury, sophisticated, premium","background":"#f9f4ef","headline":"#020826","paragraph":"#716040","button":"#8c7851","buttonText":"#fffffe","stroke":"#020826","main":"#fffffe","highlight":"#8c7851","secondary":"#bba14f","tertiary":"#f9f4ef"},
  {"id":12,"name":"Deep Purple","mood":"deep, dramatic, creative","background":"#232946","headline":"#fffffe","paragraph":"#b8c1ec","button":"#eebbc3","buttonText":"#232946","stroke":"#121629","main":"#d4d8f0","highlight":"#eebbc3","secondary":"#b8c1ec","tertiary":"#eebbc3"},
  {"id":13,"name":"Fire Dark","mood":"bold, dark, intense","background":"#0f0e17","headline":"#fffffe","paragraph":"#a7a9be","button":"#ff8906","buttonText":"#fffffe","stroke":"#000000","main":"#fffffe","highlight":"#ff8906","secondary":"#f25f4c","tertiary":"#e53170"},
  {"id":14,"name":"Sunny Blue","mood":"cheerful, friendly, bright","background":"#fffffe","headline":"#272343","paragraph":"#2d334a","button":"#ffd803","buttonText":"#272343","stroke":"#272343","main":"#e3f6f5","highlight":"#ffd803","secondary":"#bae8e8","tertiary":"#e3f6f5"},
  {"id":15,"name":"Warm Rose","mood":"warm, inviting, cozy","background":"#faeee7","headline":"#33272a","paragraph":"#594a4e","button":"#ff8ba7","buttonText":"#33272a","stroke":"#33272a","main":"#fffffe","highlight":"#ff8ba7","secondary":"#ffc6c7","tertiary":"#c3f0ca"},
  {"id":16,"name":"Dark Peach","mood":"dark, warm, sophisticated","background":"#55423d","headline":"#fffffe","paragraph":"#fff3ec","button":"#ffc0ad","buttonText":"#271c19","stroke":"#271c19","main":"#271c19","highlight":"#ffc0ad","secondary":"#e78fb3","tertiary":"#9656a1"},
  {"id":17,"name":"Vintage Pink","mood":"vintage, playful, sweet","background":"#fef6e4","headline":"#001858","paragraph":"#172c66","button":"#f582ae","buttonText":"#001858","stroke":"#001858","main":"#fffffe","highlight":"#f582ae","secondary":"#8bd3dd","tertiary":"#f3d2c1"}
]
```

