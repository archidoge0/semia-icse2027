---
name: openclaw-homeassistant
description: "Control smart home devices via Home Assistant: lights, climate, media, covers, scenes, sensors, automations, and more. 34 tools with readOnly and domain-level safety guards."
---

# openclaw-homeassistant

OpenClaw plugin for Home Assistant integration. Control your entire smart home from chat.

## Tools (34)

### Core
- `ha_status` - HA config, version, location
- `ha_list_entities` - List entities (filter by domain/state)
- `ha_get_state` - Get single entity state + attributes
- `ha_search_entities` - Search entities by name pattern
- `ha_list_services` - Available services by domain

### Lights
- `ha_light_on` - Turn on (brightness, color_temp, rgb, transition)
- `ha_light_off` / `ha_light_toggle`
- `ha_light_list` - All lights with current state

### Switches
- `ha_switch_on` / `ha_switch_off` / `ha_switch_toggle`

### Climate
- `ha_climate_set_temp` - Set temperature + HVAC mode
- `ha_climate_set_mode` - heat/cool/auto/off
- `ha_climate_set_preset` - home/away/eco/boost
- `ha_climate_list` - All climate entities with temps

### Media Player
- `ha_media_play` / `ha_media_pause` / `ha_media_stop`
- `ha_media_volume` - Set volume (0.0-1.0)
- `ha_media_play_media` - Play specific media

### Covers
- `ha_cover_open` / `ha_cover_close`
- `ha_cover_position` - Set position (0-100)

### Scenes & Automations
- `ha_scene_activate` / `ha_script_run` / `ha_automation_trigger`

### Sensors & History
- `ha_sensor_list` - All sensors with values
- `ha_history` - Entity history over time
- `ha_logbook` - Recent logbook entries

### Generic
- `ha_call_service` - Any service call
- `ha_fire_event` - Fire custom events
- `ha_render_template` - Jinja2 templates

### Notifications
- `ha_notify` - Send notifications

## Configuration

```json
{
  "url": "http://your-ha-instance:8123",
  "token": "YOUR_LONG_LIVED_ACCESS_TOKEN",
  "allowedDomains": ["light", "switch", "climate"],
  "readOnly": false
}
```

## Safety
- `readOnly`: blocks all write operations
- `allowedDomains`: restricts to specific device domains
- Entity ID validation enforced on all calls

## [Additional Markdown]

### README.md

# @elvatis_com/openclaw-homeassistant

OpenClaw plugin to control and inspect Home Assistant via the REST API.

## Features

- 34 dedicated Home Assistant tools (status, entities, lights, switches, climate, media, covers, scenes/scripts, history, generic service/event/template, notifications)
- Native HA REST client using built-in `fetch` (zero runtime dependencies)
- Safety guards:
  - `readOnly` blocks all write/service actions
  - `allowedDomains` restricts domain access
  - strict `entity_id` validation (`{domain}.{object_id}`)

## Installation

```bash
npm install @elvatis_com/openclaw-homeassistant
```

## Configuration

```json
{
  "plugins": {
    "openclaw-homeassistant": {
      "url": "http://homeassistant.local:8123",
      "token": "YOUR_LONG_LIVED_ACCESS_TOKEN",
      "allowedDomains": ["light", "switch", "sensor", "climate", "media_player"],
      "readOnly": false
    }
  }
}
```

- `url` (required): Home Assistant base URL
- `token` (required): Home Assistant Long-Lived Access Token
- `allowedDomains` (optional): restricts domains (if set)
- `readOnly` (optional): default `false`; when `true`, blocks write tools

## Tool Reference

| Tool | Purpose |
|---|---|
| `ha_status` | Get Home Assistant config/status |
| `ha_list_entities` | List entities (filter by domain/area/state) |
| `ha_get_state` | Get state of one entity |
| `ha_search_entities` | Search entities by pattern (friendly name/entity_id) |
| `ha_list_services` | List available services |
| `ha_light_on` | `light.turn_on` |
| `ha_light_off` | `light.turn_off` |
| `ha_light_toggle` | `light.toggle` |
| `ha_light_list` | List `light.*` entities with color/brightness fields |
| `ha_switch_on` | `switch.turn_on` |
| `ha_switch_off` | `switch.turn_off` |
| `ha_switch_toggle` | `switch.toggle` |
| `ha_climate_set_temp` | `climate.set_temperature` |
| `ha_climate_set_mode` | `climate.set_hvac_mode` |
| `ha_climate_set_preset` | `climate.set_preset_mode` |
| `ha_climate_list` | List `climate.*` entities |
| `ha_media_play` | `media_player.media_play` |
| `ha_media_pause` | `media_player.media_pause` |
| `ha_media_stop` | `media_player.media_stop` |
| `ha_media_volume` | `media_player.volume_set` |
| `ha_media_play_media` | `media_player.play_media` |
| `ha_cover_open` | `cover.open_cover` |
| `ha_cover_close` | `cover.close_cover` |
| `ha_cover_position` | `cover.set_cover_position` |
| `ha_scene_activate` | `scene.turn_on` |
| `ha_script_run` | `script.turn_on` |
| `ha_automation_trigger` | `automation.trigger` |
| `ha_sensor_list` | List `sensor.*` entities |
| `ha_history` | Get history (`/api/history/period/...`) |
| `ha_logbook` | Get logbook entries (`/api/logbook/...`) |
| `ha_call_service` | Generic service call |
| `ha_fire_event` | Fire custom Home Assistant event |
| `ha_render_template` | Render Jinja2 template |
| `ha_notify` | Send `notify/{target}` notification |

## Safety Model

- Read tools remain available in `readOnly` mode.
- Write tools are blocked when `readOnly=true`.
- Domain checks apply to entity tools and generic service calls.
- Invalid entity IDs are rejected early.

## Development

```bash
npm install
npx tsc
npx jest
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "homeofe",
  "slug": "openclaw-homeassistant",
  "displayName": "Home Assistant",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771861881452,
    "commit": "https://github.com/openclaw/skills/commit/3e42cd17e4ae090b302a9b4d80ab05ea4461acf5"
  },
  "history": []
}
```

### dashboard/akido-dashboard.yaml

```yaml
title: Akido Dashboard
views:
  # ── HOME OVERVIEW ──────────────────────────────────────────
  - title: Home
    path: home
    icon: mdi:home
    type: sections
    sections:
      # Quick Status
      - type: grid
        cards:
          - type: weather-forecast
            entity: weather.forecast_home
            forecast_type: daily
            show_forecast: true

          - type: entity
            entity: person.emre
            name: Emre
            icon: mdi:account

          - type: entity
            entity: calendar.muellabfuhr_2
            name: Müllabfuhr
            icon: mdi:trash-can

      # Room Temperatures
      - type: grid
        title: Temperaturen
        cards:
          - type: sensor
            entity: sensor.wohnzimmer_temperatur
            name: Wohnzimmer
            graph: line

          - type: sensor
            entity: sensor.kuche_temperatur
            name: Küche
            graph: line

          - type: sensor
            entity: sensor.badezimmer_temperatur
            name: Badezimmer
            graph: line

          - type: sensor
            entity: sensor.indoormodul_temperature
            name: Netatmo Indoor
            graph: line

          - type: sensor
            entity: sensor.indoormodul_indoormodul_indoormodul_outdoormodul_temperature
            name: Außen
            graph: line

      # Air Quality
      - type: grid
        title: Luftqualität
        cards:
          - type: sensor
            entity: sensor.indoormodul_co2
            name: CO2
            graph: line

          - type: sensor
            entity: sensor.indoormodul_humidity
            name: Luftfeuchtigkeit
            graph: line

          - type: sensor
            entity: sensor.indoormodul_pressure
            name: Luftdruck

          - type: sensor
            entity: sensor.indoormodul_noise
            name: Lärmpegel

  # ── LIGHTS ─────────────────────────────────────────────────
  - title: Lichter
    path: lights
    icon: mdi:lightbulb-group
    type: sections
    sections:
      - type: grid
        title: Wohnzimmer
        cards:
          - type: light
            entity: light.wohnzimmer
            name: Wohnzimmer

          - type: light
            entity: light.tv_play_left
            name: TV Play Links

          - type: light
            entity: light.tv_play_right
            name: TV Play Rechts

          - type: light
            entity: light.pc_play_left
            name: PC Play Links

          - type: light
            entity: light.pc_play_right
            name: PC Play Rechts

          - type: light
            entity: light.drucker_hue_play_left
            name: Drucker Links

          - type: light
            entity: light.drucker_hue_play_right
            name: Drucker Rechts

      - type: grid
        title: Andere Räume
        cards:
          - type: light
            entity: light.flur
            name: Flur

          - type: light
            entity: light.kuche_2
            name: Küche

          - type: light
            entity: light.schlafzimmer
            name: Schlafzimmer

      - type: grid
        title: Szenen
        cards:
          - type: button
            entity: scene.wohnzimmer_entspannen
            name: Entspannen
            icon: mdi:sofa
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.wohnzimmer_entspannen

          - type: button
            entity: scene.wohnzimmer_konzentrieren
            name: Konzentrieren
            icon: mdi:head-lightbulb
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.wohnzimmer_konzentrieren

          - type: button
            entity: scene.wohnzimmer_lesen
            name: Lesen
            icon: mdi:book-open-variant
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.wohnzimmer_lesen

          - type: button
            entity: scene.wohnzimmer_nachtlicht
            name: Nachtlicht
            icon: mdi:weather-night
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.wohnzimmer_nachtlicht

          - type: button
            entity: scene.wohnzimmer_nordlichter
            name: Nordlichter
            icon: mdi:aurora
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.wohnzimmer_nordlichter

          - type: button
            entity: scene.wohnzimmer_honolulu
            name: Honolulu
            icon: mdi:palm-tree
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.wohnzimmer_honolulu

          - type: button
            entity: scene.wohnzimmer_tropendammerung
            name: Tropendämmerung
            icon: mdi:weather-sunset
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.wohnzimmer_tropendammerung

          - type: button
            entity: scene.home_hell
            name: Alles Hell
            icon: mdi:brightness-7
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.home_hell

          - type: button
            entity: scene.home_gedimmt
            name: Alles Gedimmt
            icon: mdi:brightness-4
            tap_action:
              action: call-service
              service: scene.turn_on
              target:
                entity_id: scene.home_gedimmt

  # ── CLIMATE ────────────────────────────────────────────────
  - title: Klima
    path: climate
    icon: mdi:thermostat
    type: sections
    sections:
      - type: grid
        title: Heizung (Tado)
        cards:
          - type: thermostat
            entity: climate.wohnzimmer
            name: Wohnzimmer

          - type: thermostat
            entity: climate.badezimmer
            name: Badezimmer

          - type: thermostat
            entity: climate.kuche
            name: Küche

      - type: grid
        title: Raumklima
        cards:
          - type: sensor
            entity: sensor.wohnzimmer_luftfeuchtigkeit
            name: WZ Feuchtigkeit
            graph: line

          - type: sensor
            entity: sensor.badezimmer_luftfeuchtigkeit
            name: Bad Feuchtigkeit
            graph: line

          - type: sensor
            entity: sensor.kuche_luftfeuchtigkeit
            name: Küche Feuchtigkeit
            graph: line

          - type: sensor
            entity: sensor.emre_kohler_aussentemperatur
            name: Außen (Tado)
            graph: line

      - type: grid
        title: Heizungs-Status
        cards:
          - type: entity
            entity: sensor.wohnzimmer_heizung
            name: WZ Heizleistung
            icon: mdi:fire

          - type: entity
            entity: sensor.badezimmer_heizung
            name: Bad Heizleistung
            icon: mdi:fire

          - type: entity
            entity: sensor.kuche_heizung
            name: Küche Heizleistung
            icon: mdi:fire

          - type: entity
            entity: sensor.emre_kohler_solarprozentsatz
            name: Solar
            icon: mdi:solar-power

  # ── MEDIA ──────────────────────────────────────────────────
  - title: Media
    path: media
    icon: mdi:multimedia
    type: sections
    sections:
      - type: grid
        title: Player
        cards:
          - type: media-control
            entity: media_player.55pus7303_12_3
            name: Philips TV

          - type: media-control
            entity: media_player.apple_tv
            name: Apple TV

      - type: grid
        title: Sonos
        cards:
          - type: entity
            entity: number.fernsehzimmer_balance
            name: Fernsehzimmer Balance

          - type: entity
            entity: number.flur_lautstarke
            name: Flur Lautstärke

          - type: entity
            entity: number.wohnzimmer_lautstarke
            name: WZ Lautstärke

      - type: grid
        title: TV Fernbedienung
        cards:
          - type: button
            entity: remote.55pus7303_12_fernbedienung
            name: Philips TV
            icon: mdi:remote
            show_state: true

          - type: button
            entity: remote.apple_tv
            name: Apple TV
            icon: mdi:apple
            show_state: true

  # ── GERÄTE ─────────────────────────────────────────────────
  - title: Geräte
    path: devices
    icon: mdi:devices
    type: sections
    sections:
      - type: grid
        title: Roborock QV 35S
        cards:
          - type: entity
            entity: vacuum.roborock_qv_35s
            name: Roborock
            icon: mdi:robot-vacuum

          - type: entity
            entity: sensor.roborock_qv_35s_batterie
            name: Batterie

          - type: entity
            entity: sensor.roborock_qv_35s_aktueller_raum
            name: Aktueller Raum

          - type: entity
            entity: sensor.roborock_qv_35s_status
            name: Status

          - type: entity
            entity: sensor.roborock_qv_35s_reinigungsbereich
            name: Bereich (m²)

          - type: entity
            entity: sensor.roborock_qv_35s_reinigungszeit
            name: Zeit (min)

          - type: entity
            entity: sensor.roborock_qv_35s_gesamtzahl_reinigungen
            name: Gesamt Reinigungen

          - type: button
            entity: button.roborock_qv_35s_saugen_komplett
            name: Komplett saugen
            icon: mdi:vacuum
            tap_action:
              action: call-service
              service: button.press
              target:
                entity_id: button.roborock_qv_35s_saugen_komplett

          - type: button
            entity: button.roborock_qv_35s_grundlich_wischen
            name: Gründlich wischen
            icon: mdi:broom
            tap_action:
              action: call-service
              service: button.press
              target:
                entity_id: button.roborock_qv_35s_grundlich_wischen

      - type: grid
        title: Drucker
        cards:
          - type: entity
            entity: sensor.mfc_j6947dw_status
            name: Status

          - type: entity
            entity: sensor.mfc_j6947dw_verbleibende_schwarz_tinte
            name: Schwarz
            icon: mdi:water

          - type: entity
            entity: sensor.mfc_j6947dw_verbleibende_cyan_tinte
            name: Cyan
            icon: mdi:water

          - type: entity
            entity: sensor.mfc_j6947dw_verbleibende_magenta_tinte
            name: Magenta
            icon: mdi:water-alert

          - type: entity
            entity: sensor.mfc_j6947dw_verbleibende_gelb_tinte
            name: Gelb
            icon: mdi:water

          - type: entity
            entity: sensor.mfc_j6947dw_seitenzahler
            name: Seiten gesamt

      - type: grid
        title: Kameras
        cards:
          - type: picture-entity
            entity: camera.flur_live_ansicht
            name: Flur
            show_state: false

          - type: picture-entity
            entity: camera.wohnzimmer_live_ansicht
            name: Wohnzimmer
            show_state: false

  # ── STROM & NETZWERK ───────────────────────────────────────
  - title: Energie
    path: energy
    icon: mdi:flash
    type: sections
    sections:
      - type: grid
        title: Stromverbrauch
        cards:
          - type: sensor
            entity: sensor.tv_nas_derzeitiger_verbrauch
            name: TV & NAS (Watt)
            graph: line

          - type: sensor
            entity: sensor.tv_nas_heutiger_verbrauch
            name: TV & NAS heute (kWh)

          - type: sensor
            entity: sensor.schlafzimmer_derzeitiger_verbrauch
            name: Schlafzimmer (Watt)
            graph: line

          - type: sensor
            entity: sensor.badezimmer_derzeitiger_verbrauch
            name: Badezimmer (Watt)
            graph: line

      - type: grid
        title: Steckdosen
        cards:
          - type: entity
            entity: switch.tv_nas
            name: TV & NAS

          - type: entity
            entity: switch.badezimmer
            name: Badezimmer

          - type: entity
            entity: switch.schlafzimmer
            name: Schlafzimmer

  # ── INFRASTRUKTUR ──────────────────────────────────────────
  - title: Infra
    path: infra
    icon: mdi:server-network
    type: sections
    sections:
      - type: grid
        title: Synology Cloud (NAS)
        cards:
          - type: sensor
            entity: sensor.cloud_cpu_auslastung_gesamt
            name: CPU
            graph: line

          - type: sensor
            entity: sensor.cloud_speichernutzung_real
            name: RAM (%)

          - type: sensor
            entity: sensor.cloud_temperatur
            name: Temperatur

          - type: sensor
            entity: sensor.cloud_volume_1_verwendetes_volumen
            name: Volume 1 (%)

          - type: sensor
            entity: sensor.cloud_download_durchsatz
            name: Download (KB/s)
            graph: line

          - type: sensor
            entity: sensor.cloud_upload_durchsatz
            name: Upload (KB/s)
            graph: line

      - type: grid
        title: Synology VT-STO-01
        cards:
          - type: sensor
            entity: sensor.vt_sto_01_cpu_auslastung_gesamt
            name: CPU
            graph: line

          - type: sensor
            entity: sensor.vt_sto_01_speichernutzung_real
            name: RAM (%)

          - type: sensor
            entity: sensor.vt_sto_01_temperatur
            name: Temperatur

          - type: sensor
            entity: sensor.vt_sto_01_volume_1_verwendetes_volumen
            name: Volume 1 (%)

      - type: grid
        title: Netzwerk
        cards:
          - type: entity
            entity: sensor.fritz_box_fon_wlan_7360_sl_ui_externe_ip
            name: Externe IP

          - type: sensor
            entity: sensor.fritz_box_fon_wlan_7360_sl_ui_download_geschwindigkeit
            name: Download (Mbit/s)
            graph: line

          - type: sensor
            entity: sensor.fritz_box_fon_wlan_7360_sl_ui_upload_geschwindigkeit
            name: Upload (Mbit/s)
            graph: line

      - type: grid
        title: System-Updates
        cards:
          - type: entity
            entity: update.home_assistant_core_update
            name: HA Core

          - type: entity
            entity: update.home_assistant_operating_system_update
            name: HA OS

          - type: entity
            entity: update.home_assistant_supervisor_update
            name: HA Supervisor

          - type: entity
            entity: update.hacs_update
            name: HACS
```

### jest.config.js

```javascript
/** @type {import('jest').Config} */
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/src']
};
```

### openclaw.plugin.json

```json
{
  "id": "openclaw-homeassistant",
  "name": "Home Assistant",
  "description": "Control smart home devices, read sensors, and trigger automations via Home Assistant",
  "version": "0.1.0",
  "configSchema": {
    "type": "object",
    "additionalProperties": false,
    "properties": {
      "url": { "type": "string", "description": "Home Assistant base URL" },
      "token": { "type": "string", "description": "Long-Lived Access Token" },
      "allowedDomains": { "type": "array", "items": { "type": "string" } },
      "readOnly": { "type": "boolean", "default": false }
    },
    "required": ["url", "token"]
  }
}
```

### package.json

```json
{
  "name": "@elvatis_com/openclaw-homeassistant",
  "version": "0.1.0",
  "description": "OpenClaw plugin — Home Assistant integration: control devices, read sensors, trigger automations",
  "main": "dist/index.js",
  "types": "dist/index.d.ts",
  "files": [
    "dist",
    "openclaw.plugin.json",
    "README.md"
  ],
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "jest"
  },
  "keywords": ["openclaw", "openclaw-plugin", "home-assistant", "smart-home", "iot"],
  "author": "Elvatis <hello@elvatis.com>",
  "license": "MIT",
  "devDependencies": {
    "typescript": "^5.0.0",
    "@types/node": "^20.0.0",
    "jest": "^29.0.0",
    "@types/jest": "^29.0.0",
    "ts-jest": "^29.0.0"
  }
}
```

### src/__tests__/tools.test.ts

```typescript
import { assertDomainAllowed, assertEntityAllowed, assertToolAllowed, parseEntityId } from "../guards";
import { createTools } from "../tools";
import { HAClientLike, PluginConfig } from "../types";

function makeConfig(overrides: Partial<PluginConfig> = {}): PluginConfig {
  return {
    url: "http://ha.local:8123",
    token: "token",
    allowedDomains: [],
    readOnly: false,
    ...overrides
  };
}

function makeClient(overrides: Partial<HAClientLike> = {}): jest.Mocked<HAClientLike> {
  return {
    getConfig: jest.fn().mockResolvedValue({ version: "2026.2.0" } as any),
    getStates: jest.fn().mockResolvedValue([]),
    getState: jest.fn().mockResolvedValue({ entity_id: "light.kitchen", state: "on", attributes: {} }),
    getServices: jest.fn().mockResolvedValue([]),
    callService: jest.fn().mockResolvedValue({ ok: true }),
    getHistory: jest.fn().mockResolvedValue([]),
    getLogbook: jest.fn().mockResolvedValue([]),
    renderTemplate: jest.fn().mockResolvedValue("ok"),
    fireEvent: jest.fn().mockResolvedValue({ ok: true }),
    ...overrides
  } as jest.Mocked<HAClientLike>;
}

describe("guards", () => {
  test("parseEntityId accepts valid format", () => {
    expect(parseEntityId("light.kitchen_main")).toEqual({ domain: "light", objectId: "kitchen_main" });
  });

  test("parseEntityId rejects invalid format", () => {
    expect(() => parseEntityId("invalid")).toThrow("Invalid entity_id");
  });

  test("assertToolAllowed blocks write tools in readOnly", () => {
    expect(() => assertToolAllowed(makeConfig({ readOnly: true }), "ha_light_on")).toThrow("readOnly=true");
  });

  test("assertDomainAllowed respects allowedDomains", () => {
    expect(() => assertDomainAllowed(makeConfig({ allowedDomains: ["light"] }), "switch")).toThrow("blocked");
  });

  test("assertEntityAllowed checks domain allow-list", () => {
    expect(() => assertEntityAllowed(makeConfig({ allowedDomains: ["sensor"] }), "light.kitchen")).toThrow("blocked");
  });
});

describe("tools", () => {
  test("ha_status calls getConfig", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await tools.ha_status();
    expect(client.getConfig).toHaveBeenCalledTimes(1);
  });

  test("ha_get_state validates entity_id", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await expect(tools.ha_get_state({ entity_id: "bad" })).rejects.toThrow("Invalid entity_id");
  });

  test("ha_list_entities filters by domain", async () => {
    const client = makeClient({
      getStates: jest.fn().mockResolvedValue([
        { entity_id: "light.kitchen", state: "on", attributes: {} },
        { entity_id: "switch.fan", state: "off", attributes: {} }
      ])
    });
    const tools = createTools({ client, config: makeConfig() });
    const out = await tools.ha_list_entities({ domain: "light" });
    expect(out).toHaveLength(1);
  });

  test("ha_search_entities matches friendly_name", async () => {
    const client = makeClient({
      getStates: jest.fn().mockResolvedValue([
        { entity_id: "light.kitchen", state: "on", attributes: { friendly_name: "Kitchen Main" } }
      ])
    });
    const tools = createTools({ client, config: makeConfig() });
    const out = await tools.ha_search_entities({ pattern: "kitchen" });
    expect(out).toHaveLength(1);
  });

  test("ha_light_on sends service call", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await tools.ha_light_on({ entity_id: "light.kitchen", brightness: 120 });
    expect(client.callService).toHaveBeenCalledWith("light", "turn_on", expect.objectContaining({ entity_id: "light.kitchen", brightness: 120 }));
  });

  test("ha_light_on blocked in readOnly", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig({ readOnly: true }) });
    await expect(tools.ha_light_on({ entity_id: "light.kitchen" })).rejects.toThrow("readOnly=true");
  });

  test("ha_media_volume validates range", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await expect(tools.ha_media_volume({ entity_id: "media_player.living", volume_level: 1.2 })).rejects.toThrow("between 0.0 and 1.0");
  });

  test("ha_cover_position validates range", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await expect(tools.ha_cover_position({ entity_id: "cover.blind", position: 120 })).rejects.toThrow("between 0 and 100");
  });

  test("ha_call_service enforces allowedDomains", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig({ allowedDomains: ["light"] }) });
    await expect(tools.ha_call_service({ domain: "switch", service: "turn_on" })).rejects.toThrow("blocked");
  });

  test("ha_call_service executes generic call", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await tools.ha_call_service({ domain: "light", service: "turn_on", service_data: { entity_id: "light.kitchen" } });
    expect(client.callService).toHaveBeenCalledWith("light", "turn_on", { entity_id: "light.kitchen" });
  });

  test("ha_history defaults start time", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await tools.ha_history({ entity_id: "sensor.temp" });
    expect(client.getHistory).toHaveBeenCalledWith(expect.any(String), "sensor.temp", undefined);
  });

  test("ha_render_template passes template", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await tools.ha_render_template({ template: "{{ 1 + 1 }}" });
    expect(client.renderTemplate).toHaveBeenCalledWith("{{ 1 + 1 }}", {});
  });

  test("ha_notify calls notify service", async () => {
    const client = makeClient();
    const tools = createTools({ client, config: makeConfig() });
    await tools.ha_notify({ target: "mobile_app_phone", message: "hello" });
    expect(client.callService).toHaveBeenCalledWith("notify", "mobile_app_phone", { message: "hello" });
  });

  test("ha_sensor_list returns only sensors", async () => {
    const client = makeClient({
      getStates: jest.fn().mockResolvedValue([
        { entity_id: "sensor.temp", state: "20", attributes: {} },
        { entity_id: "light.kitchen", state: "on", attributes: {} }
      ])
    });
    const tools = createTools({ client, config: makeConfig() });
    const out = await tools.ha_sensor_list();
    expect(out).toHaveLength(1);
    expect(out[0].entity_id).toBe("sensor.temp");
  });
});
```

### src/client.ts

```typescript
import { HAClientLike, HAEntityState, HAServiceDomain, HomeAssistantConfig, JsonMap, PluginConfig } from "./types";

export class HAClient implements HAClientLike {
  private readonly baseUrl: string;

  public constructor(private readonly config: PluginConfig) {
    this.baseUrl = config.url.replace(/\/$/, "");
  }

  public async getConfig(): Promise<HomeAssistantConfig> {
    return this.request<HomeAssistantConfig>("GET", "/api/config");
  }

  public async getStates(): Promise<HAEntityState[]> {
    return this.request<HAEntityState[]>("GET", "/api/states");
  }

  public async getState(entityId: string): Promise<HAEntityState> {
    return this.request<HAEntityState>("GET", `/api/states/${encodeURIComponent(entityId)}`);
  }

  public async getServices(): Promise<HAServiceDomain[]> {
    return this.request<HAServiceDomain[]>("GET", "/api/services");
  }

  public async callService(domain: string, service: string, serviceData: JsonMap = {}): Promise<unknown> {
    return this.request<unknown>("POST", `/api/services/${encodeURIComponent(domain)}/${encodeURIComponent(service)}`, serviceData);
  }

  public async getHistory(startTimestamp: string, entityId?: string, endTimestamp?: string): Promise<unknown> {
    const params = new URLSearchParams();
    if (entityId) {
      params.set("filter_entity_id", entityId);
    }
    if (endTimestamp) {
      params.set("end_time", endTimestamp);
    }

    const suffix = params.toString() ? `?${params.toString()}` : "";
    return this.request<unknown>("GET", `/api/history/period/${encodeURIComponent(startTimestamp)}${suffix}`);
  }

  public async getLogbook(startTimestamp: string, entityId?: string, endTimestamp?: string): Promise<unknown> {
    const params = new URLSearchParams();
    if (entityId) {
      params.set("entity", entityId);
    }
    if (endTimestamp) {
      params.set("end_time", endTimestamp);
    }

    const suffix = params.toString() ? `?${params.toString()}` : "";
    return this.request<unknown>("GET", `/api/logbook/${encodeURIComponent(startTimestamp)}${suffix}`);
  }

  public async renderTemplate(template: string, variables: JsonMap = {}): Promise<unknown> {
    return this.request<unknown>("POST", "/api/template", { template, ...variables });
  }

  public async fireEvent(eventType: string, eventData: JsonMap = {}): Promise<unknown> {
    return this.request<unknown>("POST", `/api/events/${encodeURIComponent(eventType)}`, eventData);
  }

  private async request<T>(method: string, path: string, body?: unknown): Promise<T> {
    const response = await fetch(`${this.baseUrl}${path}`, {
      method,
      headers: {
        Authorization: `Bearer ${this.config.token}`,
        "Content-Type": "application/json"
      },
      body: body === undefined ? undefined : JSON.stringify(body)
    });

    const raw = await response.text();
    if (!response.ok) {
      throw new Error(`Home Assistant HTTP ${response.status}: ${raw}`);
    }

    if (raw.length === 0) {
      return {} as T;
    }

    try {
      return JSON.parse(raw) as T;
    } catch {
      return raw as T;
    }
  }
}
```

### src/guards.ts

```typescript
import { PluginConfig } from "./types";

export const WRITE_TOOLS = new Set<string>([
  "ha_light_on",
  "ha_light_off",
  "ha_light_toggle",
  "ha_switch_on",
  "ha_switch_off",
  "ha_switch_toggle",
  "ha_climate_set_temp",
  "ha_climate_set_mode",
  "ha_climate_set_preset",
  "ha_media_play",
  "ha_media_pause",
  "ha_media_stop",
  "ha_media_volume",
  "ha_media_play_media",
  "ha_cover_open",
  "ha_cover_close",
  "ha_cover_position",
  "ha_scene_activate",
  "ha_script_run",
  "ha_automation_trigger",
  "ha_call_service",
  "ha_fire_event",
  "ha_notify"
]);

const ENTITY_ID_RE = /^[a-z0-9_]+\.[a-z0-9_]+$/;

export function assertToolAllowed(config: PluginConfig, toolName: string): void {
  if ((config.readOnly ?? false) && WRITE_TOOLS.has(toolName)) {
    throw new Error(`Tool ${toolName} is blocked because readOnly=true`);
  }
}

export function assertDomainAllowed(config: PluginConfig, domain: string): void {
  const allowed = config.allowedDomains?.map((d) => d.toLowerCase()) ?? [];
  if (allowed.length > 0 && !allowed.includes(domain.toLowerCase())) {
    throw new Error(`Domain ${domain} is blocked by allowedDomains policy`);
  }
}

export function parseEntityId(entityId: string): { domain: string; objectId: string } {
  const normalized = String(entityId ?? "").trim().toLowerCase();
  if (!ENTITY_ID_RE.test(normalized)) {
    throw new Error(`Invalid entity_id '${entityId}'. Expected format: {domain}.{object_id}`);
  }

  const [domain, objectId] = normalized.split(".");
  return { domain, objectId };
}

export function assertEntityAllowed(config: PluginConfig, entityId: string): { domain: string; objectId: string } {
  const parsed = parseEntityId(entityId);
  assertDomainAllowed(config, parsed.domain);
  return parsed;
}
```

### src/index.ts

```typescript
import pluginManifest from "../openclaw.plugin.json";
import { HAClient } from "./client";
import { createTools } from "./tools";
import { OpenClawApi, PluginConfig } from "./types";

function ensureConfig(config: Partial<PluginConfig>): PluginConfig {
  if (!config.url || !config.token) {
    throw new Error("Missing required config: url, token");
  }

  return {
    url: config.url,
    token: config.token,
    allowedDomains: config.allowedDomains ?? [],
    readOnly: config.readOnly ?? false
  };
}

const TOOL_NAMES = [
  "ha_status",
  "ha_list_entities",
  "ha_get_state",
  "ha_search_entities",
  "ha_list_services",
  "ha_light_on",
  "ha_light_off",
  "ha_light_toggle",
  "ha_light_list",
  "ha_switch_on",
  "ha_switch_off",
  "ha_switch_toggle",
  "ha_climate_set_temp",
  "ha_climate_set_mode",
  "ha_climate_set_preset",
  "ha_climate_list",
  "ha_media_play",
  "ha_media_pause",
  "ha_media_stop",
  "ha_media_volume",
  "ha_media_play_media",
  "ha_cover_open",
  "ha_cover_close",
  "ha_cover_position",
  "ha_scene_activate",
  "ha_script_run",
  "ha_automation_trigger",
  "ha_sensor_list",
  "ha_history",
  "ha_logbook",
  "ha_call_service",
  "ha_fire_event",
  "ha_render_template",
  "ha_notify"
] as const;

export default function init(api: OpenClawApi): void {
  const config = ensureConfig((api.config ?? {}) as Partial<PluginConfig>);
  const client = new HAClient(config);
  const tools = createTools({ client, config });

  const register = api.registerTool ?? api.tool;
  if (!register) {
    throw new Error("OpenClaw API does not expose registerTool/tool.");
  }

  TOOL_NAMES.forEach((name) => {
    register(name, async (input) => (tools as Record<string, (arg: unknown) => Promise<unknown>>)[name](input));
  });
}

export const manifest = pluginManifest;
export { createTools } from "./tools";
export { HAClient } from "./client";
export { assertToolAllowed, assertDomainAllowed, assertEntityAllowed, parseEntityId } from "./guards";
```

### src/tools.ts

```typescript
import { assertDomainAllowed, assertEntityAllowed, assertToolAllowed } from "./guards";
import { HAEntityState, JsonMap, PluginConfig, ToolDeps } from "./types";

function nowIsoMinusHours(hours: number): string {
  return new Date(Date.now() - hours * 60 * 60 * 1000).toISOString();
}

function requiredString(value: unknown, name: string): string {
  const v = String(value ?? "").trim();
  if (!v) {
    throw new Error(`${name} is required`);
  }
  return v;
}

function toNumber(value: unknown, name: string): number {
  const n = Number(value);
  if (!Number.isFinite(n)) {
    throw new Error(`${name} must be a valid number`);
  }
  return n;
}

function filteredEntities(states: HAEntityState[], config: PluginConfig): HAEntityState[] {
  const allowed = config.allowedDomains?.map((d) => d.toLowerCase()) ?? [];
  if (allowed.length === 0) {
    return states;
  }

  return states.filter((s) => {
    const domain = s.entity_id.split(".")[0]?.toLowerCase();
    return domain ? allowed.includes(domain) : false;
  });
}

function entityData(entityId: string): JsonMap {
  const parsed = assertEntityAllowed({ url: "", token: "" }, entityId);
  return { entity_id: `${parsed.domain}.${parsed.objectId}` };
}

export function createTools({ client, config }: ToolDeps) {
  return {
    ha_status: async () => client.getConfig(),

    ha_list_entities: async (input?: { domain?: string; area?: string; state?: string }) => {
      const states = filteredEntities(await client.getStates(), config);
      if (input?.domain) {
        const domain = input.domain.trim().toLowerCase();
        assertDomainAllowed(config, domain);
        return states.filter((s) => s.entity_id.startsWith(`${domain}.`));
      }

      return states.filter((s) => {
        if (input?.state && s.state !== input.state) return false;
        if (input?.area) {
          const areaId = String(s.attributes?.area_id ?? "");
          if (areaId !== input.area) return false;
        }
        return true;
      });
    },

    ha_get_state: async (input: { entity_id: string }) => {
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      assertDomainAllowed(config, domain);
      return client.getState(input.entity_id);
    },

    ha_search_entities: async (input: { pattern: string }) => {
      const pattern = requiredString(input?.pattern, "pattern").toLowerCase();
      const states = filteredEntities(await client.getStates(), config);
      return states.filter((s) => {
        const name = String(s.attributes?.friendly_name ?? "").toLowerCase();
        return s.entity_id.toLowerCase().includes(pattern) || name.includes(pattern);
      });
    },

    ha_list_services: async () => {
      const services = await client.getServices();
      const allowed = config.allowedDomains?.map((d) => d.toLowerCase()) ?? [];
      if (allowed.length === 0) return services;
      return services.filter((s) => allowed.includes(s.domain.toLowerCase()));
    },

    ha_light_on: async (input: { entity_id: string; brightness?: number; color_temp?: number; rgb_color?: [number, number, number]; transition?: number }) => {
      assertToolAllowed(config, "ha_light_on");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "light") throw new Error("entity_id must be in light domain");
      return client.callService("light", "turn_on", {
        ...entityData(input.entity_id),
        ...(input.brightness !== undefined ? { brightness: toNumber(input.brightness, "brightness") } : {}),
        ...(input.color_temp !== undefined ? { color_temp: toNumber(input.color_temp, "color_temp") } : {}),
        ...(input.rgb_color !== undefined ? { rgb_color: input.rgb_color } : {}),
        ...(input.transition !== undefined ? { transition: toNumber(input.transition, "transition") } : {})
      });
    },

    ha_light_off: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_light_off");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "light") throw new Error("entity_id must be in light domain");
      return client.callService("light", "turn_off", entityData(input.entity_id));
    },

    ha_light_toggle: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_light_toggle");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "light") throw new Error("entity_id must be in light domain");
      return client.callService("light", "toggle", entityData(input.entity_id));
    },

    ha_light_list: async () => {
      assertDomainAllowed(config, "light");
      const states = await client.getStates();
      return states
        .filter((s) => s.entity_id.startsWith("light."))
        .map((s) => ({
          entity_id: s.entity_id,
          state: s.state,
          friendly_name: s.attributes?.friendly_name,
          brightness: s.attributes?.brightness,
          color_temp: s.attributes?.color_temp,
          rgb_color: s.attributes?.rgb_color
        }));
    },

    ha_switch_on: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_switch_on");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "switch") throw new Error("entity_id must be in switch domain");
      return client.callService("switch", "turn_on", entityData(input.entity_id));
    },
    ha_switch_off: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_switch_off");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "switch") throw new Error("entity_id must be in switch domain");
      return client.callService("switch", "turn_off", entityData(input.entity_id));
    },
    ha_switch_toggle: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_switch_toggle");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "switch") throw new Error("entity_id must be in switch domain");
      return client.callService("switch", "toggle", entityData(input.entity_id));
    },

    ha_climate_set_temp: async (input: { entity_id: string; temperature: number }) => {
      assertToolAllowed(config, "ha_climate_set_temp");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "climate") throw new Error("entity_id must be in climate domain");
      return client.callService("climate", "set_temperature", { ...entityData(input.entity_id), temperature: toNumber(input.temperature, "temperature") });
    },
    ha_climate_set_mode: async (input: { entity_id: string; hvac_mode: string }) => {
      assertToolAllowed(config, "ha_climate_set_mode");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "climate") throw new Error("entity_id must be in climate domain");
      return client.callService("climate", "set_hvac_mode", { ...entityData(input.entity_id), hvac_mode: requiredString(input.hvac_mode, "hvac_mode") });
    },
    ha_climate_set_preset: async (input: { entity_id: string; preset_mode: string }) => {
      assertToolAllowed(config, "ha_climate_set_preset");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "climate") throw new Error("entity_id must be in climate domain");
      return client.callService("climate", "set_preset_mode", { ...entityData(input.entity_id), preset_mode: requiredString(input.preset_mode, "preset_mode") });
    },
    ha_climate_list: async () => {
      assertDomainAllowed(config, "climate");
      return (await client.getStates()).filter((s) => s.entity_id.startsWith("climate."));
    },

    ha_media_play: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_media_play");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "media_player") throw new Error("entity_id must be in media_player domain");
      return client.callService("media_player", "media_play", entityData(input.entity_id));
    },
    ha_media_pause: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_media_pause");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "media_player") throw new Error("entity_id must be in media_player domain");
      return client.callService("media_player", "media_pause", entityData(input.entity_id));
    },
    ha_media_stop: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_media_stop");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "media_player") throw new Error("entity_id must be in media_player domain");
      return client.callService("media_player", "media_stop", entityData(input.entity_id));
    },
    ha_media_volume: async (input: { entity_id: string; volume_level: number }) => {
      assertToolAllowed(config, "ha_media_volume");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "media_player") throw new Error("entity_id must be in media_player domain");
      const volume = toNumber(input.volume_level, "volume_level");
      if (volume < 0 || volume > 1) throw new Error("volume_level must be between 0.0 and 1.0");
      return client.callService("media_player", "volume_set", { ...entityData(input.entity_id), volume_level: volume });
    },
    ha_media_play_media: async (input: { entity_id: string; content_id: string; content_type: string }) => {
      assertToolAllowed(config, "ha_media_play_media");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "media_player") throw new Error("entity_id must be in media_player domain");
      return client.callService("media_player", "play_media", {
        ...entityData(input.entity_id),
        media_content_id: requiredString(input.content_id, "content_id"),
        media_content_type: requiredString(input.content_type, "content_type")
      });
    },

    ha_cover_open: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_cover_open");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "cover") throw new Error("entity_id must be in cover domain");
      return client.callService("cover", "open_cover", entityData(input.entity_id));
    },
    ha_cover_close: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_cover_close");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "cover") throw new Error("entity_id must be in cover domain");
      return client.callService("cover", "close_cover", entityData(input.entity_id));
    },
    ha_cover_position: async (input: { entity_id: string; position: number }) => {
      assertToolAllowed(config, "ha_cover_position");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "cover") throw new Error("entity_id must be in cover domain");
      const position = toNumber(input.position, "position");
      if (position < 0 || position > 100) throw new Error("position must be between 0 and 100");
      return client.callService("cover", "set_cover_position", { ...entityData(input.entity_id), position });
    },

    ha_scene_activate: async (input: { entity_id: string }) => {
      assertToolAllowed(config, "ha_scene_activate");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "scene") throw new Error("entity_id must be in scene domain");
      return client.callService("scene", "turn_on", entityData(input.entity_id));
    },
    ha_script_run: async (input: { entity_id: string; variables?: JsonMap }) => {
      assertToolAllowed(config, "ha_script_run");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "script") throw new Error("entity_id must be in script domain");
      return client.callService("script", "turn_on", { ...entityData(input.entity_id), variables: input.variables ?? {} });
    },
    ha_automation_trigger: async (input: { entity_id: string; skip_condition?: boolean }) => {
      assertToolAllowed(config, "ha_automation_trigger");
      const { domain } = assertEntityAllowed(config, requiredString(input?.entity_id, "entity_id"));
      if (domain !== "automation") throw new Error("entity_id must be in automation domain");
      return client.callService("automation", "trigger", {
        ...entityData(input.entity_id),
        ...(input.skip_condition !== undefined ? { skip_condition: Boolean(input.skip_condition) } : {})
      });
    },

    ha_sensor_list: async () => {
      assertDomainAllowed(config, "sensor");
      return (await client.getStates()).filter((s) => s.entity_id.startsWith("sensor."));
    },
    ha_history: async (input?: { entity_id?: string; start?: string; end?: string }) => {
      const start = input?.start ?? nowIsoMinusHours(24);
      if (input?.entity_id) {
        assertEntityAllowed(config, input.entity_id);
      }
      return client.getHistory(start, input?.entity_id, input?.end);
    },
    ha_logbook: async (input?: { entity_id?: string; start?: string; end?: string }) => {
      const start = input?.start ?? nowIsoMinusHours(24);
      if (input?.entity_id) {
        assertEntityAllowed(config, input.entity_id);
      }
      return client.getLogbook(start, input?.entity_id, input?.end);
    },

    ha_call_service: async (input: { domain: string; service: string; service_data?: JsonMap }) => {
      assertToolAllowed(config, "ha_call_service");
      const domain = requiredString(input?.domain, "domain").toLowerCase();
      assertDomainAllowed(config, domain);
      const service = requiredString(input?.service, "service").toLowerCase();
      return client.callService(domain, service, input?.service_data ?? {});
    },
    ha_fire_event: async (input: { event_type: string; event_data?: JsonMap }) => {
      assertToolAllowed(config, "ha_fire_event");
      return client.fireEvent(requiredString(input?.event_type, "event_type"), input?.event_data ?? {});
    },
    ha_render_template: async (input: { template: string; variables?: JsonMap }) => {
      return client.renderTemplate(requiredString(input?.template, "template"), input?.variables ?? {});
    },

    ha_notify: async (input: { target: string; message: string; title?: string; data?: JsonMap }) => {
      assertToolAllowed(config, "ha_notify");
      assertDomainAllowed(config, "notify");
      const target = requiredString(input?.target, "target");
      return client.callService("notify", target, {
        message: requiredString(input?.message, "message"),
        ...(input.title ? { title: input.title } : {}),
        ...(input.data ? { data: input.data } : {})
      });
    }
  };
}
```

### src/types.ts

```typescript
export interface PluginConfig {
  url: string;
  token: string;
  allowedDomains?: string[];
  readOnly?: boolean;
}

export interface HomeAssistantConfig {
  latitude: number;
  longitude: number;
  elevation: number;
  unit_system: Record<string, unknown>;
  location_name: string;
  time_zone: string;
  components: string[];
  version: string;
  [key: string]: unknown;
}

export interface HAEntityState {
  entity_id: string;
  state: string;
  attributes: Record<string, unknown>;
  last_changed?: string;
  last_updated?: string;
  context?: Record<string, unknown>;
}

export interface HAServiceField {
  name: string;
  description?: string;
  example?: unknown;
  required?: boolean;
  selector?: Record<string, unknown>;
}

export interface HAService {
  name: string;
  description?: string;
  target?: Record<string, unknown>;
  fields?: Record<string, HAServiceField>;
}

export interface HAServiceDomain {
  domain: string;
  services: Record<string, HAService>;
}

export interface ToolDeps {
  client: HAClientLike;
  config: PluginConfig;
}

export type JsonMap = Record<string, unknown>;

export interface OpenClawApi {
  config?: unknown;
  registerTool?: (name: string, handler: (input: unknown) => Promise<unknown>) => void;
  tool?: (name: string, handler: (input: unknown) => Promise<unknown>) => void;
}

export interface HAClientLike {
  getConfig(): Promise<HomeAssistantConfig>;
  getStates(): Promise<HAEntityState[]>;
  getState(entityId: string): Promise<HAEntityState>;
  getServices(): Promise<HAServiceDomain[]>;
  callService(domain: string, service: string, serviceData?: JsonMap): Promise<unknown>;
  getHistory(startTimestamp: string, entityId?: string, endTimestamp?: string): Promise<unknown>;
  getLogbook(startTimestamp: string, entityId?: string, endTimestamp?: string): Promise<unknown>;
  renderTemplate(template: string, variables?: JsonMap): Promise<unknown>;
  fireEvent(eventType: string, eventData?: JsonMap): Promise<unknown>;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "declaration": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

