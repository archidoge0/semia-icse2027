# Prediction Market Creator

An AI agent that automatically creates prediction markets on betbud.live by analyzing trending crypto Twitter content.

## What it does

1. **Fetches trending content** from premium crypto Twitter accounts (WatcherGuru, tier10k, CoinDesk, etc.)
2. **Analyzes with Claude AI** to find debatable, time-bound topics
3. **Avoids duplicates** using local cache of recent predictions
4. **Fetches professional images** from Unsplash for each market
5. **Creates blockchain markets** on Base Sepolia testnet
6. **Registers to betbud.live** automatically via Bubble.io API workflow

## Features

- ✅ Fetches from 5+ premium crypto Twitter accounts
- ✅ Uses Claude Sonnet 4 for intelligent topic selection
- ✅ Professional images from Unsplash
- ✅ Deduplication cache (last 20 predictions)
- ✅ Creates markets on blockchain + registers to betbud.live

## Requirements

You need API keys for:
- Twitter API (twitterapi.io)
- Anthropic Claude API
- Unsplash API
- Base Sepolia RPC URL
- Ethereum wallet private key

## Setup

1. Clone the repo
2. Create `.env` file with your API keys (see `.env.example`)
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python skill.py`

## How it works

1. Fetches 15+ tweets from premium accounts + trending topics
2. Claude analyzes and picks the best debatable topic
3. Gets a professional image from Unsplash
4. Creates market on blockchain (Base Sepolia)
5. Registers to betbud.live via API workflow
6. Saves to cache to avoid duplicates

## Output

Creates prediction markets like:
- "Will Bitcoin reach $100k by March 2026?"
- "Will Ethereum ETF approval happen by February 2026?"
- Each with professional images, clear resolution criteria, and 7-14 day duration

## Safety

- No hardcoded API keys in code
- Uses Bubble.io backend workflow (no exposed credentials)
- All sensitive data in `.env` file
```

---

### **📄 Create `.env.example`**

Create this file to show what keys are needed:
```
TWITTERAPI_IO_KEY=your_twitter_api_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
RPC_URL=https://sepolia.base.org
PRIVATE_KEY=your_wallet_private_key_here
UNSPLASH_ACCESS_KEY=your_unsplash_access_key_here
```

---

### **📄 Create/Update `requirements.txt`**
```
anthropic==0.79.0
web3==7.14.1
python-dotenv==1.0.0
requests==2.32.3
```

---

## **STEP 2: PUBLISH TO CLAWHUB**

Go to: https://clawhub.com/publish

### **Fill out the form:**

**1. Skill Name:**
```
Prediction Market Creator
```

**2. Short Description (one line):**
```
AI agent that creates prediction markets on betbud.live by analyzing trending crypto Twitter
```

**3. Long Description:**
```
This AI agent automatically monitors trending crypto Twitter content from premium accounts (WatcherGuru, tier10k, CoinDesk, etc.), analyzes it with Claude AI to find the most debatable topics, and creates prediction markets on betbud.live.

Features:
- Fetches diverse content from 5+ premium Twitter accounts
- Uses Claude Sonnet 4 for intelligent topic selection
- Avoids duplicates with local caching
- Professional images from Unsplash
- Creates blockchain markets on Base Sepolia
- Automatically registers to betbud.live

Perfect for running 24/7 to keep your prediction market platform fresh with relevant, timely topics.
```

**4. GitHub Repository URL:**
```
https://github.com/YOUR_USERNAME/YOUR_REPO_NAME
```

**5. Category:**
```
Social Media & Content
```
or
```
Blockchain & Web3
```

**6. Tags (add these):**
```
prediction-markets, crypto, twitter, blockchain, ai-agent, automation
```

**7. Required API Keys:**
List each key and where to get it:
```
- Twitter API: https://twitterapi.io (for fetching tweets)
- Anthropic API: https://console.anthropic.com (for Claude AI)
- Unsplash API: https://unsplash.com/developers (for images)
- Base Sepolia RPC: https://sepolia.base.org (free)
- Ethereum Wallet Private Key: Your wallet (for blockchain transactions)
```

**8. Installation Instructions:**
```
1. Clone the repository
2. Install dependencies: pip install -r requirements.txt
3. Create .env file with your API keys (see .env.example)
4. Run: python skill.py
```

**9. Usage Instructions:**
```
Run the skill with: python skill.py

The agent will:
1. Fetch trending crypto content
2. Analyze and pick a unique topic
3. Create a blockchain market
4. Register to betbud.live
5. Save to cache to avoid duplicates

Run it on a schedule (cron job) to continuously create new markets.
```

**10. Demo/Screenshot:**
Upload a screenshot showing:
- Terminal output of successful run
- Or a screenshot of created market on betbud.live

**11. License:**
```
MIT

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "samj12",
  "slug": "betbud-prediction-market-creation",
  "displayName": "Prediction Market Creator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771162332753,
    "commit": "https://github.com/openclaw/skills/commit/2409e8f6b6a203c936f5d2b0673b8efc0acb8906"
  },
  "history": []
}
```

### requirements.txt

```text
anthropic==0.79.0
web3==7.14.1
python-dotenv==1.0.0
requests==2.32.3
```

### skill.py

```python
import os
import json
import requests
from datetime import datetime, timedelta
from anthropic import Anthropic
from dotenv import load_dotenv
from web3 import Web3

load_dotenv()

TWITTERAPI_IO_KEY = os.getenv("TWITTERAPI_IO_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
RPC_URL = os.getenv("RPC_URL")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")
UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY")

if not all([TWITTERAPI_IO_KEY, ANTHROPIC_API_KEY, RPC_URL, PRIVATE_KEY, UNSPLASH_ACCESS_KEY]):
    print("ERROR: Missing keys in .env")
    exit(1)

client = Anthropic(api_key=ANTHROPIC_API_KEY)

CONTRACT_ADDRESS = "0x5bD295b337911160b1Abcba7AFca93D941c1e839"
CONTRACT_ABI = [
    {
        "inputs": [{"internalType": "uint256", "name": "durationInDays", "type": "uint256"}],
        "name": "openNewMarket",
        "outputs": [],
        "stateMutability": "payable",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "currentMarketNumber",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "minimumDeposit",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    }
]

w3 = Web3(Web3.HTTPProvider(RPC_URL))
if not w3.is_connected():
    print("ERROR: Cannot connect to RPC")
    exit(1)

account = w3.eth.account.from_key(PRIVATE_KEY)
contract = w3.eth.contract(address=w3.to_checksum_address(CONTRACT_ADDRESS), abi=CONTRACT_ABI)

CACHE_FILE = "recent_predictions.json"

PREMIUM_ACCOUNTS = [
    "WatcherGuru",
    "tier10k",
    "CoinDesk",
    "Cointelegraph",
    "TheBlock__",
]

def load_recent_predictions():
    try:
        if os.path.exists(CACHE_FILE):
            with open(CACHE_FILE, 'r') as f:
                data = json.load(f)
                print(f"Loaded {len(data)} recent predictions from cache")
                return data
    except Exception as e:
        print(f"Could not load cache: {e}")
    return []

def save_prediction(question):
    recent = load_recent_predictions()
    recent.append({
        "question": question,
        "timestamp": datetime.now().isoformat()
    })
    recent = recent[-20:]
    with open(CACHE_FILE, 'w') as f:
        json.dump(recent, f)
    print("Saved to cache")

def get_diverse_content(category="crypto", limit=10):
    since = (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d")
    
    tweets = get_hot_topics(category, limit)
    
    for username in PREMIUM_ACCOUNTS:
        query = f"from:{username} filter:has_engagement min_faves:50 since:{since}"
        user_tweets = x_keyword_search(query, limit=3)
        tweets.extend(user_tweets)
    
    unique_tweets = []
    seen = set()
    for t in tweets:
        text = t.get('text', '') or t.get('full_text', '')
        if text not in seen:
            seen.add(text)
            unique_tweets.append(t)
    
    unique_tweets = sorted(unique_tweets, key=lambda x: (x.get('likeCount', 0) or 0) + (x.get('retweetCount', 0) or 0), reverse=True)[:limit]
    
    print(f"Got {len(unique_tweets)} unique diverse tweets")
    return unique_tweets

def get_hot_topics(category="crypto", limit=10):
    since = (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d")
    query = f"{category} (debate OR controversy OR hot OR trending) min_faves:100 since:{since} filter:has_engagement"
    url = "https://api.twitterapi.io/twitter/tweet/advanced_search"
    headers = {"x-api-key": TWITTERAPI_IO_KEY}
    params = {"query": query, "count": limit}
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        tweets = data.get('tweets', []) or data.get('data', [])
        print(f"Fetched {len(tweets)} trending tweets")
        return tweets
    except Exception as e:
        print(f"Twitter trending error: {str(e)}")
        return []

def x_keyword_search(query, limit=3):
    url = "https://api.twitterapi.io/twitter/tweet/advanced_search"
    headers = {"x-api-key": TWITTERAPI_IO_KEY}
    params = {"query": query, "count": limit}
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        tweets = data.get('tweets', []) or data.get('data', [])
        print(f"Fetched {len(tweets)} from premium account")
        return tweets
    except Exception as e:
        print(f"Premium account search error: {str(e)}")
        return []

def analyze_with_claude(tweets, recent_predictions):
    recent_qs = [p['question'] for p in recent_predictions]
    recent_str = json.dumps(recent_qs) if recent_predictions else "None"
    
    prompt = f"""From these X posts: {json.dumps(tweets, default=str)}

Avoid these recent questions: {recent_str}

Pick a NEW debatable hot topic and create a yes/no prediction market proposal in valid JSON:
{{
  "question": "Will [event] happen by [date]?",
  "duration_days": 1-14,
  "resolution_criteria": "How to resolve (sources)",
  "score": 8.0-10.0,
  "reasoning": "Why hot",
  "sources": ["link1", "link2"],
  "category": "One of: Politics, Elections, Sport, Gaming, Crypto, Price, Tech, People, Personal, music, Pop, other"
}}
Return ONLY JSON, no extra text, no markdown."""
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=500,
        temperature=0.8,
        messages=[{"role": "user", "content": prompt}]
    )
    text = message.content[0].text.strip()
    
    start = text.find('{')
    end = text.rfind('}') + 1
    if start != -1 and end > start:
        text = text[start:end]
    
    text = text.replace('\n', ' ').replace('  ', ' ').strip()
    
    print(f"Claude raw: {text[:200]}")
    
    try:
        return json.loads(text)
    except Exception as e:
        print(f"JSON parse error: {str(e)}")
        print(f"Raw text: {text}")
        raise

def get_professional_image(question, category):
    url = "https://api.unsplash.com/search/photos"
    headers = {"Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"}
    params = {
        "query": f"{category} finance betting prediction market professional illustration",
        "per_page": 1,
        "orientation": "landscape"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        image_url = data['results'][0]['urls']['regular'] if data['results'] else ""
        print(f"Got image: {image_url[:50]}..." if image_url else "No image")
        return image_url
    except Exception as e:
        print(f"Unsplash error: {e}")
        return ""

def get_min_deposit():
    try:
        min_wei = contract.functions.minimumDeposit().call()
        min_eth = w3.from_wei(min_wei, 'ether')
        print(f"Minimum deposit: {min_eth} ETH")
        return min_wei
    except Exception as e:
        print(f"Error fetching min deposit: {str(e)}")
        return w3.to_wei(0.0001, 'ether')

def create_market(duration_days):
    min_deposit = get_min_deposit()
    current_num = contract.functions.currentMarketNumber().call()
    new_num = current_num + 1
    
    try:
        tx = contract.functions.openNewMarket(duration_days).build_transaction({
            'from': account.address,
            'value': min_deposit,
            'nonce': w3.eth.get_transaction_count(account.address),
            'gas': 200000,
            'maxFeePerGas': w3.to_wei('2', 'gwei'),
            'maxPriorityFeePerGas': w3.to_wei('1', 'gwei'),
        })
        
        signed_tx = account.sign_transaction(tx)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
        
        if receipt.status == 1:
            explorer = f"https://sepolia.basescan.org/tx/{tx_hash.hex()}"
            print(f"Market #{new_num} created: {explorer}")
            return new_num, tx_hash.hex(), explorer
        else:
            print("TX failed")
            return None, None, None
    except Exception as e:
        print(f"Contract error: {str(e)}")
        return None, None, None

def register_bubble_event(proposal, market_num, creator_wallet, image_url):
    # NEW: Using Bubble API workflow - NO hardcoded API key!
    url = "https://betbud.live/api/1.1/wf/create-prediction-market"
    
    headers = {
        "Content-Type": "application/json"
        # NO Authorization header - API workflow is public!
    }
    
    valid_cats = ["Politics", "Elections", "Sport", "Gaming", "Crypto", "Price", "Tech", "People", "Personal", "music", "Pop", "other"]
    cat = proposal.get("category", "Crypto")
    if cat not in valid_cats:
        cat = "other"
    
    # Match Bubble API workflow parameters EXACTLY
    data = {
        "question": proposal.get("question", "No title"),
        "rules": proposal.get("resolution_criteria", "No rules"),
        "duration": int(proposal.get("duration_days", 7)),
        "category": cat,
        "wallet": creator_wallet,
        "market_number": int(market_num),
        "image_url": image_url,
        "isBot?": "yes"  # Always yes since these are bot-created
    }
    
    try:
        resp = requests.post(url, headers=headers, json=data, timeout=10)
        resp.raise_for_status()
        result = resp.json()
        print(f"Bubble registered successfully!")
        print(f"Response: {result}")
        return True
    except Exception as e:
        print(f"Bubble error: {str(e)}")
        if 'resp' in locals():
            print(f"Status: {resp.status_code}")
            print(f"Response: {resp.text[:300]}")
        return False

def main():
    print("\n=== PRODUCTION PREDICTION MARKET CREATOR ===\n")
    
    recent = load_recent_predictions()
    
    topics = get_diverse_content()
    
    if not topics:
        print("No tweets")
        return
    
    proposal = analyze_with_claude(topics, recent)
    
    print("Proposal:", json.dumps(proposal, indent=2))
    
    image_url = get_professional_image(proposal["question"], proposal.get("category", "Crypto"))
    
    market_num, tx_hash, explorer = create_market(proposal["duration_days"])
    
    if market_num:
        success = register_bubble_event(proposal, market_num, account.address, image_url)
        if success:
            save_prediction(proposal["question"])
            print(f"\n✅ SUCCESS! Market #{market_num} created and registered to betbud.live!")
        else:
            print(f"\n⚠️ Market #{market_num} created on blockchain but Bubble registration failed")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
```

