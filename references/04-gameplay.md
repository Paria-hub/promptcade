# 04 · Gameplay : sensations, combat, IA, physique, systèmes, réseau

Les chiffres sont des points de départ à régler en jouant.

## Game feel
- game juice : tous les petits retours qui rendent vivant
- hit stop : gel de 50 à 100 ms à l'impact
- screen shake : secousse courte qui décroît
- trauma-based camera shake : intensité cumulée puis au carré, plus naturel
- directional camera kick : la caméra part dans le sens du coup
- controller haptics / rumble : vibration différente par action
- adaptive triggers : gâchettes à résistance (DualSense)
- input buffering : garde un appui fait trop tôt (100 à 150 ms)
- coyote time : saut encore possible après le bord (80 à 120 ms)
- jump apex hang : gravité réduite au sommet
- variable jump height : appui court = petit saut
- fast fall gravity : on retombe plus vite qu'on ne monte
- corner correction : décale le perso qui tape un coin
- acceleration and deceleration curves : démarrage et arrêt réglés
- input latency : délai entre bouton et action
- responsive controls : le jeu répond dès l'appui
- slow motion beat : ralenti sur un moment fort
- time dilation : vitesse du temps modifiable
- tween animation : interpolation d'interface ou d'objet
- number pop : chiffre qui grossit puis revient
- feedback layering : visuel + son + vibration ensemble
- tunable constants : réglages en haut du fichier

## Combat
- combat feedback : l'ensemble des retours d'un coup
- light and heavy attacks : rapide ou puissante
- full combo string : enchaînement complet avec coup final
- combo finisher : dernier coup spectaculaire
- startup / active / recovery frames : préparation, dégât, récupération
- animation canceling : couper la récupération par une autre action
- cancel window : moment où c'est permis
- attack assist : petit glissement vers la cible
- soft lock targeting : cible choisie selon la direction
- hitbox and hurtbox : zone qui frappe, zone touchée
- raycast hitboxes : rayons le long de la lame
- swept collision detection : ne rate pas les coups rapides
- invincibility frames : instants invulnérables
- dodge roll : esquive
- perfect dodge : esquive au dernier moment, récompensée
- parry window : parade au bon moment (100 à 200 ms)
- guard break : casser la garde
- poise / stagger system : résistance avant de chanceler
- knockback : recul
- launcher and juggle : projeter et garder en l'air
- hit reaction : l'ennemi réagit selon l'angle
- dummy reaction : mannequin d'entraînement qui réagit
- damage numbers : dégâts affichés
- critical hit feedback : coup critique bien distinct
- telegraphed attacks : attaque annoncée avant de partir
- attack token system : les ennemis attaquent chacun leur tour
- stamina management : endurance
- status effects : poison, feu, gel
- elemental reactions : combinaisons d'éléments
- ability cooldowns : temps de recharge
- charge attack : attaque chargée
- execution / finisher kill : mise à mort scénarisée
- damage falloff : dégâts réduits avec la distance
- headshot multiplier : bonus à la tête
- kill confirm feedback : son et signe distincts à l’élimination

## Tir
- hitscan weapon : touche instantanée
- projectile ballistics : balle avec vitesse et chute
- recoil pattern : recul apprenable
- bullet spread bloom : précision qui baisse en tirant
- aim down sights : visée
- aim assist friction : visée ralentie sur la cible
- hit marker : croix à la touche
- bullet penetration : traverse les matériaux
- reload cancel : annuler le rechargement
- weapon attachments : accessoires modifiant l'arme
- time to kill (TTK) : temps moyen pour éliminer
- shell ejection : douilles éjectées

## Déplacement
- kinematic character controller : déplacement précis par code
- slope handling : gestion des pentes
- step offset : monter les marches
- double jump : second saut en l'air
- air dash : ruée aérienne
- wall run : course sur mur
- wall jump : saut contre mur
- slide and momentum : glissade qui garde la vitesse
- bunny hopping : enchaîner les sauts pour accélérer
- grappling hook : grappin
- rope swing physics : balancement
- climbing system : escalade
- gliding : planer
- swimming controller : nage
- mount system : monture
- grid-based movement : case par case
- camera-relative movement : direction selon la caméra
- traversal flow : enchaîner sans s'arrêter

## IA des ennemis et PNJ
- finite state machine : états patrouille, poursuite, attaque
- behavior tree : décisions en arbre
- utility AI : chaque action a un score
- GOAP : l'IA planifie ses étapes
- hierarchical task network : plans composés de sous-tâches
- blackboard : mémoire partagée de l'IA
- navigation mesh : surface praticable
- A* pathfinding : plus court chemin
- flow field pathfinding : guide des centaines d'unités
- steering behaviors : fuir, suivre, contourner
- boids flocking : bancs et nuées
- RVO local avoidance : ne pas se rentrer dedans
- perception system : vue, ouïe, mémoire
- vision cone : champ de vision visible
- last known position : cherche où il t'a vu
- alert states : calme, suspicion, alerte
- squad tactics : contournement et tir de couverture
- cover system : choix d'un abri
- AI director : rythme et difficulté automatiques
- group aggro : l'appel aux alliés
- daily schedule NPC : routine horaire
- traffic AI : voitures, feux, priorités
- lane graph : réseau de voies
- pedestrian system : piétons, trottoirs, passages
- boss phases : comportement par palier de vie
- LLM-driven NPC dialogue : dialogue généré, à encadrer

## Physique
- rigid body physics : objets solides
- rigid-body dynamics : dynamique des corps rigides (chocs, bascules, effondrements)
- soft body physics : objets mous
- fixed timestep simulation : physique stable
- physics interpolation : évite les saccades visuelles
- collision layers : qui touche qui
- continuous collision detection : objets rapides ne traversent pas
- compound colliders : plusieurs formes simples
- convex decomposition : découper une forme complexe
- physics material friction : glisse et rebond
- joints and constraints : charnières, cordes, ressorts
- Verlet rope : corde simple et stable
- fracture simulation : casse en morceaux
- debris pooling : débris recyclés
- impulse force : poussée instantanée
- raycast suspension : voiture par rayons
- tire friction curve : adhérence des pneus
- arcade drift model : dérapage facile
- gravity manipulation : gravité modifiable
- fluid simulation : liquide simulé
- wind force field : zone de vent

## Level design et monde
- core gameplay loop : ce que le joueur répète
- critical path : chemin principal
- golden path signposting : guider sans flèche
- landmark navigation : grand repère visible de loin
- vista reveal : dévoiler un panorama
- gating and keys : bloqué jusqu'à un pouvoir
- shortcut unlock : raccourci vers le départ
- pacing curve : tension puis repos
- safe room : lieu de repos
- encounter design : combats composés avec soin
- arena sightlines : lignes de vue
- verticality : jouer sur les hauteurs
- affordance : l'objet montre son usage
- teach-test-twist : montrer, tester, surprendre
- points of interest density : un intérêt toutes les 30 à 60 s
- procedural generation : contenu créé par règles
- seeded randomness : même graine, même monde
- wave function collapse : assembler des tuiles compatibles
- binary space partitioning dungeon : salles par découpage
- cellular automata caves : grottes organiques
- Poisson disk sampling : placement naturel sans paquets
- graph-based dungeon layout : plan logique puis salles
- chunk-based world : monde par blocs
- fog of war : carte cachée
- day-night gameplay change : la nuit change les règles
- hub world : lieu central
- fast travel : voyage rapide

## Progression et économie
- meta progression : gains gardés entre parties
- skill tree : arbre de compétences
- XP curve : courbe d'expérience
- loot table : probabilités d'objets
- rarity tiers : commun à légendaire
- pity system : récompense garantie après malchance
- power scaling : montée en puissance contrôlée
- build diversity : plusieurs styles viables
- item synergy : objets qui se renforcent
- risk-reward choice : plus de danger, plus de gain
- currency sinks : dépenses qui évitent l'inflation
- crafting recipes : fabrication
- inventory grid : inventaire en cases
- quest system : missions et objectifs
- branching narrative : histoire à choix
- dialogue tree : dialogue à branches
- achievement system : succès
- daily rewards : récompenses quotidiennes
- battle pass : progression saisonnière
- dynamic difficulty adjustment : difficulté adaptée
- New Game Plus : recommencer plus fort
- permadeath : mort définitive
- save system : sauvegarde avec version

## Architecture du code
- entity component system (ECS) : données séparées des systèmes
- component-based architecture : petits scripts combinables
- data-driven design : réglages hors du code
- event bus : systèmes qui communiquent sans dépendre
- observer pattern : réagir à un changement
- command pattern : actions annulables
- service locator : accès aux services globaux
- deterministic simulation : mêmes entrées, même résultat
- dependency injection : dépendances fournies de l'extérieur
- vertical slice : un petit morceau fini à 100 %
- minimum viable game : version jouable la plus simple
- debug overlay : infos de test à l'écran
- cheat console : commandes de test
- automated playtest : tests joués automatiquement
- telemetry events : mesure du comportement joueur
- mod support : contenu ajouté par la communauté

## Multijoueur
- dedicated server : serveur séparé
- listen server : un joueur héberge
- server-authoritative : le serveur décide, anti-triche
- client-side prediction : réponse immédiate en local
- server reconciliation : correction après réponse du serveur
- entity interpolation : autres joueurs fluides
- lag compensation : le serveur remonte le temps pour juger un tir
- rollback netcode : revient en arrière et rejoue, idéal combat
- lockstep networking : tous simulent les mêmes ordres, idéal RTS
- delta compression : n'envoyer que les changements
- snapshot replication : états envoyés régulièrement
- interest management : n'envoyer que le proche
- network tick rate : mises à jour par seconde
- matchmaking : regrouper les joueurs
- skill-based rating : classement par niveau
- lobby system : salon d'attente
- reconnect handling : retour après coupure
- rate limiting : limite les abus d'envoi
- anti-cheat validation : vérifie vitesse, position, dégâts
- asynchronous multiplayer : jouer en décalé
- couch co-op split-screen : écran partagé

## Interface et accessibilité
- diegetic UI : interface dans le monde
- HUD minimalism : seulement l'utile
- radial menu : roue de sélection
- contextual prompts : touche affichée au bon moment
- UI micro-interactions : survol, appui, retour
- skeuomorphic UI : interface qui imite un objet
- glassmorphism panel : panneau verre flouté
- safe area : marges mobile et TV
- responsive layout : s'adapte à l'écran
- controller navigation : menus à la manette
- input remapping : touches modifiables
- onboarding tutorial : apprendre en jouant
- colorblind mode : modes daltonien
- subtitle options : taille et fond des sous-titres
- reduced motion option : moins de secousses
- difficulty modifiers : aides réglables
- localization-ready text : textes traduisibles
- damage direction indicator : d'où vient le coup
- minimap and compass : se repérer
- loading screen tips : astuces de chargement

## Combat au sabre
- directional slashing : coup selon la direction choisie
- stance system : gardes avec forces et faiblesses
- posture bar : jauge d'équilibre à briser
- blade clash : lames qui se bloquent
- riposte window : contre après une parade
- iaido quick draw : coup en dégainant
- charge and release strike : garder puis relâcher
- feint attack : fausse attaque
- lunge distance : portée du pas d'attaque
- weapon reach zones : distance idéale de chaque arme
- block stamina drain : bloquer fatigue
- sheathed sword counter : contre en position rangée
- target dismount or disarm : désarmer l'adversaire
- cut direction hit reaction : réaction selon le sens du coup
- one-hit duel mode : un coup suffit

## Combat de plus
- input priority rules : quelle action gagne
- attack magnetism range : distance d'aide à la cible
- hit confirm window : temps pour enchaîner
- armor frames : on encaisse sans être coupé
- damage types : tranchant, perçant, contondant
- hit zone multipliers : dégâts selon la partie du corps
- enemy recovery opening : moment pour punir
- off-screen attack warning : alerte hors écran
- enemy spacing ring : ennemis placés autour du joueur
- group combat pacing : 1 ou 2 attaquants à la fois
- boss vulnerability phase : moment où il est faible
- combat arena lock : portes fermées pendant le combat
- training mode options : mannequin réglable
- damage formula : calcul clair des dégâts
- time-to-first-hit : délai avant le premier coup

## Sensations de plus
- anticipation frames : petite préparation avant l'action
- landing recovery : flexion à la réception
- camera recoil recovery : retour de caméra
- micro freeze on parry : gel court sur parade
- frame-rate independent smoothing : même douceur à tout fps
- aim smoothing : visée adoucie
- stick dead zone : zone morte du stick
- input latency test : mesurer bouton vers écran
- controller vibration curve : vibration qui monte et descend
- satisfying destruction : casse agréable
- reward timing : récompense juste après l'effort
- sound-visual sync : son et image ensemble
- button hold progress : rond qui se remplit

## IA de plus
- hearing radius : distance d'écoute
- suspicion meter : doute qui monte
- search pattern : fouille d'une zone
- call for help : appel de renfort
- retreat threshold : fuite à faible vie
- flank decision : choix de contourner
- strafe around target : tourner autour du joueur
- reaction delay : temps humain avant de réagir
- aim error curve : précision imparfaite
- companion follow behavior : allié qui suit sans gêner
- crowd panic : foule qui fuit
- NPC memory flags : le PNJ se souvient
- faction reputation : relations entre groupes
- off-mesh links : sauts et échelles pour l'IA
- AI debug drawing : voir ce que pense l'IA

## Systèmes de jeu
- interaction system : ramasser, ouvrir, parler
- inventory stacking : objets empilés
- equipment slots : cases d'équipement
- quick slots : objets rapides
- vendor and shop system : marchand
- currency types : monnaies
- objective tracker : objectif affiché
- checkpoint system : points de reprise
- autosave timing : sauvegarde au bon moment
- pause and time stop : pause propre
- settings menu : image, son, commandes
- game state manager : menu, jeu, pause, fin
- scene transition : fondu entre lieux
- event trigger volumes : zone qui déclenche
- cooldown indicator : recharge visible
- weather gameplay effects : la pluie change le jeu
- photo journal : carnet de découvertes
- codex and lore entries : fiches d'univers

## Qualité du code
- single responsibility scripts : un script, un rôle
- no magic numbers : valeurs nommées
- null safety checks : éviter les plantages
- interface-based damage : tout objet peut être touché
- pooled spawner : apparition sans création coûteuse
- unit tests for rules : tester calculs et règles
- reproducible bug steps : étapes pour refaire le bug
- crash logging : garder une trace des erreurs
- feature flag : activer ou couper une fonction
- version control commits : petites étapes sauvegardées
- save file migration : anciennes sauvegardes encore lisibles
- exploit prevention : empêcher la triche simple

## Équivalences par logiciel

Blender et Blender MCP ne servent pas au gameplay : ils fournissent modèles, squelettes et animations.

| Besoin | Unity | Unreal | Roblox |
|---|---|---|---|
| Déplacement | CharacterController ou Rigidbody | Character Movement Component | Humanoid |
| Entrées | Input System | Enhanced Input | InputAction, ContextActionService |
| Zone de coup | Physics.OverlapSphere, SphereCast | Sphere Trace, Box Trace | GetPartBoundsInBox, Raycast |
| Gel d'impact | Animator.speed, ou Time.timeScale en solo | Custom Time Dilation | AnimationTrack:AdjustSpeed |
| Secousse | Cinemachine Impulse | Camera Shake | CFrame de caméra par script |
| Évènement d'animation | Animation Event | Anim Notify | GetMarkerReachedSignal |
| Capacités | ScriptableObject | Gameplay Ability System | ModuleScript |
| IA | Behavior, NavMeshAgent | StateTree, Behavior Tree | PathfindingService et états |
| Données | ScriptableObject | Data Asset, Data Table | ModuleScript, Attributes |
| Sauvegarde | fichier JSON | SaveGame | DataStoreService |
| Interface | UI Toolkit, uGUI | UMG | ScreenGui |
| Réseau | Netcode for GameObjects | Replication | RemoteEvent, serveur obligatoire |
