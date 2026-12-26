# 16 · Production : de l'idée à la sortie

## Trouver et cadrer l'idée
- high concept pitch : le jeu en une phrase
- unique selling point : ce que les autres n'ont pas
- design pillars : 3 règles qui guident tous les choix
- target audience : à qui le jeu s'adresse
- comparable games list : jeux proches et ce qu'on change
- player fantasy : ce que le joueur rêve d'être
- game design document (GDD) : règles du jeu écrites, court et à jour
- one-page design : tout le jeu sur une page
- scope definition : taille réelle du projet
- must, should, could list : indispensable, utile, bonus
- risk list : ce qui peut bloquer, testé en premier
- anti-goals : ce que le jeu ne sera pas

## Étapes de fabrication
- paper prototype : tester l'idée sans ordinateur
- throwaway prototype : test rapide qu'on jette
- fun test before art : amusant avec des cubes avant le visuel
- first playable : première version jouable
- pre-production : préparer style, outils et une zone modèle
- production milestones : étapes datées avec un résultat visible
- alpha build : tout est jouable, pas encore beau
- beta build : tout est là, on corrige
- content lock : plus de nouveau contenu
- release candidate : version prête si aucun bug grave
- gold build : version finale
- exit criteria : conditions pour passer à la suite
- post-mortem : bilan honnête après la sortie

## Organisation
- task board : à faire, en cours, fini
- small shippable tasks : tâches finies en une journée
- definition of done : ce que « fini » veut dire
- backlog grooming : trier les idées
- weekly playable build : une version jouable par semaine
- time tracking estimate : comparer prévu et réel
- asset naming convention : noms de fichiers réguliers
- folder structure : dossiers clairs dès le début
- asset checklist : liste des objets à créer
- asset pipeline document : étapes de création d'un objet
- backup rule 3-2-1 : 3 copies, 2 supports, 1 ailleurs
- Git LFS for large files : gros fichiers dans Git
- branch per feature : une branche par fonction
- changelog : liste des changements

## Travailler avec une IA
- context file (CLAUDE.md) : règles du projet lues à chaque session
- one feature per prompt : une demande à la fois
- acceptance criteria : ce qu'on doit pouvoir vérifier
- file scope limit : fichiers autorisés et interdits
- plan before code : plan validé avant de coder
- screenshot feedback loop : montrer l'image, corriger
- reference image input : image pour guider le style
- known-good checkpoint : sauvegarde avant une grosse demande
- version-specific documentation : doc de la bonne version
- ask for alternatives : 2 ou 3 approches avant de choisir
- regression reminder : vérifier que l'ancien marche encore
- new session per topic : une session par sujet, moins de tokens

## Tests et bugs
- smoke test : le jeu se lance et les bases marchent
- regression test : ce qui marchait marche encore
- edge case test : cas bizarres
- soak test : laisser tourner longtemps
- compatibility test : plusieurs PC et téléphones
- balance test : difficulté et économie
- first-time user test : quelqu'un qui découvre
- think-aloud playtest : le joueur dit ce qu'il pense
- silent observation : regarder sans aider
- playtest survey : 5 questions courtes
- bug severity levels : bloquant, grave, mineur
- bug report template : étapes, attendu, obtenu, capture
- repro rate : fréquence du bug
- known issues list : bugs connus
- test checklist per build : liste à cocher
- save corruption test : couper pendant la sauvegarde
- network loss test : couper Internet en jeu

## Version finale
- development versus release build : version de test, version joueur
- automated build : version créée toute seule
- build size report : ce qui pèse lourd
- code stripping : retirer le code inutile
- crash reporting : recevoir les erreurs des joueurs
- version numbering : 1.0.0, 1.0.1
- app icon and splash screen : icône et écran d'ouverture
- first launch settings : bonne qualité dès le départ
- clean install test : essai sur une machine vierge
- save compatibility check : anciennes parties lisibles
- day-one patch : premier correctif

## Page et présentation
- store page copy : texte clair, action d'abord
- short description hook : accroche en deux lignes
- capsule art : image de couverture, lisible en petit
- gameplay-first trailer : du jeu dans les 5 premières secondes
- 30 to 60 second trailer : bande-annonce courte
- screenshot variety : lieux et actions différents
- animated GIF loop : boucle courte et parlante
- free demo : version d'essai
- press kit : images, textes et contact réunis
- store tags selection : tags justes, pas à la mode
- localized store page : page traduite
- devlog : journal de création
- community server : lieu d'échange avec les joueurs
- wishlist campaign : faire ajouter le jeu à la liste de souhaits
- content creator outreach : contacter des vidéastes
- festival submission : participer à un festival en ligne
- launch day checklist : liste du jour J

## Publication
- Steam release : 100 $ par jeu selon les guides, donc pas gratuit
- itch.io release : publication gratuite
- Roblox publishing : publication gratuite depuis Studio
- web build hosting : jeu jouable dans le navigateur
- Google Play release : frais d'inscription, à vérifier
- App Store release : abonnement développeur, à vérifier
- console certification : validation par le fabricant
- age rating questionnaire : classification d'âge
- early access plan : vendre avant la fin, avec un vrai plan
- regional pricing : prix par pays

## Gagner de l'argent proprement
- premium price : paiement unique
- cosmetic-only shop : seulement du visuel
- fair free-to-play : jouable sans payer
- no pay-to-win rule : payer ne rend pas plus fort
- transparent odds : chances affichées
- expansion content : contenu ajouté plus tard
- supporter pack : bonus pour soutenir
- Roblox private servers : serveurs privés payants
- refund handling : remboursement géré
- spending limits for minors : protection des plus jeunes

## Droits et règles
- asset license register : liste des licences utilisées
- attribution screen : écran des auteurs
- original characters and names : éviter les marques connues
- trademark check : vérifier si le nom est déjà pris
- font license check : police autorisée dans un jeu
- music streaming safety : musique sans blocage en vidéo
- AI content disclosure : dire l'usage d'IA si la plateforme le demande
- privacy policy : obligatoire si on collecte des données
- GDPR consent : accord du joueur en Europe
- child safety rules : règles pour les jeux d'enfants
- end-user license agreement : contrat avec le joueur

## Après la sortie
- hotfix process : correction rapide
- patch notes : changements expliqués simplement
- review reply policy : répondre calmement
- player feedback triage : trier les retours
- retention metrics : combien reviennent
- funnel drop-off : où les joueurs arrêtent
- content roadmap : prochaines mises à jour
- seasonal event : évènement limité
- server cost monitoring : surveiller les frais
- end-of-life plan : fin propre d'un jeu en ligne

## Accessibilité à prévoir
- difficulty assist menu : aides séparées
- high contrast mode : éléments importants détachés
- photosensitivity check : éviter les flashs rapides
- mono audio option : tout le son dans les deux oreilles
- toggle instead of hold : appuyer une fois au lieu de maintenir
- visual sound cues : sons montrés à l'écran
- one-hand control preset : commandes à une main
- readable default text : grand texte dès le départ
