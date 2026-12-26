# 18 · Online multiplayer

Decide this BEFORE coding the gameplay. Basics in `04-gameplay.md` › Multiplayer.
An online server can cost money: say so, and suggest Roblox, a local game or a player host as the free route.

## Choosing the model
- player count target: number of players you aim for
- peer-to-peer topology: players connected to each other
- host-client topology: one player acts as the server
- persistent world server: world that is always on
- session-based match: match with a beginning and an end
- cooperative versus competitive needs: cheating matters more in competition
- turn-based networking: simple, infrequent exchanges
- simulation authority map: who decides what
- offline fallback: playable alone without a network

## Synchronizing
- input replication: send the actions
- state replication: send the positions
- remote procedure call (RPC): call an action remotely
- reliable versus unreliable channel: safe or fast
- network tick alignment: the same moments for everyone
- interpolation buffer: small delay for smoothness
- extrapolation limit: guess, but not for long
- misprediction smoothing: gentle correction
- owner versus observer view: what the player sees, what the others see
- late join synchronization: full state for someone who arrives
- network object ownership transfer: change who is in control
- replicated animation state: send the state, not every bone
- cosmetic events unreliable: effects not guaranteed
- deterministic random seed: the same randomness for everyone
- floating-point determinism: identical calculations, difficult

## Networked combat
- client hit prediction: immediate response for the attacker
- server hit validation: the server checks reach and timing
- favor the shooter: advantage to the shooter
- melee lag tolerance: margin for sword blows
- parry in latency: fair parry despite the delay
- networked hit stop: local visual freeze, not the server's
- networked knockback: knockback decided by the server
- ability cooldown authority: recharge handled by the server

## Connection
- round-trip time: there and back, the ping
- jitter: delay that varies
- packet loss: lost data
- bandwidth budget per player: limited bandwidth per player
- NAT traversal: connecting two home routers
- relay server: going through an intermediary
- region selection: nearby server
- heartbeat and timeout: detect a disconnection
- host migration: new host if the first one leaves
- connection quality icon: quality shown on screen
- graceful disconnect: clean exit

## Matches and social
- lobby and ready check: everyone is ready
- join by code: join with a code
- party invites: invitations
- match state flow: waiting, match, end, return
- backfill players: replace someone who left
- bot replacement: a bot takes the place
- rematch vote: play together again
- spectator mode: watch
- team balancing: balanced teams
- ping wheel: signal without talking
- mute, block and report: protection against abuse
- chat filtering: filtered chat

## Security
- never trust the client: check everything on the server
- server-side economy: money handled by the server
- input sanity checks: impossible values refused
- movement validation: speed and walls checked
- replay attack protection: the same request refused the second time
- secrets off the client: no keys in the game
- account ban flow: penalty and appeal
- audit log for trades: record of trades

## Testing
- network simulator: add delay and losses
- 100 ms, 2% loss test: minimum realistic test
- two clients on one PC: two players on the same machine
- load test with bots: many simulated players
- desync detection: spot two different worlds
- server performance profiling: cost per player
- rolling server update: update without cutting everything off

## Equivalents by software

| Need | Unity | Unreal | Roblox | Godot | Web |
|---|---|---|---|---|---|
| Network base | Netcode for GameObjects, Mirror, FishNet | Replication, Iris | built in | MultiplayerAPI, ENet | Colyseus, Socket.IO |
| Competitive with prediction | Netcode for Entities | Mover and Network Prediction, to be checked | AuthorityMode Server | netfox | to be coded |
| Remote call | Rpc | Server, Client, Multicast | RemoteEvent | @rpc | messages |
| Shared variable | NetworkVariable | Replicated Property | Attributes | MultiplayerSynchronizer | Colyseus shared state |
| Creating an object | NetworkObject | replicated Actor | Instance on the server side | MultiplayerSpawner | server message |
| Saving | server and database | server and database | DataStoreService | server and database | server and database |
| Testing with several players | Multiplayer Play Mode | several players in PIE | local test with a server | several instances | several tabs |

Blender is not used for networking, but light models and skeletons help when there are many players.
