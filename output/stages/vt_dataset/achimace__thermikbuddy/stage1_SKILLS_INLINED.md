---
name: soaring-weather
description: Segelflug- und Thermikvorhersage mit Thermik-Score (0-10). Nutze diesen Skill wenn der User nach Segelflugwetter, Thermik, Streckenflugbedingungen, Flugwetter fuer Segelflieger oder Gleitschirmflieger fragt - auch indirekt wie "lohnt sich Samstag fliegen?", "wie wird die Thermik?", "Segelflugwetter Wochenende?" oder "kann ich am Sonntag einen Streckenflug machen?" oder "Wettercheck Werdenfels". Der Skill ruft Open-Meteo (ICON-D2) ab und liefert eine Profi-Einschaetzung mit Tagesablauf, Steigwerten, Basishöhe, Alpen-Besonderheiten (Foehn, Hangflug) und Warnungen.
version: 2.0.0
---

# Soaring Weather – Thermikvorhersage für Segelflieger v2.0

Scoring-Engine mit 11 gewichteten Parametern inkl. Windscherung, Höhenfeuchte,
Föhn-Erkennung, Hangflug-Bonus und Gewittersicherheits-Cap.

## Schritt 1: Region erfragen

```bash
python3 {baseDir}/scripts/run_forecast.py --list-regions
```

Stelle dem User die Optionen zur Auswahl:

> Für welche Region möchtest du die Thermikvorhersage?
> 1. 🏔️ Werdenfels / Bayerischer Alpenordrand
> 2. 🏔️ Inntal / Nordtiroler Alpen
> 3. ⛰️ Schwäbische Alb
> 4. 🌲 Schwarzwald
> 5. 🌾 Norddeutsches Flachland
> 6. 📍 Eigene Koordinaten eingeben

Falls der User bereits eine Region nennt, überspringe die Frage.

## Schritt 2: Vorhersage abrufen

```bash
python3 {baseDir}/scripts/run_forecast.py --region <region_id> [--days 3]
```

Oder mit eigenen Koordinaten:

```bash
python3 {baseDir}/scripts/run_forecast.py --lat <lat> --lon <lon> --name "Name"
```

Das Script gibt JSON auf stdout aus, Logs auf stderr.

## Schritt 3: Ergebnis formatieren

### Tagesübersicht (pro Tag)

```
[Emoji] THERMIK-VORHERSAGE – [Standortname]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📅 [Wochentag], [Datum]
🏆 SCORE: [X]/10 — [Label]

🌡️ Thermik-Kern:
   Steigwerte: ~[X] m/s | Basis: [X]m MSL | BLH: [X]m AGL
   CAPE max: [X] J/kg

💨 Wind: ⌀[X] km/h | Windscherung: [X] km/h (10m→850hPa)
💧 Höhenluft (700hPa): [X]% r.F. → [trocken/normal/feucht]
🌍 Boden: [Feuchte-Bewertung]

[🏔️ Hangflug-Bonus: +X Punkte – Nordwindlage günstig]  ← nur wenn relevant
[⚠️ Warnungen]

📊 Tagesablauf:
   09-12: [◉◉◉◎◎] ~[X]m/s · BLH [X]m
   12-15: [◉◉◉◉◎] ~[X]m/s · BLH [X]m
   15-18: [◉◉◉◉◉] ~[X]m/s · BLH [X]m
   18-20: [◉◉◎◎◎] ~[X]m/s · BLH [X]m
```

### Score-Emoji und Labels
- 0–2:  ❌ Kein Segelflugwetter
- 2–4:  🌥️ Eingeschränkt
- 4–6:  ⛅ Ordentlicher Tag
- 6–8:  ☀️ Guter Tag
- 8–10: 🔥 Hammertag!

### Wichtige Warnungstypen
- 🔴 FÖHN: Score gecappt, Turbulenz am Alpenrand
- 🔴 Gewittergefahr (CAPE >2000 oder LI <-6): Score hard cap bei 4.5
- 🔴 Cb-Gefahr: Feuchte 700hPa >65% + CAPE >800 → Score -2
- ⚠️ Überentwicklung: Früh starten, 14:00 landen
- ⚠️ Windscherung >30 km/h: Thermikschläuche destabilisiert

### Hangflug-Bonus (nur Alpen)
Wird angezeigt wenn Score >0 Bonus. Erkläre kurz die Windrichtung.
Kein Bonus bei Föhn oder Niederschlag.

## Schritt 4: Links anbieten

Am Ende immer:
- DHV Wetter: https://www.dhv.de/wetter/dhv-wetter/
- SkySight: https://skysight.io
- TopMeteo: https://europe.topmeteo.eu/de/
- DWD Segelflug: https://www.dwd.de/DE/fachnutzer/luftfahrt/kg_segel/segel_node.html
- Soaringmeteo (WRF 2km): https://soaringmeteo.org/v2
- aufwin.de: https://aufwin.de

## Parameter-Details

→ Siehe `{baseDir}/references/scoring_params.md` für alle Schwellwerte,
  Gewichte, Formeln und Regionstypen.

## Kurzübersicht Scoring-Parameter

| Parameter              | Gewicht | Besonderheit                          |
|------------------------|---------|---------------------------------------|
| Grenzschichthöhe BLH   | 18%     | Wichtigster Einzelparameter           |
| CAPE                   | 12%     | Hard cap bei >2000 J/kg               |
| Bewölkung low+mid      | 12%     | Cu-Thermik-Bonus bei 15–50%           |
| Direkte Strahlung      | 10%     | Antrieb der Thermik                   |
| Lifted Index           | 8%      | Hard cap bei <-6                      |
| Wind 10m               | 8%      | Zu stark = schlecht                   |
| Bodenfeuchte           | 8%      | Trockener Boden = bessere Thermik     |
| **Windscherung →850hPa** | **7%** | **NEU: zerzaust Thermikschläuche**    |
| **RH 700hPa**          | **7%**  | **NEU: Cb-Früherkennung**             |
| Vortages-Regen         | 5%      | —                                     |
| Spread T-Td            | 5%      | Wolkenbasishöhe                       |

## [Additional Markdown]

### references/scoring_params.md

# Scoring-Parameter Referenz – Erweitert v2.0

## Gewichtete Parameter (0–10 Gesamtscore)

| # | Parameter | Gewicht | Quelle | Invertiert? | Neu? |
|---|-----------|---------|--------|-------------|------|
| 1 | CAPE (J/kg) | 12% | Open-Meteo | Nein | — |
| 2 | Grenzschichthöhe BLH (m AGL) | 18% | Open-Meteo | Nein | — |
| 3 | Lifted Index | 8% | Open-Meteo | Nein | — |
| 4 | Bewölkung low+mid (%) | 12% | Open-Meteo | Ja | — |
| 5 | Wind 10m (km/h) | 8% | Open-Meteo | Ja | — |
| 6 | Temperatur-Spread T-Td (°C) | 5% | Berechnet | Nein | — |
| 7 | Direkte Strahlung (W/m²) | 10% | Open-Meteo | Nein | — |
| 8 | Bodenfeuchte 0-1cm (m³/m³) | 8% | Open-Meteo | Ja | — |
| 9 | Vortages-Regen (mm) | 5% | Open-Meteo | Ja | — |
| 10 | **Windscherung 10m→850hPa** | **7%** | Open-Meteo | Ja | ✅ |
| 11 | **Relative Feuchte 700hPa (%)** | **5%** | Open-Meteo | Ja | ✅ |
| 12 | **Hangflug-Bonus** | **+0–2** | Berechnet | Nein | ✅ |

Gesamt-Basisgewichte: 100% → Score 0–10
Hangflug-Bonus additiv (kann Score auf max 10 erhöhen).

---

## Neue Parameter – Details

### Windscherung (10m → 850 hPa)
Windscherung = Differenz Windgeschwindigkeit/Richtung zwischen 10m und ~1500m MSL (850hPa).
Starke Scherung destabilisiert Thermikschläuche und erhöht Turbulenzen.

```python
shear_ms = sqrt((u850-u10)**2 + (v850-v10)**2)  # in m/s
shear_kmh = shear_ms * 3.6
```

Bewertung:
- Excellent: 0–8 km/h → ruhige Thermikschläuche
- Good:      8–15 km/h
- OK:        15–22 km/h → etwas zerzaust
- Poor:      22–30 km/h → schwierig
- Very Poor: >30 km/h → unfliegbar für Thermik

### Relative Feuchte 700 hPa (~3000m MSL)
Trockene Luftmassen in mittleren Niveaus fördern tiefe, scharfe Cu-Basis und starke Thermik.
Nasse Luft → Überentwicklungsrisiko, Absoaken, Cb-Gefahr.

Bewertung:
- Excellent: <25% → sehr trockene Luft, perfekte Cu-Thermik
- Good:      25–40%
- OK:        40–55% → normal
- Poor:      55–70% → Überentwicklungsrisiko steigt
- Very Poor: >70% → Cb/Gewitter wahrscheinlich (Warnung!)

**Kombinations-Warnung:** Feuchte 700hPa >65% UND CAPE >800 J/kg → 🔴 GEWITTERGEFAHR

### Hangflug-Bonus (nur Alpenregionen)
Berechnet anhand von Windrichtung und Geländeausrichtung.
Für Werdenfels: Nordalpenkamm verläuft etwa West-Ost.

```
Hangwindrichtungen (Werdenfels):
  Nord (330–030°): Nordhangaufwind am Alpenrand → moderater Bonus
  Süd (150–210°): Föhn-Situation → kein Bonus (Föhn-Check dominant)
  
Hangflug-Score:
  Wind 15–35 km/h AUS optimaler Richtung: +1.5
  Wind 35–50 km/h AUS optimaler Richtung: +1.0 (stärker, aber nutzbar)
  Wind <15 km/h:                          +0   (zu schwach)
  Wind >50 km/h:                          +0   (zu stark, gefährlich)
  Kein Regen, kein Föhn:                  Voraussetzung
```

---

## Bestehende Parameter – Schwellwerte (unverändert)

### CAPE (Convective Available Potential Energy)
- Poor: 0–50 J/kg
- OK: 50–150 J/kg
- Good: 150–400 J/kg
- Very Good: 400–900 J/kg
- Excellent: 900–1500 J/kg
- **Gewitterwarnung:** >2000 J/kg

### Grenzschichthöhe (BLH)
- Poor: 0–500m → kaum Thermik
- OK: 500–1000m → schwache Platzrundthermik
- Good: 1000–1800m → solide Thermik, 30–50km Strecken
- Very Good: 1800–2500m → gute Streckenbedingungen
- Excellent: 2500–4000m → Hammertag, lange Strecken

### Lifted Index
- Poor: >2 → stabile Schichtung
- OK: 0 bis 2 → schwach labil
- Good: -2 bis 0 → gute Labilität
- Very Good: -4 bis -2 → starke Labilität
- Excellent: -8 bis -4 → sehr starke Konvektion
- **Gewitterwarnung:** <-6

---

## Föhn-Erkennung (Alpen)

Föhn macht Segelflug schwierig bis unmöglich – trotz optisch gutem Wetter.

```python
foehn_detected = (
    wind_dir_10m in (150..240)  # Südwind am Boden
    AND wind_speed_10m > 25 km/h
    AND (T_2m - T_dewpoint) > 8°C   # sehr trockene Luft
    AND precip_24h < 0.5mm          # kein Regen (Föhnschlier)
)
```

Bei Föhn:
- Score-Malus: -3 Punkte (Minimum 0)
- Warnung: 🔴 FÖHN – Turbulenz am Alpenrand, Böen möglich
- Hangflug-Bonus wird NICHT angewandt

---

## Überentwicklungs-Warnung (Alpen)

```python
overdev_risk = (
    cape > 600
    AND rh_700 > 55
    AND cloud_cover_mid > 30
    AND blh > 2000
)
```

- Moderat: ⚠️ Überentwicklung möglich – früh starten, 14:00 landen
- Hoch:    🔴 Cb-Gefahr – Gewitterentwicklung wahrscheinlich

---

## Steigwert-Schätzung (erweitert)

```
w ≈ √(2·CAPE) × 0.04 × BLH_factor × CloudCover_factor × Wind_factor × Shear_factor
```

- BLH_factor:   min(BLH/2000, 1.5)
- CC_factor:    max(0.3, 1.0 - CC_low/150)
- Wind_factor:  max(0.3, 1.0 - max(0, Wind-15)/40)
- Shear_factor: max(0.5, 1.0 - shear_kmh/60)  ← NEU
- Ergebnis: 0–5 m/s, typisch 0.8–2.5 m/s

## Wolkenbasis-Schätzung (unverändert)

```
Basis_MSL = Platzhöhe + (T - Td) × 125 m/°C
```

---

## Datenquellen

- **Open-Meteo API**: Kostenlos, ICON-D2 (2km Auflösung), ICON-EU Fallback
  - Neue Felder: `windspeed_850hpa`, `winddirection_850hpa`, `relativehumidity_700hpa`
  - u/v-Komponenten für Scherungsberechnung: `u_component_of_wind_10m`, `u_component_of_wind_850hpa`
- **DHV Wetter**: Meteorologe Volker Schwaniz, 2× täglich


## [Inlined Source Files]

### .clawhub/origin.json

```json
{
  "version": 1,
  "registry": "https://clawhub.ai",
  "slug": "thermikbuddy",
  "installedVersion": "1.0.2",
  "installedAt": 1771959318370
}
```

### _meta.json

```json
{
  "owner": "achimace",
  "slug": "thermikbuddy",
  "displayName": "ThermikBuddy",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771972067373,
    "commit": "https://github.com/openclaw/skills/commit/0a8a8ed5ab21c10b4870d544a4b77d9461692df6"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771863758659,
      "commit": "https://github.com/openclaw/skills/commit/6ad06d9fc507752bf350f4b09ee14c8389a60ae5"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771626247018,
      "commit": "https://github.com/openclaw/skills/commit/1b668063189b335aafe37c8b0e6853e5697ff026"
    }
  ]
}
```

### scripts/dhv_parser.py

```python
"""
dhv_parser.py – Liest DHV-Wetterinfos und generiert Warnungen/Score-Mods.
"""

import urllib.request
import re
from datetime import datetime

DHV_URL = "https://www.dhv.de/wetter/dhv-wetter/"

# Einfaches Mapping von Skill-Regionen auf DHV-Überschriften (Teilstrings)
REGION_MAP = {
    "werdenfels": "Alpen",  # Bayerischer Alpenrand -> Alpen allgemein? DHV unterscheidet oft Nordalpen
    "inntal": "Alpen",
    "schwaebische_alb": "Mittelgebirge",
    "schwarzwald": "Mittelgebirge",
    "norddeutschland": "Flachland", # Oder Mittelgebirge/Nordhälfte
}

# Keywords, die den Score massiv drücken (Hard Cap auf "nicht fliegbar" oder "eingeschränkt")
KILLER_PHRASES = [
    "nicht fliegbar",
    "kein flugwetter",
    "dauerregen",
    "sturm",
    "orkam",
    "schneefall",
    "gewitter",
    "unfliegbar",
]

BAD_PHRASES = [
    "regenschauer",
    "regen",
    "böig",
    "föhn",
    "starkwind",
    "bedeckt",
    "abschirmung",
]

def fetch_dhv_text():
    try:
        req = urllib.request.Request(DHV_URL, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            html = response.read().decode('utf-8', errors='ignore')
        return html
    except Exception as e:
        print(f"[WARN] DHV-Fetch failed: {e}")
        return ""

def analyze_dhv(region_id: str):
    """
    Analysiert DHV-Text für eine Region.
    Gibt zurück: {
        "text_snippet": "...", 
        "score_modifier": -5.0 (Abzug), 
        "cap": 10.0 (Max Score),
        "warning": "DHV: Regen gemeldet"
    }
    """
    html = fetch_dhv_text()
    if not html:
        return None

    # Suche grob nach dem Bereich für die Region (sehr heuristisch, da HTML-Parsing ohne bs4 schwer ist)
    # DHV gliedert oft in "Alpenraum", "Mittelgebirge", "Norddeutschland"
    
    dhv_region_keyword = REGION_MAP.get(region_id, "Deutschland")
    
    # Extrahiere Text (entferne HTML-Tags grob)
    # Wir suchen nach Abschnitten. Das ist ohne bs4 fragil, aber wir versuchen es.
    # Suche nach <h3>...Keyword...</h3> und nimm den Text danach bis zum nächsten <h3>
    
    pattern = re.compile(r'<h3>(.*?)' + re.escape(dhv_region_keyword) + r'(.*?)</h3>(.*?)(?=<h3>|<div class="news-list-view">|$)', re.DOTALL | re.IGNORECASE)
    match = pattern.search(html)
    
    if not match:
        return None
        
    content = match.group(3)
    # Tags entfernen
    text = re.sub('<[^<]+?>', ' ', content).strip()
    text = re.sub(r'\s+', ' ', text)
    
    # Analyse
    text_lower = text.lower()
    
    cap = 10.0
    mod = 0.0
    warnings = []
    
    # Killer-Phrasen (machen den Tag quasi unfliegbar)
    for phrase in KILLER_PHRASES:
        if phrase in text_lower:
            cap = 2.0  # Max Score: Eingeschränkt/Nicht fliegbar
            warnings.append(f"DHV-Warnung: '{phrase}'")
            mod -= 5.0
            
    # Schlechte Phrasen (verschlechtern den Score)
    for phrase in BAD_PHRASES:
        if phrase in text_lower:
            mod -= 1.5
            if cap > 6.0: cap = 6.0 # Max "Ordentlich"
            warnings.append(f"DHV-Hinweis: '{phrase}'")

    return {
        "text_snippet": text[:200] + "..." if len(text) > 200 else text,
        "score_modifier": mod,
        "score_cap": cap,
        "warnings": list(set(warnings)) # Unique
    }

if __name__ == "__main__":
    import sys
    region = sys.argv[1] if len(sys.argv) > 1 else "werdenfels"
    print(analyze_dhv(region))
```

### scripts/diag_params.py

```python
import urllib.request
import json

# URL für Werdenfels (47.5, 11.1)
# Teste verschiedene Modelle und Variablennamen
models = ["icon_d2", "ecmwf_ifs04", "gfs_seamless"]
vars = ["boundary_layer_height", "cape", "lifted_index"]

print("--- Diagnose Start ---")

for model in models:
    print(f"\nPrüfe Modell: {model}")
    url = f"https://api.open-meteo.com/v1/forecast?latitude=47.5&longitude=11.1&hourly={','.join(vars)}&models={model}&forecast_days=1"
    
    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
            
            # Check hourly data
            hourly = data.get("hourly", {})
            for var in vars:
                values = hourly.get(var, [])
                # Zeige die ersten 5 Werte (nicht null)
                non_zero = [v for v in values if v is not None and v > 0]
                print(f"  {var}: {len(non_zero)}/{len(values)} Werte > 0. Bsp: {values[:3]}")
                
    except Exception as e:
        print(f"  Fehler bei {model}: {e}")

print("\n--- Diagnose Ende ---")
```

### scripts/fetcher.py

```python
"""
fetcher.py – Open-Meteo API Abruf für Segelflug-Wettervorhersage
Ruft ICON-D2 (2km) mit erweiterten Parametern inkl. Windscherung und Höhenfeuchte ab.
Nutzt GFS als Fallback für fehlende Parameter (BLH, CAPE).
"""

import json
import urllib.request
import urllib.parse
from datetime import datetime, timedelta
import sys

# Regionen-Konfiguration
REGIONS = {
    "werdenfels": {
        "name": "Werdenfels / Bayerischer Alpenordrand",
        "emoji": "🏔️",
        "lat": 47.50,
        "lon": 11.10,
        "elevation_m": 705,      # Flugplatz Peißenberg
        "type": "alpine",
        "terrain_bearing": 270,  # Alpenrandkamm: West-Ost (Hangflug aus Nord)
        "dhv_region": "nordalpen",
    },
    "inntal": {
        "name": "Inntal / Nordtiroler Alpen",
        "emoji": "🏔️",
        "lat": 47.27,
        "lon": 11.40,
        "elevation_m": 560,
        "type": "alpine",
        "terrain_bearing": 270,
        "dhv_region": "nordalpen",
    },
    "schwaebische_alb": {
        "name": "Schwäbische Alb",
        "emoji": "⛰️",
        "lat": 48.40,
        "lon": 9.50,
        "elevation_m": 760,
        "type": "mittelgebirge",
        "terrain_bearing": 230,
        "dhv_region": "deutschland",
    },
    "schwarzwald": {
        "name": "Schwarzwald",
        "emoji": "🌲",
        "lat": 48.30,
        "lon": 8.10,
        "elevation_m": 900,
        "type": "mittelgebirge",
        "terrain_bearing": 270,
        "dhv_region": "deutschland",
    },
    "norddeutschland": {
        "name": "Norddeutsches Flachland",
        "emoji": "🌾",
        "lat": 53.00,
        "lon": 10.00,
        "elevation_m": 50,
        "type": "flachland",
        "terrain_bearing": None,
        "dhv_region": "deutschland",
    },
}


def list_regions():
    result = []
    for key, r in REGIONS.items():
        result.append({
            "id": key,
            "name": r["name"],
            "emoji": r["emoji"],
            "type": r["type"],
        })
    return result


def fetch_forecast(lat: float, lon: float, days: int = 3) -> dict:
    """
    Ruft Open-Meteo ICON-D2 und GFS ab und merged die Ergebnisse.
    Gibt stündliche Daten für die nächsten `days` Tage zurück.
    """
    
    # Korrigierte Parameter-Namen nach Open-Meteo Standard
    hourly_vars = [
        # Boden
        "temperature_2m",
        "dewpoint_2m",
        "precipitation",
        "cloud_cover",
        "cloud_cover_low",
        "cloud_cover_mid",
        "cloud_cover_high",
        "wind_speed_10m",
        "wind_direction_10m",
        "direct_radiation",
        "soil_moisture_0_to_1cm",
        
        # Instabilität / Grenzschicht (oft modellabhängig)
        "cape",
        "lifted_index",
        "boundary_layer_height",
        "convective_inhibition",
        
        # Druckniveaus
        "wind_speed_850hPa",
        "wind_direction_850hPa",
        "wind_speed_700hPa",
        "wind_direction_700hPa",
        
        "relative_humidity_700hPa",
        "relative_humidity_850hPa",
        
        "temperature_850hPa",
        "temperature_700hPa",
        "geopotential_height_850hPa"
    ]

    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": ",".join(hourly_vars),
        "daily": "precipitation_sum",
        "forecast_days": days,
        "models": "icon_d2,gfs_seamless", # Hole BEIDE Modelle
        "timezone": "Europe/Berlin",
        "wind_speed_unit": "kmh",
        "timeformat": "iso8601",
    }

    base_url = "https://api.open-meteo.com/v1/forecast"
    query_string = urllib.parse.urlencode(params)
    url = f"{base_url}?{query_string}"

    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            
        # Open-Meteo liefert bei mehreren Modellen EIN Dictionary mit Keys "variable_modellname"
        # ODER eine Liste von Dicts, je nach API Version.
        # Mein Debug Output zeigte Keys mit Suffix im GLEICHEN Dict -> Also kein List-Return, sondern Dict.
        # Korrektur meiner vorherigen Annahme (die auf Liste basierte).
        
        hourly = data.get("hourly", {})
        
        # Wir bauen ein neues 'normalized' hourly Dict
        normalized_hourly = {"time": hourly.get("time", [])}
        
        # Suffixe
        s_icon = "_icon_d2"
        s_gfs = "_gfs_seamless"
        
        for var in hourly_vars:
            # Suche ICON Daten
            vals_icon = hourly.get(f"{var}{s_icon}")
            vals_gfs = hourly.get(f"{var}{s_gfs}")
            
            # Wenn ICON Key nicht gefunden (manchmal ohne Suffix? Nein, Debug zeigte überall Suffix)
            # Aber wenn API nur ein Modell liefert, dann ohne Suffix. Checken.
            if vals_icon is None:
                # Versuch ohne Suffix (falls API Verhalten variiert)
                vals_icon = hourly.get(var)
            
            if vals_icon is None:
                # Weder mit noch ohne Suffix -> Variable fehlt im ICON
                vals_final = vals_gfs # Fallback GFS komplett
            else:
                # ICON Daten da. Prüfe auf Lücken.
                if vals_gfs:
                    # Merge Logik
                    merged = []
                    for i in range(len(vals_icon)):
                        v_icon = vals_icon[i]
                        # Sicherstellen dass GFS Index existiert
                        v_gfs = vals_gfs[i] if i < len(vals_gfs) else None
                        
                        # Merge Regel: Nimm GFS wenn ICON None oder (bei bestimmten Vars) 0.0 ist
                        if v_icon is None:
                            merged.append(v_gfs)
                        elif var in ["boundary_layer_height", "lifted_index", "cape", "convective_inhibition"]:
                             # Spezielle Regel für instabile Parameter
                             if (v_icon == 0 or v_icon is None) and v_gfs is not None and v_gfs != 0:
                                 merged.append(v_gfs)
                             else:
                                 merged.append(v_icon)
                        else:
                            merged.append(v_icon)
                    vals_final = merged
                else:
                    vals_final = vals_icon
            
            # Speichere unter dem Basis-Namen (ohne Suffix)
            if vals_final:
                normalized_hourly[var] = vals_final
            else:
                # Fallback: leere Liste oder Nullen, damit Scorer nicht crasht
                # Aber get_value fängt das eh ab.
                pass

        # Ersetze hourly im data objekt
        data["hourly"] = normalized_hourly
        return data

    except urllib.error.HTTPError as e:
        print(f"[WARN] API Error {e.code}: {e.reason}", file=sys.stderr)
        # Fallback auf reines GFS, falls ICON komplett failt?
        # Oder einfach Error raisen.
        raise e
    except Exception as e:
        print(f"[ERROR] Fetch Error: {e}", file=sys.stderr)
        raise e


def fetch_daily_precip_yesterday(lat: float, lon: float) -> float:
    """Ruft den Niederschlag des Vortages ab."""
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "precipitation_sum",
        "start_date": yesterday,
        "end_date": yesterday,
        "timezone": "Europe/Berlin",
        "models": "icon_d2" 
    }
    url = "https://api.open-meteo.com/v1/forecast?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read().decode('utf-8'))
        return data.get("daily", {}).get("precipitation_sum", [0])[0] or 0.0
    except Exception:
        return 0.0
```

### scripts/run_forecast.py

```python
#!/usr/bin/env python3
"""
run_forecast.py – Segelflug-Thermikvorhersage Hauptscript
Verwendung:
  python3 run_forecast.py --list-regions
  python3 run_forecast.py --region werdenfels [--days 3] [--no-dhv]
  python3 run_forecast.py --lat 47.5 --lon 11.1 --name "Mein Platz" [--days 3]

Gibt JSON auf stdout aus. Logs/Fehler auf stderr.
"""

import argparse
import json
import sys
import os
import math
from datetime import datetime, timedelta

# Füge scripts/ zum Pfad hinzu wenn nötig
sys.path.insert(0, os.path.dirname(__file__))

from fetcher import REGIONS, list_regions, fetch_forecast, fetch_daily_precip_yesterday
from scorer import HourlyData, score_hour, score_day


def parse_args():
    p = argparse.ArgumentParser(description="Segelflug-Thermikvorhersage")
    p.add_argument("--list-regions", action="store_true")
    p.add_argument("--region", type=str, help="Region-ID (siehe --list-regions)")
    p.add_argument("--lat", type=float)
    p.add_argument("--lon", type=float)
    p.add_argument("--name", type=str, default="Eigener Standort")
    p.add_argument("--days", type=int, default=3, choices=range(1, 8))
    p.add_argument("--no-dhv", action="store_true")
    return p.parse_args()


def get_value(hourly: dict, key: str, idx: int, default=0.0) -> float:
    vals = hourly.get(key, [])
    if not vals:
        return default
    if idx < len(vals) and vals[idx] is not None:
        return float(vals[idx])
    return default


def _calculate_uv(speed_kmh, direction_deg):
    """Berechnet U/V Komponenten in m/s aus Speed (km/h) und Direction."""
    if speed_kmh is None or direction_deg is None:
        return 0.0, 0.0
    
    # Umrechnung km/h -> m/s
    speed_ms = speed_kmh / 3.6
    
    # Meteorologische Richtung (woher) in mathematische (wohin) umrechnen
    # Mathe: 0° = Ost, 90° = Nord. Meteo: 0° = Nord, 90° = Ost (im Uhrzeigersinn).
    # U (West-Ost): -sin(dir) * speed
    # V (Süd-Nord): -cos(dir) * speed
    rad = math.radians(direction_deg)
    u = -speed_ms * math.sin(rad)
    v = -speed_ms * math.cos(rad)
    return u, v


def build_hourly_data(hourly: dict, idx: int) -> HourlyData:
    """Erstellt HourlyData aus Open-Meteo Antwort-Index."""
    time_str = hourly["time"][idx]
    hour = int(time_str[11:13])

    # Windwerte holen
    w_speed_10m = get_value(hourly, "wind_speed_10m", idx)
    w_dir_10m = get_value(hourly, "wind_direction_10m", idx)
    w_speed_850 = get_value(hourly, "wind_speed_850hPa", idx)
    w_dir_850 = get_value(hourly, "wind_direction_850hPa", idx)

    # U/V berechnen
    u_10m, v_10m = _calculate_uv(w_speed_10m, w_dir_10m)
    u_850, v_850 = _calculate_uv(w_speed_850, w_dir_850)

    return HourlyData(
        hour=hour,
        temp_2m=get_value(hourly, "temperature_2m", idx),
        dewpoint_2m=get_value(hourly, "dewpoint_2m", idx),
        precip=get_value(hourly, "precipitation", idx),
        
        cloudcover=get_value(hourly, "cloud_cover", idx),
        cloudcover_low=get_value(hourly, "cloud_cover_low", idx),
        cloudcover_mid=get_value(hourly, "cloud_cover_mid", idx),
        
        direct_radiation=get_value(hourly, "direct_radiation", idx),
        
        wind_speed_10m=w_speed_10m,
        wind_dir_10m=w_dir_10m,
        wind_speed_850hpa=w_speed_850,
        wind_dir_850hpa=w_dir_850,
        
        wind_u_10m=u_10m,
        wind_v_10m=v_10m,
        wind_u_850hpa=u_850,
        wind_v_850hpa=v_850,
        
        rh_700hpa=get_value(hourly, "relative_humidity_700hPa", idx, default=40.0),
        rh_850hpa=get_value(hourly, "relative_humidity_850hPa", idx, default=50.0),
        
        cape=get_value(hourly, "cape", idx),
        lifted_index=get_value(hourly, "lifted_index", idx, default=2.0),
        cin=get_value(hourly, "convective_inhibition", idx, default=0.0),
        
        blh=get_value(hourly, "boundary_layer_height", idx),
        soil_moisture=get_value(hourly, "soil_moisture_0_to_1cm", idx, default=0.25),
        
        temp_850hpa=get_value(hourly, "temperature_850hPa", idx),
        temp_700hpa=get_value(hourly, "temperature_700hPa", idx),
    )


def _weekday_de(date_str: str) -> str:
    d = datetime.strptime(date_str, "%Y-%m-%d")
    names = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
    return names[d.weekday()]


def process_forecast(raw: dict, region_cfg: dict, prev_precip: float, days: int) -> list:
    """Verarbeitet Open-Meteo Rohdaten zu tageweisen DailyScore-Dicts."""
    hourly = raw.get("hourly", {})
    times = hourly.get("time", [])

    # Gruppiere nach Datum
    from collections import defaultdict
    by_date = defaultdict(list)
    for i, t in enumerate(times):
        date = t[:10]
        by_date[date].append(i)

    results = []
    # Key 'type' existiert in fetcher.REGIONS, 'terrain_bearing' auch.
    terrain_bearing = region_cfg.get("terrain_bearing", 270)
    region_type = region_cfg.get("type", "alpine")

    for date, indices in sorted(by_date.items()):
        if len(results) >= days:
            break
        hourly_scores = []
        for idx in indices:
            h = build_hourly_data(hourly, idx)
            # Scorer Aufruf
            hr = score_hour(h, prev_precip, terrain_bearing, region_type)
            hourly_scores.append(hr)

        day = score_day(date, hourly_scores, prev_precip)

        results.append({
            "date": day.date,
            "weekday": _weekday_de(day.date),
            "score": day.score,
            "label": day.label,
            "emoji": day.emoji,
            "thermik": {
                "climb_rate_avg": day.avg_climb_rate,
                "cloud_base_msl": day.cloud_base_msl,
                "blh_max": day.blh_max,
                "cape_max": day.cape_max,
            },
            "wind": {
                "avg_kmh": day.wind_avg,
                "shear_avg_kmh": day.wind_shear_avg,
            },
            "warnings": day.warnings,
            "foehn": day.foehn_detected,
            "overdevelopment": day.overdevelopment_risk,
            "ridge_lift_bonus": day.ridge_lift_bonus,
            "phases": day.phases,
        })

    return results


def main():
    args = parse_args()

    if args.list_regions:
        # Hier importieren wir list_regions aus fetcher, das muss klappen
        print(json.dumps(list_regions(), ensure_ascii=False, indent=2))
        return

    # Region auflösen
    region_cfg = None
    lat, lon, name = 0.0, 0.0, ""

    if args.region:
        if args.region not in REGIONS:
            print(json.dumps({"error": f"Unbekannte Region: {args.region}"}))
            sys.exit(1)
        region_cfg = REGIONS[args.region]
        lat, lon = region_cfg["lat"], region_cfg["lon"]
        name = region_cfg["name"]
    elif args.lat and args.lon:
        region_cfg = {
            "name": args.name,
            "type": "alpine",
            "terrain_bearing": 270,
            "elevation_m": 700,
        }
        lat, lon, name = args.lat, args.lon, args.name
    else:
        print(json.dumps({"error": "Bitte --region oder --lat/--lon angeben"}))
        sys.exit(1)

    print(f"[INFO] Rufe Vorhersage ab für {name} ({lat}, {lon})...", file=sys.stderr)

    # Vortages-Niederschlag
    prev_precip = fetch_daily_precip_yesterday(lat, lon)
    print(f"[INFO] Vortages-Niederschlag: {prev_precip} mm", file=sys.stderr)

    # Forecast abrufen
    raw = fetch_forecast(lat, lon, args.days)

    # Verarbeiten
    try:
        days_data = process_forecast(raw, region_cfg, prev_precip, args.days)
    except Exception as e:
        import traceback
        traceback.print_exc(file=sys.stderr)
        print(json.dumps({"error": f"Verarbeitungsfehler: {str(e)}"}), file=sys.stderr)
        sys.exit(1)

    output = {
        "region": name,
        "lat": lat,
        "lon": lon,
        "generated_at": datetime.now().isoformat(),
        # hourly_units existiert in der Antwort evtl nicht mehr exakt so wie früher, checken?
        # OpenMeteo liefert 'hourly_units' meist mit.
        "model": raw.get("hourly_units", {}).get("model", "ICON-D2"), 
        "days": days_data,
        "dhv_available": not args.no_dhv,
    }

    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/scorer.py

```python
"""
scorer.py – Segelflug-Thermik-Scoring Engine v2.1
Berechnet Thermik-Score 0–10 mit Alpen-spezifischer Logik:
  - Windscherung 10m → 850hPa
  - Relative Feuchte 700hPa
  - Föhn-Erkennung
  - Hangflug-Bonus
  - Überentwicklungs-Warnung
  - Thermik-Zeitfenster & Typ (Neu in V2.1)
  - Inversions-Erkennung (Lapse Rate)
"""

import math
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class HourlyData:
    hour: int                          # 0–23
    temp_2m: float                     # °C
    dewpoint_2m: float                 # °C
    precip: float                      # mm
    cloudcover: float                  # % gesamt
    cloudcover_low: float              # %
    cloudcover_mid: float              # %
    direct_radiation: float            # W/m²
    wind_speed_10m: float              # km/h
    wind_dir_10m: float                # °
    wind_speed_850hpa: float           # km/h
    wind_dir_850hpa: float             # °
    wind_u_10m: float                  # m/s
    wind_v_10m: float                  # m/s
    wind_u_850hpa: float               # m/s
    wind_v_850hpa: float               # m/s
    rh_700hpa: float                   # %
    
    # Defaults
    rh_850hpa: float = 50.0            # %
    cape: float = 0.0                  # J/kg
    lifted_index: float = 0.0
    cin: float = 0.0                   # J/kg (Convective Inhibition)
    blh: float = 0.0                   # m AGL
    soil_moisture: float = 0.25        # m³/m³
    temp_850hpa: Optional[float] = None
    temp_700hpa: Optional[float] = None


@dataclass
class DailyScore:
    date: str
    score: float                       # 0–10
    label: str
    emoji: str
    # Thermik-Kern
    avg_climb_rate: float              # m/s
    cloud_base_msl: float              # m MSL
    blh_max: float                     # m AGL
    cape_max: float                    # J/kg
    # Wind
    wind_avg: float                    # km/h
    wind_shear_avg: float              # km/h
    # Warnungen
    warnings: list = field(default_factory=list)
    foehn_detected: bool = False
    overdevelopment_risk: str = "none" # none / moderate / high
    ridge_lift_bonus: float = 0.0
    # Tagesablauf
    phases: list = field(default_factory=list)   # 4 Phasen
    # Parameter-Details für Debugging
    param_scores: dict = field(default_factory=dict)
    # Neu V2.1
    thermik_start: Optional[int] = None
    thermik_end: Optional[int] = None
    thermik_duration: int = 0
    thermik_type: str = "Cumulus" # Blau/Cumulus


# ──────────────────────────────────────────────
# Hilfsfunktionen
# ──────────────────────────────────────────────

def _wind_shear(u10, v10, u850, v850) -> float:
    """Windscherung in km/h zwischen 10m und 850hPa."""
    du = u850 - u10
    dv = v850 - v10
    return math.sqrt(du**2 + dv**2) * 3.6


def _cloud_base_msl(temp_2m, dewpoint_2m, elevation_m) -> float:
    """Wolkenbasis MSL nach Spread-Methode."""
    spread = temp_2m - dewpoint_2m
    return elevation_m + spread * 125.0


def _estimated_climb_rate(cape, blh, cloudcover_low, wind_10m, wind_shear_kmh) -> float:
    """Steigwert-Schätzung in m/s."""
    if cape <= 0 or blh <= 100:
        return 0.0
    base = math.sqrt(2 * cape) * 0.04
    blh_f = min(blh / 2000.0, 1.5)
    cc_f = max(0.3, 1.0 - cloudcover_low / 150.0)
    wind_f = max(0.3, 1.0 - max(0, wind_10m - 15) / 40.0)
    shear_f = max(0.5, 1.0 - wind_shear_kmh / 60.0)
    return round(min(base * blh_f * cc_f * wind_f * shear_f, 5.0), 2)


def _calculate_lapse_rate(t_low, h_low, t_high, h_high):
    """Berechnet Temperaturgradient in °C pro 100m."""
    if t_low is None or t_high is None or h_low is None or h_high is None:
        return 0.0
    if h_high <= h_low:
        return 0.0
    diff_t = t_low - t_high
    diff_h = h_high - h_low
    return (diff_t / diff_h) * 100.0


# ──────────────────────────────────────────────
# Föhn-Erkennung
# ──────────────────────────────────────────────

def detect_foehn(h: HourlyData) -> bool:
    """
    Föhn-Kriterien für Bayerischer Alpenordrand:
    - Südwind am Boden (150–240°)
    - Wind > 25 km/h
    - Sehr trockene Luft (Spread > 8°C)
    - Kein Niederschlag
    """
    wind_from_south = 150 <= h.wind_dir_10m <= 240
    wind_strong = h.wind_speed_10m > 25
    dry_air = (h.temp_2m - h.dewpoint_2m) > 8
    no_precip = h.precip < 0.1
    return wind_from_south and wind_strong and dry_air and no_precip


# ──────────────────────────────────────────────
# Hangflug-Bonus (Alpen)
# ──────────────────────────────────────────────

def ridge_lift_bonus(h: HourlyData, terrain_bearing: float, region_type: str) -> float:
    """
    Hangflug-Bonus wenn Wind aus optimaler Richtung für den Hangkamm.
    """
    if region_type != "alpine":
        return 0.0
    if detect_foehn(h):
        return 0.0  # Kein Bonus bei Föhn
    if h.precip > 0.2:
        return 0.0

    optimal_dir = (terrain_bearing + 90) % 360
    diff = abs(h.wind_dir_10m - optimal_dir)
    if diff > 180:
        diff = 360 - diff

    if diff > 45:
        return 0.0

    speed = h.wind_speed_10m
    if speed < 15:
        return 0.0
    elif 15 <= speed <= 35:
        direction_factor = 1.0 - (diff / 45.0)
        return round(1.5 * direction_factor, 2)
    elif 35 < speed <= 50:
        direction_factor = 1.0 - (diff / 45.0)
        return round(1.0 * direction_factor, 2)
    else:
        return 0.0  # Zu stark


# ──────────────────────────────────────────────
# Parameter-Scoring (0–10 pro Parameter)
# ──────────────────────────────────────────────

def _score_cape(v) -> float:
    if v < 50:   return 1.0
    if v < 150:  return 3.0 + (v - 50) / 100 * 2
    if v < 400:  return 5.0 + (v - 150) / 250 * 2
    if v < 900:  return 7.0 + (v - 400) / 500 * 2
    if v < 1500: return 9.0 + (v - 900) / 600
    return 10.0

def _score_blh(v) -> float:
    if v < 500:  return 1.0 + v / 500 * 2
    if v < 1000: return 3.0 + (v - 500) / 500 * 2
    if v < 1800: return 5.0 + (v - 1000) / 800 * 2
    if v < 2500: return 7.0 + (v - 1800) / 700 * 2
    if v < 4000: return 9.0 + (v - 2500) / 1500
    return 10.0

def _score_li(v) -> float:
    if v > 2:    return 1.0
    if v > 0:    return 2.0 + (2 - v) / 2 * 2
    if v > -2:   return 4.0 + (-v) / 2 * 2
    if v > -4:   return 6.0 + (-v - 2) / 2 * 2
    if v > -6:   return 8.0 + (-v - 4) / 2 * 2
    return 10.0

def _score_cloudcover(v) -> float:
    # Invertiert: niedrige Bewölkung = besser
    if v < 20:  return 10.0
    if v < 40:  return 8.0 - (v - 20) / 20 * 2
    if v < 60:  return 6.0 - (v - 40) / 20 * 2
    if v < 80:  return 4.0 - (v - 60) / 20 * 2
    return max(0.0, 2.0 - (v - 80) / 20 * 2)

def _score_wind(v) -> float:
    # Invertiert: weniger Wind = besser (für Thermik)
    if v < 10:  return 9.0
    if v < 20:  return 8.0 - (v - 10) / 10 * 2
    if v < 30:  return 6.0 - (v - 20) / 10 * 2
    if v < 40:  return 4.0 - (v - 30) / 10 * 2
    if v < 55:  return 2.0 - (v - 40) / 15 * 2
    return 0.0

def _score_spread(v) -> float:
    # T - Td: größer = trockener = besser
    if v < 2:  return 1.0
    if v < 4:  return 3.0 + (v - 2) / 2 * 2
    if v < 6:  return 5.0 + (v - 4) / 2 * 2
    if v < 10: return 7.0 + (v - 6) / 4 * 2
    return 9.0 + min(1.0, (v - 10) / 5)

def _score_radiation(v) -> float:
    if v < 100:  return 1.0
    if v < 300:  return 2.0 + (v - 100) / 200 * 3
    if v < 600:  return 5.0 + (v - 300) / 300 * 3
    if v < 900:  return 8.0 + (v - 600) / 300 * 2
    return 10.0

def _score_soil_moisture(v) -> float:
    if v < 0.10: return 10.0
    if v < 0.20: return 8.0 - (v - 0.10) / 0.10 * 2
    if v < 0.30: return 6.0 - (v - 0.20) / 0.10 * 2
    if v < 0.40: return 4.0 - (v - 0.30) / 0.10 * 2
    return max(0.0, 2.0 - (v - 0.40) / 0.20 * 2)

def _score_prev_precip(v) -> float:
    if v < 1:   return 10.0
    if v < 5:   return 8.0 - (v - 1) / 4 * 3
    if v < 15:  return 5.0 - (v - 5) / 10 * 3
    if v < 30:  return 2.0 - (v - 15) / 15 * 2
    return 0.0

def _score_wind_shear(v) -> float:
    if v < 8:   return 10.0
    if v < 15:  return 8.0 - (v - 8) / 7 * 2
    if v < 22:  return 6.0 - (v - 15) / 7 * 2
    if v < 30:  return 4.0 - (v - 22) / 8 * 3
    return max(0.0, 1.0 - (v - 30) / 20)

def _score_rh_700(v) -> float:
    if v < 25:  return 10.0
    if v < 40:  return 8.0 - (v - 25) / 15 * 2
    if v < 55:  return 6.0 - (v - 40) / 15 * 2
    if v < 70:  return 4.0 - (v - 55) / 15 * 3
    return max(0.0, 1.0 - (v - 70) / 30)


# ──────────────────────────────────────────────
# Gesamt-Scoring für eine Stunde
# ──────────────────────────────────────────────

WEIGHTS = {
    "cape":        0.12,
    "blh":         0.18,
    "li":          0.08,
    "cloudcover":  0.12,
    "wind":        0.08,
    "spread":      0.05,
    "radiation":   0.10,
    "soil":        0.08,
    "prev_precip": 0.05,
    "wind_shear":  0.07,
    "rh_700":      0.07,
}

def score_hour(h: HourlyData, prev_precip: float, terrain_bearing: float,
               region_type: str) -> dict:
    """Berechnet Score und Details für eine Stunde."""
    shear = _wind_shear(h.wind_u_10m, h.wind_v_10m, h.wind_u_850hpa, h.wind_v_850hpa)
    spread = h.temp_2m - h.dewpoint_2m

    # Lapse Rate
    h_ground = 700 # Annahme Alpenvorland
    h_850 = 1500
    h_700 = 3000
    
    lapse_low = _calculate_lapse_rate(h.temp_2m, h_ground, h.temp_850hpa, h_850)
    lapse_high = _calculate_lapse_rate(h.temp_850hpa, h_850, h.temp_700hpa, h_700)

    param_scores = {
        "cape":        _score_cape(h.cape),
        "blh":         _score_blh(h.blh),
        "li":          _score_li(h.lifted_index),
        "cloudcover":  _score_cloudcover(h.cloudcover_low + h.cloudcover_mid * 0.5),
        "wind":        _score_wind(h.wind_speed_10m),
        "spread":      _score_spread(spread),
        "radiation":   _score_radiation(h.direct_radiation),
        "soil":        _score_soil_moisture(h.soil_moisture),
        "prev_precip": _score_prev_precip(prev_precip),
        "wind_shear":  _score_wind_shear(shear),
        "rh_700":      _score_rh_700(h.rh_700hpa),
    }

    base_score = sum(WEIGHTS[k] * v for k, v in param_scores.items())
    
    # Initialisiere Warnungen
    warnings = []
    
    # Neu V2.1: Thermik Typ & Trigger
    is_active = False
    thermik_type = "Cumulus"
    
    # Thermik aktiv?
    # Radiation Threshold: Im Februar sind 150W/m2 schon ordentlich, im Sommer eher 250
    rad_threshold = 150 
    if lapse_low >= 0.5 and h.direct_radiation > rad_threshold:
        is_active = True
        
    # Spreitung / Abschattung (Spread am Top der BLH)
    spread_top = 99.0
    if is_active:
        # Wo ist der Deckel? 850 oder 700?
        if 1000 < h.blh < 2200 and h.temp_850hpa is not None:
             td_850 = h.temp_850hpa - ((100 - h.rh_850hpa)/5.0)
             spread_top = h.temp_850hpa - td_850
        elif h.blh >= 2200 and h.temp_700hpa is not None:
             td_700 = h.temp_700hpa - ((100 - h.rh_700hpa)/5.0)
             spread_top = h.temp_700hpa - td_700
        
        if spread_top < 2.0:
            base_score = max(0.0, base_score - 2.5)
            warnings.append(f"☁️ Ausbreitungsgefahr (Spread Top {spread_top:.1f}K) – Abschattung!")
            thermik_type = "Ausbreitung"

    # Blau vs Cu
    ccl = _cloud_base_msl(h.temp_2m, h.dewpoint_2m, 705)
    ccl_agl = ccl - 705
    if is_active and thermik_type != "Ausbreitung":
        # Wenn Kondensationsniveau deutlich über der Arbeitshöhe (BLH) liegt -> Blau
        if ccl_agl > h.blh + 300: 
            thermik_type = "Blau"
            base_score -= 0.5 
            if h.direct_radiation > 400:
                warnings.append("🔵 Blauthermik (Trocken)")
        elif abs(ccl_agl - h.blh) < 300:
             thermik_type = "Cumulus"


    # Föhn
    foehn = detect_foehn(h)
    if foehn:
        base_score = max(0.0, base_score - 3.0)

    # Lapse Rate Checks
    if lapse_low < 0:
        base_score = max(0.0, base_score - 4.0)
        warnings.append(f"⛔ Inversion unten ({lapse_low:.1f}°C/100m) – Thermik gesperrt")
    elif lapse_low < 0.4:
        base_score = max(0.0, base_score - 2.0)
        warnings.append(f"📉 Sehr stabile Schichtung ({lapse_low:.1f}°C/100m) – zähe Thermik")
    elif lapse_low > 0.9:
        base_score = min(10.0, base_score + 1.0) 

    if lapse_high < 0.2:
        base_score = max(0.0, base_score - 1.5)
        warnings.append(f"⛔ Inversion oben ({lapse_high:.1f}°C/100m) – Deckel drauf")

    # Hard Checks
    if h.precip > 0.1:
        base_score = 0.0
        warnings.append("🌧️ Regen – nicht fliegbar")
    
    elif h.cloudcover > 90 and h.wind_speed_10m < 15:
        base_score = min(base_score, 1.0)
        warnings.append("☁️ Bedeckt – keine Thermik zu erwarten")

    if h.wind_speed_10m > 35:
        base_score = 0.0
        warnings.append("💨 Sturm am Boden (>35 km/h) – Start gefährlich/unmöglich")
    
    if h.cape > 2000 or h.lifted_index < -6:
        base_score = min(base_score, 3.0)
        warnings.append("⛈️ Hohe Gewittergefahr")
    elif h.rh_700hpa > 65 and h.cape > 800:
        base_score = max(0.0, base_score - 3.0)

    if h.blh < 800 and h.wind_speed_10m < 15:
        if h.blh < 500:
            base_score = min(base_score, 2.5)
            warnings.append(f"📉 Extrem niedrige Arbeitshöhe ({h.blh:.0f}m)")
        else:
            base_score = min(base_score, 4.5)
            warnings.append(f"📉 Niedrige Arbeitshöhe ({h.blh:.0f}m)")

    # Hangflug
    ridge_bonus = ridge_lift_bonus(h, terrain_bearing, region_type)
    total_score = min(10.0, base_score + ridge_bonus)

    # Overdev
    overdev = "none"
    if h.cape > 600 and h.rh_700hpa > 55 and h.cloudcover_mid > 30:
        overdev = "high" if (h.cape > 1000 or h.rh_700hpa > 70) else "moderate"

    cloud_base = _cloud_base_msl(h.temp_2m, h.dewpoint_2m, 705)
    climb = _estimated_climb_rate(h.cape, h.blh, h.cloudcover_low, h.wind_speed_10m, shear)

    return {
        "hour": h.hour,
        "score": round(total_score, 2),
        "base_score": round(base_score, 2),
        "ridge_bonus": round(ridge_bonus, 2),
        "foehn": foehn,
        "overdev": overdev,
        "warnings": warnings,
        "param_scores": param_scores,
        "shear_kmh": round(shear, 1),
        "cloud_base_msl": round(cloud_base),
        "climb_rate": climb,
        "blh": h.blh,
        "cape": h.cape,
        "wind_speed": h.wind_speed_10m,
        "wind_dir": h.wind_dir_10m,
        "rh_700": h.rh_700hpa,
        "is_active": is_active,
        "thermik_type": thermik_type,
    }


# ──────────────────────────────────────────────
# Tages-Aggregation
# ──────────────────────────────────────────────

PHASE_WINDOWS = [
    ("09-12", range(9, 12)),
    ("12-15", range(12, 15)),
    ("15-18", range(15, 18)),
    ("18-20", range(18, 20)),
]

SCORE_LABELS = [
    (0,  2,  "❌", "Kein Segelflugwetter"),
    (2,  4,  "🌥️", "Eingeschränkt"),
    (4,  6,  "⛅", "Ordentlicher Tag"),
    (6,  8,  "☀️", "Guter Tag"),
    (8,  10, "🔥", "Hammertag!"),
]


def _score_to_label(score: float):
    for lo, hi, emoji, label in SCORE_LABELS:
        if lo <= score < hi:
            return emoji, label
    return "🔥", "Hammertag!"


def _bar(score: float, total=5) -> str:
    filled = round(score / 10 * total)
    return "◉" * filled + "◎" * (total - filled)


def score_day(date: str, hourly_results: list, prev_precip: float) -> DailyScore:
    """Aggregiert Stunden-Scores zu einem Tages-Score."""
    flight_hours = [r for r in hourly_results if 9 <= r["hour"] < 20]
    
    # Trigger / Ende berechnen
    active_hours = [r["hour"] for r in flight_hours if r["is_active"]]
    start_hour = min(active_hours) if active_hours else None
    end_hour = max(active_hours) + 1 if active_hours else None # +1 weil Ende der Stunde
    duration = len(active_hours)
    
    # Thermik Typ (Mehrheit)
    types = [r["thermik_type"] for r in flight_hours if r["is_active"]]
    main_type = max(set(types), key=types.count) if types else "N/A"
    
    if not flight_hours:
        emoji, label = _score_to_label(0)
        return DailyScore(date=date, score=0, label=label, emoji=emoji,
                          avg_climb_rate=0, cloud_base_msl=0, blh_max=0, cape_max=0,
                          wind_avg=0, wind_shear_avg=0)

    peak_hours = [r for r in hourly_results if 10 <= r["hour"] <= 17]
    if peak_hours:
        peak_score = max(r["score"] for r in peak_hours)
        avg_score = sum(r["score"] for r in peak_hours) / len(peak_hours)
        day_score = round(0.6 * peak_score + 0.4 * avg_score, 1)
    else:
        day_score = round(sum(r["score"] for r in flight_hours) / len(flight_hours), 1)

    # Malus für kurze Dauer
    if start_hour and duration < 4:
         day_score = max(0, day_score - 1.5) # Zu kurz für Strecke

    emoji, label = _score_to_label(day_score)

    phases = []
    for name, hrs in PHASE_WINDOWS:
        ph = [r for r in hourly_results if r["hour"] in hrs]
        if ph:
            ph_score = sum(r["score"] for r in ph) / len(ph)
            ph_climb = sum(r["climb_rate"] for r in ph) / len(ph)
            ph_blh = max(r["blh"] for r in ph)
            desc = f"⌀{ph_climb:.1f}m/s · BLH {ph_blh:.0f}m"
            phases.append({
                "name": name,
                "score": round(ph_score, 1),
                "bar": _bar(ph_score),
                "desc": desc,
            })

    blh_max = max(r["blh"] for r in flight_hours)
    cape_max = max(r["cape"] for r in flight_hours)
    cloud_base = sum(r["cloud_base_msl"] for r in flight_hours) / len(flight_hours)
    avg_climb = sum(r["climb_rate"] for r in flight_hours) / len(flight_hours)
    wind_avg = sum(r["wind_speed"] for r in flight_hours) / len(flight_hours)
    shear_avg = sum(r["shear_kmh"] for r in flight_hours) / len(flight_hours)

    all_warnings = []
    seen = set()
    
    # Füge Timing Info als "Warnung" hinzu (damit user es sieht)
    if start_hour:
        all_warnings.append(f"⏱️ Thermik-Zeitfenster: {start_hour}:00 - {end_hour}:00 ({duration}h)")
    else:
        all_warnings.append("⏱️ Keine nutzbare Thermik erwartet")
        
    if main_type != "N/A":
        all_warnings.append(f"🎨 Thermik-Typ: {main_type}")

    for r in hourly_results:
        for w in r["warnings"]:
            if w not in seen:
                all_warnings.append(w)
                seen.add(w)

    foehn = any(r["foehn"] for r in flight_hours)
    overdev_scores = [r["overdev"] for r in flight_hours]
    overdev = "high" if "high" in overdev_scores else ("moderate" if "moderate" in overdev_scores else "none")
    ridge_bonus = max(r["ridge_bonus"] for r in flight_hours)

    return DailyScore(
        date=date,
        score=day_score,
        label=label,
        emoji=emoji,
        avg_climb_rate=round(avg_climb, 2),
        cloud_base_msl=round(cloud_base),
        blh_max=round(blh_max),
        cape_max=round(cape_max),
        wind_avg=round(wind_avg, 1),
        wind_shear_avg=round(shear_avg, 1),
        warnings=all_warnings,
        foehn_detected=foehn,
        overdevelopment_risk=overdev,
        ridge_lift_bonus=round(ridge_bonus, 2),
        phases=phases,
        thermik_start=start_hour,
        thermik_end=end_hour,
        thermik_duration=duration,
        thermik_type=main_type
    )
```

