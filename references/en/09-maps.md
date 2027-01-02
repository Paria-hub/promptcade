# 09 · Maps: creating a map from A to Z

Recommended order: plan, large shapes, roads, zones, test on foot, then the set. Never decorate before testing.
Use together with `02-rendu.md` (Terrain and vegetation, Water, Sets and architecture) and `04-gameplay.md` (Level design and world).

## Starting plan
- world bible: rules of the world, each with its effect on the map
- top-down layout sketch: plan seen from above, do it first
- bubble diagram: zones as bubbles linked by lines
- map scale in meters: size in numbers, for example 400 × 400 m
- traversal time budget: time to cross, on foot and by vehicle
- player metrics: jump height, door width, walking speed
- first-minute walkthrough: what the player sees during the first minute
- playable area boundary: limit of the playable zone
- natural world borders: cliff, sea or forest instead of an invisible wall
- kill volume: zone that eliminates or puts back a fallen player
- layout playtest: test the route with cubes

## Types of structure
- linear level: a single path
- hub-and-spoke layout: a center and branches
- looping layout: paths that come back, few dead ends
- open zone structure: large separate zones, not a continuous world
- seamless world: no visible loading
- island map: natural borders, controlled size
- vertical city layout: stacked districts
- symmetrical arena: balance between teams
- room-and-corridor layout: rooms linked by corridors
- metro-style zone graph: zones linked like a subway map

## Relief and geography
- macro landforms: mountains, valleys, plains before any detail
- ridgelines and valleys: crests and hollows that guide
- drainage basin logic: water flows down, rivers join
- river carving: riverbed carved into the terrain
- cliff meshes on terrain: cliffs as 3D models on the relief
- terrace sculpting: stepped plateaus
- coastline shaping: bays, capes and beaches
- cave entrance terrain hole: hole in the ground for a cave
- overhangs and arches: overhangs a relief image cannot make
- mountain pass: gap in the mountains used to cross
- non-destructive terrain layers: relief you can edit without redoing everything
- real-world elevation data (DEM): relief of real places

## Biomes and zones
- biome mask: image that places each biome
- altitude and moisture biome rules: biome by height and humidity
- ecotone transition: mixed zone between two biomes
- district identity: each district has its colors, shapes, sounds
- landuse map: housing, fields, industry
- difficulty zones: level of danger per region
- resource distribution map: where resources are placed
- vegetation clearing: clearings to breathe and fight
- forest layering: tall trees, bushes, grass, debris on the ground

## Roads and cities
- road hierarchy: highway, avenue, street, alley
- procedural road network: roads generated from the terrain
- road terrain conforming: the ground flattens under the road
- intersection meshes: clean junctions
- sidewalk and curb kit: sidewalks and curbs
- city block subdivision: blocks cut into plots
- building footprint extrusion: buildings raised from a plan
- organic medieval street layout: irregular streets around a square
- grid city plan: checkerboard city
- plaza as anchor: central square used as a landmark
- enterable building interiors: interiors you can enter
- alley shortcuts: alleys that cut through
- rooftop routes: routes over the rooftops
- bridge and tunnel crossings: crossings that create rhythm
- settlement placement logic: village near water and roads
- street furniture: benches, street lamps, bins, signs
- OpenStreetMap import: a real city as a base, free data with attribution

## Interiors and dungeons
- floor plan first: plan of the floor before the walls
- doorway framing: the door frames what comes next
- compression and release: narrow corridor, then a large room
- multi-floor connectivity: floors linked in several places
- lock-and-key dungeon graph: keys always reachable before the lock
- secret room placement: visual clues toward a hidden room
- ceiling height variation: height that changes the emotion
- room purpose readability: you understand what the room is for

## Multiplayer maps
- three-lane map: three lanes, easy to read
- choke point: narrow, contested passage
- flank route: path to go around
- power position: strong spot with a weak point
- spawn protection: appearing out of enemies' sight
- spawn flipping logic: spawn points change sides
- rotation timing: time to change zones
- engagement distance: intended fighting distance per zone
- cover spacing: shelter at regular intervals
- head-height cover: shelter that lets you shoot standing up
- line-of-sight blockers: obstacles against overly long shots
- objective placement: objective at a fair distance from both teams
- map callouts: a simple name for each place
- death heatmap: map of eliminations, for balancing

## Guiding the player
- weenie landmark: large visible monument that attracts
- light as guidance: light shows the way
- color-coded paths: color per zone or route
- framing reveal: an opening frames the goal
- breadcrumbing: series of small elements to follow
- point of no return: passage with no way back, clearly announced
- readable climbable surfaces: recognizable holds
- wayfinding signage: signs in the set
- distant silhouette layering: successive layers on the horizon

## Dressing and life
- prop clustering: objects grouped, not spread at random
- ground clutter: pebbles, leaves, litter
- terrain blending at props: base of objects blended into the ground
- asset rotation and scale variation: hides repetition
- wear paths: ground worn where people walk
- history layering: old, recent and damaged in the same place
- ambient life: birds, insects, smoke, laundry
- hero location: memorable place, polished first
- interactive props: objects that react
- background vista mesh: distant set you cannot reach

## Automatic map generation
- noise-based terrain generation: relief from several noises
- island falloff mask: edges that slope down to the sea
- rule-based prop scattering: placement by slope and altitude
- room template stitching: handmade rooms assembled by code
- drunkard's walk: tunnels dug at random
- maze generation algorithm: guaranteed maze
- Voronoi region map: natural-looking territories
- minimum spanning tree corridors: every room connected
- reachability validation: check that everything can be reached
- handcrafted and procedural mix: key places by hand, the rest generated
- async chunk generation: generation without freezing the game

## Map shown to the player
- world map screen: fullscreen map
- map reveal by exploration: revealed as you go
- map pins and markers: markers placed by the player
- minimap render camera: camera from above for the minimap
- stylized parchment map: map drawn on parchment
- floor selector: choice of floor
- GPS route line: route drawn on the map

## Technique
- modular tile set: floor, wall, corner and ceiling pieces
- collision proxy meshes: simple collisions for a complex set
- navmesh bake validation: check where NPCs can walk
- occluder placement: large volumes that hide the rest
- sublevel organization: set, light and gameplay kept separate
- foliage density scaling: less grass on low-end machines
- streaming cell size: size of the loaded pieces
- level of detail skyline: heavily simplified distant city

## Free tools for maps
Repositories checked on December 26, 2026.

| Tool | Use | License | Good to know |
|---|---|---|---|
| [Tiled](https://github.com/mapeditor/tiled) | 2D tile maps | Several open licenses depending on the part | Works with almost every engine |
| [LDtk](https://github.com/deepnight/ldtk) | Modern 2D levels | MIT | Automatic tiles |
| [TrenchBroom](https://github.com/TrenchBroom/TrenchBroom) | 3D levels made of blocks | GPL-3.0 | Ideal for Quake style, quick mock-ups |
| [Terrain3D](https://github.com/TokisanGames/Terrain3D) | Large Godot terrain | MIT | Active |
| [Gaea](https://github.com/gaea-godot/gaea) | Godot map generation | MIT | Different from QuadSpinner's Gaea software |
| [Azgaar Fantasy Map Generator](https://github.com/Azgaar/Fantasy-Map-Generator) | Fantasy world map | MIT | In the browser, a good starting plan |
| [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | Generate from an example | MIT | Reference code |
| [Infinigen](https://github.com/princeton-vl/infinigen) | Generated realistic nature | BSD 3-Clause | Heavy, make it lighter for a game |
| [ez-tree](https://github.com/dgreenheck/ez-tree) | Trees for three.js | MIT | Web |
| [Material Maker](https://github.com/RodZill4/material-maker) | Ground and wall textures | MIT | Active |

## Architecture and sense of space
- prospect and refuge: open view, then shelter: it alternates fear and calm
- denial of view: hide the goal a little to make people want it
- foreshadowing: show a place or danger early, before it comes
- layered playspace: playable low, middle and high levels
- one-way drop: drop with no immediate way back
- wraparound level: the level returns to its starting point
- threshold moment: striking passage between two zones
- negative space courtyard: empty courtyard that sets off the building
- human scale props: doors, chairs and steps that give a sense of size
- oppressive ceiling: low ceiling that weighs down
- visual rhythm of columns: repetition that guides your steps
- sound zones map: one sound mood per place

## Typical places
- abandoned village: empty houses, objects left behind
- feudal Japanese castle: castle, moats, curved roofs
- bamboo forest: dense stalks, filtered light
- shrine and torii path: stairway and gates
- harbor and docks: quays, cranes, boats
- subway station: platforms, tunnels, neon lights
- hospital corridors: cold, repetitive corridors
- industrial factory: machines, walkways, steam
- military outpost: walls, towers, searchlights
- prison complex: cells, yard, checkpoint
- shopping mall: shop windows, open floors
- suburban neighborhood: houses, gardens, fences
- slum rooftops: tightly packed, patched-up roofs
- desert canyon: rock walls, shade, narrow passages
- swamp boardwalk: walkways over still water
- volcanic field: black rock, lava, smoke
- sky islands: pieces of land in the air
- crystal cave: glowing cave
- sewer network: sewers, water, grates
- space station interior: modules, airlocks, portholes
- training dojo: training room and dummies
- boss arena: readable space, planned shelter, striking entrance

## Hazards and map objects
- moving hazard timing: trap with a readable rhythm
- environmental hazards: fire, gas, void, electricity
- explosive prop placement: barrels placed with intent
- interactive doors and elevators: doors and elevators
- lever and pressure plate logic: levers and floor plates
- destructible shortcut wall: breakable wall leading to a shortcut
- zipline and jump pad: cable slide and springboard
- loot chest placement: chest that rewards curiosity
- save point placement: save before the danger
- respawn point flow: quick return to the game

## Map quality control
- out-of-bounds test: try to get out of the map
- stuck spot check: find the places where you get stuck
- floating prop check: objects that float
- texture seam check: visible seams
- light leak check: light coming through walls
- navigation blind test: can someone find the way without help
- worst-case view profiling: measure the heaviest spot
- collision walkthrough: walk along every wall

## Equivalents by software

| Need | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Terrain | Terrain | Landscape | sculpted grid or Geometry Nodes | Terrain (voxels) |
| Ground materials | Terrain Layers | Landscape Layers | mask painting | Terrain materials |
| Vegetation | Terrain trees and details | Foliage Mode, PCG | Geometry Nodes, then export the model | models, or Terrain grass |
| Cube mock-up | ProBuilder | Modeling Mode | cubes and grid | Parts |
| Roads | Splines package | Landscape Splines | curves | segments or models |
| Water | HDRP Water, or a shader in URP | Water plugin | model and shader | Terrain water |
| Large world | Addressables, additive scenes | World Partition | split before exporting | StreamingEnabled |
| NPC movement | NavMesh Surface | Nav Mesh Bounds Volume | not applicable | PathfindingService |
| Interaction | trigger Collider | Trigger Box | not applicable | ProximityPrompt |

With Blender MCP: modules and objects created by script, aligned on a grid, then exported.

## nanos world specifics (UE5 ADK)
Use the **Unreal** column above and [06-moteurs.md](06-moteurs.md#unreal-engine), plus these ADK rules:
- Isolated Asset Pack: create everything in `Content/MyPack/`, never edit `NanosWorld/`
- No raw physics in the Level: spawn physics props server-side in Lua (`Prop`) so they stay synced
- Empty GameMode Override: leave it blank in *World Settings* (handled by nanos world scripts)
- `Sun` tag on sky/sun: lets the game's dynamic time-of-day system replace your Blueprint
- Player Start: place spawn actors (read via `.GetMapSpawnPoints()`)
- Map Package and cooking: register the `.umap` reference and package name in the Asset Pack, then cook for client/server
