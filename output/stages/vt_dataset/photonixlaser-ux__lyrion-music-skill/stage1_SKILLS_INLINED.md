---
name: lyrion-music
description: Steuere Lyrion Music Server (LMS) über die JSON-RPC API. Nutze diesen Skill für Wiedergabe-Steuerung (Play/Pause/Stop), Lautstärke, Playlist-Verwaltung, Player-Auswahl und Musikdatenbank-Abfragen. Erfordert LMS auf Port 9000.
---

# Lyrion Music Server Skill

Steuerung des Lyrion Music Servers (ehemals Logitech Media Server) über JSON-RPC API.

## Konfiguration

Standard-Host: `192.168.20.40:9000` (konfigurierbar über LYRION_HOST Umgebungsvariable)

## Verwendung

Nutze das Skript `scripts/lyrion.sh` für alle Operationen:

```bash
./skills/lyrion-music/scripts/lyrion.sh <befehl> [parameter]
```

### Befehle

**Player-Verwaltung:**
- `players` - Liste aller Player
- `status [player_id]` - Aktueller Status eines Players

**Wiedergabe-Steuerung:**
- `play [player_id]` - Wiedergabe starten
- `pause [player_id]` - Pause umschalten
- `stop [player_id]` - Stoppen
- `power [player_id] [on|off]` - Player ein/ausschalten

**Lautstärke:**
- `volume [player_id] [0-100|+|-]` - Lautstärke setzen/ändern
- `mute [player_id]` - Stummschalten

**Playlist:**
- `playlist [player_id]` - Aktuelle Playlist anzeigen
- `clear [player_id]` - Playlist leeren
- `add [player_id] <url/pfad>` - Titel zur Playlist hinzufügen
- `playtrack [player_id] <index>` - Bestimmten Titel abspielen

**Datenbank:**
- `artists` - Künstler auflisten
- `albums [artist_id]` - Alben auflisten
- `songs [album_id]` - Titel auflisten
- `search <suchbegriff>` - Globale Suche

## API Referenz

Siehe [references/api.md](references/api.md) für vollständige API-Dokumentation.

## Beispiele

```bash
# Alle Player anzeigen
./skills/lyrion-music/scripts/lyrion.sh players

# Wiedergabe im Wohnzimmer starten (Player ID erforderlich)
./skills/lyrion-music/scripts/lyrion.sh play aa:bb:cc:dd:ee:ff

# Lautstärke auf 50% setzen
./skills/lyrion-music/scripts/lyrion.sh volume aa:bb:cc:dd:ee:ff 50

# Playlist leeren und Album abspielen
./skills/lyrion-music/scripts/lyrion.sh clear aa:bb:cc:dd:ee:ff
./skills/lyrion-music/scripts/lyrion.sh add aa:bb:cc:dd:ee:ff "db:album.id=123"
./skills/lyrion-music/scripts/lyrion.sh play aa:bb:cc:dd:ee:ff
```

## [Additional Markdown]

### references/api.md

# Lyrion Music Server API Reference

## Überblick

Lyrion Music Server (LMS) bietet eine JSON-RPC API über HTTP.

- **Endpoint:** `http://<host>:9000/jsonrpc.js`
- **Methode:** POST
- **Content-Type:** `application/json`

## Request Format

```json
{
  "id": 1,
  "method": "slim.request",
  "params": [
    "<player_id>",
    ["<befehl>", "<param1>", "<param2>", ...]
  ]
}
```

Für globale Befehle (ohne Player): `""` als player_id verwenden.

## Wichtige Befehle

### Player

| Befehl | Parameter | Beschreibung |
|--------|-----------|--------------|
| `players` | `count`, `start` | Liste aller Player |
| `status` | `-`, `tags:...` | Aktueller Status |
| `power` | `0`, `1`, `?` | Ein/Aus/Status |
| `display` | `<line1>`, `<line2>`, `<duration>` | Display-Text |

### Wiedergabe

| Befehl | Parameter | Beschreibung |
|--------|-----------|--------------|
| `play` | - | Wiedergabe starten |
| `pause` | `0`, `1`, `?` | Pause an/aus/Status |
| `stop` | - | Stoppen |
| `mode` | `?` | Aktueller Modus |

### Lautstärke

| Befehl | Parameter | Beschreibung |
|--------|-----------|--------------|
| `mixer` | `volume`, `<0-100|+|-|%>` | Lautstärke |
| `mixer` | `muting`, `0`, `1`, `?` | Stummschaltung |

### Playlist

| Befehl | Parameter | Beschreibung |
|--------|-----------|--------------|
| `playlist` | `play`, `<uri>` | URI abspielen |
| `playlist` | `add`, `<uri>` | Zur Playlist hinzufügen |
| `playlist` | `insert`, `<uri>` | Als nächstes einfügen |
| `playlist` | `delete`, `<index>` | Eintrag löschen |
| `playlist` | `clear` | Playlist leeren |
| `playlist` | `index`, `<index>` | Zu Index springen |
| `playlist` | `tracks`, `-`, `tags:...` | Playlist-Inhalt |

### Datenbank

| Befehl | Parameter | Beschreibung |
|--------|-----------|--------------|
| `artists` | -, `tags:...` | Künstler auflisten |
| `albums` | -, `artist_id:...`, `tags:...` | Alben auflisten |
| `titles` | -, `album_id:...`, `tags:...` | Titel auflisten |
| `genres` | - | Genres auflisten |
| `search` | `term:<query>` | Globale Suche |

## Antwort Format

```json
{
  "id": 1,
  "result": {
    "_count": 10,
    "players_loop": [
      {
        "playerid": "aa:bb:cc:dd:ee:ff",
        "name": "Wohnzimmer",
        "model": "squeezelite",
        "power": 1,
        "isplaying": 1
      }
    ]
  }
}
```

## CLI über HTTP

Alternative: Direkte CLI-Befehle über GET:

```
http://<host>:9000/status.json?p0=playlist&p1=play&player=<player_id>
```

## Weitere Dokumentation

- Offizielle CLI-Doku: https://lyrion.org/reference/cli/
- LMS GitHub: https://github.com/LMS-Community/slimserver


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "photonixlaser-ux",
  "slug": "lyrion-music-skill",
  "displayName": "Lyrion Music",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770564644060,
    "commit": "https://github.com/openclaw/skills/commit/8e01b97de1b11f700e38cd9f680ac644512e5842"
  },
  "history": []
}
```

### scripts/lyrion.sh

```shell
#!/bin/bash

# Lyrion Music Server Control Script
# JSON-RPC API Client

HOST="${LYRION_HOST:-192.168.20.10}"
PORT="${LYRION_PORT:-9000}"
URL="http://${HOST}:${PORT}/jsonrpc.js"

# Hilfe anzeigen
show_help() {
    cat << 'EOF'
Lyrion Music Server Steuerung

Verwendung: lyrion.sh <befehl> [parameter]

Player:
  players                    - Liste aller Player
  status [player_id]         - Status eines Players

Wiedergabe:
  play [player_id]           - Wiedergabe starten
  pause [player_id]          - Pause umschalten
  stop [player_id]           - Stoppen
  power [player_id] [on|off|?] - Ein/Aus/Status
  next [player_id]           - Nächster Titel
  prev [player_id]           - Vorheriger Titel

Lautstärke:
  volume [player_id] [0-100|+|-] - Lautstärke setzen/ändern
  mute [player_id]           - Stummschalten umschalten

Playlist:
  playlist [player_id]       - Aktuelle Playlist anzeigen
  clear [player_id]          - Playlist leeren
  add [player_id] <uri>      - Zur Playlist hinzufügen
  insert [player_id] <uri>   - Als nächstes einfügen
  playuri [player_id] <uri>  - URI direkt abspielen

Datenbank:
  artists                    - Künstler auflisten
  albums [artist_id]         - Alben auflisten
  songs [album_id]           - Titel auflisten
  search <begriff>           - Suche in der Datenbank

Beispiele:
  lyrion.sh players
  lyrion.sh play aa:bb:cc:dd:ee:ff
  lyrion.sh volume aa:bb:cc:dd:ee:ff 50
  lyrion.sh search "Queen"
EOF
}

# JSON-RPC Request senden
# $1 = player_id (oder "" für global)
# $2+ = Befehl und Parameter
send_request() {
    local player_id="$1"
    shift
    
    # Parameter als JSON-Array aufbauen
    local params=""
    for param in "$@"; do
        if [ -z "$params" ]; then
            params="\"$param\""
        else
            params="$params, \"$param\""
        fi
    done
    
    local json="{\"id\":1,\"method\":\"slim.request\",\"params\":[\"$player_id\",[$params]]}"
    
    curl -s -X POST \
        -H "Content-Type: application/json" \
        -d "$json" \
        "$URL"
}

# Player-Liste abrufen
cmd_players() {
    send_request "" "players" "0" "100" | python3 -m json.tool 2>/dev/null || send_request "" "players" "0" "100"
}

# Player-Status
cmd_status() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        echo "Verwendung: status <player_id>"
        exit 1
    fi
    send_request "$player_id" "status" "-" "1" "tags:aAlKtTn" | python3 -m json.tool 2>/dev/null || send_request "$player_id" "status" "-" "1" "tags:aAlKtTn"
}

# Wiedergabe starten
cmd_play() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        echo "Verwendung: play <player_id>"
        exit 1
    fi
    send_request "$player_id" "play"
}

# Pause umschalten
cmd_pause() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        echo "Verwendung: pause <player_id>"
        exit 1
    fi
    send_request "$player_id" "pause"
}

# Stoppen
cmd_stop() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        echo "Verwendung: stop <player_id>"
        exit 1
    fi
    send_request "$player_id" "stop"
}

# Power ein/aus
cmd_power() {
    local player_id="${1:-}"
    local state="${2:-?}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        echo "Verwendung: power <player_id> [on|off|?]"
        exit 1
    fi
    case "$state" in
        on|1) state="1" ;;
        off|0) state="0" ;;
        *) state="?" ;;
    esac
    send_request "$player_id" "power" "$state"
}

# Nächster Titel
cmd_next() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        exit 1
    fi
    send_request "$player_id" "playlist" "index" "+1"
}

# Vorheriger Titel
cmd_prev() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        exit 1
    fi
    send_request "$player_id" "playlist" "index" "-1"
}

# Lautstärke
cmd_volume() {
    local player_id="${1:-}"
    local vol="${2:-}"
    if [ -z "$player_id" ] || [ -z "$vol" ]; then
        echo "Fehler: player_id und Volume erforderlich"
        echo "Verwendung: volume <player_id> <0-100|+|-%>"
        exit 1
    fi
    send_request "$player_id" "mixer" "volume" "$vol"
}

# Stummschalten
cmd_mute() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        exit 1
    fi
    send_request "$player_id" "mixer" "muting"
}

# Playlist anzeigen
cmd_playlist() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        exit 1
    fi
    send_request "$player_id" "status" "0" "100" "tags:aAlKtTn" | python3 -m json.tool 2>/dev/null || send_request "$player_id" "status" "0" "100" "tags:aAlKtTn"
}

# Playlist leeren
cmd_clear() {
    local player_id="${1:-}"
    if [ -z "$player_id" ]; then
        echo "Fehler: player_id erforderlich"
        exit 1
    fi
    send_request "$player_id" "playlist" "clear"
}

# Zur Playlist hinzufügen
cmd_add() {
    local player_id="${1:-}"
    local uri="${2:-}"
    if [ -z "$player_id" ] || [ -z "$uri" ]; then
        echo "Fehler: player_id und URI erforderlich"
        echo "Verwendung: add <player_id> <uri>"
        exit 1
    fi
    send_request "$player_id" "playlist" "add" "$uri"
}

# Als nächstes einfügen
cmd_insert() {
    local player_id="${1:-}"
    local uri="${2:-}"
    if [ -z "$player_id" ] || [ -z "$uri" ]; then
        echo "Fehler: player_id und URI erforderlich"
        echo "Verwendung: insert <player_id> <uri>"
        exit 1
    fi
    send_request "$player_id" "playlist" "insert" "$uri"
}

# URI direkt abspielen
cmd_playuri() {
    local player_id="${1:-}"
    local uri="${2:-}"
    if [ -z "$player_id" ] || [ -z "$uri" ]; then
        echo "Fehler: player_id und URI erforderlich"
        echo "Verwendung: playuri <player_id> <uri>"
        exit 1
    fi
    send_request "$player_id" "playlist" "play" "$uri"
}

# Künstler auflisten
cmd_artists() {
    send_request "" "artists" "0" "1000" | python3 -m json.tool 2>/dev/null || send_request "" "artists" "0" "1000"
}

# Alben auflisten
cmd_albums() {
    local artist_id="${1:-}"
    if [ -n "$artist_id" ]; then
        send_request "" "albums" "0" "1000" "artist_id:$artist_id" | python3 -m json.tool 2>/dev/null || send_request "" "albums" "0" "1000" "artist_id:$artist_id"
    else
        send_request "" "albums" "0" "1000" | python3 -m json.tool 2>/dev/null || send_request "" "albums" "0" "1000"
    fi
}

# Titel auflisten
cmd_songs() {
    local album_id="${1:-}"
    if [ -n "$album_id" ]; then
        send_request "" "titles" "0" "1000" "album_id:$album_id" "tags:aAlKtTn" | python3 -m json.tool 2>/dev/null || send_request "" "titles" "0" "1000" "album_id:$album_id" "tags:aAlKtTn"
    else
        send_request "" "titles" "0" "1000" "tags:aAlKtTn" | python3 -m json.tool 2>/dev/null || send_request "" "titles" "0" "1000" "tags:aAlKtTn"
    fi
}

# Suche
cmd_search() {
    local term="${1:-}"
    if [ -z "$term" ]; then
        echo "Fehler: Suchbegriff erforderlich"
        echo "Verwendung: search <begriff>"
        exit 1
    fi
    send_request "" "search" "0" "100" "term:$term" | python3 -m json.tool 2>/dev/null || send_request "" "search" "0" "100" "term:$term"
}

# Hauptprogramm
main() {
    local cmd="${1:-help}"
    shift || true
    
    case "$cmd" in
        help|--help|-h)
            show_help
            ;;
        players)
            cmd_players
            ;;
        status)
            cmd_status "$@"
            ;;
        play)
            cmd_play "$@"
            ;;
        pause)
            cmd_pause "$@"
            ;;
        stop)
            cmd_stop "$@"
            ;;
        power)
            cmd_power "$@"
            ;;
        next)
            cmd_next "$@"
            ;;
        prev)
            cmd_prev "$@"
            ;;
        volume)
            cmd_volume "$@"
            ;;
        mute)
            cmd_mute "$@"
            ;;
        playlist)
            cmd_playlist "$@"
            ;;
        clear)
            cmd_clear "$@"
            ;;
        add)
            cmd_add "$@"
            ;;
        insert)
            cmd_insert "$@"
            ;;
        playuri)
            cmd_playuri "$@"
            ;;
        artists)
            cmd_artists
            ;;
        albums)
            cmd_albums "$@"
            ;;
        songs)
            cmd_songs "$@"
            ;;
        search)
            cmd_search "$@"
            ;;
        *)
            echo "Unbekannter Befehl: $cmd"
            echo ""
            show_help
            exit 1
            ;;
    esac
}

main "$@"
```

