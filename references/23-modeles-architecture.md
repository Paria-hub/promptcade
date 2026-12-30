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
````markdown
# Architecture

## Vue d'ensemble
[Trois phrases : ce que fait le jeu, ses grands systèmes, comment ils se parlent.]

```mermaid
flowchart TD
  Interface --> Jeu
  Jeu --> Monde
  Jeu --> Noyau
  Monde --> Noyau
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

```make
# Raccourcis du projet. Les vrais scripts restent utilisables sans make.
PS := powershell -NoProfile -ExecutionPolicy Bypass -File

.DEFAULT_GOAL := help
.PHONY: help build test lint check

help:
	$(info make build : compiler le projet)
	$(info make test  : lancer les tests)
	$(info make lint  : controler les scripts Python)
	$(info make check : tout verifier avant un commit)
	@exit 0

build:
	$(PS) [Tools/build.ps1]

test:
	$(PS) [Tools/test.ps1]

lint:
	ruff check [Tools]

check: lint build test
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

## Modèle de rapport d'audit
Une page au maximum :
```
NIVEAU ACTUEL : [1 à 4] · NIVEAU VISÉ : [1 à 4]
DÉJÀ BIEN : [3 points, avec le fichier]
MANQUE : [pièce] · [terme pro expliqué] · [preuve]
À FAIRE : 1) … 2) … 3) …
PAS VÉRIFIÉ : …
```
