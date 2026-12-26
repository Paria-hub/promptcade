# 10 · Interface et menus

À compléter avec `04-gameplay.md` › Interface et accessibilité. Ordre conseillé : liste des infos, plan gris, navigation, style, animation, son.

## Conception
- UI flow map : plan de tous les écrans et de leurs liens
- grey wireframe : écran en blocs gris avant le style
- information priority : l'essentiel en premier
- three-second read : écran compris en 3 secondes
- progressive disclosure : montrer les détails seulement au besoin
- one primary action per screen : un seul bouton principal
- consistent button placement : valider et retour toujours au même endroit
- non-diegetic HUD : interface classique collée à l'écran
- spatial UI : infos placées dans le monde
- meta UI effect : écran taché, fissuré ou givré
- UI style kit : boutons, panneaux et couleurs réunis
- design tokens : couleurs, tailles et marges nommées
- 8-point spacing grid : marges régulières
- typographic scale : 4 ou 5 tailles de texte, pas plus
- readable font pairing : une police de titre, une de texte
- text contrast ratio : texte lisible, 4,5:1 minimum
- icon plus label : icône accompagnée d'un mot
- icon silhouette consistency : même trait pour toutes les icônes

## HUD
- health bar with delayed damage : la perte se vide en retard
- segmented health bar : vie par blocs
- stamina ring : cercle d'endurance près du perso
- ammo counter : munitions
- ability icons with cooldown sweep : recharge en cercle
- boss health bar : grande barre avec nom et phases
- enemy nameplate : nom et vie au-dessus de l'ennemi
- crosshair feedback : viseur qui réagit
- lock-on reticle : marque sur la cible
- combo counter : nombre de coups
- objective marker : repère de mission
- off-screen indicator : flèche vers ce qui est hors écran
- HUD auto-hide : l'interface disparaît au calme
- pickup notification stack : objets ramassés, en liste courte
- toast message : petit message temporaire
- damage vignette direction : bord coloré du côté du coup
- customizable HUD : taille et place réglables

## Écrans et menus
- animated title screen : écran titre vivant
- 3D menu background scene : décor du jeu derrière le menu
- press any key flow : entrée simple
- pause menu with blur : pause sur fond flouté
- settings with live preview : réglage visible tout de suite
- save slot screen : sauvegardes avec image et date
- character select screen : choix du perso
- level select map : choix du niveau sur une carte
- skill tree screen : arbre avec liens lisibles
- quest log screen : missions triées
- shop screen with comparison : ancien et nouvel objet côte à côte
- results screen : bilan de fin
- game over and quick retry : recommencer en un bouton
- loading screen with progress : vraie progression
- credits screen : générique
- confirmation dialog : demander avant une action grave

## Inventaire
- drag and drop slots : déplacer à la souris
- item tooltip : fiche au survol
- stat comparison arrows : flèches vert et rouge
- sort and filter : trier et filtrer
- item rarity frame : bord coloré par rareté
- 3D item inspection : tourner l'objet
- equip paper doll : silhouette avec les équipements
- context menu actions : utiliser, jeter, donner
- new item badge : point sur le nouvel objet
- auto-stack and quick transfer : rangement rapide

## Navigation et états
- focus state : élément sélectionné bien visible
- hover, pressed and disabled states : états du bouton
- focus memory : le menu se souvient de la sélection
- bumper tab switching : onglets avec LB et RB
- back button consistency : retour qui marche partout
- input device icon swap : icônes clavier ou manette automatiques
- hold to confirm : maintenir pour valider
- cursor lock handling : souris libérée dans les menus
- modal focus trap : on ne sort pas de la fenêtre ouverte

## Animation et son d'interface
- staggered entrance : éléments qui arrivent un par un
- 150 to 250 ms transitions : transitions rapides
- button scale feedback : bouton qui réagit
- panel slide and fade : panneau qui glisse
- number count-up : chiffre qui monte
- shine sweep : reflet qui traverse le bouton
- UI particle burst : petites particules de récompense
- ink brush reveal : menu qui apparaît au pinceau
- parallax menu layers : profondeur dans le menu
- low-latency UI sound : son dès l'appui

## Technique et qualité
- UI scaling by resolution : du 720p à la 4K
- ultrawide support : écran 21:9
- canvas splitting : séparer ce qui bouge et ce qui est fixe
- UI object virtualization : longues listes légères
- UI data binding : l'interface suit les données
- text overflow handling : texte trop long géré
- placeholder text removal : plus de faux texte à la fin
- screen reader labels : noms lisibles à voix haute
- text size option : texte agrandissable
- screenshot test per resolution : vérifier chaque format

## Équivalences par logiciel

| Besoin | Unity | Unreal | Roblox |
|---|---|---|---|
| Système | UI Toolkit ou uGUI | UMG, Common UI | ScreenGui |
| Style | USS ou prefabs | styles et widgets réutilisables | UICorner, UIStroke, UIGradient |
| Mise en page | Flexbox ou Layout Group | Horizontal et Vertical Box | UIListLayout, UIGridLayout |
| Taille d'écran | Panel Settings ou Canvas Scaler | DPI Scaling | UIScale, UIAspectRatioConstraint |
| Animation | transitions USS, tweens | UMG Animation | TweenService |
| Données | Runtime Binding | UMG Viewmodel | Attributes et évènements |
| Dans le monde | World Space | Widget Component | BillboardGui, SurfaceGui |
| Objet 3D dans un menu | Render Texture | Scene Capture | ViewportFrame |
| Manette | Input System UI | Common UI | GuiService |

Blender et Blender MCP : rendre les icônes d'objets, les fonds de menu et les cadres 3D en PNG transparent.

## Outils gratuits
Vérifiés le 26/12/2026.

| Outil | Usage | Licence |
|---|---|---|
| [game-icons](https://github.com/game-icons/icons) | Milliers d'icônes de jeu | CC BY 3.0, crédit obligatoire |
| [Lucide](https://github.com/lucide-icons/lucide) | Icônes simples de menu | ISC |
| [Kenney UI Pack](https://kenney.nl/assets/ui-pack) | Boutons et panneaux | CC0 |
