---
name: primitives-dsl
description: "Universal game architecture DSL with six primitives (LOOP, TILEGRID, CONTROLBLOCK, POOL, EVENT, DISPATCHER). Use when: (1) designing portable game/sim loops, (2) translating between architectures (68K ↔ Cell ↔ CUDA ↔ ECS), (3) explaining engine structure to AI agents, (4) refactoring chaos into explicit state + flow. Invocation produces: Primitive Map, Dataflow Sketch, Worked Example, Portability Notes."
---

# primitives-dsl — Universal Game Architecture Patterns

## What this skill does

Provides a small, portable DSL of **six universal primitives** that appear across 68K-era loops, Cell/PPU+SPU orchestration, CUDA/GPU kernels, and modern ECS engines.

Primitives: **LOOP** · **TILEGRID** · **CONTROLBLOCK** · **POOL** · **EVENT** · **DISPATCHER**

Use this skill to:
- Design a game/sim loop that ports cleanly across platforms
- Translate between architectures (68K ↔ Cell ↔ CUDA ↔ ECS)
- Explain engine structure to AI agents with minimal ambiguity
- Produce "worked examples" using the same primitive vocabulary every time

## When to use it

- Starting a new subsystem and want a portable mental model
- Refactoring chaos into explicit state + flow
- Mapping legacy code to modern patterns
- Designing constrained-device / edge / "shareware for the future" loops

## When NOT to use it

- Don't invent new primitives (keep the vocabulary stable)
- Don't debate engine religion (Unity vs Unreal vs custom). Translate, don't preach.
- Don't skip the concrete artifact: **every use must end in a diagram, table, or pseudocode**

## The DSL (definitions)

**LOOP**
A repeated update cycle with explicit phases. Owns time slicing and ordering.

**TILEGRID**
A spatial index with stable adjacency rules (2D/3D grids, nav tiles, zone cells, chunk maps).

**CONTROLBLOCK**
A compact, authoritative state record (flags, counters, handles, timers) used to coordinate behavior and enforce constraints.

**POOL**
A bounded allocator for frequently-created things (entities, bullets, particles, jobs). No unbounded `new` in hot paths.

**EVENT**
A structured message representing "something happened" with minimal payload and explicit routing metadata.

**DISPATCHER**
Routes work and events to handlers (CPU threads, SPUs, GPU kernels, ECS systems). Also where scheduling policy lives.

## Output contract (what you must produce)

When invoked, produce:

1. **Primitive Map** — Identify which parts of the system correspond to each primitive
2. **Dataflow Sketch** — Text diagram or table describing movement of state/events
3. **One Worked Example** — Or cite an existing example file
4. **Portability Notes** — How this maps to 68K / Cell / CUDA / ECS

## Invocation patterns (copy/paste prompts)

```
"Apply primitives-dsl to design a loop for ___ . Provide a Primitive Map + Dataflow + Portability."

"Translate this architecture into LOOP/TILEGRID/CONTROLBLOCK/POOL/EVENT/DISPATCHER."

"Given these constraints (___), propose a primitives-dsl design and a worked example."
```

## Guardrails / style rules

- Use primitive names in **ALL CAPS**
- Prefer **tables** over paragraphs for mappings
- Use **tight pseudocode** (no full implementations)
- Always name the CONTROLBLOCK fields explicitly
- Always specify POOL bounds (even if guessed)
- EVENTS must have a routing key or channel
- DISPATCHER must declare policy: FIFO, priority, fixed-step, budgeted, etc.

## References

- **Quick Card**: [`assets/quick_card.md`](assets/quick_card.md) — One-page reference
- **Architecture Mapping**: [`references/architecture_mapping.md`](references/architecture_mapping.md) — Platform translation table + full code examples
- **Worked Examples**:
  - [`references/example_shooter.md`](references/example_shooter.md) — Classic shooter loop
  - [`references/example_mall_tick.md`](references/example_mall_tick.md) — GLITCHDEXMALL zone sim
  - [`references/example_npc_step.md`](references/example_npc_step.md) — NPC state machine step

## External Resources

- [Anthropic Skills Repository](https://github.com/anthropics/skills) — Skill creation patterns
- [Alien Bash II](https://github.com/) — 68K source extraction (Glenn Cumming, open domain)
- NVIDIA CUDA Programming Guide — Modern GPU primitive patterns
- Cell Broadband Engine Programming Handbook — SPE work distribution

## [Additional Markdown]

### assets/quick_card.md

# PRIMITIVES DSL — QUICK CARD (v1)

Six primitives that keep your architecture portable across eras.

---

## 1) LOOP

**Purpose:** Owns time and ordering.
**Questions it answers:** "When do things happen? In what sequence? At what rate?"

**Common forms:**
- fixed-step tick (simulation) + variable render
- budgeted tick (edge devices)
- multi-rate loop (AI slower than physics)

**Minimum spec:**
- phases: INPUT → SIM → AI → EVENTS → RENDER → HOUSEKEEPING
- tick rate and budgets declared

---

## 2) TILEGRID

**Purpose:** Stable spatial index + adjacency.
**Questions:** "Where is it? What is nearby? What can connect?"

**Common forms:**
- 2D tile map, 3D voxel chunks, zone graph, navmesh cells

**Minimum spec:**
- coordinate system + adjacency rule
- lookup: cell(x,y,…) → occupancy / tags / links

---

## 3) CONTROLBLOCK

**Purpose:** Authoritative compact state record.
**Questions:** "What is true right now? What's the mode? What's locked?"

**Common forms:**
- entity state struct, job descriptor, DMA control block, ECS component bundle

**Minimum spec:**
- fields list (flags/counters/handles/timers)
- ownership: who writes it vs reads it

---

## 4) POOL

**Purpose:** Bounded allocation + reuse.
**Questions:** "How many of these can exist? What happens at limit?"

**Common forms:**
- entity pool, bullet pool, job pool, audio voice pool, packet pool

**Minimum spec:**
- capacity number
- overflow policy: drop / recycle / backpressure

---

## 5) EVENT

**Purpose:** Minimal message that something happened.
**Questions:** "What changed? Who should care? How do we avoid tight coupling?"

**Common forms:**
- ring-buffer event stream, pub/sub topic, command queue, RPC-ish packets

**Minimum spec:**
- type
- routing key/channel
- payload (small)
- timestamp or tick index

---

## 6) DISPATCHER

**Purpose:** Routes events + schedules work.
**Questions:** "Who handles what? With what priority? On what compute?"

**Common forms:**
- system scheduler, job graph executor, SPU task launcher, GPU kernel launcher

**Minimum spec:**
- handler map: event type → handler
- policy: FIFO / priority / budgeted / deterministic
- concurrency model: single-thread / worker pool / heterogeneous

---

## Pattern Mantra

**State lives in CONTROLBLOCKS.**
**Things live in POOLS.**
**Changes move as EVENTS.**
**DISPATCHER decides where work runs.**
**LOOP decides when work runs.**
**TILEGRID makes "nearby" cheap.**

---

## Physics Mapping (why these six)

| Primitive | Maps To |
|-----------|---------|
| LOOP | Time (causality) |
| TILEGRID | Space (geometry) |
| CONTROLBLOCK | Entity (conservation) |
| POOL | Resources (thermodynamics) |
| EVENT | Change (information) |
| DISPATCHER | Control (causality) |

> "These patterns emerged independently on three architectures because they map to physics, not design trends."

### references/architecture_mapping.md

# Architecture Mapping — 68K → Cell → CUDA → ECS

This is a translation table, not a judgment table.

## Translation Table

| Primitive | 68K-era / classic | Cell (PPU/SPU) | CUDA / GPU | Modern ECS |
|-----------|-------------------|----------------|------------|------------|
| **LOOP** | `main() while(running) { tick(); }` | PPU master loop orchestrates SPU jobs | CPU host loop launches kernels per step | "World tick" runs systems in order |
| **TILEGRID** | tilemap arrays; sector maps | SPU reads tile chunks via DMA | grids/chunks as buffers; texture-like access | spatial hash, grid components, zone graph |
| **CONTROLBLOCK** | structs; bitflags; state machines | control blocks describe DMA/jobs; state structs per actor | kernel params + per-entity structs in buffers | component data, archetype chunks, state blobs |
| **POOL** | fixed arrays for entities/bullets | job pools + preallocated SPU buffers | device buffers, arena allocators, compaction | entity pools, component pools, job pools |
| **EVENT** | message queues; ring buffers | mailbox + command lists + job completion signals | append buffers; prefix sums; event flags | event bus, command buffers, reactive systems |
| **DISPATCHER** | switch/case + function pointers | PPU dispatcher launches SPU tasks | kernel launch scheduler + stream policy | system scheduler + job system |

## Portability Notes

- **68K** teaches explicit loops and bounded memory (POOL discipline)
- **Cell** teaches dispatch + data movement (DISPATCHER + CONTROLBLOCK as contracts)
- **CUDA** teaches batching and locality (TILEGRID + POOL as buffers, EVENTS as streams)
- **ECS** teaches data-oriented CONTROLBLOCKS (components) and predictable scheduling

## "Same shape, different metal"

When porting, **keep**:
- CONTROLBLOCK field meanings stable
- EVENTS stable in name and route keys
- DISPATCHER policy explicit (determinism, budgets)

Only **change**:
- execution backend (thread/SPU/kernel/system)
- memory layout (arrays-of-structs vs structs-of-arrays)

---

# Deep Dive: Full Code Examples

The sections below show actual implementations across architectures. Read these when you need concrete syntax, not just concepts.

## LOOP

**Definition:** Execute the same operation N times in predictable sequence with known stride.

### 68K/Amiga (1995) — Alien Bash II

```asm
; Main game loop (from main/main.s:135-186)
; Runs at 50Hz, synchronized to VBlank
Main_Game_Routine:
    move.l  a6,d0                ; current schedule
    cmp.l   #GAME_LOOP,d0
    bne     .check_pause

    jsr     Sync_To_VBlank       ; Wait for frame boundary (20ms)
    jsr     Read_Input           ; INPUT
    jsr     Update_Player        ; UPDATE
    jsr     Update_Aliens        ; UPDATE (100-alien pool)
    jsr     Update_Projectiles   ; UPDATE (50-projectile pool)
    jsr     Collision_Check      ; COLLIDE
    jsr     Render_Screen        ; RENDER
    bra     Main_Game_Routine
```

**Key Property:** 50Hz hardware-enforced by VBlank interrupt.

### Cell SPE (2006)

```c
// PPE main loop dispatches to 6 SPEs
void ppe_main() {
    while (running) {
        sync_to_vsync();  // 60Hz frame boundary
        
        // INPUT: Read controller (PPE only)
        read_input();
        
        // UPDATE: Distribute to 6 SPEs (16 aliens each)
        for (int spu = 0; spu < 6; spu++) {
            spu_write_mailbox(spu, JOB_UPDATE_ALIENS);
        }
        wait_for_all_spes();
        
        // COLLIDE: PPE coordinates (SPEs can't sync)
        collision_check();
        
        // RENDER: GPU async
        queue_render_commands();
    }
}
```

**Key Property:** UPDATE parallelized across SPEs, but frame boundaries are sequential.

### CUDA GPU (2008+)

```cuda
// Host loop launches kernels
void cuda_main() {
    while (running) {
        // INPUT: CPU reads controller
        read_input();
        
        // UPDATE: Launch kernels
        update_aliens<<<blocks, threads>>>();
        update_projectiles<<<blocks, threads>>>();
        
        // COLLIDE: Separate kernel
        collision_check<<<blocks, threads>>>();
        
        cudaDeviceSynchronize();  // Frame boundary
        
        // RENDER: OpenGL/Vulkan
        render();
    }
}
```

**Key Property:** Kernels are parallel, but frame sync is explicit.

### Modern ECS (Unity/Unreal-ish)

```typescript
// System update tick (from game.ts)
function gameLoop(timestamp: number) {
    if (!state.running) return;
    
    // Delta time with spike protection
    let dt = (timestamp - state.lastFrameTime) / 1000;
    dt = Math.min(dt, 0.05);  // Max 50ms
    state.lastFrameTime = timestamp;
    
    // INPUT: Sample adapter
    const intent = state.adapter.sample(dt);
    
    // UPDATE + COLLIDE: Brain function
    updateGame(state, intent);
    
    // RENDER: Observer function
    renderCallback(state, ctx);
    
    requestAnimationFrame(gameLoop);
}
```

**Key Property:** `requestAnimationFrame` provides vsync, delta time handles variable framerate.

---

## TILEGRID

**Definition:** Uniform spatial subdivision where each cell is a fixed work unit.

### 68K/Amiga (1995)

```asm
; Level data: 64×64 tiles, 16 pixels each
; RLE compressed in ROM, decompressed to RAM

TILE_SIZE       equ 16      ; pixels
MAP_WIDTH       equ 64      ; tiles
MAP_HEIGHT      equ 64      ; tiles

; Collision check: entity position → tile lookup
Check_Tile_Collision:
    move.w  entity_x,d0
    lsr.w   #4,d0           ; divide by 16 (>> 4)
    move.w  entity_y,d1
    lsr.w   #4,d1
    mulu    #MAP_WIDTH,d1   ; row offset
    add.w   d0,d1           ; + column
    lea     tile_map,a0
    move.b  (a0,d1.w),d0    ; fetch tile type
    rts
```

### Cell SPE (2006)

```c
// SPE processes 128-byte aligned tile sectors (8×8 tiles)
void spe_process_tile_sector(uint8_t* tiles, collision_t* out) {
    // DMA fetch 128 bytes (8×8 tiles)
    dma_get(local_tiles, main_memory_ptr, 128);
    dma_wait_all();
    
    // Process all 64 tiles in sector
    for (int i = 0; i < 64; i++) {
        uint8_t tile = local_tiles[i];
        out[i] = (tile & SOLID_FLAG) ? COLLISION : NONE;
    }
    
    dma_put(out, result_ptr, sizeof(collision_t) * 64);
}
```

**Key Property:** Each SPE processes one 128-byte sector, not individual tiles.

### CUDA GPU (2008+)

```cuda
__global__ void process_tiles(uint8_t* level_map, int stride,
                              collision_t* collisions) {
    int tile_idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (tile_idx >= total_tiles) return;
    
    int ty = tile_idx / stride;
    int tx = tile_idx % stride;
    
    uint8_t tile = level_map[ty * stride + tx];
    collisions[tile_idx] = (tile & SOLID_FLAG) ? COLLISION : NONE;
}
```

**Key Property:** Warp processes 32 consecutive tiles (perfect coalescing).

### Modern ECS (TypeScript)

```typescript
// From primitives.ts
export interface Tile {
    readonly size: 64;        // Fixed 64×64
    grid_x: number;
    grid_y: number;
    material: MaterialID;
    walkable: boolean;
    texture_id?: TextureID;
    height?: number;
    light_level?: number;
}

// Collision check: world → tile → lookup
function isBlocked(x: number, y: number, map: HybridMapJSON): boolean {
    const tileX = Math.floor(x);
    const tileY = Math.floor(y);
    if (tileX < 0 || tileX >= map.width) return true;
    if (tileY < 0 || tileY >= map.height) return true;
    return map.tiles[tileY][tileX] > 0;  // Non-zero = wall
}
```

---

## CONTROLBLOCK

**Definition:** Fixed-size entity state struct.

### 68K/Amiga (1995)

```asm
; Alien control block: 50 bytes (from alien_routines.s)
; Fixed layout for predictable access
ALIEN_CB_SIZE   equ 50

                rsreset
alien_active    rs.b 1      ; +0:  active flag
alien_type      rs.b 1      ; +1:  alien type
alien_x         rs.w 1      ; +2:  x position
alien_y         rs.w 1      ; +4:  y position
alien_vx        rs.w 1      ; +6:  x velocity
alien_vy        rs.w 1      ; +8:  y velocity
alien_health    rs.w 1      ; +10: health
alien_state     rs.b 1      ; +12: behavior state
alien_frame     rs.b 1      ; +13: animation frame
; ... more fields to 50 bytes
```

### Cell SPE (2006)

```c
// Fixed struct for DMA alignment
typedef struct __attribute__((aligned(16))) {
    uint8_t  active;
    uint8_t  type;
    int16_t  x, y;
    int16_t  vx, vy;
    int16_t  health;
    uint8_t  state;
    uint8_t  frame;
    uint8_t  padding[6];  // Pad to 16-byte boundary
} alien_cb_t;

_Static_assert(sizeof(alien_cb_t) == 16, "CB must be 16 bytes for DMA");
```

### CUDA GPU (2008+)

```cuda
// Structure-of-Arrays for coalesced access
struct AlienSOA {
    float* x;       // All x positions contiguous
    float* y;       // All y positions contiguous
    float* vx;
    float* vy;
    int* health;
    int* state;
};

__global__ void update_aliens(AlienSOA aliens, int count) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= count) return;
    
    // Coalesced reads (all threads read adjacent memory)
    float x = aliens.x[i];
    float vx = aliens.vx[i];
    
    // Update
    aliens.x[i] = x + vx;
}
```

**Key Property:** GPU prefers Structure-of-Arrays over Array-of-Structures.

### Modern ECS (TypeScript)

```typescript
// From primitives.ts
export interface Entity {
    sprite_id: SpriteID;
    position: TilePosition;
    velocity?: [number, number];
    facing?: number;
    current_frame?: number;
    behavior_type?: BehaviorType;
    behavior_loop: () => void;
    state?: string;
    health?: number;
    max_health?: number;
    attack_range?: number;
    attack_damage?: number;
}
```

---

## POOL

**Definition:** Pre-allocated collection with slot reuse.

### 68K/Amiga (1995)

```asm
; Pre-allocated pool (NO malloc during gameplay)
; From alien_routines.s
.align 4
alien_pool:     .fill 50 * 100   ; 5000 bytes (100 aliens × 50 bytes)

Spawn_Alien:
    lea     alien_pool,a0
    move.w  #99,d0
.search:
    tst.b   (a0)                 ; Check active flag
    beq     .found
    adda.l  #50,a0               ; Next CB
    dbra    d0,.search
    rts                          ; Pool exhausted

.found:
    move.b  #1,(a0)              ; Mark active (reuse slot)
    move.w  spawn_x,2(a0)        ; Set x
    move.w  spawn_y,4(a0)        ; Set y
    rts
```

### Cell SPE (2006)

```c
#define MAX_ALIENS 100
alien_cb_t alien_pool[MAX_ALIENS];  // Static allocation

void spawn_alien(float x, float y) {
    // SPE cannot allocate; must reuse pool
    for (int i = 0; i < MAX_ALIENS; i++) {
        if (!alien_pool[i].active) {
            alien_pool[i].active = 1;
            alien_pool[i].x = x;
            alien_pool[i].y = y;
            return;
        }
    }
    // Pool exhausted (drops spawn, no error)
}
```

### CUDA GPU (2008+)

```cuda
__device__ AlienCB d_aliens[MAX_ALIENS];  // Pre-allocated
__device__ int free_slot_counter = 0;

__global__ void spawn_aliens(float* spawn_x, float* spawn_y, int count) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= count) return;
    
    // Atomically find free slot
    int slot = atomicAdd(&free_slot_counter, 1);
    if (slot < MAX_ALIENS) {
        d_aliens[slot].active = true;
        d_aliens[slot].x = spawn_x[i];
        d_aliens[slot].y = spawn_y[i];
    }
}
```

### Modern ECS (TypeScript)

```typescript
// Pool pattern from entity management
const MAX_ENTITIES = 100;
const entityPool: Entity[] = [];

// Initialize pool at startup
function initPool() {
    for (let i = 0; i < MAX_ENTITIES; i++) {
        entityPool.push(createEntity(SpriteID.NONE, 0, 0, () => {}));
    }
}

// Spawn: find inactive slot
function spawn(sprite: SpriteID, x: number, y: number): Entity | null {
    for (const entity of entityPool) {
        if (!entity.active) {
            entity.active = true;
            entity.sprite_id = sprite;
            entity.position.tile_x = x;
            entity.position.tile_y = y;
            return entity;
        }
    }
    return null;  // Pool exhausted
}

// Despawn: mark inactive (don't delete)
function despawn(entity: Entity) {
    entity.active = false;
}
```

---

## EVENT

**Definition:** Small shared state that changes processing flow.

### 68K/Amiga (1995)

```asm
; Global flags (from panel_routines.s:750-776)
Number_Of_Keys:         ds.w 1      ; Key count
Gate_Opened:            ds.b 1      ; Gate state
Generator_Destroyed:    ds.b 1      ; Level complete flag
Schedule_Entry:         ds.w 1      ; Current game state

; Usage: poll flag each frame
Check_Level_Complete:
    tst.b   Generator_Destroyed
    beq     .not_complete
    move.w  #END_LEVEL,Schedule_Entry
.not_complete:
    rts
```

### Cell SPE (2006)

```c
// Flags via mailbox (PPE ↔ SPE communication)
void spe_check_flags() {
    LevelFlags flags = fetch_flags();  // DMA get
    
    if (flags.generator_destroyed) {
        spu_write_mailbox(PPE, EVENT_LEVEL_COMPLETE);
    }
}
```

### CUDA GPU (2008+)

```cuda
__shared__ uint32_t level_flags;  // Fast shared memory

__global__ void game_kernel(uint32_t* global_flags) {
    // One thread loads to shared
    if (threadIdx.x == 0) {
        level_flags = *global_flags;
    }
    __syncthreads();
    
    // All threads check flag
    if (level_flags & GENERATOR_DESTROYED) {
        return;  // Early exit
    }
    
    update_enemy(threadIdx.x);
}
```

### Modern ECS (TypeScript)

```typescript
// Event flags pattern
interface LevelFlags {
    generator_destroyed: boolean;
    wall_removed: boolean;
    zone_entered: string | null;
}

// In game state
const flags: LevelFlags = {
    generator_destroyed: false,
    wall_removed: false,
    zone_entered: null
};

// Polled each frame in updateGame()
function checkEvents(state: GameState) {
    if (state.flags.generator_destroyed && 
        state.schedule === 'GAME_LOOP') {
        state.schedule = 'END_LEVEL';
        // Could also emit to event queue for observers
    }
}
```

---

## DISPATCHER

**Definition:** State machine that orchestrates which work runs when.

### 68K/Amiga (1995)

```asm
; Branch table dispatcher (from main.s)
Main_Dispatcher:
    move.w  Schedule_Entry,d0
    cmp.w   #GAME_LOOP,d0
    beq     Do_Game_Loop
    cmp.w   #PAUSE,d0
    beq     Do_Pause
    cmp.w   #END_LEVEL,d0
    beq     Do_End_Level
    bra     Main_Dispatcher

Do_Game_Loop:
    jsr     Update_All
    jsr     Collision_Check
    jsr     Render
    bra     Main_Dispatcher

Do_Pause:
    ; No updates, just wait for input
    jsr     Check_Resume_Input
    bra     Main_Dispatcher

Do_End_Level:
    jsr     Load_Next_Level
    move.w  #GAME_LOOP,Schedule_Entry
    bra     Main_Dispatcher
```

### Cell SPE (2006)

```c
void ppe_dispatcher() {
    ScheduleState state = GAME_LOOP;
    
    while (state != QUIT) {
        switch (state) {
        case GAME_LOOP:
            // Queue parallel work
            dispatch_to_spes(JOB_UPDATE);
            wait_for_spes();
            
            if (check_level_complete()) {
                state = END_LEVEL;
            }
            break;
            
        case PAUSE:
            // SPEs idle
            if (check_resume_input()) {
                state = GAME_LOOP;
            }
            break;
            
        case END_LEVEL:
            load_next_level();
            state = GAME_LOOP;
            break;
        }
    }
}
```

### CUDA GPU (2008+)

```cuda
// Host-side state machine (GPU workers don't decide)
void cuda_dispatcher() {
    ScheduleState state = GAME_LOOP;
    
    while (state != QUIT) {
        switch (state) {
        case GAME_LOOP:
            update_aliens<<<blocks, threads>>>();
            update_projectiles<<<blocks, threads>>>();
            collision_check<<<blocks, threads>>>();
            cudaDeviceSynchronize();
            
            if (is_level_complete()) {
                state = END_LEVEL;
            }
            break;
            
        case PAUSE:
            // GPU idle
            if (is_resume_input()) {
                state = GAME_LOOP;
            }
            break;
        }
    }
}
```

### Modern ECS (TypeScript)

```typescript
// From game loop pattern
type ScheduleState = 'GAME_LOOP' | 'PAUSE' | 'END_LEVEL' | 'MENU';

function updateGame(state: GameState, intent: Intent): void {
    switch (state.schedule) {
        case 'GAME_LOOP':
            updatePlayerFromIntent(state.player, state.hybridMap, intent);
            updateEntities(state.entities, intent.dt);
            checkCollisions(state);
            
            if (state.flags.level_complete) {
                state.schedule = 'END_LEVEL';
            }
            break;
            
        case 'PAUSE':
            // Only check for unpause
            if (intent.actions.pause) {
                state.schedule = 'GAME_LOOP';
            }
            break;
            
        case 'END_LEVEL':
            loadNextLevel(state);
            state.schedule = 'GAME_LOOP';
            break;
    }
}
```

---

## The Universal Truth

All four architectures implement the same algorithm:

1. **LOOP** at frame boundaries (causality)
2. **TILEGRID** for spatial work distribution (geometry)
3. **CONTROLBLOCK** for predictable entity state (conservation)
4. **POOL** for bounded resource usage (thermodynamics)
5. **EVENT** for state change coordination (information)
6. **DISPATCHER** for control flow (causality)

The language, syntax, and parallelism differ. The architecture does not.

### references/example_mall_tick.md

# Worked Example 2 — Mall Simulation Tick

Goal: a mall "world tick" that updates zones, cloud pressure, NPC drift, and discoveries.

## Primitive Map

| Primitive | Instance |
|-----------|----------|
| **LOOP** | sim tick @ 10Hz (budgeted) |
| **TILEGRID** | zones + adjacency graph (zone cells) |
| **CONTROLBLOCK** | ZoneCB, CloudCB, NPC_CB |
| **POOL** | NPCPool (256), ArtifactPool (1024), EventPool (4096) |
| **EVENT** | EnterZone, Interact, Contradiction, Discovery |
| **DISPATCHER** | budgeted scheduler (some systems can skip if over budget) |

## CONTROLBLOCKs (minimum fields)

**CloudCB**
- level (0..100)
- mood_id
- drift
- last_event_tick
- budget_ms

**ZoneCB**
- zone_id
- turbulence
- resonance
- qbit_aggregate (optional)
- occupant_count

**NPC_CB**
- npc_id
- zone_id
- state_id
- intent
- never_rule_mask
- contradiction_threshold

## LOOP Pseudocode (budgeted)

```
LOOP tick(dt):
    DISPATCHER.budget_start(CloudCB.budget_ms)

    DISPATCHER.run(System_UpdateCloud)       # CloudCB
    DISPATCHER.run(System_UpdateZones)       # ZoneCB from CloudCB + events
    DISPATCHER.run(System_NPC_Intents)       # writes NPC_CB.intent
    DISPATCHER.run(System_NPC_Move)          # zone transitions emit EnterZone
    DISPATCHER.run(System_Interactions)      # emits Interact/Discovery
    DISPATCHER.run(System_Contradictions)    # emits Contradiction when thresholds crossed
    DISPATCHER.run(System_ApplyEvents)       # authoritative state changes
    DISPATCHER.run(System_Cleanup)           # pool housekeeping

    DISPATCHER.budget_end()
```

## Portability Notes

| Platform | Translation |
|----------|-------------|
| **Edge** | DISPATCHER can skip lower-priority systems if budget exceeded |
| **GPU** | zone updates and NPC move scoring can batch; EVENTS as append streams |
| **ECS** | Zones are entities; adjacency is TILEGRID; cloud is singleton CONTROLBLOCK |

---

# Deep Dive: Full Implementation

The sections below show complete TypeScript/QBIT implementations.

```typescript
// Zone as spatial partition
interface Zone {
    id: string;
    name: string;
    type: 'STORE' | 'CORRIDOR' | 'FOOD_COURT' | 'ANCHOR' | 'UTILITY';
    
    // TILEGRID: Bounds in tile coordinates
    bounds: {
        min_x: number;
        min_y: number;
        max_x: number;
        max_y: number;
    };
    
    // Zone properties
    capacity: number;           // Max NPCs
    current_occupancy: number;  // Current count
    vibe_vector: VibeVector;    // Aesthetic state
    
    // Connections to adjacent zones
    exits: Exit[];
    
    // Zone-specific behavior
    behavior_type: ZoneBehavior;
}

// NPC as CONTROLBLOCK with QBIT state
interface MallNPC {
    id: string;
    active: boolean;
    
    // Position
    zone_id: string;
    x: number;
    y: number;
    
    // QBIT behavioral state (8 axes)
    qbit: {
        energy: number;      // -1 (exhausted) to +1 (energetic)
        social: number;      // -1 (avoidant) to +1 (seeking)
        purpose: number;     // -1 (browsing) to +1 (mission)
        wealth: number;      // -1 (broke) to +1 (spending)
        patience: number;    // -1 (frustrated) to +1 (relaxed)
        conformity: number;  // -1 (rebel) to +1 (follower)
        nostalgia: number;   // -1 (modern) to +1 (retro)
        hunger: number;      // -1 (full) to +1 (hungry)
    };
    
    // Behavior state machine
    state: 'WALKING' | 'BROWSING' | 'PURCHASING' | 'EATING' | 'RESTING' | 'LEAVING';
    state_timer: number;
    
    // Target
    destination_zone: string | null;
    path: string[];  // Zone IDs to traverse
}
```

## Zone Pool Management (POOL)

```typescript
// Pre-allocated NPC pool
const MAX_NPCS = 500;
const npcPool: MallNPC[] = [];

// Per-zone occupancy tracking (no per-frame allocation)
const zoneOccupancy: Map<string, MallNPC[]> = new Map();

function initMallPools(zones: Zone[]) {
    // Initialize NPC pool
    for (let i = 0; i < MAX_NPCS; i++) {
        npcPool.push(createEmptyNPC(i));
    }
    
    // Initialize zone occupancy maps
    for (const zone of zones) {
        zoneOccupancy.set(zone.id, []);
    }
}

function spawnNPC(zone: Zone, qbit: QBITState): MallNPC | null {
    // Check zone capacity
    const occupants = zoneOccupancy.get(zone.id)!;
    if (occupants.length >= zone.capacity) {
        return null;  // Zone full
    }
    
    // Find inactive slot in pool
    for (const npc of npcPool) {
        if (!npc.active) {
            npc.active = true;
            npc.zone_id = zone.id;
            npc.qbit = { ...qbit };
            npc.state = 'WALKING';
            
            // Add to zone tracking
            occupants.push(npc);
            zone.current_occupancy++;
            
            return npc;
        }
    }
    return null;  // Global pool exhausted
}
```

## Zone Event System (EVENT)

```typescript
// Zone-level flags (polled each tick)
interface ZoneFlags {
    overcrowded: boolean;      // occupancy > 80% capacity
    vibe_shifted: boolean;     // Significant vibe change
    incident_active: boolean;  // Security event
    anchor_effect: boolean;    // Adjacent to anchor store
}

// Mall-level events (propagate across zones)
interface MallEvents {
    time_of_day: 'MORNING' | 'LUNCH' | 'AFTERNOON' | 'EVENING' | 'CLOSING';
    day_of_week: 'WEEKDAY' | 'WEEKEND';
    special_event: string | null;  // "SALE", "HOLIDAY", etc.
    security_level: number;        // 0-100
}

// Calculate zone flags from state
function computeZoneFlags(zone: Zone): ZoneFlags {
    const occupancy_pct = zone.current_occupancy / zone.capacity;
    
    return {
        overcrowded: occupancy_pct > 0.8,
        vibe_shifted: zone.vibe_vector.delta > VIBE_THRESHOLD,
        incident_active: false,  // Set by security system
        anchor_effect: zone.exits.some(e => 
            getZone(e.target_zone)?.type === 'ANCHOR'
        )
    };
}
```

## Zone Tick Dispatcher (DISPATCHER + LOOP)

```typescript
// Main simulation tick (runs at 10Hz for large-scale sim)
function mallSimTick(dt: number) {
    // PHASE 1: Gather global inputs
    updateTimeOfDay();
    const mallEvents = computeMallEvents();
    
    // PHASE 2: Update each zone
    for (const zone of zones) {
        zoneUpdate(zone, mallEvents, dt);
    }
    
    // PHASE 3: Process zone transitions (NPCs moving between zones)
    processZoneTransitions();
    
    // PHASE 4: Propagate events
    propagateZoneEvents();
}

function zoneUpdate(zone: Zone, events: MallEvents, dt: number) {
    const flags = computeZoneFlags(zone);
    const occupants = zoneOccupancy.get(zone.id)!;
    
    // Update each NPC in zone
    for (const npc of occupants) {
        if (!npc.active) continue;
        
        // QBIT behavioral step
        updateNPCQBIT(npc, zone, flags, events, dt);
        
        // State machine (mini-DISPATCHER)
        switch (npc.state) {
            case 'WALKING':
                moveNPCTowardDestination(npc, dt);
                if (atDestination(npc)) {
                    npc.state = decideNextState(npc, zone);
                }
                break;
                
            case 'BROWSING':
                npc.state_timer -= dt;
                // QBIT influence: low patience = shorter browse
                const patience_mod = (1 + npc.qbit.patience) / 2;
                if (npc.state_timer <= 0) {
                    if (npc.qbit.wealth > 0.3 && Math.random() < 0.3) {
                        npc.state = 'PURCHASING';
                    } else {
                        npc.state = 'WALKING';
                        npc.destination_zone = pickNextZone(npc);
                    }
                }
                break;
                
            case 'PURCHASING':
                npc.state_timer -= dt;
                if (npc.state_timer <= 0) {
                    npc.qbit.wealth -= 0.2;  // Spent money
                    npc.qbit.purpose -= 0.1; // Completed goal
                    npc.state = 'WALKING';
                }
                break;
                
            case 'EATING':
                npc.state_timer -= dt;
                if (npc.state_timer <= 0) {
                    npc.qbit.hunger = -0.8;  // Full
                    npc.qbit.energy += 0.3;  // Restored
                    npc.state = 'WALKING';
                }
                break;
                
            case 'RESTING':
                npc.qbit.energy += 0.1 * dt;
                npc.qbit.patience += 0.05 * dt;
                if (npc.qbit.energy > 0.5) {
                    npc.state = 'WALKING';
                }
                break;
                
            case 'LEAVING':
                moveNPCTowardExit(npc, dt);
                if (atMallExit(npc)) {
                    despawnNPC(npc, zone);
                }
                break;
        }
    }
    
    // Update zone vibe from aggregate NPC state
    updateZoneVibe(zone, occupants);
}
```

## QBIT Behavioral Update

```typescript
// QBIT step: environment → NPC state
function updateNPCQBIT(
    npc: MallNPC,
    zone: Zone,
    flags: ZoneFlags,
    events: MallEvents,
    dt: number
) {
    // Environmental pressure
    if (flags.overcrowded) {
        npc.qbit.patience -= 0.02 * dt;
        npc.qbit.social -= 0.01 * dt;
    }
    
    // Zone vibe influence (NPCs absorb zone aesthetic)
    const vibe = zone.vibe_vector;
    npc.qbit.energy += vibe.energy_mod * 0.01 * dt;
    npc.qbit.nostalgia += vibe.nostalgia_mod * 0.01 * dt;
    
    // Time pressure
    if (events.time_of_day === 'CLOSING') {
        npc.qbit.purpose += 0.1 * dt;  // Urgency
    }
    
    // Hunger drift (always increasing)
    npc.qbit.hunger += 0.005 * dt;
    
    // Energy drift (decreasing while active)
    if (npc.state !== 'RESTING') {
        npc.qbit.energy -= 0.003 * dt;
    }
    
    // Decision triggers (QBIT → state change)
    if (npc.qbit.hunger > 0.7 && zone.type !== 'FOOD_COURT') {
        npc.destination_zone = findNearestFoodCourt(npc);
        npc.state = 'WALKING';
    }
    
    if (npc.qbit.energy < -0.5) {
        npc.state = 'RESTING';
    }
    
    if (npc.qbit.patience < -0.8) {
        npc.state = 'LEAVING';
    }
    
    // Clamp all values to [-1, 1]
    for (const key of Object.keys(npc.qbit)) {
        npc.qbit[key] = Math.max(-1, Math.min(1, npc.qbit[key]));
    }
}
```

## Zone Vibe Aggregation

```typescript
// Zone vibe emerges from aggregate NPC state
function updateZoneVibe(zone: Zone, occupants: MallNPC[]) {
    if (occupants.length === 0) {
        // Empty zone: decay toward neutral
        zone.vibe_vector.energy_mod *= 0.95;
        return;
    }
    
    // Aggregate QBIT axes
    let total_energy = 0;
    let total_social = 0;
    let total_nostalgia = 0;
    
    for (const npc of occupants) {
        if (!npc.active) continue;
        total_energy += npc.qbit.energy;
        total_social += npc.qbit.social;
        total_nostalgia += npc.qbit.nostalgia;
    }
    
    const n = occupants.length;
    const avg_energy = total_energy / n;
    const avg_social = total_social / n;
    const avg_nostalgia = total_nostalgia / n;
    
    // Blend toward aggregate (zone has inertia)
    zone.vibe_vector.energy_mod = 
        zone.vibe_vector.energy_mod * 0.9 + avg_energy * 0.1;
    zone.vibe_vector.social_mod = 
        zone.vibe_vector.social_mod * 0.9 + avg_social * 0.1;
    zone.vibe_vector.nostalgia_mod = 
        zone.vibe_vector.nostalgia_mod * 0.9 + avg_nostalgia * 0.1;
    
    // Check for significant vibe shift (triggers EVENT)
    const delta = Math.abs(avg_energy - zone.vibe_vector.energy_mod);
    zone.vibe_vector.delta = delta;
}
```

## Primitive Count

| Primitive | Instances |
|-----------|-----------|
| LOOP | 1 (mall sim @ 10Hz) |
| TILEGRID | ~100 (zone bounds) |
| CONTROLBLOCK | 2 (Zone, MallNPC) |
| POOL | 1 (npcPool: 500 NPCs) |
| EVENT | 2 (ZoneFlags, MallEvents) |
| DISPATCHER | 2 (mallSimTick phases, NPC state machine) |

## Key Insights

1. **Spatial partitioning (TILEGRID) enables parallel zone updates** — each zone is independent within a tick.

2. **QBIT is a CONTROLBLOCK extension** — fixed axes, bounded values, predictable updates.

3. **Zone vibe is emergent EVENT** — aggregated from individual NPC state, triggers zone-level behaviors.

4. **Capacity limits via POOL** — both per-zone and global; graceful degradation when full.

5. **Nested DISPATCHERs** — Mall tick → Zone update → NPC state machine.

### references/example_npc_step.md

# Worked Example 3 — NPC "One Step"

Goal: a single NPC update step that respects constraints ("never rules") and produces events.

## Primitive Map

| Primitive | Instance |
|-----------|----------|
| **LOOP** | called inside world tick (per NPC or batched) |
| **TILEGRID** | zone adjacency + local tags (liminal/hot/forbidden) |
| **CONTROLBLOCK** | NPC_CB + LocalPerceptionCB |
| **POOL** | EventPool |
| **EVENT** | SpeakLine, ChangeState, BreakRule, Flee |
| **DISPATCHER** | chooses handler by npc.state_id and conditions |

## CONTROLBLOCKs (minimum fields)

**NPC_CB**
- npc_id
- zone_id
- state_id
- intent
- stamina
- fear
- never_rule_mask
- contradiction_threshold
- last_spoke_tick

**LocalPerceptionCB**
- nearby_entities[]
- zone_tags
- cloud_level
- recent_events[]

## Step Pseudocode

```
NPC_STEP(npc, perception):
    
    # 1) Evaluate constraints
    if perception.cloud_level >= npc.contradiction_threshold:
        allow_breaks = true
    else:
        allow_breaks = false
    
    # 2) Decide intent (state machine)
    npc.intent = DISPATCHER.route(npc.state_id).decide(npc, perception)
    
    # 3) Enforce never-rules unless allowed_breaks
    if violates_never(npc.intent, npc.never_rule_mask) and not allow_breaks:
        npc.intent = sanitize_intent(npc.intent)  # downgrade: wait / pace / redirect
    
    # 4) Emit EVENTS from intent (no direct side-effects here)
    emit_events_from_intent(npc.intent, EventPool)
```

## Portability Notes

| Platform | Translation |
|----------|-------------|
| **CPU** | iterate NPCs; events in ring buffer |
| **GPU** | batch NPC_STEP; intent selection may be table-driven; events append |
| **ECS** | NPC_CB fields become components; DISPATCHER becomes reactive system |

---

# Deep Dive: Full Implementation

The sections below show complete TypeScript implementations with QBIT behavioral axes and wattitude bands. This forms the foundation for the `synthactor-blueprint` skill.

## The NPC CONTROLBLOCK

```typescript
// Full NPC state structure (Synthactor-lite)
interface NPC {
    // Identity (survives memory dump)
    id: string;
    name: string;
    archetype: 'CLERK' | 'SECURITY' | 'SHOPPER' | 'JANITOR' | 'GOTH';
    
    // Position
    x: number;
    y: number;
    facing: number;  // 0-7 (8-way direction)
    
    // QBIT behavioral axes (fixed 8 dimensions)
    qbit: {
        energy: number;      // -1 to +1
        social: number;      // -1 to +1
        purpose: number;     // -1 to +1
        patience: number;    // -1 to +1
        conformity: number;  // -1 to +1
        hostility: number;   // -1 to +1
        curiosity: number;   // -1 to +1
        fear: number;        // -1 to +1
    };
    
    // Wattitude (thermal pressure simulation)
    wattitude: number;  // 0-100 (COOL → WARM → HOT → CRITICAL)
    
    // State machine
    state: NPCState;
    state_timer: number;
    
    // Memory (can be dumped under pressure)
    memory: {
        last_seen_player: number;  // Timestamp
        known_threats: string[];   // Entity IDs
        destination: string | null;
        conversation_partner: string | null;
    };
    
    // Firmware layers (identity kernel)
    firmware: {
        primary: FirmwareType;    // Dominant behavior pattern
        secondary: FirmwareType;  // Fallback under stress
        terminal: FirmwareType;   // Survival mode
    };
}

type NPCState = 
    | 'IDLE'
    | 'PATROL'
    | 'INVESTIGATE'
    | 'CHASE'
    | 'ATTACK'
    | 'FLEE'
    | 'CONVERSE'
    | 'WORK'
    | 'REST';

type FirmwareType = 
    | 'CLERK_FIRMWARE'      // Customer service patterns
    | 'SECURITY_FIRMWARE'   // Threat assessment patterns
    | 'SHOPPER_FIRMWARE'    // Goal-seeking patterns
    | 'JANITOR_FIRMWARE'    // Maintenance patterns
    | 'GOTH_FIRMWARE';      // Existential patterns
```

## Environment Sensing (INPUT)

```typescript
// What the NPC perceives this tick
interface NPCSensorData {
    // Nearby entities
    visible_entities: Array<{
        id: string;
        type: 'PLAYER' | 'NPC' | 'ITEM';
        distance: number;
        angle: number;  // Relative to NPC facing
        threat_level: number;
    }>;
    
    // Zone information
    current_zone: string;
    zone_crowding: number;  // 0-1
    zone_vibe: VibeVector;
    
    // Sounds
    nearby_sounds: Array<{
        type: 'FOOTSTEP' | 'GUNSHOT' | 'VOICE' | 'ALARM';
        distance: number;
        direction: number;
    }>;
    
    // Time
    time_of_day: 'MORNING' | 'AFTERNOON' | 'EVENING' | 'NIGHT';
    
    // Global events
    alarm_active: boolean;
    lockdown: boolean;
}

function senseEnvironment(npc: NPC, world: WorldState): NPCSensorData {
    const visible = [];
    
    // Raycast-style visibility check
    for (const entity of world.entities) {
        if (entity.id === npc.id) continue;
        
        const dist = distance(npc, entity);
        if (dist > SIGHT_RANGE) continue;
        
        const angle = angleTo(npc, entity) - npc.facing;
        if (Math.abs(angle) > FOV / 2) continue;
        
        if (!lineOfSight(npc, entity, world.tilemap)) continue;
        
        visible.push({
            id: entity.id,
            type: entity.type,
            distance: dist,
            angle: angle,
            threat_level: assessThreat(npc, entity)
        });
    }
    
    return {
        visible_entities: visible,
        current_zone: getZoneAt(npc.x, npc.y),
        zone_crowding: getZoneCrowding(npc.x, npc.y),
        zone_vibe: getZoneVibe(npc.x, npc.y),
        nearby_sounds: getNearbyAudio(npc, world),
        time_of_day: world.time_of_day,
        alarm_active: world.flags.alarm_active,
        lockdown: world.flags.lockdown
    };
}
```

## QBIT Update (CONTROLBLOCK mutation)

```typescript
// Update QBIT axes based on environment
function updateQBIT(npc: NPC, sensors: NPCSensorData, dt: number) {
    // Threat response
    const max_threat = Math.max(
        ...sensors.visible_entities.map(e => e.threat_level),
        0
    );
    if (max_threat > 0.5) {
        npc.qbit.fear += max_threat * 0.1 * dt;
        npc.qbit.hostility += max_threat * 0.05 * dt;
    } else {
        // Decay fear when safe
        npc.qbit.fear *= 0.95;
    }
    
    // Social pressure
    if (sensors.zone_crowding > 0.7) {
        npc.qbit.patience -= 0.02 * dt;
        npc.qbit.social -= 0.01 * dt;
    }
    
    // Vibe absorption (NPC picks up zone aesthetic)
    npc.qbit.energy += sensors.zone_vibe.energy_mod * 0.01 * dt;
    
    // Wattitude calculation (thermal metaphor)
    // Higher wattitude = more stressed = degraded behavior
    const stress_factors = 
        Math.abs(npc.qbit.fear) * 20 +
        Math.abs(npc.qbit.hostility) * 15 +
        (1 - npc.qbit.patience) * 10 +
        (sensors.alarm_active ? 20 : 0);
    
    const target_wattitude = Math.min(100, stress_factors);
    
    // Smooth transition (hysteresis)
    if (target_wattitude > npc.wattitude) {
        npc.wattitude += 5 * dt;  // Heat up fast
    } else {
        npc.wattitude -= 2 * dt;  // Cool down slow
    }
    npc.wattitude = Math.max(0, Math.min(100, npc.wattitude));
    
    // Clamp QBIT axes
    for (const key of Object.keys(npc.qbit)) {
        npc.qbit[key] = Math.max(-1, Math.min(1, npc.qbit[key]));
    }
}
```

## Wattitude Bands (DISPATCHER selection)

```typescript
// Wattitude determines which firmware layer is active
type WattitudeBand = 'COOL' | 'WARM' | 'HOT' | 'CRITICAL';

function getWattitudeBand(wattitude: number): WattitudeBand {
    if (wattitude < 25) return 'COOL';
    if (wattitude < 50) return 'WARM';
    if (wattitude < 85) return 'CRITICAL';
    return 'CRITICAL';
}

// Each band has different behavioral characteristics
const BAND_BEHAVIORS: Record<WattitudeBand, {
    response_complexity: number;  // How nuanced the behavior
    memory_access: boolean;       // Can access memory?
    social_capacity: boolean;     // Can have conversations?
    combat_style: 'tactical' | 'aggressive' | 'defensive' | 'flee';
}> = {
    'COOL': {
        response_complexity: 1.0,
        memory_access: true,
        social_capacity: true,
        combat_style: 'tactical'
    },
    'WARM': {
        response_complexity: 0.7,
        memory_access: true,
        social_capacity: true,
        combat_style: 'aggressive'
    },
    'HOT': {
        response_complexity: 0.4,
        memory_access: false,  // Memory dumped
        social_capacity: false,
        combat_style: 'defensive'
    },
    'CRITICAL': {
        response_complexity: 0.1,
        memory_access: false,
        social_capacity: false,
        combat_style: 'flee'
    }
};
```

## State Machine Step (DISPATCHER)

```typescript
function npcStateMachineStep(
    npc: NPC,
    sensors: NPCSensorData,
    dt: number
): NPCAction {
    const band = getWattitudeBand(npc.wattitude);
    const behavior = BAND_BEHAVIORS[band];
    
    // Memory dump at HOT+
    if (!behavior.memory_access) {
        npc.memory.known_threats = [];
        npc.memory.conversation_partner = null;
        // Identity (archetype, firmware) survives
    }
    
    // State transitions based on current state + sensors
    switch (npc.state) {
        case 'IDLE':
            // Transition checks
            if (sensors.alarm_active) {
                npc.state = 'INVESTIGATE';
                return { type: 'ALERT' };
            }
            if (hasThreat(sensors)) {
                npc.state = npc.archetype === 'SECURITY' ? 'INVESTIGATE' : 'FLEE';
            }
            if (npc.state_timer <= 0) {
                npc.state = 'PATROL';
                npc.state_timer = 10 + Math.random() * 20;
            }
            return { type: 'WAIT' };
            
        case 'PATROL':
            npc.state_timer -= dt;
            
            // Threat detection
            if (hasThreat(sensors)) {
                if (band === 'CRITICAL') {
                    npc.state = 'FLEE';
                } else if (npc.archetype === 'SECURITY') {
                    npc.state = 'INVESTIGATE';
                } else {
                    npc.state = 'FLEE';
                }
                return { type: 'ALERT' };
            }
            
            // Continue patrol
            if (npc.state_timer <= 0) {
                npc.state = 'IDLE';
                npc.state_timer = 5 + Math.random() * 10;
            }
            
            return {
                type: 'MOVE',
                direction: getPatrolDirection(npc),
                speed: behavior.response_complexity * WALK_SPEED
            };
            
        case 'INVESTIGATE':
            const threat = getHighestThreat(sensors);
            
            if (!threat) {
                npc.state = 'PATROL';
                return { type: 'LOOK_AROUND' };
            }
            
            if (threat.distance < ATTACK_RANGE && npc.archetype === 'SECURITY') {
                npc.state = 'ATTACK';
            }
            
            return {
                type: 'MOVE',
                direction: threat.angle,
                speed: RUN_SPEED
            };
            
        case 'CHASE':
            const target = getChaseTarget(npc, sensors);
            
            if (!target) {
                npc.state = 'INVESTIGATE';
                return { type: 'LOOK_AROUND' };
            }
            
            if (target.distance < ATTACK_RANGE) {
                npc.state = 'ATTACK';
            }
            
            return {
                type: 'MOVE',
                direction: target.angle,
                speed: RUN_SPEED
            };
            
        case 'ATTACK':
            if (band === 'CRITICAL') {
                npc.state = 'FLEE';
                return { type: 'DISENGAGE' };
            }
            
            const attackTarget = getHighestThreat(sensors);
            if (!attackTarget || attackTarget.distance > ATTACK_RANGE) {
                npc.state = 'CHASE';
                return { type: 'PURSUE' };
            }
            
            return {
                type: 'ATTACK',
                target: attackTarget.id,
                style: behavior.combat_style
            };
            
        case 'FLEE':
            const threats = sensors.visible_entities
                .filter(e => e.threat_level > 0.3);
            
            if (threats.length === 0) {
                npc.state = 'IDLE';
                npc.state_timer = 30;  // Extended cooldown
                return { type: 'RECOVER' };
            }
            
            // Run away from average threat direction
            const avg_threat_angle = averageAngle(threats.map(t => t.angle));
            const flee_angle = avg_threat_angle + Math.PI;  // Opposite direction
            
            return {
                type: 'MOVE',
                direction: flee_angle,
                speed: RUN_SPEED * 1.2
            };
            
        case 'CONVERSE':
            if (!behavior.social_capacity) {
                // Too stressed to talk
                npc.state = 'IDLE';
                return { type: 'END_CONVERSATION' };
            }
            
            npc.state_timer -= dt;
            if (npc.state_timer <= 0) {
                npc.state = 'IDLE';
                return { type: 'END_CONVERSATION' };
            }
            
            return { type: 'TALK' };
            
        default:
            npc.state = 'IDLE';
            return { type: 'WAIT' };
    }
}
```

## Complete NPC Tick

```typescript
// One frame of NPC behavior
function npcTick(npc: NPC, world: WorldState, dt: number): NPCAction {
    // 1. INPUT: Sense environment
    const sensors = senseEnvironment(npc, world);
    
    // 2. UPDATE: QBIT axes + wattitude
    updateQBIT(npc, sensors, dt);
    
    // 3. DECIDE: State machine step
    const action = npcStateMachineStep(npc, sensors, dt);
    
    // 4. OUTPUT: Return action for execution layer
    return action;
}

// Called by zone update loop
function updateAllNPCs(npcs: NPC[], world: WorldState, dt: number) {
    for (const npc of npcs) {
        if (!npc.active) continue;
        
        const action = npcTick(npc, world, dt);
        executeNPCAction(npc, action, world, dt);
    }
}
```

## Primitive Count (Single NPC)

| Primitive | Role |
|-----------|------|
| LOOP | Called once per frame via zone tick |
| CONTROLBLOCK | NPC struct (position, QBIT, state) |
| EVENT | Sensor data (visible threats, sounds) |
| DISPATCHER | State machine (IDLE → PATROL → ... → FLEE) |

## Bridge to Synthactor

This NPC structure is "Synthactor-lite." Full Synthactors add:

1. **Firmware Layers** — Multiple personality stacks that regress under pressure
2. **Dialogue Config** — Compression rules, metaphor sources, ROM fallback phrases
3. **Identity Kernel** — Core traits that survive complete memory dump
4. **Wattitude Hysteresis** — Heating/cooling rates, band transition thresholds

See the `synthactor-blueprint` skill for full specification.

## Key Insight

> "The NPC doesn't know if it's in a shooter, a mall sim, or a visual novel. It only knows its CONTROLBLOCK state and the DISPATCHER's current state. Everything else is sensor input."

This abstraction allows the same NPC behavior core to operate across different game genres.

### references/example_shooter.md

# Worked Example 1 — Classic Shooter Loop

Goal: a portable shooter loop where bullets, enemies, pickups behave consistently.

## Primitive Map

| Primitive | Instance |
|-----------|----------|
| **LOOP** | fixed-step sim tick @ 60Hz |
| **TILEGRID** | collision grid / sector map |
| **CONTROLBLOCK** | PlayerCB, EnemyCB, BulletCB |
| **POOL** | BulletPool (512), EnemyPool (128), EventPool (2048) |
| **EVENT** | HitEvent, SpawnEvent, PickupEvent |
| **DISPATCHER** | routes events to systems; schedules update order |

## CONTROLBLOCKs (minimum fields)

**PlayerCB**
- pos, vel
- hp
- weapon_mode
- cooldown_ticks
- input_intent (packed)

**BulletCB**
- alive (bool), pos, vel
- owner_id
- ttl_ticks
- damage

**EnemyCB**
- alive, pos, vel
- hp
- ai_state
- target_id
- stun_ticks

## LOOP Pseudocode (portable)

```
LOOP tick(dt_fixed):
    read_input() -> PlayerCB.input_intent
    DISPATCHER.run(System_MovePlayers)
    DISPATCHER.run(System_AIEnemies)
    DISPATCHER.run(System_SpawnBullets)    # writes BulletPool
    DISPATCHER.run(System_MoveBullets)
    DISPATCHER.run(System_Collide)         # emits EVENTS
    DISPATCHER.run(System_ApplyEvents)     # consumes EVENTS
    DISPATCHER.run(System_CleanupPools)    # frees by ttl/hp
```

## EVENTS

**HitEvent**
- type="HIT"
- route="damage"
- src_entity, dst_entity
- amount
- tick_index

**SpawnEvent**
- type="SPAWN"
- route="spawn"
- entity_type, spawn_params

## Portability Notes

| Platform | Translation |
|----------|-------------|
| **68K** | DISPATCHER is call order; EVENT is ring buffer |
| **Cell** | DISPATCHER batches collide jobs; CONTROLBLOCKs are DMA'd to SPUs |
| **CUDA** | Collide becomes kernel; EVENTS are append buffers; ApplyEvents is reduction |
| **ECS** | CONTROLBLOCKs become components; DISPATCHER becomes system scheduling |

---

# Deep Dive: Full Implementation

The sections below show complete TypeScript implementations.

### Frame Loop (LOOP + DISPATCHER)

```typescript
// The heartbeat: 60Hz fixed timestep
function gameLoop(timestamp: number) {
    if (!state.running) return;
    
    // LOOP: Calculate delta time
    let dt = (timestamp - state.lastFrameTime) / 1000;
    dt = Math.min(dt, 0.05);  // Clamp to 50ms max
    state.lastFrameTime = timestamp;
    
    // DISPATCHER: State machine decides what runs
    switch (state.schedule) {
        case 'GAME_LOOP':
            // INPUT
            const intent = state.adapter.sample(dt);
            
            // UPDATE + COLLIDE
            updateGame(state, intent);
            
            // RENDER
            renderGame(state, ctx);
            break;
            
        case 'PAUSE':
            renderPauseScreen(ctx);
            break;
            
        case 'GAME_OVER':
            renderGameOver(ctx);
            break;
    }
    
    requestAnimationFrame(gameLoop);
}
```

### Entity Management (CONTROLBLOCK + POOL)

```typescript
// CONTROLBLOCK: Fixed entity structure
interface Enemy {
    active: boolean;
    x: number;
    y: number;
    vx: number;
    vy: number;
    health: number;
    state: 'PATROL' | 'CHASE' | 'ATTACK' | 'DEAD';
    frame: number;
}

// POOL: Pre-allocated, reuse slots
const MAX_ENEMIES = 100;
const enemyPool: Enemy[] = [];

function initPool() {
    for (let i = 0; i < MAX_ENEMIES; i++) {
        enemyPool.push({
            active: false,
            x: 0, y: 0, vx: 0, vy: 0,
            health: 0,
            state: 'PATROL',
            frame: 0
        });
    }
}

function spawnEnemy(x: number, y: number): Enemy | null {
    for (const enemy of enemyPool) {
        if (!enemy.active) {
            enemy.active = true;
            enemy.x = x;
            enemy.y = y;
            enemy.health = 50;
            enemy.state = 'PATROL';
            return enemy;
        }
    }
    return null;  // Pool exhausted
}

function despawnEnemy(enemy: Enemy) {
    enemy.active = false;  // Return to pool
}
```

### Spatial System (TILEGRID)

```typescript
// TILEGRID: 64×64 map, each tile is 64 units
const TILE_SIZE = 64;
const MAP_WIDTH = 64;
const MAP_HEIGHT = 64;

interface Tile {
    solid: boolean;
    texture: number;
}

const tilemap: Tile[][] = [];

// Convert world position to tile
function worldToTile(x: number, y: number): [number, number] {
    return [
        Math.floor(x / TILE_SIZE),
        Math.floor(y / TILE_SIZE)
    ];
}

// Collision check against tilemap
function isBlocked(x: number, y: number): boolean {
    const [tx, ty] = worldToTile(x, y);
    if (tx < 0 || tx >= MAP_WIDTH) return true;
    if (ty < 0 || ty >= MAP_HEIGHT) return true;
    return tilemap[ty][tx].solid;
}
```

### State Coordination (EVENT)

```typescript
// EVENT: Flags polled each frame
interface GameFlags {
    player_dead: boolean;
    level_complete: boolean;
    boss_spawned: boolean;
    enemies_remaining: number;
}

const flags: GameFlags = {
    player_dead: false,
    level_complete: false,
    boss_spawned: false,
    enemies_remaining: 0
};

// Check events each frame (in updateGame)
function checkEvents() {
    // Count active enemies
    flags.enemies_remaining = enemyPool.filter(e => e.active).length;
    
    // Level complete when all dead
    if (flags.enemies_remaining === 0 && !flags.level_complete) {
        flags.level_complete = true;
        state.schedule = 'END_LEVEL';
    }
    
    // Player death check
    if (state.player.health <= 0 && !flags.player_dead) {
        flags.player_dead = true;
        state.schedule = 'GAME_OVER';
    }
}
```

### Update Logic (All Primitives)

```typescript
function updateGame(state: GameState, intent: Intent) {
    const dt = intent.dt;
    
    // UPDATE PLAYER (CONTROLBLOCK)
    state.player.angle += intent.turn * dt;
    
    const dx = Math.cos(state.player.angle) * intent.move.y * MOVE_SPEED * dt;
    const dy = Math.sin(state.player.angle) * intent.move.y * MOVE_SPEED * dt;
    
    // COLLIDE with TILEGRID
    if (!isBlocked(state.player.x + dx, state.player.y)) {
        state.player.x += dx;
    }
    if (!isBlocked(state.player.x, state.player.y + dy)) {
        state.player.y += dy;
    }
    
    // UPDATE ENEMIES (POOL iteration)
    for (const enemy of enemyPool) {
        if (!enemy.active) continue;
        
        // Behavior state machine (mini-DISPATCHER)
        switch (enemy.state) {
            case 'PATROL':
                enemy.x += enemy.vx * dt;
                if (distToPlayer(enemy) < ALERT_RANGE) {
                    enemy.state = 'CHASE';
                }
                break;
                
            case 'CHASE':
                moveTowardPlayer(enemy, dt);
                if (distToPlayer(enemy) < ATTACK_RANGE) {
                    enemy.state = 'ATTACK';
                }
                break;
                
            case 'ATTACK':
                // Attack logic
                break;
                
            case 'DEAD':
                enemy.frame += dt * DEATH_ANIM_SPEED;
                if (enemy.frame > DEATH_FRAMES) {
                    despawnEnemy(enemy);
                }
                break;
        }
    }
    
    // COLLIDE: Projectiles vs enemies
    for (const proj of projectilePool) {
        if (!proj.active) continue;
        
        for (const enemy of enemyPool) {
            if (!enemy.active) continue;
            
            if (distance(proj, enemy) < HIT_RADIUS) {
                enemy.health -= proj.damage;
                despawnProjectile(proj);
                
                // EVENT: Check for death
                if (enemy.health <= 0) {
                    enemy.state = 'DEAD';
                    enemy.frame = 0;
                }
                break;
            }
        }
    }
    
    // EVENT: Check game state transitions
    checkEvents();
}
```

## Primitive Count

| Primitive | Instances |
|-----------|-----------|
| LOOP | 1 (game loop @ 60Hz) |
| TILEGRID | 1 (64×64 map) |
| CONTROLBLOCK | 3 (Player, Enemy, Projectile) |
| POOL | 2 (enemyPool, projectilePool) |
| EVENT | 1 (GameFlags) |
| DISPATCHER | 2 (game state, enemy behavior) |

## Key Insight

The shooter loop is actually **nested DISPATCHERS**:
- Outer: Game state (MENU → GAME_LOOP → PAUSE → GAME_OVER)
- Inner: Enemy behavior (PATROL → CHASE → ATTACK → DEAD)

Each level of the state machine owns its own frame slice.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stusatwork-oss",
  "slug": "primitives-dsl",
  "displayName": "Universal Game Primitives",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770913669741,
    "commit": "https://github.com/openclaw/skills/commit/2776c35ea4264b47304eb2eae4dc68287526e24a"
  },
  "history": []
}
```

