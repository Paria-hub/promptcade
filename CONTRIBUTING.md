# Contributing

Issues and pull requests are welcome, in English or French. *Les contributions en français sont les bienvenues.*

## The most useful help: test a prompt

The templates have not been field tested yet. Run one in a real project, then open a **Prompt result** issue: what you asked, the engine and version, the prompt you got, and what happened. Failures are as useful as successes.

## Where things are

| You want to change… | Edit |
|---|---|
| How Promptcade behaves | `SKILL.md` |
| A keyword | The matching file in `references/` (the table in `SKILL.md` lists them) |
| The link between plain words and professional terms | `references/15-cerveau.md` |
| A free tool or pack | `references/14-packs-gratuits.md`, or `08` to `11` for their own topics |
| A prompt template | `references/19-exemples-prompts.md` |

## Rules

- **Two languages**: `references/` (French) and `references/en/` (English) have the same files, sections and keywords in the same order. Change both together.
- **Keywords**: one line in each version, `- term in English : short explanation in French` and `- term in English: short explanation in English`. The term must exist in official documentation or common professional use. Check that it is not already listed.
- **Tools and packs**: free, with a license that allows a game to be sold. Give the link to the license page. No NC license.
- **Templates**: never say that one works unless somebody has tested it.
- **Commands**: a new command needs a French and an English name, in `SKILL.md`, `references/21-gestion-projet.md` and both READMEs.
- **READMEs**: keep `README.md` and `README.fr.md` in step.
- **New files**: `.gitignore` refuses everything by default. Add an exception for your file.
- Never include private information, keys or personal paths.

## Sending a change

1. Create a branch: `feat/…`, `fix/…` or `docs/…`.
2. Try your change in Claude Code: copy the folder to `~/.claude/skills/promptcade` and open a new session.
3. If you changed a script, a reference or a Makefile template, run `python scripts/check_promptcade.py` and `python -m unittest discover -s tests`.
4. Open a pull request that says what changes and how you tried it.
