---
name: flightclaw
description: Track flight prices using Google Flights data. Search flights, find cheapest dates, filter by airline/time/duration/price, track routes over time, and get alerts when prices drop. Also runs as an MCP server. Requires Python 3.10+ and the 'flights' and 'mcp' pip packages. Run setup.sh to install dependencies.
---

# flightclaw

Track flight prices from Google Flights. Search routes, monitor prices over time, and get alerts when prices drop.

## Install

```bash
npx skills add jackculpan/flightclaw
```

Or manually:

```bash
bash skills/flightclaw/setup.sh
```

## Scripts

### Search Flights
Find flights for a specific route and date. Supports multiple airports and date ranges.

```bash
python skills/flightclaw/scripts/search-flights.py LHR JFK 2025-07-01
python skills/flightclaw/scripts/search-flights.py LHR JFK 2025-07-01 --cabin BUSINESS
python skills/flightclaw/scripts/search-flights.py LHR JFK 2025-07-01 --return-date 2025-07-08
python skills/flightclaw/scripts/search-flights.py LHR JFK 2025-07-01 --stops NON_STOP --results 10
# Multiple airports (searches all combinations)
python skills/flightclaw/scripts/search-flights.py LHR,MAN JFK,EWR 2025-07-01
# Date range (searches each day)
python skills/flightclaw/scripts/search-flights.py LHR JFK 2025-07-01 --date-to 2025-07-05
# Both
python skills/flightclaw/scripts/search-flights.py LHR,MAN JFK,EWR 2025-07-01 --date-to 2025-07-03
```

Arguments:
- `origin` - IATA airport code(s), comma-separated (e.g. LHR or LHR,MAN)
- `destination` - IATA airport code(s), comma-separated (e.g. JFK or JFK,EWR)
- `date` - Departure date (YYYY-MM-DD)
- `--date-to` - End of date range (YYYY-MM-DD). Searches each day from date to date-to inclusive.
- `--return-date` - Return date for round trips (YYYY-MM-DD)
- `--cabin` - ECONOMY (default), PREMIUM_ECONOMY, BUSINESS, FIRST
- `--stops` - ANY (default), NON_STOP, ONE_STOP, TWO_STOPS
- `--results` - Number of results (default: 5)

### Track a Flight
Add a route to the price tracking list and record the current price. Supports multiple airports and date ranges (creates a separate tracking entry for each combination).

```bash
python skills/flightclaw/scripts/track-flight.py LHR JFK 2025-07-01
python skills/flightclaw/scripts/track-flight.py LHR JFK 2025-07-01 --target-price 400
python skills/flightclaw/scripts/track-flight.py LHR JFK 2025-07-01 --return-date 2025-07-08 --cabin BUSINESS
# Track multiple airports and dates
python skills/flightclaw/scripts/track-flight.py LHR,MAN JFK,EWR 2025-07-01 --date-to 2025-07-03 --target-price 400
```

Arguments:
- Same as search-flights, plus:
- `--target-price` - Alert when price drops below this amount

### Check Prices
Check all tracked flights for price changes. Designed to run on a schedule (cron).

```bash
python skills/flightclaw/scripts/check-prices.py
python skills/flightclaw/scripts/check-prices.py --threshold 5
```

Arguments:
- `--threshold` - Percentage drop to trigger alert (default: 10)

Output: Reports price changes for tracked flights. Highlights drops and alerts when target prices are reached.

### List Tracked Flights
Show all flights being tracked with current vs original prices.

```bash
python skills/flightclaw/scripts/list-tracked.py
```

## MCP Server

FlightClaw also runs as an MCP server with extended search capabilities:

```bash
pip install flights "mcp[cli]"
claude mcp add flightclaw -- python3 server.py
```

MCP tools: `search_flights`, `search_dates`, `track_flight`, `check_prices`, `list_tracked`, `remove_tracked`

Additional MCP filters: passengers (adults/children/infants), airline filter, price limit, max flight duration, departure/arrival time restrictions, layover duration, sort order, and cheapest-date calendar search.

## Currency

Prices are returned in the user's local currency based on their IP location. The currency is auto-detected from the Google Flights API response and displayed with the correct symbol (e.g. $, £, ฿, €). Tracked flights store the currency code in `tracked.json`.

## Data

Price history is stored in `skills/flightclaw/data/tracked.json` and persists via R2 backup.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jackculpan",
  "slug": "flightclaw",
  "displayName": "FlightClaw",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771313206312,
    "commit": "https://github.com/openclaw/skills/commit/42cdda746effe1e033a8667dcecaf56c9d334a39"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770880519500,
      "commit": "https://github.com/openclaw/skills/commit/35f6e54f8d7ceff74753ee74ebbcd85624101f71"
    }
  ]
}
```

### scripts/check-prices.py

```python
#!/usr/bin/env python3
"""Check all tracked flights for price changes. Designed for cron/scheduled use."""

import argparse
import json
import os
import sys
from datetime import datetime, timezone

from fli.models import (
    Airport,
    FlightSearchFilters,
    FlightSegment,
    MaxStops,
    PassengerInfo,
    SeatType,
    TripType,
)
from search_utils import fmt_price, search_with_currency

SEAT_MAP = {
    "ECONOMY": SeatType.ECONOMY,
    "PREMIUM_ECONOMY": SeatType.PREMIUM_ECONOMY,
    "BUSINESS": SeatType.BUSINESS,
    "FIRST": SeatType.FIRST,
}

STOPS_MAP = {
    "ANY": MaxStops.ANY,
    "NON_STOP": MaxStops.NON_STOP,
    "ONE_STOP": MaxStops.ONE_STOP_OR_FEWER,
    "TWO_STOPS": MaxStops.TWO_OR_FEWER_STOPS,
}

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
TRACKED_FILE = os.path.join(DATA_DIR, "tracked.json")


def load_tracked():
    if not os.path.exists(TRACKED_FILE):
        return []
    with open(TRACKED_FILE, "r") as f:
        return json.load(f)


def save_tracked(tracked):
    with open(TRACKED_FILE, "w") as f:
        json.dump(tracked, f, indent=2)


def parse_args():
    parser = argparse.ArgumentParser(description="Check tracked flight prices")
    parser.add_argument("--threshold", type=float, default=10, help="Percentage drop to alert on (default: 10)")
    return parser.parse_args()


def check_route(entry):
    origin = Airport[entry["origin"]]
    destination = Airport[entry["destination"]]

    segments = [FlightSegment(departure_airport=[[origin, 0]], arrival_airport=[[destination, 0]], travel_date=entry["date"])]
    trip_type = TripType.ONE_WAY

    if entry.get("return_date"):
        segments.append(FlightSegment(departure_airport=[[destination, 0]], arrival_airport=[[origin, 0]], travel_date=entry["return_date"]))
        trip_type = TripType.ROUND_TRIP

    filters = FlightSearchFilters(
        trip_type=trip_type,
        passenger_info=PassengerInfo(adults=1),
        flight_segments=segments,
        seat_type=SEAT_MAP.get(entry.get("cabin", "ECONOMY"), SeatType.ECONOMY),
        stops=STOPS_MAP.get(entry.get("stops", "ANY"), MaxStops.ANY),
    )

    results, currency = search_with_currency(filters, top_n=1)
    if not results:
        return None, None, currency

    flight = results[0]
    if isinstance(flight, tuple):
        flight = flight[0]

    airline = flight.legs[0].airline.name if flight.legs else None
    return round(flight.price, 2), airline, currency


def main():
    args = parse_args()
    tracked = load_tracked()

    if not tracked:
        print("No flights being tracked. Use track-flight.py to add routes.")
        sys.exit(0)

    now = datetime.now(timezone.utc).isoformat()
    alerts = []

    for entry in tracked:
        route = f"{entry['origin']} -> {entry['destination']} on {entry['date']}"
        currency = entry.get("currency", "USD")
        print(f"Checking {route}...")

        try:
            price, airline, detected_currency = check_route(entry)
            currency = detected_currency or currency
        except Exception as e:
            print(f"  Error: {e}", file=sys.stderr)
            continue

        if price is None:
            print(f"  No results found")
            continue

        entry["price_history"].append({
            "timestamp": now,
            "best_price": price,
            "airline": airline,
        })
        entry["currency"] = currency

        prev_prices = [p["best_price"] for p in entry["price_history"][:-1] if p["best_price"]]
        if prev_prices:
            last_price = prev_prices[-1]
            change = price - last_price
            pct = (change / last_price) * 100

            if change < 0:
                print(f"  {fmt_price(price, currency)} ({airline}) - DOWN {fmt_price(abs(change), currency)} ({abs(pct):.1f}%)")
                if abs(pct) >= args.threshold:
                    alerts.append(f"PRICE DROP: {route} is now {fmt_price(price, currency)} (was {fmt_price(last_price, currency)}, down {abs(pct):.1f}%)")
            elif change > 0:
                print(f"  {fmt_price(price, currency)} ({airline}) - up {fmt_price(change, currency)} ({pct:.1f}%)")
            else:
                print(f"  {fmt_price(price, currency)} ({airline}) - no change")
        else:
            print(f"  {fmt_price(price, currency)} ({airline}) - first price recorded")

        if entry.get("target_price") and price <= entry["target_price"]:
            alerts.append(f"TARGET REACHED: {route} is {fmt_price(price, currency)} (target: {fmt_price(entry['target_price'], currency)})")

    save_tracked(tracked)

    if alerts:
        print(f"\n{'='*60}")
        print("ALERTS:")
        for alert in alerts:
            print(f"  {alert}")


if __name__ == "__main__":
    main()
```

### scripts/list-tracked.py

```python
#!/usr/bin/env python3
"""List all tracked flights with price history."""

import json
import os
import sys

from search_utils import fmt_price

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
TRACKED_FILE = os.path.join(DATA_DIR, "tracked.json")


def main():
    if not os.path.exists(TRACKED_FILE):
        print("No flights being tracked. Use track-flight.py to add routes.")
        sys.exit(0)

    with open(TRACKED_FILE, "r") as f:
        tracked = json.load(f)

    if not tracked:
        print("No flights being tracked. Use track-flight.py to add routes.")
        sys.exit(0)

    for entry in tracked:
        route = f"{entry['origin']} -> {entry['destination']}"
        cabin = entry.get("cabin", "ECONOMY")
        currency = entry.get("currency", "USD")
        print(f"\n{'='*60}")
        print(f"{route} | {entry['date']} | {cabin} | {currency}")
        if entry.get("return_date"):
            print(f"  Return: {entry['return_date']}")
        if entry.get("target_price"):
            print(f"  Target: {fmt_price(entry['target_price'], currency)}")

        history = entry.get("price_history", [])
        if not history:
            print("  No price data yet")
            continue

        first_price = next((p["best_price"] for p in history if p["best_price"]), None)
        last = history[-1]
        current_price = last.get("best_price")

        if current_price and first_price:
            change = current_price - first_price
            pct = (change / first_price) * 100
            direction = "down" if change < 0 else "up"
            print(f"  Current: {fmt_price(current_price, currency)} ({last.get('airline', '?')})")
            print(f"  Original: {fmt_price(first_price, currency)} | {direction} {fmt_price(abs(change), currency)} ({abs(pct):.1f}%)")
        elif current_price:
            print(f"  Current: {fmt_price(current_price, currency)} ({last.get('airline', '?')})")

        print(f"  Checks: {len(history)} | Since: {entry.get('added_at', '?')[:10]}")

    print(f"\n{len(tracked)} flight(s) tracked.")


if __name__ == "__main__":
    main()
```

### scripts/search-flights.py

```python
#!/usr/bin/env python3
"""Search Google Flights for a route and date."""

import argparse
import sys
from datetime import datetime, timedelta
from itertools import product

from fli.models import (
    Airport,
    FlightSearchFilters,
    FlightSegment,
    MaxStops,
    PassengerInfo,
    SeatType,
    TripType,
)
from search_utils import fmt_price, search_with_currency

SEAT_MAP = {
    "ECONOMY": SeatType.ECONOMY,
    "PREMIUM_ECONOMY": SeatType.PREMIUM_ECONOMY,
    "BUSINESS": SeatType.BUSINESS,
    "FIRST": SeatType.FIRST,
}

STOPS_MAP = {
    "ANY": MaxStops.ANY,
    "NON_STOP": MaxStops.NON_STOP,
    "ONE_STOP": MaxStops.ONE_STOP_OR_FEWER,
    "TWO_STOPS": MaxStops.TWO_OR_FEWER_STOPS,
}


def parse_args():
    parser = argparse.ArgumentParser(description="Search Google Flights")
    parser.add_argument("origin", help="Origin airport IATA code(s), comma-separated (e.g. LHR or LHR,MAN)")
    parser.add_argument("destination", help="Destination airport IATA code(s), comma-separated (e.g. JFK or JFK,EWR)")
    parser.add_argument("date", help="Departure date (YYYY-MM-DD)")
    parser.add_argument("--date-to", help="End of date range (YYYY-MM-DD). Searches each day from date to date-to inclusive.")
    parser.add_argument("--return-date", help="Return date for round trips (YYYY-MM-DD)")
    parser.add_argument("--cabin", default="ECONOMY", choices=SEAT_MAP.keys(), help="Cabin class")
    parser.add_argument("--stops", default="ANY", choices=STOPS_MAP.keys(), help="Max stops")
    parser.add_argument("--results", type=int, default=5, help="Number of results")
    return parser.parse_args()


def expand_routes(origins_str, destinations_str, date_str, date_to_str=None):
    origins = [o.strip().upper() for o in origins_str.split(",")]
    destinations = [d.strip().upper() for d in destinations_str.split(",")]
    start = datetime.strptime(date_str, "%Y-%m-%d").date()
    if date_to_str:
        end = datetime.strptime(date_to_str, "%Y-%m-%d").date()
    else:
        end = start
    dates = []
    current = start
    while current <= end:
        dates.append(current.strftime("%Y-%m-%d"))
        current += timedelta(days=1)
    return list(product(origins, destinations, dates))


def format_duration(minutes):
    h, m = divmod(minutes, 60)
    return f"{h}h {m}m"


def format_results(results, currency, is_round_trip=False):
    if not results:
        print("No flights found.")
        return

    for i, result in enumerate(results, 1):
        if is_round_trip and isinstance(result, tuple):
            outbound, ret = result
            print(f"\n{'='*60}")
            print(f"Option {i}: {fmt_price(outbound.price + ret.price, currency)} total")
            print(f"  Outbound: {fmt_price(outbound.price, currency)} | {format_duration(outbound.duration)} | {outbound.stops} stop(s)")
            for leg in outbound.legs:
                print(f"    {leg.airline.name} {leg.flight_number}: {leg.departure_airport.name} {leg.departure_datetime.strftime('%H:%M')} -> {leg.arrival_airport.name} {leg.arrival_datetime.strftime('%H:%M')}")
            print(f"  Return: {fmt_price(ret.price, currency)} | {format_duration(ret.duration)} | {ret.stops} stop(s)")
            for leg in ret.legs:
                print(f"    {leg.airline.name} {leg.flight_number}: {leg.departure_airport.name} {leg.departure_datetime.strftime('%H:%M')} -> {leg.arrival_airport.name} {leg.arrival_datetime.strftime('%H:%M')}")
        else:
            flight = result[0] if isinstance(result, tuple) else result
            print(f"\n{'='*60}")
            print(f"Option {i}: {fmt_price(flight.price, currency)} | {format_duration(flight.duration)} | {flight.stops} stop(s)")
            for leg in flight.legs:
                print(f"  {leg.airline.name} {leg.flight_number}: {leg.departure_airport.name} {leg.departure_datetime.strftime('%H:%M')} -> {leg.arrival_airport.name} {leg.arrival_datetime.strftime('%H:%M')}")


def main():
    args = parse_args()
    combos = expand_routes(args.origin, args.destination, args.date, args.date_to)
    total_results = 0

    for orig_code, dest_code, date in combos:
        try:
            origin = Airport[orig_code]
            destination = Airport[dest_code]
        except KeyError as e:
            print(f"Unknown airport code: {e}", file=sys.stderr)
            continue

        segments = [FlightSegment(departure_airport=[[origin, 0]], arrival_airport=[[destination, 0]], travel_date=date)]

        trip_type = TripType.ONE_WAY
        if args.return_date:
            segments.append(FlightSegment(departure_airport=[[destination, 0]], arrival_airport=[[origin, 0]], travel_date=args.return_date))
            trip_type = TripType.ROUND_TRIP

        filters = FlightSearchFilters(
            trip_type=trip_type,
            passenger_info=PassengerInfo(adults=1),
            flight_segments=segments,
            seat_type=SEAT_MAP[args.cabin],
            stops=STOPS_MAP[args.stops],
        )

        print(f"\nSearching {orig_code} -> {dest_code} on {date}...")
        results, currency = search_with_currency(filters, top_n=args.results)

        if results:
            print(f"Prices in {currency}")
            format_results(results, currency, is_round_trip=bool(args.return_date))
            print(f"\n{len(results)} result(s) found.")
            total_results += len(results)
        else:
            print("No flights found.")

    if len(combos) > 1:
        print(f"\n{'='*60}")
        print(f"Searched {len(combos)} route/date combination(s). {total_results} total result(s).")


if __name__ == "__main__":
    main()
```

### scripts/search_utils.py

```python
"""Search wrapper that extracts currency from Google Flights API response."""

import base64
import json
import re
from copy import deepcopy

from fli.models import FlightSearchFilters
from fli.models.google_flights.base import TripType
from fli.search import SearchFlights
from fli.search.client import get_client

BASE_URL = "https://www.google.com/_/FlightsFrontendUi/data/travel.frontend.flights.FlightsFrontendService/GetShoppingResults"

CURRENCY_SYMBOLS = {
    "USD": "$", "GBP": "\u00a3", "EUR": "\u20ac", "THB": "\u0e3f",
    "JPY": "\u00a5", "CNY": "\u00a5", "KRW": "\u20a9", "INR": "\u20b9",
    "AUD": "A$", "CAD": "C$", "SGD": "S$", "HKD": "HK$", "NZD": "NZ$",
    "TWD": "NT$", "MYR": "RM", "PHP": "\u20b1", "IDR": "Rp", "VND": "\u20ab",
    "BRL": "R$", "MXN": "MX$", "CHF": "CHF", "SEK": "kr", "NOK": "kr",
    "DKK": "kr", "PLN": "z\u0142", "CZK": "K\u010d", "HUF": "Ft",
    "TRY": "\u20ba", "ZAR": "R", "AED": "AED", "SAR": "SAR", "QAR": "QAR",
    "KWD": "KD", "BHD": "BD", "OMR": "OMR", "ILS": "\u20aa",
}


def _extract_currency(token_b64):
    """Extract 3-letter currency code from base64 booking token."""
    try:
        decoded = base64.b64decode(token_b64)
        match = re.search(rb"\x1a\x03([A-Z]{3})", decoded)
        if match:
            return match.group(1).decode("ascii")
    except Exception:
        pass
    return None


def currency_symbol(code):
    """Get currency symbol for a currency code."""
    return CURRENCY_SYMBOLS.get(code, code)


def fmt_price(price, code):
    """Format a price with currency symbol."""
    return f"{currency_symbol(code)}{price:,.0f}"


def _raw_search(filters):
    """Make raw API call and return parsed response data."""
    client = get_client()
    encoded = filters.encode()
    response = client.post(
        url=BASE_URL,
        data=f"f.req={encoded}",
        impersonate="chrome",
        allow_redirects=True,
    )
    response.raise_for_status()
    parsed = json.loads(response.text.lstrip(")]}'"))[0][2]
    if not parsed:
        return None
    return json.loads(parsed)


def search_with_currency(filters: FlightSearchFilters, top_n: int = 5):
    """Search flights and detect currency from the raw API response.

    Returns (results, currency_code) where currency_code is e.g. 'THB', 'USD', 'GBP'.
    Makes a single API call.
    """
    data = _raw_search(filters)
    if data is None:
        return None, "USD"

    # Extract currency from first flight's booking token
    currency = None
    flights_data = []
    for i in [2, 3]:
        if i < len(data) and isinstance(data[i], list):
            for item in data[i][0]:
                flights_data.append(item)
                if currency is None and len(item[1]) > 1 and isinstance(item[1][1], str):
                    currency = _extract_currency(item[1][1])

    # Parse flights using fli's parser
    results = [SearchFlights._parse_flights_data(flight) for flight in flights_data]

    if filters.trip_type == TripType.ONE_WAY or filters.flight_segments[0].selected_flight is not None:
        return results, currency or "USD"

    # Round-trip: get return flights
    flight_pairs = []
    searcher = SearchFlights()
    for selected_flight in results[:top_n]:
        selected_filters = deepcopy(filters)
        selected_filters.flight_segments[0].selected_flight = selected_flight
        return_flights = searcher.search(selected_filters, top_n=top_n)
        if return_flights is not None:
            flight_pairs.extend(
                (selected_flight, ret) for ret in return_flights
            )

    return flight_pairs, currency or "USD"
```

### scripts/track-flight.py

```python
#!/usr/bin/env python3
"""Add a flight route to the price tracking list."""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from itertools import product

from fli.models import (
    Airport,
    FlightSearchFilters,
    FlightSegment,
    MaxStops,
    PassengerInfo,
    SeatType,
    TripType,
)
from search_utils import fmt_price, search_with_currency

SEAT_MAP = {
    "ECONOMY": SeatType.ECONOMY,
    "PREMIUM_ECONOMY": SeatType.PREMIUM_ECONOMY,
    "BUSINESS": SeatType.BUSINESS,
    "FIRST": SeatType.FIRST,
}

STOPS_MAP = {
    "ANY": MaxStops.ANY,
    "NON_STOP": MaxStops.NON_STOP,
    "ONE_STOP": MaxStops.ONE_STOP_OR_FEWER,
    "TWO_STOPS": MaxStops.TWO_OR_FEWER_STOPS,
}

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
TRACKED_FILE = os.path.join(DATA_DIR, "tracked.json")


def load_tracked():
    if os.path.exists(TRACKED_FILE):
        with open(TRACKED_FILE, "r") as f:
            return json.load(f)
    return []


def save_tracked(tracked):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(TRACKED_FILE, "w") as f:
        json.dump(tracked, f, indent=2)


def parse_args():
    parser = argparse.ArgumentParser(description="Track a flight route")
    parser.add_argument("origin", help="Origin airport IATA code(s), comma-separated (e.g. LHR or LHR,MAN)")
    parser.add_argument("destination", help="Destination airport IATA code(s), comma-separated (e.g. JFK or JFK,EWR)")
    parser.add_argument("date", help="Departure date (YYYY-MM-DD)")
    parser.add_argument("--date-to", help="End of date range (YYYY-MM-DD). Tracks each day from date to date-to inclusive.")
    parser.add_argument("--return-date", help="Return date (YYYY-MM-DD)")
    parser.add_argument("--cabin", default="ECONOMY", choices=SEAT_MAP.keys())
    parser.add_argument("--stops", default="ANY", choices=STOPS_MAP.keys())
    parser.add_argument("--target-price", type=float, help="Alert when price drops below this")
    return parser.parse_args()


def expand_routes(origins_str, destinations_str, date_str, date_to_str=None):
    origins = [o.strip().upper() for o in origins_str.split(",")]
    destinations = [d.strip().upper() for d in destinations_str.split(",")]
    start = datetime.strptime(date_str, "%Y-%m-%d").date()
    if date_to_str:
        end = datetime.strptime(date_to_str, "%Y-%m-%d").date()
    else:
        end = start
    dates = []
    current = start
    while current <= end:
        dates.append(current.strftime("%Y-%m-%d"))
        current += timedelta(days=1)
    return list(product(origins, destinations, dates))


def main():
    args = parse_args()
    combos = expand_routes(args.origin, args.destination, args.date, args.date_to)
    tracked = load_tracked()
    added = 0
    skipped = 0

    for orig_code, dest_code, date in combos:
        route_id = f"{orig_code}-{dest_code}-{date}"
        if args.return_date:
            route_id += f"-RT-{args.return_date}"

        if any(t["id"] == route_id for t in tracked):
            print(f"Already tracking {route_id}")
            skipped += 1
            continue

        try:
            origin = Airport[orig_code]
            destination = Airport[dest_code]
        except KeyError as e:
            print(f"Unknown airport code: {e}", file=sys.stderr)
            continue

        segments = [FlightSegment(departure_airport=[[origin, 0]], arrival_airport=[[destination, 0]], travel_date=date)]

        trip_type = TripType.ONE_WAY
        if args.return_date:
            segments.append(FlightSegment(departure_airport=[[destination, 0]], arrival_airport=[[origin, 0]], travel_date=args.return_date))
            trip_type = TripType.ROUND_TRIP

        filters = FlightSearchFilters(
            trip_type=trip_type,
            passenger_info=PassengerInfo(adults=1),
            flight_segments=segments,
            seat_type=SEAT_MAP[args.cabin],
            stops=STOPS_MAP[args.stops],
        )

        print(f"Searching {orig_code} -> {dest_code} on {date}...")
        results, currency = search_with_currency(filters, top_n=1)

        now = datetime.now(timezone.utc).isoformat()
        price_entry = {"timestamp": now, "best_price": None, "airline": None}

        if results:
            flight = results[0]
            if isinstance(flight, tuple):
                flight = flight[0]
            price_entry["best_price"] = round(flight.price, 2)
            if flight.legs:
                price_entry["airline"] = flight.legs[0].airline.name

        entry = {
            "id": route_id,
            "origin": orig_code,
            "destination": dest_code,
            "date": date,
            "return_date": args.return_date,
            "cabin": args.cabin,
            "stops": args.stops,
            "target_price": args.target_price,
            "currency": currency,
            "added_at": now,
            "price_history": [price_entry],
        }

        tracked.append(entry)
        added += 1

        if price_entry["best_price"]:
            print(f"  {fmt_price(price_entry['best_price'], currency)} ({price_entry['airline']})")

    save_tracked(tracked)

    print(f"\nNow tracking {added} new route(s).", end="")
    if skipped:
        print(f" ({skipped} already tracked)", end="")
    print()
    if args.target_price:
        currency = currency if 'currency' in dir() else "USD"
        print(f"Target price: {fmt_price(args.target_price, currency)}")


if __name__ == "__main__":
    main()
```

### server.py

```python
#!/usr/bin/env python3
# Run with: python3 server.py
"""FlightClaw MCP Server - expose flight search and tracking as MCP tools."""

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from itertools import product

from mcp.server.fastmcp import FastMCP

# Add scripts dir to path so we can import search_utils
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts"))

from fli.models import (
    Airport,
    DateSearchFilters,
    FlightSearchFilters,
    FlightSegment,
    LayoverRestrictions,
    MaxStops,
    PassengerInfo,
    PriceLimit,
    SeatType,
    SortBy,
    TimeRestrictions,
    TripType,
)
from fli.models.google_flights.base import Airline
from fli.search import SearchDates
from search_utils import fmt_price, search_with_currency

mcp = FastMCP("flightclaw")

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
TRACKED_FILE = os.path.join(DATA_DIR, "tracked.json")

SEAT_MAP = {
    "ECONOMY": SeatType.ECONOMY,
    "PREMIUM_ECONOMY": SeatType.PREMIUM_ECONOMY,
    "BUSINESS": SeatType.BUSINESS,
    "FIRST": SeatType.FIRST,
}

STOPS_MAP = {
    "ANY": MaxStops.ANY,
    "NON_STOP": MaxStops.NON_STOP,
    "ONE_STOP": MaxStops.ONE_STOP_OR_FEWER,
    "TWO_STOPS": MaxStops.TWO_OR_FEWER_STOPS,
}

SORT_MAP = {
    "BEST": SortBy.TOP_FLIGHTS,
    "CHEAPEST": SortBy.CHEAPEST,
    "DEPARTURE": SortBy.DEPARTURE_TIME,
    "ARRIVAL": SortBy.ARRIVAL_TIME,
    "DURATION": SortBy.DURATION,
}


def _load_tracked():
    if os.path.exists(TRACKED_FILE):
        with open(TRACKED_FILE, "r") as f:
            return json.load(f)
    return []


def _save_tracked(tracked):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(TRACKED_FILE, "w") as f:
        json.dump(tracked, f, indent=2)


def _expand_routes(origins_str, destinations_str, date_str, date_to_str=None):
    origins = [o.strip().upper() for o in origins_str.split(",")]
    destinations = [d.strip().upper() for d in destinations_str.split(",")]
    start = datetime.strptime(date_str, "%Y-%m-%d").date()
    end = datetime.strptime(date_to_str, "%Y-%m-%d").date() if date_to_str else start
    dates = []
    current = start
    while current <= end:
        dates.append(current.strftime("%Y-%m-%d"))
        current += timedelta(days=1)
    return list(product(origins, destinations, dates))


def _parse_airlines(airlines_str):
    """Parse comma-separated airline codes into Airline enums."""
    if not airlines_str:
        return None
    codes = [c.strip().upper() for c in airlines_str.split(",")]
    result = []
    for code in codes:
        try:
            result.append(Airline[code])
        except KeyError:
            pass
    return result or None


def _build_time_restrictions(
    earliest_departure=None, latest_departure=None,
    earliest_arrival=None, latest_arrival=None,
):
    """Build TimeRestrictions if any time params are set."""
    if any(v is not None for v in [earliest_departure, latest_departure, earliest_arrival, latest_arrival]):
        return TimeRestrictions(
            earliest_departure=earliest_departure,
            latest_departure=latest_departure,
            earliest_arrival=earliest_arrival,
            latest_arrival=latest_arrival,
        )
    return None


def _build_filters(
    orig_code, dest_code, date, return_date=None, cabin="ECONOMY", stops="ANY",
    adults=1, children=0, infants_in_seat=0, infants_on_lap=0,
    airlines=None, max_price=None, max_duration=None,
    earliest_departure=None, latest_departure=None,
    earliest_arrival=None, latest_arrival=None,
    max_layover_duration=None, sort_by=None,
):
    origin = Airport[orig_code]
    destination = Airport[dest_code]

    time_restrictions = _build_time_restrictions(
        earliest_departure, latest_departure, earliest_arrival, latest_arrival,
    )

    segments = [FlightSegment(
        departure_airport=[[origin, 0]],
        arrival_airport=[[destination, 0]],
        travel_date=date,
        time_restrictions=time_restrictions,
    )]
    trip_type = TripType.ONE_WAY
    if return_date:
        segments.append(FlightSegment(
            departure_airport=[[destination, 0]],
            arrival_airport=[[origin, 0]],
            travel_date=return_date,
            time_restrictions=time_restrictions,
        ))
        trip_type = TripType.ROUND_TRIP

    price_limit = PriceLimit(max_price=max_price) if max_price else None
    layover = LayoverRestrictions(max_duration=max_layover_duration) if max_layover_duration else None

    return FlightSearchFilters(
        trip_type=trip_type,
        passenger_info=PassengerInfo(
            adults=adults, children=children,
            infants_in_seat=infants_in_seat, infants_on_lap=infants_on_lap,
        ),
        flight_segments=segments,
        seat_type=SEAT_MAP.get(cabin, SeatType.ECONOMY),
        stops=STOPS_MAP.get(stops, MaxStops.ANY),
        airlines=_parse_airlines(airlines),
        price_limit=price_limit,
        max_duration=max_duration,
        layover_restrictions=layover,
        sort_by=SORT_MAP.get(sort_by, SortBy.NONE),
    )


def _format_duration(minutes):
    h, m = divmod(minutes, 60)
    return f"{h}h {m}m"


def _format_flight(flight, currency, index=None):
    prefix = f"Option {index}: " if index else ""
    lines = [f"{prefix}{fmt_price(flight.price, currency)} | {_format_duration(flight.duration)} | {flight.stops} stop(s)"]
    for leg in flight.legs:
        lines.append(f"  {leg.airline.name} {leg.flight_number}: {leg.departure_airport.name} {leg.departure_datetime.strftime('%H:%M')} -> {leg.arrival_airport.name} {leg.arrival_datetime.strftime('%H:%M')}")
    return "\n".join(lines)


@mcp.tool()
def search_flights(
    origin: str,
    destination: str,
    date: str,
    date_to: str | None = None,
    return_date: str | None = None,
    cabin: str = "ECONOMY",
    stops: str = "ANY",
    results: int = 5,
    adults: int = 1,
    children: int = 0,
    infants_in_seat: int = 0,
    infants_on_lap: int = 0,
    airlines: str | None = None,
    max_price: int | None = None,
    max_duration: int | None = None,
    earliest_departure: int | None = None,
    latest_departure: int | None = None,
    earliest_arrival: int | None = None,
    latest_arrival: int | None = None,
    max_layover_duration: int | None = None,
    sort_by: str | None = None,
) -> str:
    """Search Google Flights for prices on a route.

    Args:
        origin: Origin IATA code(s), comma-separated (e.g. LHR or LHR,MAN)
        destination: Destination IATA code(s), comma-separated (e.g. JFK or JFK,EWR)
        date: Departure date (YYYY-MM-DD)
        date_to: End of date range (YYYY-MM-DD), searches each day inclusive
        return_date: Return date for round trips (YYYY-MM-DD)
        cabin: ECONOMY, PREMIUM_ECONOMY, BUSINESS, or FIRST
        stops: ANY, NON_STOP, ONE_STOP, or TWO_STOPS
        results: Number of results per search (default 5)
        adults: Number of adult passengers (default 1)
        children: Number of child passengers (default 0)
        infants_in_seat: Number of infants in seat (default 0)
        infants_on_lap: Number of infants on lap (default 0)
        airlines: Filter to specific airlines, comma-separated IATA codes (e.g. BA,AA,DL)
        max_price: Maximum price in USD
        max_duration: Maximum total flight duration in minutes
        earliest_departure: Earliest departure hour 0-23 (e.g. 8 for 8am)
        latest_departure: Latest departure hour 1-23 (e.g. 20 for 8pm)
        earliest_arrival: Earliest arrival hour 0-23
        latest_arrival: Latest arrival hour 1-23
        max_layover_duration: Maximum layover time in minutes
        sort_by: Sort results by BEST, CHEAPEST, DEPARTURE, ARRIVAL, or DURATION
    """
    combos = _expand_routes(origin, destination, date, date_to)
    output = []
    total = 0

    for orig_code, dest_code, d in combos:
        try:
            filters = _build_filters(
                orig_code, dest_code, d, return_date, cabin, stops,
                adults, children, infants_in_seat, infants_on_lap,
                airlines, max_price, max_duration,
                earliest_departure, latest_departure,
                earliest_arrival, latest_arrival,
                max_layover_duration, sort_by,
            )
        except KeyError as e:
            output.append(f"Unknown airport code: {e}")
            continue

        search_results, currency = search_with_currency(filters, top_n=results)

        if not search_results:
            output.append(f"{orig_code} -> {dest_code} on {d}: No flights found")
            continue

        output.append(f"\n{orig_code} -> {dest_code} on {d} ({currency}):")
        is_round_trip = bool(return_date)

        for i, result in enumerate(search_results[:results], 1):
            if is_round_trip and isinstance(result, tuple):
                outbound, ret = result
                output.append(f"\nOption {i}: {fmt_price(outbound.price + ret.price, currency)} total")
                output.append(f"  Outbound: {_format_flight(outbound, currency)}")
                output.append(f"  Return: {_format_flight(ret, currency)}")
            else:
                flight = result[0] if isinstance(result, tuple) else result
                output.append(_format_flight(flight, currency, index=i))
            total += 1

    if len(combos) > 1:
        output.append(f"\nSearched {len(combos)} route/date combination(s). {total} total result(s).")

    return "\n".join(output)


@mcp.tool()
def search_dates(
    origin: str,
    destination: str,
    from_date: str,
    to_date: str,
    return_date: str | None = None,
    trip_duration: int | None = None,
    cabin: str = "ECONOMY",
    stops: str = "ANY",
    adults: int = 1,
    children: int = 0,
    infants_in_seat: int = 0,
    infants_on_lap: int = 0,
    airlines: str | None = None,
    max_price: int | None = None,
    max_duration: int | None = None,
) -> str:
    """Find the cheapest dates to fly across a date range (calendar view).

    Args:
        origin: Origin IATA code (e.g. LHR)
        destination: Destination IATA code (e.g. JFK)
        from_date: Start of date range (YYYY-MM-DD)
        to_date: End of date range (YYYY-MM-DD)
        return_date: Return date for round trips (YYYY-MM-DD). Use trip_duration instead for flexible returns.
        trip_duration: Number of days between outbound and return (e.g. 7 for a week). Makes this a round-trip search.
        cabin: ECONOMY, PREMIUM_ECONOMY, BUSINESS, or FIRST
        stops: ANY, NON_STOP, ONE_STOP, or TWO_STOPS
        adults: Number of adult passengers (default 1)
        children: Number of child passengers (default 0)
        infants_in_seat: Number of infants in seat (default 0)
        infants_on_lap: Number of infants on lap (default 0)
        airlines: Filter to specific airlines, comma-separated IATA codes (e.g. BA,AA,DL)
        max_price: Maximum price in USD
        max_duration: Maximum total flight duration in minutes
    """
    try:
        orig = Airport[origin.strip().upper()]
        dest = Airport[destination.strip().upper()]
    except KeyError as e:
        return f"Unknown airport code: {e}"

    is_round_trip = return_date is not None or trip_duration is not None
    trip_type = TripType.ROUND_TRIP if is_round_trip else TripType.ONE_WAY

    # For round trip with fixed return_date, calculate duration
    duration = trip_duration
    if return_date and not trip_duration:
        d1 = datetime.strptime(from_date, "%Y-%m-%d").date()
        d2 = datetime.strptime(return_date, "%Y-%m-%d").date()
        duration = (d2 - d1).days

    segments = [FlightSegment(
        departure_airport=[[orig, 0]],
        arrival_airport=[[dest, 0]],
        travel_date=from_date,
    )]
    if is_round_trip:
        ret_date = return_date or (datetime.strptime(from_date, "%Y-%m-%d") + timedelta(days=duration)).strftime("%Y-%m-%d")
        segments.append(FlightSegment(
            departure_airport=[[dest, 0]],
            arrival_airport=[[orig, 0]],
            travel_date=ret_date,
        ))

    price_limit = PriceLimit(max_price=max_price) if max_price else None

    filters = DateSearchFilters(
        trip_type=trip_type,
        passenger_info=PassengerInfo(
            adults=adults, children=children,
            infants_in_seat=infants_in_seat, infants_on_lap=infants_on_lap,
        ),
        flight_segments=segments,
        seat_type=SEAT_MAP.get(cabin, SeatType.ECONOMY),
        stops=STOPS_MAP.get(stops, MaxStops.ANY),
        airlines=_parse_airlines(airlines),
        price_limit=price_limit,
        max_duration=max_duration,
        from_date=from_date,
        to_date=to_date,
        duration=duration,
    )

    searcher = SearchDates()
    results = searcher.search(filters)

    if not results:
        return f"No prices found for {origin} -> {destination} between {from_date} and {to_date}"

    # Sort by price
    results.sort(key=lambda r: r.price)

    output = [f"{origin} -> {destination} cheapest dates ({cabin}):"]
    for r in results:
        if isinstance(r.date, tuple) and len(r.date) == 2:
            output.append(f"  {r.date[0].strftime('%Y-%m-%d')} -> {r.date[1].strftime('%Y-%m-%d')}: ${r.price:,.0f}")
        else:
            d = r.date[0] if isinstance(r.date, tuple) else r.date
            output.append(f"  {d.strftime('%Y-%m-%d')}: ${r.price:,.0f}")

    output.append(f"\n{len(results)} date(s) found. Cheapest: ${results[0].price:,.0f}")
    return "\n".join(output)


@mcp.tool()
def track_flight(
    origin: str,
    destination: str,
    date: str,
    date_to: str | None = None,
    return_date: str | None = None,
    cabin: str = "ECONOMY",
    stops: str = "ANY",
    target_price: float | None = None,
    adults: int = 1,
    children: int = 0,
    infants_in_seat: int = 0,
    infants_on_lap: int = 0,
    airlines: str | None = None,
    max_price: int | None = None,
    max_duration: int | None = None,
) -> str:
    """Add a flight route to price tracking. Records current price and monitors for drops.

    Args:
        origin: Origin IATA code(s), comma-separated (e.g. LHR or LHR,MAN)
        destination: Destination IATA code(s), comma-separated (e.g. JFK or JFK,EWR)
        date: Departure date (YYYY-MM-DD)
        date_to: End of date range (YYYY-MM-DD), tracks each day inclusive
        return_date: Return date for round trips (YYYY-MM-DD)
        cabin: ECONOMY, PREMIUM_ECONOMY, BUSINESS, or FIRST
        stops: ANY, NON_STOP, ONE_STOP, or TWO_STOPS
        target_price: Alert when price drops below this amount
        adults: Number of adult passengers (default 1)
        children: Number of child passengers (default 0)
        infants_in_seat: Number of infants in seat (default 0)
        infants_on_lap: Number of infants on lap (default 0)
        airlines: Filter to specific airlines, comma-separated IATA codes (e.g. BA,AA,DL)
        max_price: Maximum price in USD
        max_duration: Maximum total flight duration in minutes
    """
    combos = _expand_routes(origin, destination, date, date_to)
    tracked = _load_tracked()
    output = []
    added = 0
    skipped = 0

    for orig_code, dest_code, d in combos:
        route_id = f"{orig_code}-{dest_code}-{d}"
        if return_date:
            route_id += f"-RT-{return_date}"

        if any(t["id"] == route_id for t in tracked):
            output.append(f"Already tracking {route_id}")
            skipped += 1
            continue

        try:
            filters = _build_filters(
                orig_code, dest_code, d, return_date, cabin, stops,
                adults, children, infants_in_seat, infants_on_lap,
                airlines, max_price, max_duration,
            )
        except KeyError as e:
            output.append(f"Unknown airport code: {e}")
            continue

        results, currency = search_with_currency(filters, top_n=1)

        now = datetime.now(timezone.utc).isoformat()
        price_entry = {"timestamp": now, "best_price": None, "airline": None}

        if results:
            flight = results[0]
            if isinstance(flight, tuple):
                flight = flight[0]
            price_entry["best_price"] = round(flight.price, 2)
            if flight.legs:
                price_entry["airline"] = flight.legs[0].airline.name

        entry = {
            "id": route_id,
            "origin": orig_code,
            "destination": dest_code,
            "date": d,
            "return_date": return_date,
            "cabin": cabin,
            "stops": stops,
            "target_price": target_price,
            "currency": currency,
            "added_at": now,
            "price_history": [price_entry],
        }

        tracked.append(entry)
        added += 1

        if price_entry["best_price"]:
            output.append(f"Tracking {route_id}: {fmt_price(price_entry['best_price'], currency)} ({price_entry['airline']})")
        else:
            output.append(f"Tracking {route_id}: no price found")

    _save_tracked(tracked)

    summary = f"\n{added} new route(s) tracked."
    if skipped:
        summary += f" {skipped} already tracked."
    if target_price:
        output.append(f"Target price: {fmt_price(target_price, currency)}")
    output.append(summary)
    return "\n".join(output)


@mcp.tool()
def check_prices(threshold: float = 10.0) -> str:
    """Check all tracked flights for price changes and generate alerts.

    Args:
        threshold: Percentage drop to trigger alert (default 10)
    """
    tracked = _load_tracked()
    if not tracked:
        return "No flights being tracked. Use track_flight to add routes."

    now = datetime.now(timezone.utc).isoformat()
    output = []
    alerts = []

    for entry in tracked:
        route = f"{entry['origin']} -> {entry['destination']} on {entry['date']}"
        currency = entry.get("currency", "USD")

        try:
            filters = _build_filters(
                entry["origin"], entry["destination"], entry["date"],
                entry.get("return_date"), entry.get("cabin", "ECONOMY"), entry.get("stops", "ANY"),
            )
            results, detected_currency = search_with_currency(filters, top_n=1)
            currency = detected_currency or currency
        except Exception as e:
            output.append(f"{route}: Error - {e}")
            continue

        if not results:
            output.append(f"{route}: No results found")
            continue

        flight = results[0]
        if isinstance(flight, tuple):
            flight = flight[0]
        price = round(flight.price, 2)
        airline = flight.legs[0].airline.name if flight.legs else None

        entry["price_history"].append({"timestamp": now, "best_price": price, "airline": airline})
        entry["currency"] = currency

        prev_prices = [p["best_price"] for p in entry["price_history"][:-1] if p["best_price"]]
        if prev_prices:
            last_price = prev_prices[-1]
            change = price - last_price
            pct = (change / last_price) * 100

            if change < 0:
                output.append(f"{route}: {fmt_price(price, currency)} ({airline}) - DOWN {fmt_price(abs(change), currency)} ({abs(pct):.1f}%)")
                if abs(pct) >= threshold:
                    alerts.append(f"PRICE DROP: {route} is now {fmt_price(price, currency)} (was {fmt_price(last_price, currency)}, down {abs(pct):.1f}%)")
            elif change > 0:
                output.append(f"{route}: {fmt_price(price, currency)} ({airline}) - up {fmt_price(change, currency)} ({pct:.1f}%)")
            else:
                output.append(f"{route}: {fmt_price(price, currency)} ({airline}) - no change")
        else:
            output.append(f"{route}: {fmt_price(price, currency)} ({airline}) - first price recorded")

        if entry.get("target_price") and price <= entry["target_price"]:
            alerts.append(f"TARGET REACHED: {route} is {fmt_price(price, currency)} (target: {fmt_price(entry['target_price'], currency)})")

    _save_tracked(tracked)

    if alerts:
        output.append("\nALERTS:")
        output.extend(f"  {a}" for a in alerts)

    return "\n".join(output)


@mcp.tool()
def list_tracked() -> str:
    """List all tracked flights with current prices and history summary."""
    tracked = _load_tracked()
    if not tracked:
        return "No flights being tracked. Use track_flight to add routes."

    output = []
    for entry in tracked:
        route = f"{entry['origin']} -> {entry['destination']}"
        cabin = entry.get("cabin", "ECONOMY")
        currency = entry.get("currency", "USD")
        line = f"{route} | {entry['date']} | {cabin} | {currency}"
        if entry.get("return_date"):
            line += f" | Return: {entry['return_date']}"
        if entry.get("target_price"):
            line += f" | Target: {fmt_price(entry['target_price'], currency)}"

        history = entry.get("price_history", [])
        if history:
            first_price = next((p["best_price"] for p in history if p["best_price"]), None)
            last = history[-1]
            current_price = last.get("best_price")

            if current_price and first_price:
                change = current_price - first_price
                pct = (change / first_price) * 100
                direction = "down" if change < 0 else "up"
                line += f"\n  Current: {fmt_price(current_price, currency)} ({last.get('airline', '?')}) | Original: {fmt_price(first_price, currency)} | {direction} {fmt_price(abs(change), currency)} ({abs(pct):.1f}%)"
            elif current_price:
                line += f"\n  Current: {fmt_price(current_price, currency)} ({last.get('airline', '?')})"

            line += f"\n  Checks: {len(history)} | Since: {entry.get('added_at', '?')[:10]}"
        else:
            line += "\n  No price data yet"

        output.append(line)

    output.append(f"\n{len(tracked)} flight(s) tracked.")
    return "\n".join(output)


@mcp.tool()
def remove_tracked(route_id: str) -> str:
    """Remove a flight from the tracking list.

    Args:
        route_id: The route ID to remove (e.g. LHR-JFK-2025-07-01). Use list_tracked to see IDs.
    """
    tracked = _load_tracked()
    before = len(tracked)
    tracked = [t for t in tracked if t["id"] != route_id]

    if len(tracked) == before:
        return f"Route {route_id} not found. Use list_tracked to see tracked routes."

    _save_tracked(tracked)
    return f"Removed {route_id}. {len(tracked)} route(s) remaining."


if __name__ == "__main__":
    mcp.run()
```

### setup.sh

```shell
#!/bin/bash
set -e

echo "Installing flightclaw dependencies..."
pip install flights "mcp[cli]"
mkdir -p "$(dirname "$0")/data"
echo "Done. flightclaw is ready to use."
```

