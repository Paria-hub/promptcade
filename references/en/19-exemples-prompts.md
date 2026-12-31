# 19 · Complete prompt examples

Templates to adapt, written from the lexicon. **They have not been tested yet**: never say that they have already worked. Prompts confirmed by the user go into the project memory (file 20) and take priority over these templates.
Read only the example you need. Replace what is in brackets. The values are starting points.

## Light: touching up a hit (all engines)
```
In [combat file], add a 60 ms white hit flash on the enemy when the sword connects. Change nothing else.
```

## Medium: landing (all engines)
```
When the player drops from more than 1 m: small knee bend on landing, landing dust under the feet and a dull thud. The higher the fall, the stronger the effect. The player keeps control. Put the settings at the top of the script.
```

## Strong: sword blow (Unity)
```
GOAL: every sword blow must feel heavy and precise.
CONTEXT: Unity [version], [URP or HDRP]. The player and the enemy exist in [scene]. Only change [allowed scripts].
TECHNIQUE:
- Swept collision detection: Physics.SphereCast along the blade, active only during the active frames, with an Animation Event.
- Hit stop: 70 ms, by slowing the Animator of both characters, not the whole game.
- Trauma-based camera shake: Cinemachine Impulse, 0.15 s, fading out, strength adjustable from 0 to 100% in the options.
- Slash trail: 0.12 s Trail Renderer, during the attack only.
- Hit sparks: 12 particles oriented along the impact normal, with object pooling.
- Hit reaction: direction depends on the direction of the blow.
- Layered sound design: whoosh, clash, resonance, random pitch of ±7%.
- Input buffering: 120 ms to chain attacks.
CONSTRAINTS: 60 frames per second with 10 enemies, settings grouped in a ScriptableObject. Free tools and assets only, licenses checked.
Check the package versions before coding. Run the scene, look at a screenshot at the moment of impact, fix.
DONE WHEN: a blow hits only once per attack; the 4 responses happen together; no blow passes through at high speed; at 0% shake, the camera stays still and the impact stays readable; no error in the console.
```

## Strong: sword combat (Roblox)
```
GOAL: responsive sword combat that is fair for every player.
CONTEXT: Roblox Studio, online game. ModuleScript architecture.
TECHNIQUE:
- The client plays the animation, the sound and the trail (Trail) right away.
- RemoteEvent validation: the server checks distance, delay between blows and health before dealing damage.
- WorldRoot:GetPartBoundsInBox in front of the player, during the active frames, through GetMarkerReachedSignal.
- Visual hit stop: AnimationTrack:AdjustSpeed(0) for 60 ms, then back to normal speed, on the client side.
- UnreliableRemoteEvent to show the sparks to the other players.
- ParticleEmitter:Emit(12) at the point of contact.
- 0.15 s camera shake, adjustable in the options.
CONSTRAINTS: playable with touch, gamepad and keyboard. Free tools and assets only, licenses checked.
Test with a local server and two players, then fix.
DONE WHEN: a modified client cannot deal damage from a distance; two players see the same result; it works on the phone emulator.
```

## Strong: explosion (Unreal)
```
GOAL: a powerful, readable explosion in 3 beats.
CONTEXT: Unreal [version], Niagara system in [folder].
TECHNIQUE:
- VFX timing: 0.05 s flash, 0.4 s fireball, 3 s smoke.
- Shockwave ring with screen-space distortion, 0.3 s.
- Flipbook texture for the fire and smoke, embers as GPU particles.
- Camera Shake asset depending on distance, strength adjustable from 0 to 100% in the options.
- Impulse force on nearby objects, 30 pieces of debris at most, recycled.
- Sound Attenuation asset, deep up close, muffled from afar.
CONSTRAINTS: effect scalability tiers with 3 levels, cost measured with Unreal Insights. Free tools and assets only, licenses checked.
DONE WHEN: the 3 beats can be told apart; the smoke does not hide the enemy for more than 1 s; 3 explosions at once stay smooth; at 0% shake, the camera stays still and the explosion stays readable.
```

## Strong: game-ready object (Blender MCP)
```
GOAL: a game-ready [katana], in a [semi-realistic] style.
CONTEXT: Blender open through MCP. Start by inspecting the scene and do not delete anything that already exists.
TECHNIQUE:
- Real scale in meters: length [1 m], origin point placement in the handle.
- Model by Python script: blade, guard, handle, separate sheath. Bevel modifier, clean faces.
- Principled BSDF materials: steel, lacquer, fabric, with roughness variation.
- UVs, then Cycles texture baking in 2K: albedo, normal, roughness, metallic, AO.
- 2 LODs: [8,000] and [2,000] triangles.
- Apply transforms, [FBX or GLB] export with the correct axes.
CONSTRAINTS: free features only, no paid rigging or rendering. A screenshot after each step.
DONE WHEN: size and pivot checked; no flipped faces; import tested in [engine] at the right size.
```

## Very strong: duel arena (all engines)
```
GOAL: a memorable duel arena, readable in combat, at dusk.
CONTEXT: [engine and version], third-person view, one-on-one sword combat.
STYLE: [semi-realistic], feudal Japan twilight mood, night blue and orange palette. A single reference, described in words.
GAMEPLAY: 30 × 30 m courtyard, naturally blocked edges, a striking entrance, two slightly raised areas. Door closed during the duel.
TECHNIQUE:
- Greybox first, player metrics respected, combat tested before any decoration.
- Landmark: a large tree or a gate visible from far away.
- Value structure: light ground, dark edges, characters clearly separated by rim lighting.
- Low, warm main light, moonlight fill, lanterns as practical lights.
- Light volumetric fog close to the ground, never at blade height.
- Modular kit: floor, wall, roof, stairs, on a 2 m grid.
- Prop clustering along the edges, clear center.
- Procedural wind on the leaves, falling petals.
- Ambient soundscape: wind, insects, wood; silence before the duel.
CONSTRAINTS: [60] frames per second, simple collisions, triangles and materials counted. Free tools and assets only, licenses checked, added to CREDITS.md.
ORDER: 1) mock-up 2) combat tested 3) large shapes 4) light 5) set 6) sound 7) optimization. Screenshot after each step.
DONE WHEN: the camera never gets stuck; both characters stay readable everywhere; no gap in the collisions; the frame rate target is met.
AVOID: decoration in the center, thick fog, too many light sources.
```

## Very strong: inventory (all engines)
```
GOAL: a clear inventory, usable with mouse, gamepad and touch.
CONTEXT: [engine], item data in [file]. Current interface that must not break: [list].
STYLE: same style as the game, 2 fonts, 8-point spacing grid.
TECHNIQUE:
- Data kept separate from display: item, quantity, rarity, stats.
- Grid of [24] cells, inventory stacking, sort and filter.
- Item tooltip with stat comparison arrows.
- Very visible focus state, focus memory, back always on the same button.
- Drag and drop with the mouse, action menu on gamepad, long press on touch.
- 150 to 250 ms animation, low-latency UI sound.
- Text through localization keys, 35% extra room.
- Saving and loading with a version number.
CONSTRAINTS: readable in 720p and 4K, rarity never shown by color alone. Free tools and assets only, licenses checked.
ORDER: 1) data and tests 2) gray plan 3) navigation 4) style 5) animations and sound.
DONE WHEN: everything can be done without a mouse; no item lost or duplicated after saving; no text cut off in the longest language.
AVOID: game logic inside the interface, hard-coded text.
```

## Very strong: making a game look realistic (web)
```
GOAL: go from [simple shapes and flat colors] to a realistic image, without changing the gameplay.
CONTEXT: three.js [version], [WebGLRenderer or WebGPURenderer], scene in [file]. Check the installed version and its documentation: the two renderers do not use the same effects. Do not touch [driving, rules, controls].
STYLE: [snowy forest road, low sun], a single reference described in words.
METHOD: one technique at a time, in order. Each one has its own switch in a settings panel, to compare with and without. After each step: same viewpoint, one screenshot, the frame rate.
TECHNIQUE:
Materials
1) Procedural textures: Perlin / simplex noise at two scales, to break up the flat ground.
2) Normal map: ground grain and [tire tracks] in relief.
3) Roughness variation: shiny [ice], matte [snow and tires].
4) Ambient occlusion: soft shade under trees and objects.
Light
5) HDRI skybox: CC0 sky, also used for reflections through PMREM.
6) Soft shadows: soft shadows, fitted closely around the player.
7) Planar reflections: [lake] only, with Reflector or TSL reflector(), at half resolution.
8) Subsurface scattering: simplified version, light passing through [the snow] when backlit.
Life and image
9) Particle system: [snow thrown up] by the wheels depending on speed, with object pooling.
10) Volumetric lighting: headlight beams, with a fake volumetric cone if the real one costs too much.
11) Camera motion blur: light, depends on speed, can be turned off.
12) Color grading: tone mapping first, then light contrast and tint.
CONSTRAINTS: [60] frames per second on [device]. If a step drops below the target, lighten it or cut it, and say so. Low, medium and high presets. Free tools and assets only, licenses checked, added to CREDITS.md.
DONE WHEN: the 12 switches work; the game plays as before; the frame rate target is met; a table gives the cost of each technique in milliseconds.
AVOID: turning everything on at once, bloom or blur that is too strong, planar reflection over the whole ground.
```

## Max: small complete game (web)
```
PROMPT 1: PLAYABLE BASE
With three.js, create [a top-down arena] game, playable with one hand, in 3-minute sessions. Check the installed version and its documentation. Simple shapes, no external assets. Movement, one attack, one enemy, health, victory, defeat, restart. Settings at the top of the file. Delta time to keep the same speed on every screen. Run the game and play one session before saying it is finished.

PROMPT 2: FEEL
Without changing the rules: input buffering 120 ms, hit stop 60 ms, shake 0.12 s, hit flash, knockback, 10 sparks, sounds created with Web Audio. Option to reduce shaking. Compare before and after.

PROMPT 3: CONTENT
3 enemies with different silhouettes, announced attacks, harder waves, choice of 1 bonus out of 3 between waves. The game must stay readable.

PROMPT 4: IMAGE AND SOUND
[Low-poly flat shading] style, 5-color palette, one main light, soft shadows, light bloom, background fog. Music with one extra layer in combat.

PROMPT 5: FINISHING
Title screen, pause, options, touch and gamepad controls, loading, best score. 60 frames per second on a mid-range phone, light first load. Test on Chrome, Firefox and Safari. List the remaining flaws.
```

## Writing: dialogue scene
```
GOAL: a [2-minute] scene where [character A] is hiding something from [character B].
CONTEXT: world and characters in [file]. Respect the way they talk and do not change their past.
TECHNIQUE: subtext, one idea per line, 120 characters at most, enter late leave early, 1 choice with a delayed consequence.
FORMAT: table with a unique number, who is talking, text, tone, gesture, condition.
DONE WHEN: you can tell who is talking without their name; the secret can be guessed without being said; every branch rejoins the rest.
```

## Fixing: a game that stutters (all engines)
```
The game stutters [where and when]. Do not fix anything right away.
1) Measure with the profiler on [device]: CPU or GPU, average time and worst frames.
2) Give the 3 most expensive causes with their numbers.
3) Fix only the first one, then measure in the same place.
4) Show before and after. If the gain is small, go back and say so.
```

## Improving: a flat image (all engines)
```
Here is a screenshot of [scene]. The image is flat. Keep the models and the gameplay.
Adjust in this order, with a screenshot after each point: exposure and tone mapping, direction of the main light, contact shadows, rim lighting on the player, atmospheric perspective, light color grading. Low bloom. Stop as soon as the image is good and list the values you changed.
```
