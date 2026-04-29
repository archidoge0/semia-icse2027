---
name: office-quotes
description: Generate random quotes from The Office (US). Provides access to 326 offline quotes plus online mode with SVG cards, character avatars, and full episode metadata via the akashrajpurohit API. Use for fun, icebreakers, or any task requiring The Office quotes.
metadata: {"clawdbot":{"requires":{"bins":["office-quotes"]},"install":[{"id":"node","kind":"node","package":"office-quotes-cli","bins":["office-quotes"],"label":"Install office-quotes CLI (npm)"}]}}
---

# office-quotes Skill

Generate random quotes from The Office (US) TV show.

## Installation

```bash
npm install -g office-quotes-cli
```

## Usage

```bash
# Random offline quote (text only)
office-quotes

# API quote with SVG card
office-quotes --source api

# PNG output (best for Telegram)
office-quotes --source api --format png

# Light theme
office-quotes --source api --theme light
```

## Options

| Option | Description |
|--------|-------------|
| `--source <src>` | Quote source: local (default), api |
| `--format <fmt>` | Output format: svg, png, jpg, webp (default: svg) |
| `--theme <theme>` | SVG theme: dark, light (default: dark) |
| `--json` | Output as JSON |

## Quote Examples

> "Would I rather be feared or loved? Easy. Both. I want people to be afraid of how much they love me." — Michael Scott

> "Bears. Beets. Battlestar Galactica." — Jim Halpert

> "Whenever I'm about to do something, I think, 'Would an idiot do that?' And if they would, I do not do that thing." — Dwight Schrute

## Source

https://github.com/gumadeiras/office-quotes-cli

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gumadeiras",
  "slug": "office-quotes",
  "displayName": "office-quotes",
  "latest": {
    "version": "1.2.3",
    "publishedAt": 1769401188127,
    "commit": "https://github.com/clawdbot/skills/commit/cc3183ae438de7c2bafc9b80125f6199f179efb3"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769205614707,
      "commit": "https://github.com/clawdbot/skills/commit/4af1e04cf36afb14a02ca81b28f14aadc439463e"
    }
  ]
}
```

### scripts/office-quotes.js

```javascript
#!/usr/bin/env node

/**
 * office-quotes CLI tool for Clawdbot
 * 
 * Usage: node office-quotes.js [--mode offline|api] [--theme dark|light] [--format png|jpg|webp]
 */

const API_BASE = "https://officeapi.akashrajpurohit.com";
const fs = require('fs');
const { execSync } = require('child_process');

// Check for Playwright
let playwright;
try {
  playwright = require('playwright');
} catch (e) {
  console.error('Playwright not installed. Run: npm install playwright && npx playwright install chromium');
  process.exit(1);
}

// Parse arguments
const args = process.argv.slice(2);
let mode = "offline";
let theme = "dark";
let outputFormat = "svg"; // svg, png, jpg, webp

for (let i = 0; i < args.length; i++) {
  const arg = args[i];
  if (arg === "--mode" && args[i + 1]) {
    mode = args[++i];
  } else if (arg === "--theme" && args[i + 1]) {
    theme = args[++i];
  } else if (arg === "--format" && args[i + 1]) {
    outputFormat = args[++i].toLowerCase();
  }
}

async function getOfflineQuote() {
  const quotes = [
    { character: "Michael Scott", content: "Would I rather be feared or loved? Easy. Both. I want people to be afraid of how much they love me." },
    { character: "Jim Halpert", content: "Bears. Beets. Battlestar Galactica." },
    { character: "Dwight Schrute", content: "Whenever I'm about to do something, I think, 'Would an idiot do that?' And if they would, I do not do that thing." },
    { character: "Michael Scott", content: "That's what she said!" },
    { character: "Michael Scott", content: "I am Beyoncé, always." },
    { character: "Dwight Schrute", content: "How would I describe myself? Three words: hardworking, alpha male, jackhammer, merciless, insatiable." },
    { character: "Pam Beesly", content: "I feel God in this Chili's tonight." },
    { character: "Andy Bernard", content: "I wish there was a way to know you're in the good old days, before you've actually left them." },
    { character: "Michael Scott", content: "I'm not superstitious, but I am a little stitious." },
    { character: "Michael Scott", content: "I love inside jokes. Love to be a part of one someday." },
    { character: "Michael Scott", content: "Fool me once, strike one. Fool me twice, strike three." },
    { character: "Michael Scott", content: "Sometimes I'll start a sentence and I don't even know where it's going. I just hope I find it along the way." },
    { character: "Michael Scott", content: "You miss 100 percent of the shots you don't take. Wayne Gretzky." },
    { character: "Michael Scott", content: "I... declare... bankruptcy!" },
    { character: "Michael Scott", content: "It's Britney, bitch." },
    { character: "Dwight Schrute", content: "'R' is among the most menacing of sounds. That's why they call it 'murder' and not 'mukduk.'" },
    { character: "Kevin Malone", content: "Why waste time say lot word when few word do trick?" },
    { character: "Angela Martin", content: "I'm not gaining anything from this seminar. I'm a professional woman. The head of accounting. I'm in the healthiest relationship of my life." },
    { character: "Kelly Kapoor", content: "I talk a lot, so I've learned to tune myself out." },
    { character: "Oscar Martinez", content: "Saddle Shoes With Denim? I Will Literally Call Protective Services." }
  ];
  
  const randomIndex = Math.floor(Math.random() * quotes.length);
  const quote = quotes[randomIndex];
  return { quote: quote.content, character: quote.character };
}

async function renderWithPlaywright(svgPath, outputFormat) {
  const ext = outputFormat.toLowerCase();
  const outputPath = svgPath.replace(/\.[^.]+$/, `.${ext}`);
  
  if (ext === 'svg') {
    return svgPath;
  }
  
  // Create HTML wrapper for proper rendering
  const svgContent = fs.readFileSync(svgPath, 'utf8');
  const htmlPath = svgPath.replace(/\.svg$/, '.html');
  
  const htmlContent = `<!DOCTYPE html>
<html>
<head>
<style>
body { margin: 0; display: flex; justify-content: center; align-items: center; min-height: 100vh; background: #111827; }
svg { max-width: 100%; height: auto; }
</style>
</head>
<body>
${svgContent}
</body>
</html>`;
  
  fs.writeFileSync(htmlPath, htmlContent);
  
  const browser = await playwright.chromium.launch();
  const page = await browser.newPage({ viewport: { width: 520, height: 420 } });
  
  await page.goto('file://' + htmlPath);
  await page.waitForTimeout(1500);
  
  // Screenshot the SVG element
  await page.locator('svg').screenshot({ path: outputPath });
  
  await browser.close();
  
  // Cleanup HTML
  fs.unlinkSync(htmlPath);
  
  return outputPath;
}

async function convertImage(svgPath, outputFormat) {
  const ext = outputFormat.toLowerCase();
  
  if (ext === 'svg') {
    return svgPath;
  }
  
  try {
    return await renderWithPlaywright(svgPath, outputFormat);
  } catch (error) {
    return { error: error.message, status: 'error' };
  }
}

async function getApiQuote() {
  const svgUrl = `${API_BASE}/quote/random?responseType=svg&mode=${theme}&width=500&height=300`;
  const jsonUrl = `${API_BASE}/quote/random?responseType=json`;
  
  try {
    // Get JSON for quote text
    const jsonRes = await fetch(jsonUrl);
    const data = await jsonRes.json();
    
    // Fetch and save SVG
    const svgRes = await fetch(svgUrl);
    const svgText = await svgRes.text();
    
    // Check for empty response
    if (!svgText || svgText.trim().length < 100) {
      return {
        quote: data.quote,
        character: data.character,
        error: "API returned empty image - please try again",
        avatarUrl: data.character_avatar_url
      };
    }
    
    const tempSvg = `/tmp/office_quote_${Date.now()}.svg`;
    fs.writeFileSync(tempSvg, svgText);
    
    if (outputFormat !== 'svg') {
      // Convert using Playwright
      const conversionResult = await convertImage(tempSvg, outputFormat);
      fs.unlinkSync(tempSvg); // Clean up SVG
      
      if (conversionResult && conversionResult.status === 'error') {
        return {
          quote: data.quote,
          character: data.character,
          error: conversionResult.error,
          avatarUrl: data.character_avatar_url
        };
      }
      
      return {
        quote: data.quote,
        character: data.character,
        imagePath: conversionResult,
        format: outputFormat,
        avatarUrl: data.character_avatar_url
      };
    }
    
    return {
      quote: data.quote,
      character: data.character,
      imagePath: tempSvg,
      format: 'svg',
      svgUrl: svgUrl,
      avatarUrl: data.character_avatar_url
    };
  } catch (error) {
    return { error: error.message };
  }
}

async function main() {
  let result;
  
  if (mode === "api") {
    result = await getApiQuote();
  } else {
    result = await getOfflineQuote();
  }
  
  console.log(JSON.stringify(result, null, 2));
}

main().catch(console.error);
```

### scripts/svg2png.py

```python
#!/usr/bin/env python3
"""Convert Office Quotes API SVG to PNG"""

import sys
import urllib.request
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

def svg_to_png(svg_url, output_path, width=500, height=300):
    # Fetch SVG
    with urllib.request.urlopen(svg_url) as response:
        svg_content = response.read().decode('utf-8')
    
    # Parse SVG
    root = ET.fromstring(svg_content)
    
    # Create image with dark background
    img = Image.new('RGB', (width, height), color='#111827')
    draw = ImageDraw.Draw(img)
    
    # Try to get quote text (simplified - parses from SVG text elements)
    quote = "Loading..."
    character = ""
    
    # Extract text from SVG (simple approach)
    import re
    text_matches = re.findall(r'>([^<]+)<', svg_content)
    if len(text_matches) >= 2:
        quote = text_matches[0].strip()
        if len(text_matches) > 1:
            character = text_matches[1].strip()
    elif text_matches:
        quote = text_matches[0].strip()
    
    # Draw border
    draw.rectangle([10, 10, width-10, height-10], outline='#0284c7', width=10)
    
    # Draw quote (simplified text rendering)
    try:
        # Try to use a default font
        font_size = 18
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    # Word wrap
    words = quote.split()
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + (" " if current_line else "") + word
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] < width - 60:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)
    
    # Draw text centered
    y = height // 2 - (len(lines) * 20) // 2
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        draw.text((x, y), line, fill='white', font=font)
        y += 25
    
    # Draw character
    if character:
        try:
            char_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        except:
            char_font = font
        bbox = draw.textbbox((0, 0), f"- {character}", font=char_font)
        char_width = bbox[2] - bbox[0]
        draw.text(((width - char_width) // 2, height - 50), f"- {character}", fill='#9ca3af', font=char_font)
    
    img.save(output_path, 'PNG')
    return output_path

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: svg2png.py <svg-url> <output.png>")
        sys.exit(1)
    
    svg_url = sys.argv[1]
    output = sys.argv[2]
    svg_to_png(svg_url, output)
    print(f"Saved to {output}")
```

### scripts/svg2png_file.py

```python
#!/usr/bin/env python3
"""Convert local SVG file to PNG - handles foreignObject with HTML content"""

import sys
import xml.etree.ElementTree as ET
import re
from PIL import Image, ImageDraw, ImageFont

def svg_file_to_png(svg_path, output_path, width=500, height=300):
    # Read SVG file
    with open(svg_path, 'r') as f:
        svg_content = f.read()
    
    # Extract quote from foreignObject div
    quote = ""
    character = ""
    
    # Match quote-text div content (handles multiline)
    quote_match = re.search(r'<div[^>]*class="quote-text"[^>]*>(.*?)</div>', svg_content, re.DOTALL)
    if quote_match:
        # Clean up HTML - remove extra whitespace
        quote_text = quote_match.group(1).strip()
        quote = re.sub(r'\s+', ' ', quote_text)
        quote = quote.strip()
    
    # Match character text
    char_match = re.search(r'<text[^>]*class="character-info"[^>]*>(.*?)</text>', svg_content, re.DOTALL)
    if char_match:
        char_text = char_match.group(1).strip()
        character = re.sub(r'\s+', ' ', char_text)
        character = character.strip()
        # Remove leading dash if present
        if character.startswith('-'):
            character = character[1:].strip()
    
    # Check for empty/invalid SVG
    if not quote or quote in ["Quote loading...", ""]:
        return {"error": "API returned empty image", "status": "empty"}
    
    # Create image with dark background
    img = Image.new('RGB', (width, height), color='#111827')
    draw = ImageDraw.Draw(img)
    
    # Draw border
    draw.rectangle([10, 10, width-10, height-10], outline='#0284c7', width=10)
    
    # Draw quote (simplified text rendering)
    try:
        font_size = 18
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    # Word wrap
    words = quote.split()
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + (" " if current_line else "") + word
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] < width - 60:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)
    
    # Draw text centered
    y = height // 2 - (len(lines) * 20) // 2
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        draw.text((x, y), line, fill='white', font=font)
        y += 25
    
    # Draw character
    if character:
        try:
            char_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        except:
            char_font = font
        bbox = draw.textbbox((0, 0), f"- {character}", font=char_font)
        char_width = bbox[2] - bbox[0]
        draw.text(((width - char_width) // 2, height - 50), f"- {character}", fill='#9ca3af', font=char_font)
    
    img.save(output_path, 'PNG')
    return output_path

def svg_file_to_png_with_status(svg_path, output_path, width=500, height=300):
    """Convert SVG to PNG, returns dict with status."""
    result = svg_file_to_png(svg_path, output_path, width, height)
    if isinstance(result, dict) and result.get("status") == "empty":
        return result
    return {"status": "success", "path": result}

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: svg2png_file.py <svg-file> <output.png>")
        sys.exit(1)
    
    svg_file = sys.argv[1]
    output = sys.argv[2]
    svg_file_to_png(svg_file, output)
    print(f"Saved to {output}")
```

