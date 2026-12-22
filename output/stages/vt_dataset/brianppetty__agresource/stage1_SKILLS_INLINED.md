# AgResource Newsletter Scraper

Use this skill to scrape, summarize, and analyze AgResource grain marketing newsletters.

## Implementation

- **Scraper:** `scraper.js` (Playwright/Node.js)
- **Sentiment Analyzer:** `agresource_sentiment.py` (Python)
- **Login:** Automatic using `AGRESOURCE_EMAIL` and `AGRESOURCE_PASSWORD` env vars

## Capabilities

- Log in to AgResource dashboard (https://agresource.com/dashboard/#/reports/daily)
- Scrape daily newsletter content using Playwright
- Save screenshot for reference/debugging
- Extract corn/soybean sales advice and recommendations
- Generate concise summaries with key news and weather tidbits
- Analyze sentiment (bullish/bearish) across newsletters
- Compare to previous newsletters to detect trends
- Store summaries in `~/clawd/memory/agresource/YYYY-MM-DD.md` (morning)
- Store summaries in `~/clawd/memory/agresource/YYYY-MM-DD-noon.md` (noon)
- Store summaries in `~/clawd/memory/agresource/YYYY-MM-DD-evening.md` (evening)
- Store summaries in `~/clawd/memory/agresource/YYYY-MM-DD-saturday.md` (saturday)
- Store summaries in `~/clawd/memory/agresource/YYYY-MM-DD-sunday.md` (sunday)
- Track sentiment history in `~/clawd/memory/agresource/sentiment_history.json`
- Send Telegram alerts on new sales advice

## Commands

### Manual Trigger
```
"Check AgResource newsletter"
"Summarize today's grain report"
"Show full newsletter" (detailed view)
```

**To run scraper manually:**
```bash
cd /home/brianppetty/clawd/skills/agresource

# Morning newsletter (default)
node scraper.js
node scraper.js --type=morning

# Noon/midday newsletter
node scraper.js --type=noon

# Evening newsletter
node scraper.js --type=evening

# Saturday newsletter
node scraper.js --type=saturday

# Sunday newsletter
node scraper.js --type=sunday
```

### Cron Job Triggers

When a cron event fires, match the time/type to the correct `--type` parameter:

| Cron Message | Type to Use | Time |
|--------------|-------------|------|
| "Check AgResource newsletter (morning)" | `--type=morning` | 8:30 AM ET (Mon-Fri) |
| "Check AgResource newsletter (afternoon)" | `--type=noon` | 1:30 PM ET (Mon-Fri) |
| "Check AgResource newsletter (evening - positioning)" | `--type=evening` | 7:00 PM ET (Mon-Sat) |
| "Check AgResource newsletter (weekend)" | `--type=saturday` or `--type=sunday` | ~3:00 PM ET (Sat/Sun) |

**For weekend jobs**, determine which day it is and use:
- Saturday: `--type=saturday`
- Sunday: `--type=sunday`

### Sentiment Queries
```
"What's the current market sentiment?"
"Show sentiment trends"
"What's the sentiment history?"
```

## Sentiment Dimensions (PRICE-IMPACT FOCUSED)

**CRITICAL:** Sentiment analysis tracks PRICE IMPACT, not general "good/bad" news.

**Key inverse relationships to remember:**
- ☀️ Favorable weather in SA/NA = More supply = **BEARISH for prices**
- 🌽 Record yields = More supply = **BEARISH for prices**
- 🏜️ Drought/crop stress = Less supply = **BULLISH for prices**
- 🏭 Strong export demand = More demand = **BULLISH for prices**
- 📦 South American competition = Less US exports = **BEARISH for prices**

Track these dimensions across newsletters:
- **market_mood**: bullish | bearish | neutral
  - BULLISH = Prices expected to go UP
  - BEARISH = Prices expected to go DOWN
- **weather_impact**: positive_for_crops | negative_for_crops | mixed | neutral
  - Tracks weather impact on PRODUCTION (inverted for price impact)
  - Positive weather for crops = BEARISH for prices (more supply)
  - Negative weather for crops = BULLISH for prices (less supply)
- **production_outlook**: optimistic | cautious | uncertain
  - Optimistic = more supply = BEARISH for prices
  - Cautious = supply concerns = BULLISH for prices
- **trend_direction**: improving | declining | stable
- **confidence**: high | medium | low

## Sales Advice Detection

**Status phrases to detect:**
- "New sales advice detected" (buy/sell/recommend keywords)
- "Catch up sales recommended" (catch up phrase)
- "No sales recommended at this time" (hold/no action)
- "Position status unchanged" (no change from previous)

**Keywords for sales advice:**
- buy, sell, hold, recommend, recommendation, position, catch up, current positioning

## Telegram Alert Format

Brief summary sent for every newsletter:
```
🌾 AgResource - 2026-01-08 8:30 AM

Summary: No sales recommended
Sentiment: Bullish (↗️ improving)

Full details in ~/clawd/memory/agresource/
```

## Output Format

### Daily Summary File (`YYYY-MM-DD.md`)

```markdown
# AgResource Newsletter - 2026-01-08 8:30 AM

## Quick Summary
[2-3 sentence overview]

## Key Newsworthy Items
- [Grain production relevant news]
- [Weather tidbits]

## Sales Advice Status
- Corn: [New sales advice / No change / No sales recommended]
- Soybeans: [New sales advice / No change / No sales recommended]

## Current Positions (from end of newsletter)
- [Summary of current positioning]

## Sentiment & Trends
- **Market Mood:** Bullish / Bearish / Neutral
- **Previous Mood:** [from last newsletter]
- **Trend:** Improving / Declining / Stable
- **Weather Impact:** Positive / Negative / Mixed
- **Production Outlook:** Optimistic / Cautious / Uncertain

## Full Content
[Optional: full newsletter content for reference]
```

### Sentiment History File (`sentiment_history.json`)

```json
{
  "last_updated": "2026-01-08T08:30:00",
  "sentiment_history": [
    {
      "date": "2026-01-08",
      "time": "08:30 AM",
      "market_mood": "bullish",
      "weather_impact": "positive",
      "production_outlook": "optimistic",
      "trend_direction": "improving",
      "confidence": "high",
      "key_phrases": ["prices advancing", "favorable weather"],
      "sales_advice": "No sales recommended"
    }
  ]
}
```

## Configuration

**Credentials:** Loaded from environment variables
- `AGRESOURCE_EMAIL`
- `AGRESOURCE_PASSWORD`

**Dependencies:**
- Node.js (built-in on Clawdbot)
- Playwright (installed locally: `/home/brianppetty/clawd/skills/agresource/node_modules/playwright`)

**Schedule:** 4x daily (cron jobs)
- Morning: 8:30 AM ET
- Afternoon: 1:30 PM ET
- Evening: 7:00 PM ET
- Weekend: ~3:00 PM ET

**History window:** Keep last 15-20 newsletters for sentiment tracking

## Notes

- Only send Telegram alerts when sales advice CHANGES
- Always store summaries and sentiment data
- Refine sentiment detection patterns over time
- Evening newsletters include current positioning section
- Login credentials should be handled securely

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brianppetty",
  "slug": "agresource",
  "displayName": "Agresource",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771491862979,
    "commit": "https://github.com/openclaw/skills/commit/486a2e8e7a9e2169013f025ad063e5944728b687"
  },
  "history": []
}
```

### agresource_sentiment.py

```python
#!/usr/bin/env python3
"""
AgResource Sentiment Analysis

Analyzes newsletter content for sentiment across multiple dimensions.
Compares to historical sentiment to detect trends.
"""

import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict

MEMORY_DIR = Path.home() / "clawd" / "memory" / "agresource"
SENTIMENT_FILE = MEMORY_DIR / "sentiment_history.json"

# Sentiment keywords for PRICE IMPACT detection
# BULLISH = Prices expected to go UP
# BEARISH = Prices expected to go DOWN

BULLISH_KEYWORDS = [
    # Direct price signals
    "prices advancing", "prices rally", "price strength", "higher prices",
    "support", "rally", "gains", "upward trend", "strength", "bullish",

    # Explicit bias/position statements
    "bullish bias", "bullish bias maintained", "bullish outlook",
    "favorable bias", "positive bias",

    # Demand signals (more demand = higher prices)
    "demand strong", "export demand rising", "strong demand", "demand solid",
    "china buying", "china purchases", "china advancing", "chinese imports",
    "record demand", "export sales", "new sales", "flash sales",

    # Supply constraints (less supply = higher prices)
    "production cuts", "production issues", "supply concerns",
    "tight supplies", "tight stocks", "stock drawdown", "inventory tight",

    # Weather stress on crops (less yield = higher prices)
    "drought", "drought stress", "heat stress", "excessive heat",
    "dry conditions", "moisture stress", "weather concerns",
    "weather damage", "crop stress", "yield pressure", "yield concerns",

    # Geopolitical/Supply chain
    "tariff threats", "supply disruptions", "logistics issues",
    "port strikes", "transport issues",

    # Index fund activity
    "index fund buying", "fund buying", "speculative buying",
]

BEARISH_KEYWORDS = [
    # Direct price signals
    "prices declining", "price weakness", "lower prices",
    "resistance", "sell-off", "losses", "downward trend", "weakness", "bearish",

    # Explicit bias/position statements
    "bearish bias", "bearish bias maintained", "bearish outlook",
    "negative bias", "unfavorable bias", "selling between", "enduring selling",
    "doubts.*push above", "resistance.*above", "capped.*rally", "capped.*between",

    # Demand weakness (less demand = lower prices)
    "weak demand", "demand concerns", "lackluster demand",
    "export concerns", "export weakness", "china auctioning", "china selling",

    # Supply glut (more supply = lower prices)
    "record crop", "record production", "large crop", "bumper crop",
    "production increasing", "supply ample", "supplies adequate",
    "stock buildup", "inventory building", "production on track for record",
    "harvest record", "record.*crop", "record.*production",

    # Favorable weather (more yield = lower prices)
    "favorable weather", "ideal conditions", "timely rains",
    "adequate moisture", "beneficial rainfall", "normal weather",
    "good growing conditions", "improved weather", "weather improving",
    "rain starting to fall", "rains.*starting", "rainfall.*slated",

    # Trade/tariff issues reducing exports
    "tariff concerns", "trade uncertainty", "trade barriers",
    "export competition", "south america", "brazil", "argentina production",
    "competition", "sa competition", "south american crop size",
    "dulling.*export", "export opportunity.*limited",

    # Index fund activity
    "index fund selling", "fund selling", "speculative selling",
    "fund rebalance", "index fund rebalance",
]

# These track the direction of weather/production events
# but their PRICE impact must be inverted
WEATHER_POSITIVE_FOR_CROPS = [
    "favorable", "beneficial", "improving", "adequate moisture",
    "timely rains", "ideal conditions", "normal", "good weather"
]

WEATHER_NEGATIVE_FOR_CROPS = [
    "drought", "excessive", "flooding", "heat stress",
    "dry conditions", "moisture stress", "weather concerns",
    "hot and dry", "below normal moisture", "stress"
]

SALES_ADVICE_KEYWORDS = [
    "buy", "sell", "hold", "recommend", "recommendation",
    "position", "catch up", "current positioning"
]

def analyze_sentiment(text: str) -> Dict:
    """
    Analyze newsletter text for sentiment across dimensions.

    Returns:
        dict: Sentiment scores and key phrases
    """
    text_lower = text.lower()

    # Detect explicit bias statements from AgResource (AUTHORITATIVE)
    # These should dominate sentiment determination
    explicit_bias_keywords = {
        "bullish": [
            "bullish bias", "bullish bias maintained", "bullish outlook",
            "favorable bias", "positive bias"
        ],
        "bearish": [
            "bearish bias", "bearish bias maintained", "bearish outlook",
            "negative bias", "unfavorable bias"
        ]
    }

    explicit_bullish = [kw for kw in explicit_bias_keywords["bullish"] if kw in text_lower]
    explicit_bearish = [kw for kw in explicit_bias_keywords["bearish"] if kw in text_lower]

    # If explicit bias exists, it dominates (weight 100x vs keyword count)
    # This ensures AgResource's stated bias always wins over scattered keywords
    if explicit_bullish and not explicit_bearish:
        market_mood = "bullish"
        bias_source = explicit_bullish[0]
    elif explicit_bearish and not explicit_bullish:
        market_mood = "bearish"
        bias_source = explicit_bearish[0]
    elif explicit_bullish and explicit_bearish:
        # Conflicting explicit statements - use whichever appears more or later
        # For now, take the last mentioned
        last_bullish = max(text_lower.find(kw) for kw in explicit_bullish)
        last_bearish = max(text_lower.find(kw) for kw in explicit_bearish)
        if last_bearish > last_bullish:
            market_mood = "bearish"
            bias_source = explicit_bearish[0]
        else:
            market_mood = "bullish"
            bias_source = explicit_bullish[0]
    else:
        # No explicit bias - fall back to keyword counting
        bullish_count = sum(1 for kw in BULLISH_KEYWORDS if kw in text_lower)
        bearish_count = sum(1 for kw in BEARISH_KEYWORDS if kw in text_lower)

        bullish_total = bullish_count
        bearish_total = bearish_count

        if bullish_total > bearish_total + 2:
            market_mood = "bullish"
            bias_source = "keyword analysis"
        elif bearish_total > bullish_total + 1:
            market_mood = "bearish"
            bias_source = "keyword analysis"
        else:
            market_mood = "neutral"
            bias_source = "keyword analysis"

    # Detect weather impact on PRODUCTION (not prices)
    # This tracks what the weather means for crops, NOT for prices
    weather_pos = sum(1 for kw in WEATHER_POSITIVE_FOR_CROPS if kw in text_lower)
    weather_neg = sum(1 for kw in WEATHER_NEGATIVE_FOR_CROPS if kw in text_lower)

    if weather_pos > weather_neg:
        weather_impact = "positive_for_crops"  # Good for crops = BEARISH for prices
    elif weather_neg > weather_pos:
        weather_impact = "negative_for_crops"  # Bad for crops = BULLISH for prices
    elif weather_pos > 0 or weather_neg > 0:
        weather_impact = "mixed"
    else:
        weather_impact = "neutral"

    # Detect production outlook (PRICE IMPACT)
    # Optimistic production = more supply = BEARISH for prices
    # Cautious production = potential supply issues = BULLISH for prices
    optimistic_words = ["optimistic", "positive", "improving", "good"]
    cautious_words = ["cautious", "concerns", "uncertain", "wait"]

    opt_count = sum(1 for w in optimistic_words if w in text_lower)
    ca_count = sum(1 for w in cautious_words if w in text_lower)

    # Note: optimistic production outlook = bearish for prices
    # We'll track the production outlook separately from price sentiment
    if opt_count > ca_count:
        production_outlook = "optimistic"  # More supply = BEARISH price implication
    elif ca_count > opt_count:
        production_outlook = "cautious"  # Supply concerns = BULLISH price implication
    else:
        production_outlook = "uncertain"

    # Extract key phrases (order by position in text, except explicit bias goes first)
    key_phrases = []

    # Add explicit bias statement first if found
    if explicit_bullish or explicit_bearish:
        bias_phrases = explicit_bullish if explicit_bullish else explicit_bearish
        for bp in bias_phrases:
            if bp not in key_phrases:
                key_phrases.append(bp)

    # Add other phrases, ordered by their position in text
    phrase_positions = []
    for kw in BULLISH_KEYWORDS + BEARISH_KEYWORDS:
        if kw in text_lower and kw not in key_phrases:  # Don't duplicate bias statements
            pos = text_lower.find(kw)
            phrase_positions.append((pos, kw))

    # Sort by position and extract phrases
    phrase_positions.sort(key=lambda x: x[0])
    for pos, kw in phrase_positions:
        key_phrases.append(kw)

    # Detect sales advice
    if "catch up" in text_lower:
        sales_advice = "Catch up sales recommended"
    elif "no sales recommended" in text_lower or "hold" in text_lower:
        sales_advice = "No sales recommended at this time"
    elif "buy" in text_lower or "sell" in text_lower or "recommend" in text_lower:
        sales_advice = "New sales advice detected"
    else:
        sales_advice = "Position status unchanged"

    # Determine confidence based on unique signals
    unique_bullish = len(set(kw for kw in BULLISH_KEYWORDS if kw in text_lower))
    unique_bearish = len(set(kw for kw in BEARISH_KEYWORDS if kw in text_lower))
    unique_weather = len(set(kw for kw in WEATHER_POSITIVE_FOR_CROPS + WEATHER_NEGATIVE_FOR_CROPS if kw in text_lower))
    unique_production = len(set(w for w in optimistic_words + cautious_words if w in text_lower))

    total_unique_signals = unique_bullish + unique_bearish + unique_weather + unique_production
    if total_unique_signals >= 8:
        confidence = "high"
    elif total_unique_signals >= 5:
        confidence = "medium"
    else:
        confidence = "low"

    return {
        "market_mood": market_mood,
        "weather_impact": weather_impact,
        "production_outlook": production_outlook,
        "sales_advice": sales_advice,
        "key_phrases": key_phrases,
        "confidence": confidence,
        "bias_source": bias_source  # What determined the sentiment
    }

def compare_to_history(current_sentiment: Dict) -> Dict:
    """
    Compare current sentiment to historical data to detect trends.

    Returns:
        dict: Trend analysis including previous mood and direction
    """
    # Load sentiment history
    if not SENTIMENT_FILE.exists():
        return {
            "trend_direction": "stable",
            "previous_mood": None,
            "confidence": "low"
        }

    with open(SENTIMENT_FILE, 'r') as f:
        data = json.load(f)

    history = data.get("sentiment_history", [])

    if not history:
        return {
            "trend_direction": "stable",
            "previous_mood": None,
            "confidence": "low"
        }

    # Get last few entries for trend analysis
    recent = history[-5:] if len(history) >= 5 else history
    if not recent:
        return {
            "trend_direction": "stable",
            "previous_mood": None,
            "confidence": "low"
        }

    previous_mood = recent[-1].get("market_mood", "neutral")

    # Count mood distribution in recent history
    bullish_count = sum(1 for s in recent if s.get("market_mood") == "bullish")
    bearish_count = sum(1 for s in recent if s.get("market_mood") == "bearish")

    # Determine trend direction
    if current_sentiment["market_mood"] == "bullish" and previous_mood == "bearish":
        trend_direction = "improving"
    elif current_sentiment["market_mood"] == "bearish" and previous_mood == "bullish":
        trend_direction = "declining"
    elif bullish_count > bearish_count + 2:
        trend_direction = "improving"
    elif bearish_count > bullish_count + 2:
        trend_direction = "declining"
    else:
        trend_direction = "stable"

    return {
        "trend_direction": trend_direction,
        "previous_mood": previous_mood,
        "confidence": current_sentiment.get("confidence", "low")
    }

def detect_sales_advice_change(current_sales_advice: str) -> Dict:
    """
    Compare current sales advice to previous to detect changes.

    Returns:
        dict: Change status and alert needed flag
    """
    if not SENTIMENT_FILE.exists():
        return {"changed": False, "alert_needed": False, "previous": None}

    with open(SENTIMENT_FILE, 'r') as f:
        data = json.load(f)

    history = data.get("sentiment_history", [])
    if not history:
        return {"changed": False, "alert_needed": False, "previous": None}

    previous_advice = history[-1].get("sales_advice", "No data")

    # Normalize for comparison
    current_normalized = normalize_sales_advice(current_sales_advice)
    previous_normalized = normalize_sales_advice(previous_advice)

    changed = current_normalized != previous_normalized

    # Alert only on NEW advice or CHANGE from previous
    alert_needed = (
        "New sales advice" in current_sales_advice or
        ("New sales advice" in previous_advice and current_sales_advice != previous_advice) or
        ("New sales advice" in current_sales_advice and "no sales recommended" in previous_advice.lower())
    )

    return {
        "changed": changed,
        "alert_needed": alert_needed,
        "previous": previous_advice
    }

def normalize_sales_advice(advice: str) -> str:
    """Normalize sales advice text for comparison."""
    advice_lower = advice.lower()
    if "catch up" in advice_lower:
        return "catch_up"
    elif "no sales recommended" in advice_lower:
        return "none"
    elif "buy" in advice_lower or "sell" in advice_lower:
        return "action"
    else:
        return "unchanged"

def format_telegram_alert(sentiment: Dict, trend: Dict, newsletter: Dict) -> str:
    """
    Format Telegram alert with key information.

    Returns:
        str: Formatted alert message
    """
    emoji = "🌾"
    timestamp = newsletter.get("timestamp", datetime.now().strftime("%Y-%m-%d %I:%M %p"))
    summary = sentiment.get("sales_advice", "No data")

    mood = sentiment.get("market_mood", "neutral").capitalize()
    direction = trend.get("trend_direction", "stable")

    # Trend emoji
    trend_emoji = {
        "improving": "↗️",
        "declining": "↘️",
        "stable": "➡️"
    }.get(direction, "➡️")

    alert = f"{emoji} AgResource - {timestamp}\n\n"
    alert += f"Summary: {summary}\n"
    alert += f"Sentiment: {mood} ({trend_emoji} {direction})\n\n"
    alert += f"Full details in ~/clawd/memory/agresource/"

    return alert

def analyze_full_newsletter(text: str, newsletter_metadata: Dict) -> Dict:
    """
    Full analysis pipeline: sentiment + trend + alert.

    Returns:
        dict: Complete analysis including alert message
    """
    # Analyze sentiment
    sentiment = analyze_sentiment(text)

    # Compare to history
    trend = compare_to_history(sentiment)

    # Check for sales advice changes
    sales_change = detect_sales_advice_change(sentiment["sales_advice"])

    # Build complete sentiment data (merge sentiment with trend, but keep sentiment confidence)
    complete_sentiment = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "time": newsletter_metadata.get("time", "08:30 AM"),
        **sentiment,
        **{k: v for k, v in trend.items() if k != "confidence"}  # Don't overwrite confidence
    }

    # Format Telegram alert
    telegram_alert = format_telegram_alert(sentiment, trend, newsletter_metadata)

    return {
        "sentiment": complete_sentiment,
        "trend": trend,
        "sales_change": sales_change,
        "telegram_alert": telegram_alert
    }

if __name__ == "__main__":
    # Test with sample text
    sample_text = "Prices are advancing due to strong export demand. Favorable weather in the Midwest is improving yield potential."

    result = analyze_full_newsletter(sample_text, {"timestamp": "2026-01-08 8:30 AM"})
    print(json.dumps(result, indent=2))
```

### historical_scraper.js

```javascript
#!/usr/bin/env node
/**
 * AgResource Historical Newsletter Scraper
 *
 * Scrapes past newsletters by finding date entries and their associated content.
 * Each newsletter is scraped once to avoid duplicates.
 */

const { chromium } = require('playwright');
const fs = require('fs').promises;
const path = require('path');
const os = require('os');

// Configuration
const AGRESOURCE_URL = 'https://agresource.com/dashboard/#/reports/daily';
const AGRESOURCE_EMAIL = process.env.AGRESOURCE_EMAIL || 'brianppetty@yahoo.com';
const AGRESOURCE_PASSWORD = process.env.AGRESOURCE_PASSWORD || '4BrynnElizabeth';
const MEMORY_DIR = path.join(os.homedir(), 'clawd', 'memory', 'agresource');

/**
 * Get current timestamp in Eastern time
 */
function getCurrentTimestamp() {
  const now = new Date();
  const etOffset = -5;
  const etTime = new Date(now.getTime() + etOffset * 60 * 60 * 1000);
  return etTime.toLocaleString('en-US', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: 'numeric',
    minute: 'numeric',
    hour12: true
  });
}

/**
 * Ensure memory directory exists
 */
async function ensureMemoryDir() {
  try {
    await fs.mkdir(MEMORY_DIR, { recursive: true });
  } catch (err) {
    console.error(`Failed to create memory directory: ${err}`);
  }
}

/**
 * Extract text around a keyword
 */
function extractSection(text, keywords) {
  for (const keyword of keywords) {
    const lowerKeyword = keyword.toLowerCase();
    const idx = text.toLowerCase().indexOf(lowerKeyword);
    if (idx !== -1) {
      const start = Math.max(0, idx - 50);
      const end = Math.min(text.length, idx + 500);
      let section = text.substring(start, end);
      section = section.replace(/\s+/g, ' ');
      return section.trim().substring(0, 300);
    }
  }
  return '';
}

/**
 * Extract news items
 */
function extractNewsItems(text) {
  const items = [];

  const patterns = [
    /[•\-\*]\s+([^.!?]+[.!?])/gi,
    /\d+\.\s+([^.!?]+[.!?])/gi,
  ];

  for (const pattern of patterns) {
    let match;
    while ((match = pattern.exec(text)) !== null && items.length < 10) {
      items.push(match[1].trim());
    }
  }

  const grainKeywords = ['corn', 'soy', 'wheat', 'grain', 'market', 'price', 'demand',
                      'export', 'weather', 'yield', 'crop', 'harvest', 'planting'];
  return items
    .filter(item => grainKeywords.some(kw => item.toLowerCase().includes(kw)))
    .map(item => item.substring(0, 200));
}

/**
 * Generate summary
 */
function generateSummary(newsItems, weather) {
  if (!newsItems.length && !weather) {
    return 'No significant updates available.';
  }

  const parts = [];
  if (newsItems.length) {
    parts.push(`Key updates include: ${newsItems[0].substring(0, 100)}...`);
  }
  if (weather) {
    parts.push(`Weather conditions: ${weather.substring(0, 100)}...`);
  }
  return parts.join(' ');
}

/**
 * Parse full newsletter page
 */
function parseFullNewsletterPage(bodyText, bodyHtml, dateStr) {
  const text = bodyText.replace(/\s+/g, ' ').trim();

  // Extract title
  const titleMatch = bodyHtml.match(/AgResource\s+(Morning|Noon|Evening|Saturday|Sunday)\s+Commentary[:\s]*([^.]+)/);
  const title = titleMatch ? titleMatch[1].replace(/\s+/g, ' ').trim() : 'Unknown';

  // Extract published time
  const publishedMatch = text.match(/Published\s+at\s+([^]+)/i);
  const published = publishedMatch ? publishedMatch[1] : '';

  // Extract key sections
  const cornAdvice = extractSection(text, ['corn', 'corn sales', 'corn recommendation', 'wheat producers']);
  const soybeanAdvice = extractSection(text, ['soybean', 'soybeans', 'soy', 'soybean sales']);
  const positions = extractSection(text, ['position', 'current position', 'current positioning']);
  const weather = extractSection(text, ['weather', 'temperature', 'precipitation', 'moisture', 'rain']);

  // Extract news items
  const newsItems = extractNewsItems(text);

  return {
    date: dateStr,
    timestamp: `${new Date().toISOString().split('T')[0]} ${published || getCurrentTimestamp().split(',')[1]}`,
    title: title,
    summary: generateSummary(newsItems, weather),
    corn_advice: cornAdvice,
    soybean_advice: soybeanAdvice,
    positions: positions,
    key_news: newsItems,
    weather_info: weather,
    full_content: text,
    html_content: bodyHtml
  };
}

/**
 * Save newsletter summary
 */
async function saveNewsletter(newsletterData) {
  const dateStr = newsletterData.date?.replace(/\s+/g, '_') || new Date().toISOString().split('T')[0];
  const outputFile = path.join(MEMORY_DIR, `${dateStr}.md`);

  const summaryContent = `# AgResource Newsletter - ${newsletterData.timestamp || dateStr}

## Quick Summary
${newsletterData.summary || 'No summary available'}

## Key Newsworthy Items
${newsletterData.key_news?.length > 0
  ? newsletterData.key_news.map(item => `- ${item}`).join('\n')
  : '- No key news items'}

## Sales Advice Status
- Corn: ${newsletterData.corn_advice || 'No specific advice'}
- Soybeans: ${newsletterData.soybean_advice || 'No specific advice'}

## Current Positions
${newsletterData.positions || 'No positioning info available'}

## Weather
${newsletterData.weather_info || 'No weather info available'}

## Full Content
${newsletterData.full_content?.substring(0, 2000) || 'Full content not available'}
`;

  await fs.writeFile(outputFile, summaryContent, 'utf-8');
  console.log(`  Saved: ${outputFile}`);

  // Also save raw content
  const contentFile = path.join(MEMORY_DIR, `${dateStr}-content.txt`);
  await fs.writeFile(contentFile, newsletterData.full_content || '', 'utf-8');
}

/**
 * Scrape newsletters for a date range
 */
async function scrapeHistorical(targetDateCount = 7) {
  console.log(`AgResource Historical Scraper - ${getCurrentTimestamp()}`);
  console.log(`Target: Last ${targetDateCount} newsletters`);
  console.log('Starting browser...');

  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext();
  const page = await context.newPage();

  try {
    // Login
    console.log(`Navigating to ${AGRESOURCE_URL}`);
    await page.goto(AGRESOURCE_URL, { waitUntil: 'networkidle', timeout: 30000 });
    await page.waitForTimeout(5000);

    const hasLoginForm = await page.locator('input[type="email"], #email').count() > 0;
    const hasLoginButton = await page.locator('button[type="submit"], button:has-text("Log in")').count() > 0;

    if (hasLoginForm && hasLoginButton) {
      console.log('Login required...');
      await page.locator('input[type="email"], #email').first().fill(AGRESOURCE_EMAIL);
      await page.waitForTimeout(500);
      await page.locator('input[type="password"], #password').first().fill(AGRESOURCE_PASSWORD);
      await page.waitForTimeout(500);
      await page.locator('button[type="submit"], button:has-text("Log in")').first().click();
      console.log('Login submitted, waiting...');
      await page.waitForTimeout(5000);
    }

    const newsletters = [];
    const scrapedDates = new Set();
    let pageCount = 0;
    const maxPages = 20;

    // Navigate through pages to collect newsletters
    while (newsletters.length < targetDateCount && pageCount < maxPages) {
      console.log(`\n--- Page ${pageCount + 1} ---`);

      // Get ALL entries on page
      const allEntries = await page.locator('.reports > div').all();
      console.log(`Found ${allEntries.length} total entries`);

      // Separate date entries from content entries
      const dateEntries = [];
      const contentEntries = [];

      for (const entry of allEntries) {
        const html = await entry.innerHTML();

        // Date entries have <time> tags
        if (html.includes('<time')) {
          dateEntries.push(entry);
        } else {
          contentEntries.push(entry);
        }
      }

      console.log(`  ${dateEntries.length} date entries, ${contentEntries.length} content entries`);

      // Process each date entry to find its associated content
      for (const dateEntry of dateEntries) {
        if (newsletters.length >= targetDateCount) break;

        // Extract date from date entry
        const dateHtml = await dateEntry.innerHTML();
        const monthMatch = dateHtml.match(/<time[^>]*>(January|February|March|April|May|June|July|August|September|October|November|December)<\/time>/);
        const dayMatch = dateHtml.match(/<time[^>]*>(\d{1,2})<\/time>/);

        if (!monthMatch || !dayMatch) {
          console.log('  ⚠ Could not parse date from entry, skipping');
          continue;
        }

        const month = monthMatch[1];
        const day = dayMatch[1].padStart(2, '0');
        const currentYear = new Date().getFullYear();
        let dateStr = '';
        const entryDate = new Date(`${month} ${day}, ${currentYear}`);

        if (entryDate > new Date()) {
          dateStr = `${month} ${day}, ${currentYear - 1}`;
        } else {
          dateStr = `${month} ${day}, ${currentYear}`;
        }

        // Skip if already scraped
        if (scrapedDates.has(dateStr)) {
          console.log(`  ✗ Duplicate: ${dateStr}, skipping`);
          continue;
        }

        // Find content entry immediately following this date
        const dateEntryIndex = allEntries.indexOf(dateEntry);
        let contentEntry = null;

        for (let i = dateEntryIndex + 1; i < allEntries.length; i++) {
          const potentialContent = allEntries[i];
          const potentialHtml = await potentialContent.innerHTML();

          // Skip date entries
          if (potentialHtml.includes('<time>')) continue;

          contentEntry = potentialContent;
          break;
        }

        if (!contentEntry) {
          console.log(`  ⚠ No content found for ${dateStr}, skipping`);
          continue;
        }

        // Click on content entry to navigate to full newsletter
        console.log(`  Scraping: ${dateStr}`);
        await contentEntry.click();
        await page.waitForTimeout(3000);

        // Scrape full newsletter
        const bodyText = await page.textContent('body');
        const bodyHtml = await page.content();

        const newsletter = parseFullNewsletterPage(bodyText, bodyHtml, dateStr);

        if (newsletter.date) {
          newsletters.push(newsletter);
          scrapedDates.add(newsletter.date);
          console.log(`  ✓ ${newsletter.date}: ${newsletter.title.substring(0, 50)}...`);
        }

        // Navigate back to list
        await page.goto(AGRESOURCE_URL, { waitUntil: 'networkidle', timeout: 30000 });
        await page.waitForTimeout(2000);
      }

      // Check if there are more pages
      const hasPrev = await page.locator('button:has-text("Previous"), button:has-text("<"), .previous').count() > 0;
      if (!hasPrev || newsletters.length >= targetDateCount) {
        console.log('No more pages or target reached');
        break;
      }

      // Click Previous to go to next page
      console.log('Going to previous page...');
      await page.locator('button:has-text("Previous"), button:has-text("<"), .previous').first().click();
      await page.waitForTimeout(3000);
      pageCount++;
    }

    console.log(`\n✓ Scraped ${newsletters.length} newsletters`);

    // Save each newsletter
    for (const newsletter of newsletters) {
      await saveNewsletter(newsletter);
    }

    await browser.close();
    return { success: true, count: newsletters.length, newsletters };

  } catch (err) {
    console.error(`Error during scraping: ${err}`);
    await browser.close();
    return { success: false, error: err.message };
  }
}

/**
 * Main execution
 */
async function main() {
  try {
    await ensureMemoryDir();

    const args = process.argv.slice(2);
    const targetCount = args[0] ? parseInt(args[0]) : 7;

    console.log(`Usage: node historical_scraper.js [days]`);
    console.log(`Default: 7 days, last 7 newsletters\n`);

    const result = await scrapeHistorical(targetCount);

    if (result.success) {
      console.log(`\n✓ Successfully scraped ${result.count} newsletters`);
      process.exit(0);
    } else {
      console.error(`\n✗ Scraping failed: ${result.error}`);
      process.exit(1);
    }

  } catch (err) {
    console.error('Fatal error:', err);
    process.exit(1);
  }
}

if (require.main === module) {
  main().catch(console.error);
}

module.exports = { scrapeHistorical };
```

### rebuild-sentiment.js

```javascript
#!/usr/bin/env node
/**
 * Rebuild sentiment analysis from existing newsletter files
 * Useful for:
 * 1. Testing improved sentiment logic on historical data
 * 2. Backfilling sentiment when logic changes
 * 3. Re-analyzing after keyword/bias updates
 */

const fs = require('fs').promises;
const path = require('path');
const { chromium } = require('playwright');

const MEMORY_DIR = path.join(require('os').homedir(), 'clawd', 'memory', 'agresource');
const SENTIMENT_HISTORY_FILE = path.join(MEMORY_DIR, 'sentiment_history.json');

// Copy sentiment analysis logic from scraper.js
function analyzeSentiment(text) {
  const textLower = text.toLowerCase();

  // Bullish keywords (prices going UP)
  const bullishKeywords = [
    // Price gains
    'rally', 'rallies', 'gained', 'higher', 'surged', 'jumped', 'soared',
    'uptick', 'recovery', 'bounced', 'strength', 'firming', 'support',

    // Demand strength
    'china buying', 'export sales', 'strong demand', 'demand good',
    'flash sales', 'export activity', 'new demand', 'buyer interest',

    // Supply concerns (BULLISH for prices)
    'crop stress', 'weather concerns', 'drought', 'dry weather',
    'excessive heat', 'freeze', 'frost damage', 'crop reduced',
    'production concerns', 'yield loss', 'harvest delays',

    // General bullish
    'bullish', 'upside', 'positive', 'optimistic', 'favorable',
  ];

  // Bearish keywords (prices going DOWN)
  const bearishKeywords = [
    // Price losses
    'declined', 'dropped', 'fell', 'weak', 'lower', 'pressure',
    'selling', 'decline', 'losses', 'bearish', 'resistance',

    // Demand weakness
    'export concerns', 'export weakness', 'china auctioning', 'china selling',
    'demand concerns', 'lack of demand', 'demand slow',

    // Supply glut (more supply = lower prices)
    'record crop', 'record production', 'large crop', 'bumper crop',
    'production increasing', 'supply ample', 'supplies adequate',

    // Favorable weather (more yield = lower prices)
    'favorable weather', 'ideal conditions', 'timely rains',
    'adequate moisture', 'beneficial rainfall', 'normal weather',

    // Trade/tariff issues
    'tariff concerns', 'trade uncertainty', 'trade barriers',
    'south america', 'brazil', 'argentina production',

    // Index fund activity
    'index fund selling', 'fund selling', 'speculative selling',
    'fund rebalance', 'index fund rebalance',
  ];

  // Weather impact detection
  const weatherPositiveForCrops = [
    'favorable', 'beneficial', 'improving', 'adequate moisture',
    'timely rains', 'ideal conditions', 'normal', 'good weather'
  ];

  const weatherNegativeForCrops = [
    'drought', 'excessive', 'flooding', 'heat stress',
    'dry conditions', 'moisture stress', 'weather concerns',
    'hot and dry', 'below normal moisture', 'stress'
  ];

  // Explicit bias statements (AUTHORITATIVE)
  const explicitBiasKeywords = {
    bullish: [
      'bullish bias', 'bullish bias maintained', 'bullish outlook',
      'favorable bias', 'positive bias',
      'no sales recommended', 'not advised', 'hold grain', 'hold old crop',
      'wait to sell', 'wait for higher prices', 'hold for better prices',
      'buyers should be aggressive', 'recommended to buy', 'advise buying',
      'increase sales', 'aggressive selling', 'make sales', 'new crop sales',
      'forward contracting', 'pricing opportunities'
    ],
    bearish: [
      'bearish bias', 'bearish bias maintained', 'bearish outlook',
      'negative bias', 'unfavorable bias',
      'catch up sales', 'catch up', 'catch-up sales', 'catch-up',
      'prices are vulnerable', 'price weakness expected', 'downside risk',
      'selling pressure', 'prices to decline', 'lower prices expected',
      'price downside', 'technical weakness', 'fund selling pressure'
    ]
  };

  const explicitBullish = explicitBiasKeywords.bullish.filter(kw => textLower.includes(kw));
  const explicitBearish = explicitBiasKeywords.bearish.filter(kw => textLower.includes(kw));

  let marketMood;
  let biasSource;

  // HIGHEST PRIORITY: "Catch up sales" with negation is BULLISH
  if ((textLower.includes('catch up') || textLower.includes('catch-up')) &&
      (textLower.includes('not advised') || textLower.includes('not recommended'))) {
    marketMood = 'bullish';
    biasSource = 'catch up sales not advised';
  }
  else if (textLower.includes('catch up') || textLower.includes('catch-up')) {
    marketMood = 'bearish';
    biasSource = 'catch up sales';
  }
  else if (explicitBullish.length > 0 && explicitBearish.length === 0) {
    marketMood = 'bullish';
    biasSource = explicitBullish[0];
  } else if (explicitBearish.length > 0 && explicitBullish.length === 0) {
    marketMood = 'bearish';
    biasSource = explicitBearish[0];
  } else if (explicitBullish.length > 0 && explicitBearish.length > 0) {
    const lastBullish = Math.max(...explicitBullish.map(kw => textLower.indexOf(kw)));
    const lastBearish = Math.max(...explicitBearish.map(kw => textLower.indexOf(kw)));
    if (lastBearish > lastBullish) {
      marketMood = 'bearish';
      biasSource = explicitBearish[0];
    } else {
      marketMood = 'bullish';
      biasSource = explicitBullish[0];
    }
  } else {
    const bullishCount = bullishKeywords.filter(kw => textLower.includes(kw)).length;
    const bearishCount = bearishKeywords.filter(kw => textLower.includes(kw)).length;

    if (bullishCount > bearishCount + 2) {
      marketMood = 'bullish';
      biasSource = 'keyword analysis';
    } else if (bearishCount > bullishCount + 1) {
      marketMood = 'bearish';
      biasSource = 'keyword analysis';
    } else {
      marketMood = 'neutral';
      biasSource = 'keyword analysis';
    }
  }

  // Weather impact
  const weatherPos = weatherPositiveForCrops.filter(kw => textLower.includes(kw)).length;
  const weatherNeg = weatherNegativeForCrops.filter(kw => textLower.includes(kw)).length;

  let weatherImpact;
  if (weatherPos > weatherNeg) {
    weatherImpact = 'positive_for_crops';
  } else if (weatherNeg > weatherPos) {
    weatherImpact = 'negative_for_crops';
  } else if (weatherPos > 0 || weatherNeg > 0) {
    weatherImpact = 'mixed';
  } else {
    weatherImpact = 'neutral';
  }

  // Production outlook
  const optimisticWords = ['optimistic', 'positive', 'improving', 'good'];
  const cautiousWords = ['cautious', 'concerns', 'uncertain', 'wait'];

  const optCount = optimisticWords.filter(w => textLower.includes(w)).length;
  const caCount = cautiousWords.filter(w => textLower.includes(w)).length;

  let productionOutlook;
  if (optCount > caCount) {
    productionOutlook = 'optimistic';
  } else if (caCount > optCount) {
    productionOutlook = 'cautious';
  } else {
    productionOutlook = 'uncertain';
  }

  // Sales advice
  let salesAdvice;
  if (textLower.includes('catch up') && !textLower.includes('not advised')) {
    salesAdvice = 'Catch up sales recommended';
  } else if (textLower.includes('no sales recommended') || textLower.includes('hold')) {
    salesAdvice = 'No sales recommended at this time';
  } else if (textLower.includes('buy') || textLower.includes('sell') || textLower.includes('recommend')) {
    salesAdvice = 'New sales advice detected';
  } else {
    salesAdvice = 'Position status unchanged';
  }

  // Key phrases
  const keyPhrases = [];
  if (explicitBullish.length > 0 || explicitBearish.length > 0) {
    const biasPhrases = explicitBullish.length > 0 ? explicitBullish : explicitBearish;
    for (const bp of biasPhrases) {
      if (!keyPhrases.includes(bp)) {
        keyPhrases.push(bp);
      }
    }
  }

  const phrasePositions = [];
  const allKeywords = [...bullishKeywords, ...bearishKeywords];
  for (const kw of allKeywords) {
    if (textLower.includes(kw) && !keyPhrases.includes(kw)) {
      const pos = textLower.indexOf(kw);
      phrasePositions.push([pos, kw]);
    }
  }

  phrasePositions.sort((a, b) => a[0] - b[0]);
  for (const [pos, kw] of phrasePositions.slice(0, 15)) {
    keyPhrases.push(kw);
  }

  // Confidence
  const uniqueBullish = new Set(bullishKeywords.filter(kw => textLower.includes(kw))).size;
  const uniqueBearish = new Set(bearishKeywords.filter(kw => textLower.includes(kw))).size;
  const uniqueWeather = new Set([...weatherPositiveForCrops, ...weatherNegativeForCrops]
    .filter(kw => textLower.includes(kw))).size;

  let confidence;
  if (explicitBullish.length > 0 || explicitBearish.length > 0) {
    confidence = 'high';
  } else if (uniqueBullish + uniqueBearish > 5) {
    confidence = 'high';
  } else if (uniqueBullish + uniqueBearish > 2) {
    confidence = 'medium';
  } else {
    confidence = 'low';
  }

  return {
    market_mood: marketMood,
    weather_impact: weatherImpact,
    production_outlook: productionOutlook,
    sales_advice: salesAdvice,
    key_phrases: keyPhrases.slice(0, 15),
    confidence: confidence,
    bias_source: biasSource
  };
}

/**
 * Extract date and time from newsletter content
 */
function extractDateTime(content, filename) {
  // Try to extract from filename first
  const dateMatch = filename.match(/(\d{4}-\d{2}-\d{2})/);
  if (dateMatch) {
    const date = dateMatch[1];

    // Try to extract time from content
    const timeMatch = content.match(/(\d{1,2}:\d{2}\s*(AM|PM))/i);
    const time = timeMatch ? timeMatch[1] : '12:00 AM';

    return { date, time };
  }

  // Try alternative date formats
  const altMatch = content.match(/(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),?\s+(\d{4})/i);
  if (altMatch) {
    const monthMap = {
      'January': '01', 'February': '02', 'March': '03', 'April': '04',
      'May': '05', 'June': '06', 'July': '07', 'August': '08',
      'September': '09', 'October': '10', 'November': '11', 'December': '12'
    };
    const month = monthMap[altMatch[1]];
    const day = altMatch[2].padStart(2, '0');
    const year = altMatch[3];
    const date = `${year}-${month}-${day}`;

    const timeMatch = content.match(/(\d{1,2}:\d{2}\s*(AM|PM))/i);
    const time = timeMatch ? timeMatch[1] : '12:00 AM';

    return { date, time };
  }

  return null;
}

/**
 * Main rebuild function
 */
async function rebuildSentiment() {
  console.log('Rebuilding sentiment analysis from existing newsletters...\n');

  try {
    await fs.mkdir(MEMORY_DIR, { recursive: true });

    // Read all markdown files
    const files = await fs.readdir(MEMORY_DIR);
    const mdFiles = files.filter(f => f.endsWith('.md') &&
      !f.includes('summary') && !f.includes('fix') && !f.includes('cleanup'));

    console.log(`Found ${mdFiles.length} newsletter files to analyze:\n`);

    const sentimentHistory = [];

    for (const file of mdFiles) {
      const filePath = path.join(MEMORY_DIR, file);
      const content = await fs.readFile(filePath, 'utf8');

      const dateTime = extractDateTime(content, file);
      if (!dateTime) {
        console.log(`Skipping ${file} - could not extract date`);
        continue;
      }

      console.log(`Analyzing ${file} (${dateTime.date} ${dateTime.time})...`);

      const sentiment = analyzeSentiment(content);

      sentimentHistory.push({
        date: dateTime.date,
        time: dateTime.time,
        trend_direction: 'stable', // Will be calculated separately
        previous_mood: null, // Will be calculated separately
        ...sentiment
      });
    }

    // Sort by date and time
    sentimentHistory.sort((a, b) => {
      const dtA = new Date(`${a.date} ${a.time}`);
      const dtB = new Date(`${b.date} ${b.time}`);
      return dtA - dtB;
    });

    // Calculate trend direction
    for (let i = 1; i < sentimentHistory.length; i++) {
      const current = sentimentHistory[i];
      const previous = sentimentHistory[i - 1];
      current.previous_mood = previous.market_mood;

      if (current.market_mood === previous.market_mood) {
        current.trend_direction = 'stable';
      } else if (
        (current.market_mood === 'bullish' && previous.market_mood === 'bearish') ||
        (current.market_mood === 'bullish' && previous.market_mood === 'neutral') ||
        (current.market_mood === 'neutral' && previous.market_mood === 'bearish')
      ) {
        current.trend_direction = 'improving';
      } else {
        current.trend_direction = 'declining';
      }
    }

    // Save sentiment history
    const historyData = {
      last_updated: new Date().toISOString(),
      sentiment_history: sentimentHistory
    };

    await fs.writeFile(SENTIMENT_HISTORY_FILE, JSON.stringify(historyData, null, 2), 'utf8');
    console.log(`\n✓ Sentiment history saved: ${sentimentHistory.length} entries`);

    // Print summary
    console.log('\n--- Sentiment Summary ---');
    const bullish = sentimentHistory.filter(e => e.market_mood === 'bullish').length;
    const bearish = sentimentHistory.filter(e => e.market_mood === 'bearish').length;
    const neutral = sentimentHistory.filter(e => e.market_mood === 'neutral').length;

    console.log(`Bullish: ${bullish}`);
    console.log(`Bearish: ${bearish}`);
    console.log(`Neutral: ${neutral}`);
    console.log(`Total: ${sentimentHistory.length}`);

    console.log('\nMost recent entries:');
    sentimentHistory.slice(-5).forEach(entry => {
      console.log(`  ${entry.date} ${entry.time} - ${entry.market_mood.toUpperCase()} (${entry.bias_source})`);
    });

  } catch (error) {
    console.error('Error rebuilding sentiment:', error);
    process.exit(1);
  }
}

// Run if called directly
if (require.main === module) {
  rebuildSentiment();
}

module.exports = { rebuildSentiment, analyzeSentiment };
```

### scraper.js

```javascript
#!/usr/bin/env node
/**
 * AgResource Newsletter Scraper
 *
 * Logs in to AgResource dashboard and scrapes daily newsletter content.
 * Uses Playwright directly to handle JavaScript-rendered content.
 */

const { chromium } = require('playwright');
const fs = require('fs').promises;
const path = require('path');

// Configuration
const AGRESOURCE_URL = 'https://agresource.com/dashboard/#/reports/daily';
const AGRESOURCE_EMAIL = process.env.AGRESOURCE_EMAIL || 'brianppetty@yahoo.com';
const AGRESOURCE_PASSWORD = process.env.AGRESOURCE_PASSWORD || '4BrynnElizabeth';
const MEMORY_DIR = path.join(require('os').homedir(), 'clawd', 'memory', 'agresource');

// Parse command line arguments
function parseArgs() {
  const args = process.argv.slice(2);
  const params = { type: 'morning' }; // Default to morning

  for (const arg of args) {
    if (arg.startsWith('--type=')) {
      params.type = arg.split('=')[1].toLowerCase();
    }
  }

  return params;
}

// Valid newsletter types
const VALID_TYPES = ['morning', 'noon', 'evening', 'saturday', 'sunday'];

/**
 * Get current timestamp in Eastern time
 */
function getCurrentTimestamp() {
  const now = new Date();
  const etOffset = -5; // Eastern is UTC-5 (simplified)
  const etTime = new Date(now.getTime() + etOffset * 60 * 60 * 1000);
  return etTime.toLocaleString('en-US', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: 'numeric',
    minute: '2-digit',
    hour12: true
  });
}

/**
 * Ensure memory directory exists
 */
async function ensureMemoryDir() {
  try {
    await fs.mkdir(MEMORY_DIR, { recursive: true });
  } catch (err) {
    console.error(`Failed to create memory directory: ${err}`);
  }
}

/**
 * Click on the correct newsletter tab
 */
async function selectNewsletterTab(page, type) {
  const tabMap = {
    'morning': 'Morning',
    'noon': 'Noon',
    'evening': 'Evening',
    'saturday': 'Saturday',
    'sunday': 'Sunday'
  };

  const tabName = tabMap[type];
  if (!tabName) {
    throw new Error(`Invalid newsletter type: ${type}. Valid types: ${VALID_TYPES.join(', ')}`);
  }

  console.log(`Selecting ${tabName} tab...`);

  // Click on the tab
  await page.locator(`.tab:has-text("${tabName}")`).click();

  // Wait for the content to load after switching tabs
  await page.waitForTimeout(2000);

  console.log(`${tabName} tab selected`);
}

/**
 * Scrape AgResource newsletter
 * @param {string} type - Newsletter type: morning, noon, evening, saturday, sunday
 */
async function scrapeNewsletter(type = 'morning') {
  console.log(`AgResource Newsletter Scraper - ${getCurrentTimestamp()}`);
  console.log(`Newsletter type: ${type}`);
  console.log('Starting browser...');

  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext();
  const page = await context.newPage();

  try {
    console.log(`Navigating to ${AGRESOURCE_URL}`);
    await page.goto(AGRESOURCE_URL, { waitUntil: 'networkidle', timeout: 30000 });

    // Wait for React app to fully load
    await page.waitForTimeout(5000);

    // Check if login page is present by looking for login form elements
    const hasLoginForm = await page.locator('input[type="email"], #email').count() > 0;
    const hasLoginButton = await page.locator('button[type="submit"], button:has-text("Log in")').count() > 0;

    const needsLogin = hasLoginForm && hasLoginButton;

    if (needsLogin) {
      console.log('Login required, submitting credentials...');

      // Find and fill email field
      try {
        const emailField = await page.locator('input[type="email"], input[name="email"], #email').first();
        await emailField.fill(AGRESOURCE_EMAIL);
        await page.waitForTimeout(500);

        // Find and fill password field
        const passwordField = await page.locator('input[type="password"], input[name="password"], #password').first();
        await passwordField.fill(AGRESOURCE_PASSWORD);
        await page.waitForTimeout(500);

        // Find and click login button
        const loginButton = await page.locator('button[type="submit"], button:has-text("Log in"), button:has-text("Sign in"), .login-button').first();
        await loginButton.click();
        console.log('Login submitted, waiting for dashboard...');

        // Wait for navigation to complete
        await page.waitForLoadState('networkidle', { timeout: 10000 });
        await page.waitForTimeout(3000);
      } catch (err) {
        console.log(`Login attempt had issues: ${err.message}`);
      }
    } else {
      console.log('Already logged in or login not required');
    }

    // Select the correct newsletter tab
    await selectNewsletterTab(page, type);

    // Click on the most recent newsletter to open it
    console.log('Clicking on most recent newsletter...');
    try {
      // Wait for the newsletter list to load
      await page.waitForSelector('.reports.mostRecent, .reports', { timeout: 10000 });

      // Check if we're on the list view (has multiple reports) or already on detail view
      const reportCount = await page.locator('.reports').count();

      if (reportCount > 1) {
        // We're on the list view - click the first (most recent) newsletter
        console.log(`Found ${reportCount} reports, clicking most recent...`);
        await page.locator('.reports.mostRecent').first().click();
        // Wait for the detail view to load
        await page.waitForTimeout(3000);
      } else {
        console.log('Already on detail view or only one report found');
      }
    } catch (err) {
      console.log(`Could not click newsletter: ${err.message}, continuing with current view`);
    }

    // Get page content
    console.log('Extracting newsletter content...');
    const htmlContent = await page.content();
    const textContent = await page.textContent('body');

    // Take screenshot for reference
    const dateStr = new Date().toISOString().split('T')[0];
    const screenshotPath = path.join(MEMORY_DIR, `${dateStr}-screenshot.png`);
    await page.screenshot({ path: screenshotPath, fullPage: true });
    console.log(`Screenshot saved to ${screenshotPath}`);

    // Parse newsletter content
    const newsletter = parseNewsletterContent(textContent, htmlContent);

    await browser.close();
    return newsletter;

  } catch (err) {
    console.error(`Error during scraping: ${err}`);
    await browser.close();
    return getErrorResult(err.message);
  }
}

/**
 * Parse newsletter content from page text/HTML
 */
function parseNewsletterContent(text, html) {
  const textLower = text.toLowerCase();

  // Extract Farm Marketing Advice section (contains commodity-specific advice)
  const farmMarketingAdvice = extractFarmMarketingAdvice(text);

  // Extract CBOT Grain Prices section
  const grainPrices = extractGrainPrices(text);

  // Extract Speculative/Fund Positioning section (CFTC CoT report)
  const speculativePositioning = extractSpeculativePositioning(text);

  // Extract weather information
  const weather = extractWeatherSection(text);

  // Extract news items
  const newsItems = extractNewsItems(text);

  return {
    timestamp: getCurrentTimestamp(),
    title: 'AgResource Daily Newsletter',
    summary: generateSummary(newsItems, weather),
    corn_advice: farmMarketingAdvice.corn || grainPrices,
    soybean_advice: farmMarketingAdvice.soybeans || grainPrices,
    positions: grainPrices,
    speculative_positioning: speculativePositioning, // NEW: Fund/speculative positioning
    key_news: newsItems,
    weather_info: weather,
    full_content: text.substring(0, 15000), // Increased for more complete content
    html_content: html.substring(0, 5000)
  };
}

/**
 * Extract Farm Marketing Advice section - contains specific sales advice by commodity
 */
function extractFarmMarketingAdvice(text) {
  const advice = {
    wheat: '',
    corn: '',
    soybeans: ''
  };

  // Look for "AgResource Farm Marketing Advice" section
  // Format: "AgResource Farm Marketing Advice for Friday: 1/ Wheat Producers: Sell..."
  // The text may be all on one line, so we need to handle that
  const marketingAdviceRegex = /AgResource Farm Marketing Advice[^:]*:\s*([\s\S]*?)(?=\n\s*AgResource|\s+CBOT|\nParís|$)/i;
  const marketingMatch = text.match(marketingAdviceRegex);

  if (marketingMatch) {
    let marketingText = marketingMatch[1];

    // Extract individual commodity advice (format: "1/ Wheat Producers: ...")
    // Wheat advice
    const wheatMatch = marketingText.match(/\/?\s*\d*\/?\s*Wheat[^:]*:\s*([^\n]*?(?=\n\/|\n\s*\d|AgResource|CBOT|$))/i);
    if (wheatMatch) {
      advice.wheat = wheatMatch[1].trim();
    }

    // Corn advice
    const cornMatch = marketingText.match(/\/?\s*\d*\/?\s*Corn[^:]*:\s*([^\n]*?(?=\n\/|\n\s*\d|AgResource|CBOT|$))/i);
    if (cornMatch) {
      advice.corn = cornMatch[1].trim();
    }

    // Soybean advice
    const soyMatch = marketingText.match(/\/?\s*\d*\/?\s*Soybean[^:]*:\s*([^\n]*?(?=\n\/|\n\s*\d|AgResource|CBOT|$))/i);
    if (soyMatch) {
      advice.soybeans = soyMatch[1].trim();
    }

    // If we didn't get structured advice, try to get the whole section
    if (!advice.wheat && !advice.corn && !advice.soybeans) {
      advice.general = marketingText.trim().substring(0, 300);
    }
  }

  return advice;
}

/**
 * Extract CBOT Grain Prices section
 */
function extractGrainPrices(text) {
  // Look for CBOT Grain Prices section - extract the price data
  // Handle "CBOT Grain Prices as of 6:30 AM CT: March soybeans..."
  // Use negative lookbehind or split differently
  const lines = text.split('\n');
  for (const line of lines) {
    if (line.includes('CBOT Grain Prices')) {
      // Extract the whole price line
      const pricesMatch = line.match(/CBOT Grain Prices.*/);
      if (pricesMatch) {
        return pricesMatch[0];
      }
    }
  }

  return '';
}

/**
 * Extract Weather section - focuses on South American weather
 */
function extractWeatherSection(text) {
  // Look for South American Weather Headlines section
  const weatherRegex = /South American Weather[^:]*:(.*?)(?=\n\n|AgResource|AgResource|$)/is;
  const match = text.match(weatherRegex);

  if (match) {
    return match[1].trim().substring(0, 800);
  }

  // Fallback to any weather section
  const fallbackRegex = /Weather[^:]*:(.*?)(?=\n\n|AgResource|$)/is;
  const fallbackMatch = text.match(fallbackRegex);

  if (fallbackMatch) {
    return fallbackMatch[1].trim().substring(0, 800);
  }

  return '';
}

/**
 * Extract Speculative/Fund Positioning section (CFTC CoT report data)
 * This contains fund/speculator positions that may be relevant for trading
 */
function extractSpeculativePositioning(text) {
  const positioning = {
    summary: '',
    corn: '',
    soybeans: '',
    wheat: '',
    funds_net_short: '',
    index_fund_rebalance: ''
  };

  // Look for CFTC CoT report section
  const cotRegex = /CFTC[^:]*?:[\s\S]*?(?=South American|París|Malaysian|$)/i;
  const cotMatch = text.match(cotRegex);

  if (cotMatch) {
    const cotText = cotMatch[0];

    // Extract overall summary
    const summaryMatch = cotText.match(/The report showed[^\.]*\./i);
    if (summaryMatch) {
      positioning.summary = summaryMatch[0].trim();
    }

    // Extract corn positioning
    const cornMatch = cotText.match(/corn[^:]*?:[^\.]*?\.(?:\s[^\.]*?\.|)/i);
    if (cornMatch) {
      positioning.corn = cornMatch[0].trim();
    }

    // Extract soybean positioning
    const soyMatch = cotText.match(/soybean[^:]*?:[^\.]*?\.(?:\s[^\.]*?\.|)/i);
    if (soyMatch) {
      positioning.soybeans = soyMatch[0].trim();
    }

    // Extract wheat positioning (Chicago, MN, KC)
    const wheatMatch = cotText.match(/wheat[^:]*?:[^\.]*?\.(?:\s[^\.]*?\.|)/i);
    if (wheatMatch) {
      positioning.wheat = wheatMatch[0].trim();
    }

    // Check if funds are net short
    const netShortMatch = cotText.match(/Funds were net short[^\.]*\./i);
    if (netShortMatch) {
      positioning.funds_net_short = netShortMatch[0].trim();
    }
  }

  // Look for index fund rebalance information (even if no CFTC data)
  const rebalanceRegex = /Index Fund rebalance[^\.]*\./i;
  const rebalanceMatch = text.match(rebalanceRegex);
  if (rebalanceMatch) {
    positioning.index_fund_rebalance = rebalanceMatch[0].trim();
  }

  // Look for fund selling/buying activity
  const fundActivityRegex = /fund (?:selling|buying|short covering|liquidation)[^\.]*\./gi;
  const fundActivityMatches = text.match(fundActivityRegex);
  if (fundActivityMatches && fundActivityMatches.length > 0) {
    positioning.fund_activity = fundActivityMatches.join('; ').trim();
  }

  // Return empty string if no data found at all
  const hasAnyData = positioning.summary || positioning.corn || positioning.soybeans ||
                      positioning.wheat || positioning.funds_net_short ||
                      positioning.index_fund_rebalance || positioning.fund_activity;

  if (!hasAnyData) {
    return '';
  }

  return positioning;
}

/**
 * Extract news items looking for bullet points or numbered lists
 */
function extractNewsItems(text) {
  const items = [];

  // Look for bullet patterns
  const patterns = [
    /[•\-\*]\s+([^.!?]+[.!?])/gi,
    /\d+\.\s+([^.!?]+[.!?])/gi,
  ];

  for (const pattern of patterns) {
    let match;
    while ((match = pattern.exec(text)) !== null && items.length < 5) {
      items.push(match[1].trim());
    }
  }

  // Filter to grain-relevant items
  const grainKeywords = ['corn', 'soy', 'wheat', 'grain', 'market', 'price', 'demand',
                         'export', 'weather', 'yield', 'crop', 'harvest', 'planting', 'production'];

  const filteredItems = items
    .filter(item => grainKeywords.some(kw => item.toLowerCase().includes(kw)))
    .map(item => item.substring(0, 200)) // Limit length
    .slice(0, 10); // Return max 10 items

  return filteredItems;
}

/**
 * Generate a brief summary from news and weather
 */
function generateSummary(newsItems, weather) {
  if (!newsItems.length && !weather) {
    return 'No significant updates available.';
  }

  const summaryParts = [];

  if (newsItems.length) {
    summaryParts.push(`Key updates include: ${newsItems[0].substring(0, 100)}...`);
  }

  if (weather) {
    summaryParts.push(`Weather conditions: ${weather.substring(0, 100)}...`);
  }

  return summaryParts.join(' ');
}

/**
 * Return error result
 */
function getErrorResult(message) {
  return {
    timestamp: getCurrentTimestamp(),
    title: 'AgResource Daily Newsletter',
    summary: `Error: ${message}`,
    corn_advice: '',
    soybean_advice: '',
    positions: '',
    key_news: [],
    weather_info: '',
    full_content: `Scraping failed: ${message}`,
    error: true
  };
}

/**
 * Save newsletter summary to markdown file
 */
async function saveSummary(newsletterData, type = 'morning') {
  const dateStr = new Date().toISOString().split('T')[0];
  const timeSuffix = type !== 'morning' ? `-${type}` : '';
  const outputFile = path.join(MEMORY_DIR, `${dateStr}${timeSuffix}.md`);

  let summaryContent = `# AgResource Newsletter - ${newsletterData.timestamp}

## Quick Summary
${newsletterData.summary || 'No summary available'}

## Key Newsworthy Items
${newsletterData.key_news.length > 0
  ? newsletterData.key_news.map(item => `- ${item}`).join('\n')
  : '- No key news items'}

## Sales Advice Status
- Corn: ${newsletterData.corn_advice || 'No specific advice'}
- Soybeans: ${newsletterData.soybean_advice || 'No specific advice'}

## Current Positions
${newsletterData.positions || 'No positioning info available'}
`;

  // Add speculative/fund positioning section if available
  if (newsletterData.speculative_positioning) {
    const spec = newsletterData.speculative_positioning;
    summaryContent += `
## Speculative/Fund Positioning (CFTC CoT Report)
`;
    if (spec.summary) {
      summaryContent += `- ${spec.summary}\n`;
    }
    if (spec.index_fund_rebalance) {
      summaryContent += `- ${spec.index_fund_rebalance}\n`;
    }
    if (spec.fund_activity) {
      summaryContent += `- Fund Activity: ${spec.fund_activity}\n`;
    }
    if (spec.corn) {
      summaryContent += `- Corn: ${spec.corn}\n`;
    }
    if (spec.soybeans) {
      summaryContent += `- Soybeans: ${spec.soybeans}\n`;
    }
    if (spec.wheat) {
      summaryContent += `- Wheat: ${spec.wheat}\n`;
    }
    if (spec.funds_net_short) {
      summaryContent += `- ${spec.funds_net_short}\n`;
    }
    summaryContent += `\n`;
  }

  summaryContent += `## Weather
${newsletterData.weather_info || 'No weather info available'}

## Full Content
${newsletterData.full_content?.substring(0, 2000) || 'Full content not available'}
`;

  await fs.writeFile(outputFile, summaryContent, 'utf-8');
  return outputFile;
}

/**
 * Update sentiment history JSON file
 */
async function updateSentimentHistory(sentimentData) {
  const sentimentFile = path.join(MEMORY_DIR, 'sentiment_history.json');

  let data;
  try {
    const existing = await fs.readFile(sentimentFile, 'utf-8');
    data = JSON.parse(existing);
  } catch (err) {
    data = { last_updated: null, sentiment_history: [] };
  }

  // Add new sentiment entry
  data.last_updated = new Date().toISOString();
  data.sentiment_history.push(sentimentData);

  // Keep only last 20 entries
  if (data.sentiment_history.length > 20) {
    data.sentiment_history = data.sentiment_history.slice(-20);
  }

  await fs.writeFile(sentimentFile, JSON.stringify(data, null, 2));
  return data;
}

/**
 * Run sentiment analysis on newsletter content
 * Focused on PRICE IMPACT
 */
function analyzeSentiment(text) {
  const textLower = text.toLowerCase();

  // BULLISH = Prices expected to go UP
  const bullishKeywords = [
    // Direct price signals
    'prices advancing', 'prices rally', 'price strength', 'higher prices',
    'support', 'rally', 'gains', 'upward trend', 'strength', 'bullish',

    // Demand signals (more demand = higher prices)
    'demand strong', 'export demand rising', 'strong demand', 'demand solid',
    'china buying', 'china purchases', 'china advancing', 'chinese imports',
    'record demand', 'export sales', 'new sales', 'flash sales',

    // Supply constraints (less supply = higher prices)
    'production cuts', 'production issues', 'supply concerns',
    'tight supplies', 'tight stocks', 'stock drawdown', 'inventory tight',

    // Weather stress on crops (less yield = higher prices)
    'drought', 'drought stress', 'heat stress', 'excessive heat',
    'dry conditions', 'moisture stress', 'weather concerns',
    'weather damage', 'crop stress', 'yield pressure', 'yield concerns',

    // Geopolitical/Supply chain
    'tariff threats', 'supply disruptions', 'logistics issues',

    // Index fund activity
    'index fund buying', 'fund buying', 'speculative buying',
  ];

  // BEARISH = Prices expected to go DOWN
  const bearishKeywords = [
    // Direct price signals
    'prices declining', 'price weakness', 'lower prices',
    'resistance', 'sell-off', 'losses', 'downward trend', 'weakness', 'bearish',

    // Demand weakness (less demand = lower prices)
    'weak demand', 'demand concerns', 'lackluster demand',
    'export concerns', 'export weakness', 'china auctioning', 'china selling',

    // Supply glut (more supply = lower prices)
    'record crop', 'record production', 'large crop', 'bumper crop',
    'production increasing', 'supply ample', 'supplies adequate',
    'stock buildup', 'inventory building', 'production on track for record',
    'harvest record', 'record.*crop', 'record.*production',

    // Favorable weather (more yield = lower prices)
    'favorable weather', 'ideal conditions', 'timely rains',
    'adequate moisture', 'beneficial rainfall', 'normal weather',
    'good growing conditions', 'improved weather', 'weather improving',
    'rain starting to fall', 'rains.*starting', 'rainfall.*slated',

    // Trade/tariff issues reducing exports
    'tariff concerns', 'trade uncertainty', 'trade barriers',
    'export competition', 'south america', 'brazil', 'argentina production',

    // Index fund activity
    'index fund selling', 'fund selling', 'speculative selling',
    'fund rebalance', 'index fund rebalance',
  ];

  // Weather that's positive for crops (BEARISH for prices)
  const weatherPositiveForCrops = [
    'favorable', 'beneficial', 'improving', 'adequate moisture',
    'timely rains', 'ideal conditions', 'normal', 'good weather'
  ];

  // Weather that's negative for crops (BULLISH for prices)
  const weatherNegativeForCrops = [
    'drought', 'excessive', 'flooding', 'heat stress',
    'dry conditions', 'moisture stress', 'weather concerns',
    'hot and dry', 'below normal moisture', 'stress'
  ];

  // Detect explicit bias statements from AgResource (AUTHORITATIVE)
  // These should dominate sentiment determination over simple keyword counting
  const explicitBiasKeywords = {
    bullish: [
      // Direct bias statements
      'bullish bias', 'bullish bias maintained', 'bullish outlook',
      'favorable bias', 'positive bias',

      // Hold/No sales = BULLISH (expecting higher prices)
      'no sales recommended', 'not advised', 'hold grain', 'hold old crop',
      'wait to sell', 'wait for higher prices', 'hold for better prices',

      // Expert buying recommendations (BULLISH for prices)
      'buyers should be aggressive', 'recommended to buy', 'advise buying',
      'increase sales', 'aggressive selling', 'make sales', 'new crop sales',
      'forward contracting', 'pricing opportunities'

      // Note: "sales" in AgResource context means farmers SELLING grain
      // When they recommend selling, it's because prices are HIGH (bullish)
      // When they say "catch up sales", it means sell NOW before prices drop (bearish)
      // When they say "catch up sales NOT advised", it means HOLD (bullish)
    ],
    bearish: [
      // Direct bias statements
      'bearish bias', 'bearish bias maintained', 'bearish outlook',
      'negative bias', 'unfavorable bias',

      // Expert selling urgency phrases (BEARISH - sell before prices drop further)
      'catch up sales', 'catch up', 'catch-up sales', 'catch-up',
      'prices are vulnerable', 'price weakness expected', 'downside risk',
      'selling pressure', 'prices to decline', 'lower prices expected',
      'price downside', 'technical weakness', 'fund selling pressure'
    ]
  };

  const explicitBullish = explicitBiasKeywords.bullish.filter(kw => textLower.includes(kw));
  const explicitBearish = explicitBiasKeywords.bearish.filter(kw => textLower.includes(kw));

  let marketMood;
  let biasSource;

  // HIGHEST PRIORITY: "Catch up sales" with negation is BULLISH (hold = prices rising)
  if ((textLower.includes('catch up') || textLower.includes('catch-up')) &&
      (textLower.includes('not advised') || textLower.includes('not recommended'))) {
    marketMood = 'bullish';
    biasSource = 'catch up sales not advised';
  }
  // "Catch up sales" WITHOUT negation is extremely bearish - sell before prices drop
  // This overrides ALL other signals as it's AgResource's strongest selling urgency
  else if (textLower.includes('catch up') || textLower.includes('catch-up')) {
    marketMood = 'bearish';
    biasSource = 'catch up sales';
  }
  // If explicit bias exists, it dominates
  else if (explicitBullish.length > 0 && explicitBearish.length === 0) {
    marketMood = 'bullish';
    biasSource = explicitBullish[0];
  } else if (explicitBearish.length > 0 && explicitBullish.length === 0) {
    marketMood = 'bearish';
    biasSource = explicitBearish[0];
  } else if (explicitBullish.length > 0 && explicitBearish.length > 0) {
    // Conflicting explicit statements - use last mentioned
    const lastBullish = Math.max(...explicitBullish.map(kw => textLower.indexOf(kw)));
    const lastBearish = Math.max(...explicitBearish.map(kw => textLower.indexOf(kw)));
    if (lastBearish > lastBullish) {
      marketMood = 'bearish';
      biasSource = explicitBearish[0];
    } else {
      marketMood = 'bullish';
      biasSource = explicitBullish[0];
    }
  } else {
    // No explicit bias - fall back to keyword counting
    const bullishCount = bullishKeywords.filter(kw => textLower.includes(kw)).length;
    const bearishCount = bearishKeywords.filter(kw => textLower.includes(kw)).length;

    if (bullishCount > bearishCount + 2) {
      marketMood = 'bullish';
      biasSource = 'keyword analysis';
    } else if (bearishCount > bullishCount + 1) {
      marketMood = 'bearish';
      biasSource = 'keyword analysis';
    } else {
      marketMood = 'neutral';
      biasSource = 'keyword analysis';
    }
  }

  // Detect weather impact on PRODUCTION (not prices)
  const weatherPos = weatherPositiveForCrops.filter(kw => textLower.includes(kw)).length;
  const weatherNeg = weatherNegativeForCrops.filter(kw => textLower.includes(kw)).length;

  let weatherImpact;
  if (weatherPos > weatherNeg) {
    weatherImpact = 'positive_for_crops';  // Good for crops = BEARISH for prices
  } else if (weatherNeg > weatherPos) {
    weatherImpact = 'negative_for_crops';  // Bad for crops = BULLISH for prices
  } else if (weatherPos > 0 || weatherNeg > 0) {
    weatherImpact = 'mixed';
  } else {
    weatherImpact = 'neutral';
  }

  // Detect production outlook (PRICE IMPACT inverted)
  // Optimistic production = more supply = BEARISH for prices
  const optimisticWords = ['optimistic', 'positive', 'improving', 'good'];
  const cautiousWords = ['cautious', 'concerns', 'uncertain', 'wait'];

  const optCount = optimisticWords.filter(w => textLower.includes(w)).length;
  const caCount = cautiousWords.filter(w => textLower.includes(w)).length;

  let productionOutlook;
  if (optCount > caCount) {
    productionOutlook = 'optimistic';  // More supply = BEARISH price implication
  } else if (caCount > optCount) {
    productionOutlook = 'cautious';  // Supply concerns = BULLISH price implication
  } else {
    productionOutlook = 'uncertain';
  }

  // Detect sales advice
  // IMPORTANT: In AgResource context, "no sales" or "hold" = BULLISH (expecting higher prices)
  // "Catch up sales" = BEARISH (sell before prices drop)
  // "Catch up sales NOT advised" = BULLISH (hold, prices going up)
  let salesAdvice;
  if (textLower.includes('catch up') && !textLower.includes('not advised') && !textLower.includes("not advised")) {
    salesAdvice = 'Catch up sales recommended';
  } else if (textLower.includes('no sales recommended') || textLower.includes('hold')) {
    salesAdvice = 'No sales recommended at this time';
  } else if (textLower.includes('buy') || textLower.includes('sell') || textLower.includes('recommend')) {
    salesAdvice = 'New sales advice detected';
  } else {
    salesAdvice = 'Position status unchanged';
  }

  // Extract key phrases (order by position in text, except explicit bias goes first)
  const keyPhrases = [];

  // Add explicit bias statement first if found
  if (explicitBullish.length > 0 || explicitBearish.length > 0) {
    const biasPhrases = explicitBullish.length > 0 ? explicitBullish : explicitBearish;
    for (const bp of biasPhrases) {
      if (!keyPhrases.includes(bp)) {
        keyPhrases.push(bp);
      }
    }
  }

  // Add other phrases, ordered by their position in text
  const phrasePositions = [];
  const allKeywords = [...bullishKeywords, ...bearishKeywords];
  for (const kw of allKeywords) {
    if (textLower.includes(kw) && !keyPhrases.includes(kw)) {  // Don't duplicate bias statements
      const pos = textLower.indexOf(kw);
      phrasePositions.push([pos, kw]);
    }
  }

  // Sort by position and extract phrases
  phrasePositions.sort((a, b) => a[0] - b[0]);
  for (const [pos, kw] of phrasePositions) {
    keyPhrases.push(kw);
  }

  // Determine confidence based on unique signals
  const uniqueBullish = new Set(bullishKeywords.filter(kw => textLower.includes(kw))).size;
  const uniqueBearish = new Set(bearishKeywords.filter(kw => textLower.includes(kw))).size;
  const uniqueWeather = new Set([...weatherPositiveForCrops, ...weatherNegativeForCrops]
    .filter(kw => textLower.includes(kw))).size;

  // Variables already declared at lines 451-452
  const uniqueProduction = new Set([...optimisticWords, ...cautiousWords]
    .filter(w => textLower.includes(w))).size;

  const totalUniqueSignals = uniqueBullish + uniqueBearish + uniqueWeather + uniqueProduction;
  let confidence;
  if (totalUniqueSignals >= 8) {
    confidence = 'high';
  } else if (totalUniqueSignals >= 5) {
    confidence = 'medium';
  } else {
    confidence = 'low';
  }

  return {
    market_mood: marketMood,
    weather_impact: weatherImpact,
    production_outlook: productionOutlook,
    sales_advice: salesAdvice,
    key_phrases: keyPhrases,
    confidence: confidence,
    bias_source: biasSource  // What determined the sentiment
  };
}

/**
 * Load sentiment history from file
 */
async function loadSentimentHistory() {
  try {
    const content = await fs.readFile(
      path.join(MEMORY_DIR, 'sentiment_history.json'),
      'utf8'
    );
    return JSON.parse(content);
  } catch (err) {
    return { sentiment_history: [] };
  }
}

/**
 * Save sentiment history to file
 */
async function saveSentimentHistory(data) {
  await fs.writeFile(
    path.join(MEMORY_DIR, 'sentiment_history.json'),
    JSON.stringify(data, null, 2),
    'utf8'
  );
}

/**
 * Generate daily sentiment summary
 */
function generateDailySummary(entries, date) {
  if (!entries || entries.length === 0) {
    return null;
  }

  // Aggregate sentiment data for the day
  const bullishCount = entries.filter(e => e.market_mood === 'bullish').length;
  const bearishCount = entries.filter(e => e.market_mood === 'bearish').length;
  const neutralCount = entries.filter(e => e.market_mood === 'neutral').length;

  const total = entries.length;
  const bullishPct = total > 0 ? Math.round((bullishCount / total) * 100) : 0;
  const bearishPct = total > 0 ? Math.round((bearishCount / total) * 100) : 0;
  const neutralPct = total > 0 ? Math.round((neutralCount / total) * 100) : 0;

  // Determine dominant mood
  let dominantMood = 'neutral';
  if (bullishCount > bearishCount && bullishCount > neutralCount) {
    dominantMood = 'bullish';
  } else if (bearishCount > bullishCount && bearishCount > neutralCount) {
    dominantMood = 'bearish';
  }

  // Get unique key phrases
  const allPhrases = entries.flatMap(e => e.key_phrases || []);
  const uniquePhrases = [...new Set(allPhrases)].slice(0, 10);

  // Check sales advice
  const salesAdviceEntries = entries.filter(e =>
    e.sales_advice && e.sales_advice.includes('New sales advice')
  );
  const hasNewSalesAdvice = salesAdviceEntries.length > 0;

  return {
    date: date,
    entry_count: total,
    dominant_mood: dominantMood,
    distribution: {
      bullish: bullishCount,
      bearish: bearishCount,
      neutral: neutralCount,
      bullish_pct: bullishPct,
      bearish_pct: bearishPct,
      neutral_pct: neutralPct
    },
    key_phrases: uniquePhrases,
    has_new_sales_advice: hasNewSalesAdvice,
    sales_advice_count: salesAdviceEntries.length
  };
}

/**
 * Generate weekly sentiment summary
 */
function generateWeeklySummary(entries, weekStart, weekEnd) {
  if (!entries || entries.length === 0) {
    return null;
  }

  const daily = {};
  entries.forEach(e => {
    const date = e.date;
    if (!daily[date]) {
      daily[date] = { bullish: 0, bearish: 0, neutral: 0, sales: 0 };
    }
    if (e.market_mood === 'bullish') daily[date].bullish++;
    if (e.market_mood === 'bearish') daily[date].bearish++;
    if (e.market_mood === 'neutral') daily[date].neutral++;
    if (e.sales_advice && e.sales_advice.includes('New sales advice')) {
      daily[date].sales++;
    }
  });

  // Calculate weekly totals
  let totalBullish = 0, totalBearish = 0, totalNeutral = 0, totalSales = 0;
  Object.values(daily).forEach(day => {
    totalBullish += day.bullish;
    totalBearish += day.bearish;
    totalNeutral += day.neutral;
    totalSales += day.sales;
  });

  const totalEntries = entries.length;
  const weeklyMood = totalBullish > totalBearish ? 'bullish' :
                     totalBearish > totalBullish ? 'bearish' : 'neutral';

  // Trend calculation
  const sortedDates = Object.keys(daily).sort();
  const firstHalf = sortedDates.slice(0, Math.ceil(sortedDates.length / 2));
  const secondHalf = sortedDates.slice(Math.ceil(sortedDates.length / 2));

  let firstHalfBullish = 0, firstHalfBearish = 0;
  let secondHalfBullish = 0, secondHalfBearish = 0;

  firstHalf.forEach(date => {
    firstHalfBullish += daily[date].bullish;
    firstHalfBearish += daily[date].bearish;
  });

  secondHalf.forEach(date => {
    secondHalfBullish += daily[date].bullish;
    secondHalfBearish += daily[date].bearish;
  });

  let trend = 'stable';
  if (secondHalfBullish > firstHalfBullish + 1) {
    trend = 'improving';
  } else if (secondHalfBearish > firstHalfBearish + 1) {
    trend = 'declining';
  }

  return {
    week_start: weekStart,
    week_end: weekEnd,
    entry_count: totalEntries,
    weekly_mood: weeklyMood,
    trend: trend,
    totals: {
      bullish: totalBullish,
      bearish: totalBearish,
      neutral: totalNeutral,
      new_sales_advice: totalSales
    },
    daily_breakdown: daily
  };
}

/**
 * Generate monthly sentiment summary
 */
function generateMonthlySummary(entries, year, month) {
  if (!entries || entries.length === 0) {
    return null;
  }

  // Aggregate by mood
  const bullishCount = entries.filter(e => e.market_mood === 'bullish').length;
  const bearishCount = entries.filter(e => e.market_mood === 'bearish').length;
  const neutralCount = entries.filter(e => e.market_mood === 'neutral').length;

  const total = entries.length;
  const monthlyMood = bullishCount > bearishCount ? 'bullish' :
                     bearishCount > bullishCount ? 'bearish' : 'neutral';

  // Sales advice count
  const salesAdviceCount = entries.filter(e =>
    e.sales_advice && e.sales_advice.includes('New sales advice')
  ).length;

  // Get all unique key phrases for the month
  const allPhrases = entries.flatMap(e => e.key_phrases || []);
  const phraseCounts = {};
  allPhrases.forEach(p => {
    phraseCounts[p] = (phraseCounts[p] || 0) + 1;
  });

  // Top phrases by frequency
  const topPhrases = Object.entries(phraseCounts)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 15)
    .map(([phrase, count]) => `${phrase} (${count})`);

  return {
    year: year,
    month: month,
    entry_count: total,
    monthly_mood: monthlyMood,
    sentiment_distribution: {
      bullish: bullishCount,
      bearish: bearishCount,
      neutral: neutralCount
    },
    new_sales_advice_count: salesAdviceCount,
    top_key_phrases: topPhrases
  };
}

/**
 * Update sentiment summaries (daily, weekly, monthly)
 */
async function updateSentimentSummaries() {
  const history = await loadSentimentHistory();
  const entries = history.sentiment_history || [];

  if (entries.length === 0) {
    console.log('No sentiment entries to summarize');
    return;
  }

  const today = new Date().toISOString().split('T')[0];
  const todayEntries = entries.filter(e => e.date === today);

  // Generate daily summary
  if (todayEntries.length > 0) {
    const dailySummary = generateDailySummary(todayEntries, today);
    if (dailySummary) {
      const dailyFile = path.join(MEMORY_DIR, `sentiment-daily-${today}.json`);
      await fs.writeFile(dailyFile, JSON.stringify(dailySummary, null, 2), 'utf8');
      console.log(`Daily sentiment summary saved to: ${dailyFile}`);
    }
  }

  // Generate weekly summary (last 7 days)
  const sevenDaysAgo = new Date();
  sevenDaysAgo.setDate(sevenDaysAgo.getDate() - 7);
  const weekStart = sevenDaysAgo.toISOString().split('T')[0];
  const weekEntries = entries.filter(e => e.date >= weekStart);

  if (weekEntries.length > 0) {
    const weeklySummary = generateWeeklySummary(weekEntries, weekStart, today);
    if (weeklySummary) {
      const weeklyFile = path.join(MEMORY_DIR, `sentiment-weekly-latest.json`);
      await fs.writeFile(weeklyFile, JSON.stringify(weeklySummary, null, 2), 'utf8');
      console.log(`Weekly sentiment summary saved to: ${weeklyFile}`);
    }
  }

  // Generate monthly summary (current month)
  const currentYear = new Date().getFullYear();
  const currentMonth = new Date().getMonth(); // 0-indexed
  const monthEntries = entries.filter(e => {
    const entryDate = new Date(e.date);
    return entryDate.getFullYear() === currentYear && entryDate.getMonth() === currentMonth;
  });

  if (monthEntries.length > 0) {
    const monthNames = ['January', 'February', 'March', 'April', 'May', 'June',
                        'July', 'August', 'September', 'October', 'November', 'December'];
    const monthlySummary = generateMonthlySummary(monthEntries, currentYear, currentMonth);
    if (monthlySummary) {
      const monthlyFile = path.join(MEMORY_DIR, `sentiment-monthly-${currentYear}-${currentMonth + 1}.json`);
      await fs.writeFile(monthlyFile, JSON.stringify(monthlySummary, null, 2), 'utf8');
      console.log(`Monthly sentiment summary saved to: ${monthlyFile}`);
    }
  }
}

/**
 * Main execution
 */
async function main() {
  try {
    // Parse command line arguments
    const params = parseArgs();
    const { type } = params;

    // Validate type
    if (!VALID_TYPES.includes(type)) {
      console.error(`Invalid type: ${type}. Valid types: ${VALID_TYPES.join(', ')}`);
      process.exit(1);
    }

    await ensureMemoryDir();

    // Scrape newsletter
    const newsletter = await scrapeNewsletter(type);

    // Save summary
    const summaryFile = await saveSummary(newsletter, type);
    console.log(`\nSaved summary to: ${summaryFile}`);

    // Analyze sentiment
    const sentiment = analyzeSentiment(newsletter.full_content || '');

    const sentimentData = {
      date: new Date().toISOString().split('T')[0],
      time: getCurrentTimestamp().split(' ').slice(-2).join(' '),
      trend_direction: 'stable',
      previous_mood: null,
      ...sentiment
    };

    await updateSentimentHistory(sentimentData);

    // Generate daily/weekly/monthly sentiment summaries
    await updateSentimentSummaries();

    const result = {
      summary_file: summaryFile,
      newsletter: newsletter,
      sentiment: sentimentData,
      alert_needed: sentimentData.sales_advice.includes('New sales advice') ||
                     sentimentData.sales_advice.includes('Catch up')
    };

    console.log('\nResult:', JSON.stringify(result, null, 2));
    return result;

  } catch (err) {
    console.error('Fatal error:', err);
    process.exit(1);
  }
}

// Run if called directly
if (require.main === module) {
  main().catch(console.error);
}

module.exports = { main, scrapeNewsletter, analyzeSentiment };
```

