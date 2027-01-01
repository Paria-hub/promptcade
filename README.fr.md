<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/prompt-dark.svg">
  <img src="./assets/prompt-light.svg" width="100%" alt="Promptcade">
</picture>

# Promptcade

**🌍 Lire cette page en**

| [🇬🇧 English](README.md) | **🇫🇷 Français** |
|:-:|:-:|

**Tu décris ton idée de jeu avec des mots simples. Promptcade trouve les bons termes techniques et écrit le prompt.** C'est un skill pour Claude Code, de l'idée à la sortie du jeu, avec Unity, Unreal, Blender, Blender MCP, Roblox, le web, Godot ou nanos world (Lua).

**Statut** : PRE ALPHA TEST · **Dépendances** : aucune · **Licence** : MIT

**Expliqué en français ou en anglais, au choix.** Les mots-clés sont toujours en anglais. Promptcade répond dans la langue où tu écris, ou dans celle que tu choisis avec `/promptcade langue français` ou `/promptcade langue anglais`. Tout le lexique existe dans les deux langues : [`references`](references) en français, [`references/en`](references/en) en anglais.

Les modèles de prompts sont des points de départ, pas encore éprouvés. Les retours sont bienvenus.

## Exemple

Tu écris, dans un projet Unity :

```
/promptcade fort quand je tape avec mon sabre c'est mou
```

Promptcade cherche ce qui manque, le classe par priorité et t'explique chaque mot :

| Priorité | Mot-clé | Ce que ça change à l'écran |
|---|---|---|
| 1 | hit stop | Le jeu se fige un instant à l'impact : le coup paraît lourd |
| 1 | swept collision detection | Une lame rapide ne traverse plus l'ennemi |
| 1 | hit reaction | L'ennemi recule dans le sens du coup |
| 2 | trauma-based camera shake | L'écran tremble un court instant, puis se calme |
| 2 | hit sparks | Des étincelles partent du point touché |
| 2 | layered sound design | Souffle, choc et résonance forment un son riche |
| 3 | slash trail | Un arc court suit la lame |
| 3 | input buffering | Un appui fait un peu trop tôt compte quand même |

Puis il écrit le prompt, prêt à copier :

```text
OBJECTIF : chaque coup de sabre doit paraître lourd et précis.
CONTEXTE : Unity [version], [URP ou HDRP]. Le joueur et l'ennemi existent dans [scène]. Ne modifie que [scripts autorisés].
TECHNIQUE :
- Swept collision detection : Physics.SphereCast le long de la lame, active seulement pendant les active frames, avec Animation Event.
- Hit stop : 70 ms, en ralentissant l'Animator des deux persos, pas tout le jeu.
- Hit reaction : direction selon le sens du coup.
- Trauma-based camera shake : Cinemachine Impulse, 0,15 s qui décroît, force réglable de 0 à 100 % dans les options.
- Hit sparks : 12 particules orientées selon la normale de l'impact, en object pooling.
- Layered sound design : souffle, choc, résonance, hauteur aléatoire de ±7 %.
- Slash trail : Trail Renderer de 0,12 s, pendant l'attaque seulement.
- Input buffering : 120 ms pour enchaîner.
CONTRAINTES : 60 images par seconde avec 10 ennemis, réglages regroupés dans un ScriptableObject. Uniquement des outils et assets gratuits, licence vérifiée.
Vérifie la version des packages avant de coder. Lance la scène, regarde une capture au moment de l'impact, corrige.
FINI QUAND : un coup ne touche qu'une fois par attaque ; gel, secousse, étincelles et son arrivent ensemble ; aucun coup rapide ne traverse l'ennemi ; à 0 % de secousse, la caméra reste fixe et l'impact reste lisible ; aucune erreur dans la console.
```

Cet exemple vient d'un [modèle du lexique](references/19-exemples-prompts.md). Il n'a pas encore été testé dans un jeu. Dans ton projet, Promptcade remplit les crochets avec ce qu'il trouve, et ton résultat sera différent.

## Installation

Il faut [Claude Code](https://code.claude.com/docs).

Windows (PowerShell) :

```powershell
git clone https://github.com/Paria-hub/promptcade "$env:USERPROFILE\.claude\skills\promptcade"
```

macOS et Linux :

```bash
git clone https://github.com/Paria-hub/promptcade ~/.claude/skills/promptcade
```

Ouvre ensuite une nouvelle session et tape `/promptcade`.

### Mise à jour

Windows (PowerShell) :

```powershell
git -C "$env:USERPROFILE\.claude\skills\promptcade" pull
```

macOS et Linux :

```bash
git -C ~/.claude/skills/promptcade pull
```

Ton fichier `preferences.md` reste en place.

## Commandes

| Commande | Effet |
|---|---|
| `/promptcade [idée]` | Choisit le niveau et écrit le prompt |
| `/promptcade projet [idée]` | Lance un projet : plan, dossiers, chats, notes |
| `/promptcade aide [besoin]` | Aide sur un projet déjà commencé |
| `/promptcade categorie [nom]` | Relit plusieurs chats du même projet et propose la suite |
| `/promptcade suite` | Fait la prochaine étape |
| `/promptcade lot` | Enchaîne plusieurs petites étapes |
| `/promptcade valide` | Enregistre l'étape validée |
| `/promptcade bilan` | Résume où en est le projet |
| `/promptcade studio [fonction]` | Fait passer une fonction importante par le design, l'art, le code, le son et la QA, une porte à la fois |
| `/promptcade architecture [audit, docs, makefile…]` | Rend le code et le projet lisibles pour d'autres devs (Unreal et C++ pour l'instant) |
| `/promptcade court` | Il parle trop ? Réponses plus courtes ; `normal` pour revenir |
| `/promptcade langue [français ou anglais]` | Choisit la langue des explications |

Les noms anglais marchent aussi : `project`, `help`, `category`, `next`, `batch`, `approve`, `status`, `studio`, `architecture`, `short`, `normal`, `language`.

La création et la lecture de plusieurs chats demandent l'application Claude. Ailleurs, Promptcade donne la liste et les messages à coller.

### Flux de `/promptcade architecture`

![Schéma du flux /promptcade architecture (en anglais)](assets/architecture-flow-en.png)

## Les 5 niveaux

| Niveau | Pour quoi | Mots-clés |
|---|---|---|
| Faible | Petite retouche | 2 à 4 |
| Moyen | Améliorer un effet | 4 à 7 |
| Fort | Une fonctionnalité complète | 8 à 12 |
| Très fort | Un système entier | 12 à 16 |
| Max fort | La base d'un jeu, en plusieurs prompts | 16 à 22 |

Sans précision, Promptcade prend le niveau le plus bas qui suffit, pour économiser des tokens.

## Ce qu'il contient

- **Plus de 2 900 mots-clés expliqués** : styles, rendu, personnages, gameplay, effets, audio, maps, interface, histoire, véhicules, mobile, multijoueur, accessibilité, traduction, production
- **Un cerveau** qui relie les mots simples aux termes pros et les sujets entre eux
- **40 packs de genres** inspirés des tags Steam
- **Des tableaux d'équivalences** entre logiciels
- **Plus de 250 outils et packs gratuits**, avec leur licence
- **Une mémoire par projet** et des modèles de prompts

## Va bien avec

[QA Red Team Agent](https://github.com/Paria-hub/qa-red-team-agent), du même auteur : Promptcade aide à créer, QA Red Team Agent essaie de casser le résultat avant tes joueurs.

## Outils et packs cités

Promptcade donne seulement des liens : aucun pack n'est inclus ici. Chaque ressource garde sa propre licence, vérifiée le 26 décembre 2026. Relis-la avant de publier ton jeu, et tiens un fichier `CREDITS.md`.

Promptcade n'est affilié à aucun des logiciels, sites ou marques cités.

## Vie privée

- Le `.gitignore` refuse tout fichier qui ne fait pas partie de Promptcade.
- Tes réglages personnels vont dans `preferences.md`, qui reste sur ton ordinateur.
- La trace Obsidian s'écrit seulement après ta validation.

Exemple de `preferences.md` :

```
- Langue : français
- Réponses : courtes
- Pays de vente : France
- Logiciels utilisés : Unity, Blender
- Outils déjà payés : aucun
- Ne pas proposer : VR
```

## Contribuer

Dis ce qui a marché et ce qui a raté : [CONTRIBUTING.md](CONTRIBUTING.md) explique comment, en français ou en anglais.

## Licence

[MIT](LICENSE)
