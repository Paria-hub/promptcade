# 17 · Accessibility and translation

Plan for both from the start: adding them at the end costs far more.
References: [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/gaming/accessibility/guidelines) and [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/).
Use together with `04-gameplay.md` › Interface and accessibility and `16-production-sortie.md` › Accessibility to plan for.

## Seeing
- never color alone: color plus shape or text
- enemy highlight option: outlined enemies
- UI background opacity: background behind the text
- camera shake slider: strength from 0 to 100%
- motion blur toggle: blur can be turned off
- flash intensity slider: softened flashes
- field of view slider: adjustable view to prevent nausea
- menu narration: menus read aloud
- audio navigation cues: sounds that guide
- crosshair customization: size and color of the crosshair

## Hearing
- closed captions: speech and important sounds written out
- speaker name in subtitles: who is talking
- sound direction indicator: where the sound comes from
- separate volume sliders: voice, music, effects
- caption line length limit: two lines at most
- key info never audio-only: never through sound alone

## Moving
- full control remapping: every key can be changed
- alternative to button mashing: hold instead of hammering
- aim assist strength slider: adjustable help
- hold and toggle options: choice for running, aiming, blocking
- timing window extension: more time to react
- stick sensitivity and inversion: adjustable sticks
- auto-run option: move forward without holding
- multiple input devices at once: two devices together

## Understanding
- objective reminder: see the goal again at any time
- plain language text: simple sentences
- replayable tutorial: tutorial you can watch again
- practice space without penalty: try without losing
- game speed option: slow the game down
- skip puzzle option: get past a puzzle
- content warnings: warn about difficult topics
- pause anywhere: pause possible everywhere
- save anywhere option: quit without losing progress

## Accessibility method
- accessibility menu at first launch: options from the first screen
- presets by need: sight, hearing, motor
- accessibility feature list: options announced on the game's page
- test with disabled players: try it with the people concerned

## Preparing the translation
- string externalization: no text in the code
- string table: table of keys and languages
- no text baked in images: never draw text into the image
- full sentences, no concatenation: no sentences in pieces
- named placeholders: {playerName} rather than {0}
- plural rules: plurals depend on the language
- grammatical gender variants: masculine and feminine
- translator context notes: note and screenshot for each text
- character limit per string: maximum length
- text expansion allowance: 20 to 35% extra room
- glossary and term base: the same words everywhere
- do-not-translate list: names to keep
- locale-aware formatting: dates, numbers, currencies
- language selector in own language: "Français", "日本語"

## Displaying languages
- font fallback chain: backup font
- CJK font coverage: Chinese, Japanese, Korean
- right-to-left layout: Arabic and Hebrew mirrored
- accent and diacritics check: é, ñ, ü displayed correctly
- line break rules: correct line breaks
- dynamic font atlas: letters loaded when needed

## Testing the translation
- pseudo-localization: fake language that reveals flaws
- linguistic QA in game: reread inside the game
- missing key detection: forgotten text is flagged
- machine translation draft: AI draft, reviewed by a human
- cultural adaptation: adapted jokes and symbols
- voice language separate from text: voice and text set separately
- language priority by audience: choose the useful languages

## Equivalents by software

| Need | Unity | Unreal | Roblox | Godot | Web |
|---|---|---|---|---|---|
| Translated text | Localization package | Localization Dashboard | LocalizationTable | TranslationServer, CSV or PO | i18next or JSON files |
| Fake language | Pseudo-Localization | to be done by script | test language | project pseudolocalization | test language |
| Fonts | TextMeshPro, fallback fonts | Composite Font | built-in fonts | fallback fonts | font-family |
| Changeable keys | Input System rebinding | Enhanced Input | InputAction | InputMap | by script |
| Subtitles | UI text | Subtitles | TextLabel | Label | HTML |
| Screen reading | check for your version | check for your version | limited | AccessibilityServer | HTML and ARIA for menus |

Blender and Blender MCP: textures without text, signs with separate text so it can be translated.
