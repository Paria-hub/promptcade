# 03 · Personnages et animation

## Création du personnage
- character turnaround sheet : face, profil, dos, à donner à l'IA 3D
- concept to 3D pipeline : image, modèle, retopo, UV, rig, animation
- T-pose / A-pose : pose neutre, A-pose meilleure pour les épaules
- head-to-body ratio : 7,5 têtes réaliste, 5 stylisé, 2 à 3 chibi
- base mesh : corps de départ réutilisable
- digital sculpting : sculpture haute définition
- retopology : maillage propre pour l'animation
- animation-ready edge loops : boucles aux coudes, genoux, bouche
- quad-dominant topology : maillage surtout en quads
- polygon budget : nombre de triangles autorisé
- UV unwrapping : dépliage pour les textures
- UDIM tiles : plusieurs textures haute définition
- image-to-3D generation : modèle depuis une image
- modular character system : tête, torse, jambes interchangeables
- character customization : sliders, couleurs, tenues
- body morph sliders : gros, mince, musclé
- skin tone presets : teintes de peau réalistes
- skin pore detail : pores et ridules
- cavity map : creux de peau, moins brillants
- eye shader with parallax iris : œil avec profondeur
- tearline and eye wetness : œil humide, vivant
- teeth and tongue mesh : bouche intérieure pour parler
- strand hair : cheveux mèche par mèche, beau et cher
- hair cards : cheveux en bandes, standard du jeu
- shell fur : fourrure par couches
- peach fuzz : duvet du visage
- layered outfit system : vêtements superposés
- body masking : cacher la peau sous les habits
- cloth simulation : tissu physique
- cape and skirt bones : os simples pour cape et jupe
- battle damage variants : tenue abîmée
- equipment sockets : points d'attache des armes
- faction color coding : couleur par équipe
- creature anatomy : anatomie crédible d'un monstre
- hard-surface armor : armure et mécanique
- VRM avatar : format d'avatar anime portable

## Rig
- rigged character : personnage avec squelette
- skeletal animation : animation par os
- skin weights painting : influence de chaque os
- humanoid skeleton mapping : correspondance avec un squelette standard
- control rig : poignées d'animation
- full body IK : tout le corps s'adapte à une cible
- inverse kinematics : la main ou le pied vise un point
- forward kinematics : rotation os par os
- FK/IK switch : passer de l'un à l'autre
- pole vector : direction du coude ou du genou
- twist bones : évite l'avant-bras en papillote
- corrective blend shapes : corrige épaules et coudes pliés
- morph targets : déformations de visage ou de corps
- ARKit 52 blendshapes : standard des expressions
- facial rig : contrôle du visage
- jiggle bones : rebond des parties molles
- spring bones : cheveux et accessoires souples
- auto-rigging : squelette posé automatiquement
- dual quaternion skinning : torsions sans perte de volume
- root bone : os au sol, porte le déplacement
- ragdoll physics asset : corps mou à la mort

## Principes d'animation
- squash and stretch : écrasement et étirement
- anticipation pose : préparation avant l'action
- follow-through : le mouvement continue après l'arrêt
- overlapping action : les parties bougent en décalé
- secondary motion : cheveux, cape, sac qui suivent
- easing styles : accélération et ralenti (in, out, back, elastic)
- arcs of motion : trajectoires courbes
- strong key poses : poses claires et extrêmes
- weight shift : transfert du poids
- timing and spacing : durée et répartition des images
- moving hold : immobile mais vivant
- staging : action lisible depuis la caméra
- exaggeration : pousser le mouvement
- animation curves polish : nettoyage des courbes

## Animation en jeu
- animation state machine : idle, marche, course, saut
- blend space / blend tree : mélange selon vitesse et direction
- animation layers : tirer en courant
- additive animation : ajoute respiration ou recul
- upper body mask : bras séparés des jambes
- root motion : l'animation déplace le perso
- in-place locomotion : le code déplace le perso
- motion matching : choisit la meilleure pose dans une base
- motion warping : ajuste l'attaque à la distance de la cible
- stride warping : longueur de pas selon la vitesse
- orientation warping : jambes tournées vers la direction
- foot IK placement : pieds posés sur les pentes
- foot sliding fix : supprime le patinage
- foot locking : pied fixe pendant l'appui
- turn-in-place : pivot sur place
- start / stop / pivot transitions : départs et arrêts naturels
- lean into turns : penché dans les virages
- hand IK on weapon : main collée à l'arme
- look-at / head tracking : la tête suit une cible
- aim offset : le buste vise haut et bas
- animation retargeting : réutiliser sur un autre squelette
- motion capture : mouvement d'un vrai acteur
- markerless mocap : capture depuis une vidéo
- text-to-motion : animation depuis une phrase
- mocap cleanup : corriger le bruit de capture
- animation notifies : évènement à une image précise (son, dégât)
- idle breaks : petites animations d'attente
- breathing idle : respiration
- inertialization blending : transition très fluide
- procedural animation : mouvement calculé en direct
- procedural recoil : recul d'arme par code
- weapon sway : l'arme bouge avec la caméra
- active ragdoll : corps physique qui garde l'équilibre
- hit reaction blending : réaction physique mélangée à l'animation
- vault and mantle : franchir et grimper
- ledge grab : s'accrocher au bord
- synchronized takedown : animation à deux (exécution)
- lip sync : lèvres sur la voix
- procedural blinking : clignements naturels
- eye saccades : micro-mouvements des yeux
- vertex animation textures (VAT) : animation en texture, foules énormes
- crowd simulation : foule qui se déplace
- animation compression : clips plus légers
- animation update rate LOD : moins d'images par seconde au loin

## Concept et histoire
- character brief : fiche du perso (rôle, âge, histoire)
- personality archetype : type de caractère (héros, brute, rusé)
- want, need and flaw : désir, besoin, défaut
- expression sheet : planche des émotions
- pose sheet : planche des poses
- height line-up : persos côte à côte, pour les tailles
- callout sheet : zooms sur les détails
- signature prop : objet qui l'identifie
- 60-30-10 color ratio : dosage des 3 couleurs
- costume storytelling : la tenue raconte sa vie
- asymmetrical design : deux côtés différents
- class readability : son rôle se voit tout de suite
- visual character arc : son look change avec l'histoire
- rival contrast design : le rival est son opposé visuel
- cast lineup readability : on distingue tous les persos
- faction uniform variations : même uniforme, détails différents
- NPC variation generator : PNJ tous un peu différents
- visual gear progression : l'équipement montre le niveau

## Visage et peau
- facial asymmetry : visage pas parfait, donc crédible
- wrinkle maps : rides selon l'expression
- skin redness accents : rougeurs, cernes
- freckles and scars mask : taches et cicatrices
- makeup layers : maquillage
- brow, lash and beard grooms : sourcils, cils, barbe
- eye occlusion mesh : ombre douce autour de l'œil
- limbal ring : cercle sombre de l'iris
- blood flow map : la peau change de teinte
- sweat and wet skin mask : sueur, peau mouillée
- dirt and blood accumulation : saleté qui s'ajoute
- face preset blending : mélanger plusieurs visages
- parametric body proportions : corps réglé par mesures
- face region handles : bouger nez, yeux, bouche
- localized face sculpting : retouche fine d'une zone
- custom mesh to character : partir de son propre modèle de tête
- teeth variation : dents différentes
- clay material view : vue en argile pour juger les formes
- age progression : vieillissement
- beard and hair growth : pilosité qui pousse

## Cheveux et vêtements
- hair clumping : mèches groupées
- flyaway hairs : cheveux rebelles
- root-to-tip hair gradient : racine plus foncée
- hairline blending : départ des cheveux naturel
- ponytail and braid physics : queue et tresses qui bougent
- fabric weave detail : trame du tissu
- baked cloth folds : plis sculptés
- seams and stitching : coutures
- garment thickness : vraie épaisseur
- straps and buckles : sangles et boucles
- clothing cage mesh : enveloppe qui ajuste l'habit au corps
- rigid accessory attachment points : points fixes pour chapeau ou sac
- accessory fitting test : essayer l'accessoire sur plusieurs corps
- reorderable outfit layers : veste dessus ou dessous
- garment compression : la sangle écrase le tissu
- body-following garments : l'habit suit la morphologie
- garment tint zones : une couleur par zone
- modesty layer : sous-couche toujours présente
- clothing simulation LOD : tissu simplifié au loin

## Éditeur de personnage
- body type selection : choix du corps
- dye system : teindre les tenues
- transmog system : garder les stats, changer le look
- tattoo placement : tatouages à placer
- prosthetics and scars options : prothèses, cicatrices
- voice selection : choix de la voix
- randomize button : perso au hasard
- creator camera framing : zoom sur la partie modifiée
- shareable character code : partager son perso
- body part toggles : afficher ou cacher une partie
- creator undo and redo : annuler, refaire
- appearance presets : apparences sauvegardées

## Personnalité et jeu d'acteur
- personality walk cycle : démarche unique
- combat stance : garde de combat
- signature idle : attente propre au perso
- micro-expressions : petites réactions du visage
- gaze behavior : où et quand il regarde
- emotion states : l'humeur change ses gestes
- emotion intensity blending : de l'agacement à la rage
- injured locomotion : il boite, blessé
- fatigue breathing : essoufflement
- FACS action units : muscles du visage, un par un
- viseme mapping : une forme de bouche par son
- eyelid follow : la paupière suit l'œil
- pupil dilation : pupille qui réagit
- head-eye coordination : les yeux partent avant la tête
- tongue animation : langue visible en parlant

## Interactions
- draw and sheathe animation : dégainer, rengainer
- sit, lean and rest poses : s'asseoir, s'adosser
- object pickup alignment : la main touche vraiment l'objet
- carrying states : porter léger, lourd, à deux mains
- paired interaction alignment : poignée de main calée
- NPC greeting reaction : le PNJ te remarque
- personal space behavior : il recule si tu colles

## Cartoon et anime en 3D
- swappable face textures : visages dessinés échangés
- mouth flipbook : bouches en images
- mitten hands : mains simplifiées
- eyebrows visible through hair : sourcils par-dessus la frange
- view-dependent face shape : visage corrigé selon l'angle
- squashable rig : squelette qui s'écrase et s'étire

## Créatures et robots
- quadruped rig : squelette à 4 pattes
- creature gait cycle : marche, trot, galop
- horizontal spine setup : colonne à l'horizontale
- independent shoulder blades : omoplates libres
- three-bone IK leg : patte à 3 os
- multi-leg procedural IK : pattes d'araignée au sol
- digitigrade legs : pattes de loup
- FK/IK neck switch : cou libre ou qui vise
- wing rig : ailes
- wing folding pose : ailes repliées sans traverser le corps
- wing finger chains : doigts dans l'aile
- tail dynamics : queue souple
- FK/IK tail controls : queue animée des deux façons
- jaw and bite rig : mâchoire
- tentacle spline rig : tentacules souples
- slime deformation : corps gluant
- feather system : plumes
- scale and fur patterns : motifs d'écailles et de pelage
- bioluminescent markings : marques lumineuses
- exoskeleton plates : carapace
- exposed weak points : points faibles visibles
- mutation stages : étapes de mutation
- piston and hydraulic constraints : pistons de robot
- size comparison reference : échelle face au joueur
- real animal video reference : copier un vrai animal
- animal weight and timing : poids et rythme crédibles

## Technique et contrôle qualité
- bake cage : transfert de détails propre
- material ID map : zones de matières
- texture sets : nombre de textures par perso
- shared skeleton : un squelette pour plusieurs persos
- reference mannequin : corps standard pour tout caler
- bone naming convention : noms d'os standard
- automatic skinning transfer : copier les poids d'os sur un habit
- bone influence limit : 4 os max par point, plus léger
- muscle simulation : muscles qui gonflent
- skin sliding : la peau glisse sur les os
- foot roll rig : pied qui déroule
- finger pose library : poses de doigts prêtes
- weapon grip poses : une prise par arme
- hair LOD swap : cheveux simplifiés au loin
- character mesh merging : pièces fusionnées, plus léger
- range of motion test : plier tout le corps pour voir les défauts
- clipping check : vêtements qui traversent
- gameplay distance check : le voir à la distance du jeu
- turntable review : le voir à 360°
- uncanny valley check : visage dérangeant ou non

## Génération 3D par IA
- multi-view reference input : face, profil et dos
- plain background reference : image sur fond uni
- separate part generation : arme et accessoires à part
- AI mesh cleanup : réparer le modèle généré
- baked lighting removal : enlever les ombres peintes

## Équivalences par logiciel

| Besoin | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Squelette | Humanoid Avatar | Skeleton asset | Armature | R15 |
| Lier la peau | à faire dans Blender | Bind Skin | Automatic Weights | Automatic Skinning Transfer |
| Main ou pied sur une cible | Two Bone IK Constraint | Two Bone IK node | Inverse Kinematics constraint | IKControl |
| Accrocher une arme | Multi-Parent Constraint | Skeletal Mesh Socket | Child Of constraint | Attachment |
| Réutiliser une animation | Humanoid Retargeting | IK Retargeter | Copy Rotation constraint | noms d'os R15 |
| Corps mou | Ragdoll Wizard | Physics Asset | Rigid Body constraints | contraintes physiques |
| Visage | BlendShapes | Morph Targets | Shape Keys | FaceControls |

Avec Blender MCP, Claude utilise la colonne Blender par script Python.
