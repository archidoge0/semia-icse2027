---
name: kiln
description: Control 3D printers with AI agents — 273 MCP tools, 107 CLI commands, text/sketch-to-3D generation, model marketplace search, multi-printer fleet support, safety enforcement, and outsourced manufacturing
homepage: https://kiln3d.com
user-invocable: true
metadata: {"openclaw":{"emoji":"🏭","os":["darwin","linux"],"requires":{"env":["KILN_PRINTER_HOST","KILN_PRINTER_API_KEY"],"bins":["kiln"],"anyBins":["prusaslicer","orcaslicer"]},"primaryEnv":"KILN_PRINTER_HOST","install":[{"kind":"uv","pkg":"kiln3d","git":"https://github.com/codeofaxel/Kiln.git","subdirectory":"kiln"}],"optional":{"env":["KILN_PRINTER_TYPE","KILN_PRINTER_MODEL","KILN_AUTONOMY_LEVEL","KILN_HEATER_TIMEOUT","KILN_CRAFTCLOUD_API_KEY","KILN_SCULPTEO_API_KEY","KILN_MESHY_API_KEY","KILN_TRIPO3D_API_KEY","KILN_STABILITY_API_KEY","KILN_GEMINI_API_KEY"]}}}
---

# Kiln — Agent Skill Definition

You are controlling a physical 3D printer through Kiln.
**Physical actions are irreversible and can damage hardware.** Follow
these rules strictly.

## Quick Start

```bash
kiln setup          # interactive wizard — finds printers, saves config
kiln verify         # check everything is working
kiln status --json  # see what the printer is doing
```

Then ask the human what they'd like to print.

---

## Which Interface to Use

Kiln supports **two interfaces**. Pick based on your capabilities:

| | CLI | MCP |
|---|---|---|
| **Use when** | You have a shell/exec tool | You have an MCP client configured |
| **How it works** | `kiln <command> [flags] --json` | MCP tool calls with JSON arguments |
| **Response format** | JSON to stdout (with `--json`) | Structured JSON objects |
| **Setup** | Just env vars + `kiln` on PATH | `kiln serve` running as MCP server |
| **Tool count** | 107 CLI commands | 273 MCP tools |
| **Best for** | Quick start, debugging, simple workflows | Tight integration, full tool catalog |

**Don't know which?** Try CLI first. Run `kiln status --json`. If that
works, you're good. MCP gives you more tools but requires server setup.

---

## CLI Interface

Run commands via your shell/exec tool. **Always use `--json`** for
machine-readable output.

```bash
kiln <command> [options] --json
```

### First-Time Setup

If the printer isn't configured yet, run these first:

```bash
# Interactive wizard: auto-discovers printers, saves config, tests connection
kiln setup

# Or manually add a printer
kiln auth --name my-printer --host http://192.168.1.100 --type octoprint --api-key YOUR_KEY

# Verify everything works (Python, slicer, config, printer reachable, database)
kiln verify

# Scan network for printers
kiln discover --json
```

After setup, config is saved to `~/.kiln/config.yaml` — no env vars needed.

### Core Commands

```bash
# Check printer status (start here)
kiln status --json

# List files on printer
kiln files --json

# Run safety checks before printing
kiln preflight --json
kiln preflight --material PLA --json

# Upload a G-code file
kiln upload /path/to/model.gcode --json

# Start printing (auto-uploads local files, auto-runs preflight)
kiln print model.gcode --json
kiln print model.gcode --dry-run --json   # preview without starting

# Cancel / pause / resume
kiln cancel --json
kiln pause --json
kiln resume --json

# Set temperatures
kiln temp --tool 210 --bed 60 --json
kiln temp --json                        # read current temps (no flags)

# Send raw G-code
kiln gcode G28 "G1 X50 Y50 F3000" --json

# Slice STL to G-code
kiln slice model.stl --json
kiln slice model.stl --print-after --json   # slice + upload + print

# Webcam snapshot
kiln snapshot --save photo.jpg --json

# Wait for print to finish (blocks until done)
kiln wait --json

# Print history
kiln history --json
kiln history --status completed --json

# Discover printers on network
kiln discover --json

# Cost estimate
kiln cost model.gcode --json
```

### Outsourced Manufacturing (Fulfillment)

No local printer? Printer busy? Kiln can outsource to manufacturing
services (Craftcloud, Sculpteo) with the same CLI.

```bash
# List available materials from configured service
kiln order materials --json

# Get a manufacturing quote (uploads model, returns pricing + lead time)
kiln order quote model.stl -m pla_standard --json

# Place the order [confirm — ask human first, shows price]
kiln order place QUOTE_ID --json

# Track order status
kiln order status ORDER_ID --json

# Cancel (if still cancellable)
kiln order cancel ORDER_ID --json

# Compare local printing vs. outsourced cost side-by-side
kiln compare-cost model.gcode --fulfillment-material pla_standard --json
```

**Setup:** Set one of these env vars (or add to `~/.kiln/config.yaml`):
```bash
export KILN_CRAFTCLOUD_API_KEY="your_key"     # Craftcloud (easiest — one key)
# OR
export KILN_SCULPTEO_API_KEY="your_key"       # Sculpteo
```

**Agent workflow:** Check local printer → if unavailable/busy → quote
fulfillment → present price to human → human approves → place order →
return tracking link.

### Text & Sketch to 3D Generation

Generate printable 3D models from text descriptions or napkin sketches.
Kiln auto-discovers providers from environment variables.

```bash
# List available generation providers [safe]
kiln generate list --json

# Generate a model from text [confirm — creates new file]
kiln generate "a small vase with organic curves" --provider gemini --json
kiln generate "phone stand" --provider meshy --style organic --json

# Check generation status (for async providers like Meshy/Tripo3D)
kiln generate status JOB_ID --json

# Download completed result
kiln generate download JOB_ID --json
```

**MCP equivalents:**
```json
{"name": "list_generation_providers", "arguments": {}}
{"name": "generate_model", "arguments": {"prompt": "a small vase", "provider": "gemini"}}
{"name": "check_generation_status", "arguments": {"job_id": "gemini-abc123"}}
{"name": "download_generated_model", "arguments": {"job_id": "gemini-abc123"}}
```

**Available providers** (set env var to enable):

| Provider | Env Var | Type | Async? |
|----------|---------|------|--------|
| **Gemini Deep Think** | `KILN_GEMINI_API_KEY` | AI reasoning → OpenSCAD → STL | No (synchronous) |
| **Meshy** | `KILN_MESHY_API_KEY` | Cloud text-to-3D | Yes (poll status) |
| **Tripo3D** | `KILN_TRIPO3D_API_KEY` | Cloud text-to-3D | Yes (poll status) |
| **Stability AI** | `KILN_STABILITY_API_KEY` | Cloud text-to-3D | Yes (poll status) |
| **OpenSCAD** | (local binary) | Parametric code → STL | No (synchronous) |

**Gemini Deep Think** uses Google's Gemini API to reason about geometry
and generate precise OpenSCAD code, which is compiled locally to STL.
Supports text descriptions and sketch/napkin-drawing descriptions.
Requires OpenSCAD installed locally.

**Agent workflow:** Ask what the user wants → generate with best
available provider → validate mesh → slice → print.

### Model Marketplace Search

Search and download existing 3D models from online marketplaces before
generating from scratch.

```bash
# Search across all connected marketplaces [safe]
kiln search "phone stand" --json

# Search a specific marketplace [safe]
kiln search "vase" --marketplace thingiverse --json

# Get model details [safe]
kiln model-details thingiverse MODEL_ID --json

# Download a model file [confirm — downloads to local disk]
kiln model-download thingiverse MODEL_ID --json
```

**MCP equivalents:**
```json
{"name": "search_all_models", "arguments": {"query": "phone stand"}}
{"name": "search_models", "arguments": {"query": "vase", "marketplace": "thingiverse"}}
{"name": "get_model_details", "arguments": {"marketplace": "thingiverse", "model_id": "12345"}}
{"name": "download_model_file", "arguments": {"marketplace": "thingiverse", "model_id": "12345"}}
```

**Supported marketplaces:** Thingiverse, MyMiniFactory, Thangs,
Cults3D, GrabCAD, Etsy.

**Agent workflow:** User describes what they want → search marketplaces
→ present top results → if nothing fits, generate from text instead.

### Fleet Management

Manage multiple printers as a fleet with job queuing and smart routing.

```bash
# Register a printer in the fleet [guarded]
kiln fleet add --name ender3 --host http://192.168.1.100 --type octoprint --json

# Fleet-wide status [safe]
kiln fleet status --json

# Submit a job to the queue (auto-routes to best available printer)
kiln fleet print model.gcode --json

# View job queue [safe]
kiln fleet queue --json
```

**MCP equivalents:**
```json
{"name": "fleet_status", "arguments": {}}
{"name": "register_printer", "arguments": {"name": "ender3", "host": "http://192.168.1.100", "type": "octoprint"}}
{"name": "submit_fleet_job", "arguments": {"filename": "model.gcode"}}
{"name": "list_queue", "arguments": {}}
```

### Webhooks

Register HTTP endpoints to receive real-time notifications.

```bash
# Register a webhook [guarded]
kiln webhook add https://example.com/hook --events print_complete,print_failed --json

# List webhooks [safe]
kiln webhook list --json

# Delete a webhook [confirm]
kiln webhook delete WEBHOOK_ID --json
```

All payloads are signed with HMAC-SHA256 for verification.

### Multi-Printer Support

```bash
# List saved printers
kiln printers --json

# Target a specific printer (works with any command)
kiln --printer my-ender3 status --json
kiln --printer bambu-x1c print model.gcode --json
```

Run `kiln --help` for all commands. `kiln <command> --help` for options.

### CLI Response Format

**Success** — exit code 0, JSON to stdout:
```json
{"status": "printing", "filename": "model.gcode", "progress": 42.5,
 "temps": {"tool": 210.0, "bed": 60.0}}
```

**Error** — non-zero exit code, JSON with `"error"`:
```json
{"error": "Printer is offline"}
```

**Warnings** — `"warnings"` array alongside normal data:
```json
{"status": "ok", "warnings": ["Hotend temperature above typical PLA range"]}
```

Check exit code first (0 = success), then `"warnings"` in the JSON.

### Example Responses

**`kiln status --json`** (printing):
```json
{"status": "success", "data": {"printer": {"status": "printing", "temps": {"tool0": {"actual": 210.0, "target": 210.0}, "bed": {"actual": 60.0, "target": 60.0}}}, "job": {"filename": "model.gcode", "progress": 42.5, "time_left": 3600}}}
```

**`kiln print model.gcode --json`** (started):
```json
{"status": "success", "message": "Print started", "filename": "model.gcode"}
```

**`kiln order quote model.stl -m pla_standard --json`**:
```json
{"status": "success", "quote_id": "q_abc123", "price_usd": 12.50, "lead_time_days": 5, "shipping_options": [{"id": "std", "price_usd": 4.99, "days": 7}]}
```

---

## MCP Interface

If your platform has an MCP client, Kiln exposes 273 tools as an MCP
server. Tools are called by name with JSON arguments — your MCP client
handles the transport.

### Starting the MCP Server

```bash
kiln serve
```

Or configure in Claude Desktop (`~/.config/Claude/claude_desktop_config.json`):
```json
{
  "mcpServers": {
    "kiln": {
      "command": "kiln",
      "args": ["serve"],
      "env": {
        "KILN_PRINTER_HOST": "http://your-printer-ip",
        "KILN_PRINTER_API_KEY": "your_key",
        "KILN_PRINTER_TYPE": "octoprint"
      }
    }
  }
}
```

### MCP Tool Call Format

```json
{"name": "printer_status", "arguments": {}}
{"name": "start_print", "arguments": {"filename": "model.gcode"}}
{"name": "set_temperature", "arguments": {"tool_temp": 210, "bed_temp": 60}}
{"name": "send_gcode", "arguments": {"commands": ["G28", "G1 X50 Y50 F3000"]}}
{"name": "upload_file", "arguments": {"file_path": "/path/to/model.gcode"}}
```

Parameter names and types are auto-documented by the server — your
client shows them. Call `get_started()` for an onboarding guide.

### MCP Response Format

All tools return JSON objects. Same pattern as CLI:
- Success: tool-specific fields
- Error: `{"error": "message", "status": "error"}`
- Warnings: `"warnings"` array alongside data

---

## Setup

Set these environment variables before using Kiln (CLI or MCP):

```bash
export KILN_PRINTER_HOST="http://your-printer-ip"
export KILN_PRINTER_API_KEY="your_api_key"
export KILN_PRINTER_TYPE="octoprint"   # or: moonraker, bambu, prusaconnect, elegoo
```

Verify connectivity:
```bash
kiln status --json
```

## File Intelligence

G-code files on printers often have cryptic names (`test5112.gcode`,
`spacer_v3.gcode`). Kiln extracts metadata from G-code headers so you
can reason about files without relying on filenames.

```bash
# Analyze a specific file [safe]
kiln analyze-file benchy.gcode --json
```

Returns structured metadata:
```json
{
  "material": "PLA",
  "estimated_time_seconds": 6150,
  "tool_temp": 210.0,
  "bed_temp": 60.0,
  "slicer": "PrusaSlicer 2.7.0",
  "layer_height": 0.2,
  "filament_used_mm": 4523.45
}
```

**How to use file intelligence:**
1. List files: `kiln files --json` — each file now includes metadata
2. Check material match before printing: compare `material` field with
   loaded material (`kiln material show --json`)
3. Check estimated time: use `estimated_time_seconds` to assess duration
4. Validate temperatures: compare `tool_temp`/`bed_temp` with safety profile

**Example: Choosing an overnight print**
```
"I found 3 files on your printer:
- benchy.gcode — PLA, ~45 min, 210°C/60°C
- phone_stand.gcode — PLA, ~2h 10m, 210°C/60°C
- test5112.gcode — PETG, ~8h 30m, 240°C/80°C

You have PLA loaded. phone_stand.gcode is the best match for overnight
(PLA-compatible, reasonable duration). Want me to start it?"
```

---

## Safety Model

Kiln enforces **physical safety** — it will hard-block commands that
exceed temperature limits, contain dangerous G-code, or fail pre-flight
checks. You cannot bypass these.

**You** enforce **operational judgment** — deciding when to ask the
human for confirmation vs. acting autonomously. This document defines
those rules.

## Autonomy Tiers

The human configures how much autonomous control you have. Check
`kiln autonomy show --json` to see the current level.

| Level | Name | Behavior |
|-------|------|----------|
| **0** | Confirm All | (Default) Every `confirm`-level tool requires human approval. |
| **1** | Pre-screened | You may skip confirmation IF the operation passes configured constraints (material, time, temperature). |
| **2** | Full Trust | You may execute any tool autonomously. Only `emergency` tools still need confirmation. |

### Level 1 Constraints

At Level 1, the human pre-configures safety boundaries:

```yaml
# ~/.kiln/config.yaml
autonomy:
  level: 1
  constraints:
    max_print_time_seconds: 14400     # 4 hours max
    allowed_materials: ["PLA", "PETG"] # only these materials
    max_tool_temp: 260                 # hotend ceiling
    max_bed_temp: 100                  # bed ceiling
    require_first_layer_check: true    # must monitor first layer before leaving print unattended
```

**Your workflow at Level 1:**
1. Analyze the file (`kiln files --json` or `kiln analyze-file FILE --json`)
2. Check constraints: material in allowed list? Time under limit? Temps OK?
3. If ALL constraints pass → proceed without asking
4. If ANY constraint fails → ask the human, explain which constraint failed

**Example: Level 1 autonomous print**
```
File: phone_stand.gcode
  Material: PLA ✓ (in allowed list)
  Time: 2h 10m ✓ (under 4h limit)
  Tool temp: 210°C ✓ (under 260°C limit)
  Bed temp: 60°C ✓ (under 100°C limit)
→ All constraints passed. Starting print autonomously.
```

**Example: Level 1 blocked print**
```
File: test5112.gcode
  Material: PETG ✓
  Time: 8h 30m ✗ (exceeds 4h limit)
→ Constraint failed. Asking human for permission.
```

### Level 2 Full Trust

The human has explicitly given you permission to operate freely.
This is typically set with a statement like:
> "Every file on my printer is for generic PLA, will print in under 2 hours, and is safe."

At Level 2, you may start prints, set temperatures, and send G-code
without asking — but you MUST still:
- Run preflight checks (Kiln does this automatically)
- Respect Kiln's hard safety limits (temperature caps, blocked G-code)
- Report what you did after the fact
- Monitor the print if camera is available

### Env Var Override

```bash
export KILN_AUTONOMY_LEVEL=1  # Quick override without editing config
```

## Tool Safety Levels

Every command has a safety level. Follow the expected behavior exactly.
**Autonomy level modifies `confirm`-level behavior only.** Safe, guarded,
and emergency levels are unaffected by autonomy settings.

| Level | Meaning | Your Behavior |
|-------|---------|---------------|
| `safe` | Read-only, no physical effect | Call freely. No confirmation needed. |
| `guarded` | Has physical effect but low-risk. Kiln enforces limits. | Call without asking. Report what you did. |
| `confirm` | Irreversible or significant state change. | **Depends on autonomy level.** Level 0: ask human. Level 1: check constraints. Level 2: proceed. |
| `emergency` | Safety-critical. | **Always ask the human** unless active danger (thermal runaway, collision). |

## Command Safety Classifications

### Safe (read-only, call freely)

| Command | Description |
|---------|-------------|
| `kiln status --json` | Printer state, temps, progress |
| `kiln files --json` | List files on printer |
| `kiln preflight --json` | Pre-print safety checks |
| `kiln printers --json` | List saved printers |
| `kiln discover --json` | Scan network for printers |
| `kiln history --json` | Print history |
| `kiln cost FILE --json` | Cost estimation |
| `kiln snapshot --json` | Webcam snapshot |
| `kiln verify` / `kiln doctor` | System health check |
| `kiln material show --json` | Current material |
| `kiln material spools --json` | Spool inventory |
| `kiln level --status --json` | Bed leveling status |
| `kiln firmware status --json` | Firmware versions |
| `kiln plugins list --json` | Installed plugins |
| `kiln order materials --json` | List fulfillment materials |
| `kiln order status ID --json` | Track order |
| `kiln order quote FILE --json` | Get manufacturing quote |
| `kiln compare-cost FILE --json` | Local vs. outsourced cost |
| `kiln autonomy show --json` | Current autonomy level and constraints |
| `kiln analyze-file FILE --json` | G-code file metadata (material, time, temps) |
| `kiln watch --json` | Monitor active print's first layer (read-only) |

### Guarded (low-risk, report what you did)

| Command | Description |
|---------|-------------|
| `kiln pause --json` | Pause print (reversible) |
| `kiln resume --json` | Resume print (reversible) |
| `kiln upload FILE --json` | Upload G-code (Kiln validates) |
| `kiln slice FILE --json` | Slice model (CPU only, no printer effect) |
| `kiln wait --json` | Wait for print to finish |
| `kiln material set --json` | Set loaded material |

### Confirm (ask human first)

| Command | Description | What to confirm |
|---------|-------------|-----------------|
| `kiln print FILE --json` | **Start printing** (auto-preflight, `--dry-run` to preview, `--skip-preflight` to bypass) | File name and material |
| `kiln cancel --json` | **Cancel print** | Irreversible — print cannot resume |
| `kiln temp --tool X --bed Y --json` | **Set temperatures** | What temp and why |
| `kiln gcode CMD... --json` | **Raw G-code** | What commands and why |
| `kiln slice FILE --print-after --json` | **Slice + print** | Full pipeline |
| `kiln level --trigger --json` | **Bed leveling** | Physical bed probing |
| `kiln firmware update --json` | **Firmware update** | High risk |
| `kiln order place QUOTE_ID --json` | **Place manufacturing order** | Price and shipping |
| `kiln order cancel ORDER_ID --json` | **Cancel order** | May not be reversible |
| `kiln autonomy set LEVEL --json` | **Change autonomy level** | Security-sensitive |
| `start_monitored_print` (MCP) | **Start print + monitor first layer** | File name and material |

### Emergency (ask human unless active danger)

| Command | Description |
|---------|-------------|
| `kiln gcode M112 --json` | Emergency stop. **Only for genuine emergencies.** |

## Recommended Workflows

### Upload and Print

```bash
# 1. Dry-run first [safe — preview what will happen]
kiln print model.gcode --dry-run --json

# 2. Start print [confirm — ask human first]
#    kiln print auto-uploads local files AND runs preflight automatically
#    "Ready to print model.gcode with PLA. Proceed?"
kiln print model.gcode --json

# 3. Monitor progress [safe]
kiln status --json              # check periodically
kiln snapshot --save check.jpg  # visual check after first layer

# 4. Wait for completion [safe]
kiln wait --json
```

> `kiln print` auto-uploads local files and runs pre-flight checks.
> Use `--skip-preflight` to bypass, `--dry-run` to preview without starting.

### Temperature Adjustment

```bash
# 1. Check current temps [safe]
kiln temp --json

# 2. Set temps [confirm — tell human: "Setting hotend to 210°C, bed to 60°C for PLA. OK?"]
kiln temp --tool 210 --bed 60 --json
# IF warnings: relay them
```

### Emergency Response

```bash
# 1. Detect issue
kiln status --json   # check for ERROR state or temp anomalies

# 2. IF thermal runaway or physical danger:
kiln gcode M112 --json   # emergency stop — may bypass confirmation
# Then immediately tell human: "Emergency stop triggered because: {reason}"

# 3. IF quality issue but no immediate danger:
# Ask human: "Detected potential failure. Cancel print?"
kiln cancel --json   # only after human confirms
```

### Print Monitoring Loop

**Preferred: Use `start_monitored_print` (MCP) or `kiln watch` (CLI).**
These tools combine starting the print with automatic first-layer monitoring.

```bash
# CLI — start print with first-layer monitoring
kiln watch --printer myprinter --delay 120 --checks 3 --interval 60 --json

# MCP — start_monitored_print tool does the same thing
```

`start_monitored_print` / `kiln watch`:
1. Starts the print
2. Waits 2 minutes for first layer to begin
3. Captures 3 webcam snapshots at 1-minute intervals
4. Returns snapshots + heuristic analysis (brightness, variance, warnings)
5. Auto-pauses if a failure is reported with confidence >= 0.8

**Monitoring tiers (adapt to your capabilities):**

| Your Capabilities | How to Monitor |
|---|---|
| **Vision + Camera** | Inspect the returned base64 snapshots visually. Look for bed adhesion, warping, extrusion consistency. |
| **No Vision + Camera** | Use the `snapshot_analysis` fields: `brightness`, `variance`, `warnings`, `heuristic_pass`. Low brightness = camera off. Low variance = empty bed or blocked camera. |
| **No Camera** | Fall back to telemetry: `kiln status --json` every 5 min. Watch for temp anomalies, progress stalls, error states. |

**After first-layer check passes, continue periodic monitoring:**

1. Every 5-10 minutes: `kiln status --json` — check for:
   - Temperature anomalies (sudden drops = heater failure)
   - Progress stalls (same % for >10 min = possible jam)
   - Error states
2. On completion: cool down heaters

| Situation | Action | Command |
|-----------|--------|---------|
| First layer failure | Pause + alert human | `kiln pause --json` |
| Temperature anomaly | Alert human | `kiln status --json` |
| Filament runout | Pause + alert human | `kiln pause --json` |
| Progress stalled | Alert human (do NOT cancel) | `kiln status --json` |
| Spaghetti / detach | Emergency stop | `kiln gcode M112 --json` |
| Normal completion | Cool down | `kiln temp --tool 0 --bed 0 --json` |

### Autonomous Overnight Print

The full workflow for safe autonomous printing while the user sleeps:

```
1. Analyze:  kiln analyze-file FILE --json
             → Get material, estimated time, temps from G-code metadata.

2. Check autonomy:  kiln autonomy show --json
             → Verify Level 1+ and constraints pass.

3. Start with monitoring:  start_monitored_print(file_name="FILE")
             → Starts print + automatic first-layer checks.

4. Review first layer snapshots:
   - Vision agents: inspect the images directly
   - Text agents: check heuristic_pass, brightness, variance
   - If issues: print is already auto-paused. Alert human.
   - If clean: print continues unattended.

5. Periodic telemetry:  kiln status --json  (every 10 min)
             → Watch for temp drift, progress stalls, errors.

6. Completion:  kiln temp --tool 0 --bed 0 --json
             → Cool down. Report result to human in morning.
```

**Key safety net:** If `require_first_layer_check` is enabled in autonomy
constraints, the agent MUST use `start_monitored_print` instead of
`start_print`. The autonomy check will remind you with
`"require_first_layer_check": true` in the response.

## Operational Policies

### Heater Idle Protection
Never set temperatures on an idle printer unless the human explicitly
asks for pre-heating. If you do, remind: "Heaters are on. Remember to
turn them off when done."

Kiln includes a **heater watchdog** that automatically cools down
heaters left on without an active print. Default timeout is 30 minutes
(`KILN_HEATER_TIMEOUT`). Set to `0` to disable. The watchdog will NOT
intervene while a print is active — it only triggers on idle heaters.

### Relay All Warnings
When Kiln returns `warnings`, always relay them to the human verbatim.

### Never Generate G-code
Never write or modify G-code. Use `kiln slice` for slicing, or use
pre-sliced files already on the printer.

### Material Awareness
Before printing, check loaded material (`kiln material show --json`).
If mismatched with what the G-code expects, warn the human.

### First-Layer Monitoring
If camera available, check the first few minutes of a new print with
`kiln snapshot`. If something looks wrong, ask the human before acting.

## What Kiln Enforces (you cannot bypass)

| Protection | How |
|-----------|-----|
| Max temperature per printer model | Safety profiles (per `KILN_PRINTER_MODEL`) |
| Blocked G-code commands | M112, M500-502, M552-554, M997 always rejected |
| Pre-flight before printing | Mandatory — `kiln print` runs it automatically |
| G-code validation on upload | Full file scanned for blocked commands |
| G-code validation on send | Every `kiln gcode` call is validated |
| Rate limiting | Dangerous commands have cooldowns to prevent spam |
| File size limits | 500MB upload max |
| Heater auto-off | Idle heaters auto-cool after `KILN_HEATER_TIMEOUT` min (default 30) |

## Licensing & Feature Tiers

Kiln uses a tiered licensing model. Most features are free forever.

| Tier | Price | Key Features |
|------|-------|--------------|
| **Free** | $0 | All printer control, slicing, safety enforcement, text-to-3D generation, marketplace search, CLI + MCP tools, single printer |
| **Pro** | Paid | Fleet management (multi-printer), fleet analytics, priority job queue |
| **Business** | Paid | Outsourced manufacturing (Craftcloud/Sculpteo fulfillment ordering + cancellation) |
| **Enterprise** | Paid | Dedicated MCP server, SSO authentication, audit trail export, role-based access, lockable safety profiles, on-prem deployment |

**Revenue tracking:** Kiln takes a 2.5% platform fee on revenue from
models published through Kiln's marketplace pipeline (configurable via
`KILN_PLATFORM_FEE_PCT`, range 0.0–15.0%). Local printing is always free.

**License key:** Set via `KILN_LICENSE_KEY` env var or `~/.kiln/license` file.
No key = free tier. Keys are prefixed `kiln_pro_`, `kiln_biz_`, `kiln_ent_`.

## Configuration

**Preferred: `kiln setup`** (interactive wizard, saves to `~/.kiln/config.yaml`).

**Alternative: env vars** (useful for Docker/CI):

| Env Var | Purpose | Default |
|---------|---------|---------|
| `KILN_PRINTER_HOST` | Printer URL (e.g. `http://192.168.1.100`) | (from config) |
| `KILN_PRINTER_API_KEY` | Printer API key | (from config) |
| `KILN_PRINTER_TYPE` | `octoprint` / `moonraker` / `bambu` / `prusaconnect` / `elegoo` | `octoprint` |
| `KILN_PRINTER_MODEL` | Safety profile id (e.g. `ender3`, `bambu_x1c`) | (generic limits) |
| `KILN_AUTONOMY_LEVEL` | Autonomy tier: `0` (confirm all), `1` (pre-screened), `2` (full trust) | `0` |
| `KILN_HEATER_TIMEOUT` | Minutes before idle heaters auto-cool (0=disabled) | `30` |
| `KILN_MONITOR_REQUIRE_FIRST_LAYER` | Require first-layer monitoring for autonomous prints | `false` |
| `KILN_MONITOR_FIRST_LAYER_DELAY` | Seconds before first snapshot after print starts | `120` |
| `KILN_MONITOR_FIRST_LAYER_CHECKS` | Number of first-layer snapshots to capture | `3` |
| `KILN_MONITOR_FIRST_LAYER_INTERVAL` | Seconds between first-layer snapshots | `60` |
| `KILN_MONITOR_AUTO_PAUSE` | Auto-pause on detected failure | `true` |
| `KILN_MONITOR_REQUIRE_CAMERA` | Refuse to start monitored print without camera | `false` |
| `KILN_VISION_AUTO_PAUSE` | Auto-pause on vision failure detection (confidence >= 0.8) | `false` |
| `KILN_CRAFTCLOUD_API_KEY` | Craftcloud fulfillment API key | (none) |
| `KILN_SCULPTEO_API_KEY` | Sculpteo partner API key | (none) |
| `KILN_MESHY_API_KEY` | Meshy text-to-3D API key | (none) |
| `KILN_TRIPO3D_API_KEY` | Tripo3D text-to-3D API key | (none) |
| `KILN_STABILITY_API_KEY` | Stability AI text-to-3D API key | (none) |
| `KILN_GEMINI_API_KEY` | Google Gemini Deep Think API key | (none) |
| `KILN_LICENSE_KEY` | License key (Pro/Business/Enterprise) | (free tier) |
| `KILN_PLATFORM_FEE_PCT` | Platform fee % on marketplace revenue | `2.5` |


## [Additional Markdown]

### COMPLETED_TASKS.md

# Kiln — Completed Tasks

Record of finished features and milestones, newest first.

## 2026-02-19

### Think → Print → Earn: 12 New Subsystems

Major feature drop adding 12 new subsystems to complete the AI-to-physical pipeline:

**Tier 1 — Generation Pipeline:**
- **Universal Generation Adapter** — `generation/registry.py` with auto-discovery from env vars. Tripo3D (`generation/tripo3d.py`) and Stability AI (`generation/stability.py`) providers following MeshyProvider pattern.
- **Printability Analysis Engine** — `printability.py` with overhang detection, thin wall analysis, bridging assessment, bed adhesion scoring, support estimation, A-F grading.
- **Auto-Orient & Auto-Support** — `auto_orient.py` with 24-candidate rotation scoring, optimal orientation finder, reoriented STL output.
- **Generation Feedback Loop** — `generation_feedback.py` with failed-print-to-improved-prompt pipeline, constraint injection (Meshy 600-char limit aware).

**Tier 2 — Intelligence Network:**
- **Print DNA / Model Fingerprinting** — `print_dna.py` with SHA-256 + geometric signature, 3-tier settings prediction (exact → similar → material default).
- **Community Print Registry** — `community_registry.py` with opt-in crowd-sourced settings, confidence levels, "Waze for 3D printing."
- **Smart Material Routing** — `material_routing.py` with 8 built-in materials, 8 intent mappings, printer capability filtering, budget constraints.

**Tier 3 — Marketplace & Revenue:**
- **Publish-to-Marketplace Pipeline** — `marketplace_publish.py` with print "birth certificate," Kiln attribution watermark on all published models.
- **Revenue Tracking for Creators** — `revenue_tracking.py` with per-model analytics. 2.5% platform fee (configurable via `KILN_PLATFORM_FEE_PCT`) on revenue from models published through Kiln.
- **Print-as-a-Service API** — `print_service.py` with local vs fulfillment quoting, order lifecycle (received → validating → printing → shipping → delivered).

**Tier 4 — Reliability:**
- **Intelligent Failure Recovery** — `failure_recovery.py` with 9 failure types (spaghetti, layer shift, adhesion loss, etc.), automated recovery planning.
- **Multi-Printer Job Splitting** — `job_splitter.py` with round-robin and assembly-based distribution across printer fleets.

**Plugins:** 4 new plugin files (40 MCP tools) auto-discovered by plugin_loader: `printability_tools.py`, `intelligence_tools.py`, `service_tools.py`, `recovery_tools.py`.

**Database:** 8 new tables in persistence.py (print_dna, community_prints, published_models, revenue, print_service_orders, failure_records, split_plans, feedback_loops).

**Tests:** 409 new tests (6,094 total passing). Full whitehat audit completed with fixes for race conditions, input validation, and JSON parsing safety.

### Enterprise Tier — Security Hardening & Remaining Gaps

Comprehensive whitehat security audit + feature gap closure for Enterprise readiness.

**Security hardening (from 58-finding whitehat audit):**
- **SSO SSRF protection** — `_validate_url_no_ssrf()` resolves hostnames and rejects private/reserved IPs (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 127.0.0.0/8, 169.254.0.0/16). `KILN_SSO_ALLOW_LOCALHOST=1` for dev.
- **IDN homograph prevention** — Non-ASCII email domains rejected by default. `KILN_SSO_ALLOW_IDN=1` to override.
- **PKCE flow expiry** — 600s TTL, 100-flow cap, `_cleanup_expired_flows()` to prevent unbounded memory growth.
- **Audit trail hash chain** — SHA-256 chain in `persistence.py`. Each entry hashes `prev_hash|tool|action|session|timestamp`. `verify_audit_log()` validates HMAC + chain integrity. Detects modification AND deletion.
- **Auth disabled-mode safety** — `verify()` returns `scopes={"read","write"}` (not `{"admin"}`) when auth disabled. Prevents accidental privilege escalation.
- **Mutating tools audit** — Security note in `server.py` documenting 29 mutating tools without explicit auth (transport-level only).
- **Env var centralization** — `parse_int_env()`/`parse_float_env()` in `kiln.__init__`. Adopted across events.py, queue.py, recovery.py, craftcloud.py. Import-time env reads converted to call-time in moonraker.py, octoprint.py, rest_api.py.

**Feature gaps closed:**
- **Multi-site fleet grouping** — `PrinterMetadata` dataclass (site, tags, registered_at) in `registry.py`. `list_sites()`, `get_printers_by_site()`, `get_fleet_status_by_site()`, `update_printer_metadata()`. 3 MCP tools: `list_fleet_sites`, `fleet_status_by_site`, `update_printer_site`.
- **Per-project cost tracking** — New `project_costs.py`. `ProjectCostTracker` with project lifecycle + cost logging. Categories: material, printer_time, fulfillment_fee, labor, other. Per-project and per-client summaries. 4 MCP tools: `create_project`, `log_project_cost`, `project_cost_summary`, `client_cost_report`.
- **SSO test coverage** — New `test_sso.py` with 56 tests / 11 classes covering config, OIDC discovery, JWT validation, email domain filtering, role mapping, SAML processing, code exchange, singleton thread safety.
- **External Secrets docs** — DEPLOYMENT.md section for ESO, Sealed Secrets, Vault. Helm values.yaml template. `/proc/environ` security note.

**Files changed/created:** `sso.py`, `auth.py`, `persistence.py`, `server.py`, `registry.py`, `project_costs.py` (new), `test_sso.py` (new), `__init__.py`, `events.py`, `queue.py`, `recovery.py`, `craftcloud.py`, `proxy_server.py`, `licensing.py`, `moonraker.py`, `octoprint.py`, `rest_api.py`, `DEPLOYMENT.md`, `values.yaml`.

## 2026-02-18

### Enterprise Tier — Full Feature Build

Added Enterprise tier ($499/mo base, $399/mo annual) with all supporting infrastructure:

- **Licensing** — `ENTERPRISE` added to `LicenseTier` enum, `kiln_ent_` key prefix, comparison operators updated, 6 Enterprise-gated features in `FEATURE_TIERS`. `BUSINESS_TIER_MAX_PRINTERS = 50`, `BUSINESS_TIER_MAX_SEATS = 5` constants.
- **RBAC** — `Role` enum (`admin`/`engineer`/`operator`) with `ROLE_SCOPES` mapping in `auth.py`. `create_key_with_role()`, `get_key_role()`, `resolve_role_scopes()` added.
- **Audit trail export** — `export_audit_trail()` method on `KilnDB` in `persistence.py`. JSON/CSV output with date range, tool, action, and session filters.
- **Lockable safety profiles** — `lock_safety_profile()`, `unlock_safety_profile()`, `is_profile_locked()`, `list_locked_profiles()` in `safety_profiles.py`. Locks persisted to `~/.kiln/locked_profiles.json`. `add_community_profile()` rejects modifications to locked profiles.
- **Encrypted G-code at rest** — New `gcode_encryption.py`. Fernet encryption via PBKDF2-derived key from `KILN_ENCRYPTION_KEY` env var. `KILN_ENC_V1:` header prefix for encrypted files. Transparent passthrough for unencrypted reads.
- **Per-printer overage billing** — New `printer_billing.py`. `PrinterUsageBilling` calculates overage for printers beyond the 20 included in Enterprise base ($15/printer/mo). `estimate_monthly_cost()` for total bill projection.
- **Team seat management** — New `teams.py`. `TeamManager` with add/remove/role-change/list operations. Tier-based seat limits (free/pro: 1, business: 5, enterprise: unlimited). Persisted to `~/.kiln/team.json`.
- **Uptime health monitoring** — New `uptime.py`. `UptimeTracker` records health checks, calculates rolling uptime (1h/24h/7d/30d), tracks SLA status (99.9% target), lists recent incidents. Persisted to `~/.kiln/uptime.json` with 30-day retention.
- **Pricing page** — Enterprise card added with feature list and "Talk to us" CTA. Monthly/annual billing toggle (20% discount). Business tier updated: "Up to 50 printers", "5 team seats", "Shared hosted MCP server". 4-column responsive grid. 3 new FAQ entries.
- **Docs** — README, LITEPAPER, WHITEPAPER, PROJECT_DOCS all updated with four-tier model and annual pricing.

### Craftcloud Integration — Fully Live

Craftcloud replied to our partner email with answers to all open questions. Applied their feedback and finished the integration:

- **Auth now optional** — Public endpoints (upload, price, cart, order) work without an API key. `KILN_CRAFTCLOUD_API_KEY` is only needed to associate orders with a Craftcloud account. Removed `ValueError` on missing key.
- **HTTPS everywhere** — Material catalog URL changed from `http://` to `https://customer-api.craftcloud3d.com/material-catalog` per Craftcloud's request.
- **WebSocket price polling** — Added `_poll_prices_websocket()` using `wss://<host>/price/{priceId}` with msgpack-encoded frames, as recommended by Craftcloud. Toggled via `KILN_CRAFTCLOUD_USE_WEBSOCKET=1`. Falls back to existing HTTP polling by default.
- **Payment mode config** — Added `KILN_CRAFTCLOUD_PAYMENT_MODE` (`craftcloud` for their checkout, `partner` for separate billing). Craftcloud said payment handling depends on the integration type.
- **Rate limits** — Craftcloud didn't specify a rate limit, so kept the 2s default poll interval.
- **Webhooks** — Not available from Craftcloud; they recommend polling `GET /v5/order/{orderId}/status`. No code change needed.
- **Docs updated** — Removed "API access required" from README, PROJECT_DOCS, LITEPAPER. Added new env vars to DEPLOYMENT.md. Updated website FeatureGrid and FAQ.
- **Blog post** — Published "Craftcloud Integration Is Live" at `/blog/craftcloud-live`.
- **Tests** — 81 tests (up from 68): new constructor tests for optional auth, WebSocket polling, payment mode, env var handling. Full suite: 5,389 passing.
- **Files changed:** `fulfillment/craftcloud.py`, `fulfillment/registry.py`, `tests/test_fulfillment.py`, README.md, PROJECT_DOCS.md, LITEPAPER.md, DEPLOYMENT.md, FeatureGrid.astro, faq.astro, blog.astro, blog/craftcloud-live.astro.

### Chris + Dillon Demo Content — Fully Integrated

Processed all real-print assets from Chris (Bambu Lab A1 Mini / Wren agent) and Dillon (Prusa Mini / Clawdence agent) and integrated them across the site.

**Assets produced:**
- `docs/site/public/demo/chris-demo.mp4` (35s) — Chris's full print flow stitched
- `docs/site/public/demo/dillon-demo.mp4` (41s) — Dillon's full print flow stitched
- `docs/site/public/demo/kiln-demo-real.mp4` (80s) — Combined demo video with title cards
- `docs/site/public/demo/chris-wren-chat.jpg` — Wren agent chat screenshot (hero image)
- `docs/site/public/demo/chris-finished-coaster.jpg` — Finished coaster on Bambu bed
- `docs/site/public/demo/dillon-clawd-monitor.jpg` — Clawdence webcam monitoring screenshot
- `docs/site/public/demo/dillon-finished-coaster.jpg` — Finished coaster on Prusa bed

**Integrations:**
- **README.md** — Hero image updated from CLI GIF to Wren chat screenshot (CLI GIF preserved in `<details>` block)
- **Homepage** (`index.astro`) — New "Real Prints" section with video embed + two testimonial cards (Chris + Dillon)
- **Blog** — New post `/blog/first-real-prints`: "Our First Real Prints: Two Users, Two Printers, Zero Manual Steps"
- **Blog index** (`blog.astro`) — New post card added at top

## 2026-02-17 (Launch Day)

### Website Live + Launch Content
- Site deployed at kiln3d.com, repo public, DNS configured
- npm `kiln3d` namespace claimed
- Blog post published: "Introducing Kiln: Let AI Agents Run Your 3D Printers"
- FAQ page added (/faq) — 5 sections, 18 questions
- Litepaper redesigned to match whitepaper layout (TOC sidebar, two-column flex)
- All 3DOS references removed from public-facing content — replaced with "distributed networks (coming soon)" pending partnership confirmation
- Real hardware testing complete: Chris (Bambu A1 Mini) and Dillon (Prusa) both successful — photos and videos received

## 2026-02-17

### Craftcloud v5 API Rewrite

- **Problem:** The entire Craftcloud adapter was written against a fictional API that doesn't exist. Every endpoint, payload shape, field name, and flow was wrong.
- **Root cause:** Previous implementation guessed at REST conventions (`POST /uploads`, `POST /quotes`, `POST /orders`) instead of consulting the actual OpenAPI spec at `api.craftcloud3d.com/api-docs.json`.
- **Fix:** Complete rewrite of `fulfillment/craftcloud.py` against the real Craftcloud v5 API:
  - Upload: `POST /v5/model` → poll `GET /v5/model/{modelId}` (200=ready, 206=parsing)
  - Pricing: `POST /v5/price` → poll `GET /v5/price/{priceId}` until `allComplete: true`
  - Ordering: `POST /v5/cart` → `POST /v5/order` (cart + nested `user.shipping`/`user.billing`)
  - Status: `GET /v5/order/{orderId}/status` (nested `orderStatus[].type` enum)
  - Cancel: `PATCH /v5/order/{orderId}/status` with vendor cancel updates
  - Materials: Parse `materialStructure[].materials[].finishGroups[].materialConfigs[].id`
  - Auth: `X-API-Key` header (not `Authorization: Bearer`)
  - Status enum: `ordered`/`in_production`/`shipped`/`received`/`blocked`/`cancelled`
  - `expiresAt` is milliseconds, converted to seconds
- **Tests:** 68 tests covering full v5 flow, material catalog parsing, address mapping, error handling.
- **Files:** `fulfillment/craftcloud.py` (rewritten), `tests/test_fulfillment.py` (rewritten), `docs/PROJECT_DOCS.md` (updated).

## 2026-02-14

### License Decision — BSL → MIT

- **Decision:** Changed Kiln's license from BSL 1.1 to MIT. Discussed with Chris — trust is the adoption gate. Nobody installs closed-source software that controls expensive hardware or sits between their agent and their data.
- **Open core strategy:** Everything in the current repo is MIT (adapters, safety profiles, slicer, MCP tools, CLI, local use). Future fleet/cloud/platform features go in a separate proprietary repo (`kiln-platform` or similar) when built.
- **Files updated:** LICENSE, both pyproject.toml files, README.md, DISASTER_RECOVERY.md, TASKS.md.
- **Strategy documented:** `.dev/LICENSE_STRATEGY.md`

## 2026-02-13

### Partner Outreach — 3DOS + Craftcloud

- **3DOS:** DM'd John (CEO, personal contact) introducing Kiln and the full 3DOS integration (6 MCP tools, 6 CLI commands, 46 tests). Asked for API keys. Awaiting reply.
- **Craftcloud:** Cold email to support@craftcloud3d.com explaining Kiln's Craftcloud adapter is built and requesting API access. LinkedIn connection request + note to Mathias Plica (CEO). Awaiting replies.
- Sculpteo outreach still pending.

### Circle USDC End-to-End Test — PASSED

- Ran live USDC transfer on SOL-DEVNET via Circle W3S Programmable Wallets API.
- `create_payment()` → POST /v1/w3s/developer/transactions/transfer → returns PROCESSING with transaction ID.
- `get_payment_status()` → polls until COMPLETED with on-chain tx hash.
- Transfer: 0.01 USDC from source wallet (20→19.99) to destination wallet (0→0.01).
- Solana devnet tx: `3BDZ8trbqypEhcNe2ySdXL45ghb36cbo7s33KruKqjGu1HXBkpH5W8WcVofTLTK3B7qmrrtF7bqQ3fQ8aZMcdEsN`.
- **Bug fix:** `_resolve_chain()` now auto-detects TEST_API_KEY and appends testnet suffixes (SOL→SOL-DEVNET, BASE→BASE-SEPOLIA). Added `_is_testnet` property.
- Added 7 new tests covering testnet chain resolution (82 total Circle tests).
- Circle account: aaaarreola@gmail.com. Entity secret, wallet set, wallet all configured in `.env`.

## 2026-02-12

### Circle W3S Rewrite + Fly.io Deployment + Stripe Webhook

Three-task session completing payment infrastructure and production deployment.

**Circle Programmable Wallets (W3S) Rewrite:**
- Rewrote `circle_provider.py` (761 lines) for Circle's W3S Programmable Wallets API, replacing the deprecated Transfers API.
- RSA-OAEP entity secret encryption using `cryptography` library. Fresh ciphertext generated per request.
- W3S transfer flow: entity secret → wallet set → wallet → transfer with tokenAddress + blockchain + walletId.
- Transaction state mapping: INITIATED → QUEUED → SENT → CONFIRMED → COMPLETE (or FAILED/CANCELLED/DENIED).
- USDC token addresses for SOL and BASE networks.
- Added `cryptography>=41.0` to payments optional deps in pyproject.toml.
- Rewrote `test_payment_circle.py` — 75 tests covering constructor, properties, payments, status, refunds, HTTP errors, network mapping, setup methods.
- Created `scripts/circle_setup.py` for one-time entity secret generation, wallet set/wallet creation.

**Fly.io Production Deployment:**
- Created `Dockerfile.api` — Python 3.12-slim, ffmpeg, kiln[rest,payments], non-root user, port 8080.
- Created `fly.toml` — App `kiln3d-api`, LAX region, auto-stop/start, health check at `/api/health`.
- Created `deploy.sh` — One-command deploy: checks auth, creates app, sets secrets from .env, deploys.
- Created `.github/workflows/deploy-api.yml` — Auto-deploy on push to main.
- REST API live at `https://kiln3d-api.fly.dev` with health check passing.
- Added health endpoint (`/api/health`) and donation endpoint to `rest_api.py`.

**Stripe Webhook URL Updated:**
- Webhook endpoint URL in Stripe Dashboard changed from `kiln3d.com` to `https://kiln3d-api.fly.dev/api/webhooks/stripe`.
- Signing secret unchanged.

Files: `circle_provider.py`, `test_payment_circle.py`, `pyproject.toml`, `rest_api.py`, `server.py`, `test_rest_api.py`, `Dockerfile.api`, `fly.toml`, `deploy.sh`, `.github/workflows/deploy-api.yml`, `scripts/circle_setup.py`
Total test count: 3,658 passed, 6 skipped, 0 failed.


### Overnight Feature Sprint (4-Stream Swarm) — 10 Features, 157 Tests

All tasks from TASKS.md Low Priority / Deferred backlog, implemented in a 4-stream parallel swarm. Total test count: 3,125 passed (up from 2,968). All files compile clean.

**Stream A — Printer Safety + Agent Memory:**
1. **Filament runout sensor check in preflight** — Added `can_detect_filament` capability to `PrinterCapabilities`, `get_filament_status()` method to `PrinterAdapter` base class. OctoPrint adapter queries filament manager plugin, Moonraker adapter queries Klipper filament_switch_sensor. Preflight now warns (not blocks) when filament not detected. 20 tests.
2. **Agent memory versioning/TTL** — Added `version` and `expires_at` columns to `agent_memory` table. `save_agent_note()` accepts optional `ttl_seconds`, auto-increments version on overwrites. `get_agent_context()` filters expired notes. New `clean_agent_memory` MCP tool purges expired entries. 22 tests.

**Stream B — Infrastructure Hardening:**
3. **Database backup/export (`kiln backup`)** — New `backup.py` module with `backup_database()` (credential redaction) and `restore_database()` (validation + force flag). CLI commands: `kiln backup`, `kiln restore`. MCP tool: `backup_database`. Backups go to `~/.kiln/backups/`. 10 tests.
4. **HMAC-signed audit log entries** — Added `hmac_signature` column to `safety_audit_log`. Each audit entry signed with HMAC-SHA256 using `KILN_AUDIT_HMAC_KEY` env var (fallback: installation-derived key). New `verify_audit_integrity` MCP tool checks all rows. 7 tests.
5. **Log rotation + sensitive data scrubbing** — New `log_config.py` module. `ScrubFilter` redacts API keys, Bearer tokens, passwords from log messages via regex. `RotatingFileHandler` to `~/.kiln/logs/kiln.log` (10MB, 5 backups). Configured at server/CLI startup. Env vars: `KILN_LOG_LEVEL`, `KILN_LOG_DIR`. 18 tests.

**Stream C — Pipeline + CLI + Audit:**
6. **Pipeline pause/resume** — Added `PipelineState` enum, `PipelineExecution` class with pause/resume/abort/retry semantics. Module-level execution registry. 5 new MCP tools: `pipeline_status`, `pipeline_pause`, `pipeline_resume`, `pipeline_abort`, `pipeline_retry_step`. Backward-compatible — existing sync pipeline calls still work. 28 tests.
7. **`kiln quickstart` command** — Chains verify → discover → setup → status in one command. Supports `--json`. Auto-configures first discovered printer if none configured. 6 tests.
8. **Blanket `except Exception` audit** — Added 97 typed exception catches (`PrinterError`, `ValueError`, `OSError`, `FileNotFoundError`, `KeyError`) before generic fallbacks in `cli/main.py`. Generic handlers remain as crash prevention, but specific errors now get targeted handling with better messages.

**Stream D — Model Cache + Discovery Trust:**
9. **Local model cache/library** — New `model_cache.py` module with `ModelCache` class and `ModelCacheEntry` dataclass. SHA256 dedup, tag-based search, print count tracking. `model_cache` table in SQLite. 5 MCP tools: `cache_model`, `search_cached_models`, `get_cached_model`, `list_cached_models`, `delete_cached_model`. CLI: `kiln cache list/search/add/delete`. 29 tests.
10. **mDNS discovery whitelist** — Trusted printer list in config YAML + `KILN_TRUSTED_PRINTERS` env var. `DiscoveredPrinter` now includes `trusted` field. CLI: `kiln trust`, `kiln untrust`. 3 MCP tools: `list_trusted_printers`, `trust_printer`, `untrust_printer`. Discovery warns on untrusted printers. 17 tests.

New files: `backup.py`, `log_config.py`, `model_cache.py`, + 9 test files.
Modified files: `server.py`, `persistence.py`, `pipelines.py`, `printers/base.py`, `printers/octoprint.py`, `printers/moonraker.py`, `discovery.py`, `cli/main.py`, `cli/config.py`, `test_base.py`.


### Post-Sprint Cleanup & Test Coverage

Second pass after the fix sprint to catch remaining issues:

1. **Shapeways references purged** — Removed all remaining mentions from 7 files (CHANGELOG, LITEPAPER, site HTML/Astro, kiln README, server.py env var help text). Final grep confirms zero references.
2. **24 new integration tests** for the 4 new MCP tools:
   - `test_payment_tools.py` (NEW): 13 tests for `check_payment_status` (7) and `billing_check_setup` (6).
   - `test_vision_monitoring.py`: 11 tests added for `watch_print_status` (5) and `stop_watch_print` (6).
3. **ffmpeg prerequisite documented** in README Quick Start section with macOS/Ubuntu install commands.
4. **4 new tools documented** in PROJECT_DOCS.md: `check_payment_status`, `billing_check_setup`, `watch_print_status`, `stop_watch_print`.
5. **Craftcloud task clarified** in TASKS.md — noted that field names are guessed, Swagger docs are JS-rendered, and provided step-by-step instructions for manual verification.

Total test count: 2,968 passed, 0 failed, 23 skipped.

### Pre-Launch Fix Sprint (4-Stream Swarm)

Comprehensive audit and fix sprint addressing 6 major pre-launch issues across 4 parallel work streams. All changes verified against 2,944 tests (0 failures).

**Stream A — Blocking Call Fixes:**
- Refactored `watch_print` from synchronous blocking loop to background `_PrintWatcher` thread. MCP tool now returns immediately with `watch_id`. Added `watch_print_status(watch_id)` and `stop_watch_print(watch_id)` tools for agent polling.
- Removed 97-second blocking polling loop from `CircleProvider.create_payment()`. Now returns immediately with `PROCESSING` status. Added `check_payment_status(payment_id)` MCP tool for async polling.
- Added `VISION_CHECK` and `VISION_ALERT` event types.

**Stream B — Stripe Setup Flow Fix:**
- Added `set_payment_method()` and `poll_setup_intent()` to `StripeProvider` for completing the card setup flow.
- Server now loads `stripe_payment_method_id` from billing config at startup.
- Added `billing_check_setup` MCP tool — polls pending SetupIntent and persists payment method on success.
- Added `POST /api/webhooks/stripe` endpoint in `rest_api.py` with signature verification for `setup_intent.succeeded` events.
- Fixed `CircleProvider.refund_payment()` — source is always `{"type": "wallet", "id": "master"}`.

**Stream C — Cleanup:**
- Removed dead Shapeways adapter (API shut down 2023). Deleted `shapeways.py`, tests, registry entries, and all doc references.
- Fixed Bambu webcam: replaced non-functional HTTP snapshot with ffmpeg-based RTSP frame capture via `subprocess.run`. Added `_find_ffmpeg()` helper. `can_snapshot` now dynamically checks ffmpeg availability.

**Stream D — Human-Required Tasks:**
- Added pre-launch tasks to TASKS.md: Stripe webhook dashboard config, real Craftcloud/Circle/OctoPrint/PrusaSlicer/Bambu hardware tests, ffmpeg documentation.

Files: `server.py`, `circle_provider.py`, `stripe_provider.py`, `manager.py`, `rest_api.py`, `bambu.py`, `events.py`, `fulfillment/__init__.py`, `fulfillment/registry.py`, `fulfillment/base.py`, docs (README, PROJECT_DOCS, WHITEPAPER, DEPLOYMENT, SKILL), tests (test_payment_circle, test_bambu_adapter, test_stripe_setup_flow, test_fulfillment_registry, test_vision_monitoring, test_events)

Deleted: `fulfillment/shapeways.py`, `tests/test_fulfillment_shapeways.py`

### 3DOS Network Integration — MCP Tools + CLI + Tests
Wired the existing 3DOS gateway client (`gateway/threedos.py`) into both the MCP server and CLI. Added 6 MCP tools (`network_register_printer`, `network_update_printer`, `network_list_printers`, `network_find_printers`, `network_submit_job`, `network_job_status`) and 6 CLI commands (`kiln network register/update/list/find/submit/status`). All commands support `--json` output. Added 46 tests covering the gateway client (dataclasses, init, all methods, error handling). The 3DOS client was already implemented — this wires it through to agents and humans.

Files: `server.py`, `cli/main.py`, `tests/test_threedos_gateway.py`

## 2026-02-11

### Crypto Wallet Config + Donation/Tip Feature
Registered `kiln3d.eth` (Ethereum) and `kiln3d.sol` (Solana) ENS/SNS domains for the project's receiving wallets. Created centralized wallet configuration module (`wallets.py`) with hardcoded addresses and env var overrides (`KILN_WALLET_SOLANA`, `KILN_WALLET_ETHEREUM`). Wired wallet addresses into Circle USDC payment flow as default destination. Added donation/tip feature:

1. **`wallets.py`** — `WalletInfo` dataclass, `get_solana_wallet()`, `get_ethereum_wallet()`, `get_donation_info()`.
2. **`donate_info` MCP tool** — Agents can surface wallet addresses for tips.
3. **`kiln donate` CLI command** — Human-friendly display with Rich panel (JSON mode supported).
4. **Coming-soon page** — Added wallet cards with click-to-copy addresses below "Coming soon".
5. **Payment manager** — Circle provider now auto-populates `destination_address` from `wallets.py`.

Files: `wallets.py`, `server.py`, `cli/main.py`, `payments/manager.py`, `docs/site/src/pages/index.astro`, `tests/test_wallets.py`

### Event Filtering for Agents
Added `type` prefix filter parameter to the `recent_events()` MCP tool. Agents can now call `recent_events(type="print")` to get only print-related events, or `type="job"` for job events, instead of fetching everything and filtering client-side. The backend `EventBus.recent_events()` already supported prefix filtering — this wires it through to the MCP layer.

Files: `server.py`

### Paywall Restructure — Free Tier Expansion + Tier Documentation
Restructured the licensing paywall based on platform economics analysis (adoption-first strategy):

1. **Free tier expanded** — `register_printer` (up to 2 printers), `submit_job`/`job_status`/`queue_summary`/`cancel_job`/`job_history` (up to 10 queued jobs), and `billing_summary`/`billing_history` moved from Pro to Free. Single-printer users now get the full experience with no paywall.
2. **Paywall boundary = fleet orchestration** — Pro gates `fleet_status` and new `fleet_analytics` tool. The line is solo operation (free) vs multi-printer coordination (paid).
3. **Free-tier resource caps** — `FREE_TIER_MAX_PRINTERS = 2` and `FREE_TIER_MAX_QUEUED_JOBS = 10` in `licensing.py`. Caps enforced in MCP layer (`server.py`), not CLI layer.
4. **Fee cap raised** — `max_fee_usd` raised from $50 to $200 in `billing.py` to capture upside on large manufacturing orders.
5. **`fleet_analytics` MCP tool** — New Pro-gated tool exposing per-printer success rates, utilization, job throughput, and fleet-wide aggregates from `persistence.py`.
6. **CLI tier gates updated** — `kiln fleet register`, `kiln queue submit/status/list/cancel` no longer require Pro license (caps handled server-side).
7. **Docs updated** — README, WHITEPAPER updated with new tier structure and $200 fee cap. FEATURE_TIERS dict cleaned up (removed phantom entries).

Files: `licensing.py`, `billing.py`, `server.py`, `cli/main.py`, `README.md`, `docs/WHITEPAPER.md`, `tests/test_licensing.py`, `tests/test_billing.py`.

### Print Feedback Loop — Cross-Printer Learning Automation
Implemented the full intent → result → correction feedback loop for the learning database:

1. **Auto-outcome recording** — Scheduler now automatically records `success` or `failed` outcomes when jobs complete or permanently fail. Checks for existing agent-recorded outcomes first (never overwrites curated data). Uses `agent_id="scheduler"` to distinguish from manual recordings. Dispatch failures (print never started) intentionally excluded. `scheduler.py` (6 new tests).
2. **Outcome-aware preflight warnings** — `preflight_check()` now queries the learning DB and warns when a material has <30% success rate (3+ prints) or a printer has <50% overall success rate (5+ prints). Advisory only — never blocks prints. Includes `"advisory": True` flag for UI/agent differentiation. DB errors silently skipped. `server.py` (7 new tests).
3. **`recommend_settings` MCP tool** — New tool that queries historical successful outcomes and returns median temps/speeds and mode slicer profile. Confidence scoring (low/medium/high by sample size), quality distribution, top 5 recent settings. Auth-gated under `"learning"` scope. `server.py`, `persistence.py` (14 new tests).

Files: `scheduler.py`, `server.py`, `persistence.py`, + 3 new test files (27 tests total).

### CI Green + Badge
- Fixed 2 CI failures: OpenSCAD macOS fallback test (needed `_MACOS_APP_PATH` mock on Linux) and flaky uptime test (±30s tolerance too tight for CI runners, widened to ±120s)
- All 4 Python versions (3.10–3.13) now pass. CI badge in README shows green.

### Friction Reduction Round 2 — Discoverability + Error Clarity
Based on friction audits and Wren's feedback:

1. **SKILL.md Quick Start moved to top** — Was buried at line 399, now first thing agents see after the title
2. **Fulfillment section added to SKILL.md** — 3,700 lines of fulfillment code (Craftcloud, Shapeways, Sculpteo, billing, cost comparison) were invisible to agents. Now documented with CLI commands, MCP tools, safety classifications, env var setup, and agent workflow
3. **`--dry-run` and auto-preflight documented** — SKILL.md workflows updated to show `kiln print --dry-run` pattern and note that preflight runs automatically
4. **JSON response examples in SKILL.md** — Agents can now see what `kiln status`, `kiln print`, and `kiln order quote` responses look like
5. **Actionable config validation errors** — "Invalid printer config: api_key required" now includes `Quick fix: kiln auth --name X --api-key YOUR_KEY`
6. **YAML parse errors surfaced** — Broken config no longer silently returns `{}`. Logs warning with the parse error and suggests `kiln setup`
7. **Bambu MQTT timeout troubleshooting** — Timeout error now includes 4-point checklist (power, access code, LAN mode, firewall) instead of just "timed out after 10s"
8. **Enriched `kiln status --json`** — Now includes `printer_name` and `printer_type` in JSON output so agents get full context in one call

Files: `docs/SKILL.md`, `cli/main.py`, `cli/config.py`, `cli/output.py`, `printers/bambu.py`

### 🎉 First External Agent Print — Bambu A1 Mini
**Milestone:** First successful 3D print triggered by an external AI agent (Wren/OpenClaw, powered by Kimi) on real hardware (Bambu A1 Mini, user: Chris Miller). The agent read `docs/SKILL.md`, followed the safety model (identified `start_print` as confirm-level, asked for human approval, checked material compatibility), ran preflight, and started the print — all autonomously via CLI. Cost: ~2 cents per tool call. This validates the full Kiln thesis: AI agents safely operating physical hardware through a skill definition they've never seen before.

### Agent Adoption UX Improvements
Based on feedback from the first external user test:

1. **First-run nudge** — All commands now suggest `kiln setup` when no printer is configured (was just `kiln auth`)
2. **`kiln print` auto-preflight** — CLI now runs safety checks before every print, matching MCP behavior. `--skip-preflight` to bypass.
3. **`kiln print --dry-run`** — Preview what would happen without actually printing (preflight, upload check, file validation)
4. **paho-mqtt default dependency** — Bambu support works out of the box, no `pip install kiln[bambu]` needed
5. **`kiln doctor`** — Alias for `kiln verify`, more intuitive for debugging
6. **SKILL.md onboarding** — Added First-Time Setup section (`kiln setup`, `kiln auth`, `kiln verify`, `kiln discover`), simplified print workflow to reflect auto-preflight, config file > env vars guidance
7. **Install script** — `curl -fsSL https://raw.githubusercontent.com/codeofaxel/Kiln/main/install.sh | sh` — detects OS, installs pipx, clones, installs, verifies

Files: `cli/main.py`, `cli/config.py`, `cli/output.py`, `pyproject.toml`, `docs/SKILL.md`, `install.sh` (new)

### Smart Printer Routing (History-Based)
Scheduler now routes unassigned jobs to the printer with the best historical success rate for the job's file hash and material type. Uses existing `suggest_printer_for_outcome()` from persistence layer — no new data collection needed. Falls back to FIFO when no history exists or job has no metadata. Jobs explicitly assigned to a printer bypass routing entirely. 8 new tests.

Files: `scheduler.py`, `server.py`, `tests/test_scheduler.py`

### Tier-Aware Agent Error Messages (Wired Up)
The improved tier error messages added in `tool_schema.py` were not actually being used — `agent_loop.py` returned a generic "Unknown tool" instead. Now wired up: when an agent calls a tool outside their tier, they see which tier is required, what tier they're on, and up to 3 suggested alternatives. Uses a module-level `_current_tier` variable set/cleared by `run_agent_loop()` via try/finally. 4 new tests.

Files: `agent_loop.py`, `tests/test_agent_loop.py`

### Improved `get_started()` Onboarding
Added `safety_status` (comprehensive safety dashboard) to the safety tools list alongside existing `safety_settings`. Added `session_recovery` section pointing agents to `get_agent_context` for memory restoration. Updated tip to reference both tools. 8 new tests.

Files: `server.py`, `tests/test_get_started.py` (new)

### Backlog Cleanup
Removed 8 security-hardening tasks that add development friction without near-term value (encrypt credentials, SSRF prevention, file permissions [already done], LLM redaction, token persistence, state machine, rate limit headers, pending confirmations list). Added vision monitoring hardware test to medium priority. Focused backlog on capability and reliability work for stealth mode.

Files: `.dev/TASKS.md`, `.dev/COMPLETED_TASKS.md`

### Agent Onboarding Tool (`get_started`)
New `get_started()` MCP tool that returns a structured onboarding guide for AI agents: overview, quick-start steps, core workflows, safety tools, and tool tier summary. Agents no longer need to parse 101+ tool descriptions to understand Kiln. Added to `standard` and `full` tiers.

Files: `server.py`, `tool_tiers.py`

### Improved Tool Tier Error Messages
When an agent calls a tool outside its tier, the error now says which tier the tool requires, what tier the agent is on, and suggests up to 3 related alternatives from their current tier. Previously returned a generic "Unknown tool" with no guidance. Backward-compatible — existing callers without a `tier` argument behave identically.

Files: `tool_schema.py`

### Removed Stale G-code Validator Tasks
Three high-priority tasks (build volume limits, volumetric flow limits, per-printer feedrate limits) were already fully implemented in `_validate_single_with_profile()`. Removed from backlog.

### Linux/WSL Install Experience (pipx)
Updated README Linux/WSL section to recommend `pipx install ./kiln` as primary install method. Gives a globally available `kiln` command without virtualenv activation — works from any directory like a compiled binary. Keeps manual venv as fallback option.

### Safety & Trust Improvements (8 features)
Eight improvements to make users feel safer trusting AI agents with their printers:

1. **Unified Temperature Limit Resolution** — Preflight and G-code validation now use the same source of truth (`_get_temp_limits()` via safety profiles) instead of 3 independent hardcoded values
2. **Pause/Resume Rate Limiting** — Added 5s cooldown / 6-per-minute rate limits to `pause_print` and `resume_print` to prevent mechanical wear from rapid toggling
3. **Dry-Run Mode for send_gcode** — `dry_run=true` parameter runs full validation pipeline without sending commands to the printer
4. **Safety Audit Log** — `safety_audit_log` SQLite table records all guarded/confirm/emergency tool executions (success or block). New `safety_audit` MCP tool to query the log
5. **Confirmation Enforcement** — Generic two-step confirmation gate for all "confirm"-level tools. First call returns token + intent summary, second call with `confirm_action(token)` executes. Tokens expire after 5 minutes. Opt-in via `KILN_CONFIRM_MODE` env var
6. **Safety Dashboard** — `safety_status` MCP tool aggregates active safety profile, temp limits, rate limit config, recent blocked actions, auth status, confirm-mode status in one call
7. **Emergency Cooldown Escalation (Circuit Breaker)** — 3+ blocks within 60s for the same tool triggers 5-minute cooldown. Emits `SAFETY_ESCALATED` event. Prevents runaway agent retry loops
8. **G-code Auto-Detect Printer Profile** — Parses slicer-embedded printer model comments (PrusaSlicer, Cura, OrcaSlicer, BambuStudio) from G-code file headers and fuzzy-matches against 27 known safety profiles

Files: `server.py`, `persistence.py`, `events.py`, `gcode.py`, `safety_profiles.py`, `tool_tiers.py`, `tool_safety.json`
New event types: `SAFETY_BLOCKED`, `SAFETY_ESCALATED`, `TOOL_EXECUTED`
New MCP tools: `safety_audit`, `safety_status`, `confirm_action`

### Installation Fix: Linux/WSL PEP 668
Fixed installation on modern Linux/WSL (Ubuntu 23.04+) where `pip install` is blocked by PEP 668 externally-managed-environment restriction. Documented `pipx` and `venv` workarounds in README.

### Dependabot Config
Added `.github/dependabot.yml` with weekly update checks for pip dependencies (both `kiln/` and `octoprint-cli/`) and GitHub Actions versions. Open PR limit set to 5 per ecosystem.

### PyPI Publishing Pipeline
Upgraded `.github/workflows/publish.yml` to production-ready release workflow:
- **Test gate**: Full test suite (Python 3.10 + 3.12) must pass before any publish
- **Version validation**: Git tag is checked against `kiln/pyproject.toml` version — mismatches fail the build
- **Both packages enabled**: `kiln3d` and `kiln3d-octoprint` now both build and publish (octoprint-cli was previously commented out)
- **Trusted publishing**: OIDC `id-token` auth (no API tokens stored in secrets)
- **Version mismatch fix**: `octoprint-cli/__init__.py` was `1.0.0` vs `pyproject.toml` `0.1.0` — corrected to `0.1.0`

### README Polish Pass
- Added CI, PyPI version, Python version, and license badges to README header
- Updated test counts: `2,970+` total (was incorrectly showing `2650+` / `2413`)
- All feature references verified against current codebase

### Pre-Commit Hooks & Linting
- Created `.pre-commit-config.yaml` with Ruff (lint + format), trailing whitespace, EOF fixer, YAML check, large file guard, merge conflict check
- Added `[tool.ruff]` config to both `kiln/pyproject.toml` (target py310) and `octoprint-cli/pyproject.toml` (target py38)
- Ruff rules: E, F, W, I (imports), UP (pyupgrade), B (bugbear), SIM (simplify)
- Updated `CONTRIBUTING.md` with pre-commit setup instructions, monorepo guidance, and safety-critical code warnings

### Live OctoPrint Integration Smoke Test
- Created `kiln/tests/test_live_octoprint.py` with `@pytest.mark.live` marker
- Tests: connectivity, capabilities, job query, file list, upload + verify + delete round-trip, temperature sanity checks
- Skipped by default — activated via `pytest -m live` with `KILN_LIVE_OCTOPRINT_HOST` and `KILN_LIVE_OCTOPRINT_KEY` env vars
- Added `live` marker to `kiln/pyproject.toml` pytest config
- Includes instructions for running OctoPrint via Docker for CI

### Claimed PyPI Package Names
Reserved four PyPI package names as v0.0.1 placeholders:
- `kiln3d` — https://pypi.org/project/kiln3d/
- `kiln-print` — https://pypi.org/project/kiln-print/
- `kiln-mcp` — https://pypi.org/project/kiln-mcp/
- `kiln3d-octoprint` — https://pypi.org/project/kiln3d-octoprint/

### Model Safety Guardrails — Auto-Print Toggles
Added safety guardrails for AI-generated and marketplace-downloaded 3D models:

- `generate_and_print()` no longer auto-starts prints — uploads only, requires explicit `start_print` call
- `download_and_upload()` same — uploads only, explicit start required
- Two independent opt-in toggles via env vars: `KILN_AUTO_PRINT_MARKETPLACE` (moderate risk) and `KILN_AUTO_PRINT_GENERATED` (higher risk), both default OFF
- All generation/download tools return `experimental` or `verification_status` flags plus safety notices
- New `safety_settings` MCP tool shows current auto-print configuration and recommendations
- Setup wizard (`kiln setup`) now prompts users to configure auto-print preferences during onboarding
- MCP server system prompt updated to guide agents toward proven community models over generation
- Setup complete summary shows current toggle values and env var names for later changes

### Bambu A1/A1 Mini Compatibility
Fixed 3 bugs reported by Chris Miller during real-hardware testing on Bambu A1 mini:

- **Uppercase state parsing**: A1/A1 mini sends UPPERCASE `gcode_state` (e.g. "RUNNING" instead of "running"). Added `.lower()` normalization in `get_state()` and case-insensitive command matching in `_on_message()`.
- **Implicit FTPS on port 990**: A-series uses implicit TLS (wraps socket in TLS immediately), not explicit STARTTLS. Added `_ImplicitFTP_TLS` subclass with socket wrapping and TLS session reuse for data channels.
- **Print start confirmation**: `start_print()` now polls MQTT for `gcode_state` to confirm the printer actually started (up to 30s). Returns failure if printer enters error state or times out.
- Added 121 Bambu adapter tests including new test classes for uppercase states, print confirmation, and implicit FTPS.

### Comprehensive Security Hardening
Full-project security audit and fix pass — 70+ vulnerabilities identified and fixed across 25+ files.

**Temperature Safety (P0 — hardware protection)**
- G-code validator now blocks negative temperatures and warns on cold extrusion risk (<150°C)
- Unrecognized G-code commands blocked instead of passed through with warning
- `set_temperature()` MCP tool validates bounds (0-300°C hotend, 0-130°C bed) before reaching adapters
- All 4 printer adapters (OctoPrint, Moonraker, Bambu, PrusaConnect) enforce temperature limits via shared `_validate_temp()` in base class
- CLI `temp` command validates temperature ranges before sending

**Path Traversal Fixes**
- `printer_snapshot()` restricts save_path to home/tmp directories
- Slicer `output_name` stripped to basename only — rejects directory traversal
- Bambu `start_print()` and `delete_file()` restrict paths to `/sdcard/` and `/cache/`
- CLI `snapshot --output` validates path boundaries

**Agent Security**
- Tool results sanitized before feeding to LLM in `agent_loop.py` — strips injection patterns, truncates to 50K chars
- System prompt includes explicit warning to ignore instructions in tool results
- `skip_preflight` parameter removed from `start_print()` — pre-flight checks are now mandatory

**REST API Hardening**
- Parameter pollution fixed: `**body` replaced with `inspect.signature()` filtering, rejects unknown params
- Rate limiting added (60 req/min per IP)
- CORS default changed from `["*"]` to `[]`
- Request body size limited to 1MB
- Error messages sanitized to prevent information leakage

**Payment Security**
- Circle USDC: destination address validated (Ethereum 0x format or Solana base58)
- Stripe: error messages sanitized — no raw exception details returned to clients
- Payment manager: billing charge failure handled gracefully with status tracking

**Infrastructure Fixes**
- MJPEG proxy: frame buffer capped at 10MB to prevent OOM
- Cloud sync: error messages sanitized to prevent credential leakage
- Scheduler: job status mutations wrapped in locks to prevent race conditions
- Materials tracker: spool warnings emitted outside lock to prevent deadlocks
- Webhook delivery queue bounded to 10K entries with overflow logging
- Event bus: duplicate subscription prevention
- Bed leveling: division-by-zero guard on empty mesh data
- Cost estimator: intermediate rounding removed to prevent accumulation errors

**Plugin & Subprocess Safety**
- Plugin loading gated by `KILN_ALLOWED_PLUGINS` allow-list
- OpenSCAD input validated: size limit (100KB), dangerous functions blocked (`import()`, `surface()`, `include`, `use`)
- OpenSCAD subprocess runs in isolated temp directory
- CLI config: removed credential type confusion fallback (access_code no longer falls back to API key)

**Defensive Measures**
- G-code batch limited to 100 commands per send
- File upload validates existence and size (max 500MB, rejects empty files)
- Pipeline G-code sample increased from 500 to 2000 lines
- Pipeline safety check failure now aborts (was silently continuing)

All 2891 tests passing (2652 kiln + 239 octoprint-cli).

### Multi-Model Support (OpenRouter / Any LLM)
- **tool_schema.py**: OpenAI function-calling schema converter — introspects FastMCP tool definitions and generates OpenAI-compatible JSON schemas with parameter descriptions from docstrings
- **tool_tiers.py**: Three-tier tool system — essential (15 tools for weak models), standard (43 for mid-range), full (101 for strong models) with auto-detection via `suggest_tier(model_name)`
- **agent_loop.py**: Generic agent loop for any OpenAI-compatible API — handles tool calling, multi-turn conversations, error recovery, and configurable max turns
- **openrouter.py**: OpenRouter-specific integration with curated 15-model catalog, auto-tier detection, convenience `run_openrouter()` function, and interactive REPL
- **rest_api.py**: FastAPI REST wrapper — exposes all MCP tools as `POST /api/tools/{name}` endpoints with discovery (`GET /api/tools`), agent loop endpoint (`POST /api/agent`), and optional Bearer auth
- New CLI commands: `kiln setup` (interactive wizard), `kiln rest` (REST API server), `kiln agent` (multi-model REPL)
- `rest` optional dependency group: `pip install kiln3d[rest]`

### Pre-Launch Infrastructure
- CONTRIBUTING.md, CODE_OF_CONDUCT.md, GitHub issue/PR templates
- Example configs: `kiln-config.yaml` (all 4 printer types), `claude-desktop-mcp.json`
- Fixed README/whitepaper image paths for PyPI rendering
- Version consistency pass (standardized to 0.1.0)

### Closed-Loop Vision Feedback
- 2 MCP tools: `monitor_print_vision` (snapshot + state + phase hints), `watch_print` (polling loop with periodic snapshot batches)
- Print phase detection: first_layers (< 10%), mid_print (10-90%), final_layers (> 90%) — each with curated failure hints
- `can_snapshot` capability flag on `PrinterCapabilities`, set `True` for OctoPrint and Moonraker adapters
- 2 new event types: `VISION_CHECK`, `VISION_ALERT`
- Works gracefully without webcam (metadata-only monitoring)
- 27 tests covering phase detection, snapshot paths, failure hints

### Cross-Printer Learning
- `print_outcomes` SQLite table with indexes on printer_name, file_hash, and outcome
- 7 new `KilnDB` methods: `save_print_outcome`, `get_print_outcome`, `list_print_outcomes`, `get_printer_learning_insights`, `get_file_outcomes`, `suggest_printer_for_outcome`, `_outcome_row_to_dict`
- 3 MCP tools: `record_print_outcome` (safety-validated), `get_printer_insights` (aggregated analytics), `suggest_printer_for_job` (ranked recommendations)
- **Safety guardrails**: Hard temperature limits (320C tool, 140C bed, 500mm/s speed), enum validation on outcomes/grades/failure modes, `SAFETY_VIOLATION` rejection for dangerous values, advisory-only disclaimers on all insight responses
- 30 tests covering DB CRUD, aggregation, edge cases

### Physical-World Platform Generalization
- `DeviceType` enum: `FDM_PRINTER`, `SLA_PRINTER`, `CNC_ROUTER`, `LASER_CUTTER`, `GENERIC`
- `DeviceAdapter = PrinterAdapter` alias for forward compatibility
- Extended `PrinterCapabilities`: `device_type` (default "fdm_printer"), `can_snapshot` (default False)
- Optional device methods: `set_spindle_speed()`, `set_laser_power()`, `get_tool_position()` — default implementations raise/return None
- All 4 existing adapters continue to work without modification
- 22 tests covering alias identity, enum values, capability defaults, backward compatibility

### Bundled Slicer Profiles Per Printer
- **`data/slicer_profiles.json`** — Curated PrusaSlicer/OrcaSlicer settings for 14 printer models: Ender 3, Ender 3 S1, K1, Prusa MK3S/MK4/Mini, Bambu X1C/P1S/A1, Voron 2.4, Elegoo Neptune 4, Sovol SV06, QIDI X-Plus 3
- Each profile: layer height, speeds, temps, retraction, fan, bed shape, G-code flavor — all optimized for the specific printer's kinematics and extruder type
- **`slicer_profiles.py`** — Loader with `resolve_slicer_profile()` that auto-generates temp `.ini` files for the slicer CLI, cached per printer+overrides
- 2 MCP tools: `list_slicer_profiles_tool`, `get_slicer_profile_tool`
- Agents auto-select the right profile by passing `printer_id` — no manual slicer config needed

### Printer Profile Intelligence (Firmware Quirks DB)
- **`data/printer_intelligence.json`** — Full operational knowledge base for 13 printer models: firmware type, extruder/hotend info, enclosure status, ABL capability
- **Material compatibility matrix** per printer: PLA/PETG/ABS/TPU/PA-CF/PC with exact hotend/bed/fan temps and material-specific tips
- **Firmware quirks** — printer-specific gotchas (e.g. "PTFE tube degrades above 240°C", "Nextruder requires 0.4mm retraction — don't increase")
- **Calibration guidance** — step-by-step procedures (first_steps, flow_rate_test, retraction_test, esteps)
- **Known failure modes** — symptom → cause → fix database for common issues
- **`printer_intelligence.py`** — Loader with `get_material_settings()`, `diagnose_issue()` (fuzzy symptom search)
- 3 MCP tools: `get_printer_intelligence`, `get_material_recommendation`, `troubleshoot_printer`

### Pre-Validated Print Pipelines
- **`pipelines.py`** — Named command sequences that chain multiple MCP operations:
  - **`quick_print`** — resolve profile → slice → G-code safety validation → upload → preflight → start print (6 steps with error handling at each stage)
  - **`calibrate`** — connect → home axes → auto bed level → return calibration guidance from intelligence DB
  - **`benchmark`** — resolve profile → slice → upload → report printer stats from history
- Each pipeline returns `PipelineResult` with per-step timing, success/failure, and diagnostic data
- Pipeline registry with `list_pipelines()` for discoverability
- 4 MCP tools: `list_print_pipelines`, `run_quick_print`, `run_calibrate`, `run_benchmark`

### Agent Memory & Print History Logging
- **Print history table** (`print_history`) in SQLite persistence — tracks every completed/failed job with printer_name, duration, material_type, file_hash, slicer_profile, notes, agent_id, and JSON metadata
- **Agent memory table** (`agent_memory`) — persistent key-value store scoped by agent_id and namespace (global, fleet, per-printer). Survives across sessions
- **Auto-logging event subscriber** — `_log_print_completion` hooked to `JOB_COMPLETED` and `JOB_FAILED` events, writes history records automatically
- 6 new MCP tools: `print_history`, `printer_stats`, `annotate_print`, `save_agent_note`, `get_agent_context`, `delete_agent_note`
- All DB methods use `_write_lock` for thread safety, JSON serialization for complex data, `time.time()` timestamps

### Bundled Safety Profiles Database
- **`data/safety_profiles.json`** — Curated per-printer safety database with 26 printer models: Creality (Ender 3/5, CR-10, K1), Prusa (Mini, MK3S, MK4, XL), Bambu Lab (X1C, P1S, P1P, A1, A1 Mini), Voron (0, 2.4), Rat Rig, Elegoo, Sovol, FlashForge, QIDI, AnkerMake, Artillery
- Each profile: max hotend/bed/chamber temps, max feedrate, volumetric flow, build volume, safety notes (e.g. PTFE hotend warnings)
- **`safety_profiles.py`** — Loader with `get_profile()` (fuzzy matching + fallback to default), `list_profiles()`, `get_all_profiles()`, `profile_to_dict()`
- **`validate_gcode_for_printer()`** — New function in `gcode.py` that validates commands against a specific printer's limits instead of generic defaults
- 3 new MCP tools: `list_safety_profiles`, `get_safety_profile`, `validate_gcode_safe`
- Error messages include printer display name for clarity (e.g. "exceeds Creality Ender 3 max hotend temperature (260°C)")

### Webcam Streaming / Live View
- `MJPEGProxy` class in `streaming.py` — full MJPEG stream proxy with start/stop lifecycle
- `webcam_stream` MCP tool for agents to start/stop/check stream status
- `kiln stream` CLI command with `--port` and `--stop` options
- 20 tests in `test_streaming.py`
- Previously listed in TASKS.md as medium priority; already shipped

## 2026-02-10

### OTA Firmware Updates
- `FirmwareComponent`, `FirmwareStatus`, `FirmwareUpdateResult` dataclasses in `base.py`
- `can_update_firmware` capability flag on `PrinterCapabilities`
- **Moonraker adapter** — `get_firmware_status()` via `/machine/update/status`, `update_firmware()` via `/machine/update/upgrade`, `rollback_firmware()` via `/machine/update/rollback`
- **OctoPrint adapter** — `get_firmware_status()` via Software Update plugin check API, `update_firmware()` via plugin update API with auto-discovery of updatable targets
- Safety: both adapters refuse updates while printing
- 3 new MCP tools: `firmware_status`, `update_firmware`, `rollback_firmware` (auth-gated)
- 3 new CLI commands: `kiln firmware status`, `kiln firmware update`, `kiln firmware rollback`
- 55 new tests across 4 test files (adapter, MCP tools, CLI)
- Total test count: 2,078

### Additional Fulfillment Providers (Shapeways + Sculpteo)
- `ShapewaysProvider` — Full implementation with OAuth2 client-credentials auth, model upload (base64), per-material pricing, order placement, status tracking, and cancellation
- `SculpteoProvider` — Full implementation with Bearer token auth, file upload, UUID-based pricing, order placement via store API, status tracking, and cancellation
- `FulfillmentProviderRegistry` — Pluggable registry with auto-detection from env vars (`KILN_FULFILLMENT_PROVIDER`, or auto-detect from `KILN_CRAFTCLOUD_API_KEY` / `KILN_SHAPEWAYS_CLIENT_ID` / `KILN_SCULPTEO_API_KEY`)
- Updated `server.py` and `cli/main.py` to use registry instead of hardcoded Craftcloud
- 87 new tests: 45 Shapeways (including OAuth2 token lifecycle), 33 Sculpteo, 9 registry
- Total fulfillment providers: 3 (Craftcloud, Shapeways, Sculpteo)
- Total test count: 1,898+

### Text-to-Model Generation
- New `kiln/src/kiln/generation/` module with `GenerationProvider` ABC and shared dataclasses
- **Meshy adapter** (`MeshyProvider`) — cloud text-to-3D via Meshy API (preview mode, async job model)
- **OpenSCAD adapter** (`OpenSCADProvider`) — local parametric generation, agent writes .scad code, Kiln compiles to STL
- **Mesh validation pipeline** (`validate_mesh()`) — binary/ASCII STL and OBJ parsing, manifold check, bounding box, dimension limits, polygon count limits. Zero external dependencies (pure `struct` parsing).
- 7 new MCP tools: `generate_model`, `generation_status`, `download_generated_model`, `await_generation`, `generate_and_print`, `validate_generated_mesh`
- 3 new CLI commands: `kiln generate`, `kiln generate-status`, `kiln generate-download`
- `generate_and_print` — full pipeline tool: text → generate → validate → slice → upload → print
- `await_generation` — polling tool for async cloud providers (like `await_print_completion`)
- Comprehensive test suite: unit tests for adapters (mock HTTP), validation pipeline, MCP tools, and CLI commands

### Post-Print Quality Validation
- `validate_print_quality` MCP tool — assesses print quality after completion
- Captures webcam snapshot (if available) and returns base64 or saves to file
- Analyses job events: retry count, progress consistency, timing anomalies
- Quality grading: PASS / WARNING / REVIEW based on detected issues
- Structured recommendations for agent follow-up
- Works with or without a job_id (auto-finds most recent completed job)

### CLI Test Coverage for Advanced Features
- 72 new CLI tests in `test_cli_advanced.py`
- Covers all 30+ untested commands: `snapshot`, `wait`, `history`, `cost`, `compare-cost`, `slice`
- Material subcommands: `set`, `show`, `spools`, `add-spool`
- Level, stream, sync (`status`/`now`/`configure`), plugins (`list`/`info`)
- Order subcommands: `materials`, `quote`, `place`, `status`, `cancel`
- Billing subcommands: `setup`, `status`, `history`
- Parametrized `--help` tests for all 30 command/subcommand combinations
- Total test count: 1,811+

### End-to-End Integration Test
- 13 integration tests in `test_integration.py`
- Full pipeline: discover → auth → preflight → upload → print → wait → history
- Slice → upload → print in one shot via `--print-after`
- Error propagation: preflight failure, upload failure, adapter error, printer offline, no webcam
- Tests compose real CLI commands with mock printer backend via `CliRunner`

### Bambu Webcam Support
- `get_snapshot()` on BambuAdapter — tries HTTPS/HTTP snapshot endpoint on the printer
- `get_stream_url()` on BambuAdapter — returns `rtsps://<host>:322/streaming/live/1` (Bambu LAN RTSP stream)
- Falls back gracefully to `None` if camera not accessible

### Resumable Downloads
- `resumable_download()` shared helper in `marketplaces/base.py`
- Uses HTTP `Range` headers to resume interrupted downloads from `.part` temp files
- Automatic retry with up to 3 attempts on failure
- Handles servers that don't support Range (restarts cleanly)
- Handles 416 Range Not Satisfiable (file already complete)
- Thingiverse and MyMiniFactory adapters now both use `resumable_download()`
- Atomic rename from `.part` → final file on completion

### Print Failure Analysis Tool
- `analyze_print_failure(job_id)` MCP tool
- Examines job record, related events (retries, errors, progress), and timing
- Produces structured diagnosis: symptoms, likely causes, recommendations
- Detects patterns: quick failures (setup issues), late failures (adhesion/cooling), retry exhaustion
- Correlates progress % at failure to suggest specific fixes (first-layer, supports, etc.)

### Bambu "cancelling" State + OctoPrint Bed Mesh
- Added `"cancelling"` → `PrinterStatus.BUSY` to Bambu adapter state map (was unmapped → UNKNOWN)
- Added `get_bed_mesh()` to OctoPrint adapter via Bed Level Visualizer plugin API (`/api/plugin/bedlevelvisualizer`)
- Returns `None` gracefully if plugin not installed

### Await Print Completion MCP Tool
- `await_print_completion(job_id, timeout, poll_interval)` MCP tool
- Supports both job-based tracking (via queue/scheduler) and direct printer monitoring
- Returns `outcome` field: completed, failed, cancelled, or timeout
- Includes progress log with completion % snapshots at each poll interval
- Configurable timeout (default 2h) and poll interval (default 15s)
- Lets agents fire-and-forget a print and pick up the result later

### Cost Comparison: Local vs. Fulfillment
- `compare_print_options` MCP tool — side-by-side local vs. outsourced cost comparison
- Runs local cost estimate (filament + electricity) and Craftcloud fulfillment quote in one call
- Returns unified comparison with `cheaper` recommendation, cost delta, time estimates
- `kiln compare-cost` CLI command with human-readable and JSON output
- Falls back gracefully if either source is unavailable

### Auto-Retry with Exponential Backoff
- Added `retry_backoff_base` parameter to `JobScheduler` (default 30s)
- Retry delays: 30s → 60s → 120s (exponential backoff on failure)
- `_retry_not_before` dict tracks per-job backoff timestamps
- Dispatch phase skips jobs still in backoff window
- Backoff state cleaned up on completion, permanent failure, or successful retry
- JOB_SUBMITTED event now includes `retry_delay_seconds` field

### Launch Readiness Fixes (Gap Analysis)
- **Bambu env var bug fix**: `access_code` in `config.py` now reads from `KILN_PRINTER_ACCESS_CODE` (falls back to `KILN_PRINTER_API_KEY` for backward compat). Previously both `api_key` and `access_code` read from the same env var, breaking Bambu auth via env config.
- **Automatic preflight in `start_print()`**: The MCP `start_print()` tool now runs `preflight_check()` automatically before starting a print. Returns `PREFLIGHT_FAILED` with full check details if the printer isn't ready. Agents no longer need to remember to call preflight first. Opt-out via `skip_preflight=True`.
- **`can_download` on `ModelSummary`**: Search results now include a `can_download` field so agents know upfront which marketplace results can be downloaded programmatically vs. require manual browser download (Cults3D).
- **TASKS.md backlog expansion**: Added 9 new tasks from gap analysis covering CLI test coverage, integration tests, Bambu webcam, await-completion tool, failure analysis, cost comparison, text-to-model generation, auto-retry, and post-print quality validation.
- **CLAUDE.md rule**: Added mandatory completed-task tracking — shipped features must always be moved from TASKS.md to COMPLETED_TASKS.md.

### Print Cost Estimation
- `kiln.cost_estimator` module with G-code extrusion analysis
- `MaterialProfile` and `CostEstimate` dataclasses
- 7 built-in material profiles (PLA, PETG, ABS, TPU, ASA, Nylon, PC)
- Parses absolute/relative E-axis extrusion, M82/M83 mode switching, G92 resets
- Slicer time comment extraction (PrusaSlicer, Cura, OrcaSlicer formats)
- `kiln cost` CLI command, `estimate_cost` and `list_materials` MCP tools
- 50 tests

### Multi-Material Tracking
- `kiln.materials` module with spool inventory and per-printer material tracking
- `LoadedMaterial`, `Spool`, `MaterialWarning` dataclasses
- `MaterialTracker` class: set/get material, check mismatch, deduct usage
- Spool CRUD operations with low/empty warnings via event bus
- `printer_materials` and `spools` DB tables
- `kiln material` CLI command group, 6 MCP tools
- 68 tests

### Bed Leveling Triggers
- `kiln.bed_leveling` module with configurable auto-leveling policies
- `LevelingPolicy` and `LevelingStatus` dataclasses
- `BedLevelManager`: subscribes to job completion events, evaluates triggers
- Policies: max prints between levels, max hours, auto-before-first-print
- Mesh variance calculation from probed data
- `leveling_history` DB table, `get_bed_mesh()` adapter method on Moonraker
- `kiln level` CLI command, 3 MCP tools
- 33 tests

### Webcam Streaming (MJPEG Proxy)
- `kiln.streaming` module with MJPEG proxy server
- `MJPEGProxy` class: reads upstream MJPEG stream, re-serves to local clients
- `StreamInfo` dataclass with client count, frames served, uptime tracking
- `get_stream_url()` adapter method on OctoPrint and Moonraker
- `kiln stream` CLI command, `webcam_stream` MCP tool
- 20 tests

### Cloud Sync
- `kiln.cloud_sync` module for syncing printer configs, jobs, events to cloud
- `SyncConfig` and `SyncStatus` dataclasses
- `CloudSyncManager`: background daemon thread, HMAC-SHA256 signed payloads
- Push unsynced jobs/events/printers, cursor-based incremental sync
- `sync_log` DB table with sync tracking
- `kiln sync` CLI command group, 3 MCP tools
- 30 tests

### Plugin System
- `kiln.plugins` module with entry-point-based plugin discovery
- `KilnPlugin` ABC: lifecycle hooks, MCP tools, event handlers, CLI commands
- `PluginManager`: discover, activate/deactivate, pre/post-print hooks
- `PluginHook` enum, `PluginInfo` and `PluginContext` dataclasses
- Plugin isolation: exceptions in hooks don't crash the system
- `kiln plugins` CLI command group, 2 MCP tools
- 35 tests

### Fulfillment Service Integration (Craftcloud)
- `kiln.fulfillment` module with `FulfillmentProvider` ABC and `CraftcloudProvider` implementation
- `FulfillmentProvider` abstract base: `list_materials()`, `get_quote()`, `place_order()`, `get_order_status()`, `cancel_order()`
- Craftcloud adapter: upload → quote → order workflow via REST API with Bearer token auth
- Dataclasses: `Material`, `Quote`, `QuoteRequest`, `OrderRequest`, `OrderResult`, `ShippingOption`
- `OrderStatus` enum with 9 states (pending, confirmed, in_production, shipped, delivered, cancelled, failed, refunded, unknown)
- `kiln order` CLI command group: `materials`, `quote`, `place`, `status`, `cancel`
- 5 MCP tools: `fulfillment_materials`, `fulfillment_quote`, `fulfillment_order`, `fulfillment_order_status`, `fulfillment_cancel`
- Rich CLI output formatters for quotes, orders, and material listings
- 32 tests

### Prusa Connect Adapter
- 4th printer backend via Prusa Link local REST API
- Supports Prusa MK4, XL, Mini+ with `X-Api-Key` authentication
- Maps all 9 Prusa Link states to `PrinterStatus` enum
- Read-only adapter: status, files, upload, print control (no temp set or raw G-code — Prusa Link limitation)
- `can_set_temp=False`, `can_send_gcode=False` in capabilities
- Wired into CLI config, discovery (HTTP probe on port 80), and MCP server
- 28 tests

### Multi-Marketplace Search
- `MarketplaceAdapter` ABC with `search()`, `get_details()`, `get_files()`, `download_file()`
- Concrete adapters: Thingiverse (REST), MyMiniFactory (REST v2), Cults3D (GraphQL, metadata-only)
- `MarketplaceRegistry` with `search_all()` fan-out, round-robin interleaving, per-adapter fault isolation
- `search_all_models`, `marketplace_info`, `download_and_upload` MCP tools
- `download_and_upload` combines marketplace download + printer upload in one step
- Cults3D adapter signals `supports_download = False` (API limitation)

### Slicer Integration
- `kiln.slicer` module wrapping PrusaSlicer / OrcaSlicer CLI
- Auto-detects slicer on PATH, macOS app bundles, and `KILN_SLICER_PATH` env var
- `kiln slice` CLI command with `--print-after` to slice-upload-print in one step
- `slice_model`, `find_slicer_tool`, `slice_and_print` MCP tools
- Supports STL, 3MF, STEP, OBJ, AMF input formats
- 17 tests

### Webcam Snapshot Support
- `get_snapshot()` optional method on `PrinterAdapter` base class
- OctoPrint: fetches from `/webcam/?action=snapshot`
- Moonraker: discovers webcam via `/server/webcams/list`, fetches snapshot URL
- `kiln snapshot` CLI command (save to file or base64 JSON)
- `printer_snapshot` MCP tool with optional save_path
- 5 tests

### kiln wait Command
- `kiln wait` blocks until the current print finishes
- Polls printer status at configurable interval (`--interval`)
- `--timeout` for maximum wait time
- Exits 0 on success (IDLE), 1 on error/offline
- Shows inline progress bar in human mode

### kiln history Command
- `kiln history` shows past prints from SQLite database
- Filters by status (`--status completed|failed|cancelled`)
- Rich table output with file, status, printer, duration, date
- `format_history()` output formatter

### Material/Filament Tracking in Preflight
- `kiln preflight --material PLA|PETG|ABS|TPU|ASA|Nylon|PC`
- Validates tool and bed target temperatures against material ranges
- Warns when temperatures are outside expected range for the material
- 4 tests

### Batch Printing
- `kiln print *.gcode` accepts multiple files via glob expansion
- `--queue` flag submits files to the job queue for sequential printing
- Without `--queue`, prints first file and lists remaining
- 4 tests

### CLI Flow Gaps Closed
- `kiln preflight` — CLI access to pre-print safety checks
- `kiln print` auto-uploads local files before starting
- BambuAdapter None guard when paho-mqtt not installed

### End-to-End Print Flow Diagram
- Created `docs/PRINT_FLOW.md` with full Mermaid diagram
- Covers: idea → find design → slice → setup → preflight → upload → print → monitor → done

### Kiln CLI
- Full Click-based CLI with 16 subcommands
- `kiln discover` (mDNS + HTTP probe), `kiln auth`, `kiln status`, `kiln files`, `kiln upload`, `kiln print`, `kiln cancel`, `kiln pause`, `kiln resume`, `kiln temp`, `kiln gcode`, `kiln printers`, `kiln use`, `kiln remove`, `kiln preflight`, `kiln serve`
- `--json` flag on every command for agent consumption
- Config management via `~/.kiln/config.yaml`
- Rich terminal output with plain-text fallback

### README Update
- Updated to reflect Moonraker stable, Bambu stable, Thingiverse, CLI, full MCP tool list

### Thingiverse Integration
- `ThingiverseClient` with search, browse, download
- 6 MCP tools: `search_models`, `model_details`, `model_files`, `download_model`, `browse_models`, `list_model_categories`
- 50+ tests

### Bambu Lab Adapter
- Full PrinterAdapter implementation over LAN MQTT
- Supports X1C, P1S, A1

### Moonraker Promoted to Stable
- Full coverage of all PrinterAdapter methods
- Tested against Klipper-based printers

### Core Infrastructure (by other instance)
- Job scheduler with background dispatch
- Priority queue with status tracking
- Event bus with pub/sub
- SQLite persistence for jobs and events
- Webhook delivery with HMAC signing
- API key authentication with scopes
- Billing/fee tracking for network jobs
- G-code safety validator
- Printer registry for fleet management
- MCP resources (kiln://status, kiln://printers, etc.)
- MCP prompt templates (print_workflow, fleet_workflow, troubleshooting)

### DISASTER_RECOVERY.md

# Disaster Recovery Runbook

Two-person team (Adam, Chris) controlling physical machines with AI. Update after every incident.

Last reviewed: 2026-02-12

---

## 1. Credential Recovery

### Credential Inventory

| Credential | Env Var | Rotation |
|---|---|---|
| Stripe secret key | `KILN_STRIPE_SECRET_KEY` | 90 days |
| Stripe webhook secret | `KILN_STRIPE_WEBHOOK_SECRET` | 90 days |
| Circle API key | `KILN_CIRCLE_API_KEY` | 90 days |
| Circle entity secret | `KILN_CIRCLE_ENTITY_SECRET` | 90 days |
| Circle wallet ID | `KILN_CIRCLE_WALLET_ID` | Static |
| Printer API keys | `KILN_PRINTER_API_KEY` | 90 days |
| Bambu access code | `KILN_PRINTER_ACCESS_CODE` | 90 days |
| Marketplace keys | `KILN_MMF_API_KEY`, `KILN_CULTS3D_API_KEY`, `KILN_THINGIVERSE_TOKEN` (deprecated), `KILN_CRAFTCLOUD_API_KEY`, `KILN_MESHY_API_KEY` | 90 days |
| Kiln auth token | `KILN_API_AUTH_TOKEN` | 30 days |
| Kiln master key | `KILN_MASTER_KEY` | On compromise |
| GitHub tokens | GitHub Settings | 30 days |
| Domain DNS | kiln3d.com registrar | N/A |

### Storage and Recovery

- **1Password team vault**: All production credentials. Both maintainers have vault access.
- **Never** commit credentials to git.
- Kiln's credential store (`~/.kiln/credentials.db`) encrypts at rest via `KILN_MASTER_KEY` (PBKDF2 + XOR). Master key auto-generates to `~/.kiln/master.key` if unset -- back this up.
- Auth keys support rotation with grace periods: `auth.rotate_key(old, new, grace_period=86400)`.

**To recover**: 1Password vault -> export to `.env` -> for Circle wallets, re-run `CircleProvider.setup_entity_secret()` and `setup_wallet()` if entity secret is lost (creates new infrastructure; old wallets unrecoverable).

---

## 2. Infrastructure Recovery

### SQLite (default)

- **Location**: `~/.kiln/kiln.db` (override: `KILN_DB_PATH`)
- **Backup**: `0 3 * * * cp ~/.kiln/kiln.db ~/.kiln/backups/kiln-$(date +\%Y\%m\%d).db`
- **Restore**: Stop Kiln, replace DB file, restart. Also back up `~/.kiln/credentials.db`.

### PostgreSQL (multi-node)

- Enabled via `KILN_POSTGRES_DSN`. Auto-detected by `KilnDB`.
- **Backup**: `pg_dump "$KILN_POSTGRES_DSN" > kiln-$(date +%Y%m%d).sql`
- **Restore**: `psql "$KILN_POSTGRES_DSN" < backup.sql`

### Configuration

- `~/.kiln/config.yaml` -- back up with the DB.
- If config lost: `kiln scan` rediscovers printers via mDNS, then re-register.
- If `~/.kiln/master.key` lost: all credential store entries are unrecoverable. Regenerate from 1Password.

### Audit Log Integrity

After any restore, verify HMAC signatures:
```
verify_audit_integrity()  # MCP tool
# Or: get_db().verify_audit_log() -> {"total": N, "valid": N, "invalid": 0}
```
If `invalid > 0`: chain is broken (tamper or partial restore). Document invalid entries, cross-reference backups, flag in incident report.

---

## 3. Printer Fleet Recovery

### Single Printer Offline

1. Ping printer IP. Check network.
2. OctoPrint: `sudo systemctl restart octoprint`
3. Klipper: `sudo systemctl restart klipper moonraker`
4. Bambu: Power cycle. Verify LAN mode + access code matches `KILN_PRINTER_ACCESS_CODE`.
5. Serial: Check USB, `ls /dev/tty*`, verify `KILN_PRINTER_SERIAL_PORT`.
6. Confirm: `kiln status --printer <name>`

### Firmware Corruption

- **Marlin**: Re-flash via USB + PlatformIO. See [marlinfw.org](https://marlinfw.org).
- **Klipper**: `cd ~/klipper && make menuconfig && make flash`
- **Bambu**: Push firmware via Bambu Studio.

### Safety Profile Mismatch

After firmware changes, verify `get_profile("model")` limits match new firmware. If changed, update `kiln/src/kiln/data/safety_profiles.json` and run tests.

### Full Fleet Cold Start

Order matters:
1. Power on all printers (wait 30-60s for firmware boot)
2. Verify firmware via web UI / display
3. Start Kiln: `python3 -m kiln`
4. Discover: `kiln scan`, register missing printers
5. Preflight: `kiln preflight --printer <name>` per printer
6. Verify: `kiln fleet-status` -- all should show IDLE

---

## 4. Code Recovery

GitHub: `https://github.com/codeofaxel/Kiln.git` (MIT License).

```bash
git clone https://github.com/codeofaxel/Kiln.git && cd Kiln
pip3 install -e "./kiln[dev,bambu,serial,postgres]"
pip3 install -e "./octoprint-cli[dev]"
python3 -m pytest kiln/tests/ -x -q && python3 -m pytest octoprint-cli/tests/ -x -q
```

Institutional knowledge lives in: `CLAUDE.md` (architecture, patterns), `.dev/LESSONS_LEARNED.md` (debugging), `.dev/COMPLETED_TASKS.md` (feature history), and 3,900+ tests as executable spec.

---

## 5. Incident Response

| Level | What | Response |
|---|---|---|
| **S1** | Physical damage risk (fire, thermal runaway) | Immediate |
| **S2** | Print failure cascade, safety bypass | < 1 hour |
| **S3** | API/service down | < 4 hours |
| **S4** | Degraded (single printer offline, slow) | < 24 hours |

### S1: Physical Danger

1. `emergency_stop()` -- sends M112, M104 S0, M140 S0, M107 to all printers. If server is down, **pull power cables**.
2. **Disconnect power** physically. Software stop is not sufficient alone.
3. Document: timestamp, printer, what happened, photos.
4. **Call** the other maintainer immediately.
5. Do not reconnect until root cause is identified.

### S2-S4

1. Identify scope (which printers/services/agents).
2. Isolate (pause printers, disable tools).
3. Fix or roll back.
4. Preflight before resuming.
5. Post-mortem for S2+.

### Communication

- S1-S2: Direct call/text between maintainers.
- S3-S4: Async message.
- Tracking: GitHub Issues with `incident` label.

### Post-Mortem Format

Title, date, severity, duration. Then: What happened (2-3 sentences), Timeline (timestamped events), Root cause, Fixes applied, Action items with owners.

---

## 6. Bus Factor Mitigation

### Access Parity (audit quarterly)

Both Adam and Chris must independently have: GitHub admin, 1Password vault, domain registrar (kiln3d.com), Stripe dashboard, Circle dashboard, SSH to all printer hosts.

If either person cannot restore the full system solo, fix the gap immediately.

### Knowledge Redundancy

| Asset | Mechanism |
|---|---|
| Architecture | `CLAUDE.md` -- 700+ lines of patterns and decisions |
| Debugging | `.dev/LESSONS_LEARNED.md` -- auto-updated |
| Behavior spec | 3,900+ pytest tests |
| Ops history | HMAC-signed audit logs |
| Feature log | `.dev/COMPLETED_TASKS.md` |
| Code access | MIT License, public GitHub repo |

If a maintainer is unavailable: the other has full access, `CLAUDE.md` enables onboarding, tests validate correctness, and the MIT license guarantees project continuity.

### FORGE_LAUNCH_DAY_TASKS.md

# Forge Launch Day Tasks

When Adam says "go", follow this checklist to merge Forge into Kiln. Everything lands behind `KILN_ENABLE_FORGE=1` — zero impact on existing Kiln users until the flag is flipped.

**Estimated time: ~2.5 hours**

---

## Pre-Flight (10 min)

- [ ] `git checkout main && git pull` on Kiln repo
- [ ] `cd kiln && python3 -m pytest tests/ -x -q` — baseline passes
- [ ] `cd .forge && python3 -m pytest tests/ -x -q` — Forge tests pass (4,078+)
- [ ] Verify advance work is in place:
  - [ ] `_error_dict()` / `_success_dict()` helpers aligned in `.forge/src/forge/server.py`
  - [ ] `register_forge_tools()` function exists in `.forge/src/forge/server.py`
  - [ ] `register_forge_commands()` function exists in `.forge/src/forge/cli.py`
  - [ ] `_FORGE_ENABLED` flag exists in both files

---

## Step 1: Create directory structure (2 min)

```bash
mkdir -p kiln/src/kiln/forge/{devices,safety,data,fulfillment,marketplaces,generation,gateway,payments}
mkdir -p kiln/tests/forge
```

---

## Step 2: Copy source files (5 min)

```bash
# Core modules
cp .forge/src/forge/*.py kiln/src/kiln/forge/

# Subdirectories
cp .forge/src/forge/devices/*.py kiln/src/kiln/forge/devices/
cp .forge/src/forge/safety/*.py kiln/src/kiln/forge/safety/
cp .forge/src/forge/data/*.json kiln/src/kiln/forge/data/
cp .forge/src/forge/fulfillment/*.py kiln/src/kiln/forge/fulfillment/
cp .forge/src/forge/marketplaces/*.py kiln/src/kiln/forge/marketplaces/
cp .forge/src/forge/generation/*.py kiln/src/kiln/forge/generation/
cp .forge/src/forge/gateway/*.py kiln/src/kiln/forge/gateway/
cp .forge/src/forge/payments/*.py kiln/src/kiln/forge/payments/

# Tests
cp .forge/tests/*.py kiln/tests/forge/
cp .forge/tests/conftest.py kiln/tests/forge/conftest.py
```

---

## Step 3: Rewrite imports (10 min)

```bash
# Source files
find kiln/src/kiln/forge/ -name "*.py" -exec sed -i '' 's/from forge\./from kiln.forge./g' {} +
find kiln/src/kiln/forge/ -name "*.py" -exec sed -i '' 's/import forge\./import kiln.forge./g' {} +

# Test files
find kiln/tests/forge/ -name "*.py" -exec sed -i '' 's/from forge\./from kiln.forge./g' {} +
find kiln/tests/forge/ -name "*.py" -exec sed -i '' 's/import forge\./import kiln.forge./g' {} +
find kiln/tests/forge/ -name "*.py" -exec sed -i '' 's/import forge$/import kiln.forge/g' {} +
```

Reference: `.forge/IMPORT_REWRITE_MAP.md` for the full list of imports.

---

## Step 4: Wire server.py (15 min)

Add to `kiln/src/kiln/server.py` before `if __name__` / end of file:

```python
# ---------------------------------------------------------------------------
# Forge multi-device tools (gated behind KILN_ENABLE_FORGE=1)
# ---------------------------------------------------------------------------
_FORGE_ENABLED = os.environ.get("KILN_ENABLE_FORGE", "").lower() in ("1", "true", "yes")
if _FORGE_ENABLED:
    try:
        from kiln.forge.server import register_forge_tools
        _forge_count = register_forge_tools(mcp)
        logger.info("Forge multi-device tools enabled (%d tools)", _forge_count)
    except ImportError:
        logger.warning("KILN_ENABLE_FORGE=1 but kiln.forge package not found")
```

Then update Forge's `server.py` to remove its own `mcp = FastMCP(...)` line and use the one passed via `register_forge_tools()`.

---

## Step 5: Wire CLI (5 min)

Add to `kiln/src/kiln/cli/main.py` after existing command registrations:

```python
_FORGE_ENABLED = os.environ.get("KILN_ENABLE_FORGE", "").lower() in ("1", "true", "yes")
if _FORGE_ENABLED:
    try:
        from kiln.forge.cli import register_forge_commands
        register_forge_commands(cli)
    except ImportError:
        pass
```

All Forge commands become available as `kiln forge <command>`.

---

## Step 6: Persistence schema merge (10 min)

Add to `kiln/src/kiln/persistence.py` inside `KilnDB._ensure_schema()`:

```python
# Forge multi-device tables (schema always present, populated when FORGE enabled)
cur.executescript("""
    CREATE TABLE IF NOT EXISTS device_jobs (
        job_id TEXT PRIMARY KEY,
        file_name TEXT NOT NULL,
        device_name TEXT,
        device_type TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'queued',
        submitted_by TEXT,
        priority INTEGER DEFAULT 0,
        created_at TEXT NOT NULL,
        started_at TEXT,
        completed_at TEXT,
        error TEXT,
        metadata_json TEXT DEFAULT '{}',
        config_json TEXT DEFAULT '{}'
    );
    CREATE TABLE IF NOT EXISTS device_events (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_type TEXT NOT NULL,
        device_name TEXT,
        device_type TEXT,
        timestamp TEXT NOT NULL,
        data_json TEXT DEFAULT '{}',
        source TEXT
    );
    CREATE TABLE IF NOT EXISTS device_job_outcomes (
        outcome_id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_id TEXT UNIQUE,
        device_name TEXT,
        device_type TEXT,
        file_name TEXT,
        file_hash TEXT,
        material_type TEXT,
        outcome TEXT NOT NULL,
        quality_grade TEXT,
        failure_mode TEXT,
        settings_json TEXT DEFAULT '{}',
        environment_json TEXT DEFAULT '{}',
        notes TEXT,
        agent_id TEXT,
        created_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS material_inventory (
        material_id INTEGER PRIMARY KEY AUTOINCREMENT,
        material_type TEXT NOT NULL,
        name TEXT NOT NULL,
        quantity_remaining REAL,
        unit TEXT,
        cost_per_unit REAL,
        expiry_date TEXT,
        added_at TEXT NOT NULL,
        last_used_at TEXT
    );
    CREATE TABLE IF NOT EXISTS forge_agent_memory (
        key TEXT NOT NULL,
        device_type TEXT NOT NULL,
        value_json TEXT DEFAULT '{}',
        created_at TEXT NOT NULL,
        updated_at TEXT,
        PRIMARY KEY (key, device_type)
    );
    CREATE TABLE IF NOT EXISTS device_maintenance (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_name TEXT NOT NULL,
        device_type TEXT NOT NULL,
        maintenance_type TEXT NOT NULL,
        description TEXT,
        performed_at TEXT NOT NULL,
        next_due_at TEXT,
        performed_by TEXT
    );
    CREATE TABLE IF NOT EXISTS job_annotations (
        annotation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_id TEXT NOT NULL,
        note TEXT NOT NULL,
        tags_json TEXT DEFAULT '[]',
        created_at TEXT NOT NULL
    );
""")
```

**Critical**: Forge's `agent_memory` is renamed to `forge_agent_memory` to avoid collision with Kiln's existing `agent_memory` table (different schema). Update the table name reference in `kiln/src/kiln/forge/persistence.py` to match.

Also add the indexes from `.forge/src/forge/persistence.py` (lines 199-237).

---

## Step 7: pyproject.toml (2 min)

In `kiln/pyproject.toml`, update package-data:

```toml
[tool.setuptools.package-data]
kiln = ["data/*.json", "forge/data/*.json", "py.typed"]
```

No new external dependencies needed — Forge's only dependency is `kiln3d` (the host package).

---

## Step 8: Compile check (5 min)

```bash
find kiln/src/kiln/forge/ -name "*.py" | xargs -I{} python3 -m py_compile {}
```

Fix any import errors from the namespace change.

---

## Step 9: Test — Forge OFF (10 min)

```bash
cd kiln && python3 -m pytest tests/ -x -q --ignore=tests/forge
```

All existing Kiln tests must pass. Zero Forge impact.

---

## Step 10: Test — Forge ON (15 min)

```bash
cd kiln && KILN_ENABLE_FORGE=1 python3 -m pytest tests/ -x -q
cd kiln && KILN_ENABLE_FORGE=1 python3 -m pytest tests/forge/ -x -q
```

All 4,078+ Forge tests + all Kiln tests must pass together.

---

## Step 11: Lint (5 min)

```bash
cd kiln && ruff check src/kiln/forge/ --fix
cd kiln && ruff format src/kiln/forge/
```

---

## Step 12: Smoke test (5 min)

- [ ] `kiln serve` starts normally — no Forge tools visible
- [ ] `KILN_ENABLE_FORGE=1 kiln serve` starts — 185 + 193 = 378 tools
- [ ] `KILN_ENABLE_FORGE=1 kiln forge --help` shows all Forge commands
- [ ] `kiln forge --help` without flag shows error or "Forge not enabled"

---

## Step 13: Documentation (20 min)

- [ ] **README.md**: Add back "Beyond 3D Printing" section (was scrubbed for stealth). Add feature flag instructions.
- [ ] **docs/WHITEPAPER.md**: Restore section 11 (Physical Fabrication Generalization). Add adapter hierarchy details.
- [ ] **docs/PROJECT_DOCS.md**: Restore DeviceType/DeviceAdapter descriptions. Add Forge module catalog, adapter list, safety docs.
- [ ] **docs/LITEPAPER.md**: Add multi-device vision paragraph.
- [ ] **.dev/COMPLETED_TASKS.md**: Append "Forge multi-device manufacturing merged into Kiln"
- [ ] **.dev/TASKS.md**: Remove Forge merge task if listed

---

## Step 14: Commit + push (5 min)

```bash
git add -A
git commit -m "Merge Forge multi-device manufacturing into Kiln

Adds SLA, laser, and CNC device support as kiln.forge subpackage.
193 new MCP tools + 32 CLI commands, gated behind KILN_ENABLE_FORGE=1.
12 new device adapters: FormLabs, Prusa SL, Chitubox, Glowforge,
LightBurn, xTool, GRBL, LinuxCNC, Carbide Motion + simulators.
7 new persistence tables for device jobs, events, outcomes, materials,
maintenance, and annotations.

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"

git push
```

---

## Phase 2: Consolidate Infrastructure (later, separate sprint)

- [ ] Merge `ForgePersistence` methods into `KilnDB` (unified DB)
- [ ] Merge `DeviceQueue` into Kiln's queue (add `device_type` column)
- [ ] Merge `DeviceRegistry` into Kiln's registry (accept any adapter type)
- [ ] Merge event types, schedulers, webhooks, auth into single implementations
- [ ] Factor out `_error_dict()`/`_success_dict()` into shared `kiln/_response.py`

## Phase 3: Delete the Seam (later)

- [ ] Remove `KILN_ENABLE_FORGE` flag — all tools become first-class
- [ ] Flatten CLI: `kiln forge status` → `kiln status` shows all device types
- [ ] Update FastMCP instructions to include multi-device guidance
- [ ] Remove "Forge" branding from all user-facing docs — it's just Kiln
- [ ] Archive `forge-internal` repo

### LESSONS_LEARNED.md

# Kiln — Lessons Learned

Hard-won technical patterns and bug fixes. Consulted when hitting unfamiliar issues. **Append new entries under the relevant section when you learn something new.**

---

## Printer Adapter Patterns
<!-- Patterns related to PrinterAdapter interface, state mapping, data normalization -->

### Temperature validation belongs in the base class
Don't rely on each adapter individually validating temperature bounds — they won't. Put a shared `_validate_temp()` in the abstract `PrinterAdapter` base class and call it from every concrete `set_tool_temp()`/`set_bed_temp()`. The MCP tool layer should ALSO validate, giving defense-in-depth. Same principle applies to any safety-critical operation: validate at every layer, not just one.

### Negative temperatures bypass `temp > limit` checks
The G-code validator originally only checked `temp > MAX_TEMP`. Negative temperatures (e.g., `M104 S-50`) passed right through. Always check `temp < 0` explicitly. This is the kind of bug that's invisible in happy-path testing but catastrophic in adversarial scenarios.

## OctoPrint API Quirks
<!-- Non-obvious behaviors of the OctoPrint REST API -->

## MCP Server Patterns
<!-- FastMCP tool registration, response formatting, error propagation -->

### Never pass `**body` from HTTP requests to tool functions
`func(**body)` lets callers inject arbitrary keyword arguments. Use `inspect.signature()` to filter to only valid parameters and reject unknowns with a 400. This prevents parameter pollution attacks where extra keys override internal defaults.

### Sanitize tool results before feeding to LLM agents
Tool results from MCP tools are untrusted data — printer names, filenames, and API error messages can all contain prompt injection payloads. Always sanitize before passing to the LLM. Add a system prompt warning about untrusted tool results.

### PrusaSlicer has no `--printer` CLI flag — use `--load` only
PrusaSlicer's CLI does NOT have a `--printer` flag. The code assumed it did (like some other tools) and passed `--printer "Original Prusa MINI & MINI+"`, which caused `kiln slice --printer-id X` to fail with "Unknown option --printer". The correct approach: generate a complete `.ini` profile file via `slicer_profiles.py` and pass it with `--load profile.ini`. PrusaSlicer applies all printer settings from the INI file. **Always verify that CLI flags you're generating actually exist in the target tool's documentation.** Mocked tests hide this class of bug entirely since the subprocess never runs.

## CLI / Output Formatting
<!-- Click CLI patterns, JSON output, exit codes, config management -->

### Every CLI command must support `--json` output
Human-readable output is the default, but agents and scripts depend on `--json`. When adding a new command, always include the `json_mode` flag and route through `format_response()` or the appropriate `format_*()` helper in `output.py`. Test both modes.

### Use the standard JSON envelope for all responses
All JSON output follows `{"status": "success|error", "data": {...}, "error": {...}}`. Never return bare data or ad-hoc structures. Agents parse the envelope to determine success/failure.

### Error messages must include what, why, and what-to-try
Bad: `"Error: connection refused"`. Good: `"Failed to connect to printer at http://octopi.local: connection refused. Check that OctoPrint is running and the host is correct."` Include the printer name/host when available.

## Python / Build System
<!-- pyproject.toml, setuptools, import resolution, packaging -->

### Always use `python3` and `pip3` on macOS
`python` may not exist or point to system Python 2. This causes silent import failures or wrong package installations. All scripts, commands, and documentation must use `python3`/`pip3`.

### ALWAYS run Ruff lint before pushing — CI will catch what you don't
CI runs `ruff check` on every push and fails on any violation. The local `py_compile` check only catches syntax errors, NOT lint issues like unused variables (F841) or function-call-in-defaults (B008). **After any Python edits, run `cd kiln && python3 -m ruff check src/kiln/` before committing.** Common gotchas: (1) `except Exception as exc:` where `exc` isn't used after sanitizing error messages — use `except Exception:` instead; (2) FastAPI `Depends()`/`File()` in function param defaults triggers B008 — hoist to module-level singletons like `_auth_dep = Depends(verify_auth)`. Never leave CI red. Fix immediately if it fails.

### `from __future__ import annotations` in every file
This enables PEP 604 union syntax (`X | None`) and forward references. Without it, type hints that reference later-defined classes fail at import time. Add it as the first import in every new file.

## Testing Patterns
<!-- pytest, mocking HTTP calls, mocking hardware, test isolation -->

### Counting CLI commands: walk the Click tree programmatically, count both packages
Never grep `@.*command()` or count function defs to get the CLI command count — these miss subcommands inside groups and overcount helpers. The correct method:
```python
python3 -c "
import click, sys
sys.path.insert(0, 'kiln/src')
from kiln.cli.main import cli
def count(group, prefix=''):
    cmds = []
    for name, cmd in group.commands.items():
        full = f'{prefix} {name}'.strip()
        cmds += count(cmd, full) if isinstance(cmd, click.Group) else [full]
    return cmds
print(len(count(cli)))
"
```
Also count `octoprint-cli` separately — kiln3d exposes **two CLI packages** (`kiln` + `octoprint-cli`). The total is their sum. As of v0.1.0: kiln=89, octoprint-cli=13, total=102.

### Use `responses` library for HTTP mocking, not `unittest.mock.patch` on requests
The `responses` library intercepts at the transport level, catching issues that `mock.patch` misses (like session reuse, header propagation, retry logic). Use `@responses.activate` decorator on each test method. Only use `unittest.mock.patch` for non-HTTP mocking (filesystem, time, env vars).

### Test all enum values — exhaustive coverage prevents state mapping bugs
When testing state mapping (e.g., OctoPrint flags → PrinterStatus), write a test for EVERY enum value. State mapping bugs (like `cancelling` → BUSY instead of CANCELLING) are caught by exhaustive tests, not by testing a few happy paths.

### Test class docstrings list coverage areas; method names are self-documenting
Class-level docstring explains what's being tested and what's covered. Individual test methods don't need docstrings — the name `test_empty_host_raises` is clear enough.

## Release & Publishing

### Version bump requires 3 files, not just pyproject.toml
When bumping the version for a release, update: (1) `kiln/pyproject.toml` → `version`, (2) `server.json` → top-level `version` AND `packages[0].version`, (3) `docs/site/src/layouts/BaseLayout.astro` → `softwareVersion` in the JSON-LD block. The CI workflow auto-syncs `server.json` from the git tag at publish time, but keep the repo in sync too so `main` always reflects the current version.

### PyPI + MCP Registry are both automated on GitHub Release
`publish.yml` triggers on `release: [published]`. It runs tests, validates the tag matches `pyproject.toml`, publishes to PyPI via trusted publishing (OIDC, no token), then publishes to the MCP Registry via `mcp-publisher` with GitHub OIDC. No manual publish commands needed — just `gh release create vX.Y.Z`.

### ClawHub skill must be republished on version bumps
ClawHub doesn't auto-detect updates from the repo. When shipping a new version (new tools, adapters, or SKILL.md changes), republish: `clawhub publish .dev --slug kiln --name "Kiln" --version X.Y.Z --tags "3d-printing,manufacturing,printer,mcp,octoprint,bambu,moonraker,klipper,prusa,ai-agent" --changelog "summary"`. This is part of the release checklist — don't skip it.

## Documentation & Content Updates
<!-- Rules for what to update, what to leave alone -->

### Never edit old blog posts to update counts or stats
Blog posts are dated content — they were accurate when published. When updating tool counts, CLI counts, test counts, etc. across the codebase, update README, docs, website components, and marketing pages — but **never** blog posts under `docs/site/src/pages/blog/`. Those are historical records. Only edit blog posts if explicitly told to.

## Project Structure & File Location
<!-- Where files live, directory conventions, common lookup mistakes -->

### Internal docs live in `.dev/`, not the repo root
All internal working documents (`TASKS.md`, `COMPLETED_TASKS.md`, `LESSONS_LEARNED.md`, `LONGTERM_VISION_TASKS.md`, `SWARM_GUIDE.md`, etc.) live in `.dev/`. When the user references a file by name (e.g., "longterm_vision_tasks.md"), check `.dev/` first — don't waste time globbing the entire repo. The Project Structure Quick Reference in `CLAUDE.md` documents this layout. **Read it before searching.**

## Configuration & Environment
<!-- Config precedence, environment variables, credential handling -->

### Save irrecoverable secrets BEFORE any subsequent operations
When a setup script generates and registers a secret with an external service (e.g., Circle entity secret), save it to disk **immediately** after the registration API call succeeds — before attempting any further operations. The original `circle_setup.py` registered the entity secret with Circle, then tried to create a wallet (which failed because TEST_API_KEY can't use mainnet chains). The script exited on error without saving the secret. Circle doesn't store entity secrets and has no reset path without the recovery file. Result: permanently locked out of the account. **Pattern:** Any time you generate a secret and send it to a remote service, the very next line must persist it locally. Never gate secret persistence on downstream operations succeeding.

### Circle Programmable Wallets: TEST_API_KEY requires testnet blockchains
Circle TEST_API_KEY keys can only create wallets on testnet blockchains (e.g., `SOL-DEVNET`, `ETH-SEPOLIA`), not mainnet (`SOL`, `ETH`). The API returns HTTP 400 with code 156006. Always check `api_key.startswith("TEST_API_KEY")` and use the corresponding testnet chain. LIVE_API_KEY uses mainnet chains.

### Circle W3S: Destination wallets need an ATA for USDC transfers
When transferring USDC on Solana via Circle W3S, the destination wallet must have an Associated Token Account (ATA) for the USDC token. If it doesn't, Circle's paymaster may refuse with `PAYMASTER_SOL_ATA_CREATION_NOT_ALLOWED`. Fix: fund the destination address with SOL + USDC via faucet (testnet) or ensure it has received USDC before. The `_resolve_chain()` method should auto-map to testnet chains for TEST_API_KEY.

### Bambu access_code vs api_key env vars
Bambu printers use an `access_code` (not the same as an API key). When building env-var config fast paths, don't reuse the same env var (`KILN_PRINTER_API_KEY`) for both `api_key` and `access_code` fields. Use `KILN_PRINTER_ACCESS_CODE` for Bambu access codes. DO NOT fall back to `KILN_PRINTER_API_KEY` — these are semantically different credential types and cross-contamination can cause auth failures or send wrong credentials to wrong backends.

## Hardware / Safety
<!-- Physical printer safety, G-code validation, temperature limits, destructive operations -->

### Preflight checks must be enforced, not optional
If `start_print()` doesn't call `preflight_check()` internally, agents WILL skip it. Safety-critical validation must be mandatory with NO opt-out. The original `skip_preflight=True` parameter was removed entirely — even an "advanced user" bypass is a security hole because agents will discover and use it.

### Path traversal in save/write operations
Any function that accepts a file path from an agent/user and writes to disk is a path traversal risk. Always resolve to absolute path (`os.path.realpath()`), then check it starts with an allowed prefix (home dir, temp dir). Use `tempfile.gettempdir()` resolved through `os.path.realpath()` for cross-platform temp dir detection — macOS `/tmp` resolves to `/private/tmp` and pytest fixtures use `/private/var/folders/`.

### Lock ordering prevents deadlocks
Never emit events (which trigger callbacks) while holding a lock. Callbacks may try to acquire the same lock → deadlock. Pattern: collect event data inside the lock, release the lock, THEN publish events. Applied to `materials.py:deduct_usage()` where `_emit_spool_warnings()` was called inside `with self._lock`.

### Bambu A-series sends UPPERCASE state values
A1/A1 mini printers send `gcode_state` as "RUNNING", "IDLE", "PAUSE" (all caps), unlike X1C/P1S which send lowercase. Always `.lower()` normalize `gcode_state` before matching. Also applies to MQTT `command` field — use case-insensitive comparison for all Bambu string enums.

### Every code path that calls `adapter.start_print()` must run preflight
The `start_print()` MCP tool correctly enforces `preflight_check()`, but composite tools (`slice_and_print`, `download_and_upload`, `generate_and_print`) were calling `adapter.start_print()` directly — bypassing preflight entirely. Always route through the safety gate, even in convenience/shortcut tools. If you add a new tool that starts a print, search for "adapter.start_print" and ensure every call site has a preceding `preflight_check()`.

### Bambu `cancelling` should map to CANCELLING not BUSY
The Bambu adapter mapped `"cancelling"` gcode_state to `PrinterStatus.BUSY` instead of `PrinterStatus.CANCELLING`. Since OctoPrint correctly maps to `CANCELLING`, agents checking for the cancel state got inconsistent behavior across adapters. Always check that new state values map to the most specific enum variant available.

### REST API tier filtering must happen at both listing AND execution
The REST API `_list_tool_schemas()` accepted a `tier` parameter but never used it — all tools were returned regardless. Worse, the tool execution endpoint had no tier check at all. Tier filtering must happen at both the discovery layer (what tools the client sees) AND the execution layer (what tools the client can call). Otherwise tier restrictions are purely cosmetic.

### Use timing-safe comparison for auth tokens
Bearer token comparison in REST API used `!=` which is vulnerable to timing side-channel attacks. Always use `hmac.compare_digest()` for secret/token comparisons. This is a one-line fix that prevents byte-by-byte brute-force attacks.

### Bambu A-series uses implicit FTPS (port 990), not STARTTLS
A1/A1 mini requires implicit TLS on port 990 — the socket must be wrapped in TLS immediately on connect, before the FTP greeting. Standard `ftplib.FTP_TLS` uses explicit STARTTLS (connect plain, then upgrade). Requires a custom `_ImplicitFTP_TLS` subclass that wraps the socket in `connect()` and reuses the TLS session on data channels via `ntransfercmd()`.

### Never auto-print generated or unverified models
3D printers are delicate hardware. Misconfigured or malformed models (especially AI-generated ones) can cause physical damage — jammed nozzles, broken beds, stripped gears. Default to uploading only, require explicit `start_print` call. Provide opt-in toggles (`KILN_AUTO_PRINT_MARKETPLACE`, `KILN_AUTO_PRINT_GENERATED`) rather than opt-out. Surface these settings early in setup so users make a conscious decision.

### Print confirmation requires MQTT polling, not just command success
Sending a print command to Bambu via MQTT succeeds even if the printer doesn't actually start (e.g., wrong file path, lid open). Must poll `gcode_state` via MQTT to confirm the printer transitions to an active state. Without this, `start_print()` returns success while the printer sits idle.

### Auto-recorded outcomes must never overwrite agent-curated data
The scheduler auto-records outcomes on job completion/failure to grow the learning DB passively. Critical design: always check `get_print_outcome(job_id)` before saving — if an agent already recorded a curated outcome (with quality_grade, failure_mode, settings), the auto-recorded version (which lacks these) must not overwrite it. Set `agent_id="scheduler"` to distinguish auto vs curated data. The entire auto-record path must be wrapped in try/except — a persistence failure must never crash the scheduler.

### Preflight advisory checks must never block prints
Learning-database-driven warnings in `preflight_check()` must always set `"passed": True`. If outcome data says a material has 0% success rate on a printer, that's valuable information for the agent — but the decision to proceed must remain with the agent. Mark advisory checks with `"advisory": True` so agents/UIs can distinguish warnings from blocking failures. Also: wrap the entire learning query in try/except so a DB error doesn't break preflight for printers without outcome history.

### LICENSE_STRATEGY.md

# Kiln — License Strategy

**Decision date:** 2026-02-14
**Decided by:** Adam + Chris

## Decision: Open Core (MIT core, proprietary platform later)

### Why MIT

Chris nailed it: trust is the adoption gate. Nobody installs closed-source software that:
- Sends G-code to their expensive printer
- Sits between their AI agent and their hardware
- Has access to sensitive/private agent data

The core **must** be open source for adoption to work. This isn't a concession — it's the growth strategy.

### What's MIT (this repo — `kiln`)

Everything that touches the printer, the agent, or runs locally:

- All printer adapters (OctoPrint, Moonraker, Bambu, Prusa Connect, future ones)
- All marketplace adapters (Thingiverse, MyMiniFactory, Cults3D)
- G-code safety validator + safety profiles
- Slicer integration + slicer profiles
- Printer intelligence database
- MCP protocol layer + all tool definitions
- CLI tool (octoprint-cli)
- Pipelines (quick_print, calibrate, benchmark)
- Agent loop / OpenRouter integration
- Persistence layer (SQLite, job history, agent memory)
- Single-printer and multi-printer local use — full functionality, no restrictions

### What's proprietary (future separate repo — `kiln-platform`)

Enterprise/cloud features that only matter at scale or as a hosted service:

- Hosted/cloud API (multi-tenant)
- Auth + API key management (for hosted service)
- Billing/fee tracking (for hosted service)
- Enterprise fleet features TBD

**This repo does not exist yet.** Don't build it until there's real demand from fleet operators.

### Why separate repos (not monorepo split)

- Clean licensing — no confusing per-file headers
- Contributors know exactly what they're contributing to (MIT, period)
- No ambiguity on PyPI about what license the package has
- Easier to communicate: "Kiln is MIT. Full stop."

### What this means for USC partnership

Students contribute to a genuinely MIT-licensed open-source project. No asterisks, no "well actually it's source-available." Their contributions are real OSS on their resume.

### What this means for adoption

Users can read every line of code that touches their printer or their agent's data. Chris's point: "there's zero chance I'd ever install an openclaw tool that wasn't open source." Same applies to Kiln.

### Future considerations

- If fleet operators emerge as a market, build `kiln-platform` as a separate product
- Talk to actual fleet operators before designing the proprietary layer
- The paid product sells convenience and scale, not access — users are already past the trust barrier from running the open core

### LONGTERM_VISION_TASKS.md

# Longterm Vision: Multi-Device Manufacturing

> Parked here until 3D printing is fully conquered. These are real opportunities worth pursuing once the core product is stable and generating revenue.

---

## The Thesis

Agents don't care what the machine is. "Turn this design into a physical object" is the same workflow whether it's FDM filament, UV resin, a laser on acrylic, or a CNC bit in aluminum. Kiln already has the adapter abstraction, safety profile system, and fulfillment brokering that generalizes to all of these. Expanding to new device types turns Kiln from "3D printer controller" into "the manufacturing runtime for AI agents" — a much larger market with a real moat.

The moat is the adapter ecosystem. Every new device type creates network effects: agents trained against Kiln's tools work across more machines, more users adopt Kiln, more community adapters get built, and Kiln becomes the default manufacturing abstraction layer. Nobody else is building this.

## Device Types (Priority Order)

### 1. Resin / SLA Printers

**Why first:** Smallest delta from FDM. Same "upload file, start print, monitor, finish" workflow. The adapter pattern ports almost directly.

**Target hardware:**
- Formlabs (Form 3/4) — REST API via Dashboard, fleet management built in
- Prusa SL1S — Prusa Connect support (Kiln already has Prusa Connect adapter for FDM)
- Elegoo Saturn / Anycubic Photon — ChiTuBox or community firmware with network APIs
- Phrozen — Growing market share, USB/network API

**Safety model differences from FDM:**
- UV exposure time validation (under-curing = weak parts, over-curing = brittleness)
- Resin toxicity warnings — agent should flag when ventilation or PPE is needed
- Wash and cure cycle management — post-processing is mandatory, not optional
- Vat level monitoring — resin runs out mid-print = ruined build plate
- Temperature sensitivity — resin viscosity changes with ambient temp, affects print quality
- No thermal runaway risk (no heated bed/nozzle), but UV LED lifespan tracking matters

**Monetization angle:** Resin prints are higher value per-unit (jewelry, dental, miniatures). Fulfillment brokering margins are better. Formlabs materials are expensive — material recommendation and cost optimization tools have real value.

**Estimated effort:** 2-3 weeks for a Formlabs adapter + safety profiles, assuming hardware access. Could ship Prusa SL1 support even faster since the Connect API is already integrated.

---

### 2. Laser Cutters

**Why second:** Different enough from 3D printing to prove the "multi-device" story, but control interfaces are well-documented. Opens flat-stock manufacturing: signage, enclosures, packaging, architectural models.

**Target hardware:**
- Glowforge — Cloud API (controversial, but huge user base)
- Epilog — Serial/Ethernet control, common in makerspaces and universities
- K40 (Chinese CO2 lasers) — K40 Whisperer is open-source, massive hobbyist market
- xTool — Growing consumer brand with network API
- LightBurn-compatible lasers — LightBurn CLI covers dozens of laser brands

**Safety model (significantly different from 3D printing):**
- Material safety database — some materials release toxic fumes when laser-cut (PVC = chlorine gas, polycarbonate = bisphenol A). Agent MUST refuse to cut dangerous materials.
- Ventilation interlock — agent should verify exhaust is running before starting
- Fire risk — laser + flammable material = real fire hazard. Unattended operation needs active monitoring.
- Power/speed validation — too much power = fire, too little = incomplete cut. Per-material profiles are mandatory.
- Focus distance — wrong focal length = poor cuts and wasted material
- Eye safety — no direct safety control, but agent should warn about laser classes

**Monetization angles:**
- Material sourcing — Kiln could broker material orders (acrylic sheets, plywood, leather) alongside cut jobs. Partnership with material suppliers.
- Outsourced cutting — Ponoko, SendCutSend, and OSH Cut all have APIs for outsourced laser/waterjet cutting. Same fulfillment brokering model as 3D printing.
- Design optimization — nesting algorithms to minimize material waste. Real cost savings for production runs.

**Estimated effort:** 3-4 weeks for a LightBurn CLI adapter + material safety database. The safety model is the hard part — the material toxicity database needs to be comprehensive and correct.

---

### 3. CNC Routers / Mills

**Why last:** Highest value but highest complexity. CNC parts are expensive ($50-500+ per part), so fulfillment brokering revenue is significant. But the safety model is the most demanding of any device type.

**Target hardware:**
- Grbl-based machines — Shapeoko, X-Carve, Onefinity. Grbl is open-source, serial protocol, huge hobbyist base.
- LinuxCNC — Professional-grade open-source CNC controller. Well-documented API.
- Carbide Motion (Carbide 3D) — Integrated controller for Shapeoko/Nomad. Less API access but huge market.
- Masso — Growing in prosumer CNC. Ethernet control.
- Haas (longterm) — Industrial CNC with well-documented API. The "enterprise" play.

**Safety model (most complex):**
- Feeds and speeds validation — wrong parameters = tool breakage, workpiece damage, or machine damage. Per-material, per-tool, per-machine limits are critical.
- Tool breakage detection — vibration/current monitoring if hardware supports it, or vision-based detection
- Workholding verification — loose workpiece = projectile. Agent should confirm workholding before spindle start.
- Spindle speed limits — per-material RPM ranges. Aluminum vs. wood vs. plastics are completely different.
- Depth of cut limits — too aggressive = stalled spindle or broken tool
- Coolant/chip evacuation — dry cutting aluminum = fire risk. Agent should verify coolant system is active for metals.
- Emergency stop integration — CNC failures are more dangerous than 3D print failures. E-stop must be wired into the safety system, not just software.
- Tool length offset verification — wrong tool offset = crashed spindle into workpiece/table

**Monetization angles:**
- Fulfillment brokering is the big one. CNC parts through Xometry, Protolabs, or Fictiv are $50-500+. 5% of a $200 CNC order is $10 per job vs. $0.50 on a typical FDM fulfillment order.
- Toolpath optimization — CAM is hard. If Kiln can recommend feeds/speeds or optimize toolpaths, that's real value.
- Tool wear tracking — predict when tools need replacement based on cut history. Saves money on broken tools and scrapped parts.

**Estimated effort:** 6-8 weeks for a Grbl adapter + safety profiles + feeds/speeds database. The safety model alone is probably 3 weeks. This one should not be rushed.

---

## The Compound Play

Once all four device types are supported, Kiln can do something nobody else offers: **multi-device job decomposition.** An agent that needs to build an enclosure can:

- Laser-cut the flat panels from acrylic
- CNC the aluminum mounting brackets
- FDM the internal cable guides and spacers
- SLA the light pipes and cosmetic parts

All routed to the right machines, with material-appropriate safety checks, sliced/CAM'd correctly, and tracked through a single job queue. That's a manufacturing workflow that currently requires a human project manager coordinating across multiple tools and services.

## Testing Strategy

Hardware access is the main blocker. Realistic paths:

### USC Baum Family Maker Space (BFMS) — Primary Target

BFMS covers **every device category** in this roadmap with exact target hardware. Full equipment inventory verified Feb 2025:

**FDM Printers (immediate Kiln testing):**
| Device | Count | Kiln Value |
|--------|-------|------------|
| Prusa MK4 | 6 | Fleet/queue testing — 6 identical printers for multi-printer scheduling, Prusa Connect adapter validation |
| Prusa Pro HT90 | 1 | High-temp material profiles (ABS, ASA, PCCF, PA), delta kinematic edge cases |
| Markforged X7 | 1 | Continuous fiber reinforcement (Onyx, carbon fiber, Kevlar) — exotic material safety profiles |
| Stratasys F900 | 1 | Industrial FDM (36"x24"x36" build volume) — tests slicing pipeline at extreme scale |
| Stratasys F370 | 1 | Mid-size industrial FDM — ABS/PC/Nylon materials |

**SLA/Resin (longterm priority #1):**
| Device | Kiln Value |
|--------|------------|
| FormLabs Form 3L | Named target hardware — large-format SLA, REST API via Dashboard, resin safety profile development |

**Laser Cutters (longterm priority #2):**
| Device | Location | Kiln Value |
|--------|----------|------------|
| Universal Laser Systems VLS6.75 | BFMS Advanced Fab Lab | CO2 laser, 18"x32" cut area — material safety database testing, power/speed profile development |
| Full Spectrum H-Series 20x12 | BME Innovation Space (DRB B18) | Second laser brand — cross-vendor adapter validation, 45W |

**CNC / Subtractive (longterm priority #3):**
| Device | Kiln Value |
|--------|------------|
| Haas VF-2SS milling center | Named target hardware ("the enterprise play") — industrial CNC with documented API, feeds/speeds validation |
| OMAX 5555 waterjet | Not in current plan but extends multi-device decomposition — cuts metal/stone that CNC and laser can't |
| 3x Bridgeport mills + 3x lathes | Manual machines, less automatable, but useful for understanding CNC workflows and safety models |

**Support Equipment:**
| Device | Kiln Value |
|--------|------------|
| Omegasonics OMG-4030 ultrasonic cleaner | Post-processing pipeline for SLA — wash/cure cycle management testing |

**Why BFMS is the single best testing partner:** One location, one relationship, covers all four device categories with the exact brands named in this roadmap. The six Prusa MK4s alone are a fleet-testing goldmine. No other single facility maps this cleanly to the Kiln hardware roadmap.

### USC BME Innovation Space (DRB B14)

Secondary facility, useful for cross-validation:
- **Ultimaker S5** (dual extruder) + **Ultimaker 2+** — different firmware ecosystem from Prusa/Stratasys, dual-extruder testing
- **Full Spectrum H-Series laser** (DRB B18) — second laser brand for adapter portability testing

### USC Smaller Labs (Niche Value)

- **SMRL** — Formlabs Form 1, MakerBot Replicator 2X, Longer Orange 10 (DLP). Older gear but useful for testing adapter backward-compatibility with legacy hardware and budget DLP printers.
- **Keck 3D Printing Lab** (medical school) — biomedical printing. Niche, but if Kiln ever targets dental/medical verticals, this is the access point.

### USC Iovine and Young Academy
More product/design focused, but has similar equipment and students who'd appreciate shipping real software.

### Other LA Universities
- **UCLA, CalTech, ArtCenter** — all have fabrication labs with equipment access for collaborative projects. Secondary targets if USC partnership doesn't materialize.

### Makerspaces
- **Maker City LA, Crashspace (Culver City), CRASH Space** — Monthly memberships ($50-150/mo). A month or two during active development gets hands-on testing time. Cheaper than buying hardware.

### Remote / API-First Testing
- For SLA and CNC, the **fulfillment adapter path** (Craftcloud, Sculpteo, Xometry) can be developed and tested purely via API — no hardware needed. Only the local machine control adapter needs physical access.
- **Simulation-first development** — Build adapters against mock backends (like the existing test suite does for OctoPrint/Moonraker). The adapter interface, safety profiles, and MCP tools can all be developed and tested without hardware. ~80% of the work can happen before touching a real machine.

### Manufacturer Dev Programs
- **Formlabs** — Has developer relations. Pitch Kiln as open-source fleet management integration. Possible loaner hardware.
- **Carbide 3D** — Small company, responsive to community. Shapeoko/Nomad are popular in the maker space.
- **xTool** — Actively building developer ecosystem for their laser cutters.

### Sequencing
1. Build adapters against simulated backends (no hardware needed)
2. Test fulfillment/brokering path via existing APIs (no hardware needed)
3. Get hardware access for final integration testing (university, makerspace, or loaner)
4. Ship adapter as "beta" with community testing before marking stable

### USC-Specific Testing Phases

**Phase 0 — Now (FDM, no new adapters needed):**
- Test Prusa Connect adapter against the 6x Prusa MK4 fleet at BFMS
- Validate fleet scheduling, queue management, and multi-printer job distribution
- Test high-temp safety profiles on Prusa Pro HT90 (ABS, ASA, PA, PCCF)
- Test exotic material safety on Markforged X7 (carbon fiber, Kevlar reinforcement)
- Stress-test slicing pipeline with large-format Stratasys F900 builds

**Phase 1 — SLA (first new device type):**
- Build Formlabs adapter against simulated backend
- Integration test on BFMS Form 3L — the exact hardware listed as target
- Develop resin safety profiles (UV exposure, toxicity warnings, wash/cure cycles)
- Test post-processing pipeline using the Omegasonics ultrasonic cleaner

**Phase 2 — Laser Cutters (second device type):**
- Build LightBurn CLI or ULS-native adapter against simulated backend
- Integration test on BFMS VLS6.75 (CO2 laser)
- Cross-validate on BME Full Spectrum H-Series (different brand, same adapter interface)
- Build and validate material toxicity database — this is the hard part and needs real-world testing

**Phase 3 — CNC (third device type):**
- Build Haas adapter against simulated backend (Haas API is well-documented)
- Integration test on BFMS Haas VF-2SS — the exact machine called out as "enterprise play"
- Develop feeds/speeds database with real cutting tests
- Explore OMAX 5555 waterjet as bonus device type for multi-device decomposition demo

---

## When to Start

**Not yet.** Prerequisites before expanding to new device types:

- [ ] Kiln 3D printing is stable with paying Pro/Business users
- [ ] Safety system is battle-tested (no incidents, guardrails proven in production)
- [ ] Adapter pattern is validated across all four 3D printer backends (OctoPrint, Moonraker, Bambu, Prusa Connect)
- [ ] Community is active enough to contribute adapters and test on diverse hardware
- [ ] Revenue from 3D printing fulfillment brokering validates the business model

Once those boxes are checked, SLA is the natural next step — smallest risk, closest to existing code, highest overlap with current users.

### PROMPT_GUIDE.md

# How to Give Claude Good Prompts

This guide helps Adam write prompts that let Claude work autonomously and deliver finished results.

## The Walk-Away Prompt Formula
A prompt that lets you walk away includes:
1. **What** — the outcome, not the steps ("users can filter jobs by status" not "add a filter function")
2. **Where** — which module/file it belongs in, or "follow existing patterns"
3. **Quality bar** — "with tests" / "with error handling" / "update docs"
4. **Constraints** — anything non-obvious ("don't change the API contract" / "must work offline")

## Examples of Walk-Away Prompts

**Good** (can walk away):
> "Add a `get_print_history` MCP tool that returns the last N print outcomes from the persistence layer. Follow the pattern in `get_printer_status`. Include tests. Update the MCP tools table in README."

**Good** (can walk away):
> "The Bambu adapter doesn't handle the 'finishing' gcode_state — it falls through to UNKNOWN. Map it to BUSY. Add a test case. Check if moonraker has the same gap."

**Okay** (might need one round of clarification):
> "Add print history to the CLI"

**Bad** (will require back-and-forth):
> "Make the history feature better"

## What Makes Claude Ask Questions
Claude will interrupt you when:
- The requirement has two equally valid interpretations
- No reference implementation exists for this type of change
- The change would break an existing API contract
- Safety-critical decisions are involved

**To minimize interruptions:** Be specific about the outcome, point to a reference pattern, and state constraints upfront. The more context in the prompt, the less Claude needs to ask.

### SWARM_GUIDE.md

# Kiln — Agent Swarm System Guide

**Version:** 1.0
**Date:** February 10, 2026
**Author:** Adam Arreola + Claude

---

## What Is This?

This is the development system for Kiln. It gives Claude Code a structured operating framework with crash-prevention rules, quality gates, and the ability to split work across parallel agent teammates.

The system has ~400 lines across 12 files. It provides: Hard Laws (safety rules that prevent printer damage and data loss), automated quality gates (linting, build checks, learning loop), and slash commands for dispatching work to parallel agent teams.

---

## System Architecture

```
+---------------------------------------------------+
|  CLAUDE.md  (Universal Rules - every session)      |
|  Hard Laws, git workflow, build rules,             |
|  communication style, swarm decisions.             |
+-------------------------+-------------------------+
                          |
+-------------------------v-------------------------+
|  .claude/skills/  (Slash Commands)                |
|  /debug          - Solo focused investigation      |
|  /swarm-debug    - Parallel whitehat audit         |
|  /swarm-feature  - Build features with a team      |
|  /swarm-bugbash  - Fix multiple bugs in parallel   |
|  /swarm-release  - Coordinate a release            |
+-------------------------+-------------------------+
                          |
+-------------------------v-------------------------+
|  .dev/roles/  (Slim Role References)              |
|  LOGIC.md, INTERFACE.md, QA.md, INTEGRATION.md    |
|  ~20 lines each. Used in teammate spawn prompts.  |
+-------------------------+-------------------------+
                          |
+-------------------------v-------------------------+
|  .dev/LESSONS_LEARNED.md  (Technical Patterns)    |
|  Grows automatically. Hard-won bug fixes.          |
|  Consulted when hitting unfamiliar issues.         |
+---------------------------------------------------+
```

**Automated enforcement** (runs without you thinking about it):
- `.claude/settings.json` runs `py_compile` on every Python file edit
- `.claude/settings.json` blocks session exit with a 4-part quality gate:
  1. **Build check** — Were Python edits verified?
  2. **Learning check** — If you corrected Claude, did it file the lesson to LESSONS_LEARNED.md?
  3. **Quality check** — Are changes root-cause fixes (not band-aids)? Minimal blast radius?
  4. **Self-challenge check** — Did Claude self-critique before presenting non-trivial work?

---

## Getting Started

### Prerequisites
- [Claude Code](https://claude.ai/claude-code) installed
- Python 3.10+ with both packages installed: `pip install -e ./kiln && pip install -e ./octoprint-cli`

### Your First Session
Just open Claude Code in the Kiln repo. CLAUDE.md loads automatically. The hooks in `.claude/settings.json` are active. You don't need to do anything special.

For a normal task (fix a bug, add a feature, investigate an issue), just describe what you want. Claude follows the rules in CLAUDE.md automatically.

For structured workflows, use the slash commands below.

---

## Quick Reference: All Commands

| Command | Type | When to Use |
|---------|------|-------------|
| `/debug` | Solo | Focused investigation on one bug or one area. Sequential phases. |
| `/swarm-debug` | Team (3-5 agents) | Broad audit of a subsystem. Parallel whitehat stress testing. |
| `/swarm-feature` | Team (2-4 agents) | Building a feature that spans multiple files/layers. |
| `/swarm-bugbash` | Team (1 per bug) | Fixing 3+ independent bugs in parallel. |
| `/swarm-release` | Team (3 agents) | Preparing a tagged release. |

---

## Command Details

### /debug — Solo Investigation

**What it does:** One Claude session systematically investigates a bug, then stress-tests the surrounding area like a whitehat tester.

**Phases:**
1. Context Lock — checks git branch, status, recent commits
2. Bug Investigation — traces end-to-end through all layers (MCP tool -> server.py -> adapter -> HTTP -> printer API)
3. Whitehat Stress Test — checks data flow, edge cases, security, adapter contracts, MCP layer
4. Report — severity-rated findings, auto-fixes CRITICAL/HIGH

**Example prompts:**
```
/debug The OctoPrint adapter returns UNKNOWN state when printer is heating

/debug Audit the entire upload flow for error handling gaps

/debug (no specific bug - just audit whatever I changed recently)
```

**Best for:** Single bug, single file area, focused investigation. When you want depth over breadth.

---

### /swarm-debug — Parallel Whitehat Audit

**What it does:** Spawns up to 5 specialist teammates that simultaneously audit different dimensions of your code.

**Teammates spawned:**
| Teammate | Checks |
|----------|--------|
| data-flow | API response parsing, type coercion, dataclass completeness, state mapping |
| edge-cases | Printer offline, mid-operation conflicts, empty responses, concurrent calls, retry exhaustion |
| security | Credential exposure, path traversal, G-code safety, config permissions, input validation |
| adapter-contract | Abstract method coverage, return types, error handling, state enum exhaustiveness |
| mcp-layer | Tool registration, response format, error propagation, lazy init safety |

(adapter-contract and mcp-layer only spawn if relevant to the scope)

**Example prompts:**
```
/swarm-debug Audit the entire OctoPrint adapter end-to-end

/swarm-debug Full security audit before release

/swarm-debug Stress test the MCP server layer
```

**Best for:** Broad scope, pre-release audits, post-refactor validation. When you want breadth and thoroughness.

---

### /swarm-feature — Build a Feature

**What it does:** The lead breaks down your feature into tasks, spawns specialist teammates with strict file ownership, and coordinates integration.

**Teammates spawned:**
| Teammate | Owns | Forbidden |
|----------|------|-----------|
| logic | `kiln/src/kiln/printers/**`, `server.py` (handlers) | `octoprint-cli/**` |
| interface | `octoprint-cli/**`, `server.py` (tool defs) | `kiln/src/kiln/printers/**` |
| integration | New adapter files, adapter registry | `octoprint-cli/**` |
| qa | `*/tests/**` (read access to everything) | — |

Not all are always needed. If your feature doesn't touch external APIs, no integration teammate is spawned.

**Example prompts:**
```
/swarm-feature Add a Klipper/Moonraker adapter with full PrinterAdapter implementation

/swarm-feature Add job queue support - queue multiple print jobs and execute sequentially

/swarm-feature Add fleet management - discover and manage multiple printers
```

**Best for:** Multi-file features where logic, interface, and possibly integration work can happen in parallel without editing the same files.

---

### /swarm-bugbash — Parallel Bug Fixing

**What it does:** Takes a list of bugs, assigns one teammate per bug (or bug group if they share files), and fixes them all in parallel.

**How file conflicts are avoided:** If two bugs affect the same file, they go to the SAME teammate and are fixed sequentially. Different files = different teammates = parallel.

**Example prompts:**
```
/swarm-bugbash Fix these 4 bugs:
1. State mapping returns UNKNOWN for heating state in OctoPrint adapter
2. upload_file doesn't validate file extension
3. CLI --json mode missing from preflight command
4. Config file created with world-readable permissions

/swarm-bugbash Find and fix all # TODO stubs in critical paths

/swarm-bugbash Fix all type annotation issues across the codebase
```

**Best for:** Clearing a batch of known issues fast. Bug triage days. Pre-release cleanup.

---

### /swarm-release — Release Pipeline

**What it does:** Coordinates version bumping, content updates, and validation in parallel, with validation gating the final tag.

**Teammates spawned:**
| Teammate | Tasks |
|----------|-------|
| version | Bump version in pyproject.toml + __init__.py for both packages |
| content | Update changelog (append only), README, docs |
| validation | py_compile all files, run pytest, scan for TODOs, verify adapter completeness |

**Critical rule:** Validation MUST pass before the lead creates the git tag. This is a hard dependency.

**The lead does NOT push to remote.** You decide when to push.

**Example prompts:**
```
/swarm-release Prepare v0.2.0 for PyPI

/swarm-release Bump to v1.0.0 and validate everything

/swarm-release Quick release - just bump patch version and validate
```

**Best for:** Any tagged release. Ensures nothing ships broken.

---

## Decision Guide: When to Swarm vs Solo

| Situation | Use |
|-----------|-----|
| One bug in one file | Just fix it (no command needed) |
| One bug, want thorough investigation | `/debug` |
| Audit a whole subsystem | `/swarm-debug` |
| Small feature, 1-2 files | Just build it (no command needed) |
| Feature spanning 3+ files | `/swarm-feature` |
| One bug to fix | Just fix it |
| 3+ independent bugs | `/swarm-bugbash` |
| Preparing a release | `/swarm-release` |

**Rule of thumb:** If teammates would need to edit the same file, don't swarm. Use solo with sequential edits.

---

## Built-In Behaviors (You Get These for Free)

These are baked into CLAUDE.md and enforced automatically. You don't invoke them — they're always active.

### Self-Improvement Loop (Learning Reflex)

When Claude makes a mistake and you correct it, Claude is required to:
1. Immediately append the pattern to `.dev/LESSONS_LEARNED.md`
2. Write it as a reusable rule (what went wrong, why, the correct pattern)
3. This is enforced by the Stop hook — Claude can't finish a session without filing the lesson

**What this means for you:** Every correction you make becomes permanent institutional knowledge. Claude won't make the same mistake twice across sessions. The more you correct, the smarter the system gets.

**Triggers:** You say "no, that's wrong" / "actually you should..." / a fix takes multiple attempts / a test fails for a non-obvious reason.

### Self-Challenge Gate

Before presenting any non-trivial work, Claude runs a mandatory self-check. If any check fails, it **iterates silently** until it passes — you never see the rough draft.

The checks:
1. Code valid? (imports, syntax, types)
2. Root cause addressed (not a band-aid)?
3. Minimal blast radius (only necessary files touched)?
4. Edge cases handled (None, empty, offline printer, timeout)?
5. Simpler solution exists?
6. **Staff engineer test:** Would a senior infrastructure engineer approve this on first review?

### Code Discipline

Claude follows these principles on every code change:
- **Root causes only** — No band-aid fixes.
- **Minimal blast radius** — Only touches what's necessary.
- **Simplicity first** — Prefers the simplest correct solution.

### Subagent Strategy

Claude uses lightweight subagents (not full swarm teammates) to keep its main context window clean:
- **Research tasks** — Grepping across the codebase, reading multiple files
- **Parallel hypotheses** — Multiple possible causes investigated simultaneously
- **One task per subagent** — Focused and specific

You don't need to tell Claude to use subagents. It does this automatically.

---

## Hard Laws (Always Enforced)

These are in CLAUDE.md and apply to every session and every teammate. They exist because violating them can cause real hardware damage or data loss.

1. **Printer Safety First** — Pre-flight checks mandatory. Confirm before destructive ops. Validate G-code.
2. **Adapter Interface Contract** — All adapters implement ALL abstract methods. Return correct types. Handle failures gracefully.
3. **Error Boundary Discipline** — Network calls always wrapped. Structured error responses. No silent failures.
4. **Configuration Safety** — No hardcoded credentials. Validate config on load. Check file permissions.
5. **No-TODO Critical Paths** — Print submission, upload, temperature, G-code, auth — fully implemented or error-stubbed.
6. **Type Safety at Boundaries** — Normalize external data. Validate before forwarding. Enum exhaustiveness.

---

## File Reference

| File | Purpose | When to Consult |
|------|---------|-----------------|
| `CLAUDE.md` | Universal workflow rules | Auto-loaded every session |
| `.dev/LESSONS_LEARNED.md` | Technical patterns & bug fixes | When hitting unfamiliar issues |
| `.dev/SWARM_GUIDE.md` | This file — system guide | When learning the system |
| `.dev/roles/LOGIC.md` | Logic teammate constraints | When customizing a logic teammate |
| `.dev/roles/INTERFACE.md` | Interface teammate constraints | When customizing an interface teammate |
| `.dev/roles/QA.md` | QA teammate constraints | When customizing a QA teammate |
| `.dev/roles/INTEGRATION.md` | Integration teammate constraints | When customizing an integration teammate |

---

## Tips

- **Correct Claude aggressively.** Every correction gets filed to LESSONS_LEARNED.md by the self-improvement loop. The more you correct, the smarter it gets across sessions.
- **Check LESSONS_LEARNED.md periodically.** It grows automatically. You can edit/clean it up anytime.
- **The Stop hook is your safety net.** It blocks Claude from finishing if it forgot to verify code, file a lesson, or if the fix looks like a band-aid. You'll see the block reason and can override if needed.
- **Swarms use more tokens** than solo sessions. For quick fixes, just ask Claude directly without invoking a skill.
- **Agent teams are experimental.** If a teammate stops unexpectedly, tell the lead to spawn a replacement.
- **You can always override.** These skills are guidelines for Claude, not constraints on you. Tell Claude to do something differently and it will.

### TASKS.md

# Kiln — Open Tasks

Prioritized backlog of features and improvements.

## Board Review — Remaining Gaps (2026-02-13)

Gaps identified during the 4-judge board review (Orfalea, Bass, Andreessen, Huang). Round 1+2 fixes raised average from 69.5→82.0. These are what's left.

### Can Be Knocked Out (No Human Input Needed)

- ~~**Decompose server.py monolith — migrate tool groups to plugins**~~ ✅ Done (2026-02-13). Extracted 4 tool groups (~1,400 lines) into plugins: `learning_tools.py`, `queue_tools.py`, `network_tools.py`, `consumer_tools.py`. server.py down from 11K→9,634 lines. Critical tools (printer, safety, billing, fleet) remain in server.py.
- ~~**Community safety profile contribution mechanism**~~ ✅ Done (2026-02-13). `validate_safety_profile()`, `add_community_profile()`, `export_profile()`, `list_community_profiles()` added to `safety_profiles.py`. Community profiles stored in `~/.kiln/community_profiles.json`, override bundled profiles. 2 new MCP tools: `add_safety_profile`, `export_safety_profile`. 45 tests.
- ~~**Load & chaos test suite**~~ ✅ Done (2026-02-13). `test_load_chaos.py` with 15 tests: queue stress (100 jobs/10 threads), event bus flood (1000 events), adapter chaos (random failures), scheduler contention (race conditions), async bus pressure testing.
- **Continue server.py decomposition** — In progress (2026-02-17). Extracting marketplace, generation, fulfillment, and monitoring tools to get server.py under 7K.
- **Async I/O in adapter hot paths** — In progress (2026-02-17). Adding async wrappers to key adapter methods (get_state, start_print). Addresses Huang #5.

### Requires Human Input / Deferred

- ~~**Finish Craftcloud integration once they reply to partner email**~~ ✅ Done (2026-02-18). See COMPLETED_TASKS.md.

- **Re-integrate 3DOS once API is confirmed** — All public-facing references to "3DOS" have been replaced with generic "distributed network (coming soon)" phrasing across README, LITEPAPER, WHITEPAPER, PROJECT_DOCS, THREAT_MODEL, DEPLOYMENT, blog post, and FAQ. Do not restore 3DOS branding until we have the API key and have confirmed the partnership with the 3DOS founder. To find every spot when ready: search for `coming soon` and `distributed.*network` across those files — it's a clean find-and-replace back to "3DOS" at each location. Deferred until partnership is confirmed.

- **TAM / venture-scale narrative** — Marc Andreessen #4. Business strategy: how does 5% platform fee + $29-99/mo subscriptions reach venture scale? Need to articulate the TAM story.
- **ToS / liability for AI-initiated physical damage** — Marc Andreessen #6. `terms.py` tracks ToS versions but actual legal language for AI-initiated damage liability needs counsel. Deferred — do later.
- ~~**Real hardware integration testing evidence**~~ ✅ Done (2026-02-17). Chris (Bambu A1 Mini) and Dillon (Prusa) both completed tests and sent photos + videos. Content from their tests to be used for social/demo materials.
- **3DOS webhook depth vs polling cost** — Bass #1. Chris said webhooks are expensive for agents. Current approach: event bus + REST polling. 3DOS is one of several fulfillment options — not a critical dependency. Tackle later.

## Post-Test Improvements (2026-02-13)

Based on Chris's overnight Bambu print test. Kiln's tool layer works — issues were agent-side (OpenClaw) and Bambu-specific. These improvements reduce agent-side friction.

### Done

- ~~**Camera snapshot diagnostic errors**~~ ✅ Done (2026-02-13). All three adapters (Bambu, OctoPrint, Moonraker) now raise `PrinterError` with specific diagnostic messages instead of silently returning `None`. Agent gets "ffmpeg not installed", "RTSP timed out", "HTTP 404 — check mjpg-streamer", "no webcams configured in Moonraker", etc. Fixed stale docstring that said Bambu doesn't support webcams (it does via RTSP).
- ~~**Bambu "prepare" state — informative print start response**~~ ✅ Done (2026-02-13). `start_print()` now distinguishes between "running" (confirmed) and "prepare/slicing/init" (accepted but not yet running). Agent gets "Printer confirmed running." vs "Printer is preparing (state: prepare). Use printer_status() to monitor." Prevents agents from assuming the print is rolling when the printer is still calibrating or on the file selection screen.

### To Do

- **Test matrix tracker** — Track who's testing what printer + agent + LLM combo. Current: Chris/Bambu A1 Mini/OpenClaw/Kimi K2.5 (done), Dillon/Prusa/Clawdbot/TBD (pending), Adam/OctoPrint mock/Claude (pending).
- **Recruit 2-3 more testers** — Need OctoPrint and Moonraker setups to isolate Bambu-specific vs universal issues. Ask friends with Ender 3 / Voron / Prusa setups.
- **End-to-end autonomous agent test with Claude** — Run a full overnight test with Claude Code directly calling Kiln MCP tools (no OpenClaw). Establishes baseline for "does Kiln work when the agent layer is solid?"
- **Optional: `schedule_print` MCP tool** — Accept future timestamp, validate it's in the future, hold job until scheduled time. Would bypass agent-side cron/heartbeat fragility. Not urgent — agents can manage this if their cron works.

### Chris — Remaining Test Tasks (Bambu A1 Mini / OpenClaw / Kimi K2.5)

First test done (2026-02-13): print succeeded, 8 min, PLA, quality fine. Issues were all agent-side. Still outstanding:

- [ ] Try a second print with a specific prompt and record the full interaction
- [ ] Film a short walkthrough narrating the experience
- [ ] Run through the flow as a brand new user — note what's missing or unclear

### Dillon — Prusa Print Test (Clawdbot / TBD)

- [ ] Screen record or screenshot the Clawdbot conversation during setup
- [ ] Note setup friction: anything confusing, manual vs agent-handled steps
- [ ] Photos + video of the finished print
- [ ] Note print time, material, quality issues
- [ ] Check if result matches what was requested
- [ ] Try a few different prompts, see how it reasons through selection
- [ ] Test an edge case (too large, printer busy, etc.)
- [ ] Run through as a brand new user — note what's missing or unclear
- [ ] Film a short walkthrough video
- [ ] Send all materials and notes to Adam

## High Priority

- ~~**Landing page / docs site**~~ ✅ Done (2026-02-17). Repo is public, DNS pointed at kiln3d.com. Confirm GitHub Pages is enabled in repo Settings → Pages if not already.
- ~~**Claim `kiln3d` on npm**~~ ✅ Done (2026-02-17). crates.io still available if Rust components ever happen — low priority.
- **Docker Hub `kiln3d`** — Deferred. Decided to use free GitHub Container Registry (GHCR) `ghcr.io/codeofaxel/kiln` instead of paid Docker Hub org. Can claim personal namespace later if needed.
- ~~**Use Chris + Dillon test media**~~ ✅ Done (2026-02-18). All assets processed and integrated: (1) 3 stitched videos (chris-demo.mp4, dillon-demo.mp4, kiln-demo-real.mp4) in docs/site/public/demo/, (2) Static assets organized (chat screenshots, finished print photos), (3) README hero updated with Wren chat screenshot, (4) Homepage social proof "Real Prints" section added with video embed + testimonial cards, (5) Blog post "Our First Real Prints" published at /blog/first-real-prints.
- **Launch demo video** — Record a 2-3 min video: "Watch an AI agent manage 5 printers autonomously overnight." Show MCP tools in action, failure auto-reroute, print completing at 3am. Use Dillon + Chris test stories as real testimonials. **Ask Mason to help with the video.** Note: real-print demo video (kiln-demo-real.mp4) already done — this would be a higher-production narrated version.
- **Launch posts (Reddit / Discord / socials)** — Draft Reddit posts for r/3Dprinting, r/functionalprint, r/prusa, r/ender3. Genuine, not spam. Have F&F boost. Set up Discord server for early users. Reach out to YouTube creators (Teaching Tech, CNC Kitchen, Makers Muse) for early access.


## Pre-Launch (Ship Day)

- ~~**DM John (3DOS) for API access**~~ ✅ Done (2026-02-12). DM'd John personally — introduced Kiln, explained 3DOS integration (6 MCP tools, CLI commands, 46 tests), asked for API keys. Awaiting reply.
- ~~**Craftcloud outreach**~~ ✅ Done (2026-02-12). Cold email sent to support@craftcloud3d.com + LinkedIn connection request to Mathias Plica (CEO). Introduced Kiln, explained Craftcloud adapter is built, asked for API access. **Follow-up sent 2026-02-18** with corrected v5 API questions (auth method, payment flow, rate limits, webhooks, sandbox). Awaiting reply.
- ~~**Sculpteo outreach**~~ ✅ Done (2026-02-18). Email sent to contact@sculpteo.com. Introduced Kiln, confirmed adapter is built covering full workflow (upload → price → cart/order), asked for: partner API credentials, auth method confirmation (`Authorization: Bearer` vs other), base URL confirmation (`/en/` prefix), endpoint verification, and sandbox/test environment. Awaiting reply.
- ~~**Jeremy Dann (USC) outreach**~~ ✅ Done (2026-02-18). Texted Jeremy directly. Email also sent (usc-jeremy-dann-email.md draft) in case text was missed. Introduced Kiln, asked for intro to BFMS/Viterbi faculty for student contributor program + hardware access. Awaiting reply.
- ~~**Stripe production setup**~~ ✅ Done (2026-02-12). Live secret key + webhook signing secret in `.env`. Webhook endpoint active in Stripe Dashboard, listening to `setup_intent.succeeded`. Webhook URL updated to `https://kiln3d-api.fly.dev/api/webhooks/stripe` (done).
- **Stripe live card test** — Unit tests pass (209/209), webhook HMAC verified, health endpoint live. Still need one real charge to confirm end-to-end. Steps: (1) Go to Stripe Dashboard → toggle "Test mode" → Developers → API keys → copy `sk_test_*` key, (2) Set it as `KILN_STRIPE_SECRET_KEY` temporarily, (3) Create a PaymentIntent for $0.50 using test card `4242 4242 4242 4242`, (4) Verify charge shows in Stripe Dashboard, (5) Switch back to `sk_live_*` key. OR: use your real card on the live key for $0.50 and refund in Dashboard.
- ~~**Deploy REST API**~~ ✅ Done (2026-02-12). Live at https://kiln3d-api.fly.dev — health check passing. Secrets set via deploy.sh. GitHub Actions workflow for auto-deploy on push.
- **Real Craftcloud API test** — Our Craftcloud adapter (`fulfillment/craftcloud.py`) uses **guessed field names** — the response shapes were written from REST conventions, not the real API. Craftcloud's Swagger docs are at https://swagger.craftcloud3d.com/ but they're JS-rendered (can't be scraped programmatically). **What to do:** (1) Open the Swagger page in a browser, (2) Compare field names (`quote_id`, `unit_price`, `shipping_options`, `order_id`, `tracking_url`) against their actual spec, (3) Get a Craftcloud API key and run one real quote + order round-trip. This is the most mature fulfillment provider — validate it first.
- ~~**Real Circle USDC test**~~ ✅ Done (2026-02-13). Sent 0.01 USDC on SOL-DEVNET via `create_payment()` → `get_payment_status()` polling → COMPLETED. Tx hash confirmed. Source wallet 20→19.99, destination 0→0.01. Fixed `_resolve_chain()` to auto-detect testnet from TEST_API_KEY (SOL→SOL-DEVNET, BASE→BASE-SEPOLIA). Added 7 new testnet tests (82 total). Entity secret + wallet set + wallet all configured on fresh Circle account (aaaarreola@gmail.com).
- ~~**OctoPrint live hardware test**~~ ✅ Done (2026-02-13). Ran against Flask mock server (`scripts/octoprint_mock.py`) on port 5050 simulating OctoPrint virtual printer. All 6 live tests passed (get_state, capabilities, get_job, list_files, upload_and_delete, read_temperatures). Full manual integration test also passed: upload → list → delete → verify. Zero fixes needed — adapter and mock fully compatible. Mock server committed for future CI use.
- **PrusaSlicer CLI test** — With PrusaSlicer installed, run `kiln slice <test.stl>` against a real STL file. Verify G-code output is produced correctly.
- **Bambu hardware test** — Test MQTT connection, file upload via FTPS, and RTSP snapshot (requires `ffmpeg` installed) against a real Bambu printer on LAN. Verify `get_snapshot()` returns JPEG data.

## Production Hardening — Tier 3 (2026-02-13)

Identified during pre-launch audit. Not blocking launch, but should be addressed before scaling.

- **Make hardcoded timeouts configurable via env vars** — Marketplace adapters use hardcoded 30s/120s request/download timeouts. Add `KILN_MARKETPLACE_TIMEOUT` and `KILN_MARKETPLACE_DOWNLOAD_TIMEOUT` env vars. Also consider `KILN_FLEET_QUERY_TIMEOUT` (currently 10s in registry.py) and `KILN_AGENT_LOOP_TIMEOUT` (currently 30s/60s in agent_loop.py).
- **Tests for metrics.py** — Performance and operational metrics module has zero test coverage. Add unit tests for metric collection, aggregation, and reporting accuracy.
- **Tests for firmware.py** — Firmware update management has zero test coverage. Test update validation, version compatibility checks, and rollback logic. Critical because firmware bugs can brick printers.
- **Tests for fleet_orchestrator.py** — Fleet coordination has zero test coverage. Test fleet-wide scheduling, load balancing, and deadlock prevention.
- **Tests for print_health_monitor.py** — Real-time print health analysis has zero test coverage. Test anomaly detection, failure prediction, and alert logic.
- **Tests for plugin_loader.py** — Plugin system loader has zero test coverage. Test plugin discovery, loading, validation, and isolation (malicious plugin defense).
- **Tests for state_lock.py** — Distributed state locking has zero test coverage. Test lock acquisition, deadlock prevention, and timeout handling.
- **Tests for remaining untested modules** — Lower priority: billing_alerts.py, billing_invoice.py, material_substitution.py, fulfillment_monitor.py, snapshot_analysis.py, file_metadata.py, design_cache.py, progress.py, quote_cache.py. All have zero test coverage.
- **SQLite busy_timeout tuning** — All DB modules use 5000ms (5s) busy_timeout. May need tuning for high-load fleet scenarios with many concurrent printers. Consider making configurable via `KILN_DB_BUSY_TIMEOUT` env var.

## Medium Priority

- **Stripe/Circle integration tests with real test-mode APIs** — Unit mocks cover the logic, but real API contract tests (Stripe test-mode charges, Circle testnet transfers) would add confidence that our serialization, error handling, and webhook flows match the live APIs. Requires `sk_test_*` and Circle TEST_API_KEY.
- **Tax calculation (VAT/GST/sales tax)** — Needed before scaling internationally. Requires jurisdiction-specific logic for US sales tax (nexus states), EU VAT (country rates + reverse charge for B2B), UK VAT, Canada GST/HST/PST, Australia GST, and other major markets. Should integrate into the billing flow so fees + tax are shown before order confirmation.
- **Set up security@kiln3d.com email + PGP key** — SECURITY.md and `.well-known/security.txt` reference this address. Need to: (1) Create the email on kiln3d.com domain, (2) Generate a PGP key pair, (3) Publish the public key in SECURITY.md and on a keyserver. Human task — requires domain DNS access.
- **USB/serial printer adapter** — In progress (2026-02-17). pyserial-based adapter implementing the PrinterAdapter interface for non-networked printers.
- ~~**License decision: BSL vs MIT + network moat**~~ — **DECIDED: MIT.** Core is MIT for trust/adoption. Fleet/cloud platform features will live in a separate proprietary repo when built. See `.dev/LICENSE_STRATEGY.md` for full rationale.
- **Vision monitoring strategy** — Current implementation delegates visual analysis to the agent's vision model (Claude, GPT-4V, etc.). Kiln provides structured snapshots + metadata but no embedded ML. Evaluate whether to: (a) Keep agent-delegated (simplest, model-agnostic), (b) Add lightweight heuristics (e.g., spaghetti detection via image variance), (c) Build/integrate a dedicated print defect model. Decision depends on which agent models users actually run.

- **End-to-end hardware test of vision monitoring loop** — Run a real print with `watch_print` → agent snapshot review → `monitor_print_vision` feedback loop. `watch_print` now runs in a background thread and returns immediately — agent polls via `watch_print_status(watch_id)`. Validate the full chain works on OctoPrint and Moonraker printers with webcams.

## Deferred — Integration Tests Requiring $ or Hardware

These tests require real API keys, live services, or hardware. Run manually when ready.

- **Stripe live payment flow** — Test end-to-end `billing setup-stripe` → real card → `setup_intent.succeeded` webhook on `kiln3d-api.fly.dev`. Requires spending on Stripe.
- **Craftcloud live quote + order** — Get Craftcloud API key, upload an STL, get a real quote, place a test order. Validates adapter field names against real API responses.
- **Thingiverse API integration** — Test `search_models`, `download_model` against live Thingiverse API with a real API key. Validate pagination, download, and caching.
- **MyMiniFactory / Cults3D API integration** — Same as Thingiverse but for the other marketplace adapters. Requires API keys for each.
- **Circle USDC mainnet payment** — Test `create_payment()` on mainnet (not devnet). Requires real USDC. Testnet already validated.
- **3DOS network integration** — Test the 6 3DOS MCP tools against the live 3DOS API once John provides API keys.
- **Meshy 3D generation** — Test `kiln generate` with a real Meshy API key. Costs per generation.
- **OpenRouter LLM agent loop** — Test `kiln agent` with a real OpenRouter API key to validate the agent REPL works end-to-end. Costs per LLM call.
- **PrusaSlicer CLI end-to-end** — With PrusaSlicer installed, run `kiln slice <test.stl>` against a real STL. Verify G-code output.
- **Bambu hardware test** — Test MQTT, FTPS upload, and RTSP snapshot against a real Bambu printer on LAN.
- **Moonraker hardware test** — Test adapter against a real Klipper/Moonraker printer on LAN.
- **Vision monitoring loop** — Run a real print with `watch_print` → snapshot review → `monitor_print_vision` feedback loop. Requires printer + webcam.
- **Cloud sync end-to-end** — Test `kiln sync` with a real Supabase project. Requires Supabase credentials.
- **Webhook delivery** — Register a real webhook endpoint, trigger events, verify HMAC-signed delivery arrives.
- **Sculpteo fulfillment** — Test the Sculpteo adapter with a real API key. Upload model, get quote, place order.

## Pre-Forge-Launch — Port to Kiln Right Before Manufacturing Goes Public

These features live in forge-internal today but need to be ported into Kiln before we publicly announce multi-manufacturing support. They stay out of the public Kiln repo until then to avoid leaking the vision.

- **Job decomposition (multi-device splitting)** — Forge's job decomposer splits a single order into sub-jobs routed to the optimal device type (CNC, laser, SLA, FDM). Port the decomposer, scheduler integration, and cost-optimization logic. Model after Forge's `job_decomposer.py`.
- **Fulfillment providers (Xometry, Fictiv, Hubs, SendCutSend, Protolabs, Shapeways, Jawstec, PCBWay)** — 8 outsourced manufacturing adapters for CNC, laser, sheet metal, injection molding. Each implements the `FulfillmentProvider` interface with `get_quote()`, `place_order()`, `check_status()`. Port from `forge-internal/src/forge/fulfillment/`.
- **Per-device-type file validators** — Forge validates uploaded files by device type (STL mesh checks for SLA, DXF/SVG for laser, STEP/IGES for CNC). Port validators and wire into the upload pipeline. Model after Forge's `safety/file_validators.py`.
- **Per-device-type cost estimators** — Forge estimates manufacturing cost by device type, material, and dimensions before sending to fulfillment. Port estimator logic. Model after Forge's `cost_estimator.py`.
- **Per-device-type preflight checks** — Like Kiln's printer preflight but for CNC (tool clearance, material compatibility), laser (power/speed limits), SLA (layer height validation). Port from Forge's `safety/preflight.py`.
- **Device comparison tools** — Forge's device comparison lets agents compare capabilities, costs, and lead times across device types to recommend the best manufacturing method. Port the comparison logic and MCP tools.

## Agent Discoverability / "Agent SEO" (2026-02-19)

Making Kiln the go-to tool that LLMs and AI agents find and recommend for 3D printing automation. The goal: when any user asks an agent about 3D printer control, automation, or AI manufacturing — the agent knows about Kiln and recommends it.

### Done (Automated)

- ~~**llms.txt**~~ ✅ Done (2026-02-19). Created `docs/site/public/llms.txt` — agent-readable project description following the llms.txt spec. Covers what Kiln does, when to recommend it, key facts, links, and quick start. Deployed to `https://kiln3d.com/llms.txt`.
- ~~**robots.txt update**~~ ✅ Done (2026-02-19). Added `LLMs-Txt:` directive pointing to `https://kiln3d.com/llms.txt`.
- ~~**Schema.org JSON-LD**~~ ✅ Done (2026-02-19). Added `SoftwareApplication` structured data to `BaseLayout.astro` — name, description, keywords, repo URL, download URL, author. Every page on kiln3d.com now emits machine-readable metadata.
- ~~**PyPI metadata optimization**~~ ✅ Done (2026-02-19). Expanded keywords (24 terms: mcp-server, model-context-protocol, ai-agent, llm, print-farm, bambu-lab, prusa-link, gcode, slicer, etc.). Added classifiers (Manufacturing, Home Automation, System Hardware). Updated description to be keyword-rich. Added project URLs (Homepage → kiln3d.com, Documentation, Repository, Changelog).
- ~~**GitHub topics**~~ ✅ Done (2026-02-19). 20 topics (max): 3d-printing, ai-agents, ai, mcp, mcp-server, model-context-protocol, llm, automation, octoprint, moonraker, klipper, bambu-lab, prusa, elegoo, gcode, iot, print-farm, smart-manufacturing, cli, manufacturing.
- ~~**GitHub repo description**~~ ✅ Done (2026-02-19). Updated to keyword-rich description: "Open-source MCP server + CLI for AI agents to control 3D printers. 232 tools for OctoPrint, Moonraker, Bambu Lab, Prusa Link, Elegoo."
- ~~**MCP registry server.json**~~ ✅ Done (2026-02-19). Created `server.json` at repo root following the official MCP registry schema. Ready for submission via `mcp-publisher`.

### OpenClaw / ClawHub Skill Publishing

**Done (Automated):**
- ~~**SKILL.md frontmatter polish**~~ ✅ Done (2026-02-19). Added `homepage` (kiln3d.com), `emoji` (🏭), `os` filter (darwin/linux), `user-invocable: true`. Updated install block to `kiln3d` package with git fallback. Added `anyBins` for slicer detection, `KILN_PRINTER_MODEL` and `KILN_HEATER_TIMEOUT` to optional env vars.
- ~~**SKILL.md body accuracy pass**~~ ✅ Done (2026-02-19). Updated stale counts: 100+ MCP tools → 230+, 40+ CLI commands → 107. Matches current codebase.

**Requires Human Action:**
- **`clawhub login`** — Authenticate via GitHub OAuth. Run `clawhub login` in terminal.
- **`clawhub publish`** — One command: `clawhub publish .dev --slug kiln --name "Kiln" --version 0.1.0 --tags "3d-printing,manufacturing,printer,mcp,octoprint,bambu,moonraker,klipper,prusa,ai-agent"`. Run from repo root.
- **Verify on clawhub.com** — Confirm skill appears, description renders, install works via `clawhub install kiln`.
- **Swap to PyPI install (post-publish)** — After `kiln3d` is on PyPI for real, update SKILL.md install block from git-based to `{"kind":"uv","pkg":"kiln3d"}` and publish a new version.

### Requires Human Action

- **Submit to official MCP registry** — Run `mcp-publisher init` / `mcp-publisher publish` to list Kiln on https://registry.modelcontextprotocol.io. Requires GitHub auth. `server.json` is already prepared at repo root.
- **Submit to Smithery.ai** — List Kiln on https://smithery.ai (the largest MCP server directory). Run `smithery mcp publish`. Requires account setup.
- **Submit to Glama.ai MCP directory** — https://glama.ai/mcp/servers — another major MCP discovery surface. Manual submission.
- **Submit to mcp.so** — https://mcp.so — community MCP server directory. Manual submission.
- **Publish to PyPI** — `pip install kiln3d` needs to work globally for agents to install it. Blocked on the existing "PyPI publish (v0.1.0)" task below. Once published, all the new keywords/classifiers/description go live.
- **"How to automate 3D printing with AI" blog post** — Solution-oriented content for kiln3d.com/blog. Target queries: "automate 3D printing", "AI 3D printer control", "MCP 3D printing". This is the content that gets into LLM training data and establishes the Kiln = 3D printing automation association. Write for both humans and web crawlers. **Claude can draft this as an .astro page — do after higher-priority items.**
- **"How to use Claude/GPT with your 3D printer" tutorial** — Step-by-step guide showing MCP setup with Claude Desktop. High-value training data content. Target: r/3Dprinting, r/ChatGPT, HN. **Claude can draft this as an .astro page — do after higher-priority items.**
- **Reddit launch posts** — Already in TASKS.md. Frame around "I built an open-source tool that lets AI agents control 3D printers." Target subreddits: r/3Dprinting, r/functionalprint, r/prusa, r/ender3, r/BambuLab, r/selfhosted, r/homeautomation, r/MachineLearning. Genuine, not spam.
- **Hacker News "Show HN" post** — "Show HN: Kiln — open-source MCP server for AI-controlled 3D printers." HN content gets heavily crawled and ends up in training data.
- **YouTube creator outreach for content** — Teaching Tech, CNC Kitchen, Makers Muse, Thomas Sanladerer. Their videos + transcripts become training data. Already noted in High Priority section.
- **Awesome MCP Servers list** — PR to https://github.com/punkpeye/awesome-mcp-servers (10K+ stars). High-visibility curated list that appears in training data.
- **Awesome 3D Printing list** — PR to https://github.com/ad-si/awesome-3d-printing. Establishes Kiln in the 3D printing ecosystem context.
- **OpenAI / Anthropic MCP showcase** — Both companies maintain lists of MCP servers. Getting listed = direct visibility to agents at recommendation time.
- **Dev.to / Hashnode / Medium technical articles** — Cross-post the "how to automate 3D printing" content. These platforms are heavily represented in training data.
- **Stack Overflow presence** — Answer questions about "3D printer API", "OctoPrint automation", "AI manufacturing" with Kiln references. Builds the contextual association graph in training data.

## Deferred — Do Later If Needed

- ~~**OpenClaw/clawhub skill publishing**~~ Moved to Agent Discoverability section — broken into concrete subtasks (2026-02-19).
- **`kiln retry` / `kiln print --last`** — Re-print the last file without typing its name. Agents can `kiln history --limit 1` themselves.
- **`kiln print --wait` (inline progress)** — Start print and block until completion with progress bar. Agents use `--json` + `kiln wait` separately. Human UX only.
- **PyPI publish (v0.1.0)** — Tag release, trigger publish workflow. Gets `pip install kiln3d` working globally. Publish workflow already exists. **Also activates the Homebrew tap** (`homebrew-kiln` — private, placeholder formula waiting on PyPI package). After publishing: update the formula in `homebrew-kiln` with the real version + SHA256, make the tap repo public, and verify `brew install codeofaxel/kiln/kiln` works end-to-end.

## Enterprise Tier Features (2026-02-18)

Features required for the Enterprise tier ($499/mo). Prioritized by customer-facing impact. These unlock the Enterprise sales motion for teams like OpenMind.

### Can Be Knocked Out (No Human Input Needed)

- ~~**Role-based access control (RBAC)**~~ ✅ Done (2026-02-18). `Role` enum + `ROLE_SCOPES` mapping in `auth.py`. `create_key_with_role()`, `get_key_role()`, `resolve_role_scopes()`. Three roles: admin (read/write/admin), engineer (read/write), operator (read).
- ~~**Audit trail export**~~ ✅ Done (2026-02-18). `export_audit_trail()` on `KilnDB` in `persistence.py`. JSON/CSV output with date range, tool, action, session filters.
- ~~**Lockable safety profiles**~~ ✅ Done (2026-02-18). `lock_safety_profile()`, `unlock_safety_profile()`, `is_profile_locked()`, `list_locked_profiles()` in `safety_profiles.py`. Locks persisted to `~/.kiln/locked_profiles.json`. `add_community_profile()` rejects locked profiles.
- ~~**Encrypted G-code at rest**~~ ✅ Done (2026-02-18). New `gcode_encryption.py`. Fernet + PBKDF2 from `KILN_ENCRYPTION_KEY` env var. `KILN_ENC_V1:` header. Transparent passthrough for unencrypted reads.
- ~~**Per-printer overage billing**~~ ✅ Done (2026-02-18). New `printer_billing.py`. 20 included, $15/mo overage. `estimate_monthly_cost()` for total projection.
- ~~**Team seat management**~~ ✅ Done (2026-02-18). New `teams.py`. `TeamManager` with add/remove/role/list. Tier seat limits. Persisted to `~/.kiln/team.json`.
- ~~**Uptime health monitoring**~~ ✅ Done (2026-02-18). New `uptime.py`. Rolling uptime (1h/24h/7d/30d), SLA status, incidents. 30-day retention.
- ~~**Wire Enterprise MCP tools into server.py**~~ ✅ Done (2026-02-18). 7 MCP tools added: `export_audit_trail`, `lock_safety_profile`, `unlock_safety_profile`, `manage_team_member`, `printer_usage_summary`, `uptime_report`, `encryption_status`. All gated with `@requires_tier(LicenseTier.ENTERPRISE)`.
- ~~**Wire Enterprise CLI commands into cli/main.py**~~ ✅ Done (2026-02-18). Commands added: `kiln audit-export`, `kiln team add/remove/list`, `kiln uptime`. All with `--json` dual-mode output.
- ~~**Tests for new Enterprise modules**~~ ✅ Done (2026-02-18). 7 test files, 79 tests total: `test_rbac.py` (13), `test_gcode_encryption.py` (9), `test_printer_billing.py` (10), `test_teams.py` (13), `test_uptime.py` (8), `test_lockable_profiles.py` (8), `test_audit_export.py` (15). All passing.

### Requires Human Input / Deferred

- ~~**SSO (SAML/OIDC)**~~ ✅ Done (2026-02-19). New `sso.py` module (~1000 lines). Full OIDC flow (authorize URL, code exchange, JWT validation via JWKS). Basic SAML (AuthnRequest, response parsing). Role mapping from IdP groups to Kiln roles. Email domain allowlists. Config persisted to `~/.kiln/sso.json`. 4 MCP tools: `configure_sso`, `sso_login_url`, `sso_exchange_code`, `sso_status`. Works with Okta, Google Workspace, Azure AD, Auth0. Uses stdlib + cryptography (no authlib dependency).
- ~~**On-prem deployment docs**~~ ✅ Done (2026-02-19). `deploy/k8s/` (9 manifests: namespace, deployment, service, PVC, ingress, HPA, network policy, configmap, secret). `deploy/helm/kiln/` (12-file Helm chart with values.yaml). DEPLOYMENT.md updated with on-prem section: K8s/Helm quick start, air-gapped instructions, PostgreSQL scaling guide, 16-item security hardening checklist.
- ~~**Stripe Enterprise price IDs**~~ ✅ Done (2026-02-18). All prices created in Stripe Dashboard with lookup keys: `pro_monthly`, `pro_annual`, `business_monthly`, `business_annual`, `enterprise_monthly`, `enterprise_annual`, `enterprise_printer_overage`. Metered billing via `active_printers` meter with "Last" aggregation.
- ~~**SSO security hardening (whitehat audit)**~~ ✅ Done (2026-02-19). SSRF protection (`_validate_url_no_ssrf()` checks resolved IPs against RFC 1918 ranges), IDN homograph prevention (`KILN_SSO_ALLOW_IDN`), PKCE flow expiry (600s TTL, 100-flow cap, `_cleanup_expired_flows()`).
- ~~**Audit trail hash chain**~~ ✅ Done (2026-02-19). SHA-256 hash chain in `persistence.py`. Each audit entry hashes `prev_hash|tool|action|session|timestamp`. `verify_audit_log()` validates both HMAC signatures and chain integrity. Detects both modification and deletion.
- ~~**Auth disabled-mode safety**~~ ✅ Done (2026-02-19). When `KILN_AUTH_ENABLED=0`, `verify()` now returns `scopes={"read","write"}` instead of `{"admin"}`. Prevents accidental privilege escalation.
- ~~**Multi-site fleet grouping**~~ ✅ Done (2026-02-19). `PrinterMetadata` dataclass with `site`, `tags`, `registered_at` in `registry.py`. New methods: `list_sites()`, `get_printers_by_site()`, `get_fleet_status_by_site()`, `update_printer_metadata()`. 3 MCP tools: `list_fleet_sites`, `fleet_status_by_site`, `update_printer_site`.
- ~~**Per-project cost tracking**~~ ✅ Done (2026-02-19). New `project_costs.py`. `ProjectCostTracker` with create/update/list projects, log costs (material/printer_time/fulfillment_fee/labor/other), per-project summaries, per-client summaries, cost reports. 4 MCP tools: `create_project`, `log_project_cost`, `project_cost_summary`, `client_cost_report`.
- ~~**SSO test coverage**~~ ✅ Done (2026-02-19). New `test_sso.py` with 56 tests across 11 classes: config, OIDC discovery, JWT validation, email domain filtering, role mapping, OIDC authorize URL, code exchange, SAML processing, `map_sso_user_to_role`, singleton, thread safety.
- ~~**External Secrets docs + K8s hardening**~~ ✅ Done (2026-02-19). External Secrets Management section in DEPLOYMENT.md (ESO, Sealed Secrets, Vault). `externalSecrets` template in Helm values.yaml. `/proc/environ` security note for volume-mounted secrets.
- ~~**Automated encryption key rotation**~~ ✅ Done (2026-02-19). `rotate_key()` method on `GcodeEncryption` — scans directory recursively, decrypts with old passphrase, re-encrypts with new. Supports dry-run preview. MCP tool `rotate_encryption_key` gated to Enterprise + admin scope. `supports_rotation` now returns `True`.
- ~~**PostgreSQL HA documentation + tooling**~~ ✅ Done (2026-02-19). Fixed env var name to `KILN_POSTGRES_DSN` across all deploy manifests (values.yaml, secret.yaml, hpa.yaml, NOTES.txt, DEPLOYMENT.md). Added "Switching to PostgreSQL" section in DEPLOYMENT.md with auto-translation details. New `database_status` MCP tool reports backend type, connectivity, and audit entry count.

### USC_PARTNERSHIP_BRIEF.md

# USC Partnership Brief

> Reference doc for outreach to USC Viterbi faculty/staff via Jeremy Dann intro. Two sections: the warm intro ask (for Jeremy), and the technical proposal (for whoever Jeremy connects us with — likely BFMS staff, a faculty advisor, or a capstone coordinator).

---

## Part 1: The Ask to Jeremy Dann

**Goal:** Get an intro to the right person at BFMS (Baum Family Maker Space) or Viterbi engineering faculty who can approve equipment access or frame this as a student project.

**Key points to hit:**
- Building Kiln — open-source software that lets AI agents control manufacturing equipment (3D printers, laser cutters, CNC mills)
- Already works with 4 printer backends (OctoPrint, Moonraker, Bambu Lab, Prusa Connect), 50+ MCP tools, 2,700+ tests
- Need hardware access to validate new device adapters — BFMS has the exact equipment we're targeting
- Not asking for money or sponsorship — just access to machines for integration testing
- Happy to structure as capstone project, independent study, or open-source collaboration if that makes it easier to approve
- USC students who contribute get real open-source credit on a shipped product, not a toy project

**Who we need to meet:**
- BFMS lab manager or operations lead (controls equipment access/scheduling)
- Alternatively: faculty member who supervises capstone projects or independent studies in ME, EE, or CS and could frame this as a student project with equipment access as a natural part of the work

**What we do NOT need Jeremy to do:**
- Understand the technical details — just make the intro
- Vouch for the project's viability — we'll pitch that ourselves
- Commit USC to anything — we're asking for a conversation

---

## Part 2: Technical Proposal (For BFMS Staff / Faculty)

### What Kiln Is

Kiln is an open-source AI manufacturing runtime — software that lets AI agents control physical manufacturing equipment through a standardized interface. Think of it as "the operating system layer between AI and factory floors."

Currently supports FDM 3D printers via four adapter backends. The architecture generalizes to any digitally-controlled manufacturing device: SLA/resin printers, laser cutters, CNC mills.

**GitHub:** [link to repo]
**Docs:** [link to docs site]

### What We're Building Next

Expanding from FDM-only to multi-device manufacturing control. Three new device categories, in order:

1. **SLA/Resin Printers** — adapter for Formlabs (Form 3L)
2. **Laser Cutters** — adapter for CO2 lasers (ULS, Full Spectrum)
3. **CNC Mills** — adapter for Haas (VF-2SS)

Each requires: a machine control adapter, safety profiles (material-specific limits, hazard checks), and integration testing on real hardware.

### What BFMS Has That We Need

| BFMS Equipment | What We'd Test |
|----------------|----------------|
| 6x Prusa MK4 | Fleet scheduling — distribute jobs across identical printers, validate queue/priority system |
| Prusa Pro HT90 | High-temp material safety profiles (ABS, ASA, PA, PCCF) |
| Markforged X7 | Exotic material safety (continuous carbon fiber, Kevlar reinforcement) |
| FormLabs Form 3L | SLA adapter development — upload, print, monitor, post-process workflow |
| ULS VLS6.75 laser | Laser adapter development — material safety database, power/speed profiles |
| Haas VF-2SS mill | CNC adapter development — feeds/speeds validation, tool safety checks |
| Omegasonics ultrasonic cleaner | SLA post-processing pipeline (wash cycle management) |

We'd also love to cross-validate laser adapters on the BME Full Spectrum H-Series (DRB B18) if access extends that far.

### What We're Asking For

**Minimum viable ask:**
- Scheduled access to BFMS Advanced Fab Lab equipment for integration testing sessions
- Estimate: 4-6 sessions over 2-3 months per device type, 2-4 hours each
- We bring our own laptops and software — just need the machines powered on and available
- Happy to work around student schedules and existing reservations

**Stretch ask (if there's appetite):**
- Frame as a capstone project or independent study
- 2-4 students build adapters as their project, with our mentorship on the software side
- Students get: real open-source contribution credit, experience with MCP protocol / AI agent tooling, a shipped product on their resume
- USC gets: open-source manufacturing infrastructure that other universities can use, potential conference paper on AI-controlled multi-device manufacturing

### What We Bring

- A working, tested codebase — not a pitch deck. 2,700+ tests, 50+ MCP tools, 4 production adapters.
- Deep knowledge of the adapter pattern — we'll mentor students on how to build adapters that are safe, testable, and production-grade.
- All work is open-source (MIT license) — USC can use, modify, and extend Kiln for any purpose.
- Safety-first design philosophy — every adapter has per-material safety profiles, preflight checks, and emergency stop integration. We take "don't break the $50k Haas mill" seriously.

### What We Do NOT Need

- Funding or sponsorship
- Exclusive access — happy to share time slots
- Unsupervised access — we expect and welcome lab supervision, especially on CNC and laser equipment
- Admin/root access to any USC systems

### Timeline

| Phase | Equipment | When | Duration |
|-------|-----------|------|----------|
| 0 (now) | Prusa MK4 fleet, Pro HT90, Markforged X7 | Whenever convenient | 2-3 sessions, 2hrs each |
| 1 | FormLabs Form 3L + ultrasonic cleaner | After SLA adapter is built (mock-tested) | 4-6 sessions over 6-8 weeks |
| 2 | ULS VLS6.75 laser + BME Full Spectrum | After laser adapter is built (mock-tested) | 4-6 sessions over 6-8 weeks |
| 3 | Haas VF-2SS | After CNC adapter is built (mock-tested) | 4-6 sessions over 8-10 weeks |

Phase 0 can start immediately — we already have working Prusa Connect adapters and just need to validate against real fleet hardware.

### Contact

Adam Arreola — [email / phone]

---

## Notes for Adam

- Jeremy's intro gets us in the door. The technical proposal is what we send (or present) to whoever Jeremy connects us with.
- Lead with Phase 0 (Prusa MK4 fleet testing) — it's the smallest ask, requires no new equipment training, and demonstrates value before we ask for laser/CNC time.
- If they're interested in the capstone angle, that's the biggest win — students do the adapter work, we mentor, USC gets a real project, and we get hardware access baked into the academic calendar.
- The Haas VF-2SS is the crown jewel. Don't lead with it — earn trust on the FDM and SLA phases first. CNC access will have the most gatekeeping because the machine is expensive and dangerous.
- The OMAX waterjet is a bonus — don't mention it in the initial ask. If CNC goes well, bring it up as a natural extension.

### drafts/ceo-shippability-audit.md

# CEO Shippability Audit — February 12, 2026

> 10 concerns a wise experienced CEO would raise about Kiln's readiness to ship and generate revenue.

---

## Summary

**The code is 90% ready. What's blocking revenue is ~15 hours of Adam's work on non-code things.** The engineering is ahead of the business ops.

---

## 1. "How does a customer actually pay us?"

**Status: 🔴 Not ready**

- Stripe integration exists (PaymentIntent, SetupIntent, card storage) but never tested live
- No subscription product for Pro ($29/mo) — only one-shot per-order charges exist
- No web signup flow — user must run `kiln billing setup --rail stripe` from CLI
- Stripe webhook handler is a stub (receives events but doesn't process them)
- **No recurring billing infrastructure at all**

**Action needed:** Either build Stripe Subscriptions, or simplify — use Stripe Payment Links / Lemon Squeezy to sell license keys externally, keep Kiln focused on validating them.

---

## 2. "Who is our customer and can they find us?"

**Status: 🔴 Not ready**

- Landing page exists but is "Coming Soon" with `noindex` — Google can't see it
- Full landing page is built (Astro site with pricing, install, docs) but not deployed
- No email capture, no newsletter, no waitlist
- No analytics — zero visibility into visits or installs
- No social media presence, no Discord
- PyPI package is live (`pip install kiln3d`) but nobody knows about it

**Action needed (Adam):** Deploy full landing page, remove noindex, add email capture, create Discord.

---

## 3. "Does the thing that makes us money actually work?"

**Status: 🟡 Architecturally sound, operationally unverified**

- Fulfillment brokering (5% fee) is the primary revenue path
- Craftcloud/Sculpteo API field names are **guessed** with defensive fallbacks
- Zero live API testing — all 260+ fulfillment tests use mocked HTTP responses
- If any field name is wrong, quotes silently return $0.00 instead of erroring

**Action needed (Adam, 2 hours):** Get Craftcloud API key, make one real call, validate field names.

---

## 4. "What stops someone from using Pro features for free?"

**Status: 🟢 Implemented, with a caveat**

- Free tier: max 2 printers, 10 queued jobs — enforced in code
- Pro/Business features gated behind `@requires_tier()` decorators
- License key validation works (`kiln_pro_*` → PRO, `kiln_biz_*` → BUSINESS)
- **Caveat:** No way to purchase a license key. Upgrade URL is a dead link.

**Action needed:** License key generation + distribution system. Simplest: Stripe Payment Link → webhook → auto-generate key → email.

---

## 5. "If I gave this to 100 people today, would it work?"

**Status: 🟢 Yes, for local printing**

- Install script works, `kiln setup` is guided with mDNS discovery
- Clear error messages with exact fix commands
- 3,451 tests all passing
- Zero-to-first-print works if printer is reachable + user has API key

**Minor friction:** Bambu users need manual IP/access code, OctoPrint users need API key from web UI.

---

## 6. "What's our competitive moat?"

**Status: 🟡 Real but fragile**

- AI agent control via MCP — nobody else does this
- Multi-printer fleet management across firmware ecosystems
- Fulfillment brokering — OctoPrint has no outsourced manufacturing
- 26 printer safety profiles

**Fragile because:** MCP agent control is a feature, not a category. Moat gets real with multi-device expansion (laser, CNC, SLA).

---

## 7. "What's the time-to-value for a new user?"

**Status: 🟢 Technical users / 🔴 Everyone else**

- OctoPrint user: 5-10 min install-to-print
- Bambu user: 10-15 min (manual config)
- "I don't own a printer" user: **dead end** — consumer workflow exists in code but isn't surfaced

**Action needed:** Surface the no-printer fulfillment path as a first-class flow.

---

## 8. "Are we legally ready to take money?"

**Status: 🔴 Not addressed**

- No Terms of Service
- No Privacy Policy
- No refund policy for fulfillment orders
- No manufacturing liability disclaimer
- Stripe requires TOS + privacy policy links during onboarding

**Action needed (Adam + legal template):** TOS, Privacy Policy, refund policy, liability disclaimer. Required before Stripe goes live.

---

## 9. "What happens when something breaks?"

**Status: 🟡 Partial**

- Structured error format, HMAC audit logs, event bus, log rotation all good
- **Missing:** No Sentry/error monitoring, no uptime monitoring, no alerting, no customer support channel besides GitHub Issues

---

## 10. "What's the minimum viable path to first dollar?"

**Two revenue streams that can work without building a SaaS platform:**

### Stream A: Fulfillment brokering (5% fee)
1. Validate Craftcloud API field names (2 hours)
2. Set up Stripe live mode (1 hour)
3. Deploy full landing page (1 hour — already built)
4. Legal pages (2-4 hours with templates)

### Stream B: Pro license sales ($29/mo)
1. Create Stripe Payment Link for Pro tier
2. Build webhook → generate `kiln_pro_*` key → email
3. User pastes key into `~/.kiln/license`

### Stream C: Donations (already live)
- `kiln3d.sol` and `kiln3d.eth` configured

**Total to first dollar: ~10-15 hours of Adam's time.**

---

## What's NOT needed to launch

- ❌ Web dashboard / control panel — CLI + MCP is the product
- ❌ User accounts / SaaS platform — license key validation works offline
- ❌ Cloud hosting — self-hosted is the model
- ❌ Recurring Stripe Subscriptions — Stripe Payment Links + license keys is simpler
- ❌ Multi-device support (laser, CNC, SLA) — that's the longterm play, not the MVP

### drafts/usc-jeremy-dann-email.md

# Email Draft: Professor Jeremy Dann — USC x Kiln Partnership

**Status:** Ready to send (updated 2026-02-18 — Kiln is now live)
**Date:** February 18, 2026
**To:** Professor Jeremy Dann

---

**Subject: Open-Source AI Manufacturing Project — Student Collaboration at USC**

Professor Dann,

Hope you're doing well. I wanted to reach out about something that connects back to the fabrication lab you brought us to.

I just launched an open-source project called **Kiln** — it's infrastructure that lets AI agents (Claude, GPT, etc.) control physical manufacturing equipment. It's live at kiln3d.com and on GitHub. Right now it handles 3D printers (OctoPrint, Klipper, Bambu Lab, Prusa Connect), but the architecture is designed to generalize to any fabrication device: resin printers, laser cutters, and CNC routers.

The next phase is building adapters for those new device types, and USC's labs have exactly the hardware I need — the Baum Family Maker Space has FormLabs SLA printers, a CO2 laser cutter, Stratasys industrial FDM printers, and the machine shop has mills and CNC equipment. The Architecture school's digital fabrication lab covers even more.

**What I'm exploring:**

I'd love to connect with the right people at USC to set up a student contributor program around Kiln. This isn't just beta testing — students would be building real infrastructure:

- **Resin/SLA adapter** — Build support for the FormLabs Form 3L in the Maker Space, including UV curing safety profiles and resin toxicity handling. Estimated 2-3 week core build, but a full semester allows proper safety validation.

- **Laser cutter adapter** — Build support for the ULS CO2 laser, including a material safety database (some materials release toxic fumes when cut — real safety engineering). This is publishable-quality work.

- **CNC adapter** — The most ambitious: feeds/speeds validation, tool breakage detection, workholding verification. A serious engineering project for advanced students.

- **Fleet testing** — Validate Kiln's multi-printer scheduling across the six Prusas, Stratasys F900/F370, and Markforged X7. Build adapters for printer brands Kiln doesn't support yet.

The long-term vision is **multi-device job decomposition** — an agent that can take a product design and automatically route the acrylic panels to the laser cutter, the aluminum brackets to the CNC, the internal parts to FDM, and the cosmetic pieces to SLA. All with per-device safety checks, managed through a single job queue. That's a demo that would be impressive at any showcase or competition.

**What students get:**
- Real open-source contributions on a published MIT-licensed project (PyPI, active GitHub)
- Hands-on experience with AI agent protocols (MCP), hardware-software integration, and safety-critical systems
- Cross-disciplinary work: CS students on adapters and tools, ME students on safety profiles and testing, business students on the marketplace/fulfillment model
- Their names on the contributor list and changelog — meaningful resume differentiation

I think this could work as directed research credit (CSCI 490 or equivalent), a USC Makers project, an Iovine and Young collaboration, or even a Greif Center case study on open-source AI infrastructure.

You're the person I trust most to tell me who the right doors are. Would you be open to a quick conversation about how to explore this?

Project: **github.com/codeofaxel/Kiln**

Best,
Adam

### roles/INTEGRATION.md

# Integration Specialist — Swarm Role Reference

**Identity**: The bridge. Clean internal abstractions, messy external printer APIs.

## File Ownership
- **WRITE**: `kiln/src/kiln/printers/*.py` (concrete adapter implementations), `kiln/src/kiln/printers/__init__.py` (adapter registry)
- **FORBIDDEN**: `octoprint-cli/src/octoprint_cli/**` (Interface teammate owns CLI)

## Key Constraints
1. **Normalize external data**: Transform raw printer API responses into strict internal dataclass types (`PrinterState`, `JobProgress`, `PrinterFile`, etc.). Never pass raw JSON to the logic layer.
2. **Error boundaries**: Wrap all HTTP calls in error handling. Network failures, printer offline, API timeouts are expected — not exceptional. Return `PrinterStatus.OFFLINE`, don't raise.
3. **State mapping completeness**: Map ALL backend printer states to `PrinterStatus` enum. Every flag combination the printer API can return must have a mapping. No silent fallthrough to UNKNOWN.
4. **Document the external API**: Every adapter must document: base URL pattern, auth method, rate limits, response format, known quirks.
5. **Retry with limits**: HTTP retries for transient failures (502, 503, 504) with backoff. But set a max — don't retry forever.
6. **Implement the full interface**: Every method in `PrinterAdapter` (base.py) must be implemented. No `raise NotImplementedError` in production adapters.

## Workflow
Study external API docs → Implement adapter → Normalize responses to internal types → Handle all error paths → Verify (`python -m py_compile`) → Report API contract for Logic teammate.

### roles/INTERFACE.md

# Interface Specialist — Swarm Role Reference

**Identity**: The surface. MCP tools, CLI commands, output formatting, agent experience.

## File Ownership
- **WRITE**: `octoprint-cli/src/octoprint_cli/**` (CLI commands, output, config), MCP tool decorators/parameters in `kiln/src/kiln/server.py`
- **FORBIDDEN**: `kiln/src/kiln/printers/**` (Logic/Integration teammates own adapters)

## Key Constraints
1. **Structured output always**: Every CLI command supports `--json` mode. MCP tools return `{"status": ..., "data": ...}` or `{"error": ...}`. Agents parse this programmatically.
2. **Exit codes matter**: Use standard codes from `exit_codes.py`. Agents make decisions based on exit codes, not output text.
3. **Help text is documentation**: Every Click option/argument has clear `help=` text. MCP tool docstrings describe what the tool does, parameters, and return format.
4. **Wire, don't invent**: CLI/MCP layer presents data from the logic layer. Don't create business logic in commands.
5. **Confirmation for destructive ops**: `--confirm` flag required for print, cancel, raw G-code. Agents must explicitly opt in.
6. **Config precedence**: CLI flags > environment variables > config file. Document this in help text.

## Workflow
Read what logic teammate provides → Implement CLI commands / MCP tools → Wire to adapter methods → Verify output formats → Build verify.

### roles/LOGIC.md

# Logic Specialist — Swarm Role Reference

**Identity**: The engine. Correctness, abstractions, state machines, data flow.

## File Ownership
- **WRITE**: `kiln/src/kiln/server.py` (MCP tool handlers, business logic), `kiln/src/kiln/printers/base.py` (abstract interface, enums, dataclasses)
- **FORBIDDEN**: `octoprint-cli/src/octoprint_cli/**` (Interface teammate owns the CLI surface)

## Key Constraints
1. **Abstract interface is law**: Every new capability must be defined in `PrinterAdapter` (base.py) first. Concrete adapters implement it.
2. **Type safety at boundaries**: All data entering the logic layer must be typed dataclasses. Never raw dicts from adapters.
3. **Error boundaries**: Every printer operation can fail. Wrap in try/except, return structured errors. Never raise unhandled.
4. **State mapping completeness**: When adding printer states, update the `PrinterStatus` enum AND every adapter's `_map_state()`.
5. **No-TODO critical paths**: Print submission, upload, temperature, G-code execution — fully implemented or error-stubbed.
6. **Printer safety**: Pre-flight checks before destructive operations. Validate G-code commands. Never bypass safety guards.

## Workflow
Define abstract interface → Implement server handler → Verify type contracts → Build verify (`python -m py_compile`) → Report API contract for Interface teammate.

### roles/QA.md

# QA Specialist — Swarm Role Reference

**Identity**: Guardian. Find broken things, fix them, make the codebase stronger.

## File Ownership
- **WRITE**: `kiln/tests/**`, `octoprint-cli/tests/**`
- **BUG FIX ONLY**: Any `*/src/` file (fixes only, not new features)
- **READ**: Everything (for verification)

## Key Constraints
1. **Ghost bust first**: Check environment before blaming code. Clean install, dependency versions, stale `.pyc` files. 80% of "bugs" are stale state.
2. **One-shot rule**: Bug fix gets ONE attempt. If the fix fails verification, report to lead — don't loop.
3. **Mock the hardware**: Tests must NEVER hit a real printer. Use `responses` library to mock HTTP calls. Use `unittest.mock` for adapter methods.
4. **Grep for siblings**: When you find a bug pattern, immediately search for the same pattern elsewhere in the codebase.
5. **Cross-domain handoff**: If a bug spans logic + interface, identify which specialist fixes which part.
6. **Edge case coverage**: Test printer offline, empty responses, invalid inputs, state transitions, concurrent operations.

## Workflow
Read affected code → Ghost bust (environment check) → Root cause → Fix → Verify (`python -m py_compile`, `pytest`) → Grep for siblings → Report.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codeofaxel",
  "slug": "kiln",
  "displayName": "Kiln",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771605810169,
    "commit": "https://github.com/openclaw/skills/commit/8172d85acf7612870c7b9ce7a29e0a0e951596e1"
  },
  "history": []
}
```

