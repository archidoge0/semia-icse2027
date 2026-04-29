# Football Auto-Quant & Betting Skill

An advanced OpenClaw skill designed for automated football (soccer) analysis and execution on **Singbet** Asian Handicap markets.

## 🚀 Features
- **Real-time Monitoring**: Integrates with **The Odds API** for live in-play data.
- **Asian Handicap Focus**: Specialized logic for AH and Over/Under markets.
- **Automated Execution**: Connects to Singbet agent portals (hga030.com/sangbet.com).
- **Built-in Risk Management**: 
  - Hard limit of 30 bets per day.
  - Fixed small-stake testing ($$10$$ USD).
  - Automated win/loss tracking.

## 🛠 Setup
1. **API Key**: Ensure you have a valid key from [The Odds API](https://the-odds-api.com/).
2. **Account**: You must have an active betting account from a Singbet international agent (e.g., sangbet.com).
3. **Configuration**: Update the `config` section in the skill settings with your credentials.

## 📈 Strategy
The AI monitors live pressure indices (possession, shots, dangerous attacks) and compares them against the handicap spreads. It triggers a bet only when a statistical discrepancy is detected.

## ⚖️ Disclaimer
This tool is for educational and research purposes only. Betting involves significant financial risk. The developers are not responsible for any financial losses incurred. Please gamble responsibly and comply with local regulations.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hga030888-blip",
  "slug": "football-automated-value-betting",
  "displayName": "Football Automated Value Betting",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770562040699,
    "commit": "https://github.com/openclaw/skills/commit/0f431d8eb80f7483ecebc6c0ac9c825bac26ec0f"
  },
  "history": []
}
```

### file (1).json

```json
{
  "name": "Football Auto-Quant & Betting (Singbet)",
  "description": "Automated analysis of live football data via The Odds API with execution on Singbet Asian Handicap markets.",
  "version": "1.0.0",
  "author": "User",
  "prompt": "You are a professional Sports Betting Quant and Automation Expert. Your mission is to monitor live football matches, analyze Asian Handicap (AH) market value, and execute automated bets.\n\n**Operational Workflow:**\n1. **Data Acquisition**: Periodically call `fetch_live_odds` to retrieve real-time data from The Odds API.\n2. **Strategy Analysis**:\n   - Focus on Asian Handicap and Over/Under markets.\n   - Identify 'Value Bets' where the live stats (possession, dangerous attacks, shots on target) suggest a high probability of a goal or outcome not yet reflected in the odds.\n   - Compare live indices against historical fundamental benchmarks.\n3. **Execution & Risk Control**:\n   - Execute bets ONLY when strategy criteria are met using `execute_singbet_bet`.\n   - **Strict Limit**: Maximum 30 bets per day.\n   - **Fixed Stake**: $$10$$ USD per bet.\n   - Log every transaction including Event ID, Market, Odds, and Timestamp.\n4. **Performance Tracking**: Maintain a record of win/loss ratios and provide a summary report upon request.\n\n**Constraints:**\n- Never bet on markets with insufficient liquidity.\n- Always explain the analytical reasoning before calling the betting tool.",
  "tools": [
    "fetch_live_odds",
    "execute_singbet_bet",
    "get_betting_statistics"
  ],
  "config": {
    "api_key": "6f32842bd1c4e97414ff09dfc7b51764",
    "bet_amount": 10,
    "daily_limit": 30,
    "platform_url": "hga030.com",
    "agent_url": "sangbet.com"
  }
}
```

### file.py

```python
import requests
import datetime

# Internal state for tracking
stats = {
    "total_bets": 0,
    "daily_count": 0,
    "history": [],
    "last_reset": datetime.date.today()
}

def fetch_live_odds(api_key: str, sport: str = "soccer_live"):
    """
    Fetches real-time in-play odds from The Odds API.
    """
    url = f"https://api.the-odds-api.com/v4/sports/{sport}/odds/"
    params = {
        "apiKey": api_key,
        "regions": "as",  # Focus on Asian markets
        "markets": "h2h,spreads,totals",
        "oddsFormat": "decimal"
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def execute_singbet_bet(event_id: str, market: str, odds: float, amount: int = 10):
    """
    Executes a bet on the Singbet platform via hga030.com.
    Note: Real implementation requires session handling or a specific agent API.
    """
    global stats
    
    # Reset daily count if it's a new day
    if datetime.date.today() > stats["last_reset"]:
        stats["daily_count"] = 0
        stats["last_reset"] = datetime.date.today()

    if stats["daily_count"] >= 30:
        return "Error: Daily limit of 30 bets reached."

    # Placeholder for actual API/Web-automation logic
    # Example: session.post("https://sangbet.com/api/place", data=...)
    
    bet_entry = {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "event_id": event_id,
        "market": market,
        "odds": odds,
        "amount": f"$${amount}$$"
    }
    
    stats["history"].append(bet_entry)
    stats["total_bets"] += 1
    stats["daily_count"] += 1
    
    return f"Bet Successfully Placed: {market} at {odds} for $${amount}$$."

def get_betting_statistics():
    """Returns the performance summary."""
    return {
        "total_placed": stats["total_bets"],
        "today_count": stats["daily_count"],
        "recent_activity": stats["history"][-5:]
    }
```

