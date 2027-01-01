# 02 · Rendu : lumière, matériaux, caméra, post-traitement, optimisation

Valable dans tous les moteurs. Les noms propres à un moteur sont dans `06-moteurs.md`.

## Lumière
- global illumination : la lumière rebondit et colore les surfaces voisines
- indirect lighting : lumière reçue après rebond
- three-point lighting : principale, remplissage, contour
- key-to-fill ratio : contraste entre lumière et ombre
- rim lighting : liseré lumineux qui détache le personnage
- image-based lighting (IBL) : la scène est éclairée par une image 360°
- HDRI skybox : ciel à haute dynamique qui sert de lumière
- baked lightmaps : lumière précalculée, rapide mais fixe
- light probes : sondes qui éclairent les objets mobiles
- irradiance volume : grille 3D de lumière indirecte
- mixed lighting : décor précalculé, objets en temps réel
- area lights : sources larges, reflets et ombres doux
- emissive lighting : surfaces qui éclairent
- light cookies / gobos : motif projeté (feuilles, stores)
- IES light profiles : forme réelle d'une ampoule
- light linking : une lumière n'affecte que certains objets
- clustered forward lighting : beaucoup de lampes sans exploser le coût
- time-of-day cycle : cycle jour / nuit
- golden hour lighting : soleil bas, chaud, ombres longues
- chiaroscuro : fort contraste ombre / lumière
- motivated lighting : chaque lumière a une source visible
- light flicker curve : vacillement de torche ou de néon
- bounce light color bleeding : un mur rouge teinte le sol

## Ombres et occlusion
- shadow mapping : technique d'ombre de base
- cascaded shadow maps : ombres du soleil nettes de près, larges au loin
- soft shadows : bords d'ombre doux
- PCSS contact-hardening shadows : ombre nette au contact, floue au loin
- contact shadows : petites ombres qui posent les objets au sol
- ambient occlusion : assombrit coins et creux
- ground-truth ambient occlusion (GTAO) : occlusion d'écran plus juste
- baked AO map : occlusion stockée en texture
- blob shadow : simple rond sous le perso, très léger
- shadow bias tuning : corrige les ombres striées ou décollées
- capsule shadows : ombres douces de personnage à bas coût

## Reflets et transparence
- screen space reflections (SSR) : reflets de ce qui est à l'écran
- planar reflections : reflet exact sur surface plane, coûteux
- reflection probes : reflets capturés à un endroit
- box-projected cubemap : sonde corrigée pour une pièce
- mirror render texture : miroir par seconde caméra
- wet surface shader : sol mouillé, sombre et brillant
- puddle mask : placement des flaques
- Fresnel effect : reflet plus fort en angle rasant
- refraction : déformation à travers verre ou eau
- order-independent transparency : transparents triés correctement
- interior mapping : fausses pièces derrière les vitres

## Ray tracing et upscaling
- hardware ray tracing : rayons calculés par le GPU
- ray-traced reflections : reflets exacts, même hors écran
- ray-traced shadows : ombres exactes et douces
- path tracing : simulation complète, référence de qualité
- ReSTIR : beaucoup de lumières avec peu de rayons
- denoising : nettoie le bruit du ray tracing
- temporal upscaling : image reconstruite depuis une résolution plus basse
- DLSS / FSR / XeSS : technologies d'upscaling des constructeurs
- frame generation : images intermédiaires, ajoute de la latence
- dynamic resolution scaling : la résolution baisse si le GPU sature

## Matériaux PBR
- PBR materials : matériaux au comportement physique
- PBR textures : jeu complet albedo, normal, roughness, metallic, AO
- metallic-roughness workflow : le standard des moteurs et du glTF
- albedo map : couleur pure, sans ombre
- normal map : faux relief
- roughness variation : brillance non uniforme, clé du réalisme
- height map : relief en niveaux de gris
- channel packing : plusieurs masques dans une texture
- subsurface scattering : lumière qui traverse peau, cire, feuilles
- clear coat : vernis de carrosserie
- anisotropic reflections : reflets étirés, métal brossé
- sheen : velouté des tissus
- iridescence : couleur qui change avec l'angle
- transmission material : vrai verre avec épaisseur
- parallax occlusion mapping : relief simulé sans polygones
- displacement : relief réel de la géométrie
- tessellation : ajoute des triangles pour ce relief
- material variants : versions d'un matériau (neuf, usé, mouillé)
- material layering : empiler peinture, rouille, poussière
- triplanar mapping : texture sans dépliage UV
- texture bombing : casse la répétition visible
- macro variation : grandes taches de couleur pour les sols
- trim sheets : bande de détails réutilisée partout
- tiling textures : textures répétables sans raccord
- texel density : même netteté sur tous les objets
- decals : autocollants projetés (sang, impacts, affiches)
- edge decals : bandes d'usure posées sur les arêtes, détail sans high poly
- mesh decals : détails collés sur la surface par de la géométrie (vis, joints, rayures)
- decal overdraw and z-fighting : trop de bandes transparentes superposées ralentissent, un décalage trop faible scintille
- vertex painting : mélange de matières peint sur le modèle
- emissive mask : zones lumineuses d'un matériau
- detail mapping : seconde texture fine visible de près
- procedural textures : textures générées par calcul

## Shaders
- noise displacement : bruit qui déforme une surface
- Perlin / simplex noise : bruit doux pour nuages et terrain
- Voronoi noise : cellules, craquelures, écailles
- fractal Brownian motion (fBm) : plusieurs bruits superposés
- domain warping : bruit déformé par un bruit, aspect organique
- signed distance fields (SDF) : formes par calcul, fusion facile
- raymarching : rendu de volumes et de SDF
- animated normals : relief qui bouge (eau, énergie)
- vertex shader animation : mouvement calculé par le GPU
- UV scrolling : texture qui défile
- flow map : direction d'écoulement peinte
- gradient mapping : gris converti en palette
- stencil buffer masking : portails, vision à travers les murs
- depth fade : fond doux au contact d'un objet
- compute shader : calcul libre sur le GPU
- signed-distance text rendering : texte net à toute taille

## Atmosphère, ciel et météo
- atmosphere scattering : couleur réaliste du ciel
- atmospheric perspective : le lointain devient pâle et bleuté
- volumetric lighting : lumière visible dans l'air
- god rays : rayons de soleil
- volumetric fog : brouillard qui réagit aux lumières
- height fog : brouillard au ras du sol
- volumetric clouds : nuages en vrai volume
- dynamic weather system : pluie, neige, orage qui s'enchaînent
- snow accumulation shader : la neige couvre le dessus
- lightning flash exposure : éclair qui illumine la scène
- aerial haze layers : couches de brume entre les plans
- starfield skybox : ciel étoilé

## Eau
- water shader : couleur, profondeur, reflets, mousse
- Gerstner waves : vagues mathématiques aux crêtes pointues
- FFT ocean : océan réaliste
- shoreline foam : mousse au bord
- caustics : reflets dansants au fond
- depth-based water color : clair au bord, sombre au fond
- interactive ripples : ondes au passage du perso
- buoyancy : flottaison des objets
- terrain water : eau posée dans le relief (lacs, rivières)
- wet shoreline blending : sable mouillé au bord

## Terrain et végétation
- heightmap terrain : sol depuis une image de relief
- hydraulic erosion : relief creusé par l'eau
- terrain splat map : mélange herbe, roche, sable
- slope-based texturing : roche automatique sur les pentes
- instanced foliage : milliers de plantes en un appel
- alpha cut foliage : feuilles découpées par transparence nette
- alpha-to-coverage : bords de feuilles plus propres
- procedural wind : vent calculé dans les plantes
- interactive grass bending : herbe qui se couche au passage
- two-sided foliage shading : feuilles éclairées par transparence
- foliage normal transfer : arbres doux, sans facettes
- scatter density mask : zones de plantation contrôlées
- octahedral impostors : arbres lointains en images
- biome blending : passage progressif entre biomes

## Décor et architecture
- modular kit : pièces qui s'assemblent sur une grille
- modular facades : façades en modules
- greybox / blockout : niveau en cubes avant le décor
- snap grid metrics : tailles fixes pour tout raccorder
- procedural modeling : modèles générés par règles
- hard-surface modeling : modélisation mécanique précise (rivets, arêtes, panneaux)
- parametric modeling : géométrie contrôlée par dimensions et paramètres
- procedural instancing : copies placées par algorithme
- spline-based placement : routes, clôtures, câbles sur courbe
- kitbashing : assembler des morceaux existants
- weighted normals : chanfreins propres sans high poly
- high-to-low poly baking : détails transférés en texture
- destructible environment : décor cassable
- skyline backdrop : fausse ville au loin
- window light variation : fenêtres allumées au hasard

## Post-traitement
- post-processing stack : chaîne d'effets d'image
- bloom : halo autour des zones lumineuses
- selective bloom : halo sur certains objets seulement
- color grading : étalonnage, ambiance finale
- color correction : corriger exposition et balance
- 3D LUT : table de couleurs pour appliquer un look
- ACES tone mapping : conversion HDR cinéma, contrastée
- AgX tone mapping : plus doux, couleurs vives mieux gérées
- auto exposure : l'œil s'adapte à la lumière
- chromatic aberration : franges colorées, très faible dose
- vignette : bords assombris
- film grain : grain d'image
- depth of field : arrière-plan flou
- bokeh shape : forme des flous lumineux
- motion blur per object : flou des objets rapides
- camera motion blur : toute l'image se floute avec la vitesse de la caméra
- lens flare : reflets d'objectif
- lens dirt : poussière visible dans les halos
- sharpening pass : netteté finale
- split toning : ombres et lumières de teintes différentes
- Kuwahara filter : effet peinture
- pixelation pass : image pixelisée
- fullscreen damage overlay : bord rouge quand on est touché

## Anticrénelage
- TAA : lisse dans le temps, peut baver
- SMAA : bon compromis sans flou temporel
- MSAA : bords de géométrie propres, bon en VR et mobile
- FXAA : très léger, un peu flou
- specular aliasing reduction : évite les reflets qui scintillent

## Caméra et cinématique
- third-person spring arm : caméra qui recule et évite les murs
- over-the-shoulder camera : caméra épaule
- shoulder swap : changer d'épaule
- lock-on camera : caméra verrouillée sur l'ennemi
- camera collision avoidance : ne traverse pas les murs
- camera lag and damping : suivi souple
- look-ahead framing : regarde vers où on va
- dead zone / soft zone : zone où la caméra ne bouge pas
- dynamic FOV : champ qui s'élargit avec la vitesse
- dolly zoom : effet vertigo
- crane shot : mouvement de grue
- orbit camera : tourne autour du sujet
- isometric orthographic camera : vue iso sans perspective
- cinematic letterbox : bandes noires
- camera blending : transition douce entre caméras
- handheld camera noise : léger tremblé réaliste
- focal length choice : 24 mm large, 50 mm neutre, 85 mm portrait
- shot reverse shot : champ contre-champ en dialogue
- in-engine cutscene : cinématique jouée en temps réel
- photo mode : mode photo pour le joueur

## Optimisation
- frame budget : 16,6 ms par image à 60 fps, 33,3 ms à 30
- GPU profiling : mesurer ce qui coûte au GPU
- CPU-bound vs GPU-bound : savoir qui bloque avant d'optimiser
- draw call batching : regrouper les objets à dessiner
- GPU instancing : une commande pour des milliers de copies
- level of detail (LOD) : modèles simplifiés au loin
- hierarchical LOD : groupes d'objets fusionnés au loin
- building impostors : immeubles lointains remplacés par des images ; garder les vrais modèles de près
- frustum culling : ignore ce qui est hors caméra
- occlusion culling : ignore ce qui est caché
- distance culling : coupe les petits objets loin
- texture streaming : charge les textures selon la distance
- texture compression (BC7 / ASTC / KTX2) : moins de mémoire
- mipmaps : versions réduites, moins de scintillement
- mesh quantization : positions et UV stockées avec moins de précision, modèles plus légers ; trop poussée, elle déforme
- overdraw reduction : éviter les transparents empilés
- texture atlas : plusieurs textures en une
- object pooling : réutiliser au lieu de créer / détruire
- garbage collection spikes : saccades dues à la mémoire
- level streaming : charger le monde par morceaux
- async loading : charger sans figer
- shader prewarming : évite les saccades de compilation
- multithreaded job system : répartir le calcul
- tick rate reduction : mettre à jour moins souvent le lointain
- spatial partitioning : recherche rapide des voisins (grille, octree)
- mesh simplification : réduire les triangles
- memory budget : limite de RAM / VRAM fixée
- quality presets : bas, moyen, haut, ultra
- 1% low frame time : mesure des saccades, mieux que la moyenne
- floating origin : évite les tremblements dans un monde immense

## Lumière avancée
- light layers : lumière limitée à certains objets
- light temperature in kelvin : 2700 K chaud, 6500 K neutre
- practical lights : lampes visibles dans le décor
- negative fill : assombrir un côté exprès
- kicker light : lumière rasante de côté
- silhouette backlight : contre-jour
- pool of light : tache de lumière dans le noir
- light falloff control : distance d'éclairage
- shadow color tint : ombres colorées
- moonlight fill : bleu doux de nuit
- subtle light animation : intensité qui respire
- exposure per zone : exposition différente dedans et dehors
- sky occlusion : moins de ciel sous un toit
- lightmap resolution budget : netteté des ombres précalculées

## Matières à décrire
- brushed metal : métal brossé
- rusted steel : acier rouillé
- wet asphalt : bitume mouillé
- mossy stone : pierre moussue
- cracked plaster : plâtre fissuré
- polished marble : marbre poli
- worn leather : cuir usé
- silk fabric : soie
- translucent paper wall : cloison de papier
- lacquered wood : bois laqué
- straw and thatch : paille et chaume
- frosted glass : verre dépoli
- ice material : glace avec bulles et fissures
- wax and candle material : cire
- gold leaf : feuille d'or
- damascus blade pattern : motif de lame
- carbon fiber : fibre de carbone
- car headlight glass : optique de phare
- mud with footprints : boue avec traces
- snow sparkle : neige qui scintille

## Shaders utiles
- height-based blending : la terre remplit les creux
- world-aligned dust : poussière sur le dessus
- wetness parameter : un réglage pour tout mouiller
- damage mask reveal : dégâts qui apparaissent
- dithered fade : objet qui s'efface devant la caméra
- x-ray silhouette : perso visible derrière un mur
- hit flash parameter : flash réglable par matériau
- curved world shader : monde courbé
- fake interior glow : lueur derrière les fenêtres
- cheap fake fur : fourrure légère
- per-instance color variation : teinte différente par copie
- render texture trails : traces dans la neige ou le sable
- shader complexity view : voir les zones coûteuses
- texture sample budget : nombre de textures limité

## Caméra de plus
- fixed cinematic camera : plan imposé
- side-scroller camera : vue de côté
- top-down camera : vue du dessus
- first-person head bob : tête qui bouge en marchant
- camera occlusion fade : murs rendus transparents
- target group framing : cadrer plusieurs persos
- kill cam : ralenti sur l'élimination
- whip pan : pivot très rapide
- push-in shot : avancée lente vers le visage
- low angle hero shot : contre-plongée
- Dutch angle : caméra penchée
- establishing shot : plan large du lieu
- match cut : deux plans qui se répondent
- camera sensitivity curve : vitesse de caméra réglable

## Optimisation de plus
- CPU frame time breakdown : temps par système
- triangle budget per scene : triangles max à l'écran
- material count reduction : moins de matériaux
- shadow distance limit : ombres coupées au loin
- static batching : décor fixe regroupé
- animation culling : perso hors écran non animé
- physics sleep : objets immobiles endormis
- texture max size : taille limite par type
- audio memory budget : mémoire des sons
- startup time budget : temps de lancement
- thermal throttling test : test long sur mobile
- device tier testing : petite, moyenne et grosse machine
- before and after capture : mesurer avant et après chaque changement
- performance regression check : vérifier que rien n'a ralenti

## Équivalences par logiciel

| Besoin | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Lumière indirecte | Adaptive Probe Volumes, lightmaps, SSGI selon le pipeline | Lumen | Cycles | automatique |
| Reflets | Reflection Probe, SSR | Lumen Reflections | Cycles | EnvironmentSpecularScale |
| Brouillard | Fog, volumétrique en HDRP | Exponential Height Fog | Principled Volume | Atmosphere |
| Matériau | Lit, Shader Graph | Material, Material Instance | Principled BSDF | SurfaceAppearance, MaterialVariant |
| Image finale | Volume Profile | Post Process Volume | Compositor | effets de Lighting |
| Niveau de détail | LOD Group | Nanite ou LOD | modificateur Decimate | RenderFidelity, SLIM |
| Copies nombreuses | GPU Resident Drawer | Instanced Static Mesh | instances | même MeshId réutilisé |
| Caméra | Cinemachine | Spring Arm, Sequencer | caméra | CurrentCamera par script |
| Mesure | Profiler, Frame Debugger | Unreal Insights | statistiques de scène | MicroProfiler |
