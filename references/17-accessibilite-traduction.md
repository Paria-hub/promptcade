# 17 · Accessibilité et traduction

Prévoir les deux dès le début : les ajouter à la fin coûte beaucoup plus cher.
Références : [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/gaming/accessibility/guidelines) et [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/).
À compléter avec `04-gameplay.md` › Interface et accessibilité et `16-production-sortie.md` › Accessibilité à prévoir.

## Voir
- never color alone : couleur plus forme ou texte
- enemy highlight option : ennemis entourés
- UI background opacity : fond derrière le texte
- camera shake slider : force de 0 à 100 %
- motion blur toggle : flou désactivable
- flash intensity slider : flashs adoucis
- field of view slider : champ réglable contre la nausée
- menu narration : menus lus à voix haute
- audio navigation cues : sons qui guident
- crosshair customization : viseur taille et couleur

## Entendre
- closed captions : paroles et sons importants écrits
- speaker name in subtitles : qui parle
- sound direction indicator : d'où vient le son
- separate volume sliders : voix, musique, effets
- caption line length limit : deux lignes au maximum
- key info never audio-only : jamais seulement par le son

## Bouger
- full control remapping : toutes les touches modifiables
- alternative to button mashing : maintenir au lieu de marteler
- aim assist strength slider : aide réglable
- hold and toggle options : choix pour courir, viser, bloquer
- timing window extension : plus de temps pour réagir
- stick sensitivity and inversion : sticks réglables
- auto-run option : avancer sans maintenir
- multiple input devices at once : deux appareils ensemble

## Comprendre
- objective reminder : revoir le but à tout moment
- plain language text : phrases simples
- replayable tutorial : tutoriel à revoir
- practice space without penalty : essayer sans perdre
- game speed option : ralentir le jeu
- skip puzzle option : passer une énigme
- content warnings : prévenir des sujets durs
- pause anywhere : pause possible partout
- save anywhere option : quitter sans perdre

## Méthode d'accessibilité
- accessibility menu at first launch : options dès le premier écran
- presets by need : vue, audition, moteur
- accessibility feature list : options annoncées sur la page du jeu
- test with disabled players : essayer avec les personnes concernées

## Préparer la traduction
- string externalization : aucun texte dans le code
- string table : tableau clé et langues
- no text baked in images : texte jamais dessiné dans l'image
- full sentences, no concatenation : pas de phrases en morceaux
- named placeholders : {playerName} plutôt que {0}
- plural rules : pluriels selon la langue
- grammatical gender variants : masculin et féminin
- translator context notes : note et capture pour chaque texte
- character limit per string : longueur maximale
- text expansion allowance : 20 à 35 % de place en plus
- glossary and term base : mêmes mots partout
- do-not-translate list : noms à garder
- locale-aware formatting : dates, nombres, monnaies
- language selector in own language : « Français », « 日本語 »

## Affichage des langues
- font fallback chain : police de secours
- CJK font coverage : chinois, japonais, coréen
- right-to-left layout : arabe et hébreu en miroir
- accent and diacritics check : é, ñ, ü bien affichés
- line break rules : coupure correcte
- dynamic font atlas : lettres chargées au besoin

## Tester la traduction
- pseudo-localization : fausse langue pour voir les défauts
- linguistic QA in game : relire dans le jeu
- missing key detection : texte oublié signalé
- machine translation draft : brouillon par IA, relu par un humain
- cultural adaptation : blagues et symboles adaptés
- voice language separate from text : voix et texte réglés à part
- language priority by audience : choisir les langues utiles

## Équivalences par logiciel

| Besoin | Unity | Unreal | Roblox | Godot | Web |
|---|---|---|---|---|---|
| Textes traduits | Localization package | Localization Dashboard | LocalizationTable | TranslationServer, CSV ou PO | i18next ou fichiers JSON |
| Fausse langue | Pseudo-Localization | à prévoir par script | langue de test | pseudolocalisation du projet | langue de test |
| Polices | TextMeshPro, polices de secours | Composite Font | polices intégrées | polices de secours | font-family |
| Touches modifiables | rebinding de l'Input System | Enhanced Input | InputAction | InputMap | par script |
| Sous-titres | texte UI | Subtitles | TextLabel | Label | HTML |
| Lecture d'écran | à vérifier selon la version | à vérifier selon la version | limité | AccessibilityServer | HTML et ARIA pour les menus |

Blender et Blender MCP : textures sans texte, panneaux avec texte séparé pour pouvoir le traduire.
