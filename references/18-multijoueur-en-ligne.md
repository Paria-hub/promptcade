# 18 · Multijoueur en ligne

À décider AVANT de coder le gameplay. Bases dans `04-gameplay.md` › Multijoueur.
Un serveur en ligne peut coûter de l'argent : le dire, et proposer Roblox, un jeu local ou un hôte joueur comme voie gratuite.

## Choisir le modèle
- player count target : nombre de joueurs visé
- peer-to-peer topology : joueurs reliés entre eux
- host-client topology : un joueur sert de serveur
- persistent world server : monde toujours allumé
- session-based match : partie avec début et fin
- cooperative versus competitive needs : la triche compte plus en compétition
- turn-based networking : échanges simples et rares
- simulation authority map : qui décide de quoi
- offline fallback : jouable seul sans réseau

## Synchroniser
- input replication : envoyer les actions
- state replication : envoyer les positions
- remote procedure call (RPC) : appeler une action à distance
- reliable versus unreliable channel : sûr ou rapide
- network tick alignment : mêmes instants pour tous
- interpolation buffer : petit retard pour la fluidité
- extrapolation limit : deviner, mais pas longtemps
- misprediction smoothing : correction douce
- owner versus observer view : ce que voit le joueur, ce que voient les autres
- late join synchronization : état complet pour celui qui arrive
- network object ownership transfer : changer qui contrôle
- replicated animation state : envoyer l'état, pas chaque os
- cosmetic events unreliable : effets non garantis
- deterministic random seed : même hasard pour tous
- floating-point determinism : calculs identiques, difficile

## Combat en réseau
- client hit prediction : retour immédiat à l'attaquant
- server hit validation : le serveur vérifie portée et moment
- favor the shooter : avantage à celui qui tire
- melee lag tolerance : marge pour les coups d'épée
- parry in latency : parade juste malgré le délai
- networked hit stop : gel visuel local, pas du serveur
- networked knockback : recul décidé par le serveur
- ability cooldown authority : recharge gérée par le serveur

## Connexion
- round-trip time : aller-retour, le ping
- jitter : délai qui varie
- packet loss : données perdues
- bandwidth budget per player : débit limité par joueur
- NAT traversal : connecter deux box
- relay server : passage par un intermédiaire
- region selection : serveur proche
- heartbeat and timeout : détecter une coupure
- host migration : nouvel hôte si le premier part
- connection quality icon : qualité affichée
- graceful disconnect : départ propre

## Parties et social
- lobby and ready check : tout le monde est prêt
- join by code : rejoindre avec un code
- party invites : invitations
- match state flow : attente, partie, fin, retour
- backfill players : remplacer un départ
- bot replacement : un bot prend la place
- rematch vote : rejouer ensemble
- spectator mode : regarder
- team balancing : équipes équilibrées
- ping wheel : signaler sans parler
- mute, block and report : protection contre les abus
- chat filtering : discussion filtrée

## Sécurité
- never trust the client : tout vérifier au serveur
- server-side economy : argent géré par le serveur
- input sanity checks : valeurs impossibles refusées
- movement validation : vitesse et murs vérifiés
- replay attack protection : même demande refusée deux fois
- secrets off the client : aucune clé dans le jeu
- account ban flow : sanction et recours
- audit log for trades : trace des échanges

## Tester
- network simulator : ajouter délai et pertes
- 100 ms, 2% loss test : test réaliste minimum
- two clients on one PC : deux joueurs sur la même machine
- load test with bots : beaucoup de joueurs simulés
- desync detection : repérer deux mondes différents
- server performance profiling : coût par joueur
- rolling server update : mise à jour sans tout couper

## Équivalences par logiciel

| Besoin | Unity | Unreal | Roblox | Godot | Web |
|---|---|---|---|---|---|
| Base réseau | Netcode for GameObjects, Mirror, FishNet | Replication, Iris | intégré | MultiplayerAPI, ENet | Colyseus, Socket.IO |
| Compétitif avec prédiction | Netcode for Entities | Mover et Network Prediction, à vérifier | AuthorityMode Server | netfox | à coder |
| Appel à distance | Rpc | Server, Client, Multicast | RemoteEvent | @rpc | messages |
| Variable partagée | NetworkVariable | Replicated Property | Attributes | MultiplayerSynchronizer | état partagé Colyseus |
| Créer un objet | NetworkObject | Actor répliqué | Instance côté serveur | MultiplayerSpawner | message serveur |
| Sauvegarde | serveur et base de données | serveur et base de données | DataStoreService | serveur et base de données | serveur et base de données |
| Tester à plusieurs | Multiplayer Play Mode | plusieurs joueurs en PIE | test local avec serveur | plusieurs instances | plusieurs onglets |

Blender ne sert pas au réseau, mais des modèles et squelettes légers aident quand il y a beaucoup de joueurs.
