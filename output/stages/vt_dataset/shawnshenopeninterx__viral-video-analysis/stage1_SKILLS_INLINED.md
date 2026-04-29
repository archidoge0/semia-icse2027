---
name: viral-video-analysis
description: Analyze video ad performance and provide actionable feedback to creators. Use when asked to analyze why videos underperform, give creator coaching feedback, compare high vs low ROI content, or identify video structure issues. Combines audio transcripts, visual analysis, and performance metrics. Supports YouTube, TikTok, Instagram Reels, and Twitter.
metadata: {"openclaw": {"requires": {"env": ["MEMORIES_API_KEY"]}, "primaryEnv": "MEMORIES_API_KEY", "homepage": "https://api-tools.memories.ai"}}
---

## Requirements

- **API Key**: Requires `MEMORIES_API_KEY` from [Memories.ai](https://api-tools.memories.ai)
- **External API**: Sends video URLs to `https://mavi-backend.memories.ai` for transcription
- **Python packages**: `generate_report.py` will auto-install `fpdf2`, `pandas`, `openpyxl` if missing

### Privacy Note
- Video URLs are sent to Memories.ai for transcription
- Batch analysis reads Excel files with creator/ROI data
- Review [Memories.ai privacy policy](https://memories.ai/privacy) before use

# Viral Video Analysis

Analyze videos and provide **actionable feedback for creators**.

## Core Insight

**High ROI videos**: <100 words, ~5s per product, visual-first + background music
**Low ROI videos**: >150 words, >15s per product, too much explaining

The core problem: Creators spend too much time "selling" instead of "showing".
Remember: **Ads reach non-followers who need to be hooked in 3 seconds.**

## Quantitative Thresholds

| Metric | ✅ GOOD (High ROI) | ❌ BAD (Low ROI) |
|--------|-------------------|------------------|
| Word Count | <100 words | >150 words |
| Time per Product | ~5 seconds | >15 seconds |
| Shows All Products Upfront | YES | NO |
| Format | Visual + Music | Talking/Explaining |

## Analysis Workflow

## Setup

Requires Memories.ai API key. Get one at https://api-tools.memories.ai

Set environment variable:
```bash
export MEMORIES_API_KEY="sk-mavi-your-key-here"
```

### 1. Get Audio Transcript (Word Count)
```python
import os
import requests

BASE_URL = "https://mavi-backend.memories.ai/serve/api/v2"
API_KEY = os.environ.get("MEMORIES_API_KEY")
HEADERS = {"Authorization": API_KEY}

def get_transcript(url: str, platform: str = "instagram"):
    resp = requests.post(
        f"{BASE_URL}/{platform}/video/transcript",
        headers=HEADERS,
        json={"video_url": url, "channel": "rapid"},
        timeout=60
    )
    data = resp.json()
    if data.get("success"):
        text = data["data"]["transcripts"][0]["text"]
        return {"text": text, "word_count": len(text.split())}
    return {"error": data.get("msg")}

# Platform detection
def detect_platform(url):
    url = url.lower()
    if "tiktok" in url: return "tiktok"
    if "instagram" in url: return "instagram"
    if "twitter" in url or "x.com" in url: return "twitter"
    return "youtube"
```

### 2. Analyze Against Thresholds
```python
def analyze_video(url):
    platform = detect_platform(url)
    result = get_transcript(url, platform)
    
    if "error" in result:
        return result
    
    word_count = result["word_count"]
    
    return {
        "url": url,
        "word_count": word_count,
        "word_count_status": "GOOD" if word_count < 100 else "OK" if word_count < 150 else "BAD",
        "issues": [],
        "transcript_preview": result["text"][:200]
    }
```

### 3. Generate Creator Feedback

Based on analysis, provide specific feedback:

**If word_count > 150:**
> "Your video has {X} words. Top performers use <100 words. Try replacing verbal explanations with visual demonstrations - stretch the fabric, spin around, show the fit."

**If pace is slow (>15s per product):**
> "You're spending ~{X} seconds per product. High-performers show each item in ~5 seconds. Try quick cuts - one outfit = one scene transition."

**If no upfront overview:**
> "Show ALL products in the first 2-3 seconds. Let viewers see the full haul immediately - it sets expectations and keeps them watching."

**Always remind:**
> "Remember: Ads reach people who DON'T follow you. You have 3 seconds to grab a stranger's attention - don't waste it on intros."

## The Exception: Kirstin Approach

Detailed verbal reviews CAN work if:
1. Show all products FIRST before explaining
2. Use low-pressure language: "if it doesn't fit, just return it"
3. Focus on introducing products, not "selling" them

Word count: 373 words can still perform if structure is right.

## Reference Videos

### GOOD Examples (share with creators)
- `instagram.com/reel/Cy1zs4gLGFG` - 46 words, 15s for 3 outfits, pure visual
- `instagram.com/reel/DEybxPbNeOl` - 56 words, quick showcase, background music
- `instagram.com/reel/DHHr5o2s1LG` - 91 words, fast cuts, shows product features
- `instagram.com/reel/DBd6NxbOeBb` - 91 words, demonstrates fit visually

### EXCEPTION Example (detailed review done RIGHT)
- `instagram.com/reel/DCQJ355RWSE` - 373 words but works: shows all upfront, low-pressure

### BAD Example (avoid)
- `instagram.com/reel/DRCdjLlDcla` - 168 words, 30s per outfit, too much explaining

## Feedback Template

```
Hi [Creator],

Thanks for your video! Here's some feedback to help improve performance:

**What's Working:**
- [Specific positive]

**Opportunities:**
1. **Pacing**: Currently ~{X}s per product. Try ~5s per item with quick cuts.
2. **Word Count**: {X} words detected. Top performers use <100. Show more, tell less.
3. **Opening**: Consider showing all products in first 2-3 seconds.

**Key Reminder:**
Ads reach people who don't follow you yet. They need to be hooked in 3 seconds!

**Reference Videos:**
[Link to good example]

Best,
[Team]
```

## Batch Analysis

```python
def analyze_batch(excel_path, sample_size=20):
    import pandas as pd
    df = pd.read_excel(excel_path)
    df.columns = [c.lower().replace('sum of ', '').replace(' ', '_') for c in df.columns]
    
    # Get top and bottom performers
    top = df.nlargest(sample_size // 2, 'roi')
    bottom = df.nsmallest(sample_size // 2, 'roi')
    
    results = []
    for _, row in pd.concat([top, bottom]).iterrows():
        url = row.get('video_url') or row.get('row_labels')
        analysis = analyze_video(url)
        analysis['roi'] = row['roi']
        analysis['tier'] = 'TOP' if row['roi'] > 1.0 else 'BOTTOM'
        results.append(analysis)
    
    return results
```

## Quick Commands

- "Analyze this video: [url]" → Word count + feedback
- "Why is this video underperforming?" → Detailed analysis
- "Give me feedback for [creator]" → Coaching template
- "Compare these videos" → Side-by-side analysis
- "Analyze my performance data" → Batch analysis from Excel

## [Additional Markdown]

### references/creator-feedback-framework.md

# Creator Video Feedback Framework

## The Core Problem

Underperforming creators spend too much time "selling" the product instead of demonstrating it visually.

**Key insight**: Ads reach non-followers who need to be hooked in 3 seconds.

## Quantitative Benchmarks

| Metric | GOOD (High ROI) | BAD (Low ROI) |
|--------|-----------------|---------------|
| Word Count | <100 words | >150 words |
| Time per Product | ~5 seconds | >15 seconds |
| Shows All Products Upfront | YES | NO |
| Format | Visual + Background Music | Talking/Explaining |

## Real Data Examples

| Type | Word Count | Pace | Result |
|------|------------|------|--------|
| HIGH ROI | 46 words | 5s/item | 15s for 3 outfits |
| HIGH ROI | 56 words | 5s/item | Quick visual showcase |
| HIGH ROI | 91 words | 5s/item | Shows product features |
| LOW ROI | 168 words | 30s/item | Too much explaining |
| EXCEPTION | 373 words | Detailed | Works - shows all first |

## High-Converting Video Patterns

1. **Time Allocation**
   - 15 seconds for 3 products = 5 seconds each
   - NOT 30 seconds explaining one product

2. **Opening Shot**
   - Show ALL products in first 2-3 seconds
   - Let viewers see the full haul immediately

3. **Show, Don't Tell**
   - Pure visual showcase + background music
   - Demonstrate features visually (stretch fabric, spin around)
   - Replace verbal explanations with visual demos

4. **Consistent Format**
   - Fixed background/setting
   - Repeatable script structure

## Low-Converting Video Problems

1. **Too Much Time "Selling"**
   - Extended verbal explanations
   - 30+ seconds per product
   - Word count >150

2. **Not Optimized for Non-Followers**
   - Assumes viewer knows creator's style
   - Long intros
   - Inside references

## The Exception: Kirstin Approach

Detailed verbal reviews CAN work when:
1. All products shown FIRST before any explanation
2. Low-pressure language: "if it doesn't fit, just return it"
3. Focus on genuine product introduction, not hard sell

## Coaching Feedback Templates

### For Slow Pacing
> "Your video spends ~30 seconds per product. High-performers show each item in ~5 seconds. Try: Quick cuts, one outfit = one scene transition."

### For Too Much Talking
> "Word count in your video: {X} words. Top performers: <100 words. Try: Replace explaining with VISUAL demonstration (stretch the fabric, spin around, etc.)"

### For No Overview
> "Show ALL products in the first 2 seconds. Let viewers see the full haul upfront. This sets expectation and keeps them watching."

### General Reminder
> "Remember: Ads reach people who DON'T follow you. They don't know your style. You have 3 seconds to grab attention - don't waste it on intros."

## Full Feedback Template

```
Hi [Creator],

Thanks for your video! Here's feedback to help boost performance:

**What's Working:**
- [Specific positive element]

**Opportunities to Improve:**

1. **Pacing**
   Current: ~{X} seconds per product
   Target: ~5 seconds per product
   Try: Quick cuts - one outfit = one scene transition

2. **Word Count**
   Current: {X} words
   Target: <100 words
   Try: Replace verbal descriptions with visual demos (stretch fabric, show fit)

3. **Opening**
   Recommendation: Show all products in first 2-3 seconds
   This lets viewers know what's coming and keeps them watching

**Key Reminder:**
Ads reach people who don't follow you yet. You have 3 seconds to grab a stranger's attention!

**Reference Videos (what "good" looks like):**
- instagram.com/reel/Cy1zs4gLGFG (15s, 3 outfits, pure visual)
- instagram.com/reel/DEybxPbNeOl (quick showcase, background music)

Best,
[Team]
```

## Reference Videos

### Good Examples (share with creators)
- `instagram.com/reel/Cy1zs4gLGFG` - 46 words, 15s/3 outfits
- `instagram.com/reel/DEybxPbNeOl` - 56 words, quick showcase
- `instagram.com/reel/DHHr5o2s1LG` - 91 words, fast cuts
- `instagram.com/reel/DBd6NxbOeBb` - 91 words, visual demo

### Exception (detailed review done right)
- `instagram.com/reel/DCQJ355RWSE` - 373 words, shows all first

### Bad Example (what to avoid)
- `instagram.com/reel/DRCdjLlDcla` - 168 words, 30s/outfit


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shawnshenopeninterx",
  "slug": "viral-video-analysis",
  "displayName": "Viral Video Analysis",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771873639454,
    "commit": "https://github.com/openclaw/skills/commit/460da3ed6e790049a49d261e6c527a3af30b11ca"
  },
  "history": []
}
```

### scripts/analyze_video.py

```python
#!/usr/bin/env python3
"""
Viral Video Analysis - Analyze videos and generate creator feedback
Usage: 
  python analyze_video.py <video_url>              # Single video analysis
  python analyze_video.py --batch <excel_path>    # Batch analysis
"""

import sys
import json
import requests
import argparse

import os

BASE_URL = "https://mavi-backend.memories.ai/serve/api/v2"
API_KEY = os.environ.get("MEMORIES_API_KEY", "")
if not API_KEY:
    print("Warning: MEMORIES_API_KEY not set. Get your key at https://api-tools.memories.ai")
HEADERS = {"Authorization": API_KEY}

# Thresholds
WORD_COUNT_GOOD = 100
WORD_COUNT_BAD = 150


def detect_platform(url: str) -> str:
    """Detect platform from URL."""
    url = url.lower()
    if "tiktok" in url:
        return "tiktok"
    if "instagram" in url:
        return "instagram"
    if "twitter" in url or "x.com" in url:
        return "twitter"
    if "facebook" in url:
        return None  # Not supported
    return "youtube"


def get_transcript(video_url: str, platform: str = None) -> dict:
    """Get audio transcript from Memories.ai API."""
    if platform is None:
        platform = detect_platform(video_url)
    
    if not platform:
        return {"error": "Platform not supported (Facebook)"}
    
    try:
        resp = requests.post(
            f"{BASE_URL}/{platform}/video/transcript",
            headers=HEADERS,
            json={"video_url": video_url, "channel": "rapid"},
            timeout=60
        )
        data = resp.json()
        if data.get("success"):
            transcripts = data.get("data", {}).get("transcripts", [])
            if transcripts:
                text = transcripts[0].get("text", "")
                return {
                    "text": text,
                    "word_count": len(text.split()),
                    "platform": platform
                }
        return {"error": data.get("msg", "Unknown error")}
    except Exception as e:
        return {"error": str(e)}


def analyze_video(url: str) -> dict:
    """Analyze a single video and return metrics + feedback."""
    platform = detect_platform(url)
    result = get_transcript(url, platform)
    
    if "error" in result:
        return {"url": url, "error": result["error"]}
    
    word_count = result["word_count"]
    
    # Determine status
    if word_count < WORD_COUNT_GOOD:
        status = "GOOD"
        status_emoji = "✅"
    elif word_count < WORD_COUNT_BAD:
        status = "OK"
        status_emoji = "⚠️"
    else:
        status = "BAD"
        status_emoji = "❌"
    
    # Generate issues
    issues = []
    feedback = []
    
    if word_count >= WORD_COUNT_BAD:
        issues.append("Too many words (>150)")
        feedback.append(f"Word count: {word_count} words. Top performers use <100. Replace verbal explanations with visual demonstrations.")
    elif word_count >= WORD_COUNT_GOOD:
        issues.append("Word count slightly high (100-150)")
        feedback.append(f"Word count: {word_count} words. Consider reducing to <100 for better performance.")
    
    # Always add this reminder
    feedback.append("Remember: Ads reach people who don't follow you. You have 3 seconds to grab attention!")
    
    return {
        "url": url,
        "platform": platform,
        "word_count": word_count,
        "status": status,
        "status_emoji": status_emoji,
        "issues": issues,
        "feedback": feedback,
        "transcript_preview": result["text"][:300] + "..." if len(result["text"]) > 300 else result["text"]
    }


def print_analysis(analysis: dict):
    """Print formatted analysis."""
    if "error" in analysis:
        print(f"❌ Error: {analysis['error']}")
        return
    
    print(f"\n{'='*60}")
    print(f"📹 VIDEO ANALYSIS")
    print(f"{'='*60}")
    print(f"URL: {analysis['url']}")
    print(f"Platform: {analysis['platform']}")
    print(f"\n📊 METRICS:")
    print(f"   Word Count: {analysis['word_count']} {analysis['status_emoji']} ({analysis['status']})")
    print(f"   Target: <100 words")
    
    if analysis['issues']:
        print(f"\n⚠️ ISSUES:")
        for issue in analysis['issues']:
            print(f"   • {issue}")
    
    print(f"\n💬 FEEDBACK FOR CREATOR:")
    for fb in analysis['feedback']:
        print(f"   • {fb}")
    
    print(f"\n📝 TRANSCRIPT PREVIEW:")
    print(f"   \"{analysis['transcript_preview']}\"")
    print(f"\n{'='*60}")


def generate_feedback_template(analysis: dict) -> str:
    """Generate copy-paste feedback for creator."""
    if "error" in analysis:
        return f"Could not analyze: {analysis['error']}"
    
    template = f"""
Hi [Creator],

Thanks for your video! Here's feedback to help boost performance:

**Word Count Analysis:**
Your video: {analysis['word_count']} words
Target: <100 words
Status: {analysis['status']}

**Recommendations:**
"""
    for fb in analysis['feedback']:
        template += f"• {fb}\n"
    
    template += """
**Reference Videos (what "good" looks like):**
• instagram.com/reel/Cy1zs4gLGFG (46 words, 15s for 3 outfits)
• instagram.com/reel/DEybxPbNeOl (56 words, quick visual showcase)

Best,
[Team]
"""
    return template


def main():
    parser = argparse.ArgumentParser(description='Analyze video performance')
    parser.add_argument('url', nargs='?', help='Video URL to analyze')
    parser.add_argument('--batch', help='Excel file for batch analysis')
    parser.add_argument('--feedback', action='store_true', help='Generate feedback template')
    
    args = parser.parse_args()
    
    if args.batch:
        import pandas as pd
        df = pd.read_excel(args.batch)
        df.columns = [c.lower().replace('sum of ', '').replace(' ', '_') for c in df.columns]
        
        url_col = 'video_url' if 'video_url' in df.columns else 'row_labels'
        
        print(f"Analyzing {len(df)} videos...")
        for i, row in df.head(10).iterrows():  # Sample first 10
            url = row[url_col]
            analysis = analyze_video(url)
            print_analysis(analysis)
        
    elif args.url:
        analysis = analyze_video(args.url)
        print_analysis(analysis)
        
        if args.feedback:
            print("\n📋 FEEDBACK TEMPLATE (copy-paste):")
            print(generate_feedback_template(analysis))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/generate_report.py

```python
#!/usr/bin/env python3
"""
Generate PDF report from video performance data
Usage: python generate_report.py <excel_path> [output_path]

Requirements: pip install fpdf2 pandas openpyxl
"""

import sys
import os
from datetime import datetime

try:
    from fpdf import FPDF
    import pandas as pd
except ImportError:
    print("Error: Missing required packages.")
    print("Install with: pip install fpdf2 pandas openpyxl")
    sys.exit(1)


class ReportPDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, 'Video Ad Performance Analysis | Memories.ai', align='C', new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(2)
    
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def section(self, title, color=(41, 128, 185)):
        self.set_font('Helvetica', 'B', 13)
        self.set_fill_color(*color)
        self.set_text_color(255, 255, 255)
        self.cell(0, 9, f'  {title}', fill=True, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(4)


def generate_report(excel_path: str, output_path: str = None):
    # Load data
    df = pd.read_excel(excel_path)
    df.columns = [c.lower().replace('sum of ', '').replace(' ', '_') for c in df.columns]
    
    if output_path is None:
        output_path = excel_path.replace('.xlsx', '_report.pdf').replace('.xls', '_report.pdf')
    
    pdf = ReportPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font('Helvetica', 'B', 22)
    pdf.cell(0, 15, 'Creator Video Performance Report', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 11)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 8, f'Generated: {datetime.now().strftime("%B %d, %Y")}', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(0, 0, 0)
    pdf.ln(10)
    
    # Key metrics
    pdf.section('Dataset Overview')
    pdf.set_font('Helvetica', '', 11)
    pdf.cell(0, 6, f"Total Videos: {len(df)}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, f"Total Creators: {df['creator'].nunique()}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, f"Total Spend: ${df['ad_spend'].sum():,.0f}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, f"Total Earnings: ${df['earnings'].sum():,.0f}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, f"Average ROI: {df['roi'].mean():.0%}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    
    # Key finding
    pdf.section('Key Finding', (231, 76, 60))
    pdf.set_font('Helvetica', '', 11)
    pdf.multi_cell(0, 6, """High-performing videos: <100 words, ~5s per product, visual-first + background music
Low-performing videos: >150 words, >15s per product, too much explaining

Core problem: Creators spend too much time "selling" instead of "showing".""")
    pdf.ln(5)
    
    # Thresholds table
    pdf.section('Quantitative Thresholds')
    pdf.set_font('Helvetica', 'B', 9)
    pdf.cell(60, 7, 'Metric', border=1)
    pdf.cell(60, 7, 'GOOD', border=1, align='C')
    pdf.cell(60, 7, 'BAD', border=1, align='C', new_x="LMARGIN", new_y="NEXT")
    
    thresholds = [
        ('Word Count', '<100 words', '>150 words'),
        ('Time per Product', '~5 seconds', '>15 seconds'),
        ('Shows All Products First', 'YES', 'NO'),
        ('Format', 'Visual + Music', 'Talking'),
    ]
    pdf.set_font('Helvetica', '', 9)
    for metric, good, bad in thresholds:
        pdf.cell(60, 6, metric, border=1)
        pdf.cell(60, 6, good, border=1, align='C')
        pdf.cell(60, 6, bad, border=1, align='C', new_x="LMARGIN", new_y="NEXT")
    
    # Creator ranking
    pdf.add_page()
    pdf.section('Creator Performance Ranking')
    
    creator_stats = df.groupby('creator').agg({
        'ad_spend': 'sum',
        'earnings': 'sum',
        'row_labels': 'count'
    }).rename(columns={'row_labels': 'videos'})
    creator_stats['roi'] = creator_stats['earnings'] / creator_stats['ad_spend']
    creator_stats = creator_stats.sort_values('roi', ascending=False)
    
    pdf.set_font('Helvetica', 'B', 9)
    pdf.cell(45, 7, 'Creator', border=1)
    pdf.cell(20, 7, 'Videos', border=1, align='C')
    pdf.cell(35, 7, 'Spend', border=1, align='C')
    pdf.cell(35, 7, 'Earnings', border=1, align='C')
    pdf.cell(25, 7, 'ROI', border=1, align='C')
    pdf.cell(30, 7, 'Action', border=1, align='C', new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_font('Helvetica', '', 9)
    for creator, row in creator_stats.iterrows():
        roi = row['roi']
        status = 'SCALE UP' if roi >= 1.2 else 'OPTIMIZE' if roi >= 1.0 else 'REVIEW'
        color = (232, 245, 233) if roi >= 1.2 else (255, 249, 196) if roi >= 1.0 else (253, 237, 236)
        
        pdf.set_fill_color(*color)
        pdf.cell(45, 6, str(creator)[:20], border=1, fill=True)
        pdf.cell(20, 6, str(int(row['videos'])), border=1, align='C', fill=True)
        pdf.cell(35, 6, f"${row['ad_spend']:,.0f}", border=1, align='C', fill=True)
        pdf.cell(35, 6, f"${row['earnings']:,.0f}", border=1, align='C', fill=True)
        pdf.cell(25, 6, f"{roi:.0%}", border=1, align='C', fill=True)
        pdf.cell(30, 6, status, border=1, align='C', fill=True, new_x="LMARGIN", new_y="NEXT")
    
    # Feedback guide
    pdf.add_page()
    pdf.section('Creator Feedback Guide', (155, 89, 182))
    pdf.set_font('Helvetica', '', 10)
    
    feedback_text = """
1. PACING
   Problem: Video spends ~30 seconds per product
   Solution: Show each item in ~5 seconds with quick cuts

2. WORD COUNT  
   Problem: Too much talking (>150 words)
   Solution: Use <100 words, replace verbal with visual demos

3. OPENING
   Problem: Products revealed one by one
   Solution: Show ALL products in first 2-3 seconds

4. AUDIENCE
   Problem: Talking to existing followers
   Solution: Remember ads reach non-followers - hook them in 3 seconds

5. EXCEPTION (Kirstin Approach)
   Detailed reviews work IF you show all products first
   and use low-pressure language
"""
    pdf.multi_cell(0, 5.5, feedback_text)
    
    # Reference videos
    pdf.ln(5)
    pdf.section('Reference Videos', (52, 152, 219))
    pdf.set_font('Helvetica', '', 9)
    pdf.multi_cell(0, 5, """GOOD Examples:
- instagram.com/reel/Cy1zs4gLGFG (46 words, 15s/3 outfits)
- instagram.com/reel/DEybxPbNeOl (56 words, quick showcase)
- instagram.com/reel/DHHr5o2s1LG (91 words, fast cuts)

BAD Example:
- instagram.com/reel/DRCdjLlDcla (168 words, 30s/outfit)""")
    
    # Save
    pdf.output(output_path)
    print(f"Report saved to: {output_path}")
    return output_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python generate_report.py <excel_path> [output_path]")
        sys.exit(1)
    
    excel_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    generate_report(excel_path, output_path)
```

