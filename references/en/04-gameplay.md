# 04 · Gameplay: feel, combat, AI, physics, systems, networking

The numbers are starting points to tune while playing.

## Game feel
- game juice: all the small responses that bring a game to life
- hit stop: 50 to 100 ms freeze on impact
- screen shake: short shake that fades out
- trauma-based camera shake: accumulated intensity, then squared, feels more natural
- directional camera kick: the camera moves in the direction of the hit
- controller haptics / rumble: different vibration per action
- adaptive triggers: triggers with resistance (DualSense)
- input buffering: keeps a press made too early (100 to 150 ms)
- coyote time: jump still possible past the edge (80 to 120 ms)
- jump apex hang: reduced gravity at the top
- variable jump height: short press = small jump
- fast fall gravity: falling is faster than rising
- corner correction: shifts a character that bumps a corner
- acceleration and deceleration curves: tuned starts and stops
- input latency: delay between button and action
- responsive controls: the game responds as soon as you press
- slow motion beat: slow-down on a strong moment
- time dilation: adjustable speed of time
- tween animation: interpolation of an interface element or object
- number pop: number that grows, then returns to size
- feedback layering: visuals + sound + vibration together
- tunable constants: settings at the top of the file

## Combat
- combat feedback: all the responses to a hit
- light and heavy attacks: fast or powerful
- full combo string: complete chain with a final blow
- combo finisher: spectacular last blow
- startup / active / recovery frames: wind-up, damage, recovery
- animation canceling: cut the recovery with another action
- cancel window: the moment when it is allowed
- attack assist: small slide toward the target
- soft lock targeting: target chosen by direction
- hitbox and hurtbox: area that hits, area that gets hit
- raycast hitboxes: rays along the blade
- swept collision detection: does not miss fast swings
- invincibility frames: moments when you cannot be hurt
- dodge roll: quick roll to avoid a hit
- perfect dodge: last-moment dodge, rewarded
- parry window: parry at the right moment (100 to 200 ms)
- guard break: break through the guard
- poise / stagger system: resistance before staggering
- knockback: pushed backward
- launcher and juggle: launch and keep in the air
- hit reaction: the enemy reacts depending on the angle
- dummy reaction: training dummy that reacts
- damage numbers: damage shown on screen
- critical hit feedback: critical hit that stands out
- telegraphed attacks: attack announced before it starts
- attack token system: enemies attack in turn
- stamina management: managing endurance
- status effects: poison, fire, frost
- elemental reactions: combinations of elements
- ability cooldowns: time before reuse
- charge attack: attack you hold to power up
- execution / finisher kill: staged killing blow
- damage falloff: damage reduced with distance
- headshot multiplier: bonus for hitting the head
- kill confirm feedback: distinct sound and sign on elimination

## Shooting
- hitscan weapon: hits instantly
- projectile ballistics: bullet with speed and drop
- recoil pattern: recoil that can be learned
- bullet spread bloom: accuracy that drops while firing
- aim down sights: aiming through the sights
- aim assist friction: aim slowed over the target
- hit marker: cross shown on a hit
- bullet penetration: goes through materials
- reload cancel: cancel the reload
- weapon attachments: accessories that change the weapon
- time to kill (TTK): average time to eliminate
- shell ejection: ejected casings

## Movement
- kinematic character controller: precise movement by code
- slope handling: handling slopes
- step offset: climb steps
- double jump: second jump in the air
- air dash: dash in the air
- wall run: running on a wall
- wall jump: jump off a wall
- slide and momentum: slide that keeps speed
- bunny hopping: chain jumps to speed up
- grappling hook: hook that pulls you
- rope swing physics: swinging on a rope
- climbing system: climbing walls and ledges
- gliding: floating down through the air
- swimming controller: swimming
- mount system: rideable animal or vehicle
- grid-based movement: cell by cell
- camera-relative movement: direction based on the camera
- traversal flow: chain moves without stopping

## Enemy and NPC AI
- finite state machine: patrol, chase and attack states
- behavior tree: decisions in a tree
- utility AI: every action has a score
- GOAP: the AI plans its steps
- hierarchical task network: plans made of sub-tasks
- blackboard: memory shared by the AI
- navigation mesh: walkable surface
- A* pathfinding: shortest path
- flow field pathfinding: guides hundreds of units
- steering behaviors: flee, follow, go around
- boids flocking: schools and flocks
- RVO local avoidance: not bumping into each other
- perception system: sight, hearing, memory
- vision cone: visible field of view
- last known position: searches where it last saw you
- alert states: calm, suspicion, alert
- squad tactics: flanking and covering fire
- cover system: choosing a shelter
- AI director: automatic pacing and difficulty
- group aggro: calling allies
- daily schedule NPC: hourly routine
- traffic AI: cars, lights, right of way
- lane graph: network of lanes
- pedestrian system: pedestrians, sidewalks, crossings
- boss phases: behavior by health threshold
- LLM-driven NPC dialogue: generated dialogue, needs limits

## Physics
- rigid body physics: solid objects
- rigid-body dynamics: motion of rigid objects (impacts, tipping, collapses)
- soft body physics: soft objects
- fixed timestep simulation: stable physics
- physics interpolation: avoids visual stutter
- collision layers: who touches whom
- continuous collision detection: fast objects do not pass through
- compound colliders: several simple shapes
- convex decomposition: split up a complex shape
- physics material friction: sliding and bouncing
- joints and constraints: hinges, ropes, springs
- Verlet rope: simple, stable rope
- fracture simulation: breaks into pieces
- debris pooling: recycled debris
- impulse force: instant push
- raycast suspension: car driven by rays
- tire friction curve: tire grip
- arcade drift model: easy drifting
- gravity manipulation: adjustable gravity
- fluid simulation: simulated liquid
- wind force field: wind zone

## Level design and world
- core gameplay loop: what the player repeats
- critical path: main path
- golden path signposting: guide without arrows
- landmark navigation: large landmark visible from far away
- vista reveal: reveal a panorama
- gating and keys: blocked until you get an ability
- shortcut unlock: shortcut back to the start
- pacing curve: tension, then rest
- safe room: place to rest
- encounter design: carefully composed fights
- arena sightlines: lines of sight
- verticality: play with heights
- affordance: the object shows how it is used
- teach-test-twist: show, test, surprise
- points of interest density: something interesting every 30 to 60 s
- procedural generation: content created by rules
- seeded randomness: same seed, same world
- wave function collapse: assemble compatible tiles
- binary space partitioning dungeon: rooms made by splitting space
- cellular automata caves: organic caves
- Poisson disk sampling: natural placement without clumps
- graph-based dungeon layout: logical plan first, then rooms
- chunk-based world: world made of blocks
- fog of war: hidden map
- day-night gameplay change: night changes the rules
- hub world: central place
- fast travel: travel instantly to a known place

## Progression and economy
- meta progression: gains kept between runs
- skill tree: tree of skills to unlock
- XP curve: experience curve
- loot table: item probabilities
- rarity tiers: common to legendary
- pity system: guaranteed reward after bad luck
- power scaling: controlled growth in power
- build diversity: several viable styles
- item synergy: items that strengthen each other
- risk-reward choice: more danger, more gain
- currency sinks: expenses that prevent inflation
- crafting recipes: making items
- inventory grid: inventory made of cells
- quest system: missions and objectives
- branching narrative: story with choices
- dialogue tree: branching dialogue
- achievement system: goals that earn a badge
- daily rewards: rewards for each day
- battle pass: seasonal progression
- dynamic difficulty adjustment: adapted difficulty
- New Game Plus: start again, stronger
- permadeath: permanent death
- save system: saves with a version number

## Code architecture
- entity component system (ECS): data separate from systems
- component-based architecture: small scripts you can combine
- data-driven design: settings outside the code
- event bus: systems that communicate without depending on each other
- observer pattern: react to a change
- command pattern: actions you can undo
- service locator: access to global services
- deterministic simulation: same inputs, same result
- dependency injection: dependencies supplied from outside
- vertical slice: one small piece finished to 100%
- minimum viable game: the simplest playable version
- debug overlay: test info on screen
- cheat console: test commands
- automated playtest: tests played automatically
- telemetry events: measures player behavior
- mod support: content added by the community

## Multiplayer
- dedicated server: separate server
- listen server: one player hosts
- server-authoritative: the server decides, anti-cheat
- client-side prediction: immediate local response
- server reconciliation: correction after the server replies
- entity interpolation: other players move smoothly
- lag compensation: the server rewinds time to judge a shot
- rollback netcode: goes back and replays, ideal for fighting games
- lockstep networking: everyone simulates the same orders, ideal for RTS
- delta compression: send only the changes
- snapshot replication: states sent regularly
- interest management: send only what is nearby
- network tick rate: updates per second
- matchmaking: grouping players
- skill-based rating: ranking by skill
- lobby system: waiting room
- reconnect handling: return after a disconnection
- rate limiting: limits message abuse
- anti-cheat validation: checks speed, position, damage
- asynchronous multiplayer: play at different times
- couch co-op split-screen: shared screen

## Interface and accessibility
- diegetic UI: interface inside the world
- HUD minimalism: only what is useful
- radial menu: selection wheel
- contextual prompts: button shown at the right moment
- UI micro-interactions: hover, press, response
- skeuomorphic UI: interface that imitates an object
- glassmorphism panel: frosted glass panel
- safe area: mobile and TV margins
- responsive layout: adapts to the screen
- controller navigation: menus with a gamepad
- input remapping: changeable keys
- onboarding tutorial: learn by playing
- colorblind mode: color-blind modes
- subtitle options: subtitle size and background
- reduced motion option: less shaking
- difficulty modifiers: adjustable assists
- localization-ready text: text ready to translate
- damage direction indicator: where the hit came from
- minimap and compass: find your way
- loading screen tips: loading tips

## Sword combat
- directional slashing: blow in the chosen direction
- stance system: guards with strengths and weaknesses
- posture bar: balance gauge to break
- blade clash: blades that lock together
- riposte window: counter after a parry
- iaido quick draw: blow while drawing the sword
- charge and release strike: hold, then release
- feint attack: fake attack
- lunge distance: reach of the attack step
- weapon reach zones: ideal distance for each weapon
- block stamina drain: blocking is tiring
- sheathed sword counter: counter with the sword in its sheath
- target dismount or disarm: disarm the opponent
- cut direction hit reaction: reaction depends on the direction of the blow
- one-hit duel mode: one blow is enough

## More combat
- input priority rules: which action wins
- attack magnetism range: distance at which targeting helps
- hit confirm window: time to continue the combo
- armor frames: you take the hit without being interrupted
- damage types: slashing, piercing, blunt
- hit zone multipliers: damage by body part
- enemy recovery opening: moment to punish
- off-screen attack warning: alert for off-screen attacks
- enemy spacing ring: enemies placed around the player
- group combat pacing: 1 or 2 attackers at a time
- boss vulnerability phase: moment when the boss is weak
- combat arena lock: doors closed during the fight
- training mode options: adjustable dummy
- damage formula: clear damage calculation
- time-to-first-hit: delay before the first hit

## More feel
- anticipation frames: small wind-up before the action
- landing recovery: knees bend on landing
- camera recoil recovery: camera returns to place
- micro freeze on parry: short freeze on a parry
- frame-rate independent smoothing: same smoothness at any fps
- aim smoothing: softened aiming
- stick dead zone: small stick movements ignored
- input latency test: measure from button to screen
- controller vibration curve: vibration that rises and falls
- satisfying destruction: pleasant breaking
- reward timing: reward right after the effort
- sound-visual sync: sound and image together
- button hold progress: circle that fills up

## More AI
- hearing radius: listening distance
- suspicion meter: doubt that rises
- search pattern: searching an area
- call for help: calling for reinforcements
- retreat threshold: runs away at low health
- flank decision: choosing to go around
- strafe around target: circling the player
- reaction delay: human delay before reacting
- aim error curve: imperfect accuracy
- companion follow behavior: ally that follows without getting in the way
- crowd panic: crowd that flees
- NPC memory flags: the NPC remembers
- faction reputation: relations between groups
- off-mesh links: jumps and ladders for the AI
- AI debug drawing: see what the AI is thinking

## Game systems
- interaction system: pick up, open, talk
- inventory stacking: stacked items
- equipment slots: slots for gear
- quick slots: quick-access items
- vendor and shop system: merchant
- currency types: kinds of money
- objective tracker: objective shown on screen
- checkpoint system: points to restart from
- autosave timing: saving at the right moment
- pause and time stop: clean pause
- settings menu: video, audio, controls
- game state manager: menu, game, pause, end
- scene transition: fade between places
- event trigger volumes: zone that triggers something
- cooldown indicator: visible recharge
- weather gameplay effects: rain changes the game
- photo journal: notebook of discoveries
- codex and lore entries: entries about the world

## Code quality
- single responsibility scripts: one script, one role
- no magic numbers: named values
- null safety checks: avoid crashes
- interface-based damage: any object can be hit
- pooled spawner: spawning without costly creation
- unit tests for rules: test calculations and rules
- reproducible bug steps: steps to trigger the bug again
- crash logging: keep a record of errors
- feature flag: turn a feature on or off
- version control commits: small saved steps
- save file migration: old saves still readable
- exploit prevention: prevent simple cheating

## Equivalents by software

Blender and Blender MCP are not used for gameplay: they supply models, skeletons and animations.

| Need | Unity | Unreal | Roblox |
|---|---|---|---|
| Movement | CharacterController or Rigidbody | Character Movement Component | Humanoid |
| Input | Input System | Enhanced Input | InputAction, ContextActionService |
| Hit area | Physics.OverlapSphere, SphereCast | Sphere Trace, Box Trace | GetPartBoundsInBox, Raycast |
| Impact freeze | Animator.speed, or Time.timeScale in single-player | Custom Time Dilation | AnimationTrack:AdjustSpeed |
| Shake | Cinemachine Impulse | Camera Shake | camera CFrame by script |
| Animation event | Animation Event | Anim Notify | GetMarkerReachedSignal |
| Abilities | ScriptableObject | Gameplay Ability System | ModuleScript |
| AI | Behavior, NavMeshAgent | StateTree, Behavior Tree | PathfindingService and states |
| Data | ScriptableObject | Data Asset, Data Table | ModuleScript, Attributes |
| Saving | JSON file | SaveGame | DataStoreService |
| Interface | UI Toolkit, uGUI | UMG | ScreenGui |
| Networking | Netcode for GameObjects | Replication | RemoteEvent, server required |
