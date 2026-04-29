---
name: apple-serial-lookup
description: Look up Apple device information from a serial number. Supports iPhones, iPads, Macs (MacBook, iMac, Mac mini, Mac Pro, Mac Studio), Apple Watch, Apple TV, and iPods. Use when a user provides an Apple serial number and wants to identify the device, check specs, manufacturing date/location, warranty status, or get detailed model information.
---

# Apple Serial Lookup

Identify any Apple device from its serial number by combining local decoding with web lookups.

## Workflow

### 1. Decode locally (old 11-12 char format)

Run the bundled decoder script:

```bash
python3 scripts/decode_serial.py <SERIAL>
```

This extracts:
- Manufacturing location and date
- Model codes and configuration identifiers
- **Model identifier** (e.g., MacBookPro10,1, iPhone9,1) when known
- **Basic specs** (RAM, storage options) from built-in database

The script includes a database of common model codes compiled from repair sources and EveryMac.

### 2. Web lookup for complete specs and unknown models

For full specifications or unknown model codes, perform web lookup:

- **Primary:** `web_search` for `"Apple serial number <SERIAL> specs"` or `"<SERIAL> site:everymac.com"`
- **Fallback:** `web_fetch` from `https://everymac.com/ultimate-mac-lookup/?search_keywords=<SERIAL>`

If EveryMac is blocked by captcha, try:
- `https://appleserialnumberinfo.com/Desktop/index.php?sn=<SERIAL>` (may need browser)
- Search for the model code (e.g., "Apple DKQ model identifier") to match to a specific device

For **new-format (post-2021) serials**, web search won't help — direct the user to check Apple's coverage page themselves:
- **Apple Check Coverage:** `https://checkcoverage.apple.com/` (requires captcha, but returns device model + warranty status)
- This is the only reliable source for randomized 10-character serials
- Apple switched to randomized serials starting in **late 2020/early 2021** (beginning with iPhone 12 and M1 Macs), fully rolled out across all products by 2021

### 3. Present results

Combine local decode + web data into a comprehensive summary:

**Enhanced Output (from local decode):**
- **Device:** Model name and identifier (e.g., MacBook Pro 15" Mid-2012, MacBookPro10,1)
- **Serial:** Full serial number
- **Manufactured:** Location, week, year (e.g., ~Week 38, Sep 2012, Quanta Shanghai)
- **Specs:** RAM and storage options from built-in database
- **Model Codes:** Last 4 characters with decode attempt

**Web Enhancement (when needed):**
- Exact processor specifications
- Complete technical specifications
- Warranty status (Apple Check Coverage)
- Current market value

## Reference

- **Serial format & encoding:** [references/serial-format.md](references/serial-format.md)
- **Model code database:** [references/model-codes.md](references/model-codes.md) - mappings from model codes to device specs and model identifiers

The model code database is continuously expandable as new mappings are discovered.

## Notes

- Old format (12 chars): decodable locally for location/date, web needed for exact model
- New format (10-14 chars, 2021+): fully randomized, web lookup is the only option
- IMEI numbers (15 digits) are NOT serial numbers — note this if a user provides one
- The script outputs JSON for easy parsing

## [Additional Markdown]

### references/model-codes.md

# Apple Model Code Mappings

These are the last 3-4 characters of old-format Apple serial numbers, which encode specific models, configurations, colors, and storage capacities.

**Note:** Apple doesn't publish complete model code tables. These mappings are compiled from repair databases, forums, and observed patterns.

## MacBook Pro Model Codes

### 2012 MacBook Pro Models

| Code | Model Identifier | Device | Processor | RAM | Storage | Notes |
|------|------------------|--------|-----------|-----|---------|-------|
| DKQ* | MacBookPro10,1 | MacBook Pro 15" Retina Mid-2012 | i7 2.3-2.7GHz | 8-16GB | 256-768GB | First Retina MacBook Pro |
| DL4* | MacBookPro9,1 | MacBook Pro 15" Mid-2012 | i7 2.3-2.7GHz | 4-8GB | 500GB-1TB | Non-Retina |

### 2013 MacBook Pro Models

| Code | Model Identifier | Device | Processor | RAM | Storage | Notes |
|------|------------------|--------|-----------|-----|---------|-------|
| F* | MacBookPro10,1 | MacBook Pro 15" Retina Early 2013 | i7 2.4-2.8GHz | 8-16GB | 256-768GB SSD | |
| G* | MacBookPro10,2 | MacBook Pro 13" Retina Late 2012/Early 2013 | i5/i7 | 8-16GB | 128-768GB SSD | |

## iPhone Model Codes

### iPhone 7 (2016)

| Code | Model Identifier | Device | Storage | Color | Carrier | Notes |
|------|------------------|--------|---------|-------|---------|-------|
| HG7H | iPhone9,1 | iPhone 7 4.7" | 32/128/256GB | Various | GSM | A10 Fusion, 2GB RAM |
| MN* | iPhone9,3 | iPhone 7 4.7" | 32/128/256GB | Various | CDMA | A10 Fusion, 2GB RAM |

### iPhone 7 Plus (2016)

| Code | Model Identifier | Device | Storage | RAM | Notes |
|------|------------------|--------|---------|-----|-------|
| NG* | iPhone9,2 | iPhone 7 Plus 5.5" | 32/128/256GB | 3GB | Dual camera |
| NF* | iPhone9,4 | iPhone 7 Plus 5.5" | 32/128/256GB | 3GB | CDMA variant |

## iPad Model Codes

### iPad (2021+) - New Randomized Format

New 10-character serials (like K4PMWCGJT4) cannot be decoded. Use Apple Check Coverage or browser automation for identification.

## Common Patterns

### Last Character (Storage/Config)
- **1, 2, 3**: Often indicate storage tiers (32/128/256GB) or configuration variants
- **H, K, L**: Common in iPhone storage encoding
- **Q, R, S**: Common in Mac configuration encoding

### Color Encoding (iPhones)
Model codes often embed color information, but mappings vary by generation:
- Space Gray, Silver, Gold, Rose Gold variants use different letter combinations
- (PRODUCT)RED and Jet Black introduced additional codes

## Model Identifier Patterns

### Mac Format
- **MacBookPro{X},{Y}**: X = generation, Y = size/variant
  - MacBookPro10,1 = 15" Retina Mid 2012-Early 2013
  - MacBookPro10,2 = 13" Retina Late 2012-Early 2013

### iPhone Format  
- **iPhone{X},{Y}**: X = chip generation, Y = variant
  - iPhone9,1 = iPhone 7 (GSM)
  - iPhone9,3 = iPhone 7 (CDMA)

## Data Sources

1. **EveryMac.com** - Most comprehensive Mac database
2. **The Apple Wiki** - Community-maintained device specifications
3. **Apple Support Pages** - Official model identifier listings
4. **Repair Databases** - Real-world mappings from service providers

## Limitations

- **Incomplete**: Many model codes are undocumented
- **Regional Variants**: Same model may have different codes by region/carrier
- **New Format**: Post-2021 serials are randomized and cannot be decoded
- **Updates**: Apple occasionally reuses or changes code patterns

For unknown codes, web lookup via EveryMac or Apple Support is required.

### references/serial-format.md

# Apple Serial Number Formats

## Old Format (11-12 characters, pre-2021)

Applies to all Apple hardware: Macs, iPhones, iPads, iPods, Apple Watch, Apple TV.

Structure (12-char): `PPP Y W D III MMMM`

| Position | Length | Meaning |
|----------|--------|---------|
| 1-3 | 1-3 | Manufacturing location code |
| 4 | 1 | Year + half of manufacture |
| 5 | 1 | Week within the half-year |
| 6 | 1 | Day/production refinement |
| 7-8 | 2-3 | Unique device identifier |
| 9-12 | 4 | Model: chars 9-11 = model+color, char 12 = config/storage |

### Manufacturing Location Codes (position 1-3)

Sources: Beetstech, Techable, Apple Community, MacRumors

| Code | Location |
|------|----------|
| FC | Fountain Colorado, USA |
| F | Fremont, California, USA |
| XA, XB, QP, G8 | USA |
| RN | Mexico |
| GQ | Foxconn, Brazil |
| CK | Cork, Ireland |
| VM | Foxconn, Pardubice, Czech Republic |
| SG, E | Singapore |
| MB | Malaysia |
| PT, CY | Korea |
| EE, QT, UV | Taiwan |
| FK, F1, F2 | Foxconn, Zhengzhou, China |
| F7, 1C, 4H, WQ | China |
| W8 | Shanghai, China |
| DL, DM | Foxconn, China |
| DN | Foxconn, Chengdu, China |
| DX | Foxconn, Zhengzhou, China |
| YM, 7J | Hon Hai/Foxconn, China |
| C0, C02, C07, C17 | Tech Com/Quanta, China |
| C3 | Foxconn, Shenzhen, China |
| C6, C6K | Foxconn, Zhengzhou, China |
| C7 | Pentragon, Shanghai, China |
| G0 | Pegatron, Shanghai, China |
| G6 | Foxconn, Shenzhen, China |
| J2 | Pegatron, Shanghai, China |
| H0, HN | Foxconn, India |
| RM | Refurbished/Remanufactured |

### Year Codes (position 4)

Each letter represents one half-year. Letters A, B, E, I, O, U are skipped.

| Code | Period | Code | Period |
|------|--------|------|--------|
| C | 2010 H1 | D | 2010 H2 |
| F | 2011 H1 | G | 2011 H2 |
| H | 2012 H1 | J | 2012 H2 |
| K | 2013 H1 | L | 2013 H2 |
| M | 2014 H1 | N | 2014 H2 |
| P | 2015 H1 | Q | 2015 H2 |
| R | 2016 H1 | S | 2016 H2 |
| T | 2017 H1 | V | 2017 H2 |
| W | 2018 H1 | X | 2018 H2 |
| Y | 2019 H1 | Z | 2019 H2 |

### Week Codes (position 5)

Represents week within the half-year (1-27). For H2 devices, add 26 to get actual week of year.
Letters A, B, E, I, O, S, U are skipped.

| Code | Week | Code | Week | Code | Week |
|------|------|------|------|------|------|
| 1 | 1 | C | 10 | P | 20 |
| 2 | 2 | D | 11 | Q | 21 |
| 3 | 3 | F | 12 | R | 22 |
| 4 | 4 | G | 13 | T | 23 |
| 5 | 5 | H | 14 | V | 24 |
| 6 | 6 | J | 15 | W | 25 |
| 7 | 7 | K | 16 | X | 26 |
| 8 | 8 | L | 17 | Y | 27 |
| 9 | 9 | M | 18 | | |
| | | N | 19 | | |

### iPhone-Specific (last 4 characters)

For iPhones, the last 4 digits encode additional info:
- Characters 9-11: model + color
- Character 12: storage capacity

These codes are model-specific and not fully publicly documented. Use web lookup for exact mapping.

## New Format (randomized, 2021+)

Starting in 2021, Apple switched to randomized serial numbers (typically 10 characters). These have NO decodable structure — web lookup is the only option.

## Identifying the Format

- **11-12 characters, 4th char is a letter C-Z** → Old format (decodable)
- **10 characters** → New randomized format (2021+)
- **15 digits** → IMEI, not a serial number

## Useful Lookup URLs

- EveryMac (Macs): `https://everymac.com/ultimate-mac-lookup/?search_keywords=SERIAL`
- Apple Coverage: `https://checkcoverage.apple.com/`
- Beetstech: `https://beetstech.com/apple-device-lookup`
- IMEI.info: `https://www.imei.info/apple-sn-check/?sn=SERIAL`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "siatrial",
  "slug": "apple-serial-lookup",
  "displayName": "Apple Serial Lookup",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770501403155,
    "commit": "https://github.com/openclaw/skills/commit/cc5a951355f130d96fa596cfe8f50c08f280c9d4"
  },
  "history": []
}
```

### scripts/decode_serial.py

```python
#!/usr/bin/env python3
"""Decode Apple serial numbers (old 12-character format).
Usage: python3 decode_serial.py <serial_number>
"""

import sys
import json

# Manufacturing location codes (first 1-3 characters)
# Sources: Beetstech, Techable, Apple Community, MacRumors
LOCATIONS = {
    # USA
    "FC": "Fountain Colorado, USA",
    "F": "Fremont, California, USA",
    "XA": "USA",
    "XB": "USA",
    "QP": "USA",
    "G8": "USA",
    # Americas
    "RN": "Mexico",
    "GQ": "Foxconn, Brazil",
    # Europe
    "CK": "Cork, Ireland",
    "VM": "Foxconn, Pardubice, Czech Republic",
    # Asia-Pacific
    "SG": "Singapore",
    "E": "Singapore",
    "MB": "Malaysia",
    "PT": "Korea",
    "CY": "Korea",
    "EE": "Taiwan",
    "QT": "Taiwan",
    "UV": "Taiwan",
    # China - Foxconn
    "FK": "Foxconn, Zhengzhou, China",
    "F1": "Foxconn, Zhengzhou, China",
    "F2": "Foxconn, Zhengzhou, China",
    "F7": "China",
    "DL": "Foxconn, China",
    "DM": "Foxconn, China",
    "DN": "Foxconn, Chengdu, China",
    "D2": "Foxconn, China",
    "DX": "Foxconn, Zhengzhou, China",
    "D2": "Foxconn, China",
    "C3": "Foxconn, Shenzhen, China",
    "C6": "Foxconn, Zhengzhou, China",
    "C6K": "Foxconn, Zhengzhou, China",
    # China - Quanta
    "C0": "Tech Com/Quanta, China",
    "C02": "Quanta, Shanghai, China",
    "C07": "Quanta, Shanghai, China",
    "C17": "Quanta, Shanghai, China",
    # China - Pegatron
    "G0": "Pegatron, Shanghai, China",
    "G6": "Foxconn, Shenzhen, China",
    "J2": "Pegatron, Shanghai, China",
    # China - Other
    "C7": "Pentragon, Shanghai, China",
    "W8": "Shanghai, China",
    "YM": "Hon Hai/Foxconn, China",
    "7J": "Hon Hai/Foxconn, China",
    "1C": "China",
    "4H": "China",
    "WQ": "China",
    # India
    "H0": "Foxconn, India",
    "HN": "Foxconn, India",
    # Other
    "RM": "Refurbished/Remanufactured",
}

# Year codes (4th character) - each letter = one half-year
# Letters I, O, U are skipped. S IS used (= 2016 H2).
# Source: Beetstech, Techable, multiple repair sites
YEAR_CODES = {
    "C": (2010, "H1"), "D": (2010, "H2"),
    "F": (2011, "H1"), "G": (2011, "H2"),
    "H": (2012, "H1"), "J": (2012, "H2"),
    "K": (2013, "H1"), "L": (2013, "H2"),
    "M": (2014, "H1"), "N": (2014, "H2"),
    "P": (2015, "H1"), "Q": (2015, "H2"),
    "R": (2016, "H1"), "S": (2016, "H2"),
    "T": (2017, "H1"), "V": (2017, "H2"),
    "W": (2018, "H1"), "X": (2018, "H2"),
    "Y": (2019, "H1"), "Z": (2019, "H2"),
}

# Week codes (5th character)
# 1-9 = weeks 1-9, then letters (skipping A,B,E,I,O,S,U)
# For H2 devices, add 26 to get actual week of year
WEEK_CODES = {
    "1": 1, "2": 2, "3": 3, "4": 4, "5": 5,
    "6": 6, "7": 7, "8": 8, "9": 9,
    "C": 10, "D": 11, "F": 12, "G": 13, "H": 14,
    "J": 15, "K": 16, "L": 17, "M": 18, "N": 19,
    "P": 20, "Q": 21, "R": 22, "T": 23, "V": 24,
    "W": 25, "X": 26, "Y": 27,
}


def get_location(serial):
    """Try 3-char, then 2-char, then 1-char prefix for location."""
    for length in (3, 2, 1):
        prefix = serial[:length]
        if prefix in LOCATIONS:
            return prefix, LOCATIONS[prefix]
    return serial[:3], "Unknown"


# Model code database - basic mappings compiled from various sources
# Format: model_code -> (model_identifier, device_name, ram, storage_options, notes)
MODEL_CODES = {
    # MacBook Pro 2012-2013
    "DKQ": ("MacBookPro10,1", "MacBook Pro 15\" Retina Mid-2012", "8-16GB", "256-768GB SSD", "First Retina MacBook Pro"),
    "DL4": ("MacBookPro9,1", "MacBook Pro 15\" Mid-2012", "4-8GB", "500GB-1TB HDD", "Non-Retina"),
    "F": ("MacBookPro10,1", "MacBook Pro 15\" Retina Early 2013", "8-16GB", "256-768GB SSD", ""),
    "G": ("MacBookPro10,2", "MacBook Pro 13\" Retina", "8-16GB", "128-768GB SSD", "Late 2012/Early 2013"),
    
    # iPhone 7 (2016)
    "HG7": ("iPhone9,1", "iPhone 7 4.7\"", "2GB", "32/128/256GB", "GSM, A10 Fusion"),
    "MN": ("iPhone9,3", "iPhone 7 4.7\"", "2GB", "32/128/256GB", "CDMA, A10 Fusion"),
    "NG": ("iPhone9,2", "iPhone 7 Plus 5.5\"", "3GB", "32/128/256GB", "Dual camera"),
    "NF": ("iPhone9,4", "iPhone 7 Plus 5.5\"", "3GB", "32/128/256GB", "CDMA variant"),
}


def lookup_model_info(model_code):
    """Look up model information from the model code (last 3-4 chars)."""
    if not model_code:
        return None
    
    # Try exact match first
    if model_code in MODEL_CODES:
        return MODEL_CODES[model_code]
    
    # Try prefix matches for partial codes (e.g., "DKQ" matches "DKQ2")
    for length in range(min(len(model_code), 3), 0, -1):
        prefix = model_code[:length]
        if prefix in MODEL_CODES:
            return MODEL_CODES[prefix]
    
    return None


def decode_old_format(serial):
    serial = serial.upper().strip()
    result = {"serial": serial, "format": "old_12char", "length": len(serial)}

    loc_code, loc_name = get_location(serial)
    result["manufacturing_location"] = {"code": loc_code, "name": loc_name}

    year_char = serial[3]
    week_char = serial[4]
    day_char = serial[5] if len(serial) > 5 else "?"

    if year_char in YEAR_CODES:
        year, half = YEAR_CODES[year_char]
        if week_char in WEEK_CODES:
            week_in_half = WEEK_CODES[week_char]
            if half == "H2":
                actual_week = week_in_half + 26
            else:
                actual_week = week_in_half

            half_label = "Jan-Jun" if half == "H1" else "Jul-Dec"
            result["manufacture_date"] = {
                "year": year,
                "half": half,
                "week_code": week_char,
                "week_number": actual_week,
                "day_code": day_char,
                "estimated": f"~Week {actual_week}, {half_label} {year}",
            }
        else:
            result["manufacture_date"] = {
                "year": year, "half": half,
                "week_code": week_char, "error": "Unknown week code"
            }
    else:
        result["manufacture_date"] = {
            "year_code": year_char, "error": "Unknown year code"
        }

    # Model code analysis (last 3-4 characters)
    model_code = serial[8:11] if len(serial) >= 11 else "?"
    config_code = serial[11:] if len(serial) > 11 else "?"
    last_four = serial[-4:] if len(serial) >= 12 else serial[-3:]
    
    result["model_code"] = model_code
    result["config_code"] = config_code
    result["last_four"] = last_four

    # Try to identify the specific model
    model_info = lookup_model_info(model_code) or lookup_model_info(last_four)
    if model_info:
        identifier, device, ram, storage, notes = model_info
        result["device_info"] = {
            "model_identifier": identifier,
            "device_name": device,
            "ram": ram,
            "storage_options": storage,
            "notes": notes
        }
    else:
        result["device_info"] = {
            "status": "Unknown model code - use web lookup for identification"
        }

    return result


def detect_format(serial):
    """Detect old (11-12 char decodable) vs new (randomized) format."""
    serial = serial.strip().upper()
    if len(serial) in (11, 12):
        # Check if 4th char is a valid year code
        if len(serial) >= 4 and serial[3] in YEAR_CODES:
            return "old"
        # Even without known year code, 12-char is likely old format
        if len(serial) == 12:
            return "old"
    if len(serial) == 10:
        return "new"  # Post-2021 randomized
    return "unknown"


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: decode_serial.py <serial_number>"}))
        sys.exit(1)

    serial = sys.argv[1].strip().upper()
    fmt = detect_format(serial)

    if fmt == "old":
        result = decode_old_format(serial)
    elif fmt == "new":
        result = {
            "serial": serial,
            "format": "new_randomized",
            "length": len(serial),
            "note": "Post-2021 randomized serial. Cannot decode locally — use web lookup for device identification.",
        }
    else:
        result = {
            "serial": serial,
            "format": "unknown",
            "length": len(serial),
            "note": f"Unrecognized format ({len(serial)} chars). Verify the serial number is correct.",
        }

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

