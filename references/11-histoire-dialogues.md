# 11 · Histoire, dialogues et quêtes

Ordre conseillé : thème, personnages, grandes étapes, quêtes, dialogues, mise en scène. Écrire court : le joueur veut jouer.

## Bases de l'histoire
- logline : l'histoire en une phrase
- theme statement : l'idée de fond
- narrative pillars : 3 règles que l'histoire respecte toujours
- three-act structure : début, conflit, résolution
- inciting incident : évènement qui lance tout
- midpoint twist : retournement au milieu
- all is lost moment : le pire moment
- climax and resolution : sommet puis fin
- stakes escalation : l'enjeu grandit
- dramatic question : la question qui tient le joueur
- dramatic irony : le joueur sait ce que le perso ignore
- setup and payoff : un détail posé tôt sert plus tard
- mystery box pacing : une réponse, une nouvelle question
- ludonarrative consistency : histoire et gameplay disent la même chose
- player motivation match : le joueur veut la même chose que le héros
- opening hook scene : première scène qui accroche
- quiet scene after action : calme après un combat
- plant false lead : fausse piste honnête

## Personnages écrits
- character voice sheet : façon de parler de chacun
- distinct speech patterns : on reconnaît qui parle sans son nom
- core wound : blessure du passé
- internal versus external conflict : combat intérieur et extérieur
- character relationship map : liens entre les persos
- antagonist with a valid point : méchant qu'on comprend
- mentor and foil roles : guide et opposé
- moral grey choice : aucun choix parfait
- companion banter : discussions en marchant
- silent protagonist handling : héros muet bien géré
- character secret : secret révélé au bon moment
- redemption or fall arc : rachat ou chute

## Structures à choix
- branch and bottleneck : branches qui se rejoignent
- foldback structure : les choix reviennent au chemin principal
- string of pearls : zones libres reliées par des moments fixes
- storylets : petites scènes jouées selon l'état du monde
- embedded narrative : passé à reconstituer
- emergent story : histoire née des systèmes
- delayed consequence : effet qui arrive plus tard
- cosmetic versus major choice : petit ou vrai choix
- choice clarity : le joueur comprend ce qu'il choisit
- timed choice : choix limité dans le temps
- silence as an option : ne rien répondre
- ending conditions table : ce qui mène à chaque fin
- branching budget : nombre de branches limité
- point of divergence : moment où tout change

## Écriture des dialogues
- subtext : ce qui est pensé mais pas dit
- one idea per line : une idée par réplique
- 120-character line limit : répliques courtes
- enter late, leave early : couper le début et la fin
- exposition through conflict : expliquer pendant une dispute
- show, don't tell : montrer plutôt que dire
- player line paraphrase : résumé fidèle de la réponse
- tone tags : ton indiqué (calme, colère, ironie)
- conditional lines : réplique selon les actions passées
- greeting variation : bonjour différent à chaque fois
- interruption handling : reprendre après une coupure
- reactive barks : phrases selon l'action
- bark cooldown and priority : éviter les répétitions
- running gag : blague qui revient
- voice direction notes : indications pour l'acteur
- read-aloud test : lire à voix haute pour vérifier

## Quêtes
- quest hook : raison d'accepter
- quest state machine : inconnue, active, réussie, échouée
- objective variety : autre chose que tuer et ramasser
- quest with a twist : la mission change en route
- multi-solution quest : force, ruse ou parole
- side quest theme echo : quête annexe liée au thème
- quest giver placement : visible et logique
- fetch quest disguise : rendre la livraison intéressante
- fail forward : l'échec continue l'histoire
- quest reward meaning : récompense utile ou émouvante
- quest dependency graph : ordre des missions
- journal update text : résumé clair après chaque étape
- escort AI rules : allié à protéger qui n'énerve pas

## Raconter par le monde
- found documents : lettres, journaux, affiches
- audio logs : enregistrements à écouter
- crime scene readability : le décor montre ce qui s'est passé
- before and after location : même lieu transformé
- symbolic object recurrence : objet qui revient
- item description storytelling : histoire dans les objets
- overheard conversations : PNJ entendus en passant
- faction propaganda : affiches et slogans
- naming language : noms cohérents par peuple
- world timeline : dates et évènements
- lore iceberg : montrer 10 %, savoir le reste

## Mise en scène des dialogues
- dialogue camera setup : plans par interlocuteur
- speaker focus : flou sur celui qui écoute
- portrait dialogue box : boîte avec visage
- speech bubble in world : bulle au-dessus du perso
- text speed option : vitesse du texte
- advance and auto mode : avancer seul ou à la main
- gesture tags in dialogue : geste lancé par la réplique
- pause beats : silence placé exprès
- cutscene skip and recap : passer puis résumer
- walk and talk : dialogue en marchant
- storyboard : scène dessinée avant de la créer
- previs animatic : version brouillon animée

## Technique
- dialogue data table : textes hors du code
- unique line IDs : un numéro par réplique
- narrative variables : mémoire de l'histoire
- dialogue condition checks : afficher selon l'état
- localization keys : textes prêts à traduire
- subtitle timing : texte calé sur la voix
- story debug menu : sauter à une scène
- dead-end branch test : vérifier que chaque branche continue
- continuity check : pas de contradiction

## Équivalences par logiciel

| Besoin | Unity | Unreal | Roblox |
|---|---|---|---|
| Dialogues | Yarn Spinner ou ink | Data Table et Blueprint | ModuleScript de dialogues |
| Quêtes | ScriptableObject | Data Asset, Gameplay Tags | ModuleScript, DataStoreService |
| Cinématique | Timeline, Cinemachine | Sequencer | caméra et animations par script |
| Déclencher une scène | trigger Collider | Trigger Box | ProximityPrompt ou zone |
| Sous-titres | texte UI | Subtitles | TextLabel |
| Traduction | Localization package | Localization Dashboard | LocalizationTable |

Blender et Blender MCP : poses et gestes de dialogue, décors de scène, animatique avec caméras.
Dans Roblox, tout texte écrit par un joueur doit passer par le filtrage officiel.

## Outils gratuits
Vérifiés le 26/12/2026.

| Outil | Usage | Licence |
|---|---|---|
| [Yarn Spinner](https://github.com/YarnSpinnerTool/YarnSpinner) | Dialogues, surtout Unity | MIT (dépôt), des versions payantes existent en magasin |
| [ink](https://github.com/inkle/ink) | Histoires à choix | MIT |
| [Twine](https://github.com/klembot/twinejs) | Plan des branches | GPL-3.0 |
