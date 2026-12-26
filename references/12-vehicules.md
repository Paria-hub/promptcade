# 12 · Véhicules

Ordre conseillé : cube qui roule bien, puis suspension, caméra, son, modèle final, dégâts. Régler la conduite avant le visuel.
À compléter avec `07-genres.md` › Course et véhicules, et Vol, espace, naval.

## Conduite
- arcade versus simulation handling : facile ou réaliste, à décider d'abord
- torque curve : force du moteur selon le régime
- gear ratios : rapports de vitesse
- automatic gearbox logic : passage automatique
- engine braking : frein moteur
- brake bias : répartition avant et arrière
- handbrake turn : virage au frein à main
- drivetrain type : traction, propulsion, 4 roues motrices
- limited-slip differential : puissance partagée entre les roues
- speed-sensitive steering : direction plus douce à haute vitesse
- counter-steer assist : aide au contre-braquage
- traction control and ABS : anti-patinage et anti-blocage
- downforce : appui au sol
- drag coefficient : résistance de l'air
- low center of mass : évite les tonneaux
- anti-roll bar : limite le roulis
- suspension stiffness and damping : ressort et amortisseur
- slip angle : angle de glisse des pneus
- air control : contrôle en l'air
- auto-upright assist : remise sur roues
- respawn on track : retour sur la route

## Modèle et animation
- separate wheel meshes : roues séparées, pivot au centre
- wheel spin and steer animation : roues qui tournent et braquent
- steering wheel sync : volant qui suit
- working dashboard gauges : compteurs qui marchent
- opening doors and trunk : portes et coffre
- driver IK pose : mains sur le volant
- body roll and pitch : caisse qui penche
- suspension travel animation : roues qui montent et descendent
- detachable parts : pare-chocs, portes qui tombent
- vehicle LOD chain : versions simplifiées
- glass and interior split : vitres et intérieur séparés
- brake and turn lights : feux et clignotants

## Effets et sons
- tire smoke : fumée de pneus
- exhaust backfire : flammes d'échappement
- dirt spray by surface : terre, neige, eau projetées
- headlight cones : phares visibles
- engine load layers : moteur qui force ou relâche
- turbo whistle : sifflement de turbo
- gear shift sound : passage de vitesse
- tire screech by slip : crissement selon la glisse
- wind noise by speed : vent selon la vitesse
- collision sound by force : choc selon la force

## Dégâts
- vehicle health zones : moteur, roues, carrosserie
- scratch and dent mask : rayures et bosses
- tire puncture : pneu crevé
- engine smoke stages : fumée blanche puis noire
- vehicle explosion sequence : feu, délai, explosion
- crash camera : caméra d'accident

## Types de véhicules
- motorcycle lean balance : moto qui s'incline
- truck and trailer hitch : camion et remorque
- tank tracks : chenilles
- independent turret aiming : tourelle séparée
- hovercraft physics : flotte au-dessus du sol
- helicopter collective and cyclic : montée et inclinaison
- plane stall : décrochage
- train on spline : train sur rail
- boat wake : sillage
- horse as vehicle : monture vivante, avec refus et fatigue
- bicycle pedaling sync : pédales calées sur la vitesse
- mine cart ride : wagonnet

## Circulation et poursuite
- traffic spawn radius : voitures créées hors de la vue
- lane change behavior : changement de voie
- traffic light phases : feux coordonnés
- police pursuit AI : poursuite par paliers
- ramming and roadblock : choc et barrage
- parked car variety : voitures garées variées
- AI racing spline : ligne suivie par les adversaires
- overtaking logic : dépassement

## Équivalences par logiciel

| Besoin | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Roues | Wheel Collider ou raycast | Chaos Vehicles | modèle seulement | CylindricalConstraint ou raycast |
| Suspension | Wheel Collider ou ressort par script | réglages de roue Chaos | hors sujet | SpringConstraint |
| Direction | steerAngle | Steering Setup | os ou pivot | HingeConstraint en servo |
| Place du conducteur | script et animation | Character attaché au véhicule | pose assise | VehicleSeat |
| Trajet imposé | Splines package | Spline Component | courbe | points par script |
| Réseau | autorité du serveur ou du conducteur | Network Physics, à vérifier selon la version | hors sujet | Network ownership au conducteur |

Avec Blender MCP : modèle à l'échelle en mètres, roues séparées, pivots centrés, avant du véhicule bien orienté, export GLB ou FBX.
