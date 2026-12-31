# 20 · Memory for each project

Goal: avoid asking the same things again, keep the same style from one prompt to the next, and save tokens.

## Where
A single `PROMPTCADE.md` file, at the root of the game project. One project = one memory. Never mix two games.

## When to read it
At the start of every request made inside a project: if the file exists, read it first. Its choices take priority over the lexicon's defaults. The current request takes priority over the memory.

## When to write it
- First time: offer to create the file, wait for a yes.
- After that: add only what the user has decided or approved, on one dated line, and say so.
- A choice that changes: replace the old line and note the old choice under "Abandoned".
- A prompt that gave a good result, confirmed by the user: file it under "Prompts that worked".
- A failed attempt: note the cause under "To avoid".
- Keep it under 120 lines: summarize old lines.

Before each write, if the project is in Git, check that the memory stays on the computer:
1. `git ls-files -- PROMPTCADE.md`: if the file is listed, Git already tracks it. Warn the user and ask what to do, without changing anything alone.
2. Otherwise, `git check-ignore -v PROMPTCADE.md`: if a rule is shown, it is already excluded.
3. Otherwise, offer to add `PROMPTCADE.md` to the file given by `git rev-parse --git-path info/exclude` (usually `.git/info/exclude`). After a yes, add it without touching the other lines, then repeat step 2.

This exclusion only applies to this folder: redo it in every new clone. If the user refuses it, say that the file may leave with the next commit and ask whether to write it anyway.

## Never put in it
Passwords, keys, addresses, personal information, unapproved assumptions, or whole texts already present in another project file. Put a link instead.

## If the project already has rules
Also read `CLAUDE.md` and the project documentation. Do not copy them or contradict them. If there is a conflict, ask.

## Template to copy

```
# Promptcade memory: NAME OF THE GAME
Updated: YYYY-MM-DD

## Identity
- Pitch:
- Genre:
- Engine and version:
- Platforms and frames per second:
- Single-player or multiplayer:

## Style
- Main style:
- Mood:
- Palette (color codes):
- Main reference (described in words):
- Visual don'ts:

## Approved settings
| Element | Value | Date |
|---|---|---|
| light hit stop | 60 ms | |

## Decisions
- YYYY-MM-DD:

## Already done
- 

## Next step
- 

## Packs used
See CREDITS.md

## Prompts that worked
- YYYY-MM-DD, level, topic, prompt or link, why it was good:

## To avoid
- 

## Abandoned
- 
```

## Preferred level
If the user often picks the same level, note it under "Identity" and use it by default in this project.
