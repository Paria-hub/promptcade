# 05 · Effets visuels et audio

## Bases des particules
- particle system : émetteur de particules
- GPU particles : centaines de milliers sur GPU
- particle effects layering : flash + étincelles + fumée + débris
- billboard sprites : images face caméra
- mesh particles : particules en 3D
- ribbon trails : rubans qui suivent un objet
- flipbook texture : fumée ou feu en images successives
- motion vector flipbook : flipbook plus fluide
- soft particles : pas de coupure nette au sol
- curl noise turbulence : tourbillons naturels
- vector field : champ de force pour particules
- particle collision : rebond au sol
- sub-emitters : une particule en crée d'autres
- particle lights : particules qui éclairent
- burst emission : tout d'un coup
- color over lifetime : couleur selon l'âge
- size over lifetime curve : taille selon l'âge
- inherited velocity : garde la vitesse de l'émetteur
- prewarm : effet déjà lancé à l'apparition
- additive blending : lumière qui s'additionne
- premultiplied alpha blending : feu et fumée dans un même effet
- VFX timing (anticipation, climax, dissipation) : les 3 temps d'un effet
- VFX value readability : lisible en noir et blanc
- effect scalability tiers : version légère au loin

## Impacts et combat
- slash trails : arc d'épée
- mesh-based slash arc : arc modélisé, forme maîtrisée
- blade impact : effet au contact de la lame
- hit sparks : étincelles de coup
- hit flash : la cible devient blanche un instant
- impact frames : 1 à 3 images très contrastées
- shockwave ring : onde circulaire
- screen-space distortion : déformation de l'air
- radial blur burst : flou depuis le centre
- landing dust : poussière d'atterrissage
- footstep dust : poussière de pas
- flying straw : paille qui vole du mannequin
- debris chunks : morceaux projetés
- surface-based impacts : effet différent sur bois, métal, chair
- impact decals : marque laissée
- muzzle flash : flamme de tir
- tracer rounds : balles visibles
- blood splatter : projections de sang
- ground crack decal : sol fissuré
- afterimage : image fantôme de dash
- weapon glow buildup : arme qui charge

## Magie et énergie
- dissolve shader : disparition rongée
- alpha erosion : apparition ou disparition par seuil
- energy shield Fresnel : bouclier visible sur les bords
- shield hit ripple : onde au point touché
- hologram shader : lignes et scintillement
- force field intersection glow : lueur au contact du sol
- magic circle : cercle au sol
- lightning arc : éclair en zigzag
- beam effect : rayon continu
- portal shader : portail tourbillonnant
- charge-up particles : particules aspirées
- aura effect : énergie autour du corps
- teleport effect : téléportation
- heat haze : air chaud
- area-of-effect indicator : zone au sol avant l'attaque
- trails : traînées derrière objets ou mains

## Feu, eau et destruction
- layered explosion : flash, boule, fumée, débris, onde
- volumetric smoke : fumée en volume
- fire flipbook : feu animé
- embers : braises
- rain splashes : gouttes au sol
- screen water droplets : gouttes sur la caméra
- waterfall mist : brume de cascade
- splash crown : gerbe d'eau
- building collapse simulation : effondrement
- glass shatter : verre brisé
- dust motes : poussière dans la lumière
- falling leaves : feuilles qui tombent
- fireflies : lucioles
- snowfall layers : neige sur plusieurs profondeurs

## Sons
- sword sounds : sifflement, sortie, choc
- impact sounds : son selon matière et force
- layered sound design : attaque + corps + queue
- whoosh sweetener : souffle avant le coup
- sub-bass impact : grave qui donne du poids
- randomized pitch variation : ±5 à 10 %, évite la répétition
- round-robin samples : plusieurs versions d'un son
- footstep surface switching : pas selon le sol
- Foley : bruitages de vêtements et objets
- UI sound palette : sons d'interface cohérents
- procedural audio synthesis : sons générés sans fichier
- sound cue readability : reconnaître l'attaque à l'oreille
- silence before impact : court vide avant le coup
- engine RPM crossfade : moteur mélangé selon le régime

## Mixage et espace
- 3D spatial audio : son placé dans l'espace
- HRTF binaural audio : relief au casque
- distance attenuation curve : volume selon la distance
- reverb zones : écho selon le lieu
- convolution reverb : écho d'un lieu réel
- audio occlusion : son étouffé par un mur
- audio obstruction : obstacle partiel
- Doppler effect : hauteur selon la vitesse
- audio mixer buses : groupes musique, effets, voix
- sidechain ducking : la musique baisse sous la voix
- mixer snapshots : pause, sous l'eau, combat
- low-pass filter on low health : son sourd quand on va mourir
- voice limiting : nombre max de sons
- loudness normalization (LUFS) : volume homogène
- high dynamic range audio : les sons forts masquent les faibles
- real-time parameter control (RTPC) : le jeu pilote le son

## Musique et ambiance
- adaptive music : musique qui suit l'action
- vertical layering : ajouter des couches d'instruments
- horizontal resequencing : changer de section
- stinger : courte phrase sur un évènement
- beat-synced transitions : changement sur le temps
- leitmotif : thème d'un personnage
- ambient soundscape : fond sonore du lieu
- random ambient one-shots : oiseau, craquement
- tension drone : nappe d'angoisse
- boss phase music : musique par phase
- voice barks : petites phrases des PNJ

## Technique des effets
- progression mask : image grise qui règle l'ordre d'apparition
- RGB packed masks : 3 masques en une texture
- half-resolution translucency : fumée calculée à moitié, plus rapide
- beam start and end points : rayon entre deux points
- seamless flipbook loop : boucle sans coupure
- six-way lighting smoke : fumée bien éclairée de tous côtés
- mesh emission shape : particules qui partent d'un modèle
- stretched velocity particles : particules étirées par la vitesse
- particle attractor : aimant à particules
- particle kill zone : zone qui les efface
- event-driven spawning : déclenché par une action
- simulation baked to flipbook : simulation changée en images
- fake volumetric cone : faux rayon de lampe, léger
- sort order control : qui passe devant
- vertex color fade : bords fondus

## Effets de combat et de joueur
- elemental VFX language : un style par élément
- cut line reveal : ligne de coupe visible
- sliced mesh effect : objet tranché en deux
- sword unsheathe glint : éclat au dégainage
- blood on blade : sang sur la lame
- charged slash wave : onde de sabre
- perfect parry flash : éclair de parade
- critical hit star : étoile de critique
- enemy eye glow warning : œil brillant avant l'attaque
- death dissolve : disparition à la mort
- heal effect : soin
- buff and debuff visuals : bonus et malus visibles
- level-up burst : montée de niveau
- low health vignette : bords rouges quand la vie est basse
- stun stars : étourdi
- poison bubbles : poison
- freeze crystals : gel
- burning character effect : perso en feu
- electric shock arcs : décharge
- summon effect : invocation
- rarity color beam : rayon de butin rare
- pickup magnet trail : objet aspiré
- jump dust ring : anneau de poussière au saut
- dash speed streaks : traits de vitesse
- wall slide sparks : frottement au mur
- water footstep ripples : pas dans l'eau

## Effets du monde
- torch fire : torche
- candle flame : bougie
- chimney smoke : fumée de cheminée
- steam vents : jets de vapeur
- sandstorm : tempête de sable
- tornado funnel : tornade
- ash fall : pluie de cendres
- ground mist : brume au sol
- lava flow : coulée de lave
- meteor impact : météore qui s'écrase
- pollen and spores : pollen, spores
- insect swarm : nuée d'insectes
- bird flock effect : vol d'oiseaux
- flickering neon sparks : néon cassé
- muzzle smoke : fumée après le tir
- bullet water splash : balle dans l'eau
- fireworks : feux d'artifice
- confetti burst : confettis
- toon smoke puffs : fumée cartoon
- hand-drawn 2D effects : effets dessinés image par image

## Création des sons
- transient, body and tail : attaque, corps, fin d'un son
- bass, mid and high layers : couches grave, médium, aigu
- granular synthesis : son découpé en grains
- reversed riser : montée à l'envers
- impact boom : gros grave
- drone and texture bed : fond continu
- blade ring tail : résonance de lame
- wood and straw hits : coups sur bois et paille
- metal scrape : métal raclé
- weapon foley : manipulation d'arme
- armor clink by speed : armure selon la vitesse
- cloth movement sounds : bruits de tissu
- breath and effort sounds : souffle et efforts
- hit and hurt vocals : cris de douleur
- death cry : cri de mort
- creature vocal layering : cris de monstre mélangés
- UI confirm and cancel sounds : valider, annuler
- error sound : erreur
- reward jingle : récompense
- low stamina breathing : essoufflement sonore
- heartbeat layer : battement de cœur
- tinnitus after explosion : sifflement après explosion
- text to speech voice : voix de synthèse

## Traitement du son
- equalizer : règle graves, médiums, aigus
- compressor : volume plus régulier
- limiter : volume plafonné
- bit crusher : son abîmé, rétro
- pitch shifter : change la hauteur
- echo delay : écho
- chorus : son épaissi
- tremolo : volume qui ondule
- air absorption : aigus perdus au loin
- sound concurrency : limite les sons identiques en même temps
- sound priority : sons importants d'abord
- one-shot vs loop : son unique ou en boucle
- seamless audio loop : boucle sonore sans coupure
- dry and wet mix : dosage de l'effet
- send and return : effet partagé entre plusieurs sons
- early reflections : premiers échos d'une pièce
- indoor and outdoor transition : passage dedans, dehors
- underwater audio filter : son sous l'eau
- slow motion audio pitch : son grave au ralenti
- listener position : où est l'oreille
- 2D and 3D sound blend : son plat ou placé
- envelope follower : le volume d'un son pilote un effet
- sample-accurate scheduling : sons calés très précisément
- audio compression format : poids des fichiers son
- subtitles for sounds : sons importants écrits à l'écran

## Musique interactive
- exploration and combat states : musique calme ou de combat
- combat intensity parameter : intensité selon le danger
- music transition segment : passage entre deux musiques
- loop points : début et fin de boucle
- intro and loop structure : intro puis boucle
- victory sting : courte musique de victoire
- silence as tension : silence qui inquiète
- diegetic music : musique jouée dans le décor
- instrument per faction : un instrument par camp
- dynamic percussion layer : percussions ajoutées en combat
- key and tempo matching : même tonalité et même tempo

## Équivalences par logiciel

| Besoin | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Particules | VFX Graph ou Shuriken | Niagara | aperçu seulement, exporter en flipbook | ParticleEmitter |
| Traînée d'arme | Trail Renderer | Niagara Ribbon Renderer | arc modélisé | Trail |
| Rayon, éclair | Line Renderer ou VFX Graph | Niagara (beam) | modèle | Beam |
| Fumée, feu réalistes | flipbook | Niagara Fluids ou flipbook | Mantaflow, puis flipbook | FlipbookLayout |
| Casse d'objet | morceaux préparés | Chaos Destruction | fracture précalculée | morceaux préparés |
| Effet plein écran | Fullscreen Shader Graph | Post Process Material | Compositor (rendu seulement) | effets de Lighting |
| Jouer un son | AudioSource | MetaSound ou Sound Cue | hors sujet | AudioPlayer |
| Son placé en 3D | Spatial Blend | Sound Attenuation | hors sujet | AudioEmitter + AudioListener |
| Mixage | Audio Mixer | Sound Submix | hors sujet | Wire + effets Audio |
| Vibration | Gamepad.SetMotorSpeeds | Force Feedback Effect | hors sujet | HapticEffect |

Blender et Blender MCP fabriquent les images et les modèles d'effets. Les particules et le son se font dans le moteur : ne pas exporter les particules Blender telles quelles.
