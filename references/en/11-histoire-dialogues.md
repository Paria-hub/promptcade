# 11 · Story, dialogue and quests

Recommended order: theme, characters, main steps, quests, dialogue, staging. Write short: the player wants to play.

## Story basics
- logline: the story in one sentence
- theme statement: the underlying idea
- narrative pillars: 3 rules the story always follows
- three-act structure: beginning, conflict, resolution
- inciting incident: event that sets everything off
- midpoint twist: reversal in the middle
- all is lost moment: the worst moment
- climax and resolution: peak, then ending
- stakes escalation: what is at stake grows
- dramatic question: the question that keeps the player going
- dramatic irony: the player knows what the character does not
- setup and payoff: a detail placed early is useful later
- mystery box pacing: one answer, one new question
- ludonarrative consistency: story and gameplay say the same thing
- player motivation match: the player wants the same thing as the hero
- opening hook scene: first scene that hooks
- quiet scene after action: calm after a fight
- plant false lead: fair false trail

## Written characters
- character voice sheet: how each one talks
- distinct speech patterns: you recognize who is talking without their name
- core wound: wound from the past
- internal versus external conflict: struggle inside and outside
- character relationship map: links between the characters
- antagonist with a valid point: villain you can understand
- mentor and foil roles: guide and opposite
- moral grey choice: no perfect choice
- companion banter: chatting while walking
- silent protagonist handling: a well-handled silent hero
- character secret: secret revealed at the right moment
- redemption or fall arc: redeeming oneself or falling

## Structures with choices
- branch and bottleneck: branches that join again
- foldback structure: choices return to the main path
- string of pearls: free zones linked by fixed moments
- storylets: small scenes played depending on the state of the world
- embedded narrative: past to piece together
- emergent story: story born from the systems
- delayed consequence: effect that arrives later
- cosmetic versus major choice: small choice or real choice
- choice clarity: the player understands what they are choosing
- timed choice: choice with a time limit
- silence as an option: say nothing
- ending conditions table: what leads to each ending
- branching budget: limited number of branches
- point of divergence: moment when everything changes

## Writing dialogue
- subtext: what is thought but not said
- one idea per line: a single idea in each line
- 120-character line limit: short lines
- enter late, leave early: cut the beginning and the end
- exposition through conflict: explain during an argument
- show, don't tell: show rather than say
- player line paraphrase: faithful summary of the answer
- tone tags: tone indicated (calm, anger, irony)
- conditional lines: line that depends on past actions
- greeting variation: a different hello each time
- interruption handling: resume after a cut
- reactive barks: lines that react to the action
- bark cooldown and priority: avoid repetition
- running gag: joke that comes back
- voice direction notes: guidance for the actor
- read-aloud test: read aloud to check

## Quests
- quest hook: reason to accept
- quest state machine: unknown, active, succeeded, failed
- objective variety: something other than killing and collecting
- quest with a twist: the mission changes along the way
- multi-solution quest: force, cunning or words
- side quest theme echo: side quest linked to the theme
- quest giver placement: visible and logical
- fetch quest disguise: make the delivery interesting
- fail forward: failure continues the story
- quest reward meaning: useful or moving reward
- quest dependency graph: order of the missions
- journal update text: clear summary after each step
- escort AI rules: an ally to protect who is not annoying

## Telling through the world
- found documents: letters, diaries, posters
- audio logs: recordings to listen to
- crime scene readability: the set shows what happened
- before and after location: same place, transformed
- symbolic object recurrence: object that comes back
- item description storytelling: story inside the items
- overheard conversations: NPCs heard in passing
- faction propaganda: posters and slogans
- naming language: consistent names for each people
- world timeline: dates and events
- lore iceberg: show 10%, know the rest

## Staging dialogue
- dialogue camera setup: shots for each speaker
- speaker focus: blur on the one who is listening
- portrait dialogue box: box with a face
- speech bubble in world: bubble above the character
- text speed option: how fast the text appears
- advance and auto mode: move on automatically or by hand
- gesture tags in dialogue: gesture triggered by the line
- pause beats: silence placed on purpose
- cutscene skip and recap: skip, then summarize
- walk and talk: dialogue while walking
- storyboard: scene drawn before creating it
- previs animatic: animated rough version

## Technique
- dialogue data table: text kept outside the code
- unique line IDs: one number per line
- narrative variables: the story's memory
- dialogue condition checks: show depending on the state
- localization keys: text ready to translate
- subtitle timing: text timed to the voice
- story debug menu: jump to a scene
- dead-end branch test: check that every branch continues
- continuity check: no contradictions

## Equivalents by software

| Need | Unity | Unreal | Roblox |
|---|---|---|---|
| Dialogue | Yarn Spinner or ink | Data Table and Blueprint | dialogue ModuleScript |
| Quests | ScriptableObject | Data Asset, Gameplay Tags | ModuleScript, DataStoreService |
| Cinematics | Timeline, Cinemachine | Sequencer | camera and animations by script |
| Trigger a scene | trigger Collider | Trigger Box | ProximityPrompt or zone |
| Subtitles | UI text | Subtitles | TextLabel |
| Translation | Localization package | Localization Dashboard | LocalizationTable |

Blender and Blender MCP: dialogue poses and gestures, scene sets, animatic with cameras.
In Roblox, any text written by a player must go through the official filtering.

## Free tools
Checked on December 26, 2026.

| Tool | Use | License |
|---|---|---|
| [Yarn Spinner](https://github.com/YarnSpinnerTool/YarnSpinner) | Dialogue, mainly Unity | MIT (repository), paid versions exist in stores |
| [ink](https://github.com/inkle/ink) | Stories with choices | MIT |
| [Twine](https://github.com/klembot/twinejs) | Map of the branches | GPL-3.0 |
