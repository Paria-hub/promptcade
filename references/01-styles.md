# 01 · Styles visuels et ambiances

Choisir UN style principal, puis 1 ou 2 ambiances maximum. Mélanger « photoréaliste » et « cel shading » donne un résultat confus.

## Réalisme
- photorealistic rendering : rendu proche de la photo, cadre toute la suite
- physically based lighting units : lumières en lux, lumens et candelas, intensités cohérentes
- photogrammetry assets : modèles scannés depuis de vraies photos
- scanned surface library : matériaux mesurés dans le réel
- real-world scale : 1 unité = 1 mètre, évite l'effet maquette
- surface imperfections : rayures, traces de doigts, poussière, casse l'aspect plastique
- micro detail normals : grain fin visible de près
- edge wear : usure sur les arêtes
- filmic look : contraste et hautes lumières façon cinéma
- physical camera : focale, ouverture et ISO comme un vrai appareil
- natural color palette : couleurs peu saturées, tirées du réel
- lens imperfections : petits défauts d'objectif, à doser
- grounded art direction : design crédible, rien d'exagéré

## Semi-réalisme
- semi-realistic proportions : anatomie correcte, légèrement idéalisée
- stylized PBR : matériaux physiques avec formes et couleurs simplifiées
- simplified detail density : moins de détails, mieux placés
- painterly textures : textures avec coups de pinceau visibles
- hand-painted albedo : ombres et reflets peints dans la couleur
- exaggerated silhouettes : formes poussées, lecture immédiate
- controlled roughness range : brillances limitées pour un rendu doux
- hero prop detailing : le détail va sur les objets importants
- soft gradient shading : dégradés doux au lieu de contrastes durs
- chunky bevels : arêtes larges qui attrapent la lumière

## Cartoon et stylisé
- cel shading : ombrage en aplats nets
- toon ramp texture : dégradé qui contrôle les paliers d'ombre
- two-tone shading : une couleur claire, une couleur d'ombre
- inverted hull outline : contour par coque retournée, bon sur formes lisses
- post-process edge detection outline : contour calculé à l'écran (profondeur + normales)
- variable line weight : trait épais ou fin selon l'endroit
- shape language : rond = gentil, carré = solide, triangle = danger
- flat color blocking : grands aplats de couleur
- saturated color palette : couleurs vives
- stylized specular highlight : reflet dessiné, bord net
- smear frames : images étirées pour les mouvements rapides
- rubber hose limbs : membres souples façon années 30
- bouncy proportions : grosses têtes et mains, corps compact
- halftone shading : ombres en points façon BD
- comic onomatopoeia : « BAM ! » affiché à l'impact
- clay render look : aspect pâte à modeler
- toy-like materials : plastique ou vinyle brillant, monde jouet

## Anime
- anime key visual lighting : lumière d'affiche, forte et dramatique
- SDF face shadow map : ombre du visage propre et contrôlée
- anisotropic hair ring : anneau de reflet dans les cheveux
- MatCap shading : éclairage peint dans une sphère, peu coûteux
- edited face normals : normales modifiées pour éviter les ombres sales
- speed lines : lignes de vitesse
- sakuga burst : séquence d'animation très poussée, courte
- limited animation on twos : une pose toutes les 2 images
- genga-style impact frame : image fixe très contrastée sur le coup
- eye highlight layers : reflets superposés dans les yeux
- cinematic ultimate cut-in : gros plan du perso pendant l'ultime

## 2D et pixel art
- pixel-perfect camera : pixels alignés, pas de scintillement
- limited color palette : 8 à 32 couleurs, forte cohérence
- dithering : trame de pixels pour simuler un dégradé
- sprite sheet animation : images de l'animation sur une planche
- sub-pixel animation : mouvement par changement de couleur
- hue shifting : ombres froides, lumières chaudes
- selective outlining : contour coloré selon la lumière
- autotiling : les tuiles se raccordent seules
- nine-slice sprites : cadres d'interface étirables
- normal-mapped sprites : sprites 2D qui réagissent à la lumière
- parallax layers : plans qui défilent à vitesses différentes
- parallax scroll factor : vitesse de chaque plan par rapport à la caméra, à régler à l'œil (ciel 0,1 ; montagnes 0,3 ; arbres 0,6 ; sol 1 ; feuillage devant 1,3)
- infinite background loop : image sans raccord répétée, chaque copie sortie de l'écran repasse devant
- perspective camera parallax : plans posés à des profondeurs différentes, la caméra crée l'effet seule ; marche aussi en 3D
- HD-2D : sprites pixel dans un décor 3D avec effets modernes
- cutout animation : personnage 2D en pièces articulées
- frame-by-frame animation : chaque image dessinée
- vector art style : formes nettes à toute taille
- palette swap : recolorer un sprite en changeant sa palette
- CRT shader : écran cathodique, lignes et courbure
- Mode 7 perspective : sol 2D incliné façon SNES

## Low poly, voxel et rétro 3D
- low-poly flat shading : facettes visibles, sans lissage
- vertex color shading : couleur stockée dans les sommets, sans texture
- gradient atlas texturing : une petite texture de dégradés pour tout le jeu
- voxel art : monde en cubes
- greedy meshing : fusion des faces de voxels, gros gain de performance
- PS1 vertex jitter : sommets qui tremblent
- affine texture warping : textures déformées façon PS1
- low-resolution render target : rendu en petit puis agrandi
- point-filtered textures : textures pixelisées, non lissées
- pre-rendered backgrounds : décors en images fixes
- diorama composition : petite scène isolée, façon maquette
- papercraft look : monde en papier plié

## Ambiances
- dark gritty mood : sale, rouillé, désaturé
- cozy atmosphere : lumière chaude, formes rondes, rythme lent
- dreamlike surrealism : espaces impossibles, logique de rêve
- liminal space : lieux vides et familiers, malaise
- analog horror : VHS, bandes abîmées, signal instable
- found footage camera : caméscope tenu à la main, image qui tremble, date et batterie à l'écran
- field guide pages : carnet trouvé dans le jeu, croquis de la créature et notes manuscrites
- survival rules signage : panneaux de règles étranges, qui font peur sans montrer le danger
- satellite map mystery : carte vue du ciel avec un détail anormal à repérer
- cosmic horror scale : gigantisme, l'humain est minuscule
- folk horror : rites, campagne, bois et paille
- body horror : anatomie déformée
- gothic architecture : arcs brisés, vitraux, verticalité
- brutalist megastructures : béton massif, échelle écrasante
- cyberpunk neon city : néons, pluie, publicités, sols mouillés
- synthwave palette : magenta, cyan, soleil couchant, grille
- steampunk machinery : laiton, vapeur, engrenages
- post-apocalyptic overgrowth : ruines reprises par la végétation
- high fantasy vista : panoramas grandioses, magie visible
- dark fantasy decay : royaume mourant, cendre et ruine
- noir lighting : noir et blanc, stores, fumée
- wuxia elegance : tissus flottants, brume, combats aériens
- retro-futurism : le futur vu par le passé
- Frutiger Aero : verre, eau, ciel bleu, années 2000
- solarpunk greenery : ville verte et optimiste
- western dust haze : poussière, soleil bas, tons ocre
- frozen wasteland : blanc, bleu, vent, visibilité réduite
- underwater ambience : lumière filtrée, particules en suspension
- space opera scale : vaisseaux géants, nébuleuses

## Direction artistique et composition
- art bible : document qui fixe le style, à créer en premier
- style guide constraints : règles chiffrées (couleurs, tailles, densité)
- silhouette readability : reconnaissable en ombre noire
- focal point : un endroit qui attire l'œil
- rule of thirds : sujet placé sur les tiers
- leading lines : lignes du décor qui guident le regard
- value structure : organisation clair / foncé, avant la couleur
- complementary color scheme : couleurs opposées, fort contraste
- color script : évolution des couleurs selon l'histoire
- visual hierarchy : l'important se voit d'abord
- foreground framing : élément proche qui encadre la scène
- negative space : du vide pour faire respirer
- big-medium-small detail : répartition des tailles de formes
- environmental storytelling : le décor raconte sans texte
- set dressing : placement des accessoires pour la vie du lieu

## Techniques de peinture et de dessin
- world-space gradient : dégradé commun à tout le décor
- top-down light gradient : haut clair, bas foncé
- curvature highlight edges : arêtes éclaircies
- tinted ambient occlusion : ombres bleutées au lieu de noires
- brush stroke normal map : lumière cassée en coups de pinceau
- watercolor bleed edges : bords d'aquarelle
- ink wash rendering : encre diluée, style sumi-e
- cross-hatching shader : ombres en hachures
- paper grain overlay : grain de papier
- pastel color scheme : couleurs douces
- gouache flat shapes : aplats mats
- impasto texture : peinture épaisse
- oil paint anisotropic smear : traînées de peinture à l'huile
- line boil : trait qui tremble
- mixed frame rate animation : perso saccadé, décor fluide
- stylized cloud cards : nuages peints sur plans
- fluffy foliage spheres : feuillage en boules douces
- graphic shadow shapes : ombres dessinées, nettes
- colored outlines : contours teintés

## Styles précis à demander
- Ukiyo-e print style : estampe japonaise
- woodcut style : gravure sur bois
- stained glass style : vitrail
- pop art style : couleurs franches, points
- art deco style : lignes dorées, géométrie
- art nouveau style : courbes végétales
- Bauhaus geometry : formes simples, couleurs primaires
- children's book illustration : livre pour enfants
- graphic novel noir : noir profond et une couleur
- monochrome plus accent color : une seule couleur forte
- infographic flat style : icônes et formes plates
- felt and yarn look : feutrine et laine
- origami style : papier plié net
- plastic brick world : monde en briques
- miniature tilt-shift look : effet maquette
- claymation frame stepping : pâte à modeler saccadée
- wireframe hologram style : lignes lumineuses
- one-bit graphics : deux couleurs seulement
- ASCII rendering : image en caractères
- 16-bit JRPG palette : couleurs de l'époque
- early 3D console look : textures basses, brouillard
- VHS overlay : bande vidéo
- thermal vision look : vision de chaleur
- night vision look : vert et grain

## Ambiances de plus
- feudal Japan twilight : crépuscule, lanternes, brume
- cherry blossom spring : pétales, rose et vert
- autumn melancholy : feuilles rousses, soleil bas
- blood moon night : nuit rouge
- stormy coastline : vagues, vent, gris
- haunted forest : troncs noirs, brume basse
- tropical paradise : turquoise, soleil fort
- rainy city night : reflets et parapluies
- abandoned amusement park : manèges rouillés
- Victorian gaslight : gaz, brouillard, briques
- cold war bunker : béton, voyants, câbles
- alien ecosystem : plantes et lumière inconnues
- heavenly realm : or, nuages, colonnes
- hellscape : feu, roche, ciel rouge
- candlelit interior : bougies, ombres vivantes

## Cohérence du style
- mood board : images de référence réunies
- style frame : une image qui montre le rendu final
- north star image : la référence unique à viser
- style do and don't list : ce qu'on veut, ce qu'on refuse
- master material set : quelques matériaux pour tout le jeu
- consistent edge language : mêmes arêtes partout
- saturation budget : couleurs vives gardées pour l'important
- palette swatch file : couleurs exactes en codes hex
- squint test : plisser les yeux pour juger l'image
- grayscale test : vérifier en noir et blanc
- side-by-side reference check : comparer à la référence
- UI and world style match : interface assortie au jeu

## Équivalences par logiciel

| Style | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Réaliste | HDRP, ou URP bien réglé | Lumen, Nanite | Cycles | SurfaceAppearance, éclairage Realistic |
| Cartoon | Unity Toon Shader, Shader Graph | Toon Shader BSDF (expérimental) ou post-process | Shader to RGB, Line Art | couleurs unies, Highlight |
| Contours | coque retournée ou plein écran | Post Process Material | Line Art, Freestyle | Highlight |
| Pixel art | 2D URP, pixel perfect | Paper 2D | rendu basse résolution | images en ImageLabel |
| Low poly | matériau simple, une palette | Nanite inutile | flat shading | MeshPart à couleurs unies |
| Peinture | textures peintes, Kuwahara maison | post-process | Texture Paint | textures peintes |
