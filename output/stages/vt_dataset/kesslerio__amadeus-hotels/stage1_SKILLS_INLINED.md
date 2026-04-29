---
name: amadeus-hotels
description: Search hotel prices and availability via Amadeus API. Find vacation hotels by city, coordinates, or amenities. Compare prices, view ratings, get offer details. Track prices with alerts. Use when user asks to "find hotels", "search hotels in [city]", "hotel prices", "vacation accommodation", "hotel deals", "track hotel price".
homepage: https://github.com/kesslerio/amadeus-hotels-clawhub-skill
metadata:
  {
    "openclaw":
      {
        "emoji": "🏨",
        "requires":
          {
            "bins": ["python3"],
            "env": ["AMADEUS_API_KEY", "AMADEUS_API_SECRET"],
          },
        "primaryEnv": "AMADEUS_API_KEY",
        "install":
          [
            {
              "id": "pip-requests",
              "kind": "pip",
              "packages": ["requests"],
              "label": "Install requests (pip)",
            },
          ],
      },
  }
---

# Amadeus Hotels Skill 🏨

Search hotel prices, availability, and ratings via the Amadeus Self-Service API. Perfect for vacation planning and deal hunting.

## Setup

1. **Get API credentials** at https://developers.amadeus.com/self-service
   - Create account → My Apps → Create new app
   - Copy API Key and API Secret

2. **Set environment variables:**
```bash
export AMADEUS_API_KEY="your-api-key"
export AMADEUS_API_SECRET="your-api-secret"
export AMADEUS_ENV="test"  # or "production" for real bookings
```

3. **Install dependency:**
```bash
pip install requests
```

**Free tier:** ~2,000 requests/month in test, pay-per-use after in production.

## Quick Reference

| Task | Script | Example |
|------|--------|---------|
| Search by city | `scripts/search.py` | `--city PAR --checkin 2026-03-15 --checkout 2026-03-20` |
| Get offers | `scripts/offers.py` | `--hotels HTPAR123,HTPAR456 --adults 2` |
| Offer details | `scripts/details.py` | `--offer-id ABC123` |
| Track price | `scripts/track.py` | `--add --hotel HTPAR123 --target 150` |
| Check tracked | `scripts/track.py` | `--check` |

## Capabilities

### 1. Hotel Search

Find hotels by city code (IATA) or coordinates:

```bash
# By city
python3 <skill>/scripts/search.py --city PAR --checkin 2026-03-15 --checkout 2026-03-20

# By coordinates (near a landmark)
python3 <skill>/scripts/search.py --lat 48.8584 --lon 2.2945 --radius 5 --checkin 2026-03-15 --checkout 2026-03-20

# With filters
python3 <skill>/scripts/search.py --city NYC --amenities WIFI,POOL,SPA --ratings 4,5
```

**Common city codes:** PAR (Paris), NYC (New York), TYO (Tokyo), BCN (Barcelona), LON (London), LAX (Los Angeles), SFO (San Francisco)

### 2. Get Pricing & Availability

Once you have hotel IDs from search:

```bash
python3 <skill>/scripts/offers.py \
  --hotels HTPAR001,HTPAR002 \
  --checkin 2026-03-15 \
  --checkout 2026-03-20 \
  --adults 2 \
  --rooms 1
```

Returns: Room types, prices, cancellation policies, board types.

### 3. Offer Details

Get full details for a specific offer before booking:

```bash
python3 <skill>/scripts/details.py --offer-id <offer-id-from-search>
```

Returns: Detailed room info, full cancellation policy, payment terms, hotel contact.

### 4. Hotel Ratings & Sentiment

Get aggregated review sentiment:

```bash
python3 <skill>/scripts/details.py --hotel-id HTPAR001 --ratings
```

Returns: Overall score (0-100), category scores (Staff, Location, WiFi, Cleanliness, etc.)

### 5. Price Tracking

Track hotels and get alerts when prices drop:

```bash
# Add hotel to tracking
python3 <skill>/scripts/track.py --add \
  --hotel HTPAR001 \
  --checkin 2026-03-15 \
  --checkout 2026-03-20 \
  --adults 2 \
  --target 150  # Alert if price drops below $150/night

# Check all tracked hotels (run via cron)
python3 <skill>/scripts/track.py --check

# List tracked hotels
python3 <skill>/scripts/track.py --list

# Remove from tracking
python3 <skill>/scripts/track.py --remove --hotel HTPAR001
```

### Cron Setup for Price Alerts

Add to OpenClaw cron for automatic price monitoring:

```yaml
# Check hotel prices twice daily
- schedule: "0 9,18 * * *"
  task: "Run hotel price tracker and alert on drops"
  command: "python3 <skill>/scripts/track.py --check"
```

When prices drop below target, the script outputs alert text. Configure your notification channel in the cron task.

## Output Formatting

Scripts output JSON by default. Add `--format human` for readable output:

```bash
python3 <skill>/scripts/search.py --city PAR --format human
```

Human format example:
```
🏨 Hotel & Spa Paris Marais ★★★★
   📍 15 Rue du Temple, Paris
   💰 €189/night (was €220)
   ✨ WIFI, SPA, RESTAURANT
   📊 Rating: 87/100 (Staff: 92, Location: 95)
```

## Amenity Codes

Common filters for `--amenities`:

| Code | Meaning |
|------|---------|
| WIFI | Free WiFi |
| POOL | Swimming pool |
| SPA | Spa/wellness |
| GYM | Fitness center |
| RESTAURANT | On-site restaurant |
| PARKING | Parking available |
| PETS_ALLOWED | Pet-friendly |
| AIR_CONDITIONING | A/C |
| KITCHEN | Kitchen/kitchenette |

Full list in `references/amenities.md`.

## ⚠️ Important: Pricing Disclaimer

**Amadeus API prices are NOT retail prices.** The API returns negotiated, net, or wholesale rates — not the public prices you see on Booking.com, Expedia, or hotel websites.

Key differences:
- **Net vs Retail:** API returns "net rates" (raw cost), not marked-up retail prices
- **B2B Pricing:** Designed for travel agencies/developers to add their own markup
- **Negotiated Rates:** May include corporate or consortia rates unavailable to consumers
- **Tax Breakdown:** Prices often show base + taxes separately

**Use these prices for comparison and tracking trends**, not as exact retail quotes. Actual booking prices on consumer sites will differ.

## Limitations & Notes

- **Test environment:** Limited/cached data, not real-time. Good for development.
- **Production:** Real prices but requires "Move to Production" in Amadeus dashboard.
- **No direct booking:** API returns offer details; actual booking requires payment handling (PCI compliance).
- **Rate limits:** 10 TPS (test), 40 TPS (production). Scripts include backoff.
- **Data freshness:** Prices change frequently. Always re-check before booking elsewhere.
- **Not retail prices:** See pricing disclaimer above.

## Error Handling

| Error | Meaning | Action |
|-------|---------|--------|
| 401 | Auth failed | Check API key/secret |
| 429 | Rate limited | Wait and retry (auto-handled) |
| 400 | Bad request | Check parameters (dates, codes) |
| No results | No availability | Try different dates or expand search |

## References

- `references/amenities.md` — Full amenity code list
- https://developers.amadeus.com/self-service/apis-docs — Official API docs

## [Additional Markdown]

### README.md

# Amadeus Hotels Skill 🏨

An OpenClaw skill for searching hotel prices and availability via the Amadeus Self-Service API. Perfect for vacation planning and deal hunting.

## Features

- **Hotel Search**: Find hotels by city code or coordinates
- **Pricing**: Get room rates and availability
- **Details**: Full offer info, cancellation policies, ratings
- **Price Tracking**: Monitor hotels and alert on price drops

## Installation

### For OpenClaw

Clone to your skills directory:

```bash
git clone https://github.com/kesslerio/amadeus-hotels-clawhub-skill.git ~/.openclaw/skills/amadeus-hotels
```

Or add to your workspace's `skills/` folder.

### Dependencies

```bash
pip install requests
```

### Amadeus API Setup

1. Create account at https://developers.amadeus.com/self-service
2. Create a new app to get API credentials
3. Set environment variables:

```bash
export AMADEUS_API_KEY="your-api-key"
export AMADEUS_API_SECRET="your-api-secret"
export AMADEUS_ENV="test"  # or "production"
```

## Usage

### Search Hotels

```bash
# By city
python3 scripts/search.py --city PAR --format human

# By coordinates
python3 scripts/search.py --lat 48.8584 --lon 2.2945 --radius 5 --format human

# With filters
python3 scripts/search.py --city NYC --amenities WIFI,POOL --ratings 4,5
```

### Get Pricing

```bash
python3 scripts/offers.py \
  --hotels HTPAR001,HTPAR002 \
  --checkin 2026-03-15 \
  --checkout 2026-03-20 \
  --adults 2 \
  --format human
```

### Track Prices

```bash
# Add to tracking
python3 scripts/track.py --add \
  --hotel HTPAR001 \
  --checkin 2026-03-15 \
  --checkout 2026-03-20 \
  --target 150

# Check all tracked (for cron)
python3 scripts/track.py --check

# List tracked
python3 scripts/track.py --list
```

## Free Tier

- ~2,000 requests/month in test environment
- Pay-per-use in production after quota

## License

MIT

## Links

- [Amadeus Self-Service APIs](https://developers.amadeus.com/self-service)
- [OpenClaw](https://openclaw.ai)
- [ClawdHub](https://clawhub.com)

### references/amenities.md

# Amadeus Hotel Amenity Codes

Use these codes with `--amenities` filter in search.

## Room Amenities

| Code | Description |
|------|-------------|
| AIR_CONDITIONING | Air conditioning |
| BABY_SITTING | Babysitting service |
| BUSINESS_CENTER | Business center |
| DISABLED_FACILITIES | Disabled facilities |
| CASINO | Casino |
| CONFERENCE_ROOM | Conference room |
| DIRECT_DIAL_TELEPHONE | Direct dial telephone |
| DRIVING_RANGE | Driving range |
| DRY_CLEANING | Dry cleaning service |
| ELEVATOR | Elevator |
| EXCHANGE_FACILITY | Currency exchange |
| EXECUTIVE_FLOOR | Executive floor |
| FREE_LOCAL_CALLS | Free local calls |
| GYM | Fitness center/gym |
| HAIRDRESSER | Hairdresser/salon |
| HEALTH_SPA | Health spa |
| INDOOR_POOL | Indoor swimming pool |
| JACUZZI | Jacuzzi/hot tub |
| KITCHEN | Kitchen/kitchenette |
| LOUNGE | Lounge area |
| MASSAGE | Massage service |
| MINIBAR | Minibar |
| NO_SMOKING_ROOM | Non-smoking rooms |
| OUTDOOR_POOL | Outdoor swimming pool |
| PARKING | Parking |
| PETS_ALLOWED | Pet-friendly |
| POOL | Swimming pool (general) |
| RESTAURANT | Restaurant |
| ROOM_SERVICE | Room service |
| SAFE | In-room safe |
| SAUNA | Sauna |
| SPA | Spa |
| SOLARIUM | Solarium |
| TELEVISION | Television |
| TENNIS | Tennis court |
| VALET_PARKING | Valet parking |
| WAKE_UP_CALL | Wake-up call service |
| WIFI | WiFi (free or paid) |

## Board Types (Meal Plans)

| Code | Description |
|------|-------------|
| ROOM_ONLY | Room only, no meals |
| BREAKFAST | Breakfast included |
| HALF_BOARD | Breakfast + dinner |
| FULL_BOARD | All meals included |
| ALL_INCLUSIVE | All-inclusive |

## Rating Classes

| Value | Stars |
|-------|-------|
| 1 | ★ |
| 2 | ★★ |
| 3 | ★★★ |
| 4 | ★★★★ |
| 5 | ★★★★★ |

## Example Combinations

```bash
# Luxury beach resort
--amenities POOL,SPA,RESTAURANT,GYM --ratings 4,5

# Business traveler
--amenities WIFI,BUSINESS_CENTER,CONFERENCE_ROOM,GYM

# Family vacation
--amenities POOL,KITCHEN,BABY_SITTING,PETS_ALLOWED

# Budget-conscious
--amenities WIFI,PARKING --ratings 3,4
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "amadeus-hotels",
  "displayName": "Amadeus Hotels",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770017918702,
    "commit": "https://github.com/clawdbot/skills/commit/b386452faa36fb46ffb7e6af77fff094ecc46264"
  },
  "history": []
}
```

### scripts/auth.py

```python
#!/usr/bin/env python3
"""
Amadeus OAuth 2.0 token management with caching.
"""

import json
import os
import time
from pathlib import Path
from typing import Optional

import requests

# State directory for token cache
STATE_DIR = Path(__file__).parent.parent / "state"
TOKEN_FILE = STATE_DIR / "token.json"


def get_base_url() -> str:
    """Get API base URL based on environment."""
    env = os.environ.get("AMADEUS_ENV", "test").lower()
    if env == "production":
        return "https://api.amadeus.com"
    return "https://test.api.amadeus.com"


def get_credentials() -> tuple[str, str]:
    """Get API credentials from environment."""
    api_key = os.environ.get("AMADEUS_API_KEY")
    api_secret = os.environ.get("AMADEUS_API_SECRET")
    
    if not api_key or not api_secret:
        raise EnvironmentError(
            "Missing credentials. Set AMADEUS_API_KEY and AMADEUS_API_SECRET."
        )
    
    return api_key, api_secret


def load_cached_token() -> Optional[dict]:
    """Load token from cache if valid."""
    if not TOKEN_FILE.exists():
        return None
    
    try:
        with open(TOKEN_FILE) as f:
            data = json.load(f)
        
        # Check if expired (with 60s buffer)
        if data.get("expires_at", 0) > time.time() + 60:
            return data
    except (json.JSONDecodeError, KeyError):
        pass
    
    return None


def save_token(token_data: dict) -> None:
    """Save token to cache."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with open(TOKEN_FILE, "w") as f:
        json.dump(token_data, f, indent=2)


def fetch_new_token() -> dict:
    """Fetch new OAuth token from Amadeus."""
    api_key, api_secret = get_credentials()
    base_url = get_base_url()
    
    response = requests.post(
        f"{base_url}/v1/security/oauth2/token",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "grant_type": "client_credentials",
            "client_id": api_key,
            "client_secret": api_secret,
        },
        timeout=30,
    )
    
    if response.status_code == 401:
        raise EnvironmentError(
            "Authentication failed. Check AMADEUS_API_KEY and AMADEUS_API_SECRET."
        )
    
    response.raise_for_status()
    data = response.json()
    
    # Add expiry timestamp
    expires_in = data.get("expires_in", 1799)  # Default 30 min
    token_data = {
        "access_token": data["access_token"],
        "token_type": data.get("token_type", "Bearer"),
        "expires_in": expires_in,
        "expires_at": time.time() + expires_in,
    }
    
    save_token(token_data)
    return token_data


def get_token() -> str:
    """Get valid access token (from cache or fresh)."""
    cached = load_cached_token()
    if cached:
        return cached["access_token"]
    
    token_data = fetch_new_token()
    return token_data["access_token"]


def get_auth_header() -> dict:
    """Get Authorization header for API requests."""
    token = get_token()
    return {"Authorization": f"Bearer {token}"}


if __name__ == "__main__":
    # Test token retrieval
    try:
        token = get_token()
        print(f"Token obtained: {token[:20]}...")
        print(f"Environment: {os.environ.get('AMADEUS_ENV', 'test')}")
        print(f"Base URL: {get_base_url()}")
    except Exception as e:
        print(f"Error: {e}")
        exit(1)
```

### scripts/details.py

```python
#!/usr/bin/env python3
"""
Get offer details and hotel ratings via Amadeus API.
"""

import argparse
import json
import sys
import time
from typing import Optional

import requests

from auth import get_auth_header, get_base_url


def make_request(url: str, params: Optional[dict] = None, retries: int = 3) -> dict:
    """Make API request with retry logic for rate limits."""
    headers = get_auth_header()
    
    for attempt in range(retries):
        response = requests.get(url, headers=headers, params=params or {}, timeout=30)
        
        if response.status_code == 429:
            wait = 2 ** attempt
            print(f"Rate limited, waiting {wait}s...", file=sys.stderr)
            time.sleep(wait)
            continue
        
        if response.status_code == 401:
            raise EnvironmentError(
                "Authentication failed. Check AMADEUS_API_KEY and AMADEUS_API_SECRET."
            )
        
        if response.status_code == 400:
            error = response.json().get("errors", [{}])[0]
            raise ValueError(f"Bad request: {error.get('detail', response.text)}")
        
        if response.status_code == 404:
            return {"data": None}
        
        response.raise_for_status()
        return response.json()
    
    raise Exception("Max retries exceeded due to rate limiting")


def get_offer_details(offer_id: str) -> dict:
    """Get full details for a specific offer."""
    base_url = get_base_url()
    data = make_request(f"{base_url}/v3/shopping/hotel-offers/{offer_id}")
    return data.get("data", {})


def get_hotel_info(hotel_id: str) -> dict:
    """Get static hotel information."""
    base_url = get_base_url()
    params = {"hotelIds": hotel_id}
    data = make_request(
        f"{base_url}/v1/reference-data/locations/hotels/by-hotels",
        params,
    )
    hotels = data.get("data", [])
    return hotels[0] if hotels else {}


def get_hotel_ratings(hotel_id: str) -> dict:
    """Get hotel sentiment/ratings."""
    base_url = get_base_url()
    params = {"hotelIds": hotel_id}
    data = make_request(
        f"{base_url}/v2/e-reputation/hotel-sentiments",
        params,
    )
    ratings = data.get("data", [])
    return ratings[0] if ratings else {}


def format_rating_bar(score: int, max_score: int = 100) -> str:
    """Create visual rating bar."""
    filled = int(score / max_score * 10)
    return "█" * filled + "░" * (10 - filled)


def format_ratings_human(ratings: dict) -> str:
    """Format ratings for human reading."""
    if not ratings:
        return "No ratings available."
    
    lines = []
    overall = ratings.get("overallRating", 0)
    lines.append(f"📊 Overall Rating: {overall}/100 {format_rating_bar(overall)}")
    lines.append("")
    
    # Category scores
    sentiments = ratings.get("sentiments", [])
    if sentiments:
        lines.append("Category Scores:")
        for sentiment in sorted(sentiments, key=lambda x: -x.get("score", 0)):
            category = sentiment.get("category", "Unknown")
            score = sentiment.get("score", 0)
            # Make category name readable
            cat_name = category.replace("_", " ").title()
            lines.append(f"   {cat_name}: {score}/100 {format_rating_bar(score)}")
    
    num_reviews = ratings.get("numberOfReviews", 0)
    if num_reviews:
        lines.append(f"\n📝 Based on {num_reviews:,} reviews")
    
    return "\n".join(lines)


def format_offer_human(offer: dict) -> str:
    """Format offer details for human reading."""
    if not offer:
        return "Offer not found or expired."
    
    lines = []
    
    hotel = offer.get("hotel", {})
    lines.append(f"🏨 {hotel.get('name', 'Unknown Hotel')}")
    
    # Room details
    offers = offer.get("offers", [offer]) if "offers" not in offer else offer.get("offers", [])
    
    for o in offers[:1]:  # Usually just one offer in details
        room = o.get("room", {})
        desc = room.get("description", {})
        desc_text = desc.get("text", "")
        
        if desc_text:
            lines.append(f"\n📝 Room Description:")
            lines.append(f"   {desc_text[:500]}")
        
        # Price
        price = o.get("price", {})
        total = price.get("total", "N/A")
        currency = price.get("currency", "")
        lines.append(f"\n💰 Total Price: {currency} {total}")
        
        # Payment info
        payment = o.get("policies", {}).get("paymentType", "")
        if payment:
            lines.append(f"💳 Payment: {payment}")
        
        # Cancellation
        cancel = o.get("policies", {}).get("cancellation", {})
        if cancel:
            cancel_type = cancel.get("type", "")
            deadline = cancel.get("deadline", "")
            amount = cancel.get("amount", {})
            
            if cancel_type == "NON_REFUNDABLE":
                lines.append("❌ Non-refundable")
            else:
                if deadline:
                    lines.append(f"✅ Free cancellation until {deadline[:10]}")
                if amount:
                    lines.append(f"   Cancellation fee: {amount.get('currency', '')} {amount.get('value', '')}")
        
        # Check-in/out
        checkin = o.get("checkInDate", "")
        checkout = o.get("checkOutDate", "")
        if checkin and checkout:
            lines.append(f"\n📅 {checkin} → {checkout}")
        
        # Guests
        guests = o.get("guests", {})
        adults = guests.get("adults", 0)
        if adults:
            lines.append(f"👥 {adults} adult(s)")
    
    return "\n".join(lines)


def format_hotel_human(hotel: dict, ratings: Optional[dict] = None) -> str:
    """Format hotel info for human reading."""
    if not hotel:
        return "Hotel not found."
    
    lines = []
    
    name = hotel.get("name", "Unknown")
    rating = hotel.get("rating", "")
    stars = "★" * int(rating) if rating else ""
    
    lines.append(f"🏨 {name} {stars}")
    
    # Address
    addr = hotel.get("address", {})
    if addr:
        street = addr.get("lines", [""])[0] if addr.get("lines") else ""
        city = addr.get("cityName", "")
        country = addr.get("countryCode", "")
        lines.append(f"📍 {street}, {city}, {country}")
    
    # Contact
    contact = hotel.get("contact", {})
    phone = contact.get("phone", "")
    email = contact.get("email", "")
    if phone:
        lines.append(f"📞 {phone}")
    if email:
        lines.append(f"📧 {email}")
    
    # Amenities
    amenities = hotel.get("amenities", [])
    if amenities:
        lines.append(f"\n✨ Amenities: {', '.join(amenities[:10])}")
    
    # Add ratings if available
    if ratings:
        lines.append("\n" + format_ratings_human(ratings))
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Get hotel/offer details via Amadeus API")
    
    parser.add_argument("--offer-id", help="Get details for specific offer")
    parser.add_argument("--hotel-id", help="Get hotel info (use with --ratings)")
    parser.add_argument("--ratings", action="store_true",
                        help="Include ratings/sentiment data")
    parser.add_argument("--format", choices=["json", "human"], default="json",
                        help="Output format (default: json)")
    
    args = parser.parse_args()
    
    if not args.offer_id and not args.hotel_id:
        parser.error("Either --offer-id or --hotel-id required")
    
    try:
        result = {}
        
        if args.offer_id:
            result["offer"] = get_offer_details(args.offer_id)
        
        if args.hotel_id:
            result["hotel"] = get_hotel_info(args.hotel_id)
            if args.ratings:
                result["ratings"] = get_hotel_ratings(args.hotel_id)
        
        if args.format == "human":
            if args.offer_id:
                print(format_offer_human(result.get("offer", {})))
            else:
                print(format_hotel_human(
                    result.get("hotel", {}),
                    result.get("ratings") if args.ratings else None,
                ))
        else:
            print(json.dumps(result, indent=2))
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/offers.py

```python
#!/usr/bin/env python3
"""
Get hotel pricing and availability via Amadeus API.
"""

import argparse
import json
import sys
import time
from datetime import date
from typing import Optional

import requests

from auth import get_auth_header, get_base_url


def make_request(url: str, params: dict, retries: int = 3) -> dict:
    """Make API request with retry logic for rate limits."""
    headers = get_auth_header()
    
    for attempt in range(retries):
        response = requests.get(url, headers=headers, params=params, timeout=30)
        
        if response.status_code == 429:
            wait = 2 ** attempt
            print(f"Rate limited, waiting {wait}s...", file=sys.stderr)
            time.sleep(wait)
            continue
        
        if response.status_code == 401:
            raise EnvironmentError(
                "Authentication failed. Check AMADEUS_API_KEY and AMADEUS_API_SECRET."
            )
        
        if response.status_code == 400:
            error = response.json().get("errors", [{}])[0]
            raise ValueError(f"Bad request: {error.get('detail', response.text)}")
        
        response.raise_for_status()
        return response.json()
    
    raise Exception("Max retries exceeded due to rate limiting")


def get_offers(
    hotel_ids: list[str],
    check_in: str,
    check_out: str,
    adults: int = 2,
    rooms: int = 1,
    currency: str = "USD",
) -> list:
    """Get pricing offers for hotels."""
    base_url = get_base_url()
    
    params = {
        "hotelIds": ",".join(hotel_ids),
        "adults": adults,
        "roomQuantity": rooms,
        "checkInDate": check_in,
        "checkOutDate": check_out,
        "currency": currency,
    }
    
    data = make_request(f"{base_url}/v3/shopping/hotel-offers", params)
    return data.get("data", [])


def calculate_nights(check_in: str, check_out: str) -> int:
    """Calculate number of nights."""
    from datetime import datetime
    ci = datetime.strptime(check_in, "%Y-%m-%d")
    co = datetime.strptime(check_out, "%Y-%m-%d")
    return (co - ci).days


def format_price(price: dict, nights: int) -> str:
    """Format price information."""
    total = float(price.get("total", 0))
    currency = price.get("currency", "USD")
    per_night = total / nights if nights > 0 else total
    
    # Currency symbols
    symbols = {"USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥"}
    symbol = symbols.get(currency, currency + " ")
    
    return f"{symbol}{per_night:.0f}/night ({symbol}{total:.0f} total for {nights} nights)"


def format_cancellation(policies: list) -> str:
    """Format cancellation policy."""
    if not policies:
        return "Policy not specified"
    
    policy = policies[0]
    policy_type = policy.get("type", "")
    
    if policy_type == "NON_REFUNDABLE":
        return "❌ Non-refundable"
    elif policy_type == "REFUNDABLE":
        deadline = policy.get("deadline", "")
        if deadline:
            return f"✅ Free cancellation until {deadline[:10]}"
        return "✅ Refundable"
    
    return policy_type


def format_board(board: Optional[str]) -> str:
    """Format board type."""
    boards = {
        "ROOM_ONLY": "Room only",
        "BREAKFAST": "🍳 Breakfast included",
        "HALF_BOARD": "🍳🍽️ Half board (breakfast + dinner)",
        "FULL_BOARD": "🍳🍽️🍽️ Full board (all meals)",
        "ALL_INCLUSIVE": "🌟 All-inclusive",
    }
    return boards.get(board, board or "Room only")


def format_human(hotels_with_offers: list, check_in: str, check_out: str) -> str:
    """Format offers for human reading."""
    if not hotels_with_offers:
        return "No offers found for the specified dates."
    
    nights = calculate_nights(check_in, check_out)
    lines = []
    
    for hotel_data in hotels_with_offers:
        hotel = hotel_data.get("hotel", {})
        offers = hotel_data.get("offers", [])
        
        name = hotel.get("name", "Unknown Hotel")
        lines.append(f"🏨 {name}")
        
        for i, offer in enumerate(offers[:3], 1):  # Limit to 3 offers per hotel
            room = offer.get("room", {})
            room_type = room.get("typeEstimated", {})
            room_name = room_type.get("category", "Standard Room")
            beds = room_type.get("beds", 1)
            bed_type = room_type.get("bedType", "")
            
            price = offer.get("price", {})
            price_str = format_price(price, nights)
            
            policies = offer.get("policies", {}).get("cancellation", {})
            cancel_str = format_cancellation([policies] if policies else [])
            
            board = offer.get("boardType")
            board_str = format_board(board)
            
            offer_id = offer.get("id", "")
            
            lines.append(f"   🛏️ {room_name} ({beds} {bed_type})")
            lines.append(f"   💰 {price_str}")
            lines.append(f"   {board_str}")
            lines.append(f"   {cancel_str}")
            lines.append(f"   📋 Offer ID: {offer_id}")
            lines.append("")
        
        lines.append("")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Get hotel offers via Amadeus API")
    
    parser.add_argument("--hotels", required=True,
                        help="Comma-separated hotel IDs from search")
    parser.add_argument("--checkin", required=True,
                        help="Check-in date (YYYY-MM-DD)")
    parser.add_argument("--checkout", required=True,
                        help="Check-out date (YYYY-MM-DD)")
    parser.add_argument("--adults", type=int, default=2,
                        help="Number of adults (default: 2)")
    parser.add_argument("--rooms", type=int, default=1,
                        help="Number of rooms (default: 1)")
    parser.add_argument("--currency", default="USD",
                        help="Currency code (default: USD)")
    parser.add_argument("--format", choices=["json", "human"], default="json",
                        help="Output format (default: json)")
    
    args = parser.parse_args()
    
    hotel_ids = [h.strip() for h in args.hotels.split(",")]
    
    try:
        offers = get_offers(
            hotel_ids,
            args.checkin,
            args.checkout,
            args.adults,
            args.rooms,
            args.currency,
        )
        
        if args.format == "human":
            print(format_human(offers, args.checkin, args.checkout))
        else:
            print(json.dumps(offers, indent=2))
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Search hotels by city or coordinates via Amadeus API.
"""

import argparse
import json
import sys
import time
from typing import Optional

import requests

from auth import get_auth_header, get_base_url


def make_request(url: str, params: dict, retries: int = 3) -> dict:
    """Make API request with retry logic for rate limits."""
    headers = get_auth_header()
    
    for attempt in range(retries):
        response = requests.get(url, headers=headers, params=params, timeout=30)
        
        if response.status_code == 429:
            wait = 2 ** attempt
            print(f"Rate limited, waiting {wait}s...", file=sys.stderr)
            time.sleep(wait)
            continue
        
        if response.status_code == 401:
            raise EnvironmentError(
                "Authentication failed. Check AMADEUS_API_KEY and AMADEUS_API_SECRET."
            )
        
        if response.status_code == 400:
            error = response.json().get("errors", [{}])[0]
            raise ValueError(f"Bad request: {error.get('detail', response.text)}")
        
        response.raise_for_status()
        return response.json()
    
    raise Exception("Max retries exceeded due to rate limiting")


def search_by_city(
    city_code: str,
    amenities: Optional[list] = None,
    ratings: Optional[list] = None,
) -> list:
    """Search hotels by city code."""
    base_url = get_base_url()
    params = {"cityCode": city_code.upper()}
    
    if amenities:
        params["amenities"] = ",".join(amenities)
    if ratings:
        params["ratings"] = ",".join(str(r) for r in ratings)
    
    data = make_request(
        f"{base_url}/v1/reference-data/locations/hotels/by-city",
        params,
    )
    
    return data.get("data", [])


def search_by_geocode(
    latitude: float,
    longitude: float,
    radius: int = 5,
    amenities: Optional[list] = None,
    ratings: Optional[list] = None,
) -> list:
    """Search hotels by coordinates."""
    base_url = get_base_url()
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "radius": radius,
        "radiusUnit": "KM",
    }
    
    if amenities:
        params["amenities"] = ",".join(amenities)
    if ratings:
        params["ratings"] = ",".join(str(r) for r in ratings)
    
    data = make_request(
        f"{base_url}/v1/reference-data/locations/hotels/by-geocode",
        params,
    )
    
    return data.get("data", [])


def format_rating(rating: Optional[int]) -> str:
    """Format star rating."""
    if not rating:
        return ""
    return "★" * rating


def format_human(hotels: list) -> str:
    """Format hotels for human reading."""
    if not hotels:
        return "No hotels found."
    
    lines = []
    for hotel in hotels[:20]:  # Limit output
        name = hotel.get("name", "Unknown")
        hotel_id = hotel.get("hotelId", "")
        rating = hotel.get("rating")
        
        # Address
        addr = hotel.get("address", {})
        city = addr.get("cityName", "")
        
        # Amenities
        amenities = hotel.get("amenities", [])
        amenity_str = ", ".join(amenities[:5]) if amenities else ""
        
        lines.append(f"🏨 {name} {format_rating(rating)} ({hotel_id})")
        if city:
            lines.append(f"   📍 {city}")
        if amenity_str:
            lines.append(f"   ✨ {amenity_str}")
        lines.append("")
    
    if len(hotels) > 20:
        lines.append(f"... and {len(hotels) - 20} more hotels")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Search hotels via Amadeus API")
    
    # Location options
    parser.add_argument("--city", help="City code (IATA), e.g., PAR, NYC, TYO")
    parser.add_argument("--lat", type=float, help="Latitude (use with --lon)")
    parser.add_argument("--lon", type=float, help="Longitude (use with --lat)")
    parser.add_argument("--radius", type=int, default=5, help="Search radius in km (default: 5)")
    
    # Filters
    parser.add_argument("--amenities", help="Comma-separated amenities: WIFI,POOL,SPA")
    parser.add_argument("--ratings", help="Comma-separated star ratings: 4,5")
    
    # Output
    parser.add_argument("--format", choices=["json", "human"], default="json",
                        help="Output format (default: json)")
    
    args = parser.parse_args()
    
    # Validate input
    if not args.city and not (args.lat and args.lon):
        parser.error("Either --city or both --lat and --lon required")
    
    # Parse filters
    amenities = args.amenities.split(",") if args.amenities else None
    ratings = [int(r) for r in args.ratings.split(",")] if args.ratings else None
    
    try:
        if args.city:
            hotels = search_by_city(args.city, amenities, ratings)
        else:
            hotels = search_by_geocode(args.lat, args.lon, args.radius, amenities, ratings)
        
        if args.format == "human":
            print(format_human(hotels))
        else:
            print(json.dumps(hotels, indent=2))
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/track.py

```python
#!/usr/bin/env python3
"""
Track hotel prices and alert on drops via Amadeus API.
"""

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

import requests

from auth import get_auth_header, get_base_url


# State file for tracked hotels
STATE_DIR = Path(__file__).parent.parent / "state"
TRACKED_FILE = STATE_DIR / "tracked.json"


def load_tracked() -> dict:
    """Load tracked hotels from state file."""
    if not TRACKED_FILE.exists():
        return {"hotels": []}
    
    try:
        with open(TRACKED_FILE) as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"hotels": []}


def save_tracked(data: dict) -> None:
    """Save tracked hotels to state file."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with open(TRACKED_FILE, "w") as f:
        json.dump(data, f, indent=2)


def make_request(url: str, params: dict, retries: int = 3) -> dict:
    """Make API request with retry logic for rate limits."""
    headers = get_auth_header()
    
    for attempt in range(retries):
        response = requests.get(url, headers=headers, params=params, timeout=30)
        
        if response.status_code == 429:
            wait = 2 ** attempt
            print(f"Rate limited, waiting {wait}s...", file=sys.stderr)
            time.sleep(wait)
            continue
        
        if response.status_code == 401:
            raise EnvironmentError(
                "Authentication failed. Check AMADEUS_API_KEY and AMADEUS_API_SECRET."
            )
        
        if response.status_code == 400:
            error = response.json().get("errors", [{}])[0]
            raise ValueError(f"Bad request: {error.get('detail', response.text)}")
        
        response.raise_for_status()
        return response.json()
    
    raise Exception("Max retries exceeded due to rate limiting")


def get_current_price(
    hotel_id: str,
    check_in: str,
    check_out: str,
    adults: int,
) -> Optional[float]:
    """Get current lowest price for a hotel."""
    base_url = get_base_url()
    
    params = {
        "hotelIds": hotel_id,
        "adults": adults,
        "checkInDate": check_in,
        "checkOutDate": check_out,
        "currency": "USD",
    }
    
    try:
        data = make_request(f"{base_url}/v3/shopping/hotel-offers", params)
        hotels = data.get("data", [])
        
        if not hotels:
            return None
        
        # Find lowest price across all offers
        lowest = None
        for hotel in hotels:
            for offer in hotel.get("offers", []):
                price = offer.get("price", {})
                total = float(price.get("total", 0))
                
                # Calculate per night
                ci = datetime.strptime(check_in, "%Y-%m-%d")
                co = datetime.strptime(check_out, "%Y-%m-%d")
                nights = (co - ci).days
                per_night = total / nights if nights > 0 else total
                
                if lowest is None or per_night < lowest:
                    lowest = per_night
        
        return lowest
    
    except Exception as e:
        print(f"Error fetching price for {hotel_id}: {e}", file=sys.stderr)
        return None


def add_hotel(
    hotel_id: str,
    check_in: str,
    check_out: str,
    adults: int,
    target_price: float,
) -> None:
    """Add hotel to tracking."""
    data = load_tracked()
    
    # Check if already tracked
    for hotel in data["hotels"]:
        if (hotel["hotelId"] == hotel_id and 
            hotel["checkin"] == check_in and 
            hotel["checkout"] == check_out):
            print(f"Hotel {hotel_id} already tracked for these dates.")
            return
    
    # Get current price
    current_price = get_current_price(hotel_id, check_in, check_out, adults)
    
    entry = {
        "hotelId": hotel_id,
        "checkin": check_in,
        "checkout": check_out,
        "adults": adults,
        "targetPrice": target_price,
        "lastPrice": current_price,
        "lastCheck": datetime.utcnow().isoformat() + "Z",
    }
    
    data["hotels"].append(entry)
    save_tracked(data)
    
    price_str = f"${current_price:.0f}" if current_price else "unknown"
    print(f"✅ Now tracking {hotel_id}")
    print(f"   Dates: {check_in} → {check_out}")
    print(f"   Current price: {price_str}/night")
    print(f"   Target: ${target_price:.0f}/night")


def remove_hotel(hotel_id: str) -> None:
    """Remove hotel from tracking."""
    data = load_tracked()
    
    original_count = len(data["hotels"])
    data["hotels"] = [h for h in data["hotels"] if h["hotelId"] != hotel_id]
    
    if len(data["hotels"]) < original_count:
        save_tracked(data)
        print(f"✅ Removed {hotel_id} from tracking")
    else:
        print(f"Hotel {hotel_id} not found in tracking list")


def list_tracked() -> None:
    """List all tracked hotels."""
    data = load_tracked()
    
    if not data["hotels"]:
        print("No hotels being tracked.")
        return
    
    print(f"📋 Tracking {len(data['hotels'])} hotel(s):\n")
    
    for hotel in data["hotels"]:
        hotel_id = hotel["hotelId"]
        checkin = hotel["checkin"]
        checkout = hotel["checkout"]
        target = hotel["targetPrice"]
        last_price = hotel.get("lastPrice")
        last_check = hotel.get("lastCheck", "never")
        
        price_str = f"${last_price:.0f}" if last_price else "unknown"
        
        print(f"🏨 {hotel_id}")
        print(f"   📅 {checkin} → {checkout}")
        print(f"   💰 Last: {price_str}/night | Target: ${target:.0f}/night")
        print(f"   🕐 Last checked: {last_check[:10] if last_check != 'never' else 'never'}")
        print()


def check_prices() -> None:
    """Check prices for all tracked hotels and report changes."""
    data = load_tracked()
    
    if not data["hotels"]:
        print("No hotels being tracked.")
        return
    
    alerts = []
    changes = []
    
    for hotel in data["hotels"]:
        hotel_id = hotel["hotelId"]
        checkin = hotel["checkin"]
        checkout = hotel["checkout"]
        adults = hotel.get("adults", 2)
        target = hotel["targetPrice"]
        last_price = hotel.get("lastPrice")
        
        # Skip if dates have passed
        if datetime.strptime(checkin, "%Y-%m-%d") < datetime.now():
            continue
        
        current = get_current_price(hotel_id, checkin, checkout, adults)
        
        if current is None:
            continue
        
        # Update state
        hotel["lastPrice"] = current
        hotel["lastCheck"] = datetime.utcnow().isoformat() + "Z"
        
        # Check for alerts
        if current <= target:
            alerts.append({
                "hotelId": hotel_id,
                "price": current,
                "target": target,
                "checkin": checkin,
                "checkout": checkout,
            })
        elif last_price and current < last_price:
            changes.append({
                "hotelId": hotel_id,
                "price": current,
                "was": last_price,
                "target": target,
            })
    
    save_tracked(data)
    
    # Output alerts (for notification systems)
    for alert in alerts:
        print(f"🚨 PRICE DROP: {alert['hotelId']} now ${alert['price']:.0f}/night "
              f"(target: ${alert['target']:.0f}) for {alert['checkin']} → {alert['checkout']}")
    
    for change in changes:
        print(f"📉 Price dropped: {change['hotelId']} now ${change['price']:.0f}/night "
              f"(was ${change['was']:.0f}, target: ${change['target']:.0f})")
    
    if not alerts and not changes:
        # Minimal output when nothing interesting
        print(f"✓ Checked {len(data['hotels'])} hotel(s) - no price changes")


def main():
    parser = argparse.ArgumentParser(description="Track hotel prices via Amadeus API")
    
    # Actions
    parser.add_argument("--add", action="store_true", help="Add hotel to tracking")
    parser.add_argument("--remove", action="store_true", help="Remove hotel from tracking")
    parser.add_argument("--list", action="store_true", help="List tracked hotels")
    parser.add_argument("--check", action="store_true", help="Check prices (for cron)")
    
    # Hotel details (for --add)
    parser.add_argument("--hotel", help="Hotel ID")
    parser.add_argument("--checkin", help="Check-in date (YYYY-MM-DD)")
    parser.add_argument("--checkout", help="Check-out date (YYYY-MM-DD)")
    parser.add_argument("--adults", type=int, default=2, help="Number of adults")
    parser.add_argument("--target", type=float, help="Target price per night")
    
    args = parser.parse_args()
    
    try:
        if args.add:
            if not all([args.hotel, args.checkin, args.checkout, args.target]):
                parser.error("--add requires --hotel, --checkin, --checkout, and --target")
            add_hotel(args.hotel, args.checkin, args.checkout, args.adults, args.target)
        
        elif args.remove:
            if not args.hotel:
                parser.error("--remove requires --hotel")
            remove_hotel(args.hotel)
        
        elif args.list:
            list_tracked()
        
        elif args.check:
            check_prices()
        
        else:
            parser.print_help()
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

