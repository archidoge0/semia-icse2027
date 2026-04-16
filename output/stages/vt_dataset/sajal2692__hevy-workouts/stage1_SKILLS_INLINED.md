---
name: hevy-cli
description: Interact with the Hevy fitness app via the hevy-cli command-line tool. Use when the user wants to view, create, or update workouts, routines, exercise templates, or routine folders in their Hevy account. Triggers on requests involving workout tracking, exercise history, routine management, or any Hevy-related data operations.
---

# Hevy CLI

Use the `hevy` CLI to interact with Hevy fitness app data. Requires `HEVY_API_KEY` env var to be set.

## Quick Start

```bash
# Verify access
hevy workouts count

# List recent workouts
hevy workouts list --page-size 10

# Raw JSON output for any command
hevy -j workouts list
```

## Common Tasks

### View workout history

```bash
hevy workouts list --page 1 --page-size 10
hevy workouts get <workout-id>
```

### Check exercise progress

```bash
# Find the exercise template ID first
hevy exercises list --page-size 100

# Then get history for that exercise
hevy exercises history <template-id>
hevy exercises history <template-id> --start-date 2025-01-01 --end-date 2025-02-01
```

### Create a workout

```bash
hevy workouts create \
  --title "Push Day" \
  --start-time 2025-01-15T08:00:00Z \
  --end-time 2025-01-15T09:00:00Z \
  --exercises-json '[{"exercise_template_id":"79D0BB3A","sets":[{"type":"normal","weight_kg":60,"reps":8}]}]'
```

For complex exercises, use a file: `--exercises-json @exercises.json`

### Manage routines

```bash
hevy routines list
hevy routines create --title "Upper Body" --exercises-json @routine.json
hevy routines update <routine-id> --title "Updated Name"
```

### Organize with folders

```bash
hevy folders list
hevy folders create --name "Hypertrophy Block"
```

## Key Patterns

- All list commands accept `--page` and `--page-size` for pagination.
- Use `-j` flag before the subcommand for JSON output: `hevy -j workouts list`.
- Exercise data for create/update uses `--exercises-json` accepting inline JSON or `@filepath`.
- Set types: `normal`, `warmup`, `failure`, `dropset`.
- IDs are returned in list/get responses -- use JSON mode (`-j`) to get exact IDs for subsequent commands.

## Full Command Reference

See [references/commands.md](references/commands.md) for complete command syntax, all flag options, enum values for exercise types/equipment/muscle groups, and the exercises JSON schema.

## [Additional Markdown]

### references/commands.md

# Hevy CLI Command Reference

## Authentication

The API key must be available as `HEVY_API_KEY` env var or passed via `--api-key`.

```bash
export HEVY_API_KEY=<key>
```

## Global Flags

| Flag | Description |
|------|-------------|
| `--api-key TEXT` | Hevy API key (overrides env var) |
| `-j` / `--json-output` | Raw JSON output instead of tables |

## Workouts

```bash
hevy workouts list [--page N] [--page-size 1-10]
hevy workouts get <workout-id>
hevy workouts count
hevy workouts events [--page N] [--page-size 1-10] [--since ISO-8601]
hevy workouts create --title TEXT --start-time ISO --end-time ISO [--description TEXT] [--is-private] [--exercises-json JSON|@FILE]
hevy workouts update <workout-id> [--title TEXT] [--description TEXT] [--start-time ISO] [--end-time ISO] [--is-private BOOL] [--exercises-json JSON|@FILE]
```

## Routines

```bash
hevy routines list [--page N] [--page-size 1-10]
hevy routines get <routine-id>
hevy routines create --title TEXT [--folder-id INT] [--notes TEXT] [--exercises-json JSON|@FILE]
hevy routines update <routine-id> [--title TEXT] [--notes TEXT] [--exercises-json JSON|@FILE]
```

## Exercise Templates

```bash
hevy exercises list [--page N] [--page-size 1-100]
hevy exercises get <template-id>
hevy exercises history <template-id> [--start-date ISO] [--end-date ISO]
hevy exercises create --title TEXT --exercise-type TYPE --equipment EQUIP --muscle-group GROUP [--other-muscles GROUP ...]
```

### Exercise type values
`weight_reps`, `reps_only`, `bodyweight_reps`, `bodyweight_assisted_reps`, `duration`, `weight_duration`, `distance_duration`, `short_distance_weight`

### Equipment values
`none`, `barbell`, `dumbbell`, `kettlebell`, `machine`, `plate`, `resistance_band`, `suspension`, `other`

### Muscle group values
`abdominals`, `shoulders`, `biceps`, `triceps`, `forearms`, `quadriceps`, `hamstrings`, `calves`, `glutes`, `abductors`, `adductors`, `lats`, `upper_back`, `traps`, `lower_back`, `chest`, `cardio`, `neck`, `full_body`, `other`

## Routine Folders

```bash
hevy folders list [--page N] [--page-size 1-10]
hevy folders get <folder-id>
hevy folders create --name TEXT
```

## Exercises JSON Format

For `--exercises-json`, pass inline JSON or `@filepath`. Each exercise object:

```json
{
  "exercise_template_id": "79D0BB3A",
  "notes": "optional",
  "superset_id": null,
  "sets": [
    {
      "type": "normal",
      "weight_kg": 60,
      "reps": 8,
      "distance_meters": 0,
      "duration_seconds": 0,
      "rpe": null
    }
  ]
}
```

### Set types
`normal`, `warmup`, `failure`, `dropset`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sajal2692",
  "slug": "hevy-workouts",
  "displayName": "Hevy",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770710902184,
    "commit": "https://github.com/openclaw/skills/commit/7bb5974c4212c47651ddd530d0d896cb701837aa"
  },
  "history": []
}
```

