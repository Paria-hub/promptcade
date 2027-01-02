# 22 · Architecture et qualité du code

But : qu'un développeur inconnu puisse installer, comprendre et modifier le projet sans l'aide de son auteur. Les modèles de fichiers sont dans [23](23-modeles-architecture.md).

## Méthode
1. **Demander le but** seulement s'il n'est pas clair : préparer l'arrivée de devs, ranger, ou démarrer un projet neuf.
2. **Lire peu** : liste des dossiers, consignes IA, carte du projet, fichiers de build. N'ouvrir un fichier de code que si une question précise l'exige. Si l'utilisateur interdit de relire le code, s'y tenir et écrire `[à vérifier]` là où il manque une information.
3. **Chercher l'existant** : un document qui répond déjà à la question se complète ou se relie, il ne se refait pas.
4. **Remplir la grille** de « Niveaux de qualité » : présent, en partie, absent, non vérifié. Une preuve par ligne (nom du fichier). « Absent » veut dire cherché et pas trouvé : dire où. « Non vérifié » veut dire pas regardé ou impossible à savoir.
5. **Proposer 3 actions au plus**, de la plus utile à la moins utile, avec le terme pro et une phrase simple.
6. **Agir après accord**, une action à la fois : documents d'abord, outils ensuite, déplacement de code en dernier.
7. **Prouver** : compiler et tester avant et après. Dire ce qui n'a pas été testé.

Ce que chaque demande doit rendre, et où s'arrêter :

| Demande | À fournir | Point d'arrêt |
|---|---|---|
| `architecture` seul ou `audit` | risques classés, preuves, 3 actions au plus | lecture seule : ne lancer aucun script, ne rien écrire, pas de prompt créatif |
| `docs` | documents utiles déjà présents, une seule modification minimale | attendre l'accord sur le fichier et le changement ; garder les liens valides |
| `makefile` | commandes existantes, prérequis, cibles possibles par plateforme | attendre l'accord avant d'écrire, puis tester en série et en parallèle |
| un dossier, comme `Source/Combat` | son rôle, ses points d'entrée, ses dépendances observées | rester dans ce dossier ; signaler les liens impossibles à vérifier |

Interdits : tout réécrire d'un coup, mélanger rangement et nouvelle fonction dans un même commit, inventer une architecture que le code n'a pas, ajouter une couche « au cas où ».

Continuité (passé, présent, futur) : tout nouveau code et tout fichier modifié doit respecter `ARCHITECTURE.md` et `CONVENTIONS.md` ; le code ancien non conforme n'est pas réécrit en masse, il est migré progressivement dans des commits dédiés (avec ADR si la règle change) et vérifié par la commande de check du projet et, pour Unreal `*.Build.cs` ou Unity `*.asmdef` uniquement, par `arch_graph.py`.

## Niveaux de qualité
Finir un niveau avant le suivant. S'il manque une pièce du niveau 1, écrire « niveau 1 non atteint » ; si trop de points ne sont pas vérifiés, écrire « indéterminé ». Un petit jeu solo prêt à être partagé s'arrête au niveau 2.

| Niveau | Ce qu'il faut | Pourquoi |
|---|---|---|
| 1 · Partageable | sauvegarde distante privée, README, versions exactes des logiciels, une commande pour compiler, crédits et licences, aucun secret ni chemin personnel | un dev peut ouvrir le projet |
| 2 · Compréhensible | ARCHITECTURE, CONVENTIONS, CONTRIBUTING, premières fiches ADR, une commande pour tester, format automatique | un dev peut modifier sans casser |
| 3 · Équipe | relecture avant fusion, intégration continue, validation des assets, budgets mesurés, liste de la dette | plusieurs devs travaillent ensemble |
| 4 · Studio | builds automatiques, symboles et rapports de crash, propriétaires par dossier, découpage en modules | grosse équipe, sorties fréquentes |

## Documents du projet
Un document répond à une question. Pas de même information à deux endroits : mettre un lien.

- README : c'est quoi, comment l'installer, le lancer, où trouver la suite
- ARCHITECTURE.md : carte du code en une ou deux pages, seulement ce qui change rarement
- CONVENTIONS.md : noms, dossiers, style de code
- CONTRIBUTING.md : comment proposer un changement
- CHANGELOG.md : changements notables par version, du plus récent au plus ancien (Keep a Changelog)
- ADR (architecture decision record) : une décision, son contexte, ses conséquences ; on ne l'efface pas, on la remplace
- GLOSSARY : mots propres au jeu, avec leur nom dans le code
- C4 model : dessiner le système par zooms successifs, du plus large au plus précis
- Diátaxis : séparer apprendre, faire, chercher et comprendre
- docs as code : la documentation vit dans Git et change avec le code
- onboarding test : une personne neuve suit le README sans aide, on note où elle bloque

## Architecture du code
Les termes déjà expliqués ailleurs (data-driven design, event bus, single responsibility, no magic numbers) sont dans 04 › Architecture du code et 04 › Qualité du code.

- separation of concerns : chaque partie s'occupe d'une seule chose
- high cohesion, low coupling : ce qui va ensemble reste ensemble, le reste se connaît peu
- dependency direction : le jeu dépend du noyau, jamais l'inverse
- no circular dependency : A a besoin de B, donc B n'a pas besoin de A
- feature folders : un dossier par sujet du jeu (combat, porte, inventaire), pas par type de fichier
- composition over inheritance : assembler de petites pièces au lieu d'une longue famille de classes
- event-driven communication : un système annonce, les autres écoutent sans se connaître
- public API surface : montrer peu, cacher le reste
- editor and dev code isolation : les outils de travail ne partent pas dans le jeu final
- YAGNI : ne pas construire ce dont personne n'a besoin aujourd'hui

Couches conseillées, chacune ne connaît que celles du dessous. C'est un but possible, pas une description du projet : ne jamais les recopier dans un audit ou un schéma sans preuve.

```
Interface (menus, HUD)      écoute le jeu, ne décide de rien
Jeu (combat, objets, IA)    règles du jeu
Monde (décor, météo)        ce qui existe dans la scène
Noyau (réglages, sauvegarde, outils communs)
À part : Tests, Dev, Éditeur
```

## Code lisible
- intention-revealing names : le nom dit à quoi ça sert
- small functions : une fonction, une tâche
- early return : sortir tôt pour éviter les conditions emboîtées
- comments explain why : le commentaire dit pourquoi, le code dit quoi ; pas de code commenté ; un `TODO` indique le contexte ou le déclencheur
- dead code removal : le code inutile s'enlève, Git le garde
- consistent language : une seule langue pour le code ; l'anglais aide si d'autres devs viennent
- line length limit : 120 caractères environ, pour lire sans défiler
- code smell : signe qu'un morceau mérite d'être regardé
- behavior-preserving refactoring : ranger sans changer ce que le jeu fait

Les limites en nombre de lignes sont des alarmes, pas des lois : ne pas couper une fonction claire pour un chiffre.

## C++ et headers
Un header (`.h`) dit ce qu'une classe sait faire ; le `.cpp` dit comment. Le header se lit comme un sommaire.

Règles du standard d'Epic, à vérifier dans tout projet Unreal :
- include guard : `#pragma once` en première ligne de code
- include order : le `.cpp` inclut d'abord son propre header ; dans le header, `*.generated.h` vient en dernier
- include what you use (IWYU) : inclure directement ce qu'on utilise, rien de plus
- forward declaration : écrire `class UStaticMesh;` au lieu d'inclure, quand un pointeur suffit
- public first : la partie publique en haut, le privé en bas
- TObjectPtr : pour un pointeur d'objet gardé dans un `UPROPERTY` ; pointeur simple dans les fonctions
- const correctness : `const` partout où rien ne change
- virtual and override : les deux mots s'écrivent sur une fonction virtuelle redéfinie
- final : seulement pour interdire aux classes filles de redéfinir la fonction ; mis partout, il bloque leur compilation
- explicit types : `auto` seulement pour une lambda, un itérateur trop long ou un template
- always braces : accolades même pour une seule ligne
- out parameter prefix : `Out` devant un paramètre que la fonction remplit
- default member initializers : chaque nombre et booléen a une valeur de départ
- enum class : jamais d'ancien `enum` seul
- Unreal containers : `TArray`, `TMap`, `FString` plutôt que ceux de `std` avec les objets du moteur

Lisibilité, choix d'équipe : un membre par ligne, `UPROPERTY` au-dessus de sa variable, un commentaire sur ce qui est public et pas évident. Epic ne fixe pas de longueur de ligne.

Vérifier par la compilation de l'éditeur, puis du jeu seul. Changer un `UPROPERTY` ou une fonction Blueprint peut casser des assets : le dire avant.

## Outils et automatisation
- Makefile : liste de commandes courtes du projet (`make build`, `make test`) ; il appelle les scripts existants, il ne les remplace pas
- task runner : la famille d'outils qui fait ça ; `just` et `Task` sont des équivalents gratuits
- EditorConfig : mêmes espaces et fins de ligne dans tous les éditeurs
- formatter : range la mise en page tout seul (clang-format pour C++, Ruff pour Python)
- linter / static analysis : signale les erreurs probables sans lancer le jeu
- pre-commit hooks : petits contrôles automatiques avant chaque commit
- continuous integration (CI) : compile et teste à chaque changement
- pinned versions : versions exactes notées, pour que tout le monde ait le même résultat
- reproducible build : même code, même résultat sur un autre PC
- code review : une autre personne relit avant la fusion
- CODEOWNERS : qui relit quel dossier
- Conventional Commits : messages réguliers, `feat:`, `fix:`, `docs:`
- Semantic Versioning : numéro de version qui dit l'ampleur du changement
- technical debt register : liste des raccourcis pris, avec leur coût et quand les corriger

Pièges connus :
- GNU Make gère mal les chemins avec des espaces : n'utiliser que des chemins relatifs dans le Makefile.
- Les lignes de commande d'un Makefile commencent par une tabulation, pas par des espaces.
- Windows n'a pas `make` d'origine : l'installation demande l'accord de l'utilisateur. Le projet doit rester utilisable sans.
- Mettre en forme tout le projet se fait dans un commit à part, sans autre changement.
- Une CI hébergée peut devenir payante, et compiler un gros moteur y est lourd : commencer par des contrôles sur le PC.

## Équivalences par logiciel
Le guide est détaillé pour Unreal et C++. Pour les autres logiciels, ce sont seulement des bases : le dire à l'utilisateur et vérifier dans la doc officielle.

**Unreal**
- Dossiers : `Source/<Module>/<Sujet>/`. `Public/` et `Private/` deviennent utiles quand un module sert à d'autres modules.
- Modules : en garder un tant que le projet est petit ; séparer d'abord le code d'éditeur, puis selon un vrai besoin.
- Pièces : `UActorComponent` pour un comportement, `Subsystem` pour un service global, `UDataAsset` pour les données, delegates pour annoncer, interfaces pour parler sans se connaître, Gameplay Tags pour les étiquettes.
- C++ et Blueprint : C++ pour les règles, Blueprint pour assembler et régler.
- Noms : préfixes d'Epic (`U`, `A`, `F`, `E`, `I`, `T`, `b` pour les booléens) ; assets `SM_`, `M_`, `MI_`, `T_`, `BP_`.
- Contrôles : Automation Tests, Data Validation (`-run=DataValidation`), BuildGraph pour les gros builds.

**Unity** : dossiers par sujet, Assembly Definitions pour séparer, ScriptableObject pour les données, événements C#, Unity Test Framework, `.meta` toujours dans Git.

**Godot** : une scène et son script côte à côte par sujet, Resources pour les données, signals pour annoncer, autoloads rares, noms en `snake_case`.

**Roblox** : `ServerScriptService`, `ReplicatedStorage` et client bien séparés, ModuleScripts, Rojo pour travailler avec Git, StyLua et Selene ; le serveur décide toujours.

**Web** : `src/` par sujet, TypeScript strict, ESLint, Prettier, scripts dans `package.json` à la place du Makefile.

**Blender et Blender MCP** : scripts Python séparés de la scène, fonctions sans dépendre de la sélection, noms d'objets réguliers, version de Blender notée.

## Prêt pour d'autres devs
- [ ] Le projet est sur un dépôt privé et rien d'important ne manque dans Git
- [ ] Aucun mot de passe, e-mail ni chemin personnel ne part
- [ ] Le README a été suivi sur un autre PC ou un autre dossier
- [ ] Les commandes pour compiler et tester marchent
- [ ] ARCHITECTURE dit où ajouter une nouvelle fonction
- [ ] Les licences des assets permettent de les partager avec l'équipe
- [ ] Trois petites tâches sont prêtes pour un nouveau dev

Boucle équipe conseillée (niveau 3) : `audit architecture` → `1 action validée` → `tests / CI` → relecture adversariale avec [QA Red Team Agent](https://github.com/Paria-hub/qa-red-team-agent) → fusion.

Pour générer un schéma Mermaid uniquement à partir des vraies dépendances du projet (Unreal `*.Build.cs` ou Unity `*.asmdef`), lancer en lecture seule le script `arch_graph.py`, au chemin donné dans `SKILL.md` (cas « Architecture »), suivi de `chemin/du/projet --internal-only`. Sous Windows, la commande est `python` ; ailleurs, `python3`.

## Sources
À relire en cas de doute ou de nouvelle version :
[Règles C++ d'Epic](https://dev.epicgames.com/documentation/en-us/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine) ·
[Modules Unreal](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-modules) ·
[Subsystems](https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-subsystems-in-unreal-engine) ·
[Data Validation](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine) ·
[Style des assets UE5](https://github.com/Allar/ue5-style-guide) ·
[Relecture chez Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) ·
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
[Commentaires de code](https://stackoverflow.blog/2021/12/23/best-practices-for-writing-code-comments/)
