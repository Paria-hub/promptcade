# 06 · Mots propres à chaque moteur

N'utiliser QUE la section du moteur choisi. Les statuts bougent : vérifier la doc de la version installée. Relevé : décembre 2026.

Prix des moteurs : Unity Personal est gratuit sous 200 000 $ de revenus et fonds sur 12 mois. Unreal est gratuit pour un jeu jusqu’à 1 million $ de revenus, puis 5 %. Roblox Studio, three.js et Godot sont gratuits.

## Unreal Engine
Statuts 5.8 : MegaLights, Movie Render Graph, Dataflow prêts pour la production. Substrate et PCG le sont depuis 5.7. Mesh Terrain et ombrage NPR de Substrate : expérimentaux. Dernière version : 5.9 (10 décembre 2026).

- Lumen : lumière indirecte et reflets dynamiques
- Lumen Lite : version allégée (5.8)
- Nanite : géométrie ultra détaillée
- Nanite Foliage : végétation dense animée (expérimental en 5.7)
- Gaussian Splats import : lieu réel scanné, fichiers PLY ou SPZ (5.9, expérimental) ; plutôt pour un décor lointain ou une référence ([notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes))
- MegaLights : très nombreuses lumières avec ombres
- Virtual Shadow Maps : ombres haute définition
- Temporal Super Resolution (TSR) : upscaling intégré
- Substrate materials : matériaux en couches
- Toon Shader BSDF : ombrage cartoon intégré (5.8, expérimental)
- Material Instances : variantes rapides de matériau
- Bump Offset : parallaxe sur une surface 3D (briques, pavés) avec une height map, Height Ratio faible (0,005 dans la doc) sinon la texture glisse ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-bump-offset-in-unreal-engine))
- Mesh Decals : edge decals et détails collés sur un modèle 3D ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-mesh-decals-in-unreal-engine))
- Material Parameter Collection : réglages globaux de shaders
- Runtime Virtual Texturing : fond les objets dans le terrain
- Sky Atmosphere : ciel physique
- Exponential Height Fog : brouillard
- Local Fog Volume : nappe de brume placée à un endroit précis, plus légère que le brouillard volumétrique ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/local-fog-volumes-in-unreal-engine))
- Post Process Volume : réglages d'image par zone
- Niagara : effets et particules
- Niagara modules : briques d'un effet
- Niagara Data Channels : le jeu envoie des données à un effet partagé
- Lightweight Emitters : émetteurs légers
- Niagara Ribbon Renderer : rubans et traînées
- Niagara Fluids : feu, fumée, eau simulés
- Chaos Physics : moteur physique
- Tick Physics Async : physique à pas fixe sur son propre thread, pour des suspensions stables (expérimental) ([réglages](https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-settings-in-the-unreal-engine-project-settings))
- Physics Sub-Stepping : plusieurs petits pas de physique par image, plus stable mais plus coûteux ; ne pas combiner avec Tick Physics Async ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-sub-stepping-in-unreal-engine))
- Chaos Destruction / Geometry Collection : décor cassable
- Chaos Cloth : tissu
- Chaos Vehicles : véhicules
- Chaos Modular Vehicles : véhicule en morceaux, qu'on peut ajouter ou perdre en jeu ; plugin séparé de Chaos Vehicles ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/chaos-modular-vehicles-overview))
- Groom hair : cheveux et fourrure
- MetaHuman Creator : humains réalistes
- MetaHuman Animator : visage capturé depuis une vidéo
- MetaHuman Collections : foules de MetaHumans, des centaines à des milliers selon la machine (5.8, expérimental) ([annonce](https://www.unrealengine.com/en-US/news/unreal-engine-5-8-is-now-available))
- Mesh to MetaHuman : convertir un visage
- Mutable : personnages personnalisables
- Control Rig Physics : physique dans le rig (bêta en 5.8)
- IK Rig and IK Retargeter : transfert d'animations
- Animation Blueprint : logique d'animation
- Skeleton Editor : modifier les os
- Bind Skin tool : lier la peau aux os
- Skeletal Mesh Socket : point d'attache d'une arme
- Virtual Bones : os d'aide
- Leader Pose Component : habits qui suivent le corps, sans physique propre
- Skin Weight Profiles : poids allégés
- Physics Asset Editor : régler le corps mou
- Retarget Pose : aligner deux squelettes
- AnimDynamics : physique légère d'accessoires
- KawaiiPhysics : plugin gratuit (GitHub), cheveux et jupes qui bougent ; un projet 100 % Blueprint peut échouer au packaging, le passer en C++
- Two Bone IK node : main ou pied vers une cible
- Animation Montage : attaques et actions
- Pose Search : plugin du motion matching
- Chooser Table : choix d'animations par règles
- Game Animation Sample : projet d'exemple de locomotion
- Gameplay Ability System (GAS) : capacités, effets, attributs
- Gameplay Tags : étiquettes hiérarchiques
- Enhanced Input : entrées modernes
- Mover : déplacement nouvelle génération
- StateTree : IA et logique en états
- Environment Query System (EQS) : meilleure position pour l'IA
- Mass Entity : foules et trafic en ECS
- ZoneGraph : couloirs de circulation
- Smart Objects : objets utilisables par l'IA
- PCG Framework : génération de décors
- Procedural Vegetation Editor : création d'arbres
- World Partition : grand monde en cellules
- Fast Geometry Streaming : décor fixe chargé plus vite avec World Partition (expérimental) ; tester sur une copie, seulement sur du décor sans logique de jeu ([guide](https://dev.epicgames.com/community/learning/knowledge-base/zqzP/unreal-engine-fast-geometry-streaming-guide))
- Data Layers : versions d'un même lieu
- Large World Coordinates : positions en double précision pour les très grandes cartes ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/large-world-coordinates-in-unreal-engine-5))
- Level Instances : morceaux de niveau réutilisables
- Packed Level Blueprint : immeuble ou bloc de décor fixe regroupé en un seul objet optimisé, à répéter dans la ville ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/level-instancing-in-unreal-engine))
- Hierarchical Instanced Static Mesh (HISM) : copies avec LOD
- Landscape edit layers : terrain non destructif
- Water plugin : océan, lacs, rivières
- Sequencer : cinématiques
- Movie Render Graph : rendu vidéo
- Sound Attenuation asset : distance, filtre et occlusion
- Sound Cue : assemblage simple de sons
- Sound Submix : chaîne de mixage et d'effets
- Audio Modulation Control Bus : volume et réglages par groupe
- Audio Gameplay Volume : son par zone
- Sound Class : familles de sons
- MetaSounds : audio procédural
- Quartz : audio calé au tempo
- UMG / CommonUI : interface
- Data Assets : données de jeu
- Soft Object References : lien léger vers un asset, chargé seulement quand il sert
- Blueprint / C++ split : base en C++, réglages en Blueprint
- Iris replication : réseau nouvelle génération
- Unreal Insights : profilage
- PSO precaching : shaders préparés à l'avance contre les saccades ; actif par défaut, vérifier dans une version compilée du jeu ([doc](https://dev.epicgames.com/documentation/en-us/unreal-engine/pso-precaching-for-unreal-engine))
- Unreal Insights MCP : l'IA lance et analyse une mesure de performance (5.9, expérimental) ([notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes))
- Unreal MCP plugin : relie Claude à l'éditeur (5.8, expérimental)
- Foliage Mode : peindre la végétation
- Modeling Mode : modeler dans l'éditeur
- Geometry Script : modèles par script
- Landscape Splines : routes et rivières
- Post Process Material : effet d'image maison
- Material Functions : morceaux de matériau réutilisables
- Light Functions : motif animé dans la lumière
- Camera Shake asset : secousse réglable
- Force Feedback Effect : vibration
- Motion Warping plugin : attaque ajustée à la cible
- Character Movement Component : déplacement standard
- Spring Arm Component : bras de caméra
- AI Perception : vue et ouïe des ennemis
- Behavior Tree asset : décisions d'IA
- Nav Mesh Bounds Volume : zone de marche des PNJ
- Anim Notify : évènement à une image précise
- Custom Time Dilation : ralentir un seul perso
- Data Table : tableau de données
- SaveGame object : sauvegarde
- HLOD Layers : lointain fusionné
- Paper 2D : sprites
- Paper 2D parallax scrolling : plans 2D qui défilent sans fin ([doc Paper 2D](https://dev.epicgames.com/documentation/en-us/unreal-engine/2d-in-unreal-engine), [tutoriel](https://dev.epicgames.com/community/learning/tutorials/lwBe/2d-parallax-scrolling-in-unreal-engine-5))
- UMG Widget Animation : animation d'interface
- UMG Viewmodel : interface liée aux données
- Widget Component : interface dans le monde
- Invalidation Box : interface plus légère
- DPI Scaling curve : taille selon la résolution
- Scene Capture 2D : objet 3D filmé pour un menu
- Localization Dashboard : traduction
- Dialogue Wave : réplique selon qui parle
- Chaos wheeled vehicle setup : voiture avec roues et moteur
- Mobile Previewer : aperçu mobile
- Web Platform : jeu Unreal dans le navigateur (5.9, expérimental) ; projet C++ obligatoire, sans Nanite ni Virtual Shadow Maps ([notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes))
- Touch Interface Setup : joystick virtuel
- Safe Zone widget : évite les bords

## Unity
- Universal Render Pipeline (URP) : mobile à PC, choix par défaut
- High Definition Render Pipeline (HDRP) : haut de gamme PC et console
- Render Graph : passes de rendu
- Scriptable Renderer Feature : effet maison dans URP
- GPU Resident Drawer : moins d'appels de dessin
- GPU occlusion culling (Unity 6) : objets cachés ignorés par le GPU
- Adaptive Probe Volumes (APV) : sondes de lumière automatiques
- Spatial-Temporal Post-Processing (STP) : upscaling intégré
- Volume Profile : réglages d'image
- Shader Graph : shaders visuels
- VFX Graph : particules GPU
- VFX Graph contexts : Spawn, Initialize, Update, Output
- VFX Graph events : déclencher l'effet par code
- Exposed properties blackboard : réglages d'effet accessibles
- SDF Bake Tool : forme 3D utilisable par les particules
- Trail Renderer : traînée d'arme ou de projectile
- Sub Emitters module : particules qui en créent d'autres
- Fullscreen Shader Graph : effet sur tout l'écran
- Shuriken Particle System : particules classiques
- Unity Toon Shader : rendu cartoon officiel
- SRP Batcher : regroupement automatique
- Forward+ rendering : beaucoup de lampes dans URP
- Animator Controller (Mecanim) : états d'animation
- Avatar Configuration : associer les os au squelette humain
- Humanoid Retargeting : une animation pour tous les humanoïdes
- Ragdoll Wizard : crée un corps mou
- Optimize Game Objects : squelette plus léger
- Skin Weights quality : nombre d'os par point
- OnAnimatorIK : IK par code
- Two Bone IK Constraint : bras ou jambe vers une cible
- Chain IK Constraint : chaîne d'os, comme une queue
- Multi-Aim Constraint : tête ou buste vers une cible
- Multi-Parent Constraint : l'arme passe d'une main au dos
- Damped Transform : suivi avec retard
- Twist Correction : corrige la torsion
- Avatar Mask : partie du corps animée
- Animation Rigging package : IK et contraintes
- Playables API : animation par code
- Timeline : cinématiques
- Cinemachine : caméras
- Cinemachine Impulse : secousses de caméra
- Input System : entrées modernes
- ScriptableObject : données réutilisables
- Prefab Variants : versions d'un prefab
- Addressables : chargement à la demande
- DOTS / Entities : très grand nombre d'objets
- Burst Compiler : C# très rapide
- C# Job System : calcul parallèle
- NavMeshAgent : déplacement d'IA
- Unity Behavior graph : arbres de comportement
- Unity Physics package : physique pour DOTS
- ProBuilder : maquette de niveau
- Splines package : routes et rails
- Tilemap / Rule Tile : niveaux 2D
- Sprite Atlas : sprites regroupés
- 2D Lights (URP) : lumières 2D
- UI Toolkit : interface moderne
- TextMeshPro : texte net
- Audio Random Container : variations de sons automatiques
- Audio Reverb Zone : écho par zone
- Audio Low Pass Filter : son étouffé
- AudioSource.PlayOneShot : son unique, superposable
- Audio Mixer Snapshots : passer d'un mixage à l'autre
- Audio Mixer : mixage
- Netcode for GameObjects : multijoueur simple
- Netcode for Entities : multijoueur compétitif
- Unity Profiler / Frame Debugger : profilage
- Memory Profiler : analyse mémoire
- IL2CPP : compilation optimisée
- Coroutine / Awaitable : actions dans le temps
- Assembly Definitions : compilation plus rapide
- Terrain component : sol sculpté
- Terrain Layers : matières du sol
- Wind Zone : vent sur arbres et herbe
- LOD Group : versions selon la distance
- Reflection Probe component : reflets d'un lieu
- NavMesh Surface : zone de marche des PNJ
- NavMesh Link : saut ou échelle pour l'IA
- CharacterController component : déplacement simple
- Physics.OverlapSphere : zone de coup ronde
- Physics.SphereCast : coup balayé
- Line Renderer : ligne, laser, éclair
- Animation Event : code lancé à une image précise
- Additive Scene Loading : charger plusieurs scènes
- Graphics.RenderMeshInstanced : copies par script
- MaterialPropertyBlock : changer une couleur, à éviter avec SRP Batcher
- Unity Test Framework : tests automatiques
- USS styling : style d'interface façon CSS
- UI Toolkit runtime binding : interface liée aux données
- Canvas Scaler : interface adaptée à l'écran
- Canvas Group : fondu et blocage d'un panneau
- Layout Groups : éléments rangés tout seuls
- Unity Localization package : traduction
- Wheel Collider : roue avec suspension
- EnhancedTouch API : lecture des doigts
- On-Screen Controls : boutons et joystick tactiles
- Device Simulator : tester la forme d'un téléphone
- Screen.safeArea : évite l'encoche
- Adaptive Performance : ajuste selon la chaleur

## Roblox
- Future lighting : ancien nom courant du rendu avancé ; docs actuelles : LightingStyle
- LightingStyle Realistic / Soft : style de lumière
- PrioritizeLightingQuality : favorise la lumière
- EnvironmentDiffuseScale / EnvironmentSpecularScale : force du ciel sur la scène
- ExposureCompensation : exposition
- Atmosphere object : brume, densité, couleur
- Clouds object : nuages
- ColorCorrectionEffect : contraste, saturation, teinte
- ColorGradingEffect (TonemapperPreset) : rendu des couleurs
- BloomEffect : halo
- SunRaysEffect : rayons du soleil
- DepthOfFieldEffect : flou de profondeur
- SurfaceAppearance : textures PBR sur un MeshPart
- MaterialVariant : matériau répétable maison
- MaterialService : gestion des matériaux
- Terrain voxels : terrain et eau intégrés
- MeshPart : modèle 3D importé
- EditableMesh / EditableImage : modèle ou image modifiés par script
- UnionOperation (CSG) : formes combinées
- ParticleEmitter : particules
- ParticleEmitter FlipbookLayout : particule animée
- Beam and Trail : rayons et traînées
- Highlight instance : contour et surbrillance
- TweenService : interpolation
- EasingStyle Back / Elastic / Quint : courbes prêtes
- R15 / Rthro rig : squelettes d'avatar
- Motor6D : articulation animée
- IKControl : cinématique inverse
- AnimationController / Animator : lecture d'animations
- AnimationTrack:GetMarkerReachedSignal : évènement dans l'animation
- FaceControls : expressions du visage
- Layered Clothing (WrapTarget / WrapLayer) : vêtements qui s'adaptent
- HumanoidDescription : apparence d'avatar
- RaycastHitboxV4 : module communautaire de hitbox
- WorldRoot:GetPartBoundsInBox : zone de frappe
- Constraint-based physics : ressorts, moteurs, cordes
- Network ownership : qui calcule la physique
- StreamingEnabled : monde chargé par zones
- ModelStreamingMode : règle de chargement par modèle
- SLIM level of detail : versions légères des modèles lointains
- Actor / Parallel Luau : scripts parallèles
- RemoteEvent validation : toujours vérifier côté serveur
- UnreliableRemoteEvent : effets non essentiels, moins de 900 octets
- AuthorityMode Server : autorité serveur avec prédiction
- RunService:BindToSimulation : simulation prédite
- InputActionSystem (InputAction / InputContext) : entrées modernes
- CollectionService tags : comportement par étiquette
- ModuleScript architecture : code organisé
- Rojo workflow : fichiers externes et Git
- Strict Luau typing : code vérifié
- DataStoreService : sauvegarde
- ProfileStore session locking : sauvegarde sans duplication
- MemoryStoreService : données temporaires partagées
- PathfindingService : chemins des PNJ
- ContextActionService : actions tactile, manette, clavier
- ProximityPrompt : interaction de proximité
- CameraShaker module : secousses de caméra
- AudioEmitter : haut-parleur dans le monde (Sound et SoundGroup sont maintenant déconseillés)
- AudioPlayer : lit un son
- AudioListener : micro virtuel, l'oreille du joueur
- AudioDeviceOutput : sortie vers le casque ou les enceintes
- Wire : relie les objets audio
- AudioEqualizer : graves, médiums, aigus
- AudioCompressor : volume régulier et ducking
- AudioReverb : écho de pièce
- AudioPitchShifter : hauteur du son
- AudioEcho : répétition
- AudioAnalyzer : volume et fréquences en direct
- AudioTextToSpeech : voix de synthèse
- Emit on hit : lancer les particules à l'impact avec Emit()
- HapticEffect : vibrations
- MicroProfiler : profilage
- Game passes / Developer Products : monétisation
- Studio MCP server : relie Claude à Roblox Studio (intégré)
- Terrain Editor Generate : relief automatique
- Terrain material colors : couleurs du sol
- CSG blockout with Parts : maquette en blocs
- Workspace:Raycast : rayon de détection
- Mechanical Constraints : charnières, ressorts, cordes
- PhysicsService collision groups : qui touche qui
- Humanoid states : saut, chute, nage
- Attributes on instances : réglages visibles dans Studio
- ScreenGui and UIStroke : interface et contours
- UIScale and UIAspectRatioConstraint : interface adaptée à l'écran
- TeleportService : passer d'un lieu à un autre
- MessagingService : serveurs qui se parlent
- MarketplaceService receipts : achats validés côté serveur
- RenderFidelity : précision des modèles lointains
- UIListLayout and UIGridLayout : listes et grilles
- UIGradient and UICorner : dégradés et coins ronds
- BillboardGui and SurfaceGui : interface dans le monde
- ViewportFrame : objet 3D dans un menu
- UI CanvasGroup : fondu d'un panneau entier
- UIDragDetector : éléments à glisser
- LocalizationTable : traductions
- TextChatService : discussion et bulles
- VehicleSeat : siège conducteur
- CylindricalConstraint : roue avec suspension
- HingeConstraint servo : direction
- SpringConstraint : amortisseur
- GuiService selection : navigation à la manette

## Web (three.js, Babylon.js, Phaser…)
- three.js : 3D web la plus connue des IA
- React Three Fiber : three.js avec React
- Babylon.js : moteur 3D web complet
- PlayCanvas engine : moteur web libre (son éditeur en ligne a des offres payantes)
- Phaser : jeux 2D web
- PixiJS : rendu 2D rapide
- WebGPURenderer : rendu moderne avec repli WebGL 2
- Three Shading Language (TSL) : shaders en JavaScript
- WGSL / GLSL shaders : langages de shader
- MeshStandardMaterial : matériau PBR
- MeshPhysicalMaterial : vernis, verre, tissu
- MeshToonMaterial : cartoon
- InstancedMesh : copies identiques
- BatchedMesh : objets différents, même matériau
- PMREM environment map : reflets d'environnement
- Reflector : miroir plat (lac, glace) avec WebGLRenderer
- TSL reflector() : le même miroir avec WebGPURenderer
- EffectComposer : effets, WebGL seulement
- TSL pass nodes (ao, bloom, dof, ssr) : effets pour WebGPU
- pmndrs/postprocessing : effets WebGL regroupés
- LUT pass : étalonnage web
- GLTFLoader : charge les modèles GLB
- Draco / Meshopt compression : modèles plus légers
- KTX2 Basis textures : textures GPU légères
- AnimationMixer : lecture et fondu d'animations
- SkeletonUtils.clone : dupliquer un perso animé
- Rapier physics : physique WASM
- Jolt / Havok WASM : alternatives physiques
- cannon-es : physique simple
- three-mesh-bvh : raycast très rapide
- Howler.js : son simple
- Web Audio API : son avancé et synthèse
- GSAP : animation d'interface
- Lenis smooth scroll : défilement doux
- Web Workers : calcul hors du fil principal
- OffscreenCanvas : rendu hors du fil principal
- requestAnimationFrame delta time : même vitesse à 60 et 144 Hz
- devicePixelRatio cap : limite à 1,5 ou 2
- Vite bundler : lancement et build rapides
- TypeScript strict mode : moins d'erreurs
- Gamepad API : manette et vibration
- Pointer Lock API : souris capturée
- virtual joystick : commandes tactiles
- WebXR : VR et AR
- WebSocket / WebRTC : réseau temps réel
- Colyseus : serveur multijoueur
- IndexedDB saves : sauvegarde locale
- Progressive Web App : jeu installable
- code splitting : premier chargement réduit
- tree shaking : code jamais utilisé retiré du build web ; importer seulement les fonctions utiles
- no external assets : tout généré par code
- Spector.js / stats-gl : profilage web
- threejs-devtools-mcp : inspecter et modifier la scène three.js live via IA (communautaire, MIT)
- drei helpers : aides prêtes pour React Three Fiber
- CustomShaderMaterial : modifier un matériau three.js
- three.quarks : particules pour three.js
- Tweakpane debug panel : réglages en direct
- zustand game state : état du jeu avec React
- Tone.js : musique et synthèse
- PannerNode : son placé en 3D
- ConvolverNode : écho de lieu
- BiquadFilterNode : son étouffé ou aigu
- AudioWorklet : traitement sonore maison
- audio unlock on first tap : le son démarre après un clic
- nipplejs joystick : joystick tactile
- Vibration API : vibration, pas partout
- Fullscreen API : plein écran
- Screen Wake Lock API : l'écran ne s'éteint pas
- ResizeObserver : adapte le jeu à la fenêtre
- pause on tab hidden : pause quand l'onglet est caché
- Service Worker cache : jeu disponible hors ligne
- storage quota handling : sauvegarde limitée par le navigateur
- WebTransport : réseau rapide moderne
- context lost recovery : reprise si le GPU coupe
- dispose geometries and textures : libérer la mémoire
- frustum-aware instancing : copies hors champ ignorées
- LOD object three.js : versions selon la distance
- CSM shadows : ombres du soleil en cascade
- ACESFilmic or AgX setting : rendu des couleurs
- sRGB color management : couleurs justes
- glTF asset pipeline : Blender vers GLB compressé
- loading manager progress : vraie barre de chargement
- import maps without build : jeu sans installation
- Phaser Scene : écran ou niveau 2D
- Phaser Arcade Physics : physique 2D simple
- Babylon Node Material : shader par blocs
- PixiJS filters : effets d'image 2D
- cross-browser test : Chrome, Firefox, Safari
- first load under 10 MB : départ rapide

## Blender
Gratuit. Sert à modeler, texturer, faire le squelette et animer avant d'exporter vers Unity, Unreal, Roblox ou le web.

- Armature : squelette Blender
- Automatic Weights : lie la peau tout seul
- Weight Paint mode : peindre les poids à la main
- Rigify metarig : squelette de départ gratuit
- Bone Collections : os rangés par groupes
- Inverse Kinematics constraint : membre qui suit une cible
- Child Of constraint : accrocher une arme
- Shape Keys : formes de visage
- Drivers : un réglage en pilote un autre
- Pose Library : poses prêtes
- Action Editor : gérer chaque animation
- NLA strips : assembler les animations
- Bake Action : figer l'animation pour le jeu
- Only Deform Bones export : exporte sans les contrôles, garde parfois des os parents, à vérifier
- Apply transforms : échelle propre avant l'export
- Modifier stack : effets non destructifs
- Mirror modifier : modeler une moitié
- Bevel modifier : arêtes adoucies
- edge decal strips : dupliquer les arêtes, en faire des bandes, les décaler un peu de la surface, puis les déplier sur une trim sheet avec transparence
- Shrinkwrap modifier : coller un habit ou une retopologie au corps
- Data Transfer modifier : copier poids ou normales
- Geometry Nodes : modèles et décors par règles
- Principled BSDF : matériau principal
- Cycles texture baking : transférer détails et ombres en texture
- Mantaflow smoke and fire : fumée, feu et liquides simulés
- Blender particle system : dispersion et poils, ne s'exporte pas en effet de jeu
- rigid body fracture bake : casse précalculée
- Simulation Zone : simulation en Geometry Nodes
- flipbook sheet rendering : images d'effet sur une planche
- mesh slash modeling : arc d'épée modélisé
- Alembic cache : animation de forme exportée
- Eevee preview : aperçu rapide
- FBX / glTF export settings : bons axes et bonne échelle
- Array modifier : répéter un module
- Boolean modifier : percer et couper
- Decimate modifier : réduire les triangles
- Remesh modifier : refaire le maillage
- QuadriFlow remesh : maillage brouillon refait en quads propres, intégré à Blender
- Curve to mesh : routes, câbles, tuyaux
- Asset Browser : bibliothèque d'objets
- Shader to RGB : ombrage cartoon en Eevee
- Line Art modifier : contours dessinés
- Grease Pencil : dessin 2D dans la 3D
- Texture Paint mode : peindre sur le modèle
- Vertex Paint mode : couleurs par sommet
- Principled Volume : fumée et brouillard
- Snap to grid : modules bien alignés
- origin point placement : pivot au bon endroit
- Collections as kits : un kit par groupe
- transparent icon render : icônes d'objets en PNG
- wheel pivot setup : pivots au centre des roues
- vehicle scale check : voiture d'environ 4,5 m
- storyboard with cameras : plans de scène préparés

## Blender MCP
Claude pilote Blender. Toujours inspecter la scène, agir par petits pas, puis regarder le résultat.

- scene inspection : lire la scène avant d'agir
- Python bpy scripting : piloter Blender par script
- visual check loop : regarder le résultat puis corriger
- scripted armature creation : créer le squelette
- scripted weight assignment : lier la peau
- scripted material setup : créer les matériaux
- scripted FBX or GLB export : exporter vers le moteur
- scripted flipbook render : planche d'effet rendue par script
- scripted slash mesh : arc d'épée créé par script
- Poly Haven import : matières, ciels et objets CC0
- Poly Pizza import : modèles low poly CC0 ou CC-BY, crédit parfois obligatoire
- bounding box size check : vérifier taille et position au sol
- scripted modular kit : murs, sols et angles créés par script
- scripted scatter : objets dispersés avec graine fixe
- scripted LOD creation : versions allégées
- scripted collision mesh : collisions simples
- scripted palette material : une palette pour tout
- scripted UV unwrap : dépliage de base
- batch export by collection : un fichier par objet
- triangle count report : compter avant d'exporter
- save before scripting : sauvegarder avant chaque gros script
- scripted icon batch render : toutes les icônes d'un coup, même cadrage
- scripted vehicle blockout : véhicule simple aux bonnes tailles
- scripted dialogue camera set : caméras de dialogue posées par script

⚠ Payant, à ne jamais lancer : rig par Tripo ou Meshy, génération d'images, de vidéos et rendu cloud. La génération 3D peut aussi coûter des crédits.
Mode gratuit : rig avec `provider="blender"`, rendu en local, objets Poly Haven et Poly Pizza.

### Recette : feuille de design → perso 3D low poly
Pas encore testée. Règle à chaque étape : « Montre-moi une capture et attends mon accord. »

1. Grille : « Place mes vues de face, profil et dos en images de référence, à la même échelle, pieds au sol. Ne modélise rien encore. »
2. Mesures : « Relève sur la feuille la hauteur totale et les proportions (tête, torse, bras, jambes). Montre-moi le tableau avant de continuer. »
3. Assemblage : « Modélise pièce par pièce en low poly, une moitié avec Mirror. Compare à la face et au profil, puis assemble. »
4. Ombrage : « Passe en flat shading, avec peu de matériaux aux couleurs de la feuille. »
5. Projection : « Projette les détails du dessin (visage, motifs) sur le modèle, vue par vue. Vérifie les côtés et signale les étirements. »

## Godot
- Forward+ / Mobile / Compatibility renderers : choix du rendu
- SDFGI : lumière indirecte de grand monde
- VoxelGI : lumière indirecte d'intérieur
- LightmapGI : lumière précalculée
- WorldEnvironment : ciel, brouillard, effets
- GPUParticles3D : particules
- Jolt Physics (Godot) : physique 3D par défaut depuis 4.6
- CharacterBody3D : personnage
- AnimationTree : mélange d'animations
- SkeletonModifier3D IK (4.6) : IK de retour dans le moteur
- GridMap / TileMapLayer : niveaux en tuiles
- MultiMeshInstance3D : copies nombreuses
- Signals : évènements
- Autoload singletons : scripts globaux
- Custom Resources : données
- GDScript typed code : code typé
- MultiplayerSynchronizer : synchronisation réseau
- Phantom Camera addon : caméras avancées
- Node and scene composition : scènes assemblées comme des briques
- @export variables : réglages visibles dans l'éditeur
- @onready references : liens vers les nœuds
- Groups : retrouver des objets par étiquette
- Camera3D : caméra
- SpringArm3D : bras de caméra qui évite les murs
- AnimationPlayer : lecture et création d'animations
- AnimationNodeStateMachine : états d'animation
- AnimationNodeBlendSpace2D : mélange selon la direction
- SkeletonModifier3D : modifier la pose par couches
- TwoBoneIK3D : main ou pied vers une cible
- LookAtModifier3D : la tête suit une cible
- SpringBoneSimulator3D : cheveux et capes
- RetargetModifier3D : animation sur un autre squelette
- PhysicalBone3D : corps mou
- NavigationRegion3D : zone de marche
- NavigationAgent3D : déplacement des PNJ
- Area3D : zone de détection ou de coup
- RayCast3D : rayon
- ShapeCast3D : coup balayé
- RigidBody3D : objet physique
- SoftBody3D : objet mou
- VehicleBody3D : voiture
- VehicleWheel3D : roue
- GPUParticles2D : particules 2D
- GPUParticlesCollision3D : particules qui rebondissent
- Decal node : autocollant projeté
- FogVolume : brouillard localisé
- ReflectionProbe node : reflets d'un lieu
- OccluderInstance3D : cache les objets masqués
- Visual Shader : shader par blocs
- CompositorEffect : effet d'image maison
- CSGShape3D : maquette de map
- Path3D : trajet ou route
- Parallax2D : plans qui défilent
- PointLight2D : lumière 2D
- Control nodes : éléments d'interface
- CanvasLayer : interface au-dessus du jeu
- Theme resource : style d'interface
- RichTextLabel : texte avec effets
- TouchScreenButton : bouton tactile
- create_tween : animation par code
- AudioStreamPlayer3D : son placé
- AudioStreamRandomizer : variations de sons
- AudioStreamInteractive : musique qui change de section
- AudioStreamSynchronized : couches de musique
- Audio buses : mixage
- TranslationServer : traduction
- MultiplayerSpawner : objets créés pour tous
- ENetMultiplayerPeer : réseau classique
- WebRTCMultiplayerPeer : réseau entre joueurs, web compris
- ResourceSaver : enregistrer des données
- Export templates : versions PC, web et mobile

## Nanos world (Lua)
Bac à sable multijoueur sur Unreal Engine 5, scripts en Lua 5.4. Relevé : janvier 2027 (doc a1.177). D'après la doc, le jeu est en test fermé (inscription à l'alpha) et son prix n'est indiqué sur aucune page lue : vérifier avant de promettre du gratuit. Le serveur dédié se télécharge sur Steam ou avec SteamCMD. Doc : https://docs.nanos-world.com

- Package : un dossier dans `Packages/` du serveur (minuscules, chiffres, tirets) avec `Package.toml`, `Server/Index.lua`, `Client/Index.lua`, `Shared/Index.lua`. Types : `script`, `game-mode` (un seul chargé), `map`, `loading-screen`, `c-module`
- Charger : `Config.toml`, section `[game]` (`map`, `game_mode`, `packages`). Recharger : commande console `package reload <nom>`. Créer un package : serveur lancé avec `--cli add package <nom>`. Port 7777
- Code : `Package.Require("fichier.lua")`, `Package.Export` pour partager entre packages (chaque package a son propre environnement Lua). `io` et une partie de `os` sont désactivés
- Réseau : le serveur décide. `Events.CallRemote`, `Events.BroadcastRemote`, `Events.SubscribeRemote` (distant) ; `Events.Call`, `Events.Subscribe` (même côté) ; `SetValue(clé, valeur, true)` pour synchroniser. Ne jamais croire le client : vérifier type, distance, droit et délai
- Classes : `Character`, `Weapon`, `Melee`, `Grenade`, `Prop`, `StaticMesh`, `VehicleWheeled`, `VehicleWater`, `Trigger`, `Light`, `Particle` côté monde ; `Sound`, `Canvas`, `WebUI`, `Widget` côté client seulement
- Services : `Input`, `Timer`, `Trace` (client), `Navigation` (client, demande un NavMesh), `Sky`, `PostProcess`, `Viewport`, `Database` (serveur), `Package.SetPersistentData` (petites données)
- Assets : références `pack::Nom` (ex. `nanos-world::SK_Male`). Assets perso : ADK sur Unreal 5.7, puis cuisson

Équivalences (les tableaux des autres fichiers n'ont pas de colonne nanos world) :

| Besoin | Nanos world |
|---|---|
| Déplacement | `Character` : `SetSpeedMultiplier`, `SetGaitMode`, `SetStanceMode` |
| Animation et ragdoll | `PlayAnimation`, `SetRagdollMode` |
| Caméra | `SetCameraMode`, `SetViewMode`, `SetFOVMultiplier` |
| Zone de coup | `Trigger` (`BeginOverlap`), `Trace.LineSingle` |
| Dégâts | `ApplyDamage`, côté serveur |
| Interface | `WebUI` (HTML et CSS), `Canvas`, `Widget` |
| Particules et son | `Particle` (Cascade, Niagara), `Sound` (`.ogg` possible) |
| Lumière et ciel | `Light`, `Sky.SetTimeOfDay`, `PostProcess` |
| Véhicule | `VehicleWheeled` : `SetEngineSetup`, `SetSteeringSetup`, `SetWheel` |
| IA | `Navigation.FindPathToLocation` (le guide IA de la doc est à lire avant) |
| Sauvegarde | `Database` (SQLite, MySQL, PostgreSQL), données persistantes |

## Équivalences Godot et Web

Pour Unity, Unreal, Blender et Roblox, voir le tableau de chaque fichier. Godot est gratuit, sans part sur les ventes.

| Besoin | Godot | Web (three.js) |
|---|---|---|
| Déplacement | CharacterBody3D | contrôleur maison ou ecctrl |
| Squelette et animation | AnimationPlayer, AnimationTree | AnimationMixer |
| IK | TwoBoneIK3D, LookAtModifier3D | CCDIKSolver ou par script |
| Zone de coup | Area3D, ShapeCast3D | three-mesh-bvh, Rapier |
| Caméra | Phantom Camera, SpringArm3D | caméra par script |
| Particules | GPUParticles3D | three.quarks, Points ou InstancedMesh |
| Lumière indirecte | SDFGI, VoxelGI, LightmapGI | environnement HDRI, lumière précalculée |
| Image finale | WorldEnvironment, CompositorEffect | nœuds TSL ou pmndrs/postprocessing |
| Terrain | Terrain3D | PlaneGeometry et bruit |
| Maquette | CSGShape3D, GridMap | BoxGeometry |
| Végétation | MultiMeshInstance3D | InstancedMesh |
| IA | NavigationAgent3D, LimboAI | grille A* ou recast |
| Son | AudioStreamPlayer3D | Web Audio, Howler.js |
| Interface | Control, Theme | HTML et CSS |
| Dialogues | Dialogue Manager, Dialogic | ink ou JSON |
| Sauvegarde | fichiers dans user:// | IndexedDB, localStorage |
| Véhicule | VehicleBody3D | Rapier et raycast |
| Tactile | TouchScreenButton | Pointer Events, nipplejs |
| Mesure | Profiler et moniteurs | stats-gl, Spector.js |
| Import depuis Blender | GLB, ou .blend directement | GLB compressé |
