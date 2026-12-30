# 01 · Visual styles and moods

Pick ONE main style, then 1 or 2 moods at most. Mixing "photorealistic" and "cel shading" gives a muddled result.

## Realism
- photorealistic rendering: close to a photograph, frames everything that follows
- physically based lighting units: light in lux, lumens and candelas, consistent intensities
- photogrammetry assets: models scanned from real photos
- scanned surface library: materials measured in the real world
- real-world scale: 1 unit = 1 meter, avoids the scale-model effect
- surface imperfections: scratches, fingerprints, dust; breaks the plastic look
- micro detail normals: fine grain visible up close
- edge wear: wear along the edges
- filmic look: cinema-style contrast and highlights
- physical camera: focal length, aperture and ISO like a real camera
- natural color palette: muted colors taken from reality
- lens imperfections: small lens flaws, use sparingly
- grounded art direction: believable design, nothing exaggerated

## Semi-realism
- semi-realistic proportions: correct anatomy, slightly idealized
- stylized PBR: physical materials with simplified shapes and colors
- simplified detail density: fewer details, better placed
- painterly textures: textures with visible brush strokes
- hand-painted albedo: shadows and highlights painted into the color
- exaggerated silhouettes: pushed shapes, read instantly
- controlled roughness range: limited shininess for a soft look
- hero prop detailing: detail goes on the objects that matter
- soft gradient shading: soft gradients instead of hard contrast
- chunky bevels: wide edges that catch the light

## Cartoon and stylized
- cel shading: shading in crisp flat areas
- toon ramp texture: gradient that controls the shadow steps
- two-tone shading: one light color, one shadow color
- inverted hull outline: outline made from a flipped shell, good on smooth shapes
- post-process edge detection outline: outline computed on screen (depth + normals)
- variable line weight: thicker or thinner line depending on the spot
- shape language: round = friendly, square = solid, triangle = danger
- flat color blocking: large flat areas of color
- saturated color palette: vivid colors
- stylized specular highlight: drawn highlight with a crisp edge
- smear frames: stretched images for fast movements
- rubber hose limbs: bendy limbs in 1930s style
- bouncy proportions: big heads and hands, compact body
- halftone shading: comic-style dot shadows
- comic onomatopoeia: "BAM!" shown on impact
- clay render look: modeling clay look
- toy-like materials: shiny plastic or vinyl, toy world

## Anime
- anime key visual lighting: poster lighting, strong and dramatic
- SDF face shadow map: clean, controlled face shadow
- anisotropic hair ring: ring of light in the hair
- MatCap shading: lighting painted into a sphere, cheap
- edited face normals: normals adjusted to avoid dirty shadows
- speed lines: lines that show speed
- sakuga burst: short, highly polished animation sequence
- limited animation on twos: one pose every 2 frames
- genga-style impact frame: very high-contrast still frame on the hit
- eye highlight layers: layered highlights in the eyes
- cinematic ultimate cut-in: close-up of the character during the ultimate

## 2D and pixel art
- pixel-perfect camera: aligned pixels, no shimmering
- limited color palette: 8 to 32 colors, strong consistency
- dithering: pixel pattern that fakes a gradient
- sprite sheet animation: animation frames on one sheet
- sub-pixel animation: movement created by changing colors
- hue shifting: cool shadows, warm lights
- selective outlining: outline colored according to the light
- autotiling: tiles connect by themselves
- nine-slice sprites: stretchable interface frames
- normal-mapped sprites: 2D sprites that react to light
- parallax layers: layers that scroll at different speeds
- parallax scroll factor: speed of each layer relative to the camera, tuned by eye (sky 0.1; mountains 0.3; trees 0.6; ground 1; foreground leaves 1.3)
- infinite background loop: seamless image repeated, each copy that leaves the screen moves back in front
- perspective camera parallax: layers placed at different depths, the camera creates the effect by itself; also works in 3D
- HD-2D: pixel sprites in a 3D set with modern effects
- cutout animation: 2D character made of jointed pieces
- frame-by-frame animation: every frame drawn
- vector art style: crisp shapes at any size
- palette swap: recolor a sprite by changing its palette
- CRT shader: old tube screen, scanlines and curvature
- Mode 7 perspective: tilted 2D floor, SNES style

## Low poly, voxel and retro 3D
- low-poly flat shading: visible facets, no smoothing
- vertex color shading: color stored in the vertices, no texture
- gradient atlas texturing: one small gradient texture for the whole game
- voxel art: world made of cubes
- greedy meshing: merges voxel faces, big performance gain
- PS1 vertex jitter: vertices that shake
- affine texture warping: warped textures, PS1 style
- low-resolution render target: rendered small, then enlarged
- point-filtered textures: pixelated, unsmoothed textures
- pre-rendered backgrounds: sets made of still images
- diorama composition: small isolated scene, like a scale model
- papercraft look: folded paper world

## Moods
- dark gritty mood: dirty, rusty, desaturated
- cozy atmosphere: warm light, round shapes, slow pace
- dreamlike surrealism: impossible spaces, dream logic
- liminal space: empty, familiar places that feel uneasy
- analog horror: VHS, damaged tapes, unstable signal
- found footage camera: handheld camcorder, shaky image, date and battery on screen
- field guide pages: notebook found in the game, sketches of the creature and handwritten notes
- survival rules signage: signs with strange rules, scary without showing the danger
- satellite map mystery: map seen from the sky with an abnormal detail to spot
- cosmic horror scale: gigantic scale, humans are tiny
- folk horror: rituals, countryside, wood and straw
- body horror: distorted anatomy
- gothic architecture: pointed arches, stained glass, verticality
- brutalist megastructures: massive concrete, crushing scale
- cyberpunk neon city: neon, rain, ads, wet ground
- synthwave palette: magenta, cyan, sunset, grid
- steampunk machinery: brass, steam, gears
- post-apocalyptic overgrowth: ruins taken back by vegetation
- high fantasy vista: grand panoramas, visible magic
- dark fantasy decay: dying kingdom, ash and ruin
- noir lighting: black and white, blinds, smoke
- wuxia elegance: flowing fabric, mist, aerial combat
- retro-futurism: the future as imagined in the past
- Frutiger Aero: glass, water, blue sky, the 2000s
- solarpunk greenery: green, optimistic city
- western dust haze: dust, low sun, ochre tones
- frozen wasteland: white, blue, wind, low visibility
- underwater ambience: filtered light, floating particles
- space opera scale: giant ships, nebulae

## Art direction and composition
- art bible: document that sets the style, create it first
- style guide constraints: rules with numbers (colors, sizes, density)
- silhouette readability: recognizable as a black shadow
- focal point: one spot that draws the eye
- rule of thirds: subject placed on the thirds
- leading lines: lines in the set that guide the eye
- value structure: light and dark organized before color
- complementary color scheme: opposite colors, strong contrast
- color script: how colors evolve with the story
- visual hierarchy: what matters is seen first
- foreground framing: a nearby element that frames the scene
- negative space: empty space that lets the image breathe
- big-medium-small detail: balance of large, medium and small shapes
- environmental storytelling: the set tells a story without text
- set dressing: placing props to bring a place to life

## Painting and drawing techniques
- world-space gradient: one gradient shared by the whole set
- top-down light gradient: light at the top, dark at the bottom
- curvature highlight edges: lightened edges
- tinted ambient occlusion: bluish shadows instead of black ones
- brush stroke normal map: light broken into brush strokes
- watercolor bleed edges: watercolor edges
- ink wash rendering: diluted ink, sumi-e style
- cross-hatching shader: hatched shadows
- paper grain overlay: paper grain
- pastel color scheme: soft colors
- gouache flat shapes: matte flat areas
- impasto texture: thick paint
- oil paint anisotropic smear: streaks of oil paint
- line boil: a line that wobbles
- mixed frame rate animation: choppy character, smooth background
- stylized cloud cards: clouds painted on flat planes
- fluffy foliage spheres: foliage in soft balls
- graphic shadow shapes: drawn, crisp shadows
- colored outlines: tinted outlines

## Specific styles to ask for
- Ukiyo-e print style: Japanese print
- woodcut style: wood engraving
- stained glass style: stained glass window
- pop art style: bold colors, dots
- art deco style: golden lines, geometry
- art nouveau style: plant-like curves
- Bauhaus geometry: simple shapes, primary colors
- children's book illustration: picture book for children
- graphic novel noir: deep black and one color
- monochrome plus accent color: a single strong color
- infographic flat style: flat icons and shapes
- felt and yarn look: felt and wool
- origami style: crisp folded paper
- plastic brick world: world made of bricks
- miniature tilt-shift look: scale-model effect
- claymation frame stepping: choppy modeling clay
- wireframe hologram style: glowing lines
- one-bit graphics: only two colors
- ASCII rendering: image made of characters
- 16-bit JRPG palette: colors of that era
- early 3D console look: low-res textures, fog
- VHS overlay: video tape
- thermal vision look: heat vision
- night vision look: green and grainy

## More moods
- feudal Japan twilight: dusk, lanterns, mist
- cherry blossom spring: petals, pink and green
- autumn melancholy: russet leaves, low sun
- blood moon night: red night
- stormy coastline: waves, wind, gray
- haunted forest: black trunks, low mist
- tropical paradise: turquoise, strong sun
- rainy city night: reflections and umbrellas
- abandoned amusement park: rusty rides
- Victorian gaslight: gas lamps, fog, bricks
- cold war bunker: concrete, warning lights, cables
- alien ecosystem: unknown plants and light
- heavenly realm: gold, clouds, columns
- hellscape: fire, rock, red sky
- candlelit interior: candles, living shadows

## Style consistency
- mood board: reference images gathered together
- style frame: one image that shows the final look
- north star image: the single reference to aim for
- style do and don't list: what we want, what we refuse
- master material set: a few materials for the whole game
- consistent edge language: the same edges everywhere
- saturation budget: vivid colors kept for what matters
- palette swatch file: exact colors as hex codes
- squint test: squint to judge the image
- grayscale test: check in black and white
- side-by-side reference check: compare with the reference
- UI and world style match: interface that suits the game

## Equivalents by software

| Style | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Realistic | HDRP, or well-tuned URP | Lumen, Nanite | Cycles | SurfaceAppearance, Realistic lighting |
| Cartoon | Unity Toon Shader, Shader Graph | Toon Shader BSDF (experimental) or post-process | Shader to RGB, Line Art | plain colors, Highlight |
| Outlines | flipped shell or fullscreen | Post Process Material | Line Art, Freestyle | Highlight |
| Pixel art | 2D URP, pixel perfect | Paper 2D | low-resolution render | images in ImageLabel |
| Low poly | simple material, one palette | Nanite not needed | flat shading | plain-color MeshPart |
| Painting | painted textures, custom Kuwahara | post-process | Texture Paint | painted textures |
