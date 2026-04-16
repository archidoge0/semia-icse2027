---
name: hevy
description: Query workout data from Hevy including workouts, routines, exercises, and history. Use when user asks about their workouts, gym sessions, exercise progress, or fitness routines.
homepage: https://hevy.com
metadata:
  clawdbot:
    emoji: "🏋️"
    requires:
      bins: ["hevy"]
      env: ["HEVY_API_KEY"]
---

# Hevy CLI

CLI for the Hevy workout tracking API. Query workouts, routines, exercises, and track progress.

## Setup

Requires Hevy Pro subscription for API access.

1. Get API key from https://hevy.com/settings?developer
2. Set environment variable: `export HEVY_API_KEY="your-key"`

## Commands

### Status

```bash
# Check configuration and connection
hevy status
```

### Workouts

```bash
# List recent workouts (default 5)
hevy workouts
hevy workouts --limit 10

# Fetch all workouts
hevy workouts --all

# Show detailed workout
hevy workout <workout-id>

# JSON output
hevy workouts --json
hevy workout <id> --json

# Show weights in kg (default is lbs)
hevy workouts --kg
```

### Routines

```bash
# List all routines
hevy routines

# Show detailed routine
hevy routine <routine-id>

# JSON output
hevy routines --json
```

### Exercises

```bash
# List all exercise templates
hevy exercises

# Search by name
hevy exercises --search "bench press"

# Filter by muscle group
hevy exercises --muscle chest

# Show only custom exercises
hevy exercises --custom

# JSON output
hevy exercises --json
```

### Exercise History

```bash
# Show history for specific exercise
hevy history <exercise-template-id>
hevy history <exercise-template-id> --limit 50

# JSON output
hevy history <exercise-template-id> --json
```

### Creating Routines

```bash
# Create routine from JSON (stdin)
echo '{"routine": {...}}' | hevy create-routine

# Create routine from file
hevy create-routine --file routine.json

# Create a routine folder
hevy create-folder "Push Pull Legs"

# Update existing routine
echo '{"routine": {...}}' | hevy update-routine <routine-id>

# Create custom exercise (checks for duplicates first!)
hevy create-exercise --title "My Exercise" --muscle chest --type weight_reps

# Force create even if duplicate exists
hevy create-exercise --title "My Exercise" --muscle chest --force
```

**⚠️ Duplicate Prevention:** `create-exercise` checks if an exercise with the same name already exists and will error if found. Use `--force` to create anyway (not recommended).

**Routine JSON format:**
```json
{
  "routine": {
    "title": "Push Day 💪",
    "folder_id": null,
    "notes": "Chest, shoulders, triceps",
    "exercises": [
      {
        "exercise_template_id": "79D0BB3A",
        "notes": "Focus on form",
        "rest_seconds": 90,
        "sets": [
          { "type": "warmup", "weight_kg": 20, "reps": 15 },
          { "type": "normal", "weight_kg": 60, "reps": 8 }
        ]
      }
    ]
  }
}
```

### Other

```bash
# Total workout count
hevy count

# List routine folders
hevy folders
```

## Usage Examples

**User asks "What did I do at the gym?"**
```bash
hevy workouts
```

**User asks "Show me my last chest workout"**
```bash
hevy workouts --limit 10  # Find relevant workout ID
hevy workout <id>         # Get details
```

**User asks "How am I progressing on bench press?"**
```bash
hevy exercises --search "bench press"  # Get exercise template ID
hevy history <exercise-id>              # View progression
```

**User asks "What routines do I have?"**
```bash
hevy routines
hevy routine <id>  # For details
```

**User asks "Find leg exercises"**
```bash
hevy exercises --muscle quadriceps
hevy exercises --muscle hamstrings
hevy exercises --muscle glutes
```

**User asks "Create a push day routine"**
```bash
# 1. Find exercise IDs
hevy exercises --search "bench press"
hevy exercises --search "shoulder press"
# 2. Create routine JSON with those IDs and pipe to create-routine
```

## Notes

- **Duplicate Prevention:** `create-exercise` checks for existing exercises with the same name before creating. Use `--force` to override (not recommended).
- **API Limitations:** Hevy API does NOT support deleting or editing exercise templates - only creating. Delete exercises manually in the app.
- **API Rate Limits:** Be mindful when fetching all data (--all flag)
- **Weights:** Defaults to lbs, use --kg for kilograms
- **Pagination:** Most commands auto-paginate, but limit flags help reduce API calls
- **IDs:** Workout/routine/exercise IDs are UUIDs, shown in detailed views

## API Reference

Full API docs: https://api.hevyapp.com/docs/

### Available Endpoints
- `GET /v1/workouts` - List workouts (paginated)
- `GET /v1/workouts/{id}` - Get single workout
- `GET /v1/workouts/count` - Total workout count
- `GET /v1/routines` - List routines
- `GET /v1/routines/{id}` - Get single routine
- `GET /v1/exercise_templates` - List exercises
- `GET /v1/exercise_templates/{id}` - Get single exercise
- `GET /v1/exercise_history/{id}` - Exercise history
- `GET /v1/routine_folders` - List folders

### Write Operations (supported but use carefully)
- `POST /v1/workouts` - Create workout
- `PUT /v1/workouts/{id}` - Update workout
- `POST /v1/routines` - Create routine
- `PUT /v1/routines/{id}` - Update routine
- `POST /v1/exercise_templates` - Create custom exercise
- `POST /v1/routine_folders` - Create folder

The CLI focuses on read operations. Write operations are available via the API client for programmatic use.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mjrussell",
  "slug": "hevy",
  "displayName": "Hevy",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1768234102649,
    "commit": "https://github.com/clawdbot/skills/commit/3aff0bd8c69deeac8408eee44ad0aaeca23daa54"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1767852417956,
      "commit": "https://github.com/clawdbot/skills/commit/67d2901e4920bc567716a389148f08af5ba3fa76"
    }
  ]
}
```

### package.json

```json
{
  "name": "hevy-cli",
  "version": "1.0.0",
  "description": "CLI for Hevy workout tracking API",
  "type": "module",
  "main": "dist/index.js",
  "bin": {
    "hevy": "./dist/cli.js"
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "start": "node dist/cli.js"
  },
  "dependencies": {
    "commander": "^12.1.0"
  },
  "devDependencies": {
    "@types/node": "^22.10.0",
    "typescript": "^5.7.0"
  },
  "engines": {
    "node": ">=18"
  }
}
```

### src/api.ts

```typescript
/**
 * Hevy API Client
 * 
 * REST client for the Hevy workout tracking API.
 * Docs: https://api.hevyapp.com/docs/
 */

import type {
  HevyConfig,
} from "./config.js";
import type {
  Workout,
  WorkoutsResponse,
  WorkoutCountResponse,
  WorkoutEventsResponse,
  Routine,
  RoutinesResponse,
  RoutineFolder,
  RoutineFoldersResponse,
  ExerciseTemplate,
  ExerciseTemplatesResponse,
  ExerciseHistoryResponse,
  CreateWorkoutRequest,
  CreateRoutineRequest,
  UpdateRoutineRequest,
  CreateRoutineFolderRequest,
  CreateExerciseTemplateRequest,
} from "./types.js";

const BASE_URL = "https://api.hevyapp.com";

export class HevyClient {
  private apiKey: string;

  constructor(config: HevyConfig) {
    this.apiKey = config.apiKey;
  }

  /**
   * Make an authenticated request to the Hevy API
   */
  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${BASE_URL}${endpoint}`;
    const headers: Record<string, string> = {
      "api-key": this.apiKey,
      "Content-Type": "application/json",
      ...(options.headers as Record<string, string>),
    };

    const response = await fetch(url, {
      ...options,
      headers,
    });

    if (!response.ok) {
      const text = await response.text();
      throw new Error(`Hevy API error ${response.status}: ${text}`);
    }

    // Handle empty responses (e.g., 204 No Content)
    const contentLength = response.headers.get("content-length");
    if (contentLength === "0" || response.status === 204) {
      return {} as T;
    }

    return response.json() as Promise<T>;
  }

  // ============================================
  // Workouts
  // ============================================

  /**
   * Get paginated list of workouts
   * @param page Page number (1-indexed)
   * @param pageSize Items per page (max 10)
   */
  async getWorkouts(page = 1, pageSize = 10): Promise<WorkoutsResponse> {
    const params = new URLSearchParams({
      page: String(page),
      pageSize: String(Math.min(pageSize, 10)),
    });
    return this.request<WorkoutsResponse>(`/v1/workouts?${params}`);
  }

  /**
   * Get all workouts (auto-paginate)
   */
  async getAllWorkouts(): Promise<Workout[]> {
    const allWorkouts: Workout[] = [];
    let page = 1;
    let pageCount = 1;

    do {
      const response = await this.getWorkouts(page, 10);
      allWorkouts.push(...response.workouts);
      pageCount = response.page_count;
      page++;
    } while (page <= pageCount);

    return allWorkouts;
  }

  /**
   * Get a single workout by ID
   */
  async getWorkout(workoutId: string): Promise<Workout> {
    // API may return { workout: {...} } wrapper
    const response = await this.request<Workout | { workout: Workout }>(`/v1/workouts/${workoutId}`);
    return 'workout' in response ? response.workout : response;
  }

  /**
   * Get total workout count
   */
  async getWorkoutCount(): Promise<number> {
    const response = await this.request<WorkoutCountResponse>("/v1/workouts/count");
    return response.workout_count;
  }

  /**
   * Get workout events since a date (for syncing)
   * @param since ISO 8601 date string
   */
  async getWorkoutEvents(since: string, page = 1, pageSize = 10): Promise<WorkoutEventsResponse> {
    const params = new URLSearchParams({
      page: String(page),
      pageSize: String(Math.min(pageSize, 10)),
      since,
    });
    return this.request<WorkoutEventsResponse>(`/v1/workouts/events?${params}`);
  }

  /**
   * Create a new workout
   */
  async createWorkout(workout: CreateWorkoutRequest): Promise<Workout> {
    return this.request<Workout>("/v1/workouts", {
      method: "POST",
      body: JSON.stringify(workout),
    });
  }

  /**
   * Update an existing workout
   */
  async updateWorkout(workoutId: string, workout: CreateWorkoutRequest): Promise<Workout> {
    return this.request<Workout>(`/v1/workouts/${workoutId}`, {
      method: "PUT",
      body: JSON.stringify(workout),
    });
  }

  // ============================================
  // Routines
  // ============================================

  /**
   * Get paginated list of routines
   */
  async getRoutines(page = 1, pageSize = 10): Promise<RoutinesResponse> {
    const params = new URLSearchParams({
      page: String(page),
      pageSize: String(Math.min(pageSize, 10)),
    });
    return this.request<RoutinesResponse>(`/v1/routines?${params}`);
  }

  /**
   * Get all routines (auto-paginate)
   */
  async getAllRoutines(): Promise<Routine[]> {
    const allRoutines: Routine[] = [];
    let page = 1;
    let pageCount = 1;

    do {
      const response = await this.getRoutines(page, 10);
      allRoutines.push(...response.routines);
      pageCount = response.page_count;
      page++;
    } while (page <= pageCount);

    return allRoutines;
  }

  /**
   * Get a single routine by ID
   */
  async getRoutine(routineId: string): Promise<Routine> {
    const response = await this.request<{ routine: Routine }>(`/v1/routines/${routineId}`);
    return response.routine;
  }

  /**
   * Create a new routine
   */
  async createRoutine(routine: CreateRoutineRequest): Promise<Routine> {
    const response = await this.request<{ routine: Routine[] }>("/v1/routines", {
      method: "POST",
      body: JSON.stringify(routine),
    });
    // API returns { routine: [Routine] }
    return response.routine[0];
  }

  /**
   * Update an existing routine
   */
  async updateRoutine(routineId: string, routine: UpdateRoutineRequest): Promise<Routine> {
    return this.request<Routine>(`/v1/routines/${routineId}`, {
      method: "PUT",
      body: JSON.stringify(routine),
    });
  }

  // ============================================
  // Routine Folders
  // ============================================

  /**
   * Get paginated list of routine folders
   */
  async getRoutineFolders(page = 1, pageSize = 10): Promise<RoutineFoldersResponse> {
    const params = new URLSearchParams({
      page: String(page),
      pageSize: String(Math.min(pageSize, 10)),
    });
    return this.request<RoutineFoldersResponse>(`/v1/routine_folders?${params}`);
  }

  /**
   * Get all routine folders (auto-paginate)
   */
  async getAllRoutineFolders(): Promise<RoutineFolder[]> {
    const allFolders: RoutineFolder[] = [];
    let page = 1;
    let pageCount = 1;

    do {
      const response = await this.getRoutineFolders(page, 10);
      // API returns routine_folders or routines depending on if empty
      const folders = response.routine_folders ?? response.routines ?? [];
      allFolders.push(...folders);
      pageCount = response.page_count;
      page++;
    } while (page <= pageCount);

    return allFolders;
  }

  /**
   * Get a single routine folder by ID
   */
  async getRoutineFolder(folderId: number): Promise<RoutineFolder> {
    return this.request<RoutineFolder>(`/v1/routine_folders/${folderId}`);
  }

  /**
   * Create a new routine folder
   */
  async createRoutineFolder(folder: CreateRoutineFolderRequest): Promise<RoutineFolder> {
    return this.request<RoutineFolder>("/v1/routine_folders", {
      method: "POST",
      body: JSON.stringify(folder),
    });
  }

  // ============================================
  // Exercise Templates
  // ============================================

  /**
   * Get paginated list of exercise templates
   */
  async getExerciseTemplates(page = 1, pageSize = 10): Promise<ExerciseTemplatesResponse> {
    const params = new URLSearchParams({
      page: String(page),
      pageSize: String(Math.min(pageSize, 10)),
    });
    return this.request<ExerciseTemplatesResponse>(`/v1/exercise_templates?${params}`);
  }

  /**
   * Get all exercise templates (auto-paginate)
   * Note: This can be a lot of data - Hevy has hundreds of built-in exercises
   */
  async getAllExerciseTemplates(): Promise<ExerciseTemplate[]> {
    const allTemplates: ExerciseTemplate[] = [];
    let page = 1;
    let pageCount = 1;

    do {
      const response = await this.getExerciseTemplates(page, 10);
      allTemplates.push(...response.exercise_templates);
      pageCount = response.page_count;
      page++;
    } while (page <= pageCount);

    return allTemplates;
  }

  /**
   * Get a single exercise template by ID
   */
  async getExerciseTemplate(templateId: string): Promise<ExerciseTemplate> {
    return this.request<ExerciseTemplate>(`/v1/exercise_templates/${templateId}`);
  }

  /**
   * Create a custom exercise template
   */
  async createExerciseTemplate(template: CreateExerciseTemplateRequest): Promise<ExerciseTemplate> {
    return this.request<ExerciseTemplate>("/v1/exercise_templates", {
      method: "POST",
      body: JSON.stringify(template),
    });
  }

  // ============================================
  // Exercise History
  // ============================================

  /**
   * Get exercise history for a specific exercise template
   * Returns all sets ever performed for this exercise
   */
  async getExerciseHistory(templateId: string, page = 1, pageSize = 10): Promise<ExerciseHistoryResponse> {
    const params = new URLSearchParams({
      page: String(page),
      pageSize: String(Math.min(pageSize, 10)),
    });
    return this.request<ExerciseHistoryResponse>(`/v1/exercise_history/${templateId}?${params}`);
  }

  /**
   * Get all exercise history for a template (auto-paginate)
   */
  async getAllExerciseHistory(templateId: string): Promise<ExerciseHistoryResponse["exercise_history"]> {
    const allHistory: ExerciseHistoryResponse["exercise_history"] = [];
    let page = 1;
    let pageCount = 1;

    do {
      const response = await this.getExerciseHistory(templateId, page, 10);
      allHistory.push(...response.exercise_history);
      pageCount = response.page_count;
      page++;
    } while (page <= pageCount);

    return allHistory;
  }

  // ============================================
  // Utility Methods
  // ============================================

  /**
   * Search exercise templates by name
   */
  async searchExerciseTemplates(query: string): Promise<ExerciseTemplate[]> {
    const templates = await this.getAllExerciseTemplates();
    const lowerQuery = query.toLowerCase();
    return templates.filter(t => 
      t.title.toLowerCase().includes(lowerQuery)
    );
  }

  /**
   * Get recent workouts (shorthand for first page)
   */
  async getRecentWorkouts(limit = 5): Promise<Workout[]> {
    const response = await this.getWorkouts(1, Math.min(limit, 10));
    return response.workouts.slice(0, limit);
  }

  /**
   * Find exercise template by exact or partial name match
   */
  async findExerciseTemplate(name: string): Promise<ExerciseTemplate | null> {
    const templates = await this.searchExerciseTemplates(name);
    if (templates.length === 0) return null;
    
    // Prefer exact match
    const lowerName = name.toLowerCase();
    const exact = templates.find(t => t.title.toLowerCase() === lowerName);
    return exact ?? templates[0];
  }
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node

/**
 * Hevy CLI - Command line interface for Hevy workout tracking
 */

import { Command } from "commander";
import { HevyClient } from "./api.js";
import { getConfig, isConfigured } from "./config.js";
import type { Workout, Routine, ExerciseTemplate, Set } from "./types.js";

const program = new Command();

program
  .name("hevy")
  .description("CLI for Hevy workout tracking")
  .version("1.0.0");

// ============================================
// Helper Functions
// ============================================

function formatDate(isoString: string): string {
  const date = new Date(isoString);
  return date.toLocaleDateString("en-US", {
    weekday: "short",
    month: "short",
    day: "numeric",
    year: "numeric",
  });
}

function formatTime(isoString: string): string {
  const date = new Date(isoString);
  return date.toLocaleTimeString("en-US", {
    hour: "numeric",
    minute: "2-digit",
  });
}

function formatDuration(startTime: string, endTime: string): string {
  const start = new Date(startTime);
  const end = new Date(endTime);
  const diffMs = end.getTime() - start.getTime();
  const diffMins = Math.round(diffMs / 60000);
  
  if (diffMins < 60) {
    return `${diffMins}min`;
  }
  const hours = Math.floor(diffMins / 60);
  const mins = diffMins % 60;
  return mins > 0 ? `${hours}h ${mins}min` : `${hours}h`;
}

function formatWeight(kg: number | null, unit: "kg" | "lbs" = "lbs"): string {
  if (kg === null) return "-";
  if (unit === "lbs") {
    return `${Math.round(kg * 2.20462)}lbs`;
  }
  return `${kg}kg`;
}

function formatSet(set: Set, unit: "kg" | "lbs" = "lbs"): string {
  const parts: string[] = [];
  
  if (set.weight_kg !== null) {
    parts.push(formatWeight(set.weight_kg, unit));
  }
  if (set.reps !== null) {
    parts.push(`${set.reps} reps`);
  }
  if (set.distance_meters !== null) {
    parts.push(`${set.distance_meters}m`);
  }
  if (set.duration_seconds !== null) {
    const mins = Math.floor(set.duration_seconds / 60);
    const secs = set.duration_seconds % 60;
    parts.push(mins > 0 ? `${mins}:${secs.toString().padStart(2, "0")}` : `${secs}s`);
  }
  if (set.rpe !== null) {
    parts.push(`RPE ${set.rpe}`);
  }
  
  const typePrefix = set.type !== "normal" ? `[${set.type}] ` : "";
  return typePrefix + (parts.length > 0 ? parts.join(" × ") : "-");
}

function printWorkoutSummary(workout: Workout, unit: "kg" | "lbs" = "lbs"): void {
  console.log(`\n📅 ${formatDate(workout.start_time)} - ${workout.title}`);
  console.log(`   ⏱️  ${formatTime(workout.start_time)} - ${formatTime(workout.end_time)} (${formatDuration(workout.start_time, workout.end_time)})`);
  
  if (workout.description) {
    console.log(`   📝 ${workout.description}`);
  }
  
  const totalSets = workout.exercises.reduce((sum, ex) => sum + ex.sets.length, 0);
  console.log(`   💪 ${workout.exercises.length} exercises, ${totalSets} sets`);
}

function printWorkoutDetail(workout: Workout, unit: "kg" | "lbs" = "lbs"): void {
  printWorkoutSummary(workout, unit);
  console.log("");
  
  for (const exercise of workout.exercises) {
    console.log(`   ${exercise.index + 1}. ${exercise.title}`);
    if (exercise.notes) {
      console.log(`      📝 ${exercise.notes}`);
    }
    for (const set of exercise.sets) {
      console.log(`      • ${formatSet(set, unit)}`);
    }
  }
}

function printRoutineSummary(routine: Routine): void {
  const totalSets = routine.exercises.reduce((sum, ex) => sum + ex.sets.length, 0);
  console.log(`• ${routine.title} (${routine.exercises.length} exercises, ${totalSets} sets)`);
}

function printRoutineDetail(routine: Routine, unit: "kg" | "lbs" = "lbs"): void {
  console.log(`\n🏋️ ${routine.title}`);
  if (routine.notes) {
    console.log(`   📝 ${routine.notes}`);
  }
  console.log(`   Created: ${formatDate(routine.created_at)}`);
  console.log("");
  
  for (const exercise of routine.exercises) {
    console.log(`   ${exercise.index + 1}. ${exercise.title}`);
    if (exercise.notes) {
      console.log(`      📝 ${exercise.notes}`);
    }
    if (exercise.rest_seconds) {
      console.log(`      ⏱️  Rest: ${exercise.rest_seconds}s`);
    }
    for (const set of exercise.sets) {
      const repRange = set.rep_range 
        ? `${set.rep_range.start}-${set.rep_range.end} reps`
        : set.reps ? `${set.reps} reps` : "";
      const weight = set.weight_kg ? formatWeight(set.weight_kg, unit) : "";
      const parts = [weight, repRange].filter(Boolean);
      console.log(`      • ${parts.join(" × ") || "-"}`);
    }
  }
}

// ============================================
// Commands
// ============================================

// Status command - check if configured
program
  .command("status")
  .description("Check API key configuration and connection")
  .action(async () => {
    if (!isConfigured()) {
      console.log("❌ Not configured - HEVY_API_KEY environment variable not set");
      console.log("");
      console.log("To get your API key:");
      console.log("  1. Go to https://hevy.com/settings?developer");
      console.log("  2. Generate an API key (requires Hevy Pro)");
      console.log("");
      console.log("Then set: export HEVY_API_KEY=\"your-key\"");
      process.exit(1);
    }

    console.log("✓ HEVY_API_KEY is set");
    
    try {
      const client = new HevyClient(getConfig());
      const count = await client.getWorkoutCount();
      console.log(`✓ Connected to Hevy API`);
      console.log(`✓ Account has ${count} workouts`);
    } catch (error) {
      console.log("❌ Failed to connect to Hevy API");
      console.error(error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Workouts command
program
  .command("workouts")
  .description("List recent workouts")
  .option("-n, --limit <number>", "Number of workouts to show", "5")
  .option("--all", "Fetch all workouts (may be slow)")
  .option("--json", "Output as JSON")
  .option("--kg", "Show weights in kg instead of lbs")
  .action(async (options: { limit: string; all?: boolean; json?: boolean; kg?: boolean }) => {
    const client = new HevyClient(getConfig());
    const unit = options.kg ? "kg" : "lbs";

    try {
      let workouts: Workout[];
      
      if (options.all) {
        console.log("Fetching all workouts...");
        workouts = await client.getAllWorkouts();
      } else {
        const limit = parseInt(options.limit, 10);
        workouts = await client.getRecentWorkouts(limit);
      }

      if (options.json) {
        console.log(JSON.stringify(workouts, null, 2));
        return;
      }

      if (workouts.length === 0) {
        console.log("No workouts found.");
        return;
      }

      console.log(`\n📊 ${workouts.length} workout${workouts.length !== 1 ? "s" : ""}:\n`);
      for (const workout of workouts) {
        printWorkoutSummary(workout, unit);
      }
      console.log("");
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Workout detail command
program
  .command("workout <id>")
  .description("Show detailed workout by ID")
  .option("--json", "Output as JSON")
  .option("--kg", "Show weights in kg instead of lbs")
  .action(async (id: string, options: { json?: boolean; kg?: boolean }) => {
    const client = new HevyClient(getConfig());
    const unit = options.kg ? "kg" : "lbs";

    try {
      const workout = await client.getWorkout(id);

      if (options.json) {
        console.log(JSON.stringify(workout, null, 2));
        return;
      }

      printWorkoutDetail(workout, unit);
      console.log("");
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Routines command
program
  .command("routines")
  .description("List all routines")
  .option("--json", "Output as JSON")
  .action(async (options: { json?: boolean }) => {
    const client = new HevyClient(getConfig());

    try {
      const routines = await client.getAllRoutines();

      if (options.json) {
        console.log(JSON.stringify(routines, null, 2));
        return;
      }

      if (routines.length === 0) {
        console.log("No routines found.");
        return;
      }

      console.log(`\n🏋️ ${routines.length} routine${routines.length !== 1 ? "s" : ""}:\n`);
      for (const routine of routines) {
        printRoutineSummary(routine);
      }
      console.log("");
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Routine detail command
program
  .command("routine <id>")
  .description("Show detailed routine by ID")
  .option("--json", "Output as JSON")
  .option("--kg", "Show weights in kg instead of lbs")
  .action(async (id: string, options: { json?: boolean; kg?: boolean }) => {
    const client = new HevyClient(getConfig());
    const unit = options.kg ? "kg" : "lbs";

    try {
      const routine = await client.getRoutine(id);

      if (options.json) {
        console.log(JSON.stringify(routine, null, 2));
        return;
      }

      printRoutineDetail(routine, unit);
      console.log("");
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Exercises command
program
  .command("exercises")
  .description("List exercise templates")
  .option("-s, --search <query>", "Search by name")
  .option("--custom", "Show only custom exercises")
  .option("--muscle <group>", "Filter by muscle group")
  .option("--json", "Output as JSON")
  .action(async (options: { search?: string; custom?: boolean; muscle?: string; json?: boolean }) => {
    const client = new HevyClient(getConfig());

    try {
      let templates: ExerciseTemplate[];
      
      if (options.search) {
        templates = await client.searchExerciseTemplates(options.search);
      } else {
        console.log("Fetching exercise templates...");
        templates = await client.getAllExerciseTemplates();
      }

      // Apply filters
      if (options.custom) {
        templates = templates.filter(t => t.is_custom);
      }
      if (options.muscle) {
        const muscle = options.muscle.toLowerCase();
        templates = templates.filter(t => 
          t.primary_muscle_group.toLowerCase().includes(muscle) ||
          t.secondary_muscle_groups.some(m => m.toLowerCase().includes(muscle))
        );
      }

      if (options.json) {
        console.log(JSON.stringify(templates, null, 2));
        return;
      }

      if (templates.length === 0) {
        console.log("No exercises found.");
        return;
      }

      console.log(`\n💪 ${templates.length} exercise${templates.length !== 1 ? "s" : ""}:\n`);
      for (const template of templates.slice(0, 50)) {
        const custom = template.is_custom ? " [custom]" : "";
        console.log(`• ${template.title}${custom}`);
        console.log(`  ${template.primary_muscle_group} | ${template.type} | ID: ${template.id}`);
      }
      if (templates.length > 50) {
        console.log(`\n... and ${templates.length - 50} more. Use --json for full list.`);
      }
      console.log("");
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Exercise history command
program
  .command("history <exerciseId>")
  .description("Show history for a specific exercise")
  .option("-n, --limit <number>", "Number of entries to show", "20")
  .option("--json", "Output as JSON")
  .option("--kg", "Show weights in kg instead of lbs")
  .action(async (exerciseId: string, options: { limit: string; json?: boolean; kg?: boolean }) => {
    const client = new HevyClient(getConfig());
    const unit = options.kg ? "kg" : "lbs";
    const limit = parseInt(options.limit, 10);

    try {
      // First get the exercise name
      let exerciseName = exerciseId;
      try {
        const template = await client.getExerciseTemplate(exerciseId);
        exerciseName = template.title;
      } catch {
        // If we can't get the template, just use the ID
      }

      const history = await client.getAllExerciseHistory(exerciseId);

      if (options.json) {
        console.log(JSON.stringify(history.slice(0, limit), null, 2));
        return;
      }

      if (history.length === 0) {
        console.log(`No history found for ${exerciseName}.`);
        return;
      }

      console.log(`\n📈 History for ${exerciseName} (${Math.min(limit, history.length)} of ${history.length} entries):\n`);
      
      let currentWorkout = "";
      for (const entry of history.slice(0, limit)) {
        const workoutHeader = `${formatDate(entry.workout_start_time)} - ${entry.workout_title}`;
        if (workoutHeader !== currentWorkout) {
          currentWorkout = workoutHeader;
          console.log(`\n${workoutHeader}`);
        }
        
        const weight = entry.weight_kg !== null ? formatWeight(entry.weight_kg, unit) : "";
        const reps = entry.reps !== null ? `${entry.reps} reps` : "";
        const rpe = entry.rpe !== null ? `RPE ${entry.rpe}` : "";
        const parts = [weight, reps, rpe].filter(Boolean);
        const typePrefix = entry.set_type !== "normal" ? `[${entry.set_type}] ` : "";
        console.log(`  • ${typePrefix}${parts.join(" × ")}`);
      }
      console.log("");
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Folders command
program
  .command("folders")
  .description("List routine folders")
  .option("--json", "Output as JSON")
  .action(async (options: { json?: boolean }) => {
    const client = new HevyClient(getConfig());

    try {
      const folders = await client.getAllRoutineFolders();

      if (options.json) {
        console.log(JSON.stringify(folders, null, 2));
        return;
      }

      if (folders.length === 0) {
        console.log("No routine folders found.");
        return;
      }

      console.log(`\n📁 ${folders.length} folder${folders.length !== 1 ? "s" : ""}:\n`);
      for (const folder of folders) {
        console.log(`• ${folder.title} (ID: ${folder.id})`);
      }
      console.log("");
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Count command
program
  .command("count")
  .description("Show total workout count")
  .action(async () => {
    const client = new HevyClient(getConfig());

    try {
      const count = await client.getWorkoutCount();
      console.log(`Total workouts: ${count}`);
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Create routine command
program
  .command("create-routine")
  .description("Create a new routine from JSON (reads from stdin or --file)")
  .option("-f, --file <path>", "Read routine JSON from file")
  .option("--json", "Output created routine as JSON")
  .action(async (options: { file?: string; json?: boolean }) => {
    const client = new HevyClient(getConfig());

    try {
      let input: string;
      
      if (options.file) {
        const fs = await import("node:fs");
        input = fs.readFileSync(options.file, "utf-8");
      } else {
        // Read from stdin
        const chunks: Buffer[] = [];
        for await (const chunk of process.stdin) {
          chunks.push(chunk);
        }
        input = Buffer.concat(chunks).toString("utf-8");
      }

      if (!input.trim()) {
        console.error("Error: No input provided. Pass JSON via stdin or --file");
        console.error("");
        console.error("Example JSON:");
        console.error(JSON.stringify({
          routine: {
            title: "Push Day",
            notes: "Focus on chest and triceps",
            exercises: [
              {
                exercise_template_id: "79D0BB3A",
                notes: "Warm up properly",
                rest_seconds: 90,
                sets: [
                  { type: "warmup", weight_kg: 20, reps: 15 },
                  { type: "normal", weight_kg: 60, reps: 10 },
                  { type: "normal", weight_kg: 60, reps: 10 },
                  { type: "normal", weight_kg: 60, reps: 10 }
                ]
              }
            ]
          }
        }, null, 2));
        process.exit(1);
      }

      const routineData = JSON.parse(input);
      const routine = await client.createRoutine(routineData);

      if (options.json) {
        console.log(JSON.stringify(routine, null, 2));
      } else {
        console.log(`✅ Created routine: ${routine.title}`);
        console.log(`   ID: ${routine.id}`);
        console.log(`   Exercises: ${routine.exercises.length}`);
      }
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Create routine folder command
program
  .command("create-folder <name>")
  .description("Create a new routine folder")
  .option("--json", "Output created folder as JSON")
  .action(async (name: string, options: { json?: boolean }) => {
    const client = new HevyClient(getConfig());

    try {
      const folder = await client.createRoutineFolder({
        routine_folder: { title: name }
      });

      if (options.json) {
        console.log(JSON.stringify(folder, null, 2));
      } else {
        console.log(`✅ Created folder: ${folder.title}`);
        console.log(`   ID: ${folder.id}`);
      }
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Update routine command
program
  .command("update-routine <id>")
  .description("Update an existing routine from JSON (reads from stdin or --file)")
  .option("-f, --file <path>", "Read routine JSON from file")
  .option("--json", "Output updated routine as JSON")
  .action(async (id: string, options: { file?: string; json?: boolean }) => {
    const client = new HevyClient(getConfig());

    try {
      let input: string;
      
      if (options.file) {
        const fs = await import("node:fs");
        input = fs.readFileSync(options.file, "utf-8");
      } else {
        const chunks: Buffer[] = [];
        for await (const chunk of process.stdin) {
          chunks.push(chunk);
        }
        input = Buffer.concat(chunks).toString("utf-8");
      }

      if (!input.trim()) {
        console.error("Error: No input provided. Pass JSON via stdin or --file");
        process.exit(1);
      }

      const routineData = JSON.parse(input);
      const routine = await client.updateRoutine(id, routineData);

      if (options.json) {
        console.log(JSON.stringify(routine, null, 2));
      } else {
        console.log(`✅ Updated routine: ${routine.title}`);
        console.log(`   ID: ${routine.id}`);
        console.log(`   Exercises: ${routine.exercises.length}`);
      }
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

// Create custom exercise command
program
  .command("create-exercise")
  .description("Create a custom exercise template")
  .requiredOption("--title <name>", "Exercise name")
  .requiredOption("--muscle <group>", "Primary muscle group")
  .option("--type <type>", "Exercise type", "weight_reps")
  .option("--equipment <category>", "Equipment category", "none")
  .option("--other-muscles <groups>", "Secondary muscles (comma-separated)")
  .option("--force", "Create even if exercise with same name exists")
  .option("--json", "Output created exercise as JSON")
  .action(async (options: { 
    title: string; 
    muscle: string; 
    type: string; 
    equipment: string;
    otherMuscles?: string;
    force?: boolean;
    json?: boolean 
  }) => {
    const client = new HevyClient(getConfig());

    try {
      // Check for existing exercise with same name (unless --force)
      if (!options.force) {
        const existing = await client.searchExerciseTemplates(options.title);
        const exactMatch = existing.find(
          e => e.title.toLowerCase() === options.title.toLowerCase()
        );
        
        if (exactMatch) {
          console.error(`❌ Exercise "${exactMatch.title}" already exists!`);
          console.error(`   ID: ${exactMatch.id}`);
          console.error(`   Muscle: ${exactMatch.primary_muscle_group}`);
          console.error(`   Type: ${exactMatch.type}`);
          console.error(`   Custom: ${exactMatch.is_custom ? "yes" : "no"}`);
          console.error("");
          console.error("Use --force to create a duplicate anyway.");
          process.exit(1);
        }
      }

      const exercise = await client.createExerciseTemplate({
        exercise: {
          title: options.title,
          muscle_group: options.muscle as any,
          exercise_type: options.type as any,
          equipment_category: options.equipment as any,
          other_muscles: options.otherMuscles?.split(",").map(m => m.trim()) as any,
        }
      });

      if (options.json) {
        console.log(JSON.stringify(exercise, null, 2));
      } else {
        console.log(`✅ Created exercise: ${exercise.title}`);
        console.log(`   ID: ${exercise.id}`);
        console.log(`   Muscle: ${exercise.primary_muscle_group}`);
        console.log(`   Type: ${exercise.type}`);
      }
    } catch (error) {
      console.error("Error:", error instanceof Error ? error.message : error);
      process.exit(1);
    }
  });

program.parse();
```

### src/config.ts

```typescript
/**
 * Configuration management for Hevy CLI
 * 
 * API key is read from HEVY_API_KEY environment variable.
 * No file-based config needed - keeps things simple and secure.
 */

export interface HevyConfig {
  apiKey: string;
}

const ENV_VAR_NAME = "HEVY_API_KEY";

/**
 * Get API key from environment variable
 */
export function getApiKey(): string | null {
  return process.env[ENV_VAR_NAME] ?? null;
}

/**
 * Check if API key is configured
 */
export function isConfigured(): boolean {
  const key = getApiKey();
  return key !== null && key.length > 0;
}

/**
 * Require API key or exit with helpful message
 */
export function requireApiKey(): string {
  const key = getApiKey();
  if (!key) {
    console.error(`Error: ${ENV_VAR_NAME} environment variable not set.`);
    console.error("");
    console.error("To get your API key:");
    console.error("  1. Go to https://hevy.com/settings?developer");
    console.error("  2. Generate an API key (requires Hevy Pro)");
    console.error("");
    console.error("Then set the environment variable:");
    console.error(`  export ${ENV_VAR_NAME}="your-api-key-here"`);
    console.error("");
    console.error("Or add it to your shell profile (~/.zshrc, ~/.bashrc, etc.)");
    process.exit(1);
  }
  return key;
}

/**
 * Get config object (for API client)
 */
export function getConfig(): HevyConfig {
  return {
    apiKey: requireApiKey(),
  };
}
```

### src/index.ts

```typescript
/**
 * Hevy CLI - TypeScript client and CLI for Hevy workout tracking API
 */

export { HevyClient } from "./api.js";
export { getApiKey, isConfigured, requireApiKey, getConfig } from "./config.js";
export type { HevyConfig } from "./config.js";
export * from "./types.js";
```

### src/types.ts

```typescript
// Hevy API Types - Generated from OpenAPI spec

// Enums
export type SetType = "warmup" | "normal" | "failure" | "dropset";

export type ExerciseType =
  | "weight_reps"
  | "reps_only"
  | "bodyweight_reps"
  | "bodyweight_assisted_reps"
  | "duration"
  | "weight_duration"
  | "distance_duration"
  | "short_distance_weight";

export type MuscleGroup =
  | "abdominals"
  | "shoulders"
  | "biceps"
  | "triceps"
  | "forearms"
  | "quadriceps"
  | "hamstrings"
  | "calves"
  | "glutes"
  | "abductors"
  | "adductors"
  | "lats"
  | "upper_back"
  | "traps"
  | "lower_back"
  | "chest"
  | "cardio"
  | "neck"
  | "full_body"
  | "other";

export type EquipmentCategory =
  | "none"
  | "barbell"
  | "dumbbell"
  | "kettlebell"
  | "machine"
  | "plate"
  | "resistance_band"
  | "suspension"
  | "other";

// Core types
export interface Set {
  index: number;
  type: SetType;
  weight_kg: number | null;
  reps: number | null;
  distance_meters: number | null;
  duration_seconds: number | null;
  rpe: number | null;
  custom_metric: number | null;
}

export interface RepRange {
  start: number | null;
  end: number | null;
}

export interface RoutineSet extends Set {
  rep_range?: RepRange | null;
}

export interface Exercise {
  index: number;
  title: string;
  notes: string;
  exercise_template_id: string;
  supersets_id: number | null;
  sets: Set[];
}

export interface RoutineExercise {
  index: number;
  title: string;
  rest_seconds: number | null;
  notes: string;
  exercise_template_id: string;
  supersets_id: number | null;
  sets: RoutineSet[];
}

export interface Workout {
  id: string;
  title: string;
  routine_id?: string;
  description: string;
  start_time: string;
  end_time: string;
  updated_at: string;
  created_at: string;
  exercises: Exercise[];
}

export interface Routine {
  id: string;
  title: string;
  folder_id: number | null;
  updated_at: string;
  created_at: string;
  notes?: string;
  exercises: RoutineExercise[];
}

export interface RoutineFolder {
  id: number;
  index: number;
  title: string;
  updated_at: string;
  created_at: string;
}

export interface ExerciseTemplate {
  id: string;
  title: string;
  type: ExerciseType;
  primary_muscle_group: MuscleGroup;
  secondary_muscle_groups: MuscleGroup[];
  is_custom: boolean;
}

export interface ExerciseHistoryEntry {
  workout_id: string;
  workout_title: string;
  workout_start_time: string;
  workout_end_time: string;
  exercise_template_id: string;
  weight_kg: number | null;
  reps: number | null;
  distance_meters: number | null;
  duration_seconds: number | null;
  rpe: number | null;
  custom_metric: number | null;
  set_type: SetType;
}

// Paginated responses
export interface PaginatedResponse<T> {
  page: number;
  page_count: number;
}

export interface WorkoutsResponse extends PaginatedResponse<Workout> {
  workouts: Workout[];
}

export interface RoutinesResponse extends PaginatedResponse<Routine> {
  routines: Routine[];
}

export interface ExerciseTemplatesResponse extends PaginatedResponse<ExerciseTemplate> {
  exercise_templates: ExerciseTemplate[];
}

export interface RoutineFoldersResponse extends PaginatedResponse<RoutineFolder> {
  routine_folders?: RoutineFolder[];
  // API sometimes returns 'routines' key for empty results
  routines?: RoutineFolder[];
}

export interface ExerciseHistoryResponse extends PaginatedResponse<ExerciseHistoryEntry> {
  exercise_history: ExerciseHistoryEntry[];
}

export interface WorkoutCountResponse {
  workout_count: number;
}

// Workout events (for sync)
export interface UpdatedWorkoutEvent {
  type: "updated";
  workout: Workout;
}

export interface DeletedWorkoutEvent {
  type: "deleted";
  id: string;
  deleted_at: string;
}

export type WorkoutEvent = UpdatedWorkoutEvent | DeletedWorkoutEvent;

export interface WorkoutEventsResponse extends PaginatedResponse<WorkoutEvent> {
  events: WorkoutEvent[];
}

// Request types for creating/updating
export interface CreateSetRequest {
  type: SetType;
  weight_kg?: number | null;
  reps?: number | null;
  distance_meters?: number | null;
  duration_seconds?: number | null;
  custom_metric?: number | null;
  rpe?: number | null;
  rep_range?: RepRange | null;
}

export interface CreateExerciseRequest {
  exercise_template_id: string;
  superset_id?: number | null;
  notes?: string | null;
  rest_seconds?: number | null;
  sets: CreateSetRequest[];
}

export interface CreateWorkoutRequest {
  workout: {
    title: string;
    description?: string | null;
    start_time: string;
    end_time: string;
    is_private?: boolean;
    exercises: CreateExerciseRequest[];
  };
}

export interface CreateRoutineRequest {
  routine: {
    title: string;
    folder_id?: number | null;
    notes?: string;
    exercises: CreateExerciseRequest[];
  };
}

export interface UpdateRoutineRequest {
  routine: {
    title: string;
    notes?: string | null;
    exercises: CreateExerciseRequest[];
  };
}

export interface CreateRoutineFolderRequest {
  routine_folder: {
    title: string;
  };
}

export interface CreateExerciseTemplateRequest {
  exercise: {
    title: string;
    exercise_type: ExerciseType;
    equipment_category: EquipmentCategory;
    muscle_group: MuscleGroup;
    other_muscles?: MuscleGroup[];
  };
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

