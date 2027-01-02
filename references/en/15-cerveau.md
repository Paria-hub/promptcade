# 15 · Brain: linking an idea to the right words

This is the entry point. The user speaks in simple words, the brain finds the professional terms, then follows the threads.

## How to follow the threads
1. **Core**: find the main intention in "From simple words to professional terms" or "The threads".
2. **Threads**: open 1 to 3 linked sections, no more than the chosen level.
3. **Branches**: for each thread, keep the term that serves the style, the engine and the machine.
4. **Path**: if two branches contradict each other (realistic or cartoon, single-player or multiplayer), choose and say so.
5. **Oversights**: look at the "Do not forget" column and mention a single important oversight.
6. **Packs**: suggest 1 to 3 free resources only if they save time.

If no thread matches: look for the topic in the A to Z index, then in the software's official docs. Never make anything up.

## From simple words to professional terms

| What the user says | Professional term |
|---|---|
| the game freezes a little when I hit | hit stop |
| my hits feel weak | combat feedback |
| the screen shakes | trauma-based camera shake |
| the gamepad vibrates | controller haptics / rumble |
| the enemy turns white | hit flash |
| the trail of the sword | slash trails |
| the blade cuts the object in two | sliced mesh effect |
| my character moves toward the enemy by itself | attack assist |
| blocking at the right moment | parry window |
| I can't be hit while dodging | invincibility frames |
| the button does nothing if I press too early | input buffering |
| jumping just after the edge | coyote time |
| it responds badly, it feels sluggish | acceleration and deceleration curves |
| the camera goes through walls | camera collision avoidance |
| the camera stays on the enemy | lock-on camera |
| blurry background | depth of field |
| it glows around the lights | bloom |
| change the mood of the colors | color grading |
| rays of sunlight | god rays |
| fog that catches the light | volumetric fog |
| the light bounces | global illumination |
| a light behind the character | rim lighting |
| objects look like they are floating | contact shadows |
| wet ground that reflects | wet surface shader |
| it looks like plastic | roughness variation |
| the skin looks fake | subsurface scattering |
| you can see the texture repeating | texture bombing |
| the lake acts as a mirror | planar reflections |
| everything blurs when I go fast | camera motion blur |
| cartoon look | cel shading |
| black outline | inverted hull outline |
| the feet slide | foot sliding fix |
| the feet sink into the slope | foot IK placement |
| the character's skeleton | rigged character |
| the hand follows an object | inverse kinematics |
| put an animation on another character | animation retargeting |
| the cape or hair moves | secondary motion |
| the clothes do not follow the body | automatic skinning transfer |
| the clothes do not crease when the arm bends (wrinkle effect) | dynamic wrinkle maps |
| the AI-made model is a mess | QuadriFlow remesh |
| limp body when they die | ragdoll physics asset |
| the mouth talks | lip sync |
| make your own character | character customization |
| the enemy sees me | vision cone |
| the enemy is looking for me | last known position |
| the enemy gives a warning before striking | telegraphed attacks |
| they all attack at the same time | attack token system |
| people walk around the city | pedestrian system |
| cars everywhere | traffic AI |
| a crowd | crowd simulation |
| map with cubes first | greybox / blockout |
| you get lost in the map | landmark navigation |
| the map is empty | set dressing |
| randomly created map | procedural generation |
| pieces that fit together | modular kit |
| the map loads bit by bit | level streaming |
| lots of grass or trees | instanced foliage |
| wind in the trees | procedural wind |
| distant objects are simpler | level of detail (LOD) |
| it lags | GPU profiling |
| it stutters at times | garbage collection spikes |
| copy lots of objects without lag | GPU instancing |
| smoke or fire as images | flipbook texture |
| shock wave | shockwave ring |
| dust when I land | landing dust |
| the character vanishes into dust | dissolve shader |
| the sound changes in a cave | reverb zones |
| the sound is muffled behind a wall | audio occlusion |
| the music changes in combat | adaptive music |
| the same sound gets on my nerves | randomized pitch variation |
| the health at the top of the screen | health bar with delayed damage |
| the arrow toward the objective | off-screen indicator |
| the menu with a gamepad | controller navigation |
| the buttons move | button scale feedback |
| my items in cells | inventory grid |
| choices that change the story | branching narrative |
| NPCs say short phrases | voice barks |
| the story told by the set | environmental storytelling |
| keep bonuses after death | meta progression |
| the rare item drops eventually | pity system |
| the character's levels | XP curve |
| play with others without cheating | server-authoritative |
| the other players teleport | entity interpolation |
| it responds before the server | client-side prediction |
| the car slides in corners | arcade drift model |
| the car flips over | low center of mass |
| the joystick on the phone | floating joystick |
| start small | vertical slice |
| have people test it | first-time user test |
| the video to show the game | gameplay-first trailer |
| I approve everything at once | batch validation |
| keep a record of my choices | decision log |
| Claude rereads itself in circles | context budget |
| it fails again and again | stop rule |
| resume in another chat | handoff note |
| my ping is high | round-trip time |
| the other players stutter | interpolation buffer |
| the host leaves and everything stops | host migration |
| join a friend with a code | join by code |
| people cheat | never trust the client |
| trade blows despite the lag | server hit validation |
| put the game in another language | string externalization |
| the text overflows the button | text expansion allowance |
| Japanese letters display badly | CJK font coverage |
| change the keys | full control remapping |
| the flashes hurt my eyes | flash intensity slider |
| read what the characters say | closed captions |
| the game makes me nauseous | field of view slider |
| my code is a maze | separation of concerns |
| nobody understands my project | README + ARCHITECTURE.md |
| why did we make that choice | ADR (architecture decision record) |
| one command to run everything | Makefile / task runner |
| tidy up without breaking anything | behavior-preserving refactoring |

## The threads

| Intention | Threads to follow | Do not forget |
|---|---|---|
| Combat with weight | 04 › Game feel; 04 › Combat; 05 › Impacts and combat | layered sound, enemy reaction |
| Sword combat | 04 › Sword combat; 05 › Combat and player effects; 03 › In-game animation | posture, reach, drawing the sword |
| A shooter | 04 › Shooting; 05 › Impacts and combat; 04 › Enemy and NPC AI | time to kill, casings, hit marker |
| A boss | 04 › More combat; 09 › Typical places; 05 › Interactive music | announced attacks, phases |
| A realistic character | 03 › Creating the character; 03 › Face and skin; 03 › Rig | moist eyes, asymmetry |
| A cartoon character | 01 › Cartoon and stylized; 03 › 3D cartoon and anime; 03 › Animation principles | silhouette, outline |
| A character editor | 03 › Character editor; 03 › Hair and clothes; 10 › Screens and menus | clothes that do not clip |
| A creature | 03 › Creatures and robots; 03 › Technique and quality control; 05 › Creating sounds | weight, cry, size |
| Movement that feels good | 04 › Movement; 04 › More feel; 03 › In-game animation | camera, feet that do not slide |
| A beautiful image | 02 › Light; 02 › Post-processing; 01 › Art direction and composition | a single visual reference |
| A unique style | 01 › Specific styles to ask for; 01 › Painting and drawing techniques; 01 › Style consistency | interface in the same style |
| A single-player map | 09 › Starting plan; 09 › Guiding the player; 09 › Dressing and life | mock-up tested on foot |
| Recreating a real place | 14 › Recreating a real place in 3D; 09 › Relief and geography; 06 › Blender | right model, cleanup, photo rights |
| A living city | 09 › Roads and cities; 04 › Enemy and NPC AI; 02 › Optimization | traffic, sounds, varied windows |
| A dungeon or interior | 09 › Interiors and dungeons; 09 › Hazards and map objects; 02 › Advanced light | key always reachable |
| A multiplayer map | 09 › Multiplayer maps; 04 › Multiplayer; 09 › Map quality control | protected spawn |
| An open world | 09 › Relief and geography; 09 › Biomes and zones; 02 › Optimization | loading in pieces |
| A nanos world map | 09 › nanos world specifics (UE5 ADK); 06 › Unreal Engine | no raw physics in Level, `Sun` tag |
| Realistic nature | 02 › Terrain and vegetation; 02 › Water; 05 › World effects | wind, variation between copies |
| A horror mood | 07 › Horror; 05 › Mixing and space; 02 › Advanced light | silence, few jump scares |
| Magic | 05 › Magic and energy; 05 › Particle basics; 02 › Shaders | one color per element |
| A big explosion | 05 › Fire, water and destruction; 04 › Physics; 05 › Effect techniques | camera, low sound, recycled debris |
| Good sound | 05 › Creating sounds; 05 › Sound processing; 05 › Mixing and space | variations, even volume |
| Music that follows the game | 05 › Music and ambience; 05 › Interactive music | clean tempo and loops |
| A menu or HUD | 10 › Design; 10 › HUD; 10 › Navigation and states | gamepad, readable text |
| An inventory | 10 › Inventory; 04 › Game systems; 04 › Progression and economy | saving |
| A story | 11 › Story basics; 11 › Written characters; 11 › Telling through the world | story and gameplay in agreement |
| Dialogue with choices | 11 › Structures with choices; 11 › Writing dialogue; 11 › Technique | test every branch |
| Quests | 11 › Quests; 04 › Game systems | saved state |
| A cutscene | 02 › Camera and cinematics; 11 › Staging dialogue; 03 › Personality and acting | being able to skip the scene |
| A car | 12 › Driving; 12 › Effects and sounds; 12 › Model and animation | a cube that drives well first |
| A chase | 12 › Traffic and pursuit; 02 › More camera; 07 › Racing and vehicles | speed camera |
| A mobile game | 13 › Controls; 13 › Screen; 13 › Performance | test on a real phone |
| A Roblox game | 06 › Roblox; 07 › Roblox experiences; 13 › Controls | the server decides, touch |
| A nanos world server or game mode, Lua | 06 › Nanos world ; 18 › Security | server decides, packages |
| An online game | 18 › Choosing the model; 18 › Synchronizing; 04 › Multiplayer | plan from the start, server cost |
| Online combat | 18 › Networked combat; 18 › Security; 04 › Combat | test with 100 ms of delay |
| Playing with friends | 18 › Matches and social; 18 › Connection | code to join, a player leaving |
| A game in several languages | 17 › Preparing the translation; 17 › Displaying languages; 17 › Testing the translation | no text in the code |
| A game for everyone | 17 › Seeing; 17 › Hearing; 17 › Moving | options from the first screen |
| A Godot game | 06 › Godot; 06 › Godot and Web equivalents; 14 › Even more by software: Godot | Godot version |
| A web game | 06 › Web (three.js, Babylon.js, Phaser…); 06 › Godot and Web equivalents; 14 › Even more by software: Web | phone, first load |
| A realistic web game | 19 › Very strong: making a game look realistic (web); 02 › PBR materials; 02 › Post-processing | one technique at a time, frame rate |
| A smooth game | 02 › Optimization; 02 › More optimization | measure before fixing |
| An object in Blender | 06 › Blender; 06 › Blender MCP; 02 › PBR materials | scale, pivot, export |
| Starting a project | 21 › Launching a project; 16 › Finding and framing the idea; 21 › Separate chats | small size, a single approval |
| Finding out if an idea is fun | 21 › Testing the idea in the browser; 16 › Building stages; 06 › Web (three.js, Babylon.js, Phaser…) | simple shapes, ready to throw away |
| Tuning a feeling | 21 › Tuning panel; 04 › Game feel | note the values that feel right |
| Helping on a project under way | 21 › Joining a project midway; 21 › Avoiding rereading in circles; 16 › Tests and bugs | keep the existing style |
| Seeing where several chats stand | 21 › Reading a category of chats; 21 › Work loop; 16 › Organization | conflicting choices between chats |
| Continuing a project | 21 › Work loop; 21 › Avoiding rereading in circles; 16 › Working with an AI | memory read first |
| Keeping a record | 21 › Obsidian record; 21 › PLAN.md template | only after approval |
| Fixing and testing | 16 › Tests and bugs; 04 › Code quality | steps to trigger the bug again |
| An important feature | 21 › Studio mode; 16 › Finding and framing the idea; 16 › Tests and bugs | playable before beautiful |
| Being sure before release | 21 › Checking with QA Red Team Agent; 16 › Tests and bugs; 16 › Final version | proof for every test |
| Bringing in other devs | 22 › Quality levels; 22 › Project documents; 23 › README.md template | asset licenses, no personal path |
| Showing the game | 16 › Page and presentation; 14 › Image, video and trailer | gameplay from the first seconds |
| Releasing the game | 16 › Final version; 16 › Publishing; 16 › Rights and rules | credits, platform fees |

## When two branches oppose each other

| Choice | Go left if | Go right if |
|---|---|---|
| Realistic or stylized | powerful machine, many assets | small team, web, mobile, Roblox |
| Physics or direct control | funny chaos, vehicles, destruction | precise combat and platforming |
| Movement by animation or by code | heavy attacks, executions | snappy movement, networking |
| Real-time or precomputed light | day and night, breakable set | fixed set, mobile |
| GPU or CPU particles | thousands of particles | few, with game logic |
| Handmade or generated map | story, atmosphere | replayability |
| Create or use a pack | hero, main weapon, key place | secondary set, prototype |
| Drawn or real shadow | anime, pixel | realistic, horror |

## A to Z index

| Topic | Where |
|---|---|
| Accessibility | 17 › Seeing; 17 › Hearing; 17 › Moving; 17 › Understanding |
| Animation | 03 › In-game animation; 03 › Animation principles |
| Architecture of the project | 22 › Method; 22 › Code architecture |
| Blender | 06 › Blender; 06 › Blender MCP |
| Bugs | 16 › Tests and bugs |
| C++ and headers | 22 › C++ and headers |
| Camera | 02 › Camera and cinematics; 02 › More camera |
| Characters | 03 › Creating the character; 08 › Creating a character |
| Cities | 09 › Roads and cities |
| Clothes | 03 › Hair and clothes |
| Code | 04 › Code architecture; 04 › Code quality; 22 › Readable code |
| Combat | 04 › Combat; 04 › More combat |
| Credits | 14 › Credits template; 14 › Reading a license |
| Dialogue | 11 › Writing dialogue |
| Enemy AI | 04 › Enemy and NPC AI; 04 › More AI |
| Face | 03 › Face and skin |
| Free packs | the whole of file 14 |
| Game economy | 04 › Progression and economy |
| Genres | the whole of file 07 |
| Godot | 06 › Godot; 06 › Godot and Web equivalents |
| Interface | 10 › Design; 10 › HUD |
| Level design | 04 › Level design and world; 09 › Architecture and sense of space |
| Licenses | 14 › Reading a license; 16 › Rights and rules |
| Light | 02 › Light; 02 › Advanced light |
| Materials | 02 › PBR materials; 02 › Materials to describe |
| MCP tools | 08 › Connecting Claude to software (MCP) |
| Mobile | 13 › Controls; 13 › Performance |
| Monetization | 16 › Earning money fairly |
| Moods | 01 › Moods; 01 › More moods |
| Multiplayer | 18 › Choosing the model; 18 › Security; 04 › Multiplayer |
| Music | 05 › Music and ambience; 05 › Interactive music |
| Obsidian | 21 › Obsidian record |
| Optimization | 02 › Optimization; 02 › More optimization |
| Organization | 21 › Separate chats; 16 › Organization |
| Physics | 04 › Physics |
| Production | 16 › Building stages |
| Project memory | the whole of file 20 |
| Prompt examples | the whole of file 19 |
| Publishing | 16 › Publishing; 16 › After release |
| Quests | 11 › Quests |
| Reflections | 02 › Reflections and transparency |
| Roblox | 06 › Roblox |
| Nanos world, Lua | 06 › Nanos world |
| Shaders | 02 › Shaders; 02 › Useful shaders |
| Shadows | 02 › Shadows and occlusion |
| Skeleton | 03 › Rig; 03 › Equivalents by software |
| Sounds | 05 › Sounds; 05 › Creating sounds |
| Story | 11 › Story basics |
| Styles | the whole of file 01 |
| Technical documentation | 22 › Project documents; only the template needed from 23 |
| Terrain | 02 › Terrain and vegetation; 09 › Relief and geography |
| Tests | 16 › Tests and bugs |
| Trailer | 16 › Page and presentation |
| Translation | 17 › Preparing the translation |
| Unity | 06 › Unity |
| Unreal | 06 › Unreal Engine |
| Vehicles | 12 › Driving |
| Visual effects | 05 › Particle basics; 05 › World effects |
| Water | 02 › Water |
| Web | 06 › Web (three.js, Babylon.js, Phaser…) |
