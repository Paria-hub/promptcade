# 06 · Terms specific to each engine

Use ONLY the section for the chosen engine. Statuses change: check the docs for the installed version. Recorded: December 2026.

Engine prices: Unity Personal is free below $200,000 of revenue and funding over 12 months. Unreal is free for a game up to $1 million of revenue, then 5%. Roblox Studio, three.js and Godot are free.

## Unreal Engine
5.8 statuses: MegaLights, Movie Render Graph and Dataflow are production-ready. Substrate and PCG have been since 5.7. Mesh Terrain and Substrate NPR shading: experimental. Latest version: 5.9 (December 10, 2026).

- Lumen: dynamic indirect light and reflections
- Lumen Lite: lighter version (5.8)
- Nanite: ultra-detailed geometry
- Nanite Foliage: dense animated vegetation (experimental in 5.7)
- Gaussian Splats import: scanned real place, PLY or SPZ files (5.9, experimental); better for distant scenery or reference ([notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes))
- MegaLights: very many lights with shadows
- Virtual Shadow Maps: high-definition shadows
- Temporal Super Resolution (TSR): built-in upscaling
- Substrate materials: layered materials
- Toon Shader BSDF: built-in cartoon shading (5.8, experimental)
- Material Instances: quick material variants
- Bump Offset: parallax on a 3D surface (bricks, cobblestones) with a height map, low Height Ratio (0.005 in the docs) or the texture slides ([docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-bump-offset-in-unreal-engine))
- Mesh Decals: edge decals and details stuck to a 3D model ([docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-mesh-decals-in-unreal-engine))
- Material Parameter Collection: global shader settings
- Runtime Virtual Texturing: blends objects into the terrain
- Sky Atmosphere: physical sky
- Exponential Height Fog: fog that thickens near the ground
- Local Fog Volume: patch of mist placed in a precise spot, lighter than volumetric fog ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/local-fog-volumes-in-unreal-engine))
- Post Process Volume: image settings per zone
- Niagara: effects and particles
- Niagara modules: building blocks of an effect
- Niagara Data Channels: the game sends data to a shared effect
- Lightweight Emitters: lightweight emitters
- Niagara Ribbon Renderer: ribbons and trails
- Niagara Fluids: simulated fire, smoke, water
- Chaos Physics: physics engine
- Tick Physics Async: fixed-step physics on its own thread, for stable suspensions (experimental) ([settings](https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-settings-in-the-unreal-engine-project-settings))
- Physics Sub-Stepping: several small physics steps per frame, more stable but more expensive; do not combine with Tick Physics Async ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-sub-stepping-in-unreal-engine))
- Chaos Destruction / Geometry Collection: breakable set
- Chaos Cloth: fabric
- Chaos Vehicles: vehicles
- Chaos Modular Vehicles: vehicle made of parts that can be added or lost during play; separate plugin from Chaos Vehicles ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/chaos-modular-vehicles-overview))
- Groom hair: hair and fur
- MetaHuman Creator: realistic humans
- MetaHuman Animator: face captured from a video
- MetaHuman Collections: crowds of MetaHumans, hundreds to thousands depending on the machine (5.8, experimental) ([announcement](https://www.unrealengine.com/en-US/news/unreal-engine-5-8-is-now-available))
- Mesh to MetaHuman: convert a face
- Mutable: customizable characters
- Control Rig Physics: physics inside the rig (beta in 5.8)
- IK Rig and IK Retargeter: animation transfer
- Animation Blueprint: animation logic
- Skeleton Editor: edit the bones
- Bind Skin tool: bind the skin to the bones
- Skeletal Mesh Socket: attachment point for a weapon
- Virtual Bones: helper bones
- Leader Pose Component: clothes that follow the body, without physics of their own
- Skin Weight Profiles: lighter weights
- Physics Asset Editor: tune the limp body
- Retarget Pose: align two skeletons
- AnimDynamics: light physics for accessories
- KawaiiPhysics: free plugin (GitHub), swaying hair and skirts; a Blueprint-only project may fail to package, convert it to C++
- Two Bone IK node: hand or foot toward a target
- Animation Montage: attacks and actions
- Pose Search: the motion matching plugin
- Chooser Table: animations chosen by rules
- Game Animation Sample: sample project for locomotion
- Gameplay Ability System (GAS): abilities, effects, attributes
- Gameplay Tags: hierarchical labels
- Enhanced Input: modern input
- Mover: next-generation movement
- StateTree: AI and logic as states
- Environment Query System (EQS): best position for the AI
- Mass Entity: crowds and traffic in ECS
- ZoneGraph: traffic lanes
- Smart Objects: objects the AI can use
- PCG Framework: set generation
- Procedural Vegetation Editor: tree creation
- World Partition: large world split into cells
- Fast Geometry Streaming: fixed scenery loaded faster with World Partition (experimental); test on a copy, only on scenery without game logic ([guide](https://dev.epicgames.com/community/learning/knowledge-base/zqzP/unreal-engine-fast-geometry-streaming-guide))
- Data Layers: versions of the same place
- Large World Coordinates: double-precision positions for very large maps ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/large-world-coordinates-in-unreal-engine-5))
- Level Instances: reusable pieces of a level
- Packed Level Blueprint: building or fixed set block grouped into one optimized object, to repeat across the city ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/level-instancing-in-unreal-engine))
- Hierarchical Instanced Static Mesh (HISM): copies with LOD
- Landscape edit layers: non-destructive terrain
- Water plugin: ocean, lakes, rivers
- Sequencer: cinematics
- Movie Render Graph: video rendering
- Sound Attenuation asset: distance, filter and occlusion
- Sound Cue: simple assembly of sounds
- Sound Submix: mixing and effects chain
- Audio Modulation Control Bus: volume and settings per group
- Audio Gameplay Volume: sound per zone
- Sound Class: families of sounds
- MetaSounds: procedural audio
- Quartz: audio locked to the tempo
- UMG / CommonUI: interface
- Data Assets: game data
- Soft Object References: lightweight link to an asset, loaded only when needed
- Blueprint / C++ split: foundation in C++, settings in Blueprint
- Iris replication: next-generation networking
- Unreal Insights: profiling
- PSO precaching: shaders prepared in advance to avoid stutters; on by default, check in a packaged build of the game ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/pso-precaching-for-unreal-engine))
- Unreal Insights MCP: the AI starts and analyzes a performance trace (5.9, experimental) ([notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes))
- Unreal MCP plugin: connects Claude to the editor (5.8, experimental)
- Foliage Mode: paint vegetation
- Modeling Mode: model inside the editor
- Geometry Script: models by script
- Landscape Splines: roads and rivers
- Post Process Material: custom image effect
- Material Functions: reusable pieces of material
- Light Functions: animated pattern in the light
- Camera Shake asset: adjustable shake
- Force Feedback Effect: vibration
- Motion Warping plugin: attack adjusted to the target
- Character Movement Component: standard movement
- Spring Arm Component: camera arm
- AI Perception: sight and hearing for enemies
- Behavior Tree asset: AI decisions
- Nav Mesh Bounds Volume: walking zone for NPCs
- Anim Notify: event at an exact frame
- Custom Time Dilation: slow down a single character
- Data Table: table of data
- SaveGame object: saving
- HLOD Layers: merged distance
- Paper 2D: sprites
- Paper 2D parallax scrolling: 2D layers that scroll endlessly ([Paper 2D docs](https://dev.epicgames.com/documentation/en-us/unreal-engine/2d-in-unreal-engine), [tutorial](https://dev.epicgames.com/community/learning/tutorials/lwBe/2d-parallax-scrolling-in-unreal-engine-5))
- UMG Widget Animation: interface animation
- UMG Viewmodel: interface bound to data
- Widget Component: interface inside the world
- Invalidation Box: lighter interface
- DPI Scaling curve: size by resolution
- Scene Capture 2D: 3D object filmed for a menu
- Localization Dashboard: translation
- Dialogue Wave: line that depends on who is speaking
- Chaos wheeled vehicle setup: car with wheels and engine
- Mobile Previewer: mobile preview
- Web Platform: Unreal game in the browser (5.9, experimental); C++ project required, no Nanite or Virtual Shadow Maps ([notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes))
- Touch Interface Setup: virtual joystick
- Safe Zone widget: avoids the edges

## Unity
- Universal Render Pipeline (URP): mobile to PC, the default choice
- High Definition Render Pipeline (HDRP): high-end PC and console
- Render Graph: rendering passes
- Scriptable Renderer Feature: custom effect in URP
- GPU Resident Drawer: fewer draw calls
- GPU occlusion culling (Unity 6): hidden objects skipped by the GPU
- Adaptive Probe Volumes (APV): automatic light probes
- Spatial-Temporal Post-Processing (STP): built-in upscaling
- Volume Profile: image settings
- Shader Graph: visual shaders
- VFX Graph: GPU particles
- VFX Graph contexts: Spawn, Initialize, Update, Output
- VFX Graph events: trigger the effect by code
- Exposed properties blackboard: effect settings you can reach
- SDF Bake Tool: 3D shape usable by particles
- Trail Renderer: weapon or projectile trail
- Sub Emitters module: particles that create others
- Fullscreen Shader Graph: effect over the whole screen
- Shuriken Particle System: classic particles
- Unity Toon Shader: official cartoon rendering
- SRP Batcher: automatic grouping
- Forward+ rendering: many lamps in URP
- Animator Controller (Mecanim): animation states
- Avatar Configuration: match the bones to the human skeleton
- Humanoid Retargeting: one animation for every humanoid
- Ragdoll Wizard: creates a limp body
- Optimize Game Objects: lighter skeleton
- Skin Weights quality: number of bones per point
- OnAnimatorIK: IK by code
- Two Bone IK Constraint: arm or leg toward a target
- Chain IK Constraint: chain of bones, like a tail
- Multi-Aim Constraint: head or torso toward a target
- Multi-Parent Constraint: the weapon goes from hand to back
- Damped Transform: delayed follow
- Twist Correction: fixes twisting
- Avatar Mask: animated part of the body
- Animation Rigging package: IK and constraints
- Playables API: animation by code
- Timeline: cinematics
- Cinemachine: cameras
- Cinemachine Impulse: camera shakes
- Input System: modern input
- ScriptableObject: reusable data
- Prefab Variants: versions of a prefab
- Addressables: loading on demand
- DOTS / Entities: very large numbers of objects
- Burst Compiler: very fast C#
- C# Job System: parallel computation
- NavMeshAgent: AI movement
- Unity Behavior graph: behavior trees
- Unity Physics package: physics for DOTS
- ProBuilder: level mock-up
- Splines package: roads and rails
- Tilemap / Rule Tile: 2D levels
- Sprite Atlas: grouped sprites
- 2D Lights (URP): 2D lights
- UI Toolkit: modern interface
- TextMeshPro: crisp text
- Audio Random Container: automatic sound variations
- Audio Reverb Zone: echo per zone
- Audio Low Pass Filter: muffled sound
- AudioSource.PlayOneShot: single sound that can overlap
- Audio Mixer Snapshots: switch from one mix to another
- Audio Mixer: mixing
- Netcode for GameObjects: simple multiplayer
- Netcode for Entities: competitive multiplayer
- Unity Profiler / Frame Debugger: profiling
- Memory Profiler: memory analysis
- IL2CPP: optimized compilation
- Coroutine / Awaitable: actions over time
- Assembly Definitions: faster compilation
- Terrain component: sculpted ground
- Terrain Layers: ground materials
- Wind Zone: wind on trees and grass
- LOD Group: versions by distance
- Reflection Probe component: reflections of a place
- NavMesh Surface: walking zone for NPCs
- NavMesh Link: jump or ladder for the AI
- CharacterController component: simple movement
- Physics.OverlapSphere: round hit area
- Physics.SphereCast: swept hit
- Line Renderer: line, laser, lightning
- Animation Event: code run at an exact frame
- Additive Scene Loading: load several scenes
- Graphics.RenderMeshInstanced: copies by script
- MaterialPropertyBlock: change a color, avoid with SRP Batcher
- Unity Test Framework: automated tests
- USS styling: CSS-like interface styling
- UI Toolkit runtime binding: interface bound to data
- Canvas Scaler: interface adapted to the screen
- Canvas Group: fade and lock a panel
- Layout Groups: elements that arrange themselves
- Unity Localization package: translation
- Wheel Collider: wheel with suspension
- EnhancedTouch API: reading the fingers
- On-Screen Controls: touch buttons and joystick
- Device Simulator: test a phone's shape
- Screen.safeArea: avoids the notch
- Adaptive Performance: adjusts according to heat

## Roblox
- Future lighting: old common name for advanced rendering; current docs: LightingStyle
- LightingStyle Realistic / Soft: light style
- PrioritizeLightingQuality: favors light
- EnvironmentDiffuseScale / EnvironmentSpecularScale: strength of the sky on the scene
- ExposureCompensation: exposure
- Atmosphere object: haze, density, color
- Clouds object: clouds
- ColorCorrectionEffect: contrast, saturation, tint
- ColorGradingEffect (TonemapperPreset): color rendering
- BloomEffect: halo
- SunRaysEffect: sun rays
- DepthOfFieldEffect: depth blur
- SurfaceAppearance: PBR textures on a MeshPart
- MaterialVariant: custom repeatable material
- MaterialService: material management
- Terrain voxels: built-in terrain and water
- MeshPart: imported 3D model
- EditableMesh / EditableImage: model or image edited by script
- UnionOperation (CSG): combined shapes
- ParticleEmitter: particles
- ParticleEmitter FlipbookLayout: animated particle
- Beam and Trail: rays and trails
- Highlight instance: outline and highlight
- TweenService: interpolation
- EasingStyle Back / Elastic / Quint: ready-made curves
- R15 / Rthro rig: avatar skeletons
- Motor6D: animated joint
- IKControl: inverse kinematics
- AnimationController / Animator: playing animations
- AnimationTrack:GetMarkerReachedSignal: event inside the animation
- FaceControls: facial expressions
- Layered Clothing (WrapTarget / WrapLayer): clothes that adapt
- HumanoidDescription: avatar appearance
- RaycastHitboxV4: community hitbox module
- WorldRoot:GetPartBoundsInBox: striking area
- Constraint-based physics: springs, motors, ropes
- Network ownership: who computes the physics
- StreamingEnabled: world loaded by zones
- ModelStreamingMode: loading rule per model
- SLIM level of detail: light versions of distant models
- Actor / Parallel Luau: parallel scripts
- RemoteEvent validation: always check on the server side
- UnreliableRemoteEvent: non-essential effects, under 900 bytes
- AuthorityMode Server: server authority with prediction
- RunService:BindToSimulation: predicted simulation
- InputActionSystem (InputAction / InputContext): modern input
- CollectionService tags: behavior by label
- ModuleScript architecture: organized code
- Rojo workflow: external files and Git
- Strict Luau typing: checked code
- DataStoreService: saving
- ProfileStore session locking: saving without duplication
- MemoryStoreService: shared temporary data
- PathfindingService: NPC paths
- ContextActionService: touch, gamepad and keyboard actions
- ProximityPrompt: interaction when close
- CameraShaker module: camera shakes
- AudioEmitter: speaker in the world (Sound and SoundGroup are now discouraged)
- AudioPlayer: plays a sound
- AudioListener: virtual microphone, the player's ear
- AudioDeviceOutput: output to headphones or speakers
- Wire: connects audio objects
- AudioEqualizer: lows, mids, highs
- AudioCompressor: even volume and ducking
- AudioReverb: room echo
- AudioPitchShifter: pitch of the sound
- AudioEcho: repetition
- AudioAnalyzer: live volume and frequencies
- AudioTextToSpeech: synthetic voice
- Emit on hit: fire the particles on impact with Emit()
- HapticEffect: vibrations
- MicroProfiler: profiling
- Game passes / Developer Products: monetization
- Studio MCP server: connects Claude to Roblox Studio (built in)
- Terrain Editor Generate: automatic relief
- Terrain material colors: ground colors
- CSG blockout with Parts: block mock-up
- Workspace:Raycast: detection ray
- Mechanical Constraints: hinges, springs, ropes
- PhysicsService collision groups: who touches whom
- Humanoid states: jump, fall, swim
- Attributes on instances: settings visible in Studio
- ScreenGui and UIStroke: interface and outlines
- UIScale and UIAspectRatioConstraint: interface adapted to the screen
- TeleportService: go from one place to another
- MessagingService: servers that talk to each other
- MarketplaceService receipts: purchases validated on the server side
- RenderFidelity: precision of distant models
- UIListLayout and UIGridLayout: lists and grids
- UIGradient and UICorner: gradients and rounded corners
- BillboardGui and SurfaceGui: interface inside the world
- ViewportFrame: 3D object in a menu
- UI CanvasGroup: fade a whole panel
- UIDragDetector: elements you can drag
- LocalizationTable: translations
- TextChatService: chat and bubbles
- VehicleSeat: driver's seat
- CylindricalConstraint: wheel with suspension
- HingeConstraint servo: steering
- SpringConstraint: shock absorber
- GuiService selection: gamepad navigation

## Web (three.js, Babylon.js, Phaser…)
- three.js: the web 3D library AIs know best
- React Three Fiber: three.js with React
- Babylon.js: complete web 3D engine
- PlayCanvas engine: open web engine (its online editor has paid plans)
- Phaser: 2D web games
- PixiJS: fast 2D rendering
- WebGPURenderer: modern rendering with a WebGL 2 fallback
- Three Shading Language (TSL): shaders in JavaScript
- WGSL / GLSL shaders: shader languages
- MeshStandardMaterial: PBR material
- MeshPhysicalMaterial: varnish, glass, fabric
- MeshToonMaterial: cartoon
- InstancedMesh: identical copies
- BatchedMesh: different objects, same material
- PMREM environment map: environment reflections
- Reflector: flat mirror (lake, ice) with WebGLRenderer
- TSL reflector(): the same mirror with WebGPURenderer
- EffectComposer: effects, WebGL only
- TSL pass nodes (ao, bloom, dof, ssr): effects for WebGPU
- pmndrs/postprocessing: grouped WebGL effects
- LUT pass: color grading on the web
- GLTFLoader: loads GLB models
- Draco / Meshopt compression: lighter models
- KTX2 Basis textures: lightweight GPU textures
- AnimationMixer: playing and fading animations
- SkeletonUtils.clone: duplicate an animated character
- Rapier physics: WASM physics
- Jolt / Havok WASM: alternative physics engines
- cannon-es: simple physics
- three-mesh-bvh: very fast raycasts
- Howler.js: simple sound
- Web Audio API: advanced sound and synthesis
- GSAP: interface animation
- Lenis smooth scroll: smooth scrolling
- Web Workers: computation off the main thread
- OffscreenCanvas: rendering off the main thread
- requestAnimationFrame delta time: same speed at 60 and 144 Hz
- devicePixelRatio cap: limit to 1.5 or 2
- Vite bundler: fast start and build
- TypeScript strict mode: fewer errors
- Gamepad API: gamepad and vibration
- Pointer Lock API: captured mouse
- virtual joystick: touch controls
- WebXR: VR and AR
- WebSocket / WebRTC: real-time networking
- Colyseus: multiplayer server
- IndexedDB saves: local saves
- Progressive Web App: installable game
- code splitting: smaller first load
- tree shaking: unused code removed from the web build; import only the functions you need
- no external assets: everything generated by code
- Spector.js / stats-gl: web profiling
- threejs-devtools-mcp: inspect and edit live three.js scenes via AI (community, MIT)
- drei helpers: ready-made helpers for React Three Fiber
- CustomShaderMaterial: modify a three.js material
- three.quarks: particles for three.js
- Tweakpane debug panel: live settings
- zustand game state: game state with React
- Tone.js: music and synthesis
- PannerNode: sound placed in 3D
- ConvolverNode: echo of a place
- BiquadFilterNode: muffled or thin sound
- AudioWorklet: custom sound processing
- audio unlock on first tap: sound starts after a tap
- nipplejs joystick: touch joystick
- Vibration API: vibration, not everywhere
- Fullscreen API: fullscreen
- Screen Wake Lock API: the screen does not turn off
- ResizeObserver: adapts the game to the window
- pause on tab hidden: pause when the tab is hidden
- Service Worker cache: game available offline
- storage quota handling: saves limited by the browser
- WebTransport: modern fast networking
- context lost recovery: recovery if the GPU drops out
- dispose geometries and textures: free the memory
- frustum-aware instancing: off-screen copies skipped
- LOD object three.js: versions by distance
- CSM shadows: cascaded sun shadows
- ACESFilmic or AgX setting: color rendering
- sRGB color management: accurate colors
- glTF asset pipeline: Blender to compressed GLB
- loading manager progress: a real loading bar
- import maps without build: game without an install step
- Phaser Scene: 2D screen or level
- Phaser Arcade Physics: simple 2D physics
- Babylon Node Material: shader made of blocks
- PixiJS filters: 2D image effects
- cross-browser test: Chrome, Firefox, Safari
- first load under 10 MB: quick start

## Blender
Free. Used to model, texture, build the skeleton and animate before exporting to Unity, Unreal, Roblox or the web.

- Armature: the Blender skeleton
- Automatic Weights: binds the skin by itself
- Weight Paint mode: paint the weights by hand
- Rigify metarig: free starter skeleton
- Bone Collections: bones sorted into groups
- Inverse Kinematics constraint: limb that follows a target
- Child Of constraint: attach a weapon
- Shape Keys: face shapes
- Drivers: one setting drives another
- Pose Library: ready-made poses
- Action Editor: manage each animation
- NLA strips: assemble the animations
- Bake Action: freeze the animation for the game
- Only Deform Bones export: exports without the controls, sometimes keeps parent bones, to be checked
- Apply transforms: clean scale before the export
- Modifier stack: non-destructive effects
- Mirror modifier: model one half
- Bevel modifier: softened edges
- edge decal strips: duplicate the edges, turn them into strips, offset them slightly from the surface, then unwrap them onto a trim sheet with transparency
- Shrinkwrap modifier: stick a garment or retopology to the body
- Data Transfer modifier: copy weights or normals
- Geometry Nodes: models and sets by rules
- Principled BSDF: main material
- Cycles texture baking: transfer details and shadows into a texture
- Mantaflow smoke and fire: simulated smoke, fire and liquids
- Blender particle system: scattering and hair, does not export as a game effect
- rigid body fracture bake: precomputed breaking
- Simulation Zone: simulation in Geometry Nodes
- flipbook sheet rendering: effect images on one sheet
- mesh slash modeling: modeled sword arc
- Alembic cache: exported shape animation
- Eevee preview: quick preview
- FBX / glTF export settings: correct axes and scale
- Array modifier: repeat a module
- Boolean modifier: drill and cut
- Decimate modifier: reduce triangles
- Remesh modifier: rebuild the mesh
- QuadriFlow remesh: messy mesh rebuilt as clean quads, built into Blender
- Curve to mesh: roads, cables, pipes
- Asset Browser: library of objects
- Shader to RGB: cartoon shading in Eevee
- Line Art modifier: drawn outlines
- Grease Pencil: 2D drawing inside 3D
- Texture Paint mode: paint on the model
- Vertex Paint mode: colors per vertex
- Principled Volume: smoke and fog
- Snap to grid: well-aligned modules
- origin point placement: pivot in the right place
- Collections as kits: one kit per group
- transparent icon render: object icons as PNG
- wheel pivot setup: pivots at the center of the wheels
- vehicle scale check: car about 4.5 m long
- storyboard with cameras: scene shots prepared in advance

## Blender MCP
Claude drives Blender. Always inspect the scene, act in small steps, then look at the result.

- scene inspection: read the scene before acting
- Python bpy scripting: drive Blender by script
- visual check loop: look at the result, then fix
- scripted armature creation: create the skeleton
- scripted weight assignment: bind the skin
- scripted material setup: create the materials
- scripted FBX or GLB export: export to the engine
- scripted flipbook render: effect sheet rendered by script
- scripted slash mesh: sword arc created by script
- Poly Haven import: CC0 materials, skies and objects
- Poly Pizza import: CC0 or CC-BY low poly models, credit sometimes required
- bounding box size check: check size and position on the ground
- scripted modular kit: walls, floors and corners created by script
- scripted scatter: objects scattered with a fixed seed
- scripted LOD creation: lighter versions
- scripted collision mesh: simple collisions
- scripted palette material: one palette for everything
- scripted UV unwrap: basic unwrapping
- batch export by collection: one file per object
- triangle count report: count before exporting
- save before scripting: save before every big script
- scripted icon batch render: all icons at once, same framing
- scripted vehicle blockout: simple vehicle at the right size
- scripted dialogue camera set: dialogue cameras placed by script

⚠ Paid, never start these: rigging with Tripo or Meshy, image generation, video generation and cloud rendering. 3D generation can also cost credits.
Free mode: rig with `provider="blender"`, local rendering, Poly Haven and Poly Pizza objects.

### Recipe: design sheet → low poly 3D character
Not tested yet. Rule at every step: "Show me a screenshot and wait for my approval."

1. Grid: "Place my front, side and back views as reference images, at the same scale, feet on the ground. Do not model anything yet."
2. Measure: "Read the total height and the proportions (head, torso, arms, legs) from the sheet. Show me the table before going on."
3. Join: "Model piece by piece in low poly, one half with Mirror. Compare with the front and side views, then join."
4. Shade: "Switch to flat shading, with few materials in the colors of the sheet."
5. Project: "Project the drawn details (face, patterns) onto the model, view by view. Check the sides and report any stretching."

## Godot
- Forward+ / Mobile / Compatibility renderers: choice of renderer
- SDFGI: indirect light for large worlds
- VoxelGI: indirect light for interiors
- LightmapGI: precomputed light
- WorldEnvironment: sky, fog, effects
- GPUParticles3D: particles
- Jolt Physics (Godot): default 3D physics since 4.6
- CharacterBody3D: character
- AnimationTree: blending animations
- SkeletonModifier3D IK (4.6): IK is back in the engine
- GridMap / TileMapLayer: tile-based levels
- MultiMeshInstance3D: many copies
- Signals: events
- Autoload singletons: global scripts
- Custom Resources: data
- GDScript typed code: typed code
- MultiplayerSynchronizer: network synchronization
- Phantom Camera addon: advanced cameras
- Node and scene composition: scenes assembled like bricks
- @export variables: settings visible in the editor
- @onready references: links to the nodes
- Groups: find objects by label
- Camera3D: camera
- SpringArm3D: camera arm that avoids walls
- AnimationPlayer: playing and creating animations
- AnimationNodeStateMachine: animation states
- AnimationNodeBlendSpace2D: blend by direction
- SkeletonModifier3D: modify the pose in layers
- TwoBoneIK3D: hand or foot toward a target
- LookAtModifier3D: the head follows a target
- SpringBoneSimulator3D: hair and capes
- RetargetModifier3D: animation on another skeleton
- PhysicalBone3D: limp body
- NavigationRegion3D: walking zone
- NavigationAgent3D: NPC movement
- Area3D: detection or hit area
- RayCast3D: ray
- ShapeCast3D: swept hit
- RigidBody3D: physical object
- SoftBody3D: soft object
- VehicleBody3D: car
- VehicleWheel3D: wheel
- GPUParticles2D: 2D particles
- GPUParticlesCollision3D: particles that bounce
- Decal node: projected sticker
- FogVolume: local fog
- ReflectionProbe node: reflections of a place
- OccluderInstance3D: skips hidden objects
- Visual Shader: shader made of blocks
- CompositorEffect: custom image effect
- CSGShape3D: map mock-up
- Path3D: path or road
- Parallax2D: scrolling layers
- PointLight2D: 2D light
- Control nodes: interface elements
- CanvasLayer: interface on top of the game
- Theme resource: interface style
- RichTextLabel: text with effects
- TouchScreenButton: touch button
- create_tween: animation by code
- AudioStreamPlayer3D: placed sound
- AudioStreamRandomizer: sound variations
- AudioStreamInteractive: music that changes section
- AudioStreamSynchronized: layers of music
- Audio buses: mixing
- TranslationServer: translation
- MultiplayerSpawner: objects created for everyone
- ENetMultiplayerPeer: classic networking
- WebRTCMultiplayerPeer: networking between players, web included
- ResourceSaver: save data
- Export templates: PC, web and mobile versions

## Nanos world (Lua)
Multiplayer sandbox on Unreal Engine 5, scripted in Lua 5.4. Checked: January 2027 (docs a1.177). According to the docs the game is in closed testing (alpha sign-up) and no page read states its price: check before promising it is free. The dedicated server is downloaded from Steam or with SteamCMD. Docs: https://docs.nanos-world.com

- Package: a folder in the server's `Packages/` (lowercase, digits, dashes) with `Package.toml`, `Server/Index.lua`, `Client/Index.lua`, `Shared/Index.lua`. Types: `script`, `game-mode` (only one loaded), `map`, `loading-screen`, `c-module`
- Load: `Config.toml`, `[game]` section (`map`, `game_mode`, `packages`). Reload: console command `package reload <name>`. New package: run the server with `--cli add package <name>`. Port 7777
- Code: `Package.Require("file.lua")`, `Package.Export` to share between packages (each package has its own Lua environment). `io` and part of `os` are disabled
- Network: the server decides. `Events.CallRemote`, `Events.BroadcastRemote`, `Events.SubscribeRemote` (remote); `Events.Call`, `Events.Subscribe` (same side); `SetValue(key, value, true)` to sync. Never trust the client: check type, distance, ownership and rate
- Classes: `Character`, `Weapon`, `Melee`, `Grenade`, `Prop`, `StaticMesh`, `VehicleWheeled`, `VehicleWater`, `Trigger`, `Light`, `Particle` in the world; `Sound`, `Canvas`, `WebUI`, `Widget` client only
- Services: `Input`, `Timer`, `Trace` (client), `Navigation` (client, needs a NavMesh), `Sky`, `PostProcess`, `Viewport`, `Database` (server), `Package.SetPersistentData` (small data)
- Assets: references `pack::Name` (e.g. `nanos-world::SK_Male`). Custom assets: ADK on Unreal 5.7, then cooking

Equivalents (the tables in the other files have no nanos world column):

| Need | Nanos world |
|---|---|
| Movement | `Character`: `SetSpeedMultiplier`, `SetGaitMode`, `SetStanceMode` |
| Animation and ragdoll | `PlayAnimation`, `SetRagdollMode` |
| Camera | `SetCameraMode`, `SetViewMode`, `SetFOVMultiplier` |
| Hit zone | `Trigger` (`BeginOverlap`), `Trace.LineSingle` |
| Damage | `ApplyDamage`, server side |
| Interface | `WebUI` (HTML and CSS), `Canvas`, `Widget` |
| Particles and sound | `Particle` (Cascade, Niagara), `Sound` (`.ogg` works) |
| Light and sky | `Light`, `Sky.SetTimeOfDay`, `PostProcess` |
| Vehicle | `VehicleWheeled`: `SetEngineSetup`, `SetSteeringSetup`, `SetWheel` |
| AI | `Navigation.FindPathToLocation` (read the docs' AI guide first) |
| Saving | `Database` (SQLite, MySQL, PostgreSQL), persistent data |

## Godot and Web equivalents

For Unity, Unreal, Blender and Roblox, see the table in each file. Godot is free, with no cut of your sales.

| Need | Godot | Web (three.js) |
|---|---|---|
| Movement | CharacterBody3D | custom controller or ecctrl |
| Skeleton and animation | AnimationPlayer, AnimationTree | AnimationMixer |
| IK | TwoBoneIK3D, LookAtModifier3D | CCDIKSolver or by script |
| Hit area | Area3D, ShapeCast3D | three-mesh-bvh, Rapier |
| Camera | Phantom Camera, SpringArm3D | camera by script |
| Particles | GPUParticles3D | three.quarks, Points or InstancedMesh |
| Indirect light | SDFGI, VoxelGI, LightmapGI | HDRI environment, precomputed light |
| Final image | WorldEnvironment, CompositorEffect | TSL nodes or pmndrs/postprocessing |
| Terrain | Terrain3D | PlaneGeometry and noise |
| Mock-up | CSGShape3D, GridMap | BoxGeometry |
| Vegetation | MultiMeshInstance3D | InstancedMesh |
| AI | NavigationAgent3D, LimboAI | A* grid or recast |
| Sound | AudioStreamPlayer3D | Web Audio, Howler.js |
| Interface | Control, Theme | HTML and CSS |
| Dialogue | Dialogue Manager, Dialogic | ink or JSON |
| Saving | files in user:// | IndexedDB, localStorage |
| Vehicle | VehicleBody3D | Rapier and raycast |
| Touch | TouchScreenButton | Pointer Events, nipplejs |
| Measurement | Profiler and monitors | stats-gl, Spector.js |
| Import from Blender | GLB, or .blend directly | compressed GLB |
