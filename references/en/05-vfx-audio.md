# 05 · Visual effects and audio

## Particle basics
- particle system: particle emitter
- GPU particles: hundreds of thousands on the GPU
- particle effects layering: flash + sparks + smoke + debris
- billboard sprites: images facing the camera
- mesh particles: 3D particles
- ribbon trails: ribbons that follow an object
- flipbook texture: smoke or fire as a series of images
- motion vector flipbook: smoother flipbook
- soft particles: no hard cut at the ground
- curl noise turbulence: natural swirls
- vector field: force field for particles
- particle collision: bounce off the ground
- sub-emitters: one particle creates others
- particle lights: particles that give off light
- burst emission: all at once
- color over lifetime: color according to age
- size over lifetime curve: size according to age
- inherited velocity: keeps the emitter's speed
- prewarm: effect already running when it appears
- additive blending: light that adds up
- premultiplied alpha blending: fire and smoke in the same effect
- VFX timing (anticipation, climax, dissipation): the 3 beats of an effect
- VFX value readability: readable in black and white
- effect scalability tiers: light version far away

## Impacts and combat
- slash trails: sword arc
- mesh-based slash arc: modeled arc, controlled shape
- blade impact: effect where the blade makes contact
- hit sparks: sparks from the hit
- hit flash: the target turns white for an instant
- impact frames: 1 to 3 very high-contrast frames
- shockwave ring: circular wave
- screen-space distortion: distortion of the air
- radial blur burst: blur from the center
- landing dust: dust on landing
- footstep dust: dust from steps
- flying straw: straw flying off the dummy
- debris chunks: flying pieces
- surface-based impacts: different effect on wood, metal, flesh
- impact decals: mark left behind
- muzzle flash: flame from the shot
- tracer rounds: visible bullets
- blood splatter: splashes of blood
- ground crack decal: cracked ground
- afterimage: ghost image of a dash
- weapon glow buildup: weapon that charges up

## Magic and energy
- dissolve shader: eaten-away disappearance
- alpha erosion: appear or disappear by threshold
- energy shield Fresnel: shield visible at the edges
- shield hit ripple: wave where it was hit
- hologram shader: lines and flicker
- force field intersection glow: glow where it meets the ground
- magic circle: circle on the ground
- lightning arc: zigzag lightning
- beam effect: continuous ray
- portal shader: swirling portal
- charge-up particles: particles sucked in
- aura effect: energy around the body
- teleport effect: vanishing here, appearing there
- heat haze: hot air
- area-of-effect indicator: zone on the ground before the attack
- trails: streaks behind objects or hands

## Fire, water and destruction
- layered explosion: flash, fireball, smoke, debris, wave
- volumetric smoke: smoke with volume
- fire flipbook: animated fire
- embers: glowing embers
- rain splashes: drops on the ground
- screen water droplets: drops on the camera
- waterfall mist: waterfall mist
- splash crown: spray of water
- building collapse simulation: collapsing building
- glass shatter: broken glass
- dust motes: dust in the light
- falling leaves: falling foliage
- fireflies: small glowing insects
- snowfall layers: snow at several depths

## Sounds
- sword sounds: whistle, draw, clash
- impact sounds: sound depends on material and force
- layered sound design: attack + body + tail
- whoosh sweetener: air movement before the hit
- sub-bass impact: low end that adds weight
- randomized pitch variation: ±5 to 10%, avoids repetition
- round-robin samples: several versions of a sound
- footstep surface switching: steps match the ground
- Foley: recorded noises of clothes and objects
- UI sound palette: consistent interface sounds
- procedural audio synthesis: sounds generated without files
- sound cue readability: recognize the attack by ear
- silence before impact: short gap before the hit
- engine RPM crossfade: engine blended by revs

## Mixing and space
- 3D spatial audio: sound placed in space
- HRTF binaural audio: depth on headphones
- distance attenuation curve: volume by distance
- reverb zones: echo that depends on the place
- convolution reverb: echo of a real place
- audio occlusion: sound muffled by a wall
- audio obstruction: partial obstacle
- Doppler effect: pitch changes with speed
- audio mixer buses: music, effects and voice groups
- sidechain ducking: music drops under the voice
- mixer snapshots: pause, underwater, combat
- low-pass filter on low health: muffled sound when close to dying
- voice limiting: maximum number of sounds
- loudness normalization (LUFS): even volume
- high dynamic range audio: loud sounds mask quiet ones
- real-time parameter control (RTPC): the game drives the sound

## Music and ambience
- adaptive music: music that follows the action
- vertical layering: add layers of instruments
- horizontal resequencing: switch sections
- stinger: short phrase on an event
- beat-synced transitions: change on the beat
- leitmotif: a character's theme
- ambient soundscape: background sound of a place
- random ambient one-shots: bird, creak
- tension drone: unsettling sustained sound
- boss phase music: one piece of music per phase
- voice barks: short NPC lines

## Effect techniques
- progression mask: gray image that sets the order of appearance
- RGB packed masks: 3 masks in one texture
- half-resolution translucency: smoke computed at half size, faster
- beam start and end points: ray between two points
- seamless flipbook loop: loop without a break
- six-way lighting smoke: smoke lit well from every side
- mesh emission shape: particles that leave from a model
- stretched velocity particles: particles stretched by speed
- particle attractor: particle magnet
- particle kill zone: zone that erases them
- event-driven spawning: triggered by an action
- simulation baked to flipbook: simulation turned into images
- fake volumetric cone: fake lamp beam, lightweight
- sort order control: what goes in front
- vertex color fade: faded edges

## Combat and player effects
- elemental VFX language: one style per element
- cut line reveal: visible cutting line
- sliced mesh effect: object cut in two
- sword unsheathe glint: gleam when drawing the sword
- blood on blade: blood on the blade
- charged slash wave: wave from the sword
- perfect parry flash: parry flash
- critical hit star: critical star
- enemy eye glow warning: glowing eye before the attack
- death dissolve: disappearing on death
- heal effect: healing
- buff and debuff visuals: visible bonuses and penalties
- level-up burst: gaining a level
- low health vignette: red edges when health is low
- stun stars: dazed
- poison bubbles: poisoned
- freeze crystals: frozen
- burning character effect: character on fire
- electric shock arcs: electric discharge
- summon effect: calling a creature
- rarity color beam: beam for rare loot
- pickup magnet trail: item pulled in
- jump dust ring: ring of dust on a jump
- dash speed streaks: speed lines
- wall slide sparks: friction on the wall
- water footstep ripples: steps in water

## World effects
- torch fire: burning torch
- candle flame: small candle flame
- chimney smoke: smoke from a chimney
- steam vents: jets of steam
- sandstorm: storm of sand
- tornado funnel: spinning column of wind
- ash fall: rain of ash
- ground mist: mist on the ground
- lava flow: flowing lava
- meteor impact: meteor that crashes
- pollen and spores: floating pollen and spores
- insect swarm: cloud of insects
- bird flock effect: birds in flight
- flickering neon sparks: broken neon
- muzzle smoke: smoke after the shot
- bullet water splash: bullet hitting water
- fireworks: exploding rockets in the sky
- confetti burst: bits of colored paper
- toon smoke puffs: cartoon smoke
- hand-drawn 2D effects: effects drawn frame by frame

## Creating sounds
- transient, body and tail: attack, body and end of a sound
- bass, mid and high layers: low, mid and high layers
- granular synthesis: sound cut into grains
- reversed riser: reversed build-up
- impact boom: big low boom
- drone and texture bed: continuous background
- blade ring tail: blade resonance
- wood and straw hits: blows on wood and straw
- metal scrape: scraped metal
- weapon foley: handling a weapon
- armor clink by speed: armor noise follows speed
- cloth movement sounds: fabric noises
- breath and effort sounds: breath and exertion
- hit and hurt vocals: cries of pain
- death cry: cry on death
- creature vocal layering: blended monster cries
- UI confirm and cancel sounds: confirm, cancel
- error sound: something went wrong
- reward jingle: reward sound
- low stamina breathing: audible breathlessness
- heartbeat layer: beating heart
- tinnitus after explosion: ringing after an explosion
- text to speech voice: synthetic voice

## Sound processing
- equalizer: adjusts lows, mids, highs
- compressor: more even volume
- limiter: capped volume
- bit crusher: degraded, retro sound
- pitch shifter: changes the pitch
- echo delay: repeated sound
- chorus: thickened sound
- tremolo: volume that wavers
- air absorption: highs lost over distance
- sound concurrency: limits identical sounds at the same time
- sound priority: important sounds first
- one-shot vs loop: single or looping sound
- seamless audio loop: sound loop without a break
- dry and wet mix: amount of the effect
- send and return: effect shared by several sounds
- early reflections: first echoes in a room
- indoor and outdoor transition: going from inside to outside
- underwater audio filter: sound under water
- slow motion audio pitch: lower sound in slow motion
- listener position: where the ear is
- 2D and 3D sound blend: flat or placed sound
- envelope follower: the volume of one sound drives an effect
- sample-accurate scheduling: sounds timed very precisely
- audio compression format: size of sound files
- subtitles for sounds: important sounds written on screen

## Interactive music
- exploration and combat states: calm or combat music
- combat intensity parameter: intensity follows danger
- music transition segment: passage between two pieces
- loop points: start and end of the loop
- intro and loop structure: intro, then loop
- victory sting: short victory music
- silence as tension: unsettling silence
- diegetic music: music played inside the world
- instrument per faction: one instrument per side
- dynamic percussion layer: percussion added in combat
- key and tempo matching: same key and same tempo

## Equivalents by software

| Need | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Particles | VFX Graph or Shuriken | Niagara | preview only, export as a flipbook | ParticleEmitter |
| Weapon trail | Trail Renderer | Niagara Ribbon Renderer | modeled arc | Trail |
| Ray, lightning | Line Renderer or VFX Graph | Niagara (beam) | model | Beam |
| Realistic smoke and fire | flipbook | Niagara Fluids or flipbook | Mantaflow, then flipbook | FlipbookLayout |
| Breaking an object | prepared pieces | Chaos Destruction | precomputed fracture | prepared pieces |
| Fullscreen effect | Fullscreen Shader Graph | Post Process Material | Compositor (render only) | Lighting effects |
| Play a sound | AudioSource | MetaSound or Sound Cue | not applicable | AudioPlayer |
| Sound placed in 3D | Spatial Blend | Sound Attenuation | not applicable | AudioEmitter + AudioListener |
| Mixing | Audio Mixer | Sound Submix | not applicable | Wire + Audio effects |
| Vibration | Gamepad.SetMotorSpeeds | Force Feedback Effect | not applicable | HapticEffect |

Blender and Blender MCP make the effect images and models. Particles and sound are done in the engine: do not export Blender particles as they are.
