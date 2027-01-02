# 23 · Architecture and quality templates

File templates for [22](22-architecture-qualite.md). Take only the missing ones, fill in the brackets with what the project shows, write `[to check]` for the rest. Keep the files that already exist. These templates have not been field tested yet.

## README.md template
````markdown
# [Game name]
[One sentence: genre, goal, mood.] State: [prototype, demo…]

![Screenshot]([image path])

## Install
Software, exact versions: [engine], [compiler], [Git LFS], [others]
1. Clone the repository, then `git lfs pull`
2. [Build command]
3. [Run command]

## Commands
| Goal | Command |
|---|---|
| Build | [command] |
| Test | [command] |

## Where to find what
- Understand the code: [ARCHITECTURE](Docs/ARCHITECTURE.md)
- Take part: [CONTRIBUTING](CONTRIBUTING.md)
- Assets and licenses: [CREDITS](CREDITS.md)

## Known problems
- [problem]: [solution or workaround]
````

## ARCHITECTURE.md template
In the diagram, one arrow = one dependency seen in the project: `*.Build.cs` for Unreal, `.asmdef` for Unity, includes or imports elsewhere. Do not draw any assumed layer or arrow. Without proof, remove the diagram and write `[to check]`.

````markdown
# Architecture

## Overview
[Three sentences: what the game does, its main systems, how they talk to each other.]

```mermaid
flowchart TD
  A["[module A]"] -->|"[file that proves it]"| B["[module B]"]
```

## Code map
| Folder | Role | Entry point | Must not depend on |
|---|---|---|---|
| [folder] | [role] | [class or file] | [folder] |

## Rules never to break
- [example: the interface never changes the state of the game]

## I want to add…
| What | Where | Example to follow |
|---|---|---|
| [an item, an enemy, a setting] | [folder] | [file] |
````

## CONVENTIONS.md template
````markdown
# Conventions
Base: [official standard of the engine, with the link]. Here, only our choices and differences.

- Language of the code and comments: [language]
- Folders: one per game topic
- Class and file names: [rule + one example]
- Asset names: [prefixes + one example]
- Lines: about 120 characters; formatted by [tool]
- Settings: in [folder], never hard-coded
- Paths: always relative to the project
````

## CONTRIBUTING.md template
````markdown
# Contributing
1. Take a task from [list] and create a branch `feat/…`, `fix/…` or `docs/…`
2. One topic per branch
3. Run [check command]
4. Open a pull request: what, why, how it was tested, a screenshot if it can be seen
5. Another person reviews before the merge

Commits: `feat: …`, `fix: …`, `docs: …`, `refactor: …`, `test: …`
Binary files (maps, models): warn before changing them, two versions cannot be merged.

## Done means
- [ ] builds and tests pass
- [ ] documentation updated if the behavior changes
- [ ] no personal path or secret
````

## ADR template
One file per decision: `Docs/adr/0001-short-title.md`.
````markdown
# 0001 · [Decision in one sentence]
Date: [date] · State: [proposed, accepted, replaced by 000X]

## Context
[The problem and the constraints.]
## Decision
[What we do.]
## Other choices considered
- [option]: [why not]
## Consequences
- Better: [gain]
- Worse: [accepted cost]
````

## Makefile template
At the root. Replace the paths in brackets with the project's scripts, as relative paths. Keep the tabs.

- Write only the targets whose command exists in the project; remove the others from `.PHONY`, `help` and `check`.
- PowerShell and Ruff are examples: keep them only if the project already uses them.
- `test: build` makes the tests wait for the build. Remove it only if the tests do not use the build output; in that case, write `check: lint build test`.
- After approval and writing, try `make check`, then `make -j3 check` starting from a folder with no build output.

```make
# Project shortcuts. The real scripts still work without make.
PS := powershell -NoProfile -ExecutionPolicy Bypass -File
PY := python3
ifeq ($(OS),Windows_NT)
PY := python
endif

.DEFAULT_GOAL := help
.PHONY: help build test lint check map find show

help:
	$(info make build : build the project)
	$(info make test  : run the tests)
	$(info make lint  : check the Python scripts)
	$(info make check : check everything before a commit)
	$(info make map   : list project scripts)
	$(info make find  : search a term with Q=term)
	$(info make show  : display a file with F=path)
	@exit 0

build:
	$(PS) [Tools/build.ps1]

test: build
	$(PS) [Tools/test.ps1]

lint:
	ruff check [Tools]

check: lint test

map:
	@git ls-files "*.lua" "*.luau" "*.gd" "*.ts" "*.tsx" "*.js" "*.jsx" "*.cs" "*.cpp" "*.h" "*.py"

find: export PC_Q := $(Q)
find:
	$(if $(strip $(Q)),,$(error Usage: make find Q=term))
	@$(PY) -c "import os,subprocess,sys; sys.exit(subprocess.call(['git','grep','-n','-F','-e',os.environ['PC_Q'],'--','*.lua','*.luau','*.gd','*.ts','*.tsx','*.js','*.jsx','*.cs','*.cpp','*.h','*.py']))"

show: export PC_F := $(F)
show:
	$(if $(strip $(F)),,$(error Usage: make show F=path))
	@$(PY) -c "import os,pathlib; p=pathlib.Path(os.environ['PC_F']); print('\n'.join(f'{i}: {l}' for i,l in enumerate(p.read_text(encoding='utf-8',errors='replace').splitlines(),1)))"
```

## Format settings template
`.editorconfig`:

```ini
root = true

[*]
charset = utf-8
insert_final_newline = true
trim_trailing_whitespace = true

[*.{h,cpp,cs}]
indent_style = tab
indent_size = 4

[*.py]
indent_style = space
indent_size = 4

[Makefile]
indent_style = tab

[*.md]
trim_trailing_whitespace = false
```

Ruff, for the Python scripts:

```toml
# pyproject.toml
[tool.ruff]
line-length = 120

[tool.ruff.lint]
select = ["E", "F", "I", "B"]
```

`.gitattributes`, for an Unreal project. Before the first push: adding it later does not move the files already recorded.

```
*.uasset filter=lfs diff=lfs merge=lfs -text
*.umap   filter=lfs diff=lfs merge=lfs -text
*.fbx    filter=lfs diff=lfs merge=lfs -text
*.png    filter=lfs diff=lfs merge=lfs -text
*.wav    filter=lfs diff=lfs merge=lfs -text
```

## Debt register template
`Docs/DEBT.md`:
```markdown
| Debt | Where | What it costs | Fix when |
|---|---|---|---|
| [shortcut taken] | [file] | [real trouble] | [trigger] |
```

## CHANGELOG.md template
At the root. [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) format, newest first.

```markdown
# Changelog

## [Unreleased]
### Added
- [new feature]

### Changed
- [change to existing behavior]

### Deprecated
- [soon-to-be-removed feature]

### Removed
- [removed feature]

### Fixed
- [bug fix]

### Security
- [security fix, without exploitable details]

## [0.1.0] - YYYY-MM-DD
### Added
- [first playable version]
```

## Audit report template
One page at most:
```
TO CHANGE A GAME RULE: where to act [file] · who reviews [person or role, to confirm] · how to check [test and expected result]
CURRENT LEVEL: [1 to 4, "level 1 not reached" or "undetermined"] · TARGET LEVEL: [1 to 4]
ALREADY GOOD: [up to 3 points, with the file]
MISSING: [piece] · [professional term explained] · [where it was searched for]
TO DO: 1) … 2) … 3) …
NOT CHECKED: [point] · [why]
```

## Quick templates outside Unreal
Lightweight starting points to adapt (not field-tested in every engine).

**Unity** (`Assets/Game/Game.asmdef`):
```json
{
  "name": "Game.Core",
  "references": [],
  "autoReferenced": false
}
```
Keep all `.meta` files in Git and add Smart Merge / LFS for binary scenes and assets.

**Web / TypeScript** (`package.json` instead of `Makefile`):
```json
{
  "scripts": {
    "typecheck": "tsc --noEmit",
    "lint": "eslint .",
    "test": "vitest run",
    "check": "npm run typecheck && npm run lint && npm run test"
  }
}
```

**Godot** (`.gitattributes` + feature folders `scenes/<topic>/`):
```
*.png filter=lfs diff=lfs merge=lfs -text
*.wav filter=lfs diff=lfs merge=lfs -text
*.glb filter=lfs diff=lfs merge=lfs -text
```
Keep the `.tscn` scene and its `.gd` script side by side, and use `Resource` for settings.

**Roblox** (minimal Rojo `default.project.json`):
```json
{
  "name": "MyGame",
  "tree": {
    "$className": "DataModel",
    "ReplicatedStorage": { "Shared": { "$path": "src/shared" } },
    "ServerScriptService": { "Server": { "$path": "src/server" } },
    "StarterPlayer": {
      "StarterPlayerScripts": { "Client": { "$path": "src/client" } }
    }
  }
}
```
Pair with StyLua (formatting) and Selene (linting) if the project already uses them.

## CLAUDE.md / AGENTS.md template
Copy to a game project's root so every AI follows the architecture without being told again.

````markdown
## Architecture & Continuity (required)

- Before any change, read `ARCHITECTURE.md` and `CONVENTIONS.md` (if they exist).
- **Present and future code**: every created or modified file must follow the documented architecture and conventions.
- **Past (legacy) code**: never rewrite everything at once and never mix tidying with a new feature in the same commit. Migrate legacy code gradually in dedicated commits (with an ADR if an architecture rule changes).
- **Finding / reading code (without loading everything)**: use `make map` (list scripts), `make find Q=<term>` (`file:line`), and `make show F=<path>` (numbered file).
- **Required proof**: after every change, run `make check` and, if available, `arch_graph.py` to verify that the dependency graph stays consistent.
````
