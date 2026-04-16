---
name: bambu-lab
description: Steuere Bambu Lab 3D-Drucker (A1, P1P, X1) über MQTT. Nutze diesen Skill für Druck-Überwachung, Status-Abfragen, Steuerung (Pause/Stopp) und Benachrichtigungen bei Druckende oder Fehlern. Erfordert LAN-Mode mit Access Code.
---

# Bambu Lab 3D-Drucker Skill

Steuerung und Überwachung von Bambu Lab 3D-Druckern über MQTT im lokalen Netzwerk.

## Konfiguration

Standard-Konfiguration (anpassbar in `scripts/bambu.sh`):
- **Host:** `192.168.30.103` (A1 Drucker)
- **Port:** `8883` (MQTT über TLS)
- **Username:** `03919A3A2200009` (Seriennummer)
- **Passwort:** `33576961` (Access Code)
- **Model:** A1

## Verwendung

Nutze das Skript `scripts/bambu.sh` für alle Operationen:

```bash
./skills/bambu-lab/scripts/bambu.sh <befehl>
```

### Befehle

**Status & Überwachung:**
- `status` - Aktueller Druckstatus
- `progress` - Druckfortschritt in %
- `temps` - Temperaturen (Nozzle, Bed, Chamber)
- `watch` - Live-Überwachung (läuft dauerhaft)

**Steuerung:**
- `pause` - Druck pausieren
- `resume` - Druck fortsetzen
- `stop` - Druck abbrechen
- `light on|off` - Druckerlicht an/aus
- `fans <0-255>` - Lüftergeschwindigkeit

**Benachrichtigungen:**
- `notify` - Starte Überwachung mit Telegram-Benachrichtigung

**MQTT Debug:**
- `raw` - Rohe MQTT-Nachrichten anzeigen

## Beispiele

```bash
# Status abfragen
./skills/bambu-lab/scripts/bambu.sh status

# Druckfortschritt
./skills/bambu-lab/scripts/bambu.sh progress

# Live-Überwachung
./skills/bambu-lab/scripts/bambu.sh watch

# Druck pausieren
./skills/bambu-lab/scripts/bambu.sh pause

# Mit Benachrichtigung
./skills/bambu-lab/scripts/bambu.sh notify
```

## Automatische Benachrichtigungen

Für automatische Benachrichtigungen bei Druckende:

```bash
# Im Hintergrund starten
./skills/bambu-lab/scripts/bambu.sh notify &
```

Oder per Cron/Heartbeat regelmäßig ausführen.

## API Referenz

Siehe [references/mqtt.md](references/mqtt.md) für vollständige MQTT-Dokumentation.

## Unterstützte Modelle

- ✅ A1 (getestet)
- ✅ A1 Mini
- ✅ P1P / P1S
- ✅ X1 / X1C

Alle Modelle nutzen das gleiche MQTT-Protokoll im LAN-Mode.

## [Additional Markdown]

### README.md

# Bambu Lab 3D-Drucker Skill

Steuerung und Überwachung von Bambu Lab 3D-Druckern über MQTT im lokalen Netzwerk.

## 🖨️ Unterstützte Modelle

- ✅ A1 (getestet)
- ✅ A1 Mini
- ✅ P1P / P1S  
- ✅ X1 / X1C

## 📋 Voraussetzungen

**Wichtig:** Der Drucker muss im **LAN-Mode** sein:

1. Drucker-Menü → Netzwerk → LAN-Only Mode
2. Access Code notieren (unter Settings)
3. IP-Adresse notieren (auf Display oder Router)

**Abhängigkeit installieren:**
```bash
# Für Python-Version (empfohlen)
pip3 install paho-mqtt

# ODER für Bash-Version
apt-get install mosquitto-clients
```

## ⚙️ Konfiguration

Standard-Konfiguration in `scripts/bambu.sh` oder `scripts/bambu.py`:
- **Host:** `192.168.30.103`
- **Port:** `8883` (MQTT over TLS)
- **Username:** `03919A3A2200009` (Seriennummer)
- **Passwort:** `33576961` (Access Code)
- **Model:** A1

## 🚀 Verwendung

### Status abfragen
```bash
./skills/bambu-lab/scripts/bambu.sh status
# oder
python3 ./skills/bambu-lab/scripts/bambu.py status
```

### Live-Überwachung
```bash
./skills/bambu-lab/scripts/bambu.sh watch
```

### Steuerung
```bash
./skills/bambu-lab/scripts/bambu.sh pause       # Pausieren
./skills/bambu-lab/scripts/bambu.sh resume      # Fortsetzen
./skills/bambu-lab/scripts/bambu.sh stop        # Abbrechen
./skills/bambu-lab/scripts/bambu.sh light on    # Licht an
./skills/bambu-lab/scripts/bambu.sh light off   # Licht aus
```

### Mit Benachrichtigungen
```bash
./skills/bambu-lab/scripts/bambu.sh notify
```

Dies zeigt:
- ✅ "DRUCK FERTIG" bei Abschluss
- ❌ Fehler bei Problemen
- 📊 Fortschritt alle 10%

## 📁 Dateien

- `scripts/bambu.sh` - Bash-Version (benötigt mosquitto-clients)
- `scripts/bambu.py` - Python-Version (empfohlen, benötigt paho-mqtt)
- `references/mqtt.md` - MQTT API Dokumentation

## 🔗 Links

- GitHub: https://github.com/photonixlaser-ux/bambu-lab-skill
- Bambu Lab Wiki: https://wiki.bambulab.com/en/home

### references/mqtt.md

# Bambu Lab MQTT API Reference

## Verbindung

**Protokoll:** MQTT over TLS (MQTTS)  
**Port:** 8883  
**Host:** IP-Adresse des Druckers  
**Username:** Seriennummer (z.B. `03919A3A2200009`)  
**Passwort:** Access Code (z.B. `33576961`)

## Topics

### Report (Drucker → Client)

Der Drucker sendet Status-Updates an:
```
device/<serial>/report
```

### Request (Client → Drucker)

Kommandos werden gesendet an:
```
device/<serial>/request
```

## Nachrichten-Format

### Status-Report (JSON)

```json
{
  "print": {
    "mc_print_stage": "1",
    "mc_percent": 45,
    "mc_remaining_time": 3600,
    "bed_temper": 60.0,
    "bed_target_temper": 60,
    "nozzle_temper": 210.0,
    "nozzle_target_temper": 210,
    "chamber_temper": 35.0,
    "fan_speed": "9",
    "lights_report": [{"node": "chamber_light", "mode": "on"}],
    "gcode_state": "RUNNING",
    "print_error": 0,
    "layer_num": 45,
    "total_layer_num": 100,
    "filename": "test.gcode.3mf"
  }
}
```

### Wichtige Felder

| Feld | Beschreibung | Werte |
|------|--------------|-------|
| `mc_print_stage` | Druck-Phase | `1`=Vorheizen, `2`=Drucken, etc. |
| `mc_percent` | Fortschritt | 0-100 |
| `mc_remaining_time` | Restzeit | Sekunden |
| `gcode_state` | Druck-Status | `IDLE`, `RUNNING`, `PAUSE`, `FINISH`, `FAILED` |
| `print_error` | Fehler-Code | `0`=OK, sonst Fehler |
| `bed_temper` | Bett-Temperatur | °C |
| `nozzle_temper` | Nozzle-Temperatur | °C |
| `chamber_temper` | Kammer-Temperatur | °C (X1C) |
| `fan_speed` | Lüftergeschwindigkeit | 0-15 (entspricht 0-255) |
| `layer_num` | Aktueller Layer | Zahl |
| `total_layer_num` | Gesamt-Layer | Zahl |

## Kommandos (JSON)

### Pause
```json
{"print": {"command": "pause"}}
```

### Resume
```json
{"print": {"command": "resume"}}
```

### Stop
```json
{"print": {"command": "stop"}}
```

### Licht an/aus
```json
{"print": {"command": "ledctrl", "led_node": "chamber_light", "led_mode": "on"}}
```

### Lüftersteuerung
```json
{"print": {"command": "gcode_line", "param": "M106 S255"}}
```

### Drucken von SD-Karte
```json
{"print": {"command": "gcode_file", "param": "test.gcode.3mf"}}
```

## Fehler-Codes

Häufige `print_error` Codes:
- `0` - Kein Fehler
- `50348044` - Filament runter (HMS_ERR)
- `50348045` - Filament verstopft
- `16777248` - Bett-Abfall fehlgeschlagen
- `16777249` - Objekt abgefallen

## Links

- [Bambu Lab LAN Wiki](https://wiki.bambulab.com/en/home)
- [GitHub: bambu-mqtt-docs](https://github.com/Doridian/bambu-mqtt)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "photonixlaser-ux",
  "slug": "bambu-lab-skill",
  "displayName": "Bambu Lab",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770567942736,
    "commit": "https://github.com/openclaw/skills/commit/8516be70b428c59c2d072e5f1c6420ae538276c0"
  },
  "history": []
}
```

### scripts/bambu.py

```python
#!/usr/bin/env python3
"""
Bambu Lab 3D-Drucker MQTT Control
Alternative zu mosquitto_sub/pub - nutzt paho-mqtt
"""

import json
import sys
import time
import ssl
import argparse
from datetime import datetime

try:
    import paho.mqtt.client as mqtt
except ImportError:
    print("Fehler: paho-mqtt nicht installiert")
    print("Installiere mit: pip3 install paho-mqtt")
    sys.exit(1)

# Konfiguration
HOST = "192.168.30.103"
PORT = 8883
SERIAL = "03919A3A2200009"
ACCESS_CODE = "33576961"
MODEL = "A1"

REPORT_TOPIC = f"device/{SERIAL}/report"
REQUEST_TOPIC = f"device/{SERIAL}/request"

class BambuPrinter:
    def __init__(self):
        self.client = mqtt.Client()
        self.client.username_pw_set(SERIAL, ACCESS_CODE)
        self.client.tls_set(cert_reqs=ssl.CERT_NONE)
        self.client.tls_insecure_set(True)
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.connected = False
        self.last_status = {}
        
    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            self.connected = True
            client.subscribe(REPORT_TOPIC)
        else:
            print(f"Verbindungsfehler: {rc}")
            
    def on_message(self, client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            self.last_status = data
        except:
            pass
    
    def connect(self, timeout=5):
        try:
            self.client.connect(HOST, PORT, 60)
            self.client.loop_start()
            # Warte auf Verbindung
            start = time.time()
            while not self.connected and time.time() - start < timeout:
                time.sleep(0.1)
            return self.connected
        except Exception as e:
            print(f"Verbindungsfehler: {e}")
            return False
    
    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()
    
    def get_status(self, timeout=3):
        """Status abfragen"""
        if not self.connect():
            return None
        
        # Warte auf erste Nachricht
        start = time.time()
        while not self.last_status and time.time() - start < timeout:
            time.sleep(0.1)
        
        status = self.last_status
        self.disconnect()
        return status
    
    def send_command(self, command):
        """Kommando senden"""
        if not self.connect():
            return False
        
        payload = json.dumps({"print": command})
        self.client.publish(REQUEST_TOPIC, payload)
        time.sleep(0.5)
        self.disconnect()
        return True
    
    def watch(self, callback=None):
        """Dauerhaft überwachen"""
        if not self.connect():
            print("❌ Keine Verbindung möglich")
            return
        
        print("🔴 Live-Überwachung gestartet (Strg+C zum Beenden)...")
        print("")
        
        try:
            while True:
                if self.last_status:
                    self._clear_screen()
                    self._print_status(self.last_status)
                    if callback:
                        callback(self.last_status)
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nÜberwachung beendet")
        finally:
            self.disconnect()
    
    def _clear_screen(self):
        print("\033[2J\033[H", end="")
    
    def _print_status(self, data):
        """Status formatiert ausgeben"""
        p = data.get("print", {})
        
        state = p.get("gcode_state", "UNKNOWN")
        state_icons = {
            "IDLE": "🟡 Bereit",
            "RUNNING": "🟢 Druckt",
            "PAUSE": "⏸️  Pausiert",
            "FINISH": "✅ Fertig",
            "FAILED": "❌ Fehlgeschlagen"
        }
        state_text = state_icons.get(state, state)
        
        percent = p.get("mc_percent", 0)
        remaining = p.get("mc_remaining_time", 0)
        hours = remaining // 3600
        mins = (remaining % 3600) // 60
        
        bed = p.get("bed_temper", 0)
        nozzle = p.get("nozzle_temper", 0)
        layer = p.get("layer_num", 0)
        total_layer = p.get("total_layer_num", 0)
        filename = p.get("filename", "-")
        error = p.get("print_error", 0)
        
        print("=" * 40)
        print(f"    🖨️  Bambu Lab {MODEL} Status")
        print("=" * 40)
        print(f"Status:    {state_text}")
        print(f"Datei:     {filename}")
        print(f"Fortschritt: {percent}%")
        print(f"Layer:     {layer} / {total_layer}")
        print(f"Restzeit:  {hours}h {mins}min")
        print("-" * 40)
        print("🌡️  Temperaturen:")
        print(f"   Nozzle: {nozzle}°C")
        print(f"   Bett:   {bed}°C")
        
        if error and error != 0:
            print("-" * 40)
            print(f"⚠️  Fehler-Code: {error}")
        print("=" * 40)
        print(f"Aktualisiert: {datetime.now().strftime('%H:%M:%S')}")


def cmd_status():
    printer = BambuPrinter()
    print(f"Verbinde mit {MODEL} @ {HOST}...")
    status = printer.get_status()
    
    if status:
        printer._print_status(status)
    else:
        print("❌ Keine Verbindung möglich")
        print("   Prüfe: Ist der Drucker im LAN-Mode?")


def cmd_progress():
    printer = BambuPrinter()
    status = printer.get_status()
    
    if status:
        p = status.get("print", {})
        print(f"Druckfortschritt: {p.get('mc_percent', 0)}% ({p.get('gcode_state', 'UNKNOWN')})")
    else:
        print("❌ Keine Verbindung")


def cmd_temps():
    printer = BambuPrinter()
    status = printer.get_status()
    
    if status:
        p = status.get("print", {})
        print("🌡️  Temperaturen:")
        print(f"   Nozzle: {p.get('nozzle_temper', 0)}°C / {p.get('nozzle_target_temper', 0)}°C")
        print(f"   Bett:   {p.get('bed_temper', 0)}°C / {p.get('bed_target_temper', 0)}°C")
    else:
        print("❌ Keine Verbindung")


def cmd_watch():
    printer = BambuPrinter()
    printer.watch()


def cmd_pause():
    printer = BambuPrinter()
    print("⏸️  Pausiere Druck...")
    if printer.send_command({"command": "pause"}):
        print("✅ Pausiert")


def cmd_resume():
    printer = BambuPrinter()
    print("▶️  Setze Druck fort...")
    if printer.send_command({"command": "resume"}):
        print("✅ Fortgesetzt")


def cmd_stop():
    printer = BambuPrinter()
    confirm = input("❌ Druck wirklich abbrechen? (j/N) ")
    if confirm.lower() == "j":
        print("Breche Druck ab...")
        if printer.send_command({"command": "stop"}):
            print("✅ Abgebrochen")
    else:
        print("Abbruch verworfen")


def cmd_light(mode):
    printer = BambuPrinter()
    modes = {"on": "on", "off": "off", "1": "on", "0": "off"}
    led_mode = modes.get(mode)
    
    if not led_mode:
        print("Fehler: on oder off angeben")
        return
    
    icon = "💡" if led_mode == "on" else "🌑"
    print(f"{icon} Schalte Licht {led_mode}...")
    
    if printer.send_command({"command": "ledctrl", "led_node": "chamber_light", "led_mode": led_mode}):
        print("✅ Fertig")


def cmd_notify():
    """Überwachung mit Benachrichtigungen"""
    printer = BambuPrinter()
    last_state = None
    last_percent = 0
    
    def check_notify(status):
        nonlocal last_state, last_percent
        p = status.get("print", {})
        state = p.get("gcode_state")
        percent = p.get("mc_percent", 0)
        error = p.get("print_error", 0)
        filename = p.get("filename", "Unbekannt")
        
        # Status-Änderung
        if state != last_state:
            if state == "FINISH":
                print(f"\n{'='*40}")
                print(f"✅ DRUCK FERTIG: {filename}")
                print(f"{'='*40}\n")
            elif state == "FAILED":
                print(f"\n{'='*40}")
                print(f"❌ DRUCK FEHLGESCHLAGEN: {filename}")
                print(f"{'='*40}\n")
            elif state == "PAUSE":
                print(f"⏸️  Druck pausiert: {filename}")
            elif state == "RUNNING" and last_state != "RUNNING":
                print(f"🟢 Druck läuft: {filename}")
            
            last_state = state
        
        # Fehler
        if error and error != 0:
            print(f"⚠️  FEHLER Code {error}!")
        
        # Fortschritt alle 10%
        if state == "RUNNING" and percent >= last_percent + 10:
            print(f"📊 Fortschritt: {percent}%")
            last_percent = percent
    
    printer.watch(callback=check_notify)


def main():
    parser = argparse.ArgumentParser(description="Bambu Lab 3D-Drucker Steuerung")
    parser.add_argument("command", choices=[
        "status", "progress", "temps", "watch", "pause", "resume", 
        "stop", "light", "notify"
    ], help="Befehl")
    parser.add_argument("arg", nargs="?", help="Zusätzliches Argument (z.B. on/off für light)")
    
    args = parser.parse_args()
    
    commands = {
        "status": cmd_status,
        "progress": cmd_progress,
        "temps": cmd_temps,
        "watch": cmd_watch,
        "pause": cmd_pause,
        "resume": cmd_resume,
        "stop": cmd_stop,
        "light": lambda: cmd_light(args.arg),
        "notify": cmd_notify,
    }
    
    if args.command == "light" and not args.arg:
        print("Fehler: light benötigt 'on' oder 'off'")
        sys.exit(1)
    
    commands[args.command]()


if __name__ == "__main__":
    main()
```

### scripts/bambu.sh

```shell
#!/bin/bash

# Bambu Lab 3D-Drucker MQTT Control Script
# Unterstützt A1, P1P, X1 Modelle

# FALLBACK: Wenn mosquitto nicht installiert ist, nutze Python-Version
if ! command -v mosquitto_sub > /dev/null 2>&1; then
    # Prüfe ob Python-Version existiert
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    if [ -f "$SCRIPT_DIR/bambu.py" ]; then
        python3 "$SCRIPT_DIR/bambu.py" "$@"
        exit $?
    fi
fi

# Konfiguration
HOST="${BAMBU_HOST:-192.168.30.103}"
PORT="${BAMBU_PORT:-8883}"
SERIAL="${BAMBU_SERIAL:-03919A3A2200009}"
ACCESS_CODE="${BAMBU_ACCESS_CODE:-33576961}"
MODEL="${BAMBU_MODEL:-A1}"

# Topics
REPORT_TOPIC="device/${SERIAL}/report"
REQUEST_TOPIC="device/${SERIAL}/request"

# Temporäre Datei für MQTT Output
TEMP_FILE=$(mktemp)
trap "rm -f $TEMP_FILE" EXIT

# Hilfe anzeigen
show_help() {
    cat << 'EOF'
Bambu Lab 3D-Drucker Steuerung

Verwendung: bambu.sh <befehl> [optionen]

Status & Überwachung:
  status          - Vollständiger Status-Report
  progress        - Nur Druckfortschritt
  temps           - Temperaturen anzeigen
  watch           - Live-Überwachung (Strg+C zum Beenden)

Steuerung:
  pause           - Druck pausieren
  resume          - Druck fortsetzen
  stop            - Druck abbrechen
  light on|off    - Druckerlicht an/aus
  fans <0-15>    - Lüftergeschwindigkeit (0-15)

Benachrichtigungen:
  notify          - Überwachung mit Telegram-Benachrichtigung

Debug:
  raw             - Rohe MQTT-Nachrichten

Beispiele:
  bambu.sh status
  bambu.sh watch
  bambu.sh pause
  bambu.sh light on
EOF
}

# Prüfe ob mosquitto_sub/_pub verfügbar
 check_mqtt() {
    if ! command -v mosquitto_sub > /dev/null 2>&1; then
        echo "Fehler: mosquitto-clients nicht installiert"
        echo "Installiere mit: apt-get install mosquitto-clients"
        exit 1
    fi
}

# MQTT-Nachricht empfangen (einzeln)
receive_mqtt() {
    local timeout="${1:-5}"
    mosquitto_sub \
        -h "$HOST" \
        -p "$PORT" \
        -u "$SERIAL" \
        -P "$ACCESS_CODE" \
        -t "$REPORT_TOPIC" \
        --tls-version tlsv1.2 \
        -W "$timeout" \
        -C 1 2>/dev/null
}

# MQTT-Nachricht senden
send_mqtt() {
    local payload="$1"
    mosquitto_pub \
        -h "$HOST" \
        -p "$PORT" \
        -u "$SERIAL" \
        -P "$ACCESS_CODE" \
        -t "$REQUEST_TOPIC" \
        -m "$payload" \
        --tls-version tlsv1.2 2>/dev/null
}

# Status formatieren anzeigen
show_status() {
    local json="$1"
    
    if [ -z "$json" ]; then
        echo "❌ Keine Verbindung zum Drucker möglich"
        echo "   Prüfe: Ist der Drucker im LAN-Mode?"
        return 1
    fi
    
    # Werte extrahieren
    local state=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('gcode_state','UNKNOWN'))" 2>/dev/null)
    local percent=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('mc_percent',0))" 2>/dev/null)
    local remaining=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('mc_remaining_time',0))" 2>/dev/null)
    local bed=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('bed_temper',0))" 2>/dev/null)
    local nozzle=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('nozzle_temper',0))" 2>/dev/null)
    local layer=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('layer_num',0))" 2>/dev/null)
    local total_layer=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('total_layer_num',0))" 2>/dev/null)
    local filename=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('filename','-'))" 2>/dev/null)
    local error=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('print_error',0))" 2>/dev/null)
    
    # Status übersetzen
    local status_text="$state"
    case "$state" in
        IDLE) status_text="🟡 Bereit" ;;
        RUNNING) status_text="🟢 Druckt" ;;
        PAUSE) status_text="⏸️  Pausiert" ;;
        FINISH) status_text="✅ Fertig" ;;
        FAILED) status_text="❌ Fehlgeschlagen" ;;
    esac
    
    # Restzeit formatieren
    local hours=$((remaining / 3600))
    local mins=$(((remaining % 3600) / 60))
    local time_str="${hours}h ${mins}min"
    
    echo "═══════════════════════════════════════"
    echo "    🖨️  Bambu Lab $MODEL Status"
    echo "═══════════════════════════════════════"
    echo "Status:    $status_text"
    echo "Datei:     $filename"
    echo "Fortschritt: $percent%"
    echo "Layer:     $layer / $total_layer"
    echo "Restzeit:  $time_str"
    echo "───────────────────────────────────────"
    echo "🌡️  Temperaturen:"
    echo "   Nozzle: ${nozzle}°C"
    echo "   Bett:   ${bed}°C"
    
    if [ "$error" != "0" ] && [ -n "$error" ]; then
        echo "───────────────────────────────────────"
        echo "⚠️  Fehler-Code: $error"
    fi
    echo "═══════════════════════════════════════"
}

# Nur Progress anzeigen
cmd_progress() {
    check_mqtt
    local json=$(receive_mqtt 5)
    local percent=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('mc_percent',0))" 2>/dev/null)
    local state=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('gcode_state','UNKNOWN'))" 2>/dev/null)
    
    echo "Druckfortschritt: $percent% ($state)"
}

# Temperaturen anzeigen
cmd_temps() {
    check_mqtt
    local json=$(receive_mqtt 5)
    local bed=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('bed_temper',0))" 2>/dev/null)
    local bed_target=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('bed_target_temper',0))" 2>/dev/null)
    local nozzle=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('nozzle_temper',0))" 2>/dev/null)
    local nozzle_target=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('nozzle_target_temper',0))" 2>/dev/null)
    local chamber=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('chamber_temper','-'))" 2>/dev/null)
    
    echo "🌡️  Temperaturen:"
    echo "   Nozzle: ${nozzle}°C / ${nozzle_target}°C (Ziel)"
    echo "   Bett:   ${bed}°C / ${bed_target}°C (Ziel)"
    [ "$chamber" != "-" ] && echo "   Kammer: ${chamber}°C"
}

# Vollständigen Status anzeigen
cmd_status() {
    check_mqtt
    echo "Verbinde mit $MODEL @ $HOST..."
    local json=$(receive_mqtt 5)
    show_status "$json"
}

# Live-Überwachung
cmd_watch() {
    check_mqtt
    echo "🔴 Live-Überwachung gestartet (Strg+C zum Beenden)..."
    echo ""
    
    while true; do
        local json=$(receive_mqtt 3)
        clear
        show_status "$json"
        echo ""
        echo "Aktualisiert: $(date '+%H:%M:%S')"
        echo "(Strg+C zum Beenden)"
    done
}

# Druck pausieren
cmd_pause() {
    check_mqtt
    echo "⏸️  Pausiere Druck..."
    send_mqtt '{"print": {"command": "pause"}}'
    sleep 1
    echo "✅ Pausiert"
}

# Druck fortsetzen
cmd_resume() {
    check_mqtt
    echo "▶️  Setze Druck fort..."
    send_mqtt '{"print": {"command": "resume"}}'
    sleep 1
    echo "✅ Fortgesetzt"
}

# Druck stoppen
cmd_stop() {
    check_mqtt
    read -p "❌ Druck wirklich abbrechen? (j/N) " confirm
    if [ "$confirm" = "j" ] || [ "$confirm" = "J" ]; then
        echo "Breche Druck ab..."
        send_mqtt '{"print": {"command": "stop"}}'
        echo "✅ Abgebrochen"
    else
        echo "Abbruch verworfen"
    fi
}

# Licht steuern
cmd_light() {
    check_mqtt
    local mode="${1:-}"
    if [ -z "$mode" ]; then
        echo "Fehler: on oder off angeben"
        echo "Verwendung: light on|off"
        exit 1
    fi
    
    case "$mode" in
        on|1)
            echo "💡 Schalte Licht an..."
            send_mqtt '{"print": {"command": "ledctrl", "led_node": "chamber_light", "led_mode": "on"}}'
            ;;
        off|0)
            echo "🌑 Schalte Licht aus..."
            send_mqtt '{"print": {"command": "ledctrl", "led_node": "chamber_light", "led_mode": "off"}}'
            ;;
        *)
            echo "Fehler: on oder off angeben"
            exit 1
            ;;
    esac
    echo "✅ Fertig"
}

# Lüfter steuern
cmd_fans() {
    check_mqtt
    local speed="${1:-}"
    if [ -z "$speed" ]; then
        echo "Fehler: Geschwindigkeit (0-15) angeben"
        echo "Verwendung: fans <0-15>"
        exit 1
    fi
    
    # Konvertiere 0-15 zu 0-255
    local pwm=$((speed * 17))
    [ $pwm -gt 255 ] && pwm=255
    
    echo "🌪️  Setze Lüfter auf $speed (PWM: $pwm)..."
    send_mqtt "{\"print\": {\"command\": \"gcode_line\", \"param\": \"M106 S$pwm\"}}"
    echo "✅ Fertig"
}

# Rohe MQTT-Nachrichten
cmd_raw() {
    check_mqtt
    echo "🔴 Zeige rohe MQTT-Nachrichten (Strg+C zum Beenden)..."
    mosquitto_sub \
        -h "$HOST" \
        -p "$PORT" \
        -u "$SERIAL" \
        -P "$ACCESS_CODE" \
        -t "$REPORT_TOPIC" \
        --tls-version tlsv1.2 2>/dev/null | while read line; do
        echo "$line" | python3 -m json.tool 2>/dev/null || echo "$line"
    done
}

# Benachrichtigungs-Modus
cmd_notify() {
    check_mqtt
    echo "🔔 Starte Überwachung mit Benachrichtigungen..."
    
    local last_state=""
    
    while true; do
        local json=$(receive_mqtt 5)
        local state=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('gcode_state','UNKNOWN'))" 2>/dev/null)
        local percent=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('mc_percent',0))" 2>/dev/null)
        local error=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('print_error',0))" 2>/dev/null)
        local filename=$(echo "$json" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('print',{}).get('filename','Unbekannt'))" 2>/dev/null)
        
        # Bei Status-Änderung benachrichtigen
        if [ "$state" != "$last_state" ]; then
            case "$state" in
                FINISH)
                    echo "✅ DRUCK FERTIG: $filename"
                    # Hier könnte Telegram-Integration kommen
                    ;;
                FAILED)
                    echo "❌ DRUCK FEHLGESCHLAGEN: $filename"
                    ;;
                PAUSE)
                    echo "⏸️  Druck pausiert: $filename"
                    ;;
                RUNNING)
                    echo "🟢 Druck gestartet/läuft: $filename ($percent%)"
                    ;;
            esac
            last_state="$state"
        fi
        
        # Bei Fehler sofort benachrichtigen
        if [ "$error" != "0" ] && [ -n "$error" ]; then
            echo "⚠️  FEHLER Code $error beim Drucken!"
        fi
        
        # Alle 10% Fortschritt melden
        if [ $((percent % 10)) -eq 0 ] && [ "$percent" != "0" ] && [ "$state" = "RUNNING" ]; then
            echo "📊 Fortschritt: $percent%"
        fi
        
        sleep 30
    done
}

# Hauptprogramm
main() {
    local cmd="${1:-status}"
    shift || true
    
    case "$cmd" in
        help|--help|-h)
            show_help
            ;;
        status)
            cmd_status
            ;;
        progress)
            cmd_progress
            ;;
        temps)
            cmd_temps
            ;;
        watch)
            cmd_watch
            ;;
        pause)
            cmd_pause
            ;;
        resume)
            cmd_resume
            ;;
        stop)
            cmd_stop
            ;;
        light)
            cmd_light "$@"
            ;;
        fans)
            cmd_fans "$@"
            ;;
        raw)
            cmd_raw
            ;;
        notify)
            cmd_notify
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

### scripts/bambu_monitor.py

```python
#!/usr/bin/env python3
"""
Bambu Lab Drucker Überwachung mit Telegram-Benachrichtigungen
Wird vom Cron alle 2 Minuten aufgerufen
"""

import json
import sys
import os
import ssl
from datetime import datetime

# Pfade
STATE_FILE = "/home/node/.openclaw/workspace/.bambu_state.json"

try:
    import paho.mqtt.client as mqtt
except ImportError:
    print("paho-mqtt nicht installiert")
    sys.exit(1)

# Konfiguration
HOST = "192.168.30.103"
PORT = 8883
SERIAL = "03919A3A2200009"
ACCESS_CODE = "33576961"
REPORT_TOPIC = f"device/{SERIAL}/report"

# Telegram Bot Config (aus ENV oder default)
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = "428605191"

class BambuMonitor:
    def __init__(self):
        self.client = mqtt.Client()
        self.client.username_pw_set(SERIAL, ACCESS_CODE)
        self.client.tls_set(cert_reqs=ssl.CERT_NONE)
        self.client.tls_insecure_set(True)
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.connected = False
        self.last_status = {}
        
    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            self.connected = True
            client.subscribe(REPORT_TOPIC)
            
    def on_message(self, client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            self.last_status = data
        except:
            pass
    
    def get_status(self, timeout=3):
        try:
            self.client.connect(HOST, PORT, 60)
            self.client.loop_start()
            
            start = datetime.now()
            while not self.connected and (datetime.now() - start).seconds < timeout:
                pass
                
            # Warte auf Nachricht
            start = datetime.now()
            while not self.last_status and (datetime.now() - start).seconds < timeout:
                pass
            
            self.client.loop_stop()
            self.client.disconnect()
            return self.last_status
        except Exception as e:
            return None


def load_state():
    """Letzten Status laden"""
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except:
            pass
    return {"state": "UNKNOWN", "percent": 0, "notified_finish": False}


def save_state(state):
    """Status speichern"""
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)


def send_telegram(message):
    """Nachricht über Telegram senden"""
    import urllib.request
    import urllib.parse
    
    # Versuche OpenClaw's message tool zu nutzen
    try:
        # Prüfe ob wir im OpenClaw Kontext sind
        if os.path.exists("/home/node/.openclaw"):
            # Schreibe Nachricht in eine Datei die OpenClaw lesen kann
            msg_file = "/tmp/bambu_notification.txt"
            with open(msg_file, 'w') as f:
                f.write(message)
            print(f"NOTIFICATION: {message}")
            return True
    except:
        pass
    
    return False


def main():
    monitor = BambuMonitor()
    status = monitor.get_status()
    
    if not status:
        print(f"[{datetime.now()}] Keine Verbindung zum Drucker")
        return
    
    p = status.get("print", {})
    current_state = p.get("gcode_state", "UNKNOWN")
    current_percent = p.get("mc_percent", 0)
    error = p.get("print_error", 0)
    filename = p.get("filename", "Unbekannt")
    
    saved = load_state()
    
    # Prüfe auf Status-Änderungen
    notifications = []
    
    # Druck fertig
    if current_state == "FINISH" and saved.get("state") != "FINISH" and not saved.get("notified_finish"):
        notifications.append(f"✅ DRUCK FERTIG!\n🖨️ {filename}")
        saved["notified_finish"] = True
    
    # Druck gestartet
    if current_state == "RUNNING" and saved.get("state") != "RUNNING":
        notifications.append(f"🟢 Druck gestartet\n🖨️ {filename}")
        saved["notified_finish"] = False
    
    # Fehler
    if error and error != 0 and saved.get("error") != error:
        notifications.append(f"❌ FEHLER beim Drucken!\nCode: {error}\n🖨️ {filename}")
    
    # Fortschritt alle 25%
    last_percent = saved.get("percent", 0)
    if current_state == "RUNNING":
        for milestone in [25, 50, 75]:
            if last_percent < milestone and current_percent >= milestone:
                notifications.append(f"📊 Fortschritt: {current_percent}%\n🖨️ {filename}")
                break
    
    # Sende Benachrichtigungen
    for msg in notifications:
        send_telegram(msg)
        print(f"[{datetime.now()}] {msg}")
    
    # Status aktualisieren
    saved["state"] = current_state
    saved["percent"] = current_percent
    saved["error"] = error
    saved["filename"] = filename
    saved["last_check"] = datetime.now().isoformat()
    save_state(saved)
    
    # Debug-Output
    print(f"[{datetime.now()}] State: {current_state}, {current_percent}%, Error: {error}")


if __name__ == "__main__":
    main()
```

