# 09 · Maps : créer une carte de A à Z

Ordre conseillé : plan, grandes formes, routes, zones, test à pied, puis décor. Ne jamais décorer avant d'avoir testé.
À compléter avec `02-rendu.md` (Terrain et végétation, Eau, Décor et architecture) et `04-gameplay.md` (Level design et monde).

## Plan de départ
- world bible : règles du monde, chacune avec son effet sur la carte
- top-down layout sketch : plan vu de dessus, à faire en premier
- bubble diagram : zones en bulles reliées par des traits
- map scale in meters : taille chiffrée, par exemple 400 × 400 m
- traversal time budget : temps pour traverser, à pied et en véhicule
- player metrics : hauteur de saut, largeur de porte, vitesse de marche
- first-minute walkthrough : ce que le joueur voit pendant la première minute
- playable area boundary : limite de la zone jouable
- natural world borders : falaise, mer ou forêt au lieu d'un mur invisible
- kill volume : zone qui élimine ou replace le joueur tombé
- layout playtest : tester le trajet avec des cubes

## Types de structure
- linear level : un seul chemin
- hub-and-spoke layout : centre et branches
- looping layout : chemins qui reviennent, peu de culs-de-sac
- open zone structure : grandes zones séparées, pas un monde continu
- seamless world : aucun chargement visible
- island map : bordures naturelles, taille maîtrisée
- vertical city layout : quartiers empilés
- symmetrical arena : équilibre entre équipes
- room-and-corridor layout : pièces et couloirs
- metro-style zone graph : zones reliées comme un plan de métro

## Relief et géographie
- macro landforms : montagnes, vallées, plaines avant tout détail
- ridgelines and valleys : crêtes et creux qui guident
- drainage basin logic : l'eau descend, les rivières se rejoignent
- river carving : lit creusé dans le terrain
- cliff meshes on terrain : falaises en modèles 3D sur le relief
- terrace sculpting : plateaux en escalier
- coastline shaping : baies, caps et plages
- cave entrance terrain hole : trou dans le sol pour une grotte
- overhangs and arches : surplombs que l'image de relief ne sait pas faire
- mountain pass : col qui sert de passage
- non-destructive terrain layers : relief modifiable sans tout refaire
- real-world elevation data (DEM) : relief de vrais lieux

## Biomes et zones
- biome mask : image qui place chaque biome
- altitude and moisture biome rules : biome selon hauteur et humidité
- ecotone transition : zone mixte entre deux biomes
- district identity : chaque quartier a sa couleur, ses formes, ses sons
- landuse map : habitat, champs, industrie
- difficulty zones : niveau de danger par région
- resource distribution map : placement des ressources
- vegetation clearing : clairières pour respirer et combattre
- forest layering : grands arbres, buissons, herbe, débris au sol

## Routes et villes
- road hierarchy : autoroute, avenue, rue, ruelle
- procedural road network : routes générées selon le terrain
- road terrain conforming : le sol s'aplatit sous la route
- intersection meshes : carrefours propres
- sidewalk and curb kit : trottoirs et bordures
- city block subdivision : îlots découpés en parcelles
- building footprint extrusion : bâtiments élevés depuis un plan
- organic medieval street layout : rues irrégulières autour d'une place
- grid city plan : ville en damier
- plaza as anchor : place centrale qui sert de repère
- enterable building interiors : intérieurs accessibles
- alley shortcuts : ruelles qui coupent
- rooftop routes : trajets sur les toits
- bridge and tunnel crossings : passages qui créent du rythme
- settlement placement logic : village près de l'eau et des routes
- street furniture : bancs, lampadaires, poubelles, panneaux
- OpenStreetMap import : vraie ville comme base, données gratuites avec attribution

## Intérieurs et donjons
- floor plan first : plan de l'étage avant les murs
- doorway framing : la porte cadre la suite
- compression and release : couloir étroit puis grande salle
- multi-floor connectivity : étages reliés à plusieurs endroits
- lock-and-key dungeon graph : clés toujours accessibles avant la serrure
- secret room placement : indices visuels vers une salle cachée
- ceiling height variation : hauteur qui change l'émotion
- room purpose readability : on comprend l'usage de la pièce

## Maps multijoueur
- three-lane map : trois voies, facile à lire
- choke point : passage étroit et disputé
- flank route : chemin pour contourner
- power position : endroit fort, avec un point faible
- spawn protection : apparition hors de vue des ennemis
- spawn flipping logic : les points d'apparition changent de côté
- rotation timing : temps pour changer de zone
- engagement distance : distance de combat voulue par zone
- cover spacing : abris à intervalles réguliers
- head-height cover : abri qui laisse tirer debout
- line-of-sight blockers : obstacles contre les tirs trop longs
- objective placement : objectif à distance juste des équipes
- map callouts : nom simple pour chaque lieu
- death heatmap : carte des éliminations pour équilibrer

## Guider le joueur
- weenie landmark : grand monument visible qui attire
- light as guidance : la lumière indique le chemin
- color-coded paths : couleur par zone ou trajet
- framing reveal : une ouverture cadre l'objectif
- breadcrumbing : suite de petits éléments à suivre
- point of no return : passage sans retour, bien annoncé
- readable climbable surfaces : prises reconnaissables
- wayfinding signage : panneaux dans le décor
- distant silhouette layering : plans successifs à l'horizon

## Habillage et vie
- prop clustering : objets groupés, pas répartis au hasard
- ground clutter : cailloux, feuilles, déchets
- terrain blending at props : base des objets fondue dans le sol
- asset rotation and scale variation : cache la répétition
- wear paths : sol usé là où les gens passent
- history layering : ancien, récent, abîmé au même endroit
- ambient life : oiseaux, insectes, fumée, linge
- hero location : lieu mémorable, soigné en priorité
- interactive props : objets qui réagissent
- background vista mesh : décor lointain non jouable

## Génération automatique de map
- noise-based terrain generation : relief depuis plusieurs bruits
- island falloff mask : bords qui descendent vers la mer
- rule-based prop scattering : placement selon pente et altitude
- room template stitching : salles faites main, assemblées par code
- drunkard's walk : tunnels creusés au hasard
- maze generation algorithm : labyrinthe garanti
- Voronoi region map : territoires naturels
- minimum spanning tree corridors : toutes les salles reliées
- reachability validation : vérifier que tout est atteignable
- handcrafted and procedural mix : lieux clés à la main, reste généré
- async chunk generation : génération sans figer le jeu

## Carte affichée au joueur
- world map screen : carte plein écran
- map reveal by exploration : dévoilée en avançant
- map pins and markers : repères posés par le joueur
- minimap render camera : caméra du dessus pour la mini-carte
- stylized parchment map : carte dessinée sur parchemin
- floor selector : choix de l'étage
- GPS route line : trajet tracé

## Technique
- modular tile set : pièces de sol, mur, angle, plafond
- collision proxy meshes : collisions simples pour décor complexe
- navmesh bake validation : vérifier où les PNJ passent
- occluder placement : gros volumes qui cachent le reste
- sublevel organization : décor, lumière, gameplay séparés
- foliage density scaling : moins d'herbe sur petites machines
- streaming cell size : taille des morceaux chargés
- level of detail skyline : ville lointaine très simplifiée

## Outils gratuits pour les maps
Dépôts vérifiés le 26/12/2026.

| Outil | Usage | Licence | À savoir |
|---|---|---|---|
| [Tiled](https://github.com/mapeditor/tiled) | Maps 2D en tuiles | Plusieurs licences ouvertes selon les parties | Marche avec presque tous les moteurs |
| [LDtk](https://github.com/deepnight/ldtk) | Niveaux 2D modernes | MIT | Tuiles automatiques |
| [TrenchBroom](https://github.com/TrenchBroom/TrenchBroom) | Niveaux 3D en blocs | GPL-3.0 | Idéal style Quake, maquettes rapides |
| [Terrain3D](https://github.com/TokisanGames/Terrain3D) | Grand terrain Godot | MIT | Actif |
| [Gaea](https://github.com/gaea-godot/gaea) | Génération de maps Godot | MIT | Différent du logiciel Gaea de QuadSpinner |
| [Azgaar Fantasy Map Generator](https://github.com/Azgaar/Fantasy-Map-Generator) | Carte de monde fantasy | MIT | Dans le navigateur, bon plan de départ |
| [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | Générer depuis un exemple | MIT | Code de référence |
| [Infinigen](https://github.com/princeton-vl/infinigen) | Nature réaliste générée | BSD 3-Clause | Lourd, à alléger pour un jeu |
| [ez-tree](https://github.com/dgreenheck/ez-tree) | Arbres pour three.js | MIT | Web |
| [Material Maker](https://github.com/RodZill4/material-maker) | Textures de sol et de mur | MIT | Actif |

## Architecture et sensations d'espace
- prospect and refuge : vue dégagée puis abri, ça rythme la peur et le calme
- denial of view : cacher un peu le but pour donner envie
- foreshadowing : montrer tôt un lieu ou un danger à venir
- layered playspace : bas, milieu et haut jouables
- one-way drop : descente sans retour immédiat
- wraparound level : le niveau revient au point de départ
- threshold moment : passage marquant entre deux zones
- negative space courtyard : cour vide qui met en valeur le bâtiment
- human scale props : portes, chaises et marches pour sentir la taille
- oppressive ceiling : plafond bas qui écrase
- visual rhythm of columns : répétition qui guide le pas
- sound zones map : une ambiance sonore par lieu

## Lieux types
- abandoned village : maisons vides, objets laissés
- feudal Japanese castle : château, douves, toits courbes
- bamboo forest : tiges serrées, lumière filtrée
- shrine and torii path : escalier et portiques
- harbor and docks : quais, grues, bateaux
- subway station : quais, tunnels, néons
- hospital corridors : couloirs froids et répétitifs
- industrial factory : machines, passerelles, vapeur
- military outpost : murs, tours, projecteurs
- prison complex : cellules, cour, contrôle
- shopping mall : vitrines, étages ouverts
- suburban neighborhood : maisons, jardins, clôtures
- slum rooftops : toits serrés et bricolés
- desert canyon : parois, ombre, passages étroits
- swamp boardwalk : pontons, eau stagnante
- volcanic field : roche noire, lave, fumée
- sky islands : morceaux de terre suspendus
- crystal cave : grotte lumineuse
- sewer network : égouts, eau, grilles
- space station interior : modules, sas, hublots
- training dojo : salle d'entraînement et mannequins
- boss arena : espace lisible, abris prévus, entrée marquante

## Dangers et objets de map
- moving hazard timing : piège au rythme lisible
- environmental hazards : feu, gaz, vide, électricité
- explosive prop placement : barils placés avec intention
- interactive doors and elevators : portes et ascenseurs
- lever and pressure plate logic : leviers et dalles
- destructible shortcut wall : mur cassable vers un raccourci
- zipline and jump pad : tyrolienne et tremplin
- loot chest placement : coffre qui récompense la curiosité
- save point placement : sauvegarde avant le danger
- respawn point flow : retour au jeu rapide

## Contrôle qualité de map
- out-of-bounds test : chercher à sortir de la map
- stuck spot check : trouver les endroits où on reste coincé
- floating prop check : objets qui flottent
- texture seam check : raccords visibles
- light leak check : lumière qui traverse les murs
- navigation blind test : quelqu'un trouve-t-il le chemin sans aide
- worst-case view profiling : mesurer l'endroit le plus lourd
- collision walkthrough : longer tous les murs

## Équivalences par logiciel

| Besoin | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Terrain | Terrain | Landscape | grille sculptée ou Geometry Nodes | Terrain (voxels) |
| Matières du sol | Terrain Layers | Landscape Layers | peinture de masques | matériaux de Terrain |
| Végétation | arbres et détails de Terrain | Foliage Mode, PCG | Geometry Nodes, puis export du modèle | modèles, ou herbe de Terrain |
| Maquette en cubes | ProBuilder | Modeling Mode | cubes et grille | Parts |
| Routes | Splines package | Landscape Splines | courbes | segments ou modèles |
| Eau | HDRP Water, ou shader en URP | Water plugin | modèle et shader | eau de Terrain |
| Grand monde | Addressables, scènes additives | World Partition | découper avant l'export | StreamingEnabled |
| Déplacement des PNJ | NavMesh Surface | Nav Mesh Bounds Volume | hors sujet | PathfindingService |
| Interaction | trigger Collider | Trigger Box | hors sujet | ProximityPrompt |

Avec Blender MCP : modules et objets créés par script, alignés sur une grille, puis exportés.

## Spécificités nanos world (ADK UE5)
Utilise la colonne **Unreal** ci-dessus et [06-moteurs.md](06-moteurs.md#unreal-engine), plus ces règles ADK :
- Asset Pack isolé : tout créer dans `Content/MonPack/`, ne jamais modifier `NanosWorld/`
- Pas de physique brute dans le Level : spawner les props physiques côté serveur en Lua (`Prop`) pour qu'ils soient synchronisés
- GameMode Override vide : ne rien renseigner dans *World Settings* (géré par les scripts nanos world)
- Tag `Sun` sur le ciel/soleil : permet au cycle jour/nuit du jeu de remplacer ton Blueprint
- Player Start : placer les acteurs d'apparition (lus via `.GetMapSpawnPoints()`)
- Map Package et cooking : déclarer la référence `.umap` et le nom de package dans l'Asset Pack, puis *cook* pour client/serveur
