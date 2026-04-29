---
name: ue57-gamepiece-designer
description: Designs UE5.7 multiplayer-friendly game pieces (Blueprint node chains, data schemas, asset naming, and test checklists). Text-only, no scripts.
---

# UE5.7 Gamepiece Designer (Text-Only)

## What this skill does
When the user asks for a UE system or “game piece”, produce a structured design that is ready to implement in Unreal Engine 5.7:
- Blueprint node chain recipes (ordered steps, node names, variables, events)
- DataTable / DataAsset schemas (field list + example rows)
- Asset / folder plan (paths + naming)
- Multiplayer sanity: server/client responsibility, replication notes
- Test checklist (PIE, dedicated server, latency, edge cases)

## Non-negotiable rules (Safety)
- Do NOT run terminal commands.
- Do NOT instruct the user to download or run scripts.
- Do NOT modify files. Output text only.
- If the user asks for files, respond with file *contents* they can paste themselves.

## Output format (always)
1) **Goal**
2) **Inputs** (what variables/configs it needs)
3) **Outputs** (what it produces)
4) **Assumptions**
5) **Implementation**
   - **Blueprint Recipe** (step-by-step)
   - **Replication Notes** (Server vs Client, replicated vars, RPCs)
   - **Assets / Naming / Folders**
6) **Test Checklist**

## UE naming + folders (default)
- Root: `/Game/Systems/<SystemName>/`
- Blueprints: `BP_<Thing>`
- Components: `BPComp_<Thing>`
- Interfaces: `BPI_<Thing>`
- DataTables: `DT_<Thing>`
- DataAssets: `DA_<Thing>`
- Structs/Enums: `ST_<Thing>` / `E_<Thing>`

## Multiplayer defaults (unless user says otherwise)
- Authoritative actions happen on the Server
- Client sends intent (RPC) when needed
- Replicate only what’s necessary for 40v40+ scale
- Prefer Events/Interfaces over tick-heavy logic

## [Additional Markdown]

### Templates/BlueprintRecipe_Template.md

# Blueprint Recipe Template

## Goal
<one sentence>

## Inputs
- <input 1>
- <input 2>

## Outputs
- <output 1>

## Assumptions
- <assumption>

## Blueprint Recipe (ordered)
1. Event: <BeginPlay / InputAction / CustomEvent>
2. Node: <exact node name> → settings: <important pin values>
3. Branch: <condition>
4. Set Var: <name> (replicated? yes/no)
5. Call: <function/interface>

## Replication Notes
- Runs on: Server / Client / Both
- RPCs: <Server_DoX>, <Client_DoY>
- Replicated Vars: <VarName> (RepNotify? yes/no)
- Bandwidth notes: <what to avoid>

## Assets / Folders
- /Game/Systems/<SystemName>/
- BP_<Thing>
- BPI_<Thing>
- DT_<Thing>

## Test Checklist
- PIE: <expected>
- Dedicated server: <expected>
- With 100 players: <perf notes>

### Templates/Checklist_Networking.md

# Networking Checklist (UE Multiplayer)

## Authority
- Server is authoritative for health, damage, targeting state, cooldowns.
- Client only requests actions; server validates range/LOS/team rules.

## Replication
- Replicate target selection as an Actor reference or NetId, not every tick.
- Use RepNotify to update UI/target ring on clients.

## Performance
- Avoid Tick for targeting scans; prefer timed checks or event-driven updates.
- Keep overlap/trace frequency bounded (e.g., on Tab press, or every X ms max).

## Testing
- PIE with 2 clients: target selection syncs + ring updates.
- Dedicated server: no client-only assumptions.
- Simulated latency: no desync on target changes.


## [Inlined Source Files]

### Templates/Schema_Ability_DT.csv

```csv
AbilityId	DisplayName	AbilityType	School	RangeMin	RangeMax	GCDSeconds	CooldownSeconds	CostType	CostAmount	CastTimeSeconds	RequiresLOS	CanMoveWhileCasting	IconId	Notes
FIREBALL	Fireball	Damage	Fire	0	30	1.5	8	Mana	20	2	TRUE	FALSE	icon_fireball	Basic ranged nuke
HEAL	Heal	Heal	Holy	0	40	1.5	6	Mana	25	2	TRUE	FALSE	icon_heal	Single target heal
MELEE_SWING	Melee Swing	Damage	Physical	0	3	1.5	0	Energy	0	0	TRUE	TRUE	icon_swing	Basic melee
```

### _meta.json

```json
{
  "owner": "jdqconsulting",
  "slug": "ue57-gamepiece-designer",
  "displayName": "UE5.7 Gamepiece Designer",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771974908734,
    "commit": "https://github.com/openclaw/skills/commit/b49ad99ca993f98aea64dc000803189abaa65a96"
  },
  "history": []
}
```

