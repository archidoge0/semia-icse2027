---
name: unity-level-design
description: Use when creating Unity game scenes and prototypes, building level designs, or automating Unity Editor workflows for terrain, lighting, environment setup, and player controllers. Use for post-apocalyptic scenes, fantasy forests, dungeon crawlers, and other game environments that need rapid prototyping.
---

# Unity Level Design

## Overview

Rapidly prototype Unity game scenes using Editor automation, modern Unity APIs, and best practices for level design. This skill automates terrain generation, lighting setup, environment placement, and player controller creation to get you implementing gameplay ideas quickly.

## When to Use

Use this skill when:
- Creating prototype scenes (post-apocalypse, fantasy, sci-fi, dungeon crawler, etc.)
- Setting up Unity terrain, meshes, and ground geometry
- Automating lighting, post-processing, and environment setup
- Building player controllers and basic gameplay systems
- Need to go from concept to playable scene rapidly

## Core Workflow

### Step 1: Research Current APIs

Before implementing, check Unity's latest APIs and best practices:

**Modern Unity Systems:**
- Terrain Tools package (GPU-accelerated sculpting)
- Universal Render Pipeline (URP) or High Definition Render Pipeline (HDRP)
- DOTS/ECS for performance-critical scenarios
- Shader Graph for custom materials
- VFX Graph for particle effects

**Key APIs to reference:**
- `UnityEngine.Terrain` - Terrain manipulation
- `UnityEditor.TerrainTools` - Editor terrain tools
- `UnityEngine.Rendering.Universal` - URP components
- `UnityEditor.SceneManagement` - Scene automation

### Step 2: Scene Setup Automation

Use Editor scripts to automate repetitive setup:

```csharp
// Example: Automated scene initialization
public static class SceneSetupHelper
{
    [MenuItem("Level Design/Create Basic Scene")]
    public static void CreateBasicScene()
    {
        // Setup lighting
        SetupLighting();
        
        // Create terrain
        CreateTerrain();
        
        // Setup post-processing
        SetupPostProcessing();
        
        // Create player
        CreatePlayerController();
    }
}
```

### Step 3: Terrain Generation

**Options:**
1. **Unity Terrain** - Best for natural landscapes
2. **Mesh Generation** - Best for stylized/architectural
3. **Procedural Generation** - Best for endless/replayable worlds

### Step 4: Environment & Props

Automate placement of:
- Vegetation (trees, grass, rocks)
- Structures (buildings, ruins, dungeons)
- Lighting (sun, ambient, point lights)
- Effects (fog, particles, post-processing)

### Step 5: Player & Gameplay

Create basic:
- Player controller (FPS, third-person, top-down)
- Camera setup
- Input handling
- Basic interactions

## Scene Types

### Post-Apocalyptic Scene
- Destroyed urban environment
- Ruined buildings and debris
- Overgrown vegetation
- Atmospheric fog and lighting
- Scattered resources/props

### Fantasy Forest
- Dense woodland terrain
- Rivers and lakes
- Fantasy vegetation
- Magical lighting effects
- Pathways and clearings

### Dungeon Crawler
- Procedural room generation
- Corridor systems
- Torch/candle lighting
- Traps and enemy spawners
- Loot chests

## Quick Reference

| Task | Method | API/Tool |
|------|--------|----------|
| Create Terrain | Editor script | `Terrain.CreateTerrainGameObject` |
| Sculpt Terrain | Noise/heightmaps | `TerrainData.SetHeights` |
| Add Vegetation | Tree/Grass painting | `TerrainData.treeInstances` |
| Setup Lighting | URP/HDRP | `UniversalAdditionalLightData` |
| Post-Processing | Volume components | `Volume` + profiles |
| Player Controller | Character Controller | `CharacterController` component |
| Procedural Meshes | Runtime generation | `Mesh` class |

## Editor Tools

See `scripts/` for automation tools:
- `SceneSetupWizard.cs` - One-click scene initialization
- `TerrainGenerator.cs` - Procedural terrain creation
- `EnvironmentPainter.cs` - Batch environment placement
- `LightingSetup.cs` - Automated lighting configuration

## References

See `references/` for detailed documentation:
- `unity-apis.md` - Current Unity API reference
- `terrain-tools.md` - Terrain system documentation
- `urp-setup.md` - Universal Render Pipeline guide
- `level-design-patterns.md` - Best practices and patterns

## Common Mistakes

- **Wrong render pipeline**: Check if project uses URP, HDRP, or Built-in RP
- **Terrain scale**: Unity terrain uses different height/length scales
- **Lighting baking**: Realtime GI can be slow; use baked lighting for static geometry
- **Performance**: Too many trees/colliders will kill performance
- **Scale consistency**: Keep player, environment, and props to consistent scale

## Example Usage

```csharp
// Create a post-apocalyptic scene
[MenuItem("Level Design/Post-Apocalyptic Scene")]
static void CreatePostApocalypticScene()
{
    // 1. Create terrain with noise
    var terrain = TerrainGenerator.CreateRuinedTerrain();
    
    // 2. Setup dramatic lighting
    LightingSetup.CreateDramaticLighting(Color.gray * 0.3f);
    
    // 3. Add fog and post-processing
    PostProcessingSetup.CreateAtmosphericFog();
    
    // 4. Scatter debris and props
    EnvironmentPainter.ScatterDebris(50);
    
    // 5. Create player
    var player = PlayerSetup.CreateFPSPlayer();
    player.transform.position = new Vector3(0, 5, 0);
}
```

## [Additional Markdown]

### references/level-design-patterns.md

# Level Design Best Practices

## Scene Organization

### Hierarchy Structure
```
SceneRoot/
├── Lighting/
│   ├── Directional Light (Sun)
│   ├── Global Volume
│   └── Reflection Probes/
├── Environment/
│   ├── Terrain/
│   ├── Water/
│   └── Sky/
├── Props/
│   ├── Vegetation/
│   ├── Structures/
│   └── Clutter/
├── Gameplay/
│   ├── Player/
│   ├── SpawnPoints/
│   ├── Triggers/
│   └── Interactables/
└── Audio/
    ├── Ambient/
    └── Music/
```

### Naming Conventions
- **PascalCase** for GameObjects: `MainTerrain`, `PlayerSpawn`
- **Descriptive names**: `OakTree_Large_01` not `Tree1`
- **No spaces** (use underscores): `Stone_Wall_Corner`
- **Prefixes for types**:
  - `pfx_` - Particle effects
  - `snd_` - Audio sources
  - `trg_` - Triggers/colliders
  - `lgt_` - Lights

## Terrain Guidelines

### Heightmap Resolution
| World Size | Heightmap Res | Use Case |
|-----------|---------------|----------|
| 128x128 | 129 | Small arena/test |
| 512x512 | 513 | Medium level |
| 1024x1024 | 1025 | Large open world |
| 2048x2048 | 2049 | Very large (performance heavy) |

### Terrain Height Scale
- **0-50m**: Flat/subtle rolling hills
- **50-150m**: Moderate terrain, small mountains
- **150-500m**: Large mountains, dramatic landscapes
- **500m+**: Extreme terrain (careful with scale)

### Performance Tips
- Use **Terrain Layers** instead of multiple materials
- Keep **detail density** reasonable (max 1-2 per meter)
- Use **GPU instancing** for vegetation
- **Bake lighting** for static terrain
- Consider **terrain streaming** for large worlds

## Lighting Guidelines

### Light Types by Use
- **Directional**: Sun, moon, ambient light source
- **Point**: Torches, lamps, glowing objects
- **Spot**: Flashlights, street lamps, area lights
- **Area** (Baked only): Soft interior lighting

### Shadow Settings
| Quality Level | Shadow Distance | Shadow Resolution |
|--------------|-----------------|-------------------|
| Low | 50m | 1024 |
| Medium | 100m | 2048 |
| High | 200m | 4096 |
| Ultra | 400m | 8192 |

### Realtime vs Baked
**Use Realtime:**
- Sun/moon (day/night cycle)
- Player flashlight
- Dynamic environments
- Moving platforms with lights

**Use Baked:**
- Static interior lighting
- Architectural lighting
- Ambient occlusion
- Large scenes with many lights

**Use Mixed:**
- Important static lights that affect dynamic objects
- Performance-critical areas

## Level Design Principles

### Flow & Navigation
1. **Lead the eye** - Use lighting, contrast, landmarks
2. **Clear paths** - Players should always know where to go
3. **Affordances** - Make interactive objects obvious
4. **Verticality** - Use height for interest and strategy
5. **Cover** - Provide cover every 10-15 meters in combat areas

### Player Metrics (First-Person)
- **Eye height**: 1.6-1.8m
- **Crouch height**: 1.0-1.2m
- **Door width**: 1.2-1.5m
- **Door height**: 2.2-2.4m
- **Hallway width**: 2-3m (minimum 1.5m)
- **Ceiling height**: 2.5-4m (3m standard)
- **Jump height**: 1.5-2m (varies by game)
- **Jump distance**: 3-5m

### Environment Storytelling
- **Environmental details** tell stories without text
- **Wear and tear** shows history
- **Props placement** suggests what happened
- **Lighting mood** reinforces narrative

## Optimization Checklist

### Models & Meshes
- [ ] Combine static meshes where possible
- [ ] Use LODs (Level of Detail) for complex objects
- [ ] Keep mesh colliders simple (convex only)
- [ ] Remove unnecessary vertices

### Textures & Materials
- [ ] Use texture atlases for small objects
- [ ] Keep texture sizes appropriate (don't overuse 4K)
- [ ] Use GPU instancing for repeated objects
- [ ] Share materials between objects

### Lighting
- [ ] Bake lighting for static geometry
- [ ] Use light probes for dynamic objects
- [ ] Limit realtime lights (max 4-8 per area)
- [ ] Use shadow cascades appropriately

### Terrain
- [ ] Use terrain holes for caves/tunnels
- [ ] Paint terrain layers efficiently
- [ ] Limit tree/detail distance
- [ ] Use billboards for distant trees

### General
- [ ] Occlusion culling for indoor areas
- [ ] Lightmap static for non-moving objects
- [ ] Reflection probes for shiny materials
- [ ] Frustum culling (automatic, but awareness helps)

## Scene Types

### Open World
- **Chunked loading**: Load/unload terrain sections
- **Distant LODs**: Very low poly for far objects
- **Varying density**: Detailed near player, simple far away
- **Landmarks**: Use tall visible landmarks for navigation

### Linear Levels
- **Gating**: Control player flow with doors/chokepoints
- **Backtracking**: Consider if players return to areas
- **Shortcuts**: Unlock shortcuts after clearing areas
- **Set pieces**: Script memorable moments

### Arena/Combat
- **Cover placement**: Every 10-15 meters
- **Flanking routes**: Multiple paths through area
- **Verticality**: High ground advantages
- **Spawn points**: Enemy spawn locations (hidden from player)
- **Extraction**: Clear end point after combat

### Puzzle/Exploration
- **Clues**: Environmental hints for solutions
- **Progressive complexity**: Teach mechanics gradually
- **Multiple solutions**: Allow creativity
- **Reward placement**: Place rewards for exploration

## Common Mistakes

### Technical
- **Scale issues**: Inconsistent object sizes
- **Light leaks**: Gaps in geometry let light through
- **Z-fighting**: Overlapping faces flicker
- **Collision gaps**: Holes in collision mesh

### Design
- **Empty spaces**: Large areas with nothing to do
- **Dead ends**: Areas with no purpose or reward
- **Visual clutter**: Too much detail, can't see important elements
- **Poor lighting**: Too dark or flat, no depth
- **Scale confusion**: Doors too big/small, unrealistic proportions

### Performance
- **Too many draw calls**: Thousands of individual objects
- **Unnecessary realtime lights**: Baking would be better
- **Oversized textures**: Using 4K for small objects
- **No LODs**: Complex models visible at all distances
- **Overdraw**: Many transparent objects overlapping

## Testing Checklist

Before considering a level complete:
- [ ] Can players always tell where to go?
- [ ] Are there any soft locks (stuck without reset)?
- [ ] Does lighting support the mood?
- [ ] Can players see enemies/obstacles in time?
- [ ] Is performance acceptable on target hardware?
- [ ] Are all interactive elements clear?
- [ ] Does the level tell its story visually?
- [ ] Are there rewards for exploration?
- [ ] Is scale consistent and believable?
- [ ] Can players navigate without getting lost?

### references/unity-apis.md

# Unity Level Design - API Reference

## Core Unity APIs for Level Design

### Terrain System (UnityEngine.Terrain)

**Key Classes:**
- `Terrain` - The main terrain component
- `TerrainData` - Stores heightmap, splatmaps, trees, details
- `TerrainCollider` - Collision for terrain

**TerrainData Properties:**
```csharp
// Heightmap resolution (power of 2 + 1: 65, 129, 257, 513, 1025...)
terrainData.heightmapResolution = 513;

// Size in world units (width, height, length)
terrainData.size = new Vector3(512, 50, 512);

// Get/set heightmap data (0-1 range)
float[,] heights = terrainData.GetHeights(0, 0, width, height);
terrainData.SetHeights(0, 0, heights);
```

**Terrain Creation:**
```csharp
// Create terrain data asset
var terrainData = new TerrainData();
AssetDatabase.CreateAsset(terrainData, "Assets/TerrainData.asset");

// Create terrain game object
Terrain terrain = Terrain.CreateTerrainGameObject(terrainData);
```

### Mesh Generation (UnityEngine.Mesh)

**Creating meshes at runtime:**
```csharp
Mesh mesh = new Mesh();

// Define vertices
Vector3[] vertices = new Vector3[4];
vertices[0] = new Vector3(0, 0, 0);
vertices[1] = new Vector3(1, 0, 0);
vertices[2] = new Vector3(0, 0, 1);
vertices[3] = new Vector3(1, 0, 1);

// Define triangles (clockwise winding)
int[] triangles = new int[] { 0, 2, 1, 2, 3, 1 };

// Assign to mesh
mesh.vertices = vertices;
mesh.triangles = triangles;
mesh.RecalculateNormals();

// Create game object
GameObject go = new GameObject("ProceduralMesh");
go.AddComponent<MeshFilter>().mesh = mesh;
go.AddComponent<MeshRenderer>().material = new Material(Shader.Find("Standard"));
go.AddComponent<MeshCollider>().sharedMesh = mesh;
```

### Editor Scripting (UnityEditor)

**Menu Items:**
```csharp
[MenuItem("Level Design/Tools/My Tool")]
static void MyTool()
{
    // Code here
}

// Validate menu item (grayed out if returns false)
[MenuItem("Level Design/Tools/My Tool", true)]
static bool ValidateMyTool()
{
    return Selection.activeGameObject != null;
}
```

**Asset Database:**
```csharp
// Create asset
AssetDatabase.CreateAsset(myObject, "Assets/MyAsset.asset");

// Load asset
var asset = AssetDatabase.LoadAssetAtPath<Material>("Assets/Materials/MyMat.mat");

// Refresh
AssetDatabase.Refresh();

// Save assets
AssetDatabase.SaveAssets();
```

**Scene Management:**
```csharp
// Create new scene
var newScene = EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects);

// Open scene
EditorSceneManager.OpenScene("Assets/Scenes/MyScene.unity");

// Save scene
EditorSceneManager.SaveScene(EditorSceneManager.GetActiveScene());
```

### Noise Functions

**Perlin Noise:**
```csharp
float height = Mathf.PerlinNoise(x * frequency, y * frequency);
```

**Multi-octave (fbm):**
```csharp
float GetNoise(float x, float y, int octaves, float persistence)
{
    float total = 0;
    float frequency = 1;
    float amplitude = 1;
    float maxValue = 0;
    
    for(int i = 0; i < octaves; i++)
    {
        total += Mathf.PerlinNoise(x * frequency, y * frequency) * amplitude;
        maxValue += amplitude;
        amplitude *= persistence;
        frequency *= 2;
    }
    
    return total / maxValue;
}
```

### Render Pipeline Detection

```csharp
using UnityEngine.Rendering;

// Check current render pipeline
var pipelineAsset = GraphicsSettings.defaultRenderPipeline;

if (pipelineAsset == null)
    Debug.Log("Built-in Render Pipeline");
else if (pipelineAsset is UniversalRenderPipelineAsset)
    Debug.Log("Universal Render Pipeline (URP)");
else if (pipelineAsset is HDRenderPipelineAsset)
    Debug.Log("High Definition Render Pipeline (HDRP)");
```

### Lighting & Atmosphere

**Render Settings:**
```csharp
// Ambient light
RenderSettings.ambientMode = AmbientMode.Flat; // or Skybox, Trilight, Gradient
RenderSettings.ambientLight = Color.gray;
RenderSettings.ambientIntensity = 1f;

// Fog
RenderSettings.fog = true;
RenderSettings.fogMode = FogMode.Exponential; // or Linear, ExponentialSquared
RenderSettings.fogColor = Color.gray;
RenderSettings.fogDensity = 0.01f;
RenderSettings.fogStartDistance = 10f;
RenderSettings.fogEndDistance = 100f;

// Skybox
RenderSettings.skybox = mySkyboxMaterial;
```

**Light Component:**
```csharp
Light light = gameObject.AddComponent<Light>();
light.type = LightType.Directional; // or Point, Spot, Area
light.color = Color.white;
light.intensity = 1f;
light.range = 10f; // for point/spot
light.spotAngle = 30f; // for spot
light.shadows = LightShadows.Soft; // or Hard, None
```

## URP-Specific APIs

### Universal Render Pipeline

**UniversalAdditionalLightData:**
```csharp
var additionalData = light.gameObject.AddComponent<UniversalAdditionalLightData>();
additionalData.renderingLayerMask = 1;
```

**Volume & Post-Processing:**
```csharp
// Create global volume
var volumeGO = new GameObject("Global Volume");
var volume = volumeGO.AddComponent<Volume>();
volume.isGlobal = true;

// Load or create profile
var profile = AssetDatabase.LoadAssetAtPath<VolumeProfile>("Assets/Settings/MyProfile.asset");
volume.profile = profile;
```

## Common Patterns

### Object Placement
```csharp
// Raycast to place on terrain
Ray ray = new Ray(spawnPosition + Vector3.up * 100, Vector3.down);
if (Physics.Raycast(ray, out RaycastHit hit))
{
    object.transform.position = hit.point;
}
```

### Batch Processing
```csharp
// Process multiple objects
var objects = Selection.gameObjects;
Undo.RecordObjects(objects, "Batch Operation");

foreach (var obj in objects)
{
    // Modify obj
}
```

### Undo Support
```csharp
// Register for undo
Undo.RegisterCreatedObjectUndo(newGameObject, "Create Object");
Undo.RecordObject(targetObject, "Modify Property");
Undo.DestroyObjectImmediate(gameObject);
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cryptorabea",
  "slug": "level-design-patterns",
  "displayName": "Unity Level Design Patterns skill.",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771986800833,
    "commit": "https://github.com/openclaw/skills/commit/68f7c61899ee8725c36e626c6af4f86befd44338"
  },
  "history": []
}
```

### scripts/LightingSetup.cs

```
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

namespace LevelDesignTools
{
    /// <summary>
    /// Automated lighting and atmosphere setup
    /// Supports Built-in, URP, and HDRP render pipelines
    /// </summary>
    public static class LightingSetup
    {
        [MenuItem("Level Design/Lighting/Clear Lighting")]
        public static void ClearAllLighting()
        {
            // Remove all lights
            var lights = Object.FindObjectsOfType<Light>();
            foreach (var light in lights)
            {
                if (light.gameObject.name.Contains("Sun") || light.gameObject.name.Contains("Light"))
                    Object.DestroyImmediate(light.gameObject);
            }
            
            // Remove reflection probes
            var probes = Object.FindObjectsOfType<ReflectionProbe>();
            foreach (var probe in probes)
                Object.DestroyImmediate(probe.gameObject);
            
            Debug.Log("Lighting cleared");
        }

        [MenuItem("Level Design/Lighting/Day Lighting")]
        public static void SetupDayLighting()
        {
            ClearAllLighting();
            
            // Main sun
            var sun = CreateDirectionalLight("Sun", new Color(1f, 0.96f, 0.84f), 1.2f);
            sun.transform.rotation = Quaternion.Euler(45, -30, 0);
            
            // Ambient
            RenderSettings.ambientMode = AmbientMode.Skybox;
            RenderSettings.ambientIntensity = 1f;
            
            // Skybox
            RenderSettings.skybox = AssetDatabase.GetBuiltinExtraResource<Material>("Default-Skybox.mat");
            
            // Fog
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.Exponential;
            RenderSettings.fogColor = new Color(0.8f, 0.9f, 1f);
            RenderSettings.fogDensity = 0.005f;
            
            Debug.Log("Day lighting setup complete");
        }

        [MenuItem("Level Design/Lighting/Night Lighting")]
        public static void SetupNightLighting()
        {
            ClearAllLighting();
            
            // Moon
            var moon = CreateDirectionalLight("Moon", new Color(0.6f, 0.7f, 0.9f), 0.4f);
            moon.transform.rotation = Quaternion.Euler(-45, 30, 0);
            
            // Ambient
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.1f, 0.15f, 0.25f);
            
            // Dark sky
            RenderSettings.skybox = null;
            RenderSettings.ambientIntensity = 0.5f;
            
            // Fog
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.Exponential;
            RenderSettings.fogColor = new Color(0.05f, 0.05f, 0.1f);
            RenderSettings.fogDensity = 0.02f;
            
            Debug.Log("Night lighting setup complete");
        }

        [MenuItem("Level Design/Lighting/Post-Apocalyptic")]
        public static void SetupPostApocalypticLighting()
        {
            ClearAllLighting();
            
            // Harsh sun
            var sun = CreateDirectionalLight("Harsh Sun", new Color(1f, 0.9f, 0.7f), 1.5f);
            sun.transform.rotation = Quaternion.Euler(60, -15, 0);
            
            // Dark ambient
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.15f, 0.15f, 0.15f);
            
            // Gray fog
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.ExponentialSquared;
            RenderSettings.fogColor = new Color(0.3f, 0.3f, 0.3f);
            RenderSettings.fogDensity = 0.015f;
            
            // Overcast sky
            if (RenderSettings.skybox != null)
                RenderSettings.skybox.SetColor("_SkyTint", Color.gray * 0.5f);
            
            Debug.Log("Post-apocalyptic lighting setup complete");
        }

        [MenuItem("Level Design/Lighting/Indoor/Cozy")]
        public static void SetupIndoorCozy()
        {
            ClearAllLighting();
            
            // Warm point lights would be added by user
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.2f, 0.15f, 0.1f);
            
            // No fog indoors
            RenderSettings.fog = false;
            
            Debug.Log("Indoor cozy lighting setup complete. Add point lights as needed.");
        }

        [MenuItem("Level Design/Lighting/Indoor/Dungeon")]
        public static void SetupDungeonLighting()
        {
            ClearAllLighting();
            
            // Very dark
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.02f, 0.02f, 0.03f);
            
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.Exponential;
            RenderSettings.fogColor = Color.black;
            RenderSettings.fogDensity = 0.05f;
            
            Debug.Log("Dungeon lighting setup complete. Add torches/lights as needed.");
        }

        static Light CreateDirectionalLight(string name, Color color, float intensity)
        {
            var go = new GameObject(name);
            var light = go.AddComponent<Light>();
            light.type = LightType.Directional;
            light.color = color;
            light.intensity = intensity;
            light.shadows = LightShadows.Soft;
            return light;
        }

        [MenuItem("Level Design/Atmosphere/Disable Fog")]
        public static void DisableFog()
        {
            RenderSettings.fog = false;
        }

        [MenuItem("Level Design/Atmosphere/Heavy Fog")]
        public static void SetupHeavyFog()
        {
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.ExponentialSquared;
            RenderSettings.fogDensity = 0.03f;
            RenderSettings.fogColor = Color.gray * 0.5f;
        }

        [MenuItem("Level Design/Atmosphere/Dust Storm")]
        public static void SetupDustStorm()
        {
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.Exponential;
            RenderSettings.fogDensity = 0.05f;
            RenderSettings.fogColor = new Color(0.6f, 0.5f, 0.4f);
        }

        public static void SetupURPPostProcessing()
        {
            // Check if URP is active
            if (GraphicsSettings.defaultRenderPipeline is not UniversalRenderPipelineAsset)
            {
                Debug.LogWarning("URP is not the active render pipeline");
                return;
            }
            
            // Create global volume
            var volumeGO = new GameObject("Global Volume");
            var volume = volumeGO.AddComponent<Volume>();
            volume.isGlobal = true;
            
            // Profile needs to be created via asset
            // volume.profile = ... (would need to create asset)
            
            Debug.Log("URP Global Volume created. Add VolumeProfile asset to configure effects.");
        }

        [MenuItem("Level Design/Baking/Bake Lighting")]
        public static void BakeLighting()
        {
            Lightmapping.BakeAsync();
            Debug.Log("Started lightmap bake...");
        }

        [MenuItem("Level Design/Baking/Clear Baked Lighting")]
        public static void ClearBakedLighting()
        {
            Lightmapping.Clear();
            Debug.Log("Baked lighting cleared");
        }
    }
}
```

### scripts/PlayerSetup.cs

```
using UnityEngine;
using UnityEditor;

namespace LevelDesignTools
{
    /// <summary>
    /// Player controller setup tools
    /// Creates FPS, Third-Person, and Top-Down controllers
    /// </summary>
    public static class PlayerSetup
    {
        [MenuItem("Level Design/Player/Create FPS Controller")]
        public static GameObject CreateFPSPlayer()
        {
            // Remove existing player
            var existing = GameObject.FindWithTag("Player");
            if (existing != null)
                Object.DestroyImmediate(existing);
            
            // Create player container
            var player = new GameObject("Player");
            player.tag = "Player";
            player.transform.position = new Vector3(0, 2, 0);
            
            // Character controller
            var cc = player.AddComponent<CharacterController>();
            cc.height = 2f;
            cc.radius = 0.5f;
            cc.center = Vector3.zero;
            cc.stepOffset = 0.3f;
            
            // Camera
            var camGO = new GameObject("PlayerCamera");
            camGO.transform.SetParent(player.transform);
            camGO.transform.localPosition = new Vector3(0, 0.8f, 0);
            
            var cam = camGO.AddComponent<Camera>();
            cam.tag = "MainCamera";
            cam.nearClipPlane = 0.01f;
            
            // Add basic controller script
            var controller = player.AddComponent<BasicFPSController>();
            controller.cameraTransform = camGO.transform;
            
            // Add ground check
            var groundCheckGO = new GameObject("GroundCheck");
            groundCheckGO.transform.SetParent(player.transform);
            groundCheckGO.transform.localPosition = new Vector3(0, -0.9f, 0);
            controller.groundCheck = groundCheckGO.transform;
            
            Debug.Log("FPS Player created");
            return player;
        }

        [MenuItem("Level Design/Player/Create Third-Person Controller")]
        public static GameObject CreateThirdPersonPlayer()
        {
            // Remove existing player
            var existing = GameObject.FindWithTag("Player");
            if (existing != null)
                Object.DestroyImmediate(existing);
            
            // Create player
            var player = new GameObject("Player");
            player.tag = "Player";
            player.transform.position = new Vector3(0, 2, 0);
            
            // Character controller
            var cc = player.AddComponent<CharacterController>();
            cc.height = 2f;
            cc.radius = 0.5f;
            cc.center = Vector3.zero;
            
            // Add a simple capsule mesh for visualization
            var visualGO = GameObject.CreatePrimitive(PrimitiveType.Capsule);
            visualGO.name = "Visuals";
            visualGO.transform.SetParent(player.transform);
            visualGO.transform.localPosition = Vector3.zero;
            Object.DestroyImmediate(visualGO.GetComponent<CapsuleCollider>());
            
            // Camera rig
            var camRig = new GameObject("CameraRig");
            var cam = camRig.AddComponent<Camera>();
            cam.tag = "MainCamera";
            cam.transform.position = new Vector3(0, 3, -5);
            cam.transform.LookAt(player.transform);
            
            // Add controller
            var controller = player.AddComponent<BasicThirdPersonController>();
            controller.cameraTransform = camRig.transform;
            
            Debug.Log("Third-Person Player created");
            return player;
        }

        [MenuItem("Level Design/Player/Create Top-Down Controller")]
        public static GameObject CreateTopDownPlayer()
        {
            // Remove existing player
            var existing = GameObject.FindWithTag("Player");
            if (existing != null)
                Object.DestroyImmediate(existing);
            
            // Create player
            var player = new GameObject("Player");
            player.tag = "Player";
            player.transform.position = new Vector3(0, 0.5f, 0);
            
            // Capsule collider
            var col = player.AddComponent<CapsuleCollider>();
            col.height = 1f;
            col.radius = 0.5f;
            col.center = Vector3.zero;
            
            // Rigidbody for physics-based movement
            var rb = player.AddComponent<Rigidbody>();
            rb.freezeRotation = true;
            
            // Visual
            var visualGO = GameObject.CreatePrimitive(PrimitiveType.Cylinder);
            visualGO.name = "Visuals";
            visualGO.transform.SetParent(player.transform);
            visualGO.transform.localPosition = Vector3.zero;
            visualGO.transform.localScale = new Vector3(1f, 0.5f, 1f);
            Object.DestroyImmediate(visualGO.GetComponent<CapsuleCollider>());
            
            // Top-down camera
            var camRig = new GameObject("TopDownCamera");
            var cam = camRig.AddComponent<Camera>();
            cam.tag = "MainCamera";
            cam.orthographic = true;
            cam.orthographicSize = 10f;
            cam.transform.position = new Vector3(0, 15, 0);
            cam.transform.rotation = Quaternion.Euler(90, 0, 0);
            
            // Add controller
            var controller = player.AddComponent<BasicTopDownController>();
            controller.cameraTransform = camRig.transform;
            
            Debug.Log("Top-Down Player created");
            return player;
        }
    }

    /// <summary>
    /// Basic FPS controller component
    /// </summary>
    public class BasicFPSController : MonoBehaviour
    {
        [Header("Movement")]
        public float walkSpeed = 5f;
        public float sprintSpeed = 8f;
        public float jumpForce = 8f;
        public float gravity = -20f;
        
        [Header("Look")]
        public Transform cameraTransform;
        public float mouseSensitivity = 2f;
        public float lookXLimit = 90f;
        
        [Header("Ground Check")]
        public Transform groundCheck;
        public float groundDistance = 0.4f;
        public LayerMask groundMask;
        
        private CharacterController controller;
        private Vector3 velocity;
        private float xRotation = 0f;
        private bool isGrounded;
        
        void Start()
        {
            controller = GetComponent<CharacterController>();
            Cursor.lockState = CursorLockMode.Locked;
        }
        
        void Update()
        {
            // Ground check
            isGrounded = Physics.CheckSphere(groundCheck.position, groundDistance, groundMask);
            if (isGrounded && velocity.y < 0)
                velocity.y = -2f;
            
            // Look
            float mouseX = Input.GetAxis("Mouse X") * mouseSensitivity;
            float mouseY = Input.GetAxis("Mouse Y") * mouseSensitivity;
            
            xRotation -= mouseY;
            xRotation = Mathf.Clamp(xRotation, -lookXLimit, lookXLimit);
            
            cameraTransform.localRotation = Quaternion.Euler(xRotation, 0f, 0f);
            transform.Rotate(Vector3.up * mouseX);
            
            // Move
            float speed = Input.GetKey(KeyCode.LeftShift) ? sprintSpeed : walkSpeed;
            float x = Input.GetAxis("Horizontal");
            float z = Input.GetAxis("Vertical");
            
            Vector3 move = transform.right * x + transform.forward * z;
            controller.Move(move * speed * Time.deltaTime);
            
            // Jump
            if (Input.GetButtonDown("Jump") && isGrounded)
                velocity.y = jumpForce;
            
            // Gravity
            velocity.y += gravity * Time.deltaTime;
            controller.Move(velocity * Time.deltaTime);
        }
    }

    /// <summary>
    /// Basic third-person controller component
    /// </summary>
    public class BasicThirdPersonController : MonoBehaviour
    {
        [Header("Movement")]
        public float moveSpeed = 5f;
        public float rotationSpeed = 10f;
        
        [Header("Camera")]
        public Transform cameraTransform;
        public float cameraDistance = 5f;
        public float cameraHeight = 2f;
        
        private CharacterController controller;
        
        void Start()
        {
            controller = GetComponent<CharacterController>();
        }
        
        void Update()
        {
            // Get input
            float horizontal = Input.GetAxis("Horizontal");
            float vertical = Input.GetAxis("Vertical");
            
            Vector3 direction = new Vector3(horizontal, 0, vertical).normalized;
            
            if (direction.magnitude >= 0.1f)
            {
                // Rotate towards movement direction
                float targetAngle = Mathf.Atan2(direction.x, direction.z) * Mathf.Rad2Deg;
                float angle = Mathf.SmoothDampAngle(transform.eulerAngles.y, targetAngle, 
                    ref rotationSpeed, 0.1f);
                transform.rotation = Quaternion.Euler(0f, angle, 0f);
                
                // Move
                Vector3 moveDir = Quaternion.Euler(0f, targetAngle, 0f) * Vector3.forward;
                controller.Move(moveDir.normalized * moveSpeed * Time.deltaTime);
            }
            
            // Update camera position
            if (cameraTransform != null)
            {
                Vector3 targetPos = transform.position - transform.forward * cameraDistance;
                targetPos.y += cameraHeight;
                cameraTransform.position = Vector3.Lerp(cameraTransform.position, targetPos, Time.deltaTime * 5f);
                cameraTransform.LookAt(transform.position + Vector3.up);
            }
        }
    }

    /// <summary>
    /// Basic top-down controller component
    /// </summary>
    public class BasicTopDownController : MonoBehaviour
    {
        [Header("Movement")]
        public float moveSpeed = 8f;
        
        [Header("Camera")]
        public Transform cameraTransform;
        
        private Rigidbody rb;
        
        void Start()
        {
            rb = GetComponent<Rigidbody>();
        }
        
        void FixedUpdate()
        {
            float horizontal = Input.GetAxis("Horizontal");
            float vertical = Input.GetAxis("Vertical");
            
            Vector3 movement = new Vector3(horizontal, 0, vertical);
            rb.velocity = movement * moveSpeed;
            
            // Update camera to follow
            if (cameraTransform != null)
            {
                Vector3 targetPos = transform.position + Vector3.up * 15f;
                cameraTransform.position = Vector3.Lerp(cameraTransform.position, targetPos, Time.fixedDeltaTime * 5f);
            }
        }
    }
}
```

### scripts/SceneSetupWizard.cs

```
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

namespace LevelDesignTools
{
    /// <summary>
    /// One-click scene initialization wizard
    /// Creates complete scene setup: terrain, lighting, post-processing, player
    /// </summary>
    public static class SceneSetupWizard
    {
        [MenuItem("Level Design/Quick Setup/Basic Scene", false, 1)]
        public static void CreateBasicScene()
        {
            // Create terrain
            var terrain = CreateTerrain();
            
            // Setup lighting
            SetupLighting();
            
            // Setup post-processing
            SetupPostProcessing();
            
            // Create player
            CreatePlayerController();
            
            Debug.Log("Basic scene setup complete!");
        }

        [MenuItem("Level Design/Quick Setup/Post-Apocalyptic Scene", false, 2)]
        public static void CreatePostApocalypticScene()
        {
            // Create ruined terrain
            var terrainData = CreateTerrainData(512, 512);
            AddNoiseToTerrain(terrainData, 50f, 0.01f);
            var terrain = Terrain.CreateTerrainGameObject(terrainData);
            terrain.name = "PostApocalypticTerrain";
            
            // Dramatic dark lighting
            SetupLighting(Color.gray * 0.2f);
            
            // Atmospheric fog
            SetupAtmosphericFog();
            
            // Add some ambient debris
            ScatterDebris(30);
            
            // Create player
            var player = CreatePlayerController();
            player.transform.position = new Vector3(256, 10, 256);
            
            // Position camera
            if (Camera.main != null)
            {
                Camera.main.transform.position = new Vector3(256, 15, 200);
                Camera.main.transform.LookAt(new Vector3(256, 10, 256));
            }
            
            Debug.Log("Post-apocalyptic scene setup complete!");
        }

        [MenuItem("Level Design/Quick Setup/Fantasy Forest", false, 3)]
        public static void CreateFantasyForest()
        {
            // Create rolling hills terrain
            var terrainData = CreateTerrainData(512, 512);
            AddRollingHills(terrainData, 30f, 0.005f);
            var terrain = Terrain.CreateTerrainGameObject(terrainData);
            terrain.name = "ForestTerrain";
            
            // Warm lighting with sun shafts
            SetupLighting(new Color(1f, 0.95f, 0.8f));
            
            // Add fog for atmosphere
            SetupAtmosphericFog(Color.white * 0.8f, 0.01f);
            
            // Create basic trees (if tree prototype available)
            // terrain.terrainData.treePrototypes = ...
            
            // Create player
            var player = CreatePlayerController();
            player.transform.position = new Vector3(256, 15, 256);
            
            Debug.Log("Fantasy forest scene setup complete!");
        }

        static Terrain CreateTerrain()
        {
            var terrainData = CreateTerrainData(512, 512);
            AddNoiseToTerrain(terrainData, 20f, 0.01f);
            
            var terrain = Terrain.CreateTerrainGameObject(terrainData);
            terrain.name = "Terrain";
            
            return terrain;
        }

        static TerrainData CreateTerrainData(int width, int height)
        {
            var terrainData = new TerrainData();
            terrainData.heightmapResolution = width + 1;
            terrainData.size = new Vector3(width, 50, height);
            
            AssetDatabase.CreateAsset(terrainData, "Assets/TerrainData.asset");
            
            return terrainData;
        }

        static void AddNoiseToTerrain(TerrainData terrainData, float heightScale, float frequency)
        {
            int resolution = terrainData.heightmapResolution;
            float[,] heights = new float[resolution, resolution];
            
            for (int x = 0; x < resolution; x++)
            {
                for (int y = 0; y < resolution; y++)
                {
                    float nx = x * frequency;
                    float ny = y * frequency;
                    heights[x, y] = Mathf.PerlinNoise(nx, ny) * (heightScale / terrainData.size.y);
                }
            }
            
            terrainData.SetHeights(0, 0, heights);
        }

        static void AddRollingHills(TerrainData terrainData, float heightScale, float frequency)
        {
            int resolution = terrainData.heightmapResolution;
            float[,] heights = new float[resolution, resolution];
            
            for (int x = 0; x < resolution; x++)
            {
                for (int y = 0; y < resolution; y++)
                {
                    float nx = x * frequency;
                    float ny = y * frequency;
                    float h1 = Mathf.PerlinNoise(nx, ny);
                    float h2 = Mathf.PerlinNoise(nx * 2f, ny * 2f) * 0.5f;
                    heights[x, y] = (h1 + h2) * (heightScale / terrainData.size.y) * 0.5f;
                }
            }
            
            terrainData.SetHeights(0, 0, heights);
        }

        static void SetupLighting(Color? ambientColor = null)
        {
            // Clear existing lights
            var existingLights = Object.FindObjectsOfType<Light>();
            foreach (var light in existingLights)
            {
                if (light.type == LightType.Directional)
                    Object.DestroyImmediate(light.gameObject);
            }
            
            // Create directional light (sun)
            var sunGO = new GameObject("Directional Light");
            var sun = sunGO.AddComponent<Light>();
            sun.type = LightType.Directional;
            sun.color = ambientColor ?? Color.white;
            sun.intensity = 1.0f;
            sun.shadows = LightShadows.Soft;
            sunGO.transform.rotation = Quaternion.Euler(50, -30, 0);
            
            // Set ambient light
            RenderSettings.ambientLight = ambientColor ?? new Color(0.2f, 0.2f, 0.2f);
            RenderSettings.ambientMode = AmbientMode.Flat;
            
            // Enable skybox
            RenderSettings.skybox = AssetDatabase.GetBuiltinExtraResource<Material>("Default-Skybox.mat");
        }

        static void SetupPostProcessing()
        {
            // Check if URP/HDRP is installed
            var pipelineAsset = GraphicsSettings.defaultRenderPipeline;
            
            if (pipelineAsset is UniversalRenderPipelineAsset)
            {
                // Create Global Volume for post-processing
                var volumeGO = new GameObject("Global Volume");
                var volume = volumeGO.AddComponent<Volume>();
                volume.isGlobal = true;
                
                // Create a basic profile (requires URP package)
                // Note: In real implementation, you'd create VolumeProfile assets
            }
        }

        static void SetupAtmosphericFog(Color? fogColor = null, float density = 0.02f)
        {
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.ExponentialSquared;
            RenderSettings.fogColor = fogColor ?? Color.gray * 0.5f;
            RenderSettings.fogDensity = density;
        }

        static void ScatterDebris(int count)
        {
            // Create simple cube debris
            for (int i = 0; i < count; i++)
            {
                var debris = GameObject.CreatePrimitive(PrimitiveType.Cube);
                debris.name = $"Debris_{i}";
                
                // Random position
                float x = Random.Range(0f, 512f);
                float z = Random.Range(0f, 512f);
                float y = Random.Range(0.5f, 2f);
                
                debris.transform.position = new Vector3(x, y, z);
                debris.transform.rotation = Random.rotation;
                debris.transform.localScale = Vector3.one * Random.Range(0.5f, 2f);
                
                // Dark material
                var renderer = debris.GetComponent<Renderer>();
                renderer.material.color = Color.gray * Random.Range(0.3f, 0.7f);
            }
        }

        static GameObject CreatePlayerController()
        {
            // Check if player already exists
            var existingPlayer = GameObject.Find("Player");
            if (existingPlayer != null)
                Object.DestroyImmediate(existingPlayer);
            
            // Create player
            var player = new GameObject("Player");
            player.tag = "Player";
            
            // Add Character Controller
            var cc = player.AddComponent<CharacterController>();
            cc.height = 2f;
            cc.radius = 0.5f;
            
            // Add camera
            var cameraGO = new GameObject("PlayerCamera");
            cameraGO.transform.SetParent(player.transform);
            cameraGO.transform.localPosition = new Vector3(0, 1.6f, 0);
            
            var camera = cameraGO.AddComponent<Camera>();
            camera.tag = "MainCamera";
            
            // Add basic movement script (would need actual implementation)
            // player.AddComponent<BasicFPSController>();
            
            // Position player
            player.transform.position = new Vector3(0, 5, 0);
            
            return player;
        }
    }
}
```

### scripts/TerrainGenerator.cs

```
using UnityEngine;
using UnityEditor;

namespace LevelDesignTools
{
    /// <summary>
    /// Procedural terrain generation tools
    /// Supports multiple noise algorithms and terrain types
    /// </summary>
    public static class TerrainGenerator
    {
        [MenuItem("Level Design/Terrain/Create Flat Terrain")]
        public static Terrain CreateFlatTerrain()
        {
            var terrainData = new TerrainData();
            terrainData.heightmapResolution = 513;
            terrainData.size = new Vector3(512, 50, 512);
            
            AssetDatabase.CreateAsset(terrainData, "Assets/FlatTerrainData.asset");
            
            return Terrain.CreateTerrainGameObject(terrainData);
        }

        [MenuItem("Level Design/Terrain/Create Hills Terrain")]
        public static Terrain CreateHillsTerrain()
        {
            var terrainData = CreateTerrainWithNoise(512, 512, 30f, 0.005f);
            AssetDatabase.CreateAsset(terrainData, "Assets/HillsTerrainData.asset");
            
            var terrain = Terrain.CreateTerrainGameObject(terrainData);
            terrain.name = "HillsTerrain";
            return terrain;
        }

        [MenuItem("Level Design/Terrain/Create Mountains")]
        public static Terrain CreateMountains()
        {
            var terrainData = CreateTerrainWithNoise(512, 512, 80f, 0.003f);
            AddDetailNoise(terrainData, 20f, 0.02f);
            
            AssetDatabase.CreateAsset(terrainData, "Assets/MountainTerrainData.asset");
            
            var terrain = Terrain.CreateTerrainGameObject(terrainData);
            terrain.name = "MountainTerrain";
            return terrain;
        }

        [MenuItem("Level Design/Terrain/Create Islands")]
        public static Terrain CreateIslands()
        {
            var terrainData = CreateIslandTerrain(512, 512, 40f);
            AssetDatabase.CreateAsset(terrainData, "Assets/IslandTerrainData.asset");
            
            var terrain = Terrain.CreateTerrainGameObject(terrainData);
            terrain.name = "IslandTerrain";
            return terrain;
        }

        public static TerrainData CreateTerrainWithNoise(int width, int height, float heightScale, float frequency)
        {
            var terrainData = new TerrainData();
            terrainData.heightmapResolution = width + 1;
            terrainData.size = new Vector3(width, heightScale * 2, height);
            
            float[,] heights = new float[width + 1, height + 1];
            
            for (int x = 0; x <= width; x++)
            {
                for (int y = 0; y <= height; y++)
                {
                    float nx = x * frequency;
                    float ny = y * frequency;
                    
                    // Multi-octave noise for detail
                    float h = 0;
                    float amp = 1f;
                    float freq = frequency;
                    
                    for (int o = 0; o < 4; o++)
                    {
                        h += Mathf.PerlinNoise(nx * freq, ny * freq) * amp;
                        amp *= 0.5f;
                        freq *= 2f;
                    }
                    
                    heights[x, y] = h * 0.5f;
                }
            }
            
            terrainData.SetHeights(0, 0, heights);
            return terrainData;
        }

        public static TerrainData CreateIslandTerrain(int width, int height, float heightScale)
        {
            var terrainData = new TerrainData();
            terrainData.heightmapResolution = width + 1;
            terrainData.size = new Vector3(width, heightScale * 2, height);
            
            float[,] heights = new float[width + 1, height + 1];
            float centerX = width / 2f;
            float centerY = height / 2f;
            float maxDist = Mathf.Sqrt(centerX * centerX + centerY * centerY);
            
            for (int x = 0; x <= width; x++)
            {
                for (int y = 0; y <= height; y++)
                {
                    float dist = Mathf.Sqrt((x - centerX) * (x - centerX) + (y - centerY) * (y - centerY));
                    float falloff = 1f - (dist / maxDist);
                    falloff = Mathf.Pow(falloff, 2f);
                    
                    float nx = x * 0.005f;
                    float ny = y * 0.005f;
                    float h = Mathf.PerlinNoise(nx, ny);
                    
                    heights[x, y] = h * falloff * 0.8f;
                }
            }
            
            terrainData.SetHeights(0, 0, heights);
            return terrainData;
        }

        static void AddDetailNoise(TerrainData terrainData, float heightScale, float frequency)
        {
            int resolution = terrainData.heightmapResolution;
            float[,] heights = terrainData.GetHeights(0, 0, resolution, resolution);
            
            for (int x = 0; x < resolution; x++)
            {
                for (int y = 0; y < resolution; y++)
                {
                    float nx = x * frequency + 1000;
                    float ny = y * frequency + 1000;
                    float detail = Mathf.PerlinNoise(nx, ny) * (heightScale / terrainData.size.y);
                    heights[x, y] += detail * 0.1f;
                }
            }
            
            terrainData.SetHeights(0, 0, heights);
        }

        public static void FlattenTerrain(Terrain terrain, float height = 0.5f)
        {
            int resolution = terrain.terrainData.heightmapResolution;
            float[,] heights = new float[resolution, resolution];
            
            for (int x = 0; x < resolution; x++)
            {
                for (int y = 0; y < resolution; y++)
                {
                    heights[x, y] = height;
                }
            }
            
            terrain.terrainData.SetHeights(0, 0, heights);
        }

        public static void SmoothTerrain(Terrain terrain, int iterations = 1)
        {
            int resolution = terrain.terrainData.heightmapResolution;
            
            for (int i = 0; i < iterations; i++)
            {
                float[,] heights = terrain.terrainData.GetHeights(0, 0, resolution, resolution);
                float[,] smoothed = new float[resolution, resolution];
                
                for (int x = 1; x < resolution - 1; x++)
                {
                    for (int y = 1; y < resolution - 1; y++)
                    {
                        float avg = 0;
                        avg += heights[x - 1, y];
                        avg += heights[x + 1, y];
                        avg += heights[x, y - 1];
                        avg += heights[x, y + 1];
                        avg += heights[x, y];
                        avg /= 5f;
                        
                        smoothed[x, y] = avg;
                    }
                }
                
                terrain.terrainData.SetHeights(0, 0, smoothed);
            }
        }

        [MenuItem("Level Design/Terrain/Export Heightmap")]
        public static void ExportHeightmap()
        {
            var terrain = Selection.activeGameObject?.GetComponent<Terrain>();
            if (terrain == null)
            {
                Debug.LogError("Please select a terrain object");
                return;
            }
            
            string path = EditorUtility.SaveFilePanel("Export Heightmap", "Assets", "Heightmap", "png");
            if (string.IsNullOrEmpty(path))
                return;
            
            int resolution = terrain.terrainData.heightmapResolution;
            float[,] heights = terrain.terrainData.GetHeights(0, 0, resolution, resolution);
            
            Texture2D tex = new Texture2D(resolution, resolution, TextureFormat.R16, false);
            Color[] colors = new Color[resolution * resolution];
            
            for (int x = 0; x < resolution; x++)
            {
                for (int y = 0; y < resolution; y++)
                {
                    float h = heights[x, y];
                    colors[x + y * resolution] = new Color(h, h, h);
                }
            }
            
            tex.SetPixels(colors);
            tex.Apply();
            
            byte[] bytes = tex.EncodeToPNG();
            System.IO.File.WriteAllBytes(path, bytes);
            
            Debug.Log($"Heightmap exported to: {path}");
        }
    }
}
```

