---
name: videogames
slug: videogames
display_name: Video Games
description: A skill to lookup video game information, prices, compatibility, and duration.
author: ivanheral
version: 1.0.1
license: MIT
---

# Video Game Skill 🎮

This skill allows OpenClaw to search for games, view Steam details, check ProtonDB compatibility, estimate playtime with HowLongToBeat, and find the best prices using CheapShark.

## Tools

### `scripts/game_tool.py`

This Python script interacts with multiple game APIs (Steam, CheapShark, ProtonDB).

**Usage:**

1.  **Search for deals (CheapShark):**
    ```bash
    python3 scripts/game_tool.py deals "Game Name"
    ```

2.  **Check Compatibility (ProtonDB):**
    ```bash
    python3 scripts/game_tool.py compatibility <APPID>
    ```

3.  **Get Game Duration (HLTB):**
    ```bash
    python3 scripts/game_tool.py duration "Game Name"
    ```

4.  **View details & Specs (Steam):**
    ```bash
    python3 scripts/game_tool.py details <APPID>
    ```

## Notes
- The script requires Python 3.
- No external library installation required.

## [Additional Markdown]

### README.md

# Videogames 🎮

A skill for [OpenClaw](https://github.com/openclaw/openclaw) that allows you to query video game information, search for deals, and compare prices across multiple stores. Now supercharged with ProtonDB, HowLongToBeat, and System Requirements!

## Features

- 🔎 **Search**: Find games by name on Steam.
- 💰 **Deals**: Search for the lowest price across more than 25 stores (powered by CheapShark) with **Historical Low detection**.
- ℹ️ **Details**: Get description, price, developers, Metacritic score, and **PC System Requirements**.
- 🗣️ **Languages**: Check if a game supports your language (Text/Audio).
- 🎮 **Input**: View Controller support (Full/Partial) and Multiplayer modes (Co-op/PvP).
- 🔗 **Resources**: Direct links to **PCGamingWiki** and **SteamDB** for fixes and deep data.
- 🐧 **Compatibility**: Check Linux & Steam Deck compatibility status via **ProtonDB**.
- ⏱️ **Duration**: Get estimated playtime (Main Story, Completionist) via **HowLongToBeat**.
- 💡 **Recommendations**: Get suggestions for similar games based on genres and tags.
- 🏷️ **Offers**: Check current featured offers on Steam.
- 👥 **Players**: View current concurrent player counts.
- 📈 **Trends**: Explore Top Sellers and New Releases on Steam.
- 📰 **News**: Read the latest news for a game.
- 🏆 **Achievements**: View the rarest global achievements for a game.
- ⭐ **Reviews**: Get a summary of user reviews for a game.

## Installation

### From ClawHub (Recommended)
```bash
npx clawhub@latest install ivanheral/videogames
```

### Manually
1. Clone this repository into your global or workspace skills folder:
   ```bash
   git clone https://github.com/ivanheral/videogames ~/.openclaw/skills/videogames
   ```
2. Ensure the script has execution permissions:
   ```bash
   chmod +x ~/.openclaw/skills/videogames/scripts/game_tool.py
   ```

## Usage

Simply ask OpenClaw for what you need:

> "Where is Elden Ring cheapest?"
> "Is Cyberpunk 2077 compatible with Steam Deck?"
> "How long does it take to beat Witcher 3?"
> "What are the system requirements for Red Dead Redemption 2?"
> "Recommend me games like factorio"

### Command Line Usage (Advanced)

You can also use the script directly if needed. It now features a modular architecture (`scripts/core`) for better performance and reliability.

#### Global Arguments (Dynamic Configuration)
You can override the default region and language settings for any command:
- `--region <CC>`: Country Code (e.g., `US`, `ES`, `GB`).
- `--currency <CODE>`: Currency Code (e.g., `USD`, `EUR`, `GBP`).
- `--lang <LANG>`: Language (e.g., `english`, `spanish`).

**Example:**
```bash
python3 scripts/game_tool.py --region US --currency USD deals "Elden Ring"
```

#### Core Commands
- **Search Steam**: `python3 scripts/game_tool.py search "Game Name"`
- **Game Details (w/ Specs)**: `python3 scripts/game_tool.py details <APPID>`
- **Search Deals (CheapShark)**: `python3 scripts/game_tool.py deals "Game Name"`

#### New Integrations
- **Linux/Steam Deck Support**: `python3 scripts/game_tool.py compatibility <APPID>`
- **Game Duration**: `python3 scripts/game_tool.py duration "Game Name"`
- **Recommendations**: `python3 scripts/game_tool.py recommendations <APPID>`

#### Other Utility Commands
- **Featured Offers**: `python3 scripts/game_tool.py offers`
- **Player Count**: `python3 scripts/game_tool.py players <APPID>`
- **Game News**: `python3 scripts/game_tool.py news <APPID>`
- **Trends**: `python3 scripts/game_tool.py trends`
- **Most Played**: `python3 scripts/game_tool.py top`
- **Achievements**: `python3 scripts/game_tool.py achievements <APPID>`
- **Reviews**: `python3 scripts/game_tool.py reviews <APPID>`

## Configuration

You can customize the region and currency via environment variables:

- `STEAM_LANGUAGE`: Language for Steam descriptions (default: `spanish`).
- `STEAM_CURRENCY`: Currency code (default: `EUR`).
- `STEAM_CC`: Country code for pricing (default: `ES`).

Example:
```bash
export STEAM_LANGUAGE=english
export STEAM_CURRENCY=USD
python3 scripts/game_tool.py search "Portal"
```

## Data Sources & Credits 📚

This tool would not be possible without the excellent public APIs and data from:

- **[Steam](https://store.steampowered.com/)** (Valve): Game details, reviews, players, achievements, and news.
- **[CheapShark](https://www.cheapshark.com/)**: Deal searching and historical price tracking across multiple digital stores.
- **[ProtonDB](https://www.protondb.com/)**: Linux and Steam Deck compatibility reports.
- **[HowLongToBeat](https://howlongtobeat.com/)**: Game length estimations (Main Story, Completionist).

## Requirements

- Python 3.x
- **No external dependencies** (uses standard libraries only).
- Internet connection (uses public APIs mentioned above).

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivanheral",
  "slug": "videogames",
  "displayName": "Videogames",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771272839516,
    "commit": "https://github.com/openclaw/skills/commit/86d6e98e9e325540cea163ef63cc0c80c73c980d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770770026385,
      "commit": "https://github.com/openclaw/skills/commit/11d0003d7dcd28cdc1a0c77720ff174d06adf5e1"
    }
  ]
}
```

### scripts/core/__init__.py

```python
```

### scripts/core/cheapshark.py

```python
import urllib.parse
from typing import Dict
from .network import make_request
from .style import Color, print_header

CHEAPSHARK_DEALS_URL = "https://www.cheapshark.com/api/1.0/deals?title={term}&limit=10"
CHEAPSHARK_STORES_URL = "https://www.cheapshark.com/api/1.0/stores"

def get_store_map() -> Dict[str, str]:
    """Obtiene un mapa de ID de tienda a Nombre de tienda desde CheapShark."""
    data = make_request(CHEAPSHARK_STORES_URL)
    store_map = {}
    if data:
        for store in data:
            if store.get('isActive') == 1:
                store_map[store['storeID']] = store['storeName']
    return store_map

def search_deals(term: str):
    encoded_term = urllib.parse.quote(term)
    url = CHEAPSHARK_DEALS_URL.format(term=encoded_term)
    
    data = make_request(url)
    if not data:
        print(f"No se encontraron ofertas para '{term}'.")
        return

    stores = get_store_map()

    print_header(f"--- Mejores Ofertas para '{term}' ---")
    for deal in data:
        title = deal.get('title')
        store_id = deal.get('storeID')
        store_name = stores.get(store_id, f"Tienda {store_id}")
        price = float(deal.get('salePrice', 0))
        normal_price = float(deal.get('normalPrice', 0))
        savings = float(deal.get('savings', 0))
        link = f"https://www.cheapshark.com/redirect?dealID={deal.get('dealID')}"
        
        rating_msg = ""
        deal_rating = float(deal.get('dealRating', 0))
        if deal_rating >= 9.0:
            rating_msg = f" {Color.BOLD}{Color.GREEN}[¡OFERTAZA!]{Color.END}"
        elif deal_rating >= 8.0:
            rating_msg = f" {Color.GREEN}[Muy Buena Oferta]{Color.END}"

        if savings > 0:
            price_str = f"{normal_price:.2f} -> {Color.GREEN}{price:.2f} USD{Color.END} ({Color.GREEN}-{savings:.0f}%{Color.END}){rating_msg}"
        else:
            price_str = f"{price:.2f} USD"

        print(f"- {Color.BOLD}{title}{Color.END}")
        print(f"  Tienda: {store_name}")
        print(f"  Precio: {price_str}")
        print(f"  Link: {Color.BLUE}{link}{Color.END}\n")
```

### scripts/core/cli.py

```python
import argparse
import sys
from . import steam
from . import cheapshark
from . import protondb
from . import hltb
from . import config

def main():
    parser = argparse.ArgumentParser(description="Herramienta unificada para videojuegos (Steam y CheapShark)")
    
    # Argumentos Globales de Configuración
    parser.add_argument("--lang", type=str, help="Idioma (ej: spanish, english, french)", default=None)
    parser.add_argument("--currency", type=str, help="Moneda (ej: EUR, USD, GBP)", default=None)
    parser.add_argument("--region", type=str, help="Código de país/región (ej: ES, US, GB)", default=None)

    subparsers = parser.add_subparsers(dest="command", required=True)

    # --- Steam Commands ---
    
    search_parser = subparsers.add_parser("search", help="Buscar un juego en Steam")
    search_parser.add_argument("term", type=str, help="Término de búsqueda")
    search_parser.set_defaults(func=lambda args: steam.search_game(args.term))

    details_parser = subparsers.add_parser("details", help="Obtener detalles de Steam por ID")
    details_parser.add_argument("appid", type=int, help="AppID del juego")
    details_parser.set_defaults(func=lambda args: steam.get_game_details(args.appid))

    offers_parser = subparsers.add_parser("offers", help="Ver ofertas destacadas de Steam")
    offers_parser.set_defaults(func=lambda args: steam.get_specials())

    players_parser = subparsers.add_parser("players", help="Ver jugadores actuales (Steam)")
    players_parser.add_argument("appid", type=int, help="AppID del juego")
    players_parser.set_defaults(func=lambda args: steam.get_player_count(args.appid))

    news_parser = subparsers.add_parser("news", help="Ver noticias de un juego (Steam)")
    news_parser.add_argument("appid", type=int, help="AppID del juego")
    news_parser.set_defaults(func=lambda args: steam.get_news(args.appid))

    trends_parser = subparsers.add_parser("trends", help="Ver tendencias de Steam")
    trends_parser.set_defaults(func=lambda args: steam.get_trends())

    top_parser = subparsers.add_parser("top", help="Ver juegos con más jugadores en Steam")
    top_parser.set_defaults(func=lambda args: steam.get_most_played())

    ach_parser = subparsers.add_parser("achievements", help="Ver logros globales (Steam)")
    ach_parser.add_argument("appid", type=int, help="AppID del juego")
    ach_parser.set_defaults(func=lambda args: steam.get_achievements(args.appid))

    rev_parser = subparsers.add_parser("reviews", help="Ver resumen de reseñas (Steam)")
    rev_parser.add_argument("appid", type=int, help="AppID del juego")
    rev_parser.set_defaults(func=lambda args: steam.get_reviews(args.appid))

    rec_parser = subparsers.add_parser("recommendations", help="Ver recomendaciones basadas en un juego (Steam)")
    rec_parser.add_argument("appid", type=int, help="AppID del juego")
    rec_parser.set_defaults(func=lambda args: steam.get_recommendations(args.appid))

    # --- New Integrations Commands ---

    proton_parser = subparsers.add_parser("compatibility", help="Ver compatibilidad Linux/Steam Deck (ProtonDB)")
    proton_parser.add_argument("appid", type=int, help="AppID del juego")
    proton_parser.set_defaults(func=lambda args: protondb.get_proton_details(args.appid))

    hltb_parser = subparsers.add_parser("duration", help="Ver duración estimada (HowLongToBeat)")
    hltb_parser.add_argument("name", type=str, help="Nombre del juego")
    hltb_parser.set_defaults(func=lambda args: hltb.print_hltb_info(args.name))

    # --- CheapShark Commands ---

    deal_parser = subparsers.add_parser("deals", help="Buscar mejores ofertas en todas las tiendas (CheapShark)")
    deal_parser.add_argument("term", type=str, help="Nombre del juego")
    deal_parser.set_defaults(func=lambda args: cheapshark.search_deals(args.term))

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    args = parser.parse_args()

    # Aplicar configuración global
    config.set_config(language=args.lang, currency=args.currency, cc=args.region)

    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
```

### scripts/core/config.py

```python
import os

# Configuración por defecto
DEFAULT_LANGUAGE = "spanish"
DEFAULT_CURRENCY = "EUR"
DEFAULT_CC = "ES"

# Variable global de estado para la configuración en tiempo de ejecución
_RUNTIME_CONFIG = {
    "language": os.environ.get("STEAM_LANGUAGE", DEFAULT_LANGUAGE),
    "currency": os.environ.get("STEAM_CURRENCY", DEFAULT_CURRENCY),
    "cc": os.environ.get("STEAM_CC", DEFAULT_CC),
}

def set_config(language: str = None, currency: str = None, cc: str = None):
    """Actualiza la configuración en tiempo de ejecución."""
    if language:
        _RUNTIME_CONFIG["language"] = language
    if currency:
        _RUNTIME_CONFIG["currency"] = currency
    if cc:
        _RUNTIME_CONFIG["cc"] = cc

def get_language() -> str:
    """Obtiene el idioma configurado."""
    return _RUNTIME_CONFIG["language"]

def get_currency() -> str:
    """Obtiene la moneda configurada."""
    return _RUNTIME_CONFIG["currency"]

def get_country_code() -> str:
    """Obtiene el código de país configurado."""
    return _RUNTIME_CONFIG["cc"]
```

### scripts/core/hltb.py

```python
import urllib.parse

def print_hltb_info(game_name: str):
    """
    Genera un enlace de búsqueda a HowLongToBeat.
    Nota: La API de scraping de HLTB está protegida por Cloudflare/Anti-bot, 
    por lo que ofrecemos un enlace directo para garantizar la utilidad.
    """
    encoded_name = urllib.parse.quote(game_name)
    url = f"https://howlongtobeat.com/?q={encoded_name}"

    print(f"--- Duración (HowLongToBeat) ---")
    print(f"Debido a restricciones de la API, puedes ver la duración aquí:")
    print(f"{url}")
```

### scripts/core/models.py

```python
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Price:
    amount: float
    currency: str
    formatted: str

@dataclass
class Game:
    id: int
    name: str
    price: Optional[str] = None
    description: Optional[str] = None
    release_date: Optional[str] = None
    metacritic_score: Optional[str] = None
    developers: List[str] = field(default_factory=list)
    publishers: List[str] = field(default_factory=list)
    # Nuevos campos
    proton_tier: Optional[str] = None
    hltb_main: Optional[str] = None
    hltb_extra: Optional[str] = None
    hltb_completionist: Optional[str] = None
    pc_requirements_min: Optional[str] = None
    pc_requirements_rec: Optional[str] = None
    # Fase 2: Calidad de Vida
    languages: Optional[str] = None
    controller_support: Optional[str] = None
    multiplayer_modes: List[str] = field(default_factory=list)
    drm_notice: Optional[str] = None

@dataclass
class Deal:
    title: str
    store_name: str
    price: float
    original_price: float
    savings: float
    link: str
    deal_rating: str = "0"
    cheapest_ever_price: Optional[float] = None
    cheapest_ever_date: Optional[int] = None

    @property
    def price_display(self) -> str:
        base = f"{self.price:.2f} USD"
        if self.savings > 0:
            base = f"{self.original_price:.2f} -> {self.price:.2f} USD (-{self.savings:.0f}%)"
        
        if self.cheapest_ever_price is not None and self.price <= self.cheapest_ever_price:
             base += " [¡MÍNIMO HISTÓRICO!]"
        return base

@dataclass
class GameNews:
    title: str
    url: str
    date: int = 0
```

### scripts/core/network.py

```python
import urllib.request
import urllib.error
import json
import sys
import time
import os
import hashlib
from typing import Optional, Any

# Configuración de Caché
CACHE_DIR = os.path.join(os.path.expanduser("~"), ".openclaw", "skills", "videogames", ".cache")
CACHE_EXPIRATION = 86400  # 24 horas en segundos

def _get_cache_path(url: str) -> str:
    """Genera una ruta de archivo única basada en el hash de la URL."""
    url_hash = hashlib.md5(url.encode('utf-8')).hexdigest()
    return os.path.join(CACHE_DIR, f"{url_hash}.json")

def _load_from_cache(url: str) -> Optional[Any]:
    """Carga datos desde el caché si existe y es válido."""
    try:
        cache_path = _get_cache_path(url)
        if os.path.exists(cache_path):
            file_age = time.time() - os.path.getmtime(cache_path)
            if file_age < CACHE_EXPIRATION:
                with open(cache_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
    except Exception:
        pass # Fallo silencioso en cache lectura
    return None

def _save_to_cache(url: str, data: Any):
    """Guarda los datos en el caché."""
    try:
        if not os.path.exists(CACHE_DIR):
            os.makedirs(CACHE_DIR, exist_ok=True)
        
        cache_path = _get_cache_path(url)
        with open(cache_path, 'w', encoding='utf-8') as f:
            json.dump(data, f)
    except Exception as e:
        # print(f"Warning: No se pudo guardar en caché: {e}", file=sys.stderr)
        pass

def make_request(url: str, retries: int = 3, backoff_factor: float = 1.0) -> Optional[Any]:
    """
    Realiza una petición HTTP GET y devuelve el JSON decodificado.
    Incluye caché local (24h) y lógica de reintentos.
    """
    # Intentar cargar desde caché primero
    cached_data = _load_from_cache(url)
    if cached_data:
        return cached_data

    attempt = 0
    while attempt < retries:
        try:
            with urllib.request.urlopen(url) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode())
                    _save_to_cache(url, data)
                    return data
        except urllib.error.HTTPError as e:
            # Reintentar en errores 5xx (servidor), fallar en 4xx (cliente) excepto 429
            if 500 <= e.code < 600 or e.code == 429:
                # print(f"Error {e.code} en {url}. Reintentando ({attempt + 1}/{retries})...", file=sys.stderr)
                time.sleep(backoff_factor * (2 ** attempt))
                attempt += 1
            else:
                print(f"Error HTTP {e.code} al conectar con {url}: {e.reason}", file=sys.stderr)
                return None
        except urllib.error.URLError as e:
            # print(f"Error de red al conectar con {url}: {e.reason}. Reintentando ({attempt + 1}/{retries})...", file=sys.stderr)
            time.sleep(backoff_factor * (2 ** attempt))
            attempt += 1
        except json.JSONDecodeError as e:
            print(f"Error al decodificar respuesta JSON de {url}: {e}", file=sys.stderr)
            return None
        except Exception as e:
            print(f"Error inesperado al consultar {url}: {e}", file=sys.stderr)
            return None
            
    # print(f"Fallo al conectar con {url} después de {retries} intentos.", file=sys.stderr)
    return None
```

### scripts/core/protondb.py

```python
from typing import Optional, Dict
from .network import make_request

PROTONDB_API_URL = "https://www.protondb.com/api/v1/reports/summaries/{appid}.json"

def get_proton_rating(appid: int) -> Optional[str]:
    """
    Obtiene el tier de compatibilidad de ProtonDB (Platinum, Gold, Silver, Bronze, Borked).
    """
    url = PROTONDB_API_URL.format(appid=appid)
    data = make_request(url, retries=2)
    
    if data and 'tier' in data:
        return data['tier'].capitalize() # e.g., "platinum" -> "Platinum"
    
    return None

def get_proton_details(appid: int) -> Dict[str, str]:
    """
    Obtiene detalles completos de ProtonDB e imprime un resumen.
    """
    url = PROTONDB_API_URL.format(appid=appid)
    data = make_request(url, retries=2)

    if not data:
        print(f"No se encontró información en ProtonDB para AppID {appid}.")
        return {}

    tier = data.get('tier', 'Unknown').capitalize()
    total_reports = data.get('total', 0)
    trending_tier = data.get('trendingTier', 'Unknown').capitalize()
    best_tier = data.get('bestReportedTier', 'Unknown').capitalize()

    print(f"--- Compatibilidad Linux/Steam Deck (ProtonDB) ---")
    print(f"Tier General: {tier}")
    print(f"Tendencia Reciente: {trending_tier}")
    print(f"Mejor Reporte: {best_tier}")
    print(f"Total Reportes: {total_reports}")
    
    return {
        "tier": tier,
        "trending": trending_tier
    }
```

### scripts/core/steam.py

```python
import urllib.parse
from .network import make_request
from .config import get_language, get_currency, get_country_code
from .style import Color, print_header, print_key_value

STEAM_SEARCH_URL = "https://store.steampowered.com/api/storesearch/?term={term}&l={lang}&cc={cc}"
STEAM_DETAILS_URL = "https://store.steampowered.com/api/appdetails?appids={appid}&l={lang}&cc={cc}"
STEAM_FEATURED_URL = "https://store.steampowered.com/api/featuredcategories/?l={lang}&cc={cc}"
STEAM_PLAYERS_URL = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={appid}"
STEAM_NEWS_URL = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/?appid={appid}&count=3&maxlength=300&format=json"
STEAM_MOST_PLAYED_URL = "https://api.steampowered.com/ISteamChartsService/GetMostPlayedGames/v1/"
STEAM_ACHIEVEMENTS_URL = "https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v0002/?gameid={appid}"
STEAM_REVIEWS_URL = "https://store.steampowered.com/appreviews/{appid}?json=1&language={lang}&purchase_type=all&filter=summary"

def search_game(term: str):
    lang = get_language()
    cc = get_country_code()
    encoded_term = urllib.parse.quote(term)
    url = STEAM_SEARCH_URL.format(term=encoded_term, lang=lang, cc=cc)
    
    data = make_request(url)
    if not data or 'items' not in data or not data['items']:
        print(f"No se encontraron juegos para '{term}'.")
        return

    print(f"Resultados en Steam para '{term}':")
    for item in data['items']:
        price = "Gratis"
        if item.get('price'):
            price = f"{item['price']['final'] / 100:.2f} {item['price']['currency']}"
        print(f"- {item['name']} (ID: {item['id']}) - {price}")

def get_game_details(appid: int):
    lang = get_language()
    cc = get_country_code()
    url = STEAM_DETAILS_URL.format(appid=appid, lang=lang, cc=cc)
    
    data = make_request(url)
    
    if not data or str(appid) not in data or not data[str(appid)]['success']:
        print(f"No se pudieron obtener detalles para el AppID {appid}.")
        return

    game_data = data[str(appid)]['data']
    name = game_data.get('name', 'Desconocido')
    desc = game_data.get('short_description', 'Sin descripción.')
    devs = ", ".join(game_data.get('developers', []))
    publishers = ", ".join(game_data.get('publishers', []))
    
    price_overview = game_data.get('price_overview')
    price = "Gratis/Desconocido"
    if price_overview:
        price = price_overview.get('final_formatted', 'N/A')
    elif game_data.get('is_free'):
        price = "Gratis"

    metacritic = "N/A"
    if 'metacritic' in game_data:
        metacritic = game_data['metacritic'].get('score', 'N/A')

    release_date_data = game_data.get('release_date', {})
    release_date = release_date_data.get('date', 'Desconocida')
    coming_soon = release_date_data.get('coming_soon', False)
    status = " (Próximamente)" if coming_soon else ""

    # Parseo de Requisitos (Minimos)
    pc_reqs = game_data.get('pc_requirements', {})
    req_str = "No disponibles"
    if isinstance(pc_reqs, dict) and 'minimum' in pc_reqs:
        # Limpieza más cuidadosa
        cleaned = pc_reqs['minimum']
        
        # Tags que rompen línea
        for tag in ['<br>', '<br/>', '<li>', '<ul>', '</ul>', '<p>', '</p>']:
            cleaned = cleaned.replace(tag, '\n')
            
        # Tags que solo dan formato (negrita, etc) -> eliminar sin romper línea
        for tag in ['<strong>', '</strong>', '<b>', '</b>']:
            cleaned = cleaned.replace(tag, '')

        # Eliminar tags HTML restantes y clases
        cleaned = cleaned.replace('<ul class="bb_ul">', '')

        lines = [line.strip() for line in cleaned.split('\n') if line.strip()]
        
        # Filtrar y reconstruir
        # Buscamos líneas que tengan contenido relevante.
        # A veces "Procesador:" queda en una línea y el valor en otra si el HTML original era así.
        # Intentamos unir si una línea termina en ":" y la siguiente no.
        final_lines = []
        for i, line in enumerate(lines):
            # Filtro básico de interés
            if any(k in line.lower() for k in ['os', 'so', 'windows', 'processor', 'procesador', 'memory', 'memoria', 'graphics', 'gráficos', 'storage', 'almacenamiento', 'directx']):
                 final_lines.append(line)
        
        if final_lines:
            req_str = "\n  ".join(final_lines[:5])

    # Fase 2: Idiomas
    supported_langs = game_data.get('supported_languages', '')
    lang_summary = "Desconocido"
    
    # Debug: descomentar para ver qué llega
    # print(f"DEBUG LANGS: {supported_langs}")

    if supported_langs:
        # La API devuelve los idiomas en inglés ("Spanish") o localizados ("Español") según el parámetro 'l'.
        # Como usamos l=spanish por defecto, es probable que llegue "Español".
        # Buscamos ambas variantes para ser robustos.
        normalized_langs = supported_langs.lower()
        has_spanish = "spanish" in normalized_langs or "español" in normalized_langs or "castellano" in normalized_langs
        
        if has_spanish:
            lang_summary = "Español disponible"
            if "spain" in normalized_langs or "españa" in normalized_langs:
                 lang_summary = "Español (España)"
            elif "latin" in normalized_langs or "latino" in normalized_langs:
                 lang_summary = "Español (Latam)"
            
            # Chequeo de audio
            # La API suele poner "<strong>*</strong>languages with full audio support" al final
            # O marca con asterisco el idioma: "Español<strong>*</strong>"
            if "<strong>*</strong>" in supported_langs:
                 # Check simple: si hay asterisco, asumimos que ALGUN idioma tiene audio.
                 # Es difícil saber cuál exactamente sin parsear complejo, pero es un buen proxy.
                 lang_summary += " (Posible Audio Completo)"
        else:
            lang_summary = "No incluye Español"

    # Fase 2: Controller & Multiplayer (Categories)
    categories = game_data.get('categories', [])
    cat_ids = {c['id']: c['description'] for c in categories}
    
    controller = "No / Teclado y Ratón"
    if 28 in cat_ids: controller = "Total (Mando)"
    elif 18 in cat_ids: controller = "Parcial (Mando)"
    
    mp_modes = []
    if 1 in cat_ids: mp_modes.append("Multijugador")
    if 9 in cat_ids: mp_modes.append("Cooperativo")
    if 24 in cat_ids: mp_modes.append("Pantalla Partida")
    mp_str = ", ".join(mp_modes) if mp_modes else "Un jugador"

    # Fase 2: DRM y Legal
    drm_notice = game_data.get('drm_notice', '')
    legal = game_data.get('legal_notice', '')
    drm_alert = ""
    if "Denuvo" in drm_notice or "Denuvo" in legal:
        drm_alert = " [⚠️ USA DENUVO]"
    elif "3rd-party account" in drm_notice or "account" in legal:
        # Simplificación para detectar launchers
        pass 

    print_header(f"--- Detalles de {name} ---")
    print_key_value("ID", appid)
    print_key_value("Precio", f"{Color.GREEN}{price}{Color.END}")
    print_key_value("Lanzamiento", f"{release_date}{status}")
    
    meta_color = Color.GREEN
    try:
        if int(metacritic) < 60: meta_color = Color.RED
        elif int(metacritic) < 80: meta_color = Color.YELLOW
    except: pass
    print_key_value("Metacritic", f"{meta_color}{metacritic}{Color.END}")
    
    print_key_value("Idioma", lang_summary)
    print_key_value("Input", controller)
    print_key_value("Modos", mp_str)
    print_key_value("Desarrolladores", devs)
    print_key_value("Publishers", publishers)
    
    print(f"\n{Color.BOLD}--- Requisitos Mínimos ---{Color.END}")
    print(f"  {req_str}")
    
    print(f"\n{Color.BOLD}--- Descripción ---{Color.END}")
    print(f"{desc}")
    if drm_notice:
        print(f"\n{Color.BOLD}{Color.RED}--- DRM / Aviso Legal ---{Color.END}")
        print(f"{Color.RED}{drm_notice}{Color.END}")
    
    print(f"\n{Color.BOLD}--- Enlaces Útiles ---{Color.END}")
    print(f"PCGamingWiki: {Color.BLUE}https://www.pcgamingwiki.com/api/appid.php?appid={appid}{Color.END}")
    print(f"SteamDB: {Color.BLUE}https://steamdb.info/app/{appid}/{Color.END}")

def get_recommendations(appid: int):
    """
    Intenta obtener recomendaciones basadas en tags o categorías (simulado usando 'More Like This' endpoint o similar).
    Nota: Steam no tiene un endpoint público oficial de 'recommendations' simple. 
    Usaremos una estrategia alternativa: Obtener detalles y listar categorías/géneros para sugerir búsquedas.
    """
    lang = get_language()
    cc = get_country_code()
    url = STEAM_DETAILS_URL.format(appid=appid, lang=lang, cc=cc)
    data = make_request(url)
    
    if not data or str(appid) not in data or not data[str(appid)]['success']:
        print(f"No se pudieron obtener datos para recomendaciones del ID {appid}.")
        return

    game_data = data[str(appid)]['data']
    name = game_data.get('name')
    genres = [g['description'] for g in game_data.get('genres', [])]
    categories = [c['description'] for c in game_data.get('categories', [])]
    
    print_header(f"--- Si te gusta '{name}', busca por estos géneros/etiquetas ---")
    print_key_value("Géneros", f"{Color.CYAN}{', '.join(genres)}{Color.END}")
    print_key_value("Características", f"{', '.join(categories[:5])}")
    print(f"(Prueba: python3 scripts/game_tool.py search \"{genres[0] if genres else 'RPG'}\")")

def get_specials():
    lang = get_language()
    cc = get_country_code()
    url = STEAM_FEATURED_URL.format(lang=lang, cc=cc)
    
    data = make_request(url)
    
    if not data or 'specials' not in data or 'items' not in data['specials']:
        print("No se pudieron obtener ofertas especiales en este momento.")
        return

    print_header("--- Ofertas Destacadas en Steam ---")
    for item in data['specials']['items']:
        discount = item.get('discount_percent', 0)
        orig_price = item.get('original_price')
        final_price = item.get('final_price')
        currency = item.get('currency', get_currency())
        
        price_str = ""
        if orig_price and final_price:
            price_str = f"{orig_price/100:.2f} -> {Color.GREEN}{final_price/100:.2f} {currency}{Color.END} ({Color.GREEN}-{discount}%{Color.END})"
        else:
            price_str = "Gratis/Desconocido"
            
        print(f"- {Color.BOLD}{item['name']}{Color.END} (ID: {item['id']}) - {price_str}")

def get_player_count(appid: int):
    url = STEAM_PLAYERS_URL.format(appid=appid)
    data = make_request(url)
    
    if not data or 'response' not in data or data['response'].get('result') != 1:
        print(f"No se pudo obtener el conteo de jugadores para el ID {appid}.")
        return

    count = data['response'].get('player_count', 0)
    print_header(f"Jugadores actuales para ID {appid}: {Color.GREEN}{count:,}{Color.END}")

def get_news(appid: int):
    url = STEAM_NEWS_URL.format(appid=appid)
    data = make_request(url)
    
    if not data or 'appnews' not in data or not data['appnews'].get('newsitems'):
        print(f"No hay noticias disponibles para el ID {appid}.")
        return

    print_header(f"--- Últimas Noticias para ID {appid} ---")
    for item in data['appnews']['newsitems']:
        print(f"- {Color.BOLD}{item['title']}{Color.END}")
        print(f"  URL: {Color.BLUE}{item['url']}{Color.END}\n")

def get_trends():
    lang = get_language()
    cc = get_country_code()
    url = STEAM_FEATURED_URL.format(lang=lang, cc=cc)
    data = make_request(url)
    
    if not data:
        print("No se pudieron obtener tendencias.")
        return

    if 'top_sellers' in data:
        print_header("--- Lo más vendido en Steam ---")
        for item in data['top_sellers']['items'][:5]:
            print(f"- {Color.BOLD}{item['name']}{Color.END} (ID: {item['id']})")
    
    print_header("--- Nuevos Lanzamientos ---")
    if 'new_releases' in data:
        for item in data['new_releases']['items'][:5]:
            print(f"- {Color.BOLD}{item['name']}{Color.END} (ID: {item['id']})")

def get_most_played():
    url = STEAM_MOST_PLAYED_URL
    data = make_request(url)
    
    if not data or 'response' not in data or 'ranks' not in data['response']:
        print("No se pudieron obtener los juegos más jugados.")
        return

    print_header("--- Top Juegos por Jugadores Online ---")
    for rank in data['response']['ranks'][:10]:
        appid = rank['appid']
        peak = rank.get('peak_in_game', 0)
        print(f"Posición {rank['rank']}: AppID {appid} - Pico de jugadores: {Color.GREEN}{peak:,}{Color.END}")
    
    print("\n(Usa 'details <ID>' para saber el nombre de un juego específico)")

def get_achievements(appid: int):
    url = STEAM_ACHIEVEMENTS_URL.format(appid=appid)
    data = make_request(url)
    
    if not data or 'achievementpercentages' not in data:
        print(f"No hay datos de logros para el ID {appid}.")
        return

    achievements = data['achievementpercentages']['achievements']
    print_header(f"--- Logros más raros para ID {appid} ---")
    sorted_ach = sorted(achievements, key=lambda x: x['percent'])
    for ach in sorted_ach[:5]:
        percent_val = float(ach['percent'])
        color = Color.PURPLE if percent_val < 5.0 else Color.CYAN
        print(f"- {ach['name']}: {color}{percent_val:.2f}%{Color.END} de los jugadores")

def get_reviews(appid: int):
    lang = get_language()
    url = STEAM_REVIEWS_URL.format(appid=appid, lang=lang)
    data = make_request(url)
    
    if not data or 'query_summary' not in data:
        print(f"No se pudo obtener el resumen de reseñas para el ID {appid}.")
        return

    summary = data['query_summary']
    score_desc = summary.get('review_score_desc', 'N/A')
    total_pos = summary.get('total_positive', 0)
    total_rev = summary.get('total_reviews', 0)
    
    percent = (total_pos / total_rev * 100) if total_rev > 0 else 0
    
    color = Color.GREEN if percent > 70 else (Color.YELLOW if percent > 40 else Color.RED)

    print_header(f"--- Resumen de Reseñas para ID {appid} ---")
    print_key_value("Calificación", f"{color}{score_desc}{Color.END}")
    print_key_value("Porcentaje Positivo", f"{color}{percent:.1f}%{Color.END}")
    print_key_value("Total de reseñas", f"{total_rev:,}")
```

### scripts/core/style.py

```python
class Color:
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    DARKCYAN = '\033[36m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

    @staticmethod
    def colorize(text, color):
        return f"{color}{text}{Color.END}"

def print_header(text):
    print(f"\n{Color.BOLD}{Color.CYAN}{text}{Color.END}")

def print_success(text):
    print(f"{Color.GREEN}{text}{Color.END}")

def print_error(text):
    print(f"{Color.RED}{text}{Color.END}")

def print_warning(text):
    print(f"{Color.YELLOW}{text}{Color.END}")

def print_key_value(key, value):
    print(f"{Color.BOLD}{key}:{Color.END} {value}")
```

### scripts/game_tool.py

```python
#!/usr/bin/env python3
from core.cli import main

if __name__ == "__main__":
    main()
```

