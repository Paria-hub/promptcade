# 23 · Modèles d'architecture et de qualité

Modèles de fichiers pour [22](22-architecture-qualite.md). Prendre seulement ceux qui manquent, remplir les crochets avec ce que le projet montre, écrire `[à vérifier]` pour le reste. Garder les fichiers qui existent déjà. Ces modèles n'ont pas encore été testés dans un jeu.

## Modèle de README.md
````markdown
# [Nom du jeu]
[Une phrase : genre, but, ambiance.] État : [prototype, démo…]

![Capture]([chemin de l'image])

## Installer
Logiciels, versions exactes : [moteur], [compilateur], [Git LFS], [autres]
1. Cloner le dépôt, puis `git lfs pull`
2. [Commande pour compiler]
3. [Commande pour lancer]

## Commandes
| But | Commande |
|---|---|
| Compiler | [commande] |
| Tester | [commande] |

## Où trouver quoi
- Comprendre le code : [ARCHITECTURE](Docs/ARCHITECTURE.md)
- Participer : [CONTRIBUTING](CONTRIBUTING.md)
- Assets et licences : [CREDITS](CREDITS.md)

## Problèmes connus
- [problème] : [solution ou contournement]
````

## Modèle de ARCHITECTURE.md
Dans le schéma, une flèche = une dépendance vue dans le projet : `*.Build.cs` pour Unreal, `.asmdef` pour Unity, includes ou imports ailleurs. Ne dessiner ni couche ni flèche supposée. Sans preuve, retirer le schéma et écrire `[à vérifier]`.

````markdown
# Architecture

## Vue d'ensemble
[Trois phrases : ce que fait le jeu, ses grands systèmes, comment ils se parlent.]

```mermaid
flowchart TD
  A["[module A]"] -->|"[fichier qui le prouve]"| B["[module B]"]
```

## Carte du code
| Dossier | Rôle | Point d'entrée | Ne doit pas dépendre de |
|---|---|---|---|
| [dossier] | [rôle] | [classe ou fichier] | [dossier] |

## Règles à ne jamais casser
- [exemple : l'interface ne change jamais l'état du jeu]

## Je veux ajouter…
| Quoi | Où | Exemple à suivre |
|---|---|---|
| [un objet, un ennemi, un réglage] | [dossier] | [fichier] |
````

## Modèle de CONVENTIONS.md
````markdown
# Conventions
Base : [standard officiel du moteur, avec le lien]. Ici, seulement nos choix et nos différences.

- Langue du code et des commentaires : [langue]
- Dossiers : un par sujet du jeu
- Noms de classes et de fichiers : [règle + un exemple]
- Noms d'assets : [préfixes + un exemple]
- Lignes : 120 caractères environ ; mise en forme par [outil]
- Réglages : dans [dossier], jamais en dur dans le code
- Chemins : toujours relatifs au projet
````

## Modèle de CONTRIBUTING.md
````markdown
# Participer
1. Prendre une tâche dans [liste] et créer une branche `feat/…`, `fix/…` ou `docs/…`
2. Faire un seul sujet par branche
3. Lancer [commande de contrôle]
4. Ouvrir une pull request : quoi, pourquoi, comment c'est testé, capture si ça se voit
5. Une autre personne relit avant la fusion

Commits : `feat: …`, `fix: …`, `docs: …`, `refactor: …`, `test: …`
Fichiers binaires (cartes, modèles) : prévenir avant de les modifier, deux versions ne se fusionnent pas.

## Fini veut dire
- [ ] compile et tests réussis
- [ ] documentation à jour si le comportement change
- [ ] aucun chemin personnel ni secret
````

## Modèle de fiche ADR
Un fichier par décision : `Docs/adr/0001-titre-court.md`.
````markdown
# 0001 · [Décision en une phrase]
Date : [date] · État : [proposée, acceptée, remplacée par 000X]

## Contexte
[Le problème et les contraintes.]
## Décision
[Ce qu'on fait.]
## Autres choix étudiés
- [option] : [pourquoi non]
## Conséquences
- Mieux : [gain]
- Moins bien : [coût accepté]
````

## Modèle de Makefile
À la racine. Remplacer les chemins entre crochets par les scripts du projet, en chemins relatifs. Garder les tabulations.

- Écrire seulement les cibles dont la commande existe dans le projet ; retirer les autres de `.PHONY`, de `help` et de `check`.
- PowerShell et Ruff sont des exemples : ne les garder que si le projet les utilise déjà.
- `test: build` fait attendre la compilation. L'enlever seulement si les tests n'utilisent pas le résultat compilé ; dans ce cas, écrire `check: lint build test`.
- Après accord et écriture, essayer `make check`, puis `make -j3 check` en partant d'un dossier sans résultat compilé.

```make
# Raccourcis du projet. Les vrais scripts restent utilisables sans make.
PS := powershell -NoProfile -ExecutionPolicy Bypass -File
PY := python3
ifeq ($(OS),Windows_NT)
PY := python
endif

.DEFAULT_GOAL := help
.PHONY: help build test lint check map find show

help:
	$(info make build : compiler le projet)
	$(info make test  : lancer les tests)
	$(info make lint  : controler les scripts Python)
	$(info make check : tout verifier avant un commit)
	$(info make map   : lister les scripts du projet)
	$(info make find  : chercher un mot avec Q=mot)
	$(info make show  : afficher un fichier avec F=chemin)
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
	$(if $(strip $(Q)),,$(error Usage: make find Q=mot))
	@$(PY) -c "import os,subprocess,sys; sys.exit(subprocess.call(['git','grep','-n','-F','-e',os.environ['PC_Q'],'--','*.lua','*.luau','*.gd','*.ts','*.tsx','*.js','*.jsx','*.cs','*.cpp','*.h','*.py']))"

show: export PC_F := $(F)
show:
	$(if $(strip $(F)),,$(error Usage: make show F=chemin))
	@$(PY) -c "import os,pathlib; p=pathlib.Path(os.environ['PC_F']); print('\n'.join(f'{i}: {l}' for i,l in enumerate(p.read_text(encoding='utf-8',errors='replace').splitlines(),1)))"
```

## Modèle de réglages de format
`.editorconfig` :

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

Ruff, pour les scripts Python :

```toml
# pyproject.toml
[tool.ruff]
line-length = 120

[tool.ruff.lint]
select = ["E", "F", "I", "B"]
```

`.gitattributes`, pour un projet Unreal. Avant le premier envoi : ajouter après coup ne déplace pas les fichiers déjà enregistrés.

```
*.uasset filter=lfs diff=lfs merge=lfs -text
*.umap   filter=lfs diff=lfs merge=lfs -text
*.fbx    filter=lfs diff=lfs merge=lfs -text
*.png    filter=lfs diff=lfs merge=lfs -text
*.wav    filter=lfs diff=lfs merge=lfs -text
```

## Modèle de registre de dette
`Docs/DETTE.md` :
```markdown
| Dette | Où | Ce que ça coûte | À corriger quand |
|---|---|---|---|
| [raccourci pris] | [fichier] | [gêne réelle] | [déclencheur] |
```

## Modèle de CHANGELOG.md
À la racine. Format [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), du plus récent au plus ancien.

```markdown
# Changelog

## [Unreleased]
### Added
- [nouvelle fonctionnalité]

### Changed
- [changement dans l'existant]

### Deprecated
- [fonction appelée à disparaître]

### Removed
- [fonction retirée]

### Fixed
- [bug corrigé]

### Security
- [correctif lié à la sécurité, sans détail exploitable]

## [0.1.0] - YYYY-MM-DD
### Added
- [première version jouable]
```

## Modèle de rapport d'audit
Une page au maximum :
```
POUR CHANGER UNE RÈGLE DU JEU : où intervenir [fichier] · qui relit [personne ou rôle, à confirmer] · comment vérifier [essai et résultat attendu]
NIVEAU ACTUEL : [1 à 4, « niveau 1 non atteint » ou « indéterminé »] · NIVEAU VISÉ : [1 à 4]
DÉJÀ BIEN : [jusqu'à 3 points, avec le fichier]
MANQUE : [pièce] · [terme pro expliqué] · [où on a cherché]
À FAIRE : 1) … 2) … 3) …
PAS VÉRIFIÉ : [point] · [pourquoi]
```

## Modèles rapides hors Unreal
Points de départ légers à adapter (non testés dans chaque moteur).

**Unity** (`Assets/Game/Game.asmdef`) :
```json
{
  "name": "Game.Core",
  "references": [],
  "autoReferenced": false
}
```
Garder tous les fichiers `.meta` dans Git et ajouter Smart Merge / LFS pour les scènes et assets binaires.

**Web / TypeScript** (`package.json` à la place du `Makefile`) :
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

**Godot** (`.gitattributes` + rangement par sujet `scenes/<sujet>/`) :
```
*.png filter=lfs diff=lfs merge=lfs -text
*.wav filter=lfs diff=lfs merge=lfs -text
*.glb filter=lfs diff=lfs merge=lfs -text
```
Mettre la scène `.tscn` et son script `.gd` côte à côte, et utiliser `Resource` pour les réglages.

**Roblox** (`default.project.json` Rojo minimal) :
```json
{
  "name": "MonJeu",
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
Compléter avec StyLua (format) et Selene (analyse statique) si le projet les utilise déjà.

## Modèle CLAUDE.md / AGENTS.md
À copier à la racine d'un projet de jeu pour que toute IA respecte l'architecture sans qu'il faille le répéter.

````markdown
## Architecture & Continuité (obligatoire)

- Avant toute modification, lis `ARCHITECTURE.md` et `CONVENTIONS.md` (s'ils existent).
- **Code présent et futur** : tout fichier créé ou modifié doit respecter l'architecture et les conventions documentées.
- **Code passé (legacy)** : ne réécris jamais tout d'un coup et ne mélange pas rangement + nouvelle feature dans un même commit. Migre le code ancien progressivement dans des commits dédiés (avec un ADR si une règle d'architecture change).
- **Trouver / lire le code (sans tout charger)** : utilise `make map` (liste des scripts), `make find Q=<mot>` (`fichier:ligne`) et `make show F=<chemin>` (fichier numéroté).
- **Preuve obligatoire** : après chaque changement, lance `make check` et, si présent, `arch_graph.py` pour vérifier que le graphe de dépendances reste cohérent.
````
