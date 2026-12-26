# 13 · Mobile et tactile

À prévoir dès le départ si le jeu vise le téléphone. Sur Roblox, le tactile est toujours à prévoir.

## Commandes
- floating joystick : manche qui apparaît sous le pouce
- fixed joystick : manche à place fixe
- swipe gestures : glisser pour agir
- tap, double tap and long press : appuis différents
- pinch to zoom : zoom à deux doigts
- touch camera drag zone : moitié droite pour la caméra
- thumb zone layout : boutons à portée de pouce
- 48 dp touch targets : boutons assez grands, environ 9 mm
- finger occlusion : ne rien cacher sous le doigt
- auto-aim for touch : visée aidée
- auto-attack option : attaque automatique
- one-handed mode : jouable à une main
- gyroscope aiming : viser en bougeant le téléphone
- multi-touch handling : plusieurs doigts à la fois
- customizable button layout : boutons déplaçables
- light haptic tap : petite vibration

## Écran
- portrait versus landscape : sens à choisir au début
- notch and home bar margins : rien sous l'encoche
- aspect ratio range : du 4:3 au 21:9
- larger mobile text : texte plus gros que sur PC
- simplified mobile HUD : moins d'infos

## Performance
- 30 or 60 fps target : cible claire
- battery and heat budget : jeu qui ne chauffe pas trop
- render scale : image calculée plus petite
- baked lighting first : lumière précalculée en priorité
- mobile shader variants : shaders simplifiés
- transparent effects limit : peu de fumée superposée
- small install size : téléchargement léger
- low memory device test : essai sur un vieux téléphone
- tile-based GPU awareness : éviter les effets plein écran empilés

## Usage
- interruption handling on call : pause si on reçoit un appel
- resume state : reprendre où on était
- short session design : partie de 2 à 5 minutes
- offline mode : jouable sans réseau
- permission minimalism : demander le strict minimum

## Équivalences par logiciel

| Besoin | Unity | Unreal | Roblox |
|---|---|---|---|
| Boutons tactiles | On-Screen Controls | Touch Interface | boutons par ContextActionService |
| Lire les doigts | EnhancedTouch | Enhanced Input, évènements tactiles | UserInputService |
| Zone sûre | Screen.safeArea | Safe Zone | ScreenInsets |
| Simuler un téléphone | Device Simulator | Mobile Previewer | émulateur d'appareils de Studio |
| Vibration | Handheld.Vibrate | Force Feedback | HapticEffect |
| Images par seconde | Application.targetFrameRate | réglages de framerate mobile | géré par Roblox |

Blender et Blender MCP : modèles légers, une palette ou un atlas, versions LOD, peu de matériaux.
