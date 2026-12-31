# 19 · Exemples de prompts complets

Modèles à adapter, écrits à partir du lexique. **Ils n'ont pas encore été testés** : ne jamais dire qu'ils ont déjà marché. Les prompts confirmés par l'utilisateur vont dans la mémoire du projet (fichier 20) et passent avant ces modèles.
Ne lire que l'exemple utile. Remplacer ce qui est entre crochets. Les valeurs sont des points de départ.

## Faible : retouche d'un coup (tous moteurs)
```
Dans [fichier du combat], ajoute un hit flash blanc de 60 ms sur l'ennemi quand l'épée touche. Ne change rien d'autre.
```

## Moyen : atterrissage (tous moteurs)
```
Quand le joueur retombe d'une hauteur de plus de 1 m : petite flexion à la réception, landing dust sous les pieds et son sourd. Plus la chute est haute, plus l'effet est fort. Le joueur garde le contrôle. Mets les réglages en haut du script.
```

## Fort : coup de sabre (Unity)
```
OBJECTIF : chaque coup de sabre doit paraître lourd et précis.
CONTEXTE : Unity [version], [URP ou HDRP]. Le joueur et l'ennemi existent dans [scène]. Ne modifie que [scripts autorisés].
TECHNIQUE :
- Swept collision detection : Physics.SphereCast le long de la lame, active seulement pendant les active frames, avec Animation Event.
- Hit stop : 70 ms, en ralentissant l'Animator des deux persos, pas tout le jeu.
- Trauma-based camera shake : Cinemachine Impulse, 0,15 s qui décroît, force réglable de 0 à 100 % dans les options.
- Slash trail : Trail Renderer de 0,12 s, pendant l'attaque seulement.
- Hit sparks : 12 particules orientées selon la normale de l'impact, en object pooling.
- Hit reaction : direction selon le sens du coup.
- Layered sound design : souffle, choc, résonance, hauteur aléatoire de ±7 %.
- Input buffering : 120 ms pour enchaîner.
CONTRAINTES : 60 images par seconde avec 10 ennemis, réglages regroupés dans un ScriptableObject. Uniquement des outils et assets gratuits, licence vérifiée.
Vérifie la version des packages avant de coder. Lance la scène, regarde une capture au moment de l'impact, corrige.
FINI QUAND : un coup ne touche qu'une fois par attaque ; les 4 retours arrivent ensemble ; aucun coup ne traverse à vitesse rapide ; à 0 % de secousse, la caméra reste fixe et l'impact reste lisible ; aucune erreur dans la console.
```

## Fort : combat au sabre (Roblox)
```
OBJECTIF : un combat au sabre réactif, juste pour tous les joueurs.
CONTEXTE : Roblox Studio, jeu en ligne. Architecture en ModuleScript.
TECHNIQUE :
- Le client joue tout de suite l'animation, le son et la traînée (Trail).
- RemoteEvent validation : le serveur vérifie distance, délai entre les coups et vie avant les dégâts.
- WorldRoot:GetPartBoundsInBox devant le joueur, pendant les images actives, par GetMarkerReachedSignal.
- Hit stop visuel : AnimationTrack:AdjustSpeed(0) pendant 60 ms, puis retour à la vitesse normale, côté client.
- UnreliableRemoteEvent pour montrer les étincelles aux autres joueurs.
- ParticleEmitter:Emit(12) au point touché.
- Secousse de caméra de 0,15 s, réglable dans les options.
CONTRAINTES : jouable au tactile, à la manette et au clavier. Uniquement des outils et assets gratuits, licence vérifiée.
Teste avec un serveur local et deux joueurs, puis corrige.
FINI QUAND : un client modifié ne peut pas infliger de dégâts à distance ; deux joueurs voient le même résultat ; ça marche sur l'émulateur de téléphone.
```

## Fort : explosion (Unreal)
```
OBJECTIF : une explosion puissante et lisible, en 3 temps.
CONTEXTE : Unreal [version], système Niagara dans [dossier].
TECHNIQUE :
- VFX timing : flash de 0,05 s, boule de feu de 0,4 s, fumée de 3 s.
- Shockwave ring avec screen-space distortion, 0,3 s.
- Flipbook texture pour le feu et la fumée, embers en GPU particles.
- Camera Shake asset selon la distance, force réglable de 0 à 100 % dans les options.
- Impulse force sur les objets proches, 30 débris au maximum, recyclés.
- Sound Attenuation asset, grave de près, étouffé de loin.
CONTRAINTES : effect scalability tiers en 3 niveaux, coût mesuré avec Unreal Insights. Uniquement des outils et assets gratuits, licence vérifiée.
FINI QUAND : on distingue les 3 temps ; la fumée ne cache pas l'ennemi plus de 1 s ; 3 explosions à la fois restent fluides ; à 0 % de secousse, la caméra reste fixe et l'explosion reste lisible.
```

## Fort : objet pour le jeu (Blender MCP)
```
OBJECTIF : un [katana] prêt pour le jeu, style [semi-réaliste].
CONTEXTE : Blender ouvert par MCP. Commence par l'inspection de la scène et ne supprime rien qui existe déjà.
TECHNIQUE :
- Échelle réelle en mètres : longueur [1 m], origin point placement dans la poignée.
- Modèle par script Python : lame, garde, poignée, fourreau séparé. Bevel modifier, faces propres.
- Matériaux Principled BSDF : acier, laque, tissu, avec roughness variation.
- UV, puis Cycles texture baking en 2K : albedo, normal, roughness, metallic, AO.
- 2 LOD : [8 000] et [2 000] triangles.
- Apply transforms, export [FBX ou GLB] avec les bons axes.
CONTRAINTES : fonctions gratuites seulement, aucun rig ou rendu payant. Une capture après chaque étape.
FINI QUAND : taille et pivot vérifiés ; aucune face inversée ; import testé dans [moteur] à la bonne taille.
```

## Très fort : arène de duel (tous moteurs)
```
OBJECTIF : une arène de duel mémorable, lisible en combat, au crépuscule.
CONTEXTE : [moteur et version], vue à la troisième personne, combat au sabre à 1 contre 1.
STYLE : [semi-réaliste], ambiance feudal Japan twilight, palette bleu nuit et orange. Une seule référence, décrite avec des mots.
GAMEPLAY : cour de 30 × 30 m, bords bloqués naturellement, une entrée marquante, deux zones un peu surélevées. Porte fermée pendant le duel.
TECHNIQUE :
- Greybox d'abord, player metrics respectées, combat testé avant tout décor.
- Landmark : un grand arbre ou un portique visible de loin.
- Value structure : sol clair, bords sombres, persos bien détachés par rim lighting.
- Lumière principale basse et chaude, moonlight fill, lanternes comme practical lights.
- Volumetric fog léger et au ras du sol, jamais à hauteur des lames.
- Modular kit : sol, mur, toit, escalier, sur une grille de 2 m.
- Prop clustering sur les bords, centre dégagé.
- Procedural wind sur les feuilles, pétales qui tombent.
- Ambient soundscape : vent, insectes, bois ; silence avant le duel.
CONTRAINTES : [60] images par seconde, collisions simples, triangles et matériaux comptés. Uniquement des outils et assets gratuits, licence vérifiée, ajoutés à CREDITS.md.
ORDRE : 1) maquette 2) combat testé 3) grandes formes 4) lumière 5) décor 6) son 7) optimisation. Capture après chaque étape.
FINI QUAND : la caméra ne se bloque nulle part ; les deux persos restent lisibles partout ; aucun trou de collision ; la cible d'images par seconde est tenue.
À ÉVITER : décor au centre, brouillard épais, trop de sources de lumière.
```

## Très fort : inventaire (tous moteurs)
```
OBJECTIF : un inventaire clair, utilisable à la souris, à la manette et au tactile.
CONTEXTE : [moteur], données des objets dans [fichier]. Interface actuelle à ne pas casser : [liste].
STYLE : même style que le jeu, 2 polices, 8-point spacing grid.
TECHNIQUE :
- Données séparées de l'affichage : objet, quantité, rareté, statistiques.
- Grille de [24] cases, inventory stacking, sort and filter.
- Item tooltip avec stat comparison arrows.
- Focus state très visible, focus memory, retour toujours sur le même bouton.
- Drag and drop à la souris, menu d'actions à la manette, appui long au tactile.
- Animation de 150 à 250 ms, low-latency UI sound.
- Textes par localization keys, 35 % de place en plus.
- Sauvegarde et rechargement avec numéro de version.
CONTRAINTES : lisible en 720p et en 4K, couleur jamais seule pour la rareté. Uniquement des outils et assets gratuits, licence vérifiée.
ORDRE : 1) données et tests 2) plan gris 3) navigation 4) style 5) animations et son.
FINI QUAND : tout est faisable sans souris ; aucun objet perdu ou doublé après sauvegarde ; aucun texte coupé dans la langue la plus longue.
À ÉVITER : logique du jeu dans l'interface, texte en dur.
```

## Très fort : rendre un jeu réaliste (web)
```
OBJECTIF : passer de [formes simples et couleurs plates] à une image réaliste, sans changer le gameplay.
CONTEXTE : three.js [version], rendu [WebGLRenderer ou WebGPURenderer], scène dans [fichier]. Vérifie la version installée et sa documentation : les effets ne sont pas les mêmes pour les deux rendus. Ne touche pas à [conduite, règles, commandes].
STYLE : [route enneigée en forêt, soleil bas], une seule référence décrite avec des mots.
MÉTHODE : une technique à la fois, dans l'ordre. Chacune a son interrupteur dans un panneau de réglages, pour comparer avec et sans. Après chaque étape : même point de vue, une capture, les images par seconde.
TECHNIQUE :
Matières
1) Procedural textures : Perlin / simplex noise à deux échelles, pour casser l'aplat du sol.
2) Normal map : grain du sol et [traces de pneus] en relief.
3) Roughness variation : [glace] brillante, [neige et pneus] mats.
4) Ambient occlusion : ombre douce sous les arbres et les objets.
Lumière
5) HDRI skybox : ciel CC0, utilisé aussi pour les reflets avec PMREM.
6) Soft shadows : ombres douces, bien calées autour du joueur.
7) Planar reflections : [lac] seulement, avec Reflector ou TSL reflector(), en demi-résolution.
8) Subsurface scattering : version simplifiée, lumière qui traverse [la neige] à contre-jour.
Vie et image
9) Particle system : [neige projetée] par les roues selon la vitesse, en object pooling.
10) Volumetric lighting : faisceau des phares, avec un fake volumetric cone si le vrai coûte trop cher.
11) Camera motion blur : léger, selon la vitesse, désactivable.
12) Color grading : tone mapping d'abord, puis contraste et teinte légers.
CONTRAINTES : [60] images par seconde sur [appareil]. Si une étape fait passer sous la cible, allège-la ou coupe-la, et dis-le. Préréglages bas, moyen, haut. Uniquement des outils et assets gratuits, licence vérifiée, ajoutés à CREDITS.md.
FINI QUAND : les 12 interrupteurs marchent ; le jeu se joue comme avant ; la cible d'images par seconde est tenue ; un tableau donne le coût de chaque technique en millisecondes.
À ÉVITER : tout activer d'un coup, bloom ou flou trop forts, reflet plan sur tout le sol.
```

## Max fort : petit jeu complet (web)
```
PROMPT 1 : BASE JOUABLE
Crée avec three.js un jeu [d'arène en vue de dessus], jouable en une main, en parties de 3 minutes. Vérifie la version installée et sa documentation. Formes simples, aucun asset externe. Déplacement, une attaque, un ennemi, vie, victoire, défaite, recommencer. Réglages en haut du fichier. Delta time pour garder la même vitesse sur tous les écrans. Lance le jeu et joue une partie avant de dire que c'est fini.

PROMPT 2 : SENSATIONS
Sans changer les règles : input buffering 120 ms, hit stop 60 ms, secousse 0,12 s, hit flash, recul, 10 étincelles, sons créés par Web Audio. Option pour réduire les secousses. Compare avant et après.

PROMPT 3 : CONTENU
3 ennemis aux silhouettes différentes, attaques annoncées, vagues plus dures, choix de 1 bonus sur 3 entre les vagues. Le jeu doit rester lisible.

PROMPT 4 : IMAGE ET SON
Style [low-poly flat shading], palette de 5 couleurs, une lumière principale, ombres douces, bloom léger, brouillard de fond. Musique avec une couche de plus en combat.

PROMPT 5 : FINITION
Écran titre, pause, options, commandes tactiles et manette, chargement, meilleur score. 60 images par seconde sur un téléphone moyen, premier chargement léger. Teste sur Chrome, Firefox et Safari. Donne la liste des défauts restants.
```

## Écriture : scène de dialogue
```
OBJECTIF : une scène de [2 minutes] où [perso A] cache quelque chose à [perso B].
CONTEXTE : univers et persos dans [fichier]. Respecte leur façon de parler et ne change pas leur passé.
TECHNIQUE : subtext, une idée par réplique, 120 caractères au maximum, enter late leave early, 1 choix qui a une delayed consequence.
FORMAT : tableau avec numéro unique, qui parle, texte, ton, geste, condition.
FINI QUAND : on reconnaît qui parle sans son nom ; le secret se devine sans être dit ; chaque branche rejoint la suite.
```

## Correction : jeu qui saccade (tous moteurs)
```
Le jeu saccade [où et quand]. Ne corrige rien tout de suite.
1) Mesure avec le profiler sur [appareil] : CPU ou GPU, temps moyen et pires images.
2) Donne les 3 causes les plus coûteuses avec leurs chiffres.
3) Corrige seulement la première, puis mesure au même endroit.
4) Montre avant et après. Si le gain est faible, reviens en arrière et dis-le.
```

## Amélioration : image plate (tous moteurs)
```
Voici une capture de [scène]. L'image est plate. Garde les modèles et le gameplay.
Règle dans cet ordre, avec une capture après chaque point : exposition et tone mapping, direction de la lumière principale, contact shadows, rim lighting sur le joueur, atmospheric perspective, color grading léger. Bloom faible. Arrête-toi dès que l'image est bonne et liste les valeurs changées.
```
