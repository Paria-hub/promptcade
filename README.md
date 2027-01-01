<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/prompt-dark.svg">
  <img src="./assets/prompt-light.svg" width="100%" alt="Promptcade">
</picture>

# Promptcade

**🌍 Read this page in**

| **🇬🇧 English** | [🇫🇷 Français](README.fr.md) |
|:-:|:-:|

**Describe your game idea in plain words. Promptcade finds the right technical terms and writes the prompt.** It is a Claude Code skill that covers the whole journey, from idea to release, with Unity, Unreal, Blender, Blender MCP, Roblox, the web, Godot or nanos world (Lua).

**Status**: PRE ALPHA TEST · **Dependencies**: none · **License**: MIT

**Explained in French or English, you choose.** The keywords are always in English. Promptcade answers in the language you write in, or in the one you set with `/promptcade language english` or `/promptcade language french`. The whole lexicon exists in both languages: [`references/en`](references/en) in English, [`references`](references) in French. The prompt templates are starting points and still need field testing. Feedback is welcome.

## Example

You write, in a Unity project:

```
/promptcade strong my sword hits feel weak
```

Promptcade finds what is missing, puts it in order of priority and explains each term:

| Priority | Keyword | What changes on screen |
|---|---|---|
| 1 | hit stop | The game freezes for an instant on impact, so the hit feels heavy |
| 1 | swept collision detection | A fast blade no longer passes through the enemy |
| 1 | hit reaction | The enemy recoils in the direction of the hit |
| 2 | trauma-based camera shake | The screen shakes briefly, then settles |
| 2 | hit sparks | Sparks fly from the point of contact |
| 2 | layered sound design | Swing, impact and ring are heard as one rich sound |
| 3 | slash trail | A short arc follows the blade |
| 3 | input buffering | A button pressed slightly early still counts |

Then it writes the prompt, ready to copy:

```text
GOAL: every sword hit must feel heavy and precise.
CONTEXT: Unity [version], [URP or HDRP]. The player and the enemy exist in [scene]. Only change [allowed scripts].
TECHNIQUE:
- Swept collision detection: Physics.SphereCast along the blade, only during the active frames, driven by Animation Events.
- Hit stop: 70 ms, by slowing the Animator of both characters, not the whole game.
- Hit reaction: direction depends on the side of the hit.
- Trauma-based camera shake: Cinemachine Impulse, 0.15 s, fading out, strength adjustable from 0 to 100% in the options.
- Hit sparks: 12 particles along the impact normal, with object pooling.
- Layered sound design: swing, impact, ring, random pitch of ±7%.
- Slash trail: 0.12 s Trail Renderer, during the attack only.
- Input buffering: 120 ms to chain attacks.
CONSTRAINTS: 60 fps with 10 enemies, settings grouped in a ScriptableObject. Free tools and assets only, licenses checked.
Check the package versions before coding. Run the scene, look at a screenshot of the impact, then fix what is wrong.
DONE WHEN: one attack hits only once; freeze, shake, sparks and sound happen together; no fast swing passes through the enemy; at 0% shake, the camera stays still and the impact stays readable; no error in the console.
```

This example comes from a [template in the lexicon](references/en/19-exemples-prompts.md). It has not been field tested yet. In your project, Promptcade fills in the brackets with what it finds, and your result will differ.

## Install

You need [Claude Code](https://code.claude.com/docs).

Windows (PowerShell):

```powershell
git clone https://github.com/Paria-hub/promptcade "$env:USERPROFILE\.claude\skills\promptcade"
```

macOS and Linux:

```bash
git clone https://github.com/Paria-hub/promptcade ~/.claude/skills/promptcade
```

Then open a new session and type `/promptcade`.

### Update

Windows (PowerShell):

```powershell
git -C "$env:USERPROFILE\.claude\skills\promptcade" pull
```

macOS and Linux:

```bash
git -C ~/.claude/skills/promptcade pull
```

Your `preferences.md` stays in place.

## Commands

| Command | What it does |
|---|---|
| `/promptcade [idea]` | Picks the level and writes the prompt |
| `/promptcade project [idea]` | Starts a project: plan, folders, chats, notes |
| `/promptcade help [need]` | Helps on a project already under way |
| `/promptcade category [name]` | Reads several chats of one project and suggests what comes next |
| `/promptcade next` | Does the next step |
| `/promptcade batch` | Chains several small steps |
| `/promptcade approve` | Records the approved step |
| `/promptcade status` | Sums up where the project stands |
| `/promptcade studio [feature]` | Takes an important feature through design, art, code, sound and QA, one gate at a time |
| `/promptcade architecture [audit, docs, makefile…]` | Makes the code and project readable for other devs (Unreal and C++ for now) |
| `/promptcade short` | Talks too much? Shorter answers; `normal` to go back |
| `/promptcade language [english or french]` | Sets the language of the explanations |

The French names work too: `projet`, `aide`, `categorie`, `suite`, `lot`, `valide`, `bilan`, `studio`, `architecture`, `court`, `normal`, `langue`.

Creating and reading several chats requires the Claude app. Elsewhere, Promptcade gives you the list and the messages to paste.

### Architecture workflow

![How /promptcade architecture works](assets/architecture-flow-en.png)

## The 5 levels

| Level | Use it for | Keywords |
|---|---|---|
| `light` | A small tweak | 2 to 4 |
| `medium` | Improving one effect | 4 to 7 |
| `strong` | A complete feature | 8 to 12 |
| `very strong` | A whole system | 12 to 16 |
| `max` | The base of a game, over several prompts | 16 to 22 |

Write the level before your idea. The French names work too: `faible`, `moyen`, `fort`, `très fort`, `max fort`. With no level given, Promptcade uses the lowest one that does the job, to save tokens.

## What is inside

- **2,900+ explained keywords**: styles, rendering, characters, gameplay, effects, audio, maps, interface, story, vehicles, mobile, multiplayer, accessibility, translation, production
- **A brain** that links plain words to professional terms, and topics to each other
- **40 genre packs** inspired by Steam tags
- **Equivalence tables** between tools
- **250+ free tools and asset packs**, with their licenses
- **A memory for each project** and prompt templates

## Goes well with

[QA Red Team Agent](https://github.com/Paria-hub/qa-red-team-agent), by the same author: Promptcade helps you build, QA Red Team Agent tries to break the result before your players do.

## Tools and packs mentioned

Promptcade only provides links: no pack is bundled here. Each resource keeps its own license, checked on December 26, 2026. Read it again before you release your game, and keep a `CREDITS.md` file.

Promptcade is not affiliated with any of the software, sites or brands mentioned.

## Privacy

- The `.gitignore` rejects every file that is not part of Promptcade.
- Your personal settings go in `preferences.md`, which stays on your computer.
- Obsidian notes are only written after you approve.

## Contributing

Tell us what worked and what did not: [CONTRIBUTING.md](CONTRIBUTING.md) explains how, in English or French.

## License

[MIT](LICENSE)
