# French Services — Services français du quotidien

Skill pour accéder aux services français : trains SNCF, suivi colis La Poste, météo, transports IDF.

## Scripts disponibles

Tous dans `skills/french-services/scripts/`. Utilisent uniquement la stdlib Python (pas de dépendances).

### 🚄 SNCF — Trains (`sncf.py`)

Recherche d'itinéraires et prochains départs via l'API Navitia.

```bash
# Rechercher un trajet
python3 scripts/sncf.py search Paris Lyon
python3 scripts/sncf.py search "Gare de Lyon" Marseille --date 2025-01-15 --time 08:00

# Prochains départs depuis une gare
python3 scripts/sncf.py departures Paris

# Perturbations sur une ligne
python3 scripts/sncf.py disruptions
```

**API key requise :** `SNCF_API_KEY` (token Navitia — gratuit sur https://navitia.io)

### 📦 La Poste — Suivi de colis (`laposte.py`)

```bash
# Suivre un colis
python3 scripts/laposte.py track 6A12345678901

# Suivre plusieurs colis
python3 scripts/laposte.py track 6A12345678901 8R98765432109
```

**API key requise :** `LAPOSTE_API_KEY` (gratuit sur https://developer.laposte.fr)

### 🌤️ Météo (`meteo.py`)

Météo actuelle et prévisions via Open-Meteo (modèle Météo France). **Pas de clé API nécessaire.**

```bash
# Météo actuelle + prévisions 3 jours
python3 scripts/meteo.py Paris
python3 scripts/meteo.py Lyon --days 7
python3 scripts/meteo.py --lat 43.6 --lon 1.44    # Toulouse par coordonnées

# Format JSON
python3 scripts/meteo.py Paris --json
```

### 🚇 RATP/IDFM — Transports IDF (`ratp.py`)

État du trafic et prochains passages en Île-de-France via l'API PRIM.

```bash
# État du trafic global
python3 scripts/ratp.py traffic

# État d'une ligne spécifique
python3 scripts/ratp.py traffic --line "Métro 13"
python3 scripts/ratp.py traffic --line "RER A"

# Prochains passages à un arrêt
python3 scripts/ratp.py next "Châtelet"
```

**API key requise :** `IDFM_API_KEY` (gratuit sur https://prim.iledefrance-mobilites.fr)

## Options communes

| Option   | Description                          |
|----------|--------------------------------------|
| `--json` | Sortie JSON au lieu du texte lisible |
| `--help` | Aide du script                       |

## Env vars

| Variable         | Service    | Obtention                                    |
|------------------|------------|----------------------------------------------|
| `SNCF_API_KEY`   | SNCF       | https://navitia.io (gratuit, 5000 req/mois)  |
| `LAPOSTE_API_KEY`| La Poste   | https://developer.laposte.fr                 |
| `IDFM_API_KEY`   | RATP/IDFM  | https://prim.iledefrance-mobilites.fr        |

Voir `references/api-setup.md` pour le guide de configuration détaillé.

## Quand utiliser quel script

| Question de l'utilisateur                          | Script      |
|----------------------------------------------------|-------------|
| "Prochain train pour Lyon"                         | `sncf.py`   |
| "Horaires Paris-Marseille demain matin"            | `sncf.py`   |
| "Où en est mon colis 6A123..."                     | `laposte.py`|
| "Il fait quoi demain ?" / "Météo à Nice"           | `meteo.py`  |
| "Le métro 13 marche ?" / "État du RER A"           | `ratp.py`   |
| "Prochain métro à Châtelet"                        | `ratp.py`   |

## Notes

- La météo fonctionne sans aucune configuration (Open-Meteo est gratuit et sans clé)
- Pour les autres services, configurer les API keys selon `references/api-setup.md`
- Les scripts gèrent proprement l'absence de clé API avec un message explicatif
- Output en français par défaut, `--json` pour l'intégration machine

## [Additional Markdown]

### references/api-setup.md

# Guide de configuration des API keys

## 🌤️ Météo (Open-Meteo)

**Aucune configuration nécessaire !** L'API Open-Meteo est gratuite et sans inscription.

```bash
python3 meteo.py Paris  # fonctionne directement
```

---

## 🚄 SNCF (Navitia)

### Inscription
1. Aller sur https://navitia.io
2. Créer un compte gratuit
3. Récupérer le token dans le dashboard

### Limites
- 5 000 requêtes/mois (gratuit)
- Suffisant pour un usage personnel

### Configuration
```bash
export SNCF_API_KEY="ton-token-navitia"
```

### Test
```bash
python3 sncf.py search Paris Lyon
```

---

## 📦 La Poste (Suivi de colis)

### Inscription
1. Aller sur https://developer.laposte.fr
2. Créer un compte
3. S'abonner au produit "Suivi v2" (gratuit)
4. Récupérer la clé API (X-Okapi-Key)

### Configuration
```bash
export LAPOSTE_API_KEY="ta-clé-okapi"
```

### Test
```bash
python3 laposte.py track 6A12345678901
```

---

## 🚇 IDFM / RATP (Transports IDF)

### Inscription
1. Aller sur https://prim.iledefrance-mobilites.fr
2. Créer un compte
3. S'abonner aux APIs :
   - "Prochains passages" (Navitia)
   - "Info trafic temps réel" (General Message SIRI)
4. Récupérer la clé API

### Configuration
```bash
export IDFM_API_KEY="ta-clé-prim"
```

### Test
```bash
python3 ratp.py traffic
python3 ratp.py next "Châtelet"
```

---

## Configuration permanente

Pour éviter de re-exporter les variables à chaque session, ajouter dans `~/.zshrc` ou `~/.bashrc` :

```bash
# French Services API Keys
export SNCF_API_KEY="ton-token-navitia"
export LAPOSTE_API_KEY="ta-clé-okapi"
export IDFM_API_KEY="ta-clé-prim"
```

Puis recharger :
```bash
source ~/.zshrc
```

## Clawdbot / OpenBot

Pour que Clawdbot puisse utiliser les scripts, les variables doivent être dans l'environnement du processus Clawdbot. 
Ajouter les clés dans le fichier `.env` à la racine du workspace si supporté, ou dans le shell profile.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hugosbl",
  "slug": "french-services",
  "displayName": "French Services",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770058304220,
    "commit": "https://github.com/clawdbot/skills/commit/e15aa7ee768aad1717628fd7c6a995b8395a7ebd"
  },
  "history": []
}
```

### scripts/laposte.py

```python
#!/usr/bin/env python3
"""La Poste — Suivi de colis via l'API Suivi v2.

Usage:
    python3 laposte.py track 6A12345678901
    python3 laposte.py track 6A12345678901 8R98765432109
    python3 laposte.py track 6A12345678901 --json

Nécessite LAPOSTE_API_KEY (gratuit sur https://developer.laposte.fr).
"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime

API_BASE = "https://api.laposte.fr/suivi/v2/idships"


def get_api_key():
    key = os.environ.get("LAPOSTE_API_KEY")
    if not key:
        print("❌ Variable d'environnement LAPOSTE_API_KEY non définie.", file=sys.stderr)
        print("   Inscris-toi gratuitement sur https://developer.laposte.fr", file=sys.stderr)
        print("   Puis : export LAPOSTE_API_KEY=ta-clé", file=sys.stderr)
        sys.exit(1)
    return key


def track_parcel(tracking_id):
    """Récupère les infos de suivi d'un colis."""
    key = get_api_key()
    url = f"{API_BASE}/{tracking_id}"

    req = urllib.request.Request(url, headers={
        "X-Okapi-Key": key,
        "Accept": "application/json",
        "User-Agent": "french-services/1.0",
    })

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"error": f"Colis introuvable : {tracking_id}"}
        elif e.code == 401:
            return {"error": "Clé API invalide. Vérifie LAPOSTE_API_KEY."}
        elif e.code == 400:
            return {"error": f"Numéro de suivi invalide : {tracking_id}"}
        else:
            body = e.read().decode() if e.fp else ""
            return {"error": f"Erreur API ({e.code}): {body[:200]}"}
    except urllib.error.URLError as e:
        return {"error": f"Erreur réseau : {e}"}


# Codes de contexte La Poste → description
STATUS_LABELS = {
    "LIVRE": "📦✅ Livré",
    "EN_LIVRAISON": "🚚 En cours de livraison",
    "A_RETIRER": "📬 À retirer",
    "EN_COURS_ACHEMINEMENT": "🚛 En cours d'acheminement",
    "PRIS_EN_CHARGE": "📋 Pris en charge",
    "TRI_EFFECTUE": "🏭 Tri effectué",
    "RETOURNE_EXPEDITEUR": "↩️ Retourné à l'expéditeur",
    "DESTINATAIRE_INFORME": "📧 Destinataire informé",
    "INSTANCE_DEDOUANEMENT": "🛃 En cours de dédouanement",
    "ANOMALIE": "⚠️ Anomalie",
}


def format_date(date_str):
    """Formate une date ISO en format lisible."""
    if not date_str:
        return "?"
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime("%d/%m/%Y à %H:%M")
    except (ValueError, AttributeError):
        return date_str


def format_parcel(data):
    """Formate les données de suivi en texte lisible."""
    if "error" in data:
        return f"❌ {data['error']}"

    shipment = data.get("shipment", data)
    if isinstance(shipment, dict):
        idship = shipment.get("idShip", "?")
        product = shipment.get("product", "")
        is_final = shipment.get("isFinal", False)

        # Contexte / statut actuel
        context = shipment.get("contextData", {})
        arrival_country = context.get("arrivalCountry", "")
        origin_country = context.get("originCountry", "")

        # Événements
        events = shipment.get("event", [])
        timeline = shipment.get("timeline", [])

        lines = []
        lines.append(f"📦 Colis : {idship}")
        if product:
            lines.append(f"   Type : {product}")

        # Statut actuel depuis la timeline
        current_status = None
        for step in timeline:
            if step.get("status"):
                short_label = step.get("shortLabel", "")
                status = step.get("id", "").upper()
                current_status = STATUS_LABELS.get(status, short_label or status)
                if step.get("date"):
                    current_status += f" ({format_date(step['date'])})"

        if current_status:
            lines.append(f"   Statut : {current_status}")

        if is_final:
            lines.append("   ✅ Livraison terminée")

        # Derniers événements
        if events:
            lines.append("")
            lines.append("   📋 Historique :")
            for evt in events[:8]:  # Max 8 derniers événements
                date = format_date(evt.get("date", ""))
                label = evt.get("label", "?")
                lines.append(f"      {date} — {label}")

        return "\n".join(lines)

    return f"❌ Réponse inattendue : {json.dumps(data, ensure_ascii=False)[:200]}"


def cmd_track(args):
    """Suivi d'un ou plusieurs colis."""
    results = []

    for tracking_id in args.tracking_ids:
        # Nettoyer le numéro de suivi
        tid = tracking_id.strip().replace(" ", "")
        data = track_parcel(tid)
        results.append({"tracking_id": tid, "data": data})

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    for i, r in enumerate(results):
        if i > 0:
            print("\n" + "-" * 40 + "\n")
        print(format_parcel(r["data"]))


def main():
    parser = argparse.ArgumentParser(
        description="La Poste — Suivi de colis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Exemples:\n  python3 laposte.py track 6A12345678901\n  python3 laposte.py track 6A123 8R987 --json",
    )
    sub = parser.add_subparsers(dest="command", help="Commande")

    # track
    p_track = sub.add_parser("track", help="Suivre un ou plusieurs colis")
    p_track.add_argument("tracking_ids", nargs="+", help="Numéro(s) de suivi")
    p_track.add_argument("--json", action="store_true", help="Sortie JSON")

    args = parser.parse_args()

    if args.command == "track":
        cmd_track(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/meteo.py

```python
#!/usr/bin/env python3
"""Météo France via Open-Meteo — pas de clé API nécessaire.

Usage:
    python3 meteo.py Paris
    python3 meteo.py Lyon --days 7
    python3 meteo.py --lat 48.85 --lon 2.35
    python3 meteo.py Marseille --json
"""

import argparse
import json
import sys
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime

# Villes françaises courantes → coordonnées
VILLES = {
    "paris": (48.8566, 2.3522),
    "lyon": (45.7640, 4.8357),
    "marseille": (43.2965, 5.3698),
    "toulouse": (43.6047, 1.4442),
    "nice": (43.7102, 7.2620),
    "nantes": (47.2184, -1.5536),
    "strasbourg": (48.5734, 7.7521),
    "montpellier": (43.6108, 3.8767),
    "bordeaux": (44.8378, -0.5792),
    "lille": (50.6292, 3.0573),
    "rennes": (48.1173, -1.6778),
    "reims": (49.2583, 4.0317),
    "le havre": (49.4944, 0.1079),
    "saint-étienne": (45.4397, 4.3872),
    "toulon": (43.1242, 5.9280),
    "grenoble": (45.1885, 5.7245),
    "dijon": (47.3220, 5.0415),
    "angers": (47.4784, -0.5632),
    "nîmes": (43.8367, 4.3601),
    "clermont-ferrand": (45.7772, 3.0870),
    "aix-en-provence": (43.5297, 5.4474),
    "brest": (48.3904, -4.4861),
    "tours": (47.3941, 0.6848),
    "amiens": (49.8941, 2.2958),
    "limoges": (45.8336, 1.2611),
    "perpignan": (42.6986, 2.8954),
    "besançon": (47.2378, 6.0241),
    "orléans": (47.9029, 1.9093),
    "rouen": (49.4432, 1.0993),
    "metz": (49.1193, 6.1757),
    "nancy": (48.6921, 6.1844),
    "caen": (49.1829, -0.3707),
    "pau": (43.2951, -0.3708),
    "la rochelle": (46.1591, -1.1520),
    "avignon": (43.9493, 4.8055),
    "cannes": (43.5528, 7.0174),
    "ajaccio": (41.9192, 8.7386),
    "bastia": (42.6977, 9.4508),
    "poitiers": (46.5802, 0.3404),
    "valence": (44.9334, 4.8924),
}

# Codes météo WMO → description en français
WMO_CODES = {
    0: "☀️ Ciel dégagé",
    1: "🌤️ Principalement dégagé",
    2: "⛅ Partiellement nuageux",
    3: "☁️ Couvert",
    45: "🌫️ Brouillard",
    48: "🌫️ Brouillard givrant",
    51: "🌦️ Bruine légère",
    53: "🌦️ Bruine modérée",
    55: "🌦️ Bruine dense",
    56: "🌧️ Bruine verglaçante légère",
    57: "🌧️ Bruine verglaçante dense",
    61: "🌧️ Pluie légère",
    63: "🌧️ Pluie modérée",
    65: "🌧️ Pluie forte",
    66: "🌧️ Pluie verglaçante légère",
    67: "🌧️ Pluie verglaçante forte",
    71: "🌨️ Neige légère",
    73: "🌨️ Neige modérée",
    75: "🌨️ Neige forte",
    77: "🌨️ Grains de neige",
    80: "🌦️ Averses légères",
    81: "🌦️ Averses modérées",
    82: "🌦️ Averses violentes",
    85: "🌨️ Averses de neige légères",
    86: "🌨️ Averses de neige fortes",
    95: "⛈️ Orage",
    96: "⛈️ Orage avec grêle légère",
    99: "⛈️ Orage avec grêle forte",
}


def geocode(ville):
    """Résout une ville en coordonnées via l'API de géocodage Open-Meteo."""
    # D'abord, vérifier le cache local
    key = ville.lower().strip()
    if key in VILLES:
        return VILLES[key]

    # Sinon, appeler l'API de géocodage
    params = urllib.parse.urlencode({
        "name": ville,
        "count": 1,
        "language": "fr",
        "format": "json",
    })
    url = f"https://geocoding-api.open-meteo.com/v1/search?{params}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "french-services/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
        if "results" in data and data["results"]:
            r = data["results"][0]
            return (r["latitude"], r["longitude"])
    except Exception:
        pass

    return None


def fetch_meteo(lat, lon, days=3):
    """Appelle l'API Open-Meteo avec le modèle Météo France."""
    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,apparent_temperature,weather_code,wind_speed_10m,relative_humidity_2m",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,wind_speed_10m_max,sunrise,sunset",
        "timezone": "Europe/Paris",
        "forecast_days": days,
        "models": "meteofrance_seamless",
    })
    url = f"https://api.open-meteo.com/v1/meteofrance?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "french-services/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())


def format_meteo(data, ville_name=None):
    """Formate les données météo en texte lisible."""
    lines = []

    header = "🌤️ Météo"
    if ville_name:
        header += f" — {ville_name.title()}"
    lines.append(header)
    lines.append("=" * len(header.encode('ascii', 'replace').decode()))

    # Météo actuelle
    current = data.get("current", {})
    if current:
        temp = current.get("temperature_2m", "?")
        apparent = current.get("apparent_temperature", "?")
        code = current.get("weather_code", 0)
        wind = current.get("wind_speed_10m", "?")
        humidity = current.get("relative_humidity_2m", "?")
        desc = WMO_CODES.get(code, f"Code {code}")

        lines.append("")
        lines.append(f"📍 Actuellement : {desc}")
        lines.append(f"🌡️ {temp}°C (ressenti {apparent}°C)")
        lines.append(f"💨 Vent : {wind} km/h")
        lines.append(f"💧 Humidité : {humidity}%")

    # Prévisions
    daily = data.get("daily", {})
    dates = daily.get("time", [])
    if dates:
        lines.append("")
        lines.append("📅 Prévisions")
        lines.append("-" * 40)

        jours_semaine = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]

        for i, date_str in enumerate(dates):
            dt = datetime.strptime(date_str, "%Y-%m-%d")
            jour = jours_semaine[dt.weekday()]
            date_fmt = dt.strftime("%d/%m")

            code = daily.get("weather_code", [0])[i] if i < len(daily.get("weather_code", [])) else 0
            t_min = daily.get("temperature_2m_min", ["?"])[i] if i < len(daily.get("temperature_2m_min", [])) else "?"
            t_max = daily.get("temperature_2m_max", ["?"])[i] if i < len(daily.get("temperature_2m_max", [])) else "?"
            precip = daily.get("precipitation_sum", [0])[i] if i < len(daily.get("precipitation_sum", [])) else 0
            prob = daily.get("precipitation_probability_max", [None])
            prob_val = prob[i] if prob and i < len(prob) else None

            desc = WMO_CODES.get(code, f"Code {code}") if code is not None else "Données indisponibles"
            # Skip if we have no data for this day
            if t_min is None and t_max is None:
                continue
            # Remove emoji from desc for compact line
            desc_short = desc.split(" ", 1)[-1] if " " in desc else desc
            emoji = desc.split(" ")[0] if " " in desc else ""

            t_min_str = f"{t_min}" if t_min is not None else "?"
            t_max_str = f"{t_max}" if t_max is not None else "?"

            line = f"  {jour} {date_fmt} : {emoji} {t_min_str}°/{t_max_str}° — {desc_short}"
            if precip and precip > 0:
                line += f" | 🌧️ {precip}mm"
            if prob_val is not None and prob_val > 0:
                line += f" ({prob_val}%)"

            lines.append(line)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Météo France via Open-Meteo (pas de clé API nécessaire)",
        epilog="Exemples:\n  python3 meteo.py Paris\n  python3 meteo.py Lyon --days 7\n  python3 meteo.py --lat 43.6 --lon 1.44",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("ville", nargs="?", help="Nom de la ville")
    parser.add_argument("--lat", type=float, help="Latitude")
    parser.add_argument("--lon", type=float, help="Longitude")
    parser.add_argument("--days", type=int, default=3, help="Nombre de jours de prévision (défaut: 3, max: 16)")
    parser.add_argument("--json", action="store_true", help="Sortie au format JSON")

    args = parser.parse_args()

    # Déterminer les coordonnées
    ville_name = args.ville
    if args.lat is not None and args.lon is not None:
        lat, lon = args.lat, args.lon
        if not ville_name:
            ville_name = f"{lat}, {lon}"
    elif args.ville:
        coords = geocode(args.ville)
        if coords is None:
            print(f"❌ Ville introuvable : {args.ville}", file=sys.stderr)
            print("Utilise --lat et --lon pour spécifier les coordonnées.", file=sys.stderr)
            sys.exit(1)
        lat, lon = coords
    else:
        # Défaut : Paris
        lat, lon = 48.8566, 2.3522
        ville_name = "Paris"

    try:
        data = fetch_meteo(lat, lon, min(args.days, 16))
    except urllib.error.URLError as e:
        print(f"❌ Erreur réseau : {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erreur : {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        data["_query"] = {"ville": ville_name, "lat": lat, "lon": lon}
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(format_meteo(data, ville_name))


if __name__ == "__main__":
    main()
```

### scripts/ratp.py

```python
#!/usr/bin/env python3
"""RATP/IDFM — Transports en commun Île-de-France via l'API PRIM.

Usage:
    python3 ratp.py traffic
    python3 ratp.py traffic --line "Métro 13"
    python3 ratp.py traffic --line "RER A"
    python3 ratp.py next "Châtelet"

Nécessite IDFM_API_KEY (gratuit sur https://prim.iledefrance-mobilites.fr).
"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.parse
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime

API_BASE = "https://prim.iledefrance-mobilites.fr/marketplace"


def get_api_key():
    key = os.environ.get("IDFM_API_KEY")
    if not key:
        print("❌ Variable d'environnement IDFM_API_KEY non définie.", file=sys.stderr)
        print("   Inscris-toi gratuitement sur https://prim.iledefrance-mobilites.fr", file=sys.stderr)
        print("   Puis : export IDFM_API_KEY=ta-clé", file=sys.stderr)
        sys.exit(1)
    return key


def api_call(endpoint, params=None, accept="application/json"):
    """Appel authentifié à l'API PRIM."""
    key = get_api_key()
    url = f"{API_BASE}{endpoint}"
    if params:
        url += "?" + urllib.parse.urlencode(params)

    req = urllib.request.Request(url, headers={
        "apikey": key,
        "Accept": accept,
        "User-Agent": "french-services/1.0",
    })

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            content = resp.read().decode()
            content_type = resp.headers.get("Content-Type", "")
            if "json" in content_type or content.strip().startswith(("{", "[")):
                return json.loads(content)
            elif "xml" in content_type or content.strip().startswith("<"):
                return {"_xml": content}
            return {"_raw": content}
    except urllib.error.HTTPError as e:
        if e.code == 401:
            print("❌ Clé API invalide. Vérifie IDFM_API_KEY.", file=sys.stderr)
        else:
            body = e.read().decode() if e.fp else ""
            print(f"❌ Erreur API ({e.code}): {body[:200]}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"❌ Erreur réseau : {e}", file=sys.stderr)
        sys.exit(1)


# Lignes connues IDFM (mapping nom → ID STIF)
LINES = {
    # Métro
    "métro 1": "IDFM:C01371", "metro 1": "IDFM:C01371", "m1": "IDFM:C01371",
    "métro 2": "IDFM:C01372", "metro 2": "IDFM:C01372", "m2": "IDFM:C01372",
    "métro 3": "IDFM:C01373", "metro 3": "IDFM:C01373", "m3": "IDFM:C01373",
    "métro 3b": "IDFM:C01386", "metro 3b": "IDFM:C01386", "m3b": "IDFM:C01386",
    "métro 4": "IDFM:C01374", "metro 4": "IDFM:C01374", "m4": "IDFM:C01374",
    "métro 5": "IDFM:C01375", "metro 5": "IDFM:C01375", "m5": "IDFM:C01375",
    "métro 6": "IDFM:C01376", "metro 6": "IDFM:C01376", "m6": "IDFM:C01376",
    "métro 7": "IDFM:C01377", "metro 7": "IDFM:C01377", "m7": "IDFM:C01377",
    "métro 7b": "IDFM:C01387", "metro 7b": "IDFM:C01387", "m7b": "IDFM:C01387",
    "métro 8": "IDFM:C01378", "metro 8": "IDFM:C01378", "m8": "IDFM:C01378",
    "métro 9": "IDFM:C01379", "metro 9": "IDFM:C01379", "m9": "IDFM:C01379",
    "métro 10": "IDFM:C01380", "metro 10": "IDFM:C01380", "m10": "IDFM:C01380",
    "métro 11": "IDFM:C01381", "metro 11": "IDFM:C01381", "m11": "IDFM:C01381",
    "métro 12": "IDFM:C01382", "metro 12": "IDFM:C01382", "m12": "IDFM:C01382",
    "métro 13": "IDFM:C01383", "metro 13": "IDFM:C01383", "m13": "IDFM:C01383",
    "métro 14": "IDFM:C01384", "metro 14": "IDFM:C01384", "m14": "IDFM:C01384",
    # RER
    "rer a": "IDFM:C01742", "a": "IDFM:C01742",
    "rer b": "IDFM:C01743", "b": "IDFM:C01743",
    "rer c": "IDFM:C01727", "c": "IDFM:C01727",
    "rer d": "IDFM:C01728", "d": "IDFM:C01728",
    "rer e": "IDFM:C01729", "e": "IDFM:C01729",
    # Tram
    "tram 1": "IDFM:C01389", "t1": "IDFM:C01389",
    "tram 2": "IDFM:C01390", "t2": "IDFM:C01390",
    "tram 3a": "IDFM:C01391", "t3a": "IDFM:C01391",
    "tram 3b": "IDFM:C01679", "t3b": "IDFM:C01679",
    "tram 4": "IDFM:C01843", "t4": "IDFM:C01843",
    "tram 5": "IDFM:C01684", "t5": "IDFM:C01684",
    "tram 6": "IDFM:C01794", "t6": "IDFM:C01794",
    "tram 7": "IDFM:C01774", "t7": "IDFM:C01774",
    "tram 8": "IDFM:C01795", "t8": "IDFM:C01795",
    "tram 9": "IDFM:C02317", "t9": "IDFM:C02317",
    "tram 11": "IDFM:C01999", "t11": "IDFM:C01999",
    "tram 13": "IDFM:C02528", "t13": "IDFM:C02528",
}


def resolve_line(name):
    """Résout un nom de ligne en identifiant IDFM."""
    key = name.lower().strip()
    if key in LINES:
        return LINES[key]
    # Essayer sans accents
    key_clean = key.replace("é", "e").replace("è", "e").replace("ê", "e")
    if key_clean in LINES:
        return LINES[key_clean]
    return None


def parse_siri_disruptions(xml_str):
    """Parse la réponse SIRI XML pour les perturbations."""
    try:
        root = ET.fromstring(xml_str)
    except ET.ParseError:
        return []

    # Namespace SIRI
    ns = {
        "siri": "http://www.siri.org.uk/siri",
    }

    disruptions = []
    # Chercher les PtSituationElement
    for elem in root.iter():
        if elem.tag.endswith("PtSituationElement"):
            disruption = {}

            for child in elem:
                tag = child.tag.split("}")[-1] if "}" in child.tag else child.tag

                if tag == "Summary":
                    disruption["summary"] = child.text or ""
                elif tag == "Description":
                    disruption["description"] = child.text or ""
                elif tag == "Severity":
                    disruption["severity"] = child.text or ""
                elif tag == "ReportType":
                    disruption["type"] = child.text or ""
                elif tag == "AffectedLines" or tag == "Affects":
                    for line_elem in child.iter():
                        line_tag = line_elem.tag.split("}")[-1] if "}" in line_elem.tag else line_elem.tag
                        if line_tag == "LineName" or line_tag == "PublishedLineName":
                            if line_elem.text:
                                disruption.setdefault("lines", []).append(line_elem.text)
                        elif line_tag == "LineRef":
                            if line_elem.text:
                                disruption.setdefault("line_refs", []).append(line_elem.text)

            if disruption:
                disruptions.append(disruption)

    return disruptions


def cmd_traffic(args):
    """État du trafic."""
    # API InfoTrafic IDFM (SIRI-SX)
    line_filter = None
    line_id = None

    if args.line:
        line_id = resolve_line(args.line)
        line_filter = args.line.lower()

    # Appel à l'API info trafic général
    data = api_call("/general-message", accept="application/json")

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return

    # Parser la réponse selon le format
    if isinstance(data, dict) and "_xml" in data:
        disruptions = parse_siri_disruptions(data["_xml"])
        if line_filter:
            filtered = []
            for d in disruptions:
                lines = d.get("lines", []) + d.get("line_refs", [])
                for l in lines:
                    if line_filter in l.lower():
                        filtered.append(d)
                        break
                if line_id:
                    for lr in d.get("line_refs", []):
                        if line_id in lr:
                            if d not in filtered:
                                filtered.append(d)
                            break
            disruptions = filtered

        if not disruptions:
            if args.line:
                print(f"✅ Pas de perturbation signalée sur {args.line}.")
            else:
                print("✅ Trafic normal sur l'ensemble du réseau.")
            return

        print(f"🚇 État du trafic{' — ' + args.line if args.line else ''}")
        print("=" * 50)

        for d in disruptions[:20]:
            severity = d.get("severity", "")
            summary = d.get("summary", "")
            desc = d.get("description", "")
            lines = d.get("lines", [])

            severity_icon = "⚠️"
            if severity.lower() in ("normal", "noimpact"):
                severity_icon = "ℹ️"
            elif severity.lower() in ("veryslight", "slight"):
                severity_icon = "⚡"

            line_str = f" [{', '.join(lines[:3])}]" if lines else ""
            print(f"\n  {severity_icon}{line_str} {summary}")
            if desc and desc != summary:
                # Tronquer la description
                desc_clean = desc.replace("\n", " ").strip()
                if len(desc_clean) > 150:
                    desc_clean = desc_clean[:150] + "…"
                print(f"     {desc_clean}")

    elif isinstance(data, dict):
        # Réponse JSON — format SIRI Lite
        siri = data.get("Siri", {}).get("ServiceDelivery", {})
        gm = siri.get("GeneralMessageDelivery", [{}])
        if isinstance(gm, list):
            gm = gm[0] if gm else {}
        messages = gm.get("InfoMessage", [])

        if line_filter:
            filtered = []
            for msg in messages:
                content = msg.get("Content", {})
                line_sections = content.get("LineSection", [])
                if isinstance(line_sections, dict):
                    line_sections = [line_sections]
                for ls in line_sections:
                    line_ref = ls.get("LineRef", {}).get("value", "")
                    if line_id and line_id in line_ref:
                        filtered.append(msg)
                        break
                    line_name = ls.get("LineName", [])
                    if isinstance(line_name, list):
                        for ln in line_name:
                            if isinstance(ln, dict) and line_filter in ln.get("value", "").lower():
                                if msg not in filtered:
                                    filtered.append(msg)
                                break
            messages = filtered

        if not messages:
            if args.line:
                print(f"✅ Pas de perturbation signalée sur {args.line}.")
            else:
                print("✅ Trafic normal sur l'ensemble du réseau.")
            return

        print(f"🚇 État du trafic{' — ' + args.line if args.line else ''}")
        print("=" * 50)

        for msg in messages[:20]:
            content = msg.get("Content", {})
            messages_list = content.get("Message", [])
            if isinstance(messages_list, dict):
                messages_list = [messages_list]

            text = ""
            for m in messages_list:
                mt = m.get("MessageText", {})
                if isinstance(mt, dict):
                    text = mt.get("value", "")
                elif isinstance(mt, list) and mt:
                    text = mt[0].get("value", "")
                if text:
                    break

            line_sections = content.get("LineSection", [])
            if isinstance(line_sections, dict):
                line_sections = [line_sections]
            line_names = []
            for ls in line_sections:
                ln = ls.get("LineName", [])
                if isinstance(ln, list):
                    for l in ln:
                        if isinstance(l, dict):
                            line_names.append(l.get("value", ""))
                elif isinstance(ln, dict):
                    line_names.append(ln.get("value", ""))

            line_str = f" [{', '.join(line_names[:3])}]" if line_names else ""

            # Nettoyer le texte
            if text:
                import re
                text_clean = re.sub(r'<[^>]+>', '', text).strip()
                if len(text_clean) > 200:
                    text_clean = text_clean[:200] + "…"
                print(f"\n  ⚠️{line_str} {text_clean}")
    else:
        print("❌ Format de réponse inattendu.", file=sys.stderr)


def cmd_next(args):
    """Prochains passages à un arrêt."""
    # Rechercher l'arrêt via l'API
    stop_name = args.stop

    # Utiliser l'API de recherche de lieux IDFM
    params = {"q": stop_name, "type": "stop_area", "count": 1}

    # L'API PRIM utilise Navitia en backend pour certains endpoints
    key = get_api_key()
    search_url = f"{API_BASE}/navitia/places?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(search_url, headers={
        "apikey": key,
        "Accept": "application/json",
        "User-Agent": "french-services/1.0",
    })

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            search_data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"❌ Arrêt introuvable : {stop_name}", file=sys.stderr)
        else:
            body = e.read().decode() if e.fp else ""
            print(f"❌ Erreur recherche ({e.code}): {body[:200]}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"❌ Erreur réseau : {e}", file=sys.stderr)
        sys.exit(1)

    places = search_data.get("places", [])
    if not places:
        print(f"❌ Arrêt introuvable : {stop_name}", file=sys.stderr)
        sys.exit(1)

    stop = places[0]
    stop_id = stop["id"]
    stop_label = stop.get("name", stop_name)

    # Récupérer les prochains passages
    dep_url = f"{API_BASE}/navitia/stop_areas/{stop_id}/departures"
    dep_params = {"count": args.count}
    dep_url += "?" + urllib.parse.urlencode(dep_params)

    req = urllib.request.Request(dep_url, headers={
        "apikey": key,
        "Accept": "application/json",
        "User-Agent": "french-services/1.0",
    })

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            dep_data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode() if e.fp else ""
        print(f"❌ Erreur ({e.code}): {body[:200]}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"❌ Erreur réseau : {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(dep_data, ensure_ascii=False, indent=2))
        return

    departures = dep_data.get("departures", [])
    if not departures:
        print(f"❌ Aucun passage trouvé pour {stop_label}.")
        return

    print(f"🚇 Prochains passages — {stop_label}")
    print("=" * 50)

    for dep in departures:
        dt_info = dep.get("stop_date_time", {})
        dep_time = dt_info.get("departure_date_time", "")
        base_time = dt_info.get("base_departure_date_time", "")

        display = dep.get("display_informations", {})
        mode = display.get("commercial_mode", "")
        code = display.get("code", "")
        direction = display.get("direction", "")
        headsign = display.get("headsign", "")
        color = display.get("color", "")

        # Formater l'heure
        try:
            dt = datetime.strptime(dep_time, "%Y%m%dT%H%M%S")
            time_str = dt.strftime("%H:%M")
            # Calculer le temps restant
            now = datetime.now()
            diff = (dt - now).total_seconds()
            if 0 < diff < 3600:
                mins = int(diff / 60)
                time_str += f" ({mins} min)"
        except (ValueError, TypeError):
            time_str = dep_time

        # Retard ?
        delay = ""
        if base_time and dep_time and base_time != dep_time:
            try:
                base_dt = datetime.strptime(base_time, "%Y%m%dT%H%M%S")
                delay = f" ⚠️ (prévu {base_dt.strftime('%H:%M')})"
            except ValueError:
                pass

        label = f"{mode} {code}".strip()
        dest = direction.split(" (")[0] if direction else headsign

        print(f"  {time_str}{delay}  {label:15s} → {dest}")


def main():
    parser = argparse.ArgumentParser(
        description="RATP/IDFM — Transports en commun Île-de-France",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", help="Commande")

    # traffic
    p_traffic = sub.add_parser("traffic", help="État du trafic")
    p_traffic.add_argument("--line", help="Filtrer par ligne (ex: 'Métro 13', 'RER A')")
    p_traffic.add_argument("--json", action="store_true", help="Sortie JSON")

    # next
    p_next = sub.add_parser("next", help="Prochains passages à un arrêt")
    p_next.add_argument("stop", help="Nom de l'arrêt")
    p_next.add_argument("--count", type=int, default=10, help="Nombre de résultats")
    p_next.add_argument("--json", action="store_true", help="Sortie JSON")

    args = parser.parse_args()

    if args.command == "traffic":
        cmd_traffic(args)
    elif args.command == "next":
        cmd_next(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/sncf.py

```python
#!/usr/bin/env python3
"""SNCF — Recherche de trains via l'API Navitia.

Usage:
    python3 sncf.py search Paris Lyon
    python3 sncf.py search Paris Marseille --date 2025-01-15 --time 08:00
    python3 sncf.py departures Paris
    python3 sncf.py disruptions

Nécessite SNCF_API_KEY (token Navitia — gratuit sur https://navitia.io).
"""

import argparse
import base64
import json
import os
import sys
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime, timedelta

API_BASE = "https://api.navitia.io/v1"
COVERAGE = "fr-sw"  # couverture nationale SNCF

# Alias de gares courantes
GARE_ALIASES = {
    "paris": "Paris",
    "gare de lyon": "Paris Gare de Lyon",
    "gare du nord": "Paris Gare du Nord",
    "gare montparnasse": "Paris Montparnasse",
    "gare de l'est": "Paris Gare de l'Est",
    "gare saint-lazare": "Paris Saint-Lazare",
    "lyon": "Lyon",
    "marseille": "Marseille Saint-Charles",
    "toulouse": "Toulouse Matabiau",
    "bordeaux": "Bordeaux Saint-Jean",
    "lille": "Lille",
    "strasbourg": "Strasbourg",
    "nantes": "Nantes",
    "nice": "Nice",
    "montpellier": "Montpellier Saint-Roch",
    "rennes": "Rennes",
}


def get_api_key():
    key = os.environ.get("SNCF_API_KEY")
    if not key:
        print("❌ Variable d'environnement SNCF_API_KEY non définie.", file=sys.stderr)
        print("   Obtiens un token gratuit sur https://navitia.io", file=sys.stderr)
        print("   Puis : export SNCF_API_KEY=ton-token", file=sys.stderr)
        sys.exit(1)
    return key


def api_call(endpoint, params=None):
    """Appel authentifié à l'API Navitia."""
    key = get_api_key()
    url = f"{API_BASE}{endpoint}"
    if params:
        url += "?" + urllib.parse.urlencode(params)

    # Navitia utilise l'auth Basic avec la clé comme username
    auth = base64.b64encode(f"{key}:".encode()).decode()
    req = urllib.request.Request(url, headers={
        "Authorization": f"Basic {auth}",
        "User-Agent": "french-services/1.0",
    })

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode() if e.fp else ""
        if e.code == 401:
            print("❌ Clé API invalide. Vérifie SNCF_API_KEY.", file=sys.stderr)
        elif e.code == 404:
            print(f"❌ Ressource non trouvée : {endpoint}", file=sys.stderr)
        else:
            print(f"❌ Erreur API ({e.code}): {body[:200]}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"❌ Erreur réseau : {e}", file=sys.stderr)
        sys.exit(1)


def resolve_place(name):
    """Résout un nom de lieu en identifiant Navitia."""
    alias = GARE_ALIASES.get(name.lower(), name)
    data = api_call("/places", {"q": alias, "type[]": "stop_area", "count": 1})
    places = data.get("places", [])
    if not places:
        print(f"❌ Lieu introuvable : {name}", file=sys.stderr)
        sys.exit(1)
    return places[0]


def parse_datetime(date_str, time_str=None):
    """Parse une date et heure en format Navitia (YYYYMMDDTHHmmss)."""
    now = datetime.now()

    if date_str == "demain":
        dt = now + timedelta(days=1)
    elif date_str == "après-demain":
        dt = now + timedelta(days=2)
    elif date_str == "aujourd'hui" or date_str == "aujourdhui":
        dt = now
    else:
        try:
            dt = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            try:
                dt = datetime.strptime(date_str, "%d/%m/%Y")
            except ValueError:
                print(f"❌ Format de date invalide : {date_str}", file=sys.stderr)
                print("   Formats acceptés : YYYY-MM-DD, DD/MM/YYYY, demain, après-demain", file=sys.stderr)
                sys.exit(1)

    if time_str:
        try:
            t = datetime.strptime(time_str, "%H:%M")
            dt = dt.replace(hour=t.hour, minute=t.minute, second=0)
        except ValueError:
            print(f"❌ Format d'heure invalide : {time_str} (attendu HH:MM)", file=sys.stderr)
            sys.exit(1)
    else:
        if date_str not in ("aujourd'hui", "aujourdhui") and dt.date() != now.date():
            dt = dt.replace(hour=8, minute=0, second=0)

    return dt.strftime("%Y%m%dT%H%M%S")


def format_duration(seconds):
    """Formate une durée en heures et minutes."""
    h = seconds // 3600
    m = (seconds % 3600) // 60
    if h > 0:
        return f"{h}h{m:02d}"
    return f"{m} min"


def format_time(iso_str):
    """Formate un datetime ISO Navitia en heure lisible."""
    try:
        dt = datetime.strptime(iso_str, "%Y%m%dT%H%M%S")
        return dt.strftime("%H:%M")
    except (ValueError, TypeError):
        return iso_str or "?"


def cmd_search(args):
    """Recherche d'itinéraire."""
    from_place = resolve_place(args.origin)
    to_place = resolve_place(args.destination)

    params = {
        "from": from_place["id"],
        "to": to_place["id"],
        "count": args.count,
    }

    if args.date:
        params["datetime"] = parse_datetime(args.date, args.time)

    data = api_call("/journeys", params)

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return

    journeys = data.get("journeys", [])
    if not journeys:
        print("❌ Aucun trajet trouvé.")
        return

    from_name = from_place.get("name", args.origin)
    to_name = to_place.get("name", args.destination)
    print(f"🚄 Trajets {from_name} → {to_name}")
    print("=" * 50)

    for i, j in enumerate(journeys, 1):
        dep = format_time(j.get("departure_date_time"))
        arr = format_time(j.get("arrival_date_time"))
        dur = j.get("duration", 0)
        nb_transfers = j.get("nb_transfers", 0)

        sections = j.get("sections", [])
        modes = []
        for s in sections:
            if s.get("type") == "public_transport":
                display = s.get("display_informations", {})
                name = display.get("commercial_mode", "")
                code = display.get("code", "")
                headsign = display.get("headsign", "")
                if name or code:
                    label = f"{name} {code}".strip()
                    if headsign:
                        label += f" ({headsign})"
                    modes.append(label)

        print(f"\n  🕐 {dep} → {arr}  ({format_duration(dur)})")
        if modes:
            print(f"     {' → '.join(modes)}")
        if nb_transfers > 0:
            print(f"     🔄 {nb_transfers} correspondance{'s' if nb_transfers > 1 else ''}")

        # Prix si disponible
        fare = j.get("fare", {})
        total = fare.get("total", {}).get("value")
        if total and total != "0":
            print(f"     💰 {total} €")


def cmd_departures(args):
    """Prochains départs depuis une gare."""
    place = resolve_place(args.station)

    params = {"count": args.count}
    if args.date:
        params["from_datetime"] = parse_datetime(args.date, args.time)

    stop_id = place["id"]
    data = api_call(f"/coverage/fr-sw/stop_areas/{stop_id}/departures", params)

    # Fallback sur fr-idf si rien trouvé
    departures = data.get("departures", [])
    if not departures:
        try:
            data = api_call(f"/coverage/fr-idf/stop_areas/{stop_id}/departures", params)
            departures = data.get("departures", [])
        except SystemExit:
            pass

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return

    if not departures:
        print(f"❌ Aucun départ trouvé depuis {place.get('name', args.station)}.")
        return

    print(f"🚄 Prochains départs — {place.get('name', args.station)}")
    print("=" * 50)

    for dep in departures:
        dt_info = dep.get("stop_date_time", {})
        dep_time = format_time(dt_info.get("departure_date_time"))
        base_time = format_time(dt_info.get("base_departure_date_time"))

        display = dep.get("display_informations", {})
        mode = display.get("commercial_mode", "")
        code = display.get("code", "")
        direction = display.get("direction", "")
        headsign = display.get("headsign", "")

        label = f"{mode} {code}".strip()
        delay = ""
        if base_time and dep_time and base_time != dep_time:
            delay = f" ⚠️ (prévu {base_time})"

        dest = direction.split(" (")[0] if direction else headsign
        print(f"  {dep_time}{delay}  {label:15s} → {dest}")


def cmd_disruptions(args):
    """Perturbations en cours."""
    params = {"count": args.count}
    data = api_call(f"/coverage/fr-sw/disruptions", params)

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return

    disruptions = data.get("disruptions", [])
    if not disruptions:
        print("✅ Aucune perturbation en cours.")
        return

    print("⚠️ Perturbations SNCF en cours")
    print("=" * 50)

    for d in disruptions:
        cause = d.get("cause", "Inconnu")
        severity = d.get("severity", {}).get("name", "")
        messages = d.get("messages", [])
        text = ""
        for m in messages:
            if m.get("channel", {}).get("name") == "titre":
                text = m.get("text", "")
                break
        if not text and messages:
            text = messages[0].get("text", "")

        # Lignes impactées
        impacted = d.get("impacted_objects", [])
        lines = []
        for obj in impacted:
            pt = obj.get("pt_object", {})
            if pt.get("embedded_type") == "line":
                lines.append(pt.get("name", ""))

        print(f"\n  ⚠️ {severity}: {cause}")
        if text:
            # Nettoyer le HTML basique
            import re
            text_clean = re.sub(r'<[^>]+>', '', text)[:200]
            print(f"     {text_clean}")
        if lines:
            print(f"     Lignes : {', '.join(lines[:5])}")


def main():
    parser = argparse.ArgumentParser(
        description="SNCF — Recherche de trains via l'API Navitia",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", help="Commande")

    # search
    p_search = sub.add_parser("search", help="Rechercher un itinéraire")
    p_search.add_argument("origin", help="Ville/gare de départ")
    p_search.add_argument("destination", help="Ville/gare d'arrivée")
    p_search.add_argument("--date", help="Date (YYYY-MM-DD, DD/MM/YYYY, demain, après-demain)")
    p_search.add_argument("--time", help="Heure de départ (HH:MM)")
    p_search.add_argument("--count", type=int, default=5, help="Nombre de résultats (défaut: 5)")
    p_search.add_argument("--json", action="store_true", help="Sortie JSON")

    # departures
    p_dep = sub.add_parser("departures", help="Prochains départs depuis une gare")
    p_dep.add_argument("station", help="Nom de la gare")
    p_dep.add_argument("--date", help="Date")
    p_dep.add_argument("--time", help="Heure")
    p_dep.add_argument("--count", type=int, default=10, help="Nombre de résultats")
    p_dep.add_argument("--json", action="store_true", help="Sortie JSON")

    # disruptions
    p_dis = sub.add_parser("disruptions", help="Perturbations en cours")
    p_dis.add_argument("--count", type=int, default=10, help="Nombre de résultats")
    p_dis.add_argument("--json", action="store_true", help="Sortie JSON")

    args = parser.parse_args()

    if args.command == "search":
        cmd_search(args)
    elif args.command == "departures":
        cmd_departures(args)
    elif args.command == "disruptions":
        cmd_disruptions(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

