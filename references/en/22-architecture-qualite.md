# 22 · Code architecture and quality

Goal: a developer who has never seen the project can install, understand and change it without its author. File templates are in [23](23-modeles-architecture.md).

## Method
1. **Ask for the goal** only when it is unclear: getting ready for new devs, tidying up, or starting a new project.
2. **Read little**: folder list, AI instructions, project map, build files. Open a code file only when a precise question needs it. If the user forbids reading the code again, obey and write `[to check]` where information is missing.
3. **Look for what exists**: a document that already answers the question is completed or linked, not redone.
4. **Fill in the grid** of "Quality levels": present, partial, missing, not checked. One proof per line (file name). "Missing" means searched for and not found: say where. "Not checked" means not looked at or impossible to know.
5. **Suggest 3 actions at most**, from most to least useful, with the professional term and one simple sentence.
6. **Act after approval**, one action at a time: documents first, then tools, moving code last.
7. **Prove it**: build and test before and after. Say what was not tested.

What each request must deliver, and where to stop:

| Request | Deliver | Stopping point |
|---|---|---|
| `architecture` alone or `audit` | ranked risks, proof, 3 actions at most | read only: run no script, write nothing, no creative prompt |
| `docs` | useful documents already there, a single minimal change | wait for approval of the file and the change; keep valid links |
| `makefile` | existing commands, prerequisites, possible targets per platform | wait for approval before writing, then test in series and in parallel |
| a folder, such as `Source/Combat` | its role, its entry points, the dependencies observed | stay inside this folder; report links that cannot be checked |

Forbidden: rewriting everything at once, mixing tidying and a new feature in one commit, inventing an architecture the code does not have, adding a layer "just in case".

Continuity (past, present, future): all new code and every modified file must follow `ARCHITECTURE.md` and `CONVENTIONS.md`; non-conforming legacy code is not rewritten all at once, it is migrated gradually in dedicated commits (with an ADR if the rule changes) and verified with the project's check command and, for Unreal `*.Build.cs` or Unity `*.asmdef` only, with `arch_graph.py`.

## Quality levels
Finish one level before the next. If a piece of level 1 is missing, write "level 1 not reached"; if too many points are not checked, write "undetermined". A small solo game ready to be shared stops at level 2.

| Level | What it needs | Why |
|---|---|---|
| 1 · Shareable | private remote backup, README, exact software versions, one command to build, credits and licenses, no secret or personal path | a dev can open the project |
| 2 · Understandable | ARCHITECTURE, CONVENTIONS, CONTRIBUTING, first ADR records, one command to test, automatic formatting | a dev can change it without breaking it |
| 3 · Team | review before merging, continuous integration, asset validation, measured budgets, debt list | several devs work together |
| 4 · Studio | automatic builds, symbols and crash reports, owners per folder, split into modules | large team, frequent releases |

## Project documents
One document answers one question. Never the same information in two places: link to it.

- README: what it is, how to install and run it, where to find the rest
- ARCHITECTURE.md: map of the code in one or two pages, only what rarely changes
- CONVENTIONS.md: names, folders, code style
- CONTRIBUTING.md: how to propose a change
- CHANGELOG.md: notable changes per version, newest first (Keep a Changelog)
- ADR (architecture decision record): one decision, its context, its consequences; never erased, only replaced
- GLOSSARY: words specific to the game, with their name in the code
- C4 model: draw the system by zooming in, from the widest view to the most precise
- Diátaxis: separate learning, doing, looking up and understanding
- docs as code: documentation lives in Git and changes with the code
- onboarding test: a new person follows the README without help, note where they get stuck

## Code architecture
Terms already explained elsewhere (data-driven design, event bus, single responsibility, no magic numbers) are in 04 › Code architecture and 04 › Code quality.

- separation of concerns: each part takes care of one thing
- high cohesion, low coupling: what belongs together stays together, the rest knows little about each other
- dependency direction: the game depends on the core, never the reverse
- no circular dependency: A needs B, so B does not need A
- feature folders: one folder per game topic (combat, door, inventory), not per file type
- composition over inheritance: assemble small pieces instead of a long family of classes
- event-driven communication: one system announces, the others listen without knowing each other
- public API surface: show little, hide the rest
- editor and dev code isolation: work tools do not ship in the final game
- YAGNI: do not build what nobody needs today

Suggested layers, each one only knows those below. This is a possible goal, not a description of the project: never copy them into an audit or a diagram without proof.

```
Interface (menus, HUD)      listens to the game, decides nothing
Game (combat, items, AI)    rules of the game
World (scenery, weather)    what exists in the scene
Core (settings, saves, shared tools)
Apart: Tests, Dev, Editor
```

## Readable code
- intention-revealing names: the name says what it is for
- small functions: one function, one task
- early return: leave early to avoid nested conditions
- comments explain why: the comment says why, the code says what; no commented-out code; a `TODO` states its context or trigger
- dead code removal: useless code goes away, Git keeps it
- consistent language: a single language for the code; English helps when other devs join
- line length limit: about 120 characters, to read without scrolling
- code smell: a sign that a piece deserves a look
- behavior-preserving refactoring: tidy without changing what the game does

Line count limits are alarms, not laws: do not cut a clear function for a number.

## C++ and headers
A header (`.h`) says what a class can do; the `.cpp` says how. The header reads like a table of contents.

Rules from the Epic standard, to check in any Unreal project:
- include guard: `#pragma once` on the first line of code
- include order: the `.cpp` includes its own header first; in the header, `*.generated.h` comes last
- include what you use (IWYU): include directly what is used, nothing more
- forward declaration: write `class UStaticMesh;` instead of including, when a pointer is enough
- public first: the public part at the top, private at the bottom
- TObjectPtr: for an object pointer kept in a `UPROPERTY`; plain pointer inside functions
- const correctness: `const` wherever nothing changes
- virtual and override: both words are written on an overridden virtual function
- final: only to forbid child classes from overriding the function; used everywhere, it breaks their build
- explicit types: `auto` only for a lambda, an iterator that is too long or a template
- always braces: braces even for a single line
- out parameter prefix: `Out` before a parameter the function fills in
- default member initializers: every number and boolean has a starting value
- enum class: never the old `enum` alone
- Unreal containers: `TArray`, `TMap`, `FString` rather than those of `std` with engine objects

Readability, a team choice: one member per line, `UPROPERTY` above its variable, a comment on what is public and not obvious. Epic sets no line length.

Check by building the editor, then the game alone. Changing a `UPROPERTY` or a Blueprint function can break assets: say so first.

## Tools and automation
- Makefile: list of short project commands (`make build`, `make test`); it calls the existing scripts, it does not replace them
- task runner: the family of tools that does this; `just` and `Task` are free equivalents
- EditorConfig: same spaces and line endings in every editor
- formatter: tidies the layout by itself (clang-format for C++, Ruff for Python)
- linter / static analysis: reports likely mistakes without running the game
- pre-commit hooks: small automatic checks before each commit
- continuous integration (CI): builds and tests on every change
- pinned versions: exact versions written down, so everyone gets the same result
- reproducible build: same code, same result on another PC
- code review: another person reads before the merge
- CODEOWNERS: who reviews which folder
- Conventional Commits: regular messages, `feat:`, `fix:`, `docs:`
- Semantic Versioning: a version number that tells how big the change is
- technical debt register: list of shortcuts taken, with their cost and when to fix them

Known traps:
- GNU Make handles paths with spaces badly: use only relative paths in the Makefile.
- Command lines in a Makefile start with a tab, not spaces.
- Windows does not come with `make`: installing it needs the user's approval. The project must stay usable without it.
- Formatting the whole project goes in its own commit, with no other change.
- Hosted CI can become paid, and building a large engine there is heavy: start with checks on the PC.

## Equivalents by software
The guide is detailed for Unreal and C++. For other software these are only the basics: tell the user and check the official documentation.

**Unreal**
- Folders: `Source/<Module>/<Topic>/`. `Public/` and `Private/` become useful when a module serves other modules.
- Modules: keep one while the project is small; separate editor code first, then only for a real need.
- Pieces: `UActorComponent` for a behavior, `Subsystem` for a global service, `UDataAsset` for data, delegates to announce, interfaces to talk without knowing each other, Gameplay Tags for labels.
- C++ and Blueprint: C++ for the rules, Blueprint to assemble and tune.
- Names: Epic prefixes (`U`, `A`, `F`, `E`, `I`, `T`, `b` for booleans); assets `SM_`, `M_`, `MI_`, `T_`, `BP_`.
- Checks: Automation Tests, Data Validation (`-run=DataValidation`), BuildGraph for large builds.

**Unity**: folders by topic, Assembly Definitions to separate, ScriptableObject for data, C# events, Unity Test Framework, `.meta` always in Git.

**Godot**: a scene and its script side by side per topic, Resources for data, signals to announce, few autoloads, `snake_case` names.

**Roblox**: `ServerScriptService`, `ReplicatedStorage` and client well separated, ModuleScripts, Rojo to work with Git, StyLua and Selene; the server always decides.

**Web**: `src/` by topic, strict TypeScript, ESLint, Prettier, scripts in `package.json` instead of the Makefile.

**Blender and Blender MCP**: Python scripts kept apart from the scene, functions that do not depend on the selection, regular object names, Blender version written down.

## Ready for other devs
- [ ] The project is on a private repository and nothing important is missing from Git
- [ ] No password, email or personal path leaves the PC
- [ ] The README was followed on another PC or in another folder
- [ ] The build and test commands work
- [ ] ARCHITECTURE says where to add a new feature
- [ ] The asset licenses allow sharing them with the team
- [ ] Three small tasks are ready for a new dev

Recommended team loop (level 3): `architecture audit` → `1 approved action` → `tests / CI` → adversarial review with [QA Red Team Agent](https://github.com/Paria-hub/qa-red-team-agent) → merge.

To generate a Mermaid diagram strictly from proven project dependencies (Unreal `*.Build.cs` or Unity `*.asmdef`), run the `arch_graph.py` script read-only, at the path given in `SKILL.md` ("Architecture" case), followed by `path/to/project --internal-only`. On Windows the command is `python`; elsewhere, `python3`.

## Sources
Read again when in doubt or for a new version:
[Epic C++ standard](https://dev.epicgames.com/documentation/en-us/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine) ·
[Unreal modules](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-modules) ·
[Subsystems](https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-subsystems-in-unreal-engine) ·
[Data Validation](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine) ·
[UE5 asset style](https://github.com/Allar/ue5-style-guide) ·
[Code review at Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) ·
[ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html) ·
[ADR](https://github.com/architecture-decision-record/architecture-decision-record) ·
[C4](https://c4model.com/) ·
[Diátaxis](https://diataxis.fr/) ·
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) ·
[SemVer](https://semver.org/) ·
[EditorConfig](https://editorconfig.org/) ·
[pre-commit](https://pre-commit.com/) ·
[Game Programming Patterns](https://gameprogrammingpatterns.com/) ·
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) ·
[Code comments](https://stackoverflow.blog/2021/12/23/best-practices-for-writing-code-comments/)
