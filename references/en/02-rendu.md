# 02 · Rendering: light, materials, camera, post-processing, optimization

Valid in every engine. Engine-specific names are in `06-moteurs.md`.

## Light
- global illumination: light bounces and tints nearby surfaces
- indirect lighting: light received after a bounce
- three-point lighting: key, fill, rim
- key-to-fill ratio: contrast between light and shadow
- rim lighting: bright edge that separates the character from the background
- image-based lighting (IBL): the scene is lit by a 360° image
- HDRI skybox: high dynamic range sky used as a light source
- baked lightmaps: precomputed light, fast but fixed
- light probes: probes that light moving objects
- irradiance volume: 3D grid of indirect light
- mixed lighting: precomputed set, real-time objects
- area lights: wide sources, soft reflections and shadows
- emissive lighting: surfaces that give off light
- light cookies / gobos: projected pattern (leaves, blinds)
- IES light profiles: the real light shape of a bulb
- light linking: a light affects only certain objects
- clustered forward lighting: many lamps without blowing up the cost
- time-of-day cycle: day / night cycle
- golden hour lighting: low, warm sun, long shadows
- chiaroscuro: strong contrast between shadow and light
- motivated lighting: every light has a visible source
- light flicker curve: flickering of a torch or neon
- bounce light color bleeding: a red wall tints the floor

## Shadows and occlusion
- shadow mapping: the basic shadow technique
- cascaded shadow maps: sun shadows sharp up close, broader far away
- soft shadows: soft shadow edges
- PCSS contact-hardening shadows: sharp shadow at contact, blurry farther away
- contact shadows: small shadows that ground objects
- ambient occlusion: darkens corners and hollows
- ground-truth ambient occlusion (GTAO): more accurate screen-space occlusion
- baked AO map: occlusion stored in a texture
- blob shadow: simple disc under the character, very cheap
- shadow bias tuning: fixes striped or detached shadows
- capsule shadows: soft character shadows at low cost

## Reflections and transparency
- screen space reflections (SSR): reflections of what is on screen
- planar reflections: exact reflection on a flat surface, expensive
- reflection probes: reflections captured at one spot
- box-projected cubemap: probe corrected for a room
- mirror render texture: mirror made with a second camera
- wet surface shader: wet ground, dark and shiny
- puddle mask: where the puddles go
- Fresnel effect: stronger reflection at grazing angles
- refraction: distortion through glass or water
- order-independent transparency: transparent objects sorted correctly
- interior mapping: fake rooms behind windows

## Ray tracing and upscaling
- hardware ray tracing: rays computed by the GPU
- ray-traced reflections: exact reflections, even off screen
- ray-traced shadows: exact, soft shadows
- path tracing: full simulation, the quality reference
- ReSTIR: many lights with few rays
- denoising: cleans up ray tracing noise
- temporal upscaling: image rebuilt from a lower resolution
- DLSS / FSR / XeSS: upscaling technologies from the hardware makers
- frame generation: in-between frames, adds latency
- dynamic resolution scaling: resolution drops when the GPU is overloaded

## PBR materials
- PBR materials: materials that behave physically
- PBR textures: full set: albedo, normal, roughness, metallic, AO
- metallic-roughness workflow: the standard for engines and glTF
- albedo map: pure color, no shadow
- normal map: fake relief
- roughness variation: uneven shininess, the key to realism
- height map: relief in shades of gray
- channel packing: several masks in one texture
- subsurface scattering: light passing through skin, wax, leaves
- clear coat: car body varnish
- anisotropic reflections: stretched reflections, brushed metal
- sheen: velvety look of fabrics
- iridescence: color that changes with the angle
- transmission material: real glass with thickness
- parallax occlusion mapping: relief simulated without polygons
- displacement: real relief in the geometry
- tessellation: adds triangles for that relief
- material variants: versions of a material (new, worn, wet)
- material layering: stack paint, rust, dust
- triplanar mapping: texture without UV unwrapping
- texture bombing: breaks up visible repetition
- macro variation: large patches of color for the ground
- trim sheets: strip of details reused everywhere
- tiling textures: textures that repeat without a seam
- texel density: the same sharpness on every object
- decals: projected stickers (blood, impacts, posters)
- edge decals: strips of wear laid along the edges, detail without high poly
- mesh decals: details stuck to the surface with geometry (screws, seams, scratches)
- decal overdraw and z-fighting: too many stacked transparent strips slow the game down, too small an offset flickers
- vertex painting: material blending painted on the model
- emissive mask: glowing areas of a material
- detail mapping: second fine texture visible up close
- procedural textures: textures generated by calculation

## Shaders
- noise displacement: noise that deforms a surface
- Perlin / simplex noise: soft noise for clouds and terrain
- Voronoi noise: cells, cracks, scales
- fractal Brownian motion (fBm): several noises layered together
- domain warping: noise warped by noise, organic look
- signed distance fields (SDF): shapes made by calculation, easy to merge
- raymarching: rendering of volumes and SDFs
- animated normals: relief that moves (water, energy)
- vertex shader animation: movement computed by the GPU
- UV scrolling: texture that scrolls
- flow map: painted flow direction
- gradient mapping: gray converted into a palette
- stencil buffer masking: portals, seeing through walls
- depth fade: soft fade where an object touches
- compute shader: free-form computing on the GPU
- signed-distance text rendering: crisp text at any size

## Atmosphere, sky and weather
- atmosphere scattering: realistic sky color
- atmospheric perspective: the distance turns pale and bluish
- volumetric lighting: light visible in the air
- god rays: sunbeams
- volumetric fog: fog that reacts to lights
- height fog: fog close to the ground
- volumetric clouds: clouds with real volume
- dynamic weather system: rain, snow and storms that follow one another
- snow accumulation shader: snow covers upward-facing surfaces
- lightning flash exposure: lightning that lights up the scene
- aerial haze layers: layers of haze between planes
- starfield skybox: starry sky

## Water
- water shader: color, depth, reflections, foam
- Gerstner waves: mathematical waves with sharp crests
- FFT ocean: realistic ocean
- shoreline foam: foam at the edge
- caustics: dancing light on the bottom
- depth-based water color: light at the edge, dark at depth
- interactive ripples: ripples as the character passes
- buoyancy: floating objects
- terrain water: water set into the terrain (lakes, rivers)
- wet shoreline blending: wet sand at the edge

## Terrain and vegetation
- heightmap terrain: ground made from a relief image
- hydraulic erosion: relief carved by water
- terrain splat map: blend of grass, rock, sand
- slope-based texturing: automatic rock on slopes
- instanced foliage: thousands of plants in one call
- alpha cut foliage: leaves cut out with hard transparency
- alpha-to-coverage: cleaner leaf edges
- procedural wind: wind computed in the plants
- interactive grass bending: grass that bends as you pass
- two-sided foliage shading: leaves lit from behind
- foliage normal transfer: soft trees, no facets
- scatter density mask: controlled planting zones
- octahedral impostors: distant trees as images
- biome blending: gradual transition between biomes

## Sets and architecture
- modular kit: pieces that snap together on a grid
- modular facades: facades made of modules
- greybox / blockout: level in cubes before the set
- snap grid metrics: fixed sizes so everything connects
- procedural modeling: models generated by rules
- hard-surface modeling: precise mechanical modeling (rivets, hard edges, panels)
- parametric modeling: geometry driven by dimensions and parameters
- procedural instancing: copies placed by an algorithm
- spline-based placement: roads, fences, cables along a curve
- kitbashing: assembling existing pieces
- weighted normals: clean bevels without high poly
- high-to-low poly baking: details transferred into a texture
- destructible environment: breakable set
- skyline backdrop: fake city in the distance
- window light variation: windows lit at random

## Post-processing
- post-processing stack: chain of image effects
- bloom: halo around bright areas
- selective bloom: halo on certain objects only
- color grading: final color mood
- color correction: fix exposure and balance
- 3D LUT: color table that applies a look
- ACES tone mapping: cinema HDR conversion, high contrast
- AgX tone mapping: softer, handles vivid colors better
- auto exposure: the eye adapts to the light
- chromatic aberration: colored fringes, very small dose
- vignette: darkened edges
- film grain: image grain
- depth of field: blurred background
- bokeh shape: shape of the blurred lights
- motion blur per object: blur on fast objects
- camera motion blur: the whole image blurs with the speed of the camera
- lens flare: lens reflections
- lens dirt: dust visible in the halos
- sharpening pass: final sharpness
- split toning: shadows and highlights in different tints
- Kuwahara filter: painting effect
- pixelation pass: pixelated image
- fullscreen damage overlay: red border when hit

## Anti-aliasing
- TAA: smooths over time, can smear
- SMAA: good compromise without temporal blur
- MSAA: clean geometry edges, good in VR and on mobile
- FXAA: very light, slightly blurry
- specular aliasing reduction: avoids sparkling highlights

## Camera and cinematics
- third-person spring arm: camera that sits back and avoids walls
- over-the-shoulder camera: shoulder camera
- shoulder swap: switch shoulders
- lock-on camera: camera locked on the enemy
- camera collision avoidance: does not go through walls
- camera lag and damping: smooth follow
- look-ahead framing: looks toward where you are going
- dead zone / soft zone: zone where the camera does not move
- dynamic FOV: view that widens with speed
- dolly zoom: vertigo effect
- crane shot: crane movement
- orbit camera: rotates around the subject
- isometric orthographic camera: isometric view without perspective
- cinematic letterbox: black bars
- camera blending: smooth transition between cameras
- handheld camera noise: slight realistic shake
- focal length choice: 24 mm wide, 50 mm neutral, 85 mm portrait
- shot reverse shot: alternating shots in a dialogue
- in-engine cutscene: cutscene played in real time
- photo mode: photo mode for the player

## Optimization
- frame budget: 16.6 ms per frame at 60 fps, 33.3 ms at 30
- GPU profiling: measure what costs GPU time
- CPU-bound vs GPU-bound: find out what is blocking before optimizing
- draw call batching: group the objects to draw
- GPU instancing: one command for thousands of copies
- level of detail (LOD): simplified models far away
- hierarchical LOD: groups of objects merged far away
- building impostors: distant buildings replaced by images; keep the real models up close
- frustum culling: ignores what is outside the camera
- occlusion culling: ignores what is hidden
- distance culling: drops small distant objects
- texture streaming: loads textures according to distance
- texture compression (BC7 / ASTC / KTX2): less memory
- mipmaps: reduced versions, less shimmering
- mesh quantization: positions and UVs stored with less precision, lighter models; pushed too far, it distorts them
- overdraw reduction: avoid stacking transparent layers
- texture atlas: several textures in one
- object pooling: reuse instead of creating / destroying
- garbage collection spikes: stutters caused by memory
- level streaming: load the world in pieces
- async loading: load without freezing
- shader prewarming: avoids compilation stutters
- multithreaded job system: spread out the computation
- tick rate reduction: update distant things less often
- spatial partitioning: fast neighbor search (grid, octree)
- mesh simplification: reduce triangles
- memory budget: a set RAM / VRAM limit
- quality presets: low, medium, high, ultra
- 1% low frame time: measures stutters, better than the average
- floating origin: avoids shaking in a huge world

## Advanced light
- light layers: light limited to certain objects
- light temperature in kelvin: 2700 K warm, 6500 K neutral
- practical lights: lamps visible in the set
- negative fill: darken one side on purpose
- kicker light: grazing light from the side
- silhouette backlight: backlighting
- pool of light: patch of light in the dark
- light falloff control: how far the light reaches
- shadow color tint: colored shadows
- moonlight fill: soft night blue
- subtle light animation: intensity that breathes
- exposure per zone: different exposure indoors and outdoors
- sky occlusion: less sky under a roof
- lightmap resolution budget: sharpness of baked shadows

## Materials to describe
- brushed metal: metal with fine brush lines
- rusted steel: steel covered in rust
- wet asphalt: wet tarmac
- mossy stone: stone covered in moss
- cracked plaster: plaster with cracks
- polished marble: smooth, shiny marble
- worn leather: leather marked by use
- silk fabric: smooth, shiny silk
- translucent paper wall: paper partition that lets light through
- lacquered wood: varnished wood
- straw and thatch: dry stalks, thatched roofs
- frosted glass: glass that blurs what is behind it
- ice material: ice with bubbles and cracks
- wax and candle material: soft, slightly see-through wax
- gold leaf: thin layer of gold
- damascus blade pattern: wavy blade pattern
- carbon fiber: woven carbon
- car headlight glass: headlight lens
- mud with footprints: mud with tracks
- snow sparkle: snow that glitters

## Useful shaders
- height-based blending: soil fills the hollows
- world-aligned dust: dust on upward-facing surfaces
- wetness parameter: one setting to make everything wet
- damage mask reveal: damage that appears
- dithered fade: object that fades in front of the camera
- x-ray silhouette: character visible behind a wall
- hit flash parameter: flash adjustable per material
- curved world shader: bent world
- fake interior glow: glow behind the windows
- cheap fake fur: lightweight fur
- per-instance color variation: different tint per copy
- render texture trails: tracks in snow or sand
- shader complexity view: see the expensive areas
- texture sample budget: limited number of textures

## More camera
- fixed cinematic camera: imposed shot
- side-scroller camera: side view
- top-down camera: view from above
- first-person head bob: head that moves while walking
- camera occlusion fade: walls made transparent
- target group framing: frame several characters
- kill cam: slow motion on the elimination
- whip pan: very fast pivot
- push-in shot: slow move toward the face
- low angle hero shot: shot from below
- Dutch angle: tilted camera
- establishing shot: wide shot of the place
- match cut: two shots that echo each other
- camera sensitivity curve: adjustable camera speed

## More optimization
- CPU frame time breakdown: time per system
- triangle budget per scene: maximum triangles on screen
- material count reduction: fewer materials
- shadow distance limit: shadows cut off far away
- static batching: fixed set grouped together
- animation culling: off-screen characters not animated
- physics sleep: motionless objects put to sleep
- texture max size: size limit per type
- audio memory budget: memory used by sounds
- startup time budget: launch time
- thermal throttling test: long test on mobile
- device tier testing: low-end, mid-range and high-end machines
- before and after capture: measure before and after every change
- performance regression check: check that nothing got slower

## Equivalents by software

| Need | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Indirect light | Adaptive Probe Volumes, lightmaps, SSGI depending on the pipeline | Lumen | Cycles | automatic |
| Reflections | Reflection Probe, SSR | Lumen Reflections | Cycles | EnvironmentSpecularScale |
| Fog | Fog, volumetric in HDRP | Exponential Height Fog | Principled Volume | Atmosphere |
| Material | Lit, Shader Graph | Material, Material Instance | Principled BSDF | SurfaceAppearance, MaterialVariant |
| Final image | Volume Profile | Post Process Volume | Compositor | Lighting effects |
| Level of detail | LOD Group | Nanite or LOD | Decimate modifier | RenderFidelity, SLIM |
| Many copies | GPU Resident Drawer | Instanced Static Mesh | instances | same MeshId reused |
| Camera | Cinemachine | Spring Arm, Sequencer | camera | CurrentCamera by script |
| Measurement | Profiler, Frame Debugger | Unreal Insights | scene statistics | MicroProfiler |
