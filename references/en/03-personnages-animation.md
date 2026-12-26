# 03 · Characters and animation

## Creating the character
- character turnaround sheet: front, side, back, to give to the 3D AI
- concept to 3D pipeline: image, model, retopology, UV, rig, animation
- T-pose / A-pose: neutral pose, A-pose is better for the shoulders
- head-to-body ratio: 7.5 heads realistic, 5 stylized, 2 to 3 chibi
- base mesh: reusable starting body
- digital sculpting: high-definition sculpting
- retopology: clean mesh for animation
- animation-ready edge loops: loops at elbows, knees, mouth
- quad-dominant topology: mesh made mostly of quads
- polygon budget: number of triangles allowed
- UV unwrapping: unfolding for the textures
- UDIM tiles: several high-definition textures
- image-to-3D generation: model made from an image
- modular character system: interchangeable head, torso, legs
- character customization: sliders, colors, outfits
- body morph sliders: fat, thin, muscular
- skin tone presets: realistic skin tones
- skin pore detail: pores and fine lines
- cavity map: hollows in the skin, less shiny
- eye shader with parallax iris: eye with depth
- tearline and eye wetness: moist, living eye
- teeth and tongue mesh: inner mouth for talking
- strand hair: hair strand by strand, beautiful and expensive
- hair cards: hair in strips, the game standard
- shell fur: fur in layers
- peach fuzz: facial fuzz
- layered outfit system: layered clothes
- body masking: hide the skin under the clothes
- cloth simulation: physical fabric
- cape and skirt bones: simple bones for capes and skirts
- battle damage variants: damaged outfit
- equipment sockets: attachment points for weapons
- faction color coding: one color per team
- creature anatomy: believable monster anatomy
- hard-surface armor: armor and mechanical parts
- VRM avatar: portable anime avatar format

## Rig
- rigged character: character with a skeleton
- skeletal animation: animation driven by bones
- skin weights painting: influence of each bone
- humanoid skeleton mapping: matching to a standard skeleton
- control rig: animation handles
- full body IK: the whole body adapts to a target
- inverse kinematics: the hand or foot aims at a point
- forward kinematics: rotation bone by bone
- FK/IK switch: switch from one to the other
- pole vector: direction of the elbow or knee
- twist bones: avoids the candy-wrapper forearm
- corrective blend shapes: fixes bent shoulders and elbows
- morph targets: face or body deformations
- ARKit 52 blendshapes: the standard for expressions
- facial rig: face controls
- jiggle bones: bounce of soft parts
- spring bones: flexible hair and accessories
- auto-rigging: skeleton placed automatically
- dual quaternion skinning: twists without losing volume
- root bone: bone on the ground, carries the movement
- ragdoll physics asset: limp body on death

## Animation principles
- squash and stretch: flattening and stretching
- anticipation pose: wind-up before the action
- follow-through: movement continues after the stop
- overlapping action: parts move out of step
- secondary motion: hair, cape, bag that follow
- easing styles: speeding up and slowing down (in, out, back, elastic)
- arcs of motion: curved paths
- strong key poses: clear, extreme poses
- weight shift: transfer of weight
- timing and spacing: duration and spacing of the frames
- moving hold: still but alive
- staging: action readable from the camera
- exaggeration: push the movement
- animation curves polish: cleaning up the curves

## In-game animation
- animation state machine: idle, walk, run, jump
- blend space / blend tree: blend by speed and direction
- animation layers: shoot while running
- additive animation: adds breathing or recoil
- upper body mask: arms separate from the legs
- root motion: the animation moves the character
- in-place locomotion: the code moves the character
- motion matching: picks the best pose from a database
- motion warping: adjusts the attack to the target's distance
- stride warping: step length follows speed
- orientation warping: legs turned toward the direction
- foot IK placement: feet placed on slopes
- foot sliding fix: removes skating
- foot locking: foot fixed while it bears weight
- turn-in-place: pivot on the spot
- start / stop / pivot transitions: natural starts and stops
- lean into turns: leaning into corners
- hand IK on weapon: hand stuck to the weapon
- look-at / head tracking: the head follows a target
- aim offset: the torso aims up and down
- animation retargeting: reuse on another skeleton
- motion capture: movement of a real actor
- markerless mocap: capture from a video
- text-to-motion: animation from a sentence
- mocap cleanup: fix capture noise
- animation notifies: event at an exact frame (sound, damage)
- idle breaks: small waiting animations
- breathing idle: idle breathing
- inertialization blending: very fluid transition
- procedural animation: movement computed live
- procedural recoil: weapon recoil by code
- weapon sway: the weapon moves with the camera
- active ragdoll: physical body that keeps its balance
- hit reaction blending: physical reaction blended with the animation
- vault and mantle: get over and climb
- ledge grab: hang on to the edge
- synchronized takedown: two-character animation (execution)
- lip sync: lips matched to the voice
- procedural blinking: natural blinks
- eye saccades: tiny eye movements
- vertex animation textures (VAT): animation in a texture, huge crowds
- crowd simulation: crowd that moves around
- animation compression: lighter clips
- animation update rate LOD: fewer frames per second far away

## Concept and story
- character brief: character sheet (role, age, story)
- personality archetype: character type (hero, brute, trickster)
- want, need and flaw: desire, real need, defect
- expression sheet: sheet of emotions
- pose sheet: sheet of poses
- height line-up: characters side by side, to compare sizes
- callout sheet: close-ups of the details
- signature prop: object that identifies them
- 60-30-10 color ratio: proportions of the 3 colors
- costume storytelling: the outfit tells their life
- asymmetrical design: two different sides
- class readability: their role shows right away
- visual character arc: their look changes with the story
- rival contrast design: the rival is their visual opposite
- cast lineup readability: every character is easy to tell apart
- faction uniform variations: same uniform, different details
- NPC variation generator: NPCs that all differ slightly
- visual gear progression: gear shows the level

## Face and skin
- facial asymmetry: an imperfect face, so a believable one
- wrinkle maps: wrinkles that follow the expression
- skin redness accents: redness, dark circles
- freckles and scars mask: spots and scars
- makeup layers: face makeup
- brow, lash and beard grooms: eyebrows, lashes, beard
- eye occlusion mesh: soft shadow around the eye
- limbal ring: dark ring of the iris
- blood flow map: the skin changes tint
- sweat and wet skin mask: sweat, wet skin
- dirt and blood accumulation: dirt that builds up
- face preset blending: blend several faces
- parametric body proportions: body set by measurements
- face region handles: move nose, eyes, mouth
- localized face sculpting: fine touch-up of one area
- custom mesh to character: start from your own head model
- teeth variation: different teeth
- clay material view: clay view to judge the shapes
- age progression: growing older
- beard and hair growth: hair that grows

## Hair and clothes
- hair clumping: strands grouped together
- flyaway hairs: stray hairs
- root-to-tip hair gradient: darker roots
- hairline blending: natural hairline
- ponytail and braid physics: ponytails and braids that move
- fabric weave detail: weave of the fabric
- baked cloth folds: sculpted folds
- seams and stitching: seams of the garment
- garment thickness: real thickness
- straps and buckles: straps and buckles that hold the gear
- clothing cage mesh: envelope that fits the garment to the body
- rigid accessory attachment points: fixed points for a hat or bag
- accessory fitting test: try the accessory on several bodies
- reorderable outfit layers: jacket over or under
- garment compression: the strap presses into the fabric
- body-following garments: the garment follows the body shape
- garment tint zones: one color per area
- modesty layer: under-layer that is always there
- clothing simulation LOD: simplified fabric far away

## Character editor
- body type selection: choice of body
- dye system: dye the outfits
- transmog system: keep the stats, change the look
- tattoo placement: tattoos you can place
- prosthetics and scars options: prosthetics, scars
- voice selection: choice of voice
- randomize button: random character
- creator camera framing: zoom on the part being edited
- shareable character code: share your character
- body part toggles: show or hide a part
- creator undo and redo: undo, redo
- appearance presets: saved looks

## Personality and acting
- personality walk cycle: unique way of walking
- combat stance: fighting guard
- signature idle: idle unique to the character
- micro-expressions: small facial reactions
- gaze behavior: where and when they look
- emotion states: mood changes their gestures
- emotion intensity blending: from annoyance to rage
- injured locomotion: limps when wounded
- fatigue breathing: out of breath
- FACS action units: facial muscles, one by one
- viseme mapping: one mouth shape per sound
- eyelid follow: the eyelid follows the eye
- pupil dilation: pupil that reacts
- head-eye coordination: the eyes move before the head
- tongue animation: tongue visible while talking

## Interactions
- draw and sheathe animation: draw, put away the weapon
- sit, lean and rest poses: sit down, lean back
- object pickup alignment: the hand really touches the object
- carrying states: carry light, heavy, two-handed
- paired interaction alignment: well-aligned handshake
- NPC greeting reaction: the NPC notices you
- personal space behavior: they step back if you crowd them

## 3D cartoon and anime
- swappable face textures: drawn faces that swap
- mouth flipbook: mouths as images
- mitten hands: simplified hands
- eyebrows visible through hair: eyebrows drawn over the fringe
- view-dependent face shape: face corrected by angle
- squashable rig: skeleton that squashes and stretches

## Creatures and robots
- quadruped rig: four-legged skeleton
- creature gait cycle: walk, trot, gallop
- horizontal spine setup: horizontal spine
- independent shoulder blades: free shoulder blades
- three-bone IK leg: leg with 3 bones
- multi-leg procedural IK: spider legs on the ground
- digitigrade legs: wolf-like legs
- FK/IK neck switch: neck that is free or aims
- wing rig: skeleton for wings
- wing folding pose: folded wings that do not go through the body
- wing finger chains: fingers inside the wing
- tail dynamics: flexible tail
- FK/IK tail controls: tail animated both ways
- jaw and bite rig: jaw skeleton
- tentacle spline rig: flexible tentacles
- slime deformation: slimy body
- feather system: feathers in layers
- scale and fur patterns: scale and coat patterns
- bioluminescent markings: glowing marks
- exoskeleton plates: shell
- exposed weak points: visible weak points
- mutation stages: steps of the mutation
- piston and hydraulic constraints: robot pistons
- size comparison reference: scale next to the player
- real animal video reference: copy a real animal
- animal weight and timing: believable weight and rhythm

## Technique and quality control
- bake cage: clean detail transfer
- material ID map: material zones
- texture sets: number of textures per character
- shared skeleton: one skeleton for several characters
- reference mannequin: standard body used to fit everything
- bone naming convention: standard bone names
- automatic skinning transfer: copy bone weights onto a garment
- bone influence limit: 4 bones max per point, lighter
- muscle simulation: muscles that bulge
- skin sliding: the skin slides over the bones
- foot roll rig: foot that rolls
- finger pose library: ready-made finger poses
- weapon grip poses: one grip per weapon
- hair LOD swap: simplified hair far away
- character mesh merging: merged pieces, lighter
- range of motion test: bend the whole body to see the flaws
- clipping check: clothes that go through each other
- gameplay distance check: look at it from game distance
- turntable review: look at it all around, 360°
- uncanny valley check: is the face unsettling or not

## AI 3D generation
- multi-view reference input: front, side and back
- plain background reference: image on a plain background
- separate part generation: weapon and accessories separately
- AI mesh cleanup: repair the generated model
- baked lighting removal: remove painted-in shadows

## Equivalents by software

| Need | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Skeleton | Humanoid Avatar | Skeleton asset | Armature | R15 |
| Bind the skin | do it in Blender | Bind Skin | Automatic Weights | Automatic Skinning Transfer |
| Hand or foot on a target | Two Bone IK Constraint | Two Bone IK node | Inverse Kinematics constraint | IKControl |
| Attach a weapon | Multi-Parent Constraint | Skeletal Mesh Socket | Child Of constraint | Attachment |
| Reuse an animation | Humanoid Retargeting | IK Retargeter | Copy Rotation constraint | R15 bone names |
| Limp body | Ragdoll Wizard | Physics Asset | Rigid Body constraints | physics constraints |
| Face | BlendShapes | Morph Targets | Shape Keys | FaceControls |

With Blender MCP, Claude uses the Blender column through Python scripts.
