# 20 · Mémoire par projet

But : ne pas redemander les mêmes choses, garder le même style d'un prompt à l'autre et économiser des tokens.

## Où
Un seul fichier `PROMPTCADE.md`, à la racine du projet de jeu. Un projet = une mémoire. Ne jamais mélanger deux jeux.

## Quand la lire
Au début de chaque demande faite dans un projet : si le fichier existe, le lire en premier. Ses choix passent avant les réglages par défaut du lexique. La demande du moment passe avant la mémoire.

## Quand l'écrire
- Première fois : proposer de créer le fichier, attendre le oui.
- Ensuite : ajouter seulement ce que l'utilisateur a décidé ou validé, en une ligne datée, et le dire.
- Un choix qui change : remplacer l'ancienne ligne, noter l'ancien choix dans « Abandonné ».
- Un prompt qui a donné un bon résultat, confirmé par l'utilisateur : le ranger dans « Prompts qui ont marché ».
- Un essai raté : noter la cause dans « À éviter ».
- Garder moins de 120 lignes : résumer les vieilles lignes.

Avant chaque écriture, si le projet est dans Git, vérifier que la mémoire reste sur l'ordinateur :
1. `git ls-files -- PROMPTCADE.md` : si le fichier sort, Git le suit déjà. Prévenir et demander quoi faire, sans rien changer seul.
2. Sinon, `git check-ignore -v PROMPTCADE.md` : si une règle sort, il est déjà exclu.
3. Sinon, proposer d'ajouter `PROMPTCADE.md` au fichier donné par `git rev-parse --git-path info/exclude` (en général `.git/info/exclude`). Après le oui, l'ajouter sans toucher aux autres lignes, puis refaire l'étape 2.

Cette exclusion ne vaut que pour ce dossier : la refaire dans chaque nouveau clone. Si l'utilisateur la refuse, dire que le fichier peut partir au prochain commit et demander s'il faut quand même l'écrire.

## Ne jamais y mettre
Mot de passe, clé, adresse, information personnelle, supposition non validée, texte entier déjà présent dans un autre fichier du projet. Mettre un lien à la place.

## Si le projet a déjà des règles
Lire aussi `CLAUDE.md` et la documentation du projet. Ne rien recopier et ne pas les contredire. S'il y a conflit, demander.

## Modèle à copier

```
# Mémoire Promptcade : NOM DU JEU
Mis à jour : AAAA-MM-JJ

## Identité
- Pitch :
- Genre :
- Moteur et version :
- Plateformes et images par seconde :
- Solo ou multijoueur :

## Style
- Style principal :
- Ambiance :
- Palette (codes couleur) :
- Référence principale (décrite avec des mots) :
- Interdits visuels :

## Réglages validés
| Élément | Valeur | Date |
|---|---|---|
| hit stop léger | 60 ms | |

## Décisions
- AAAA-MM-JJ :

## Déjà fait
- 

## Prochaine étape
- 

## Packs utilisés
Voir CREDITS.md

## Prompts qui ont marché
- AAAA-MM-JJ, niveau, sujet, prompt ou lien, pourquoi c'était bon :

## À éviter
- 

## Abandonné
- 
```

## Niveau préféré
Si l'utilisateur prend souvent le même niveau, le noter dans « Identité » et l'utiliser par défaut dans ce projet.
