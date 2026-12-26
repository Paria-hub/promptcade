# 10 · Interface and menus

Use together with `04-gameplay.md` › Interface and accessibility. Recommended order: list of information, gray plan, navigation, style, animation, sound.

## Design
- UI flow map: plan of every screen and how they connect
- grey wireframe: screen in gray blocks before the style
- information priority: the essentials first
- three-second read: screen understood in 3 seconds
- progressive disclosure: show details only when needed
- one primary action per screen: a single main button
- consistent button placement: confirm and back always in the same place
- non-diegetic HUD: classic interface stuck to the screen
- spatial UI: information placed in the world
- meta UI effect: stained, cracked or frosted screen
- UI style kit: buttons, panels and colors in one place
- design tokens: named colors, sizes and margins
- 8-point spacing grid: regular margins
- typographic scale: 4 or 5 text sizes, no more
- readable font pairing: one font for titles, one for text
- text contrast ratio: readable text, 4.5:1 minimum
- icon plus label: icon together with a word
- icon silhouette consistency: same line style for every icon

## HUD
- health bar with delayed damage: the loss drains with a delay
- segmented health bar: health in blocks
- stamina ring: stamina circle near the character
- ammo counter: ammunition
- ability icons with cooldown sweep: recharge shown as a circle
- boss health bar: large bar with name and phases
- enemy nameplate: name and health above the enemy
- crosshair feedback: crosshair that reacts
- lock-on reticle: mark on the target
- combo counter: number of hits
- objective marker: mission marker
- off-screen indicator: arrow toward what is off screen
- HUD auto-hide: the interface disappears when things are calm
- pickup notification stack: items picked up, in a short list
- toast message: small temporary message
- damage vignette direction: colored edge on the side of the hit
- customizable HUD: adjustable size and position

## Screens and menus
- animated title screen: living title screen
- 3D menu background scene: game set behind the menu
- press any key flow: simple entry
- pause menu with blur: pause over a blurred background
- settings with live preview: setting visible right away
- save slot screen: saves with image and date
- character select screen: choosing the character
- level select map: choosing the level on a map
- skill tree screen: tree with readable links
- quest log screen: sorted missions
- shop screen with comparison: old and new item side by side
- results screen: final summary
- game over and quick retry: restart with one button
- loading screen with progress: real progress
- credits screen: list of who made the game
- confirmation dialog: ask before a serious action

## Inventory
- drag and drop slots: move with the mouse
- item tooltip: details on hover
- stat comparison arrows: green and red arrows
- sort and filter: sort and filter items
- item rarity frame: colored edge by rarity
- 3D item inspection: rotate the object
- equip paper doll: silhouette with the equipment
- context menu actions: use, drop, give
- new item badge: dot on the new item
- auto-stack and quick transfer: quick tidying

## Navigation and states
- focus state: selected element clearly visible
- hover, pressed and disabled states: button states
- focus memory: the menu remembers the selection
- bumper tab switching: tabs with LB and RB
- back button consistency: a back button that works everywhere
- input device icon swap: automatic keyboard or gamepad icons
- hold to confirm: hold the button to confirm
- cursor lock handling: mouse released in menus
- modal focus trap: you cannot leave the open window

## Interface animation and sound
- staggered entrance: elements that arrive one by one
- 150 to 250 ms transitions: quick transitions
- button scale feedback: button that reacts
- panel slide and fade: sliding panel
- number count-up: number that climbs
- shine sweep: reflection that crosses the button
- UI particle burst: small reward particles
- ink brush reveal: menu that appears as a brush stroke
- parallax menu layers: depth in the menu
- low-latency UI sound: sound as soon as you press

## Technique and quality
- UI scaling by resolution: from 720p to 4K
- ultrawide support: 21:9 screen
- canvas splitting: separate what moves from what is fixed
- UI object virtualization: long lists made light
- UI data binding: the interface follows the data
- text overflow handling: handling text that is too long
- placeholder text removal: no dummy text left at the end
- screen reader labels: names that can be read aloud
- text size option: text that can be enlarged
- screenshot test per resolution: check every format

## Equivalents by software

| Need | Unity | Unreal | Roblox |
|---|---|---|---|
| System | UI Toolkit or uGUI | UMG, Common UI | ScreenGui |
| Style | USS or prefabs | reusable styles and widgets | UICorner, UIStroke, UIGradient |
| Layout | Flexbox or Layout Group | Horizontal and Vertical Box | UIListLayout, UIGridLayout |
| Screen size | Panel Settings or Canvas Scaler | DPI Scaling | UIScale, UIAspectRatioConstraint |
| Animation | USS transitions, tweens | UMG Animation | TweenService |
| Data | Runtime Binding | UMG Viewmodel | Attributes and events |
| Inside the world | World Space | Widget Component | BillboardGui, SurfaceGui |
| 3D object in a menu | Render Texture | Scene Capture | ViewportFrame |
| Gamepad | Input System UI | Common UI | GuiService |

Blender and Blender MCP: render object icons, menu backgrounds and 3D frames as transparent PNG.

## Free tools
Checked on December 26, 2026.

| Tool | Use | License |
|---|---|---|
| [game-icons](https://github.com/game-icons/icons) | Thousands of game icons | CC BY 3.0, credit required |
| [Lucide](https://github.com/lucide-icons/lucide) | Simple menu icons | ISC |
| [Kenney UI Pack](https://kenney.nl/assets/ui-pack) | Buttons and panels | CC0 |
