# 08 · Outils gratuits pour les personnages

Tout ce qui est listé ici se télécharge gratuitement. Un outil marqué ⛔ est limité à certains pays : ne le propose pas à un utilisateur qui n'y a pas droit. Les outils sans licence claire sont écartés.

Dépôts et licences vérifiés le 26/12/2026. Relire la licence avant de vendre un jeu : elle peut changer.
Une licence GPL/AGPL porte sur l'OUTIL. Pour les modèles exportés, lire la page de licence de l'outil.

## Créer un personnage
| Outil | Usage | Licence | À savoir |
|---|---|---|---|
| [MPFB2](https://github.com/makehumancommunity/mpfb2) | Humain réaliste dans Blender | Code GPLv3, assets de base annoncés CC0 | Actif. Premier choix réaliste |
| [CharMorph](https://github.com/Upliner/CharMorph) | Humain paramétrable dans Blender | Mixte (dont AGPL) | Dernier commit octobre 2024 |
| [LPC Spritesheet Generator](https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator) | Perso pixel art 2D animé | Code GPL-3.0, images sous diverses licences ouvertes | Crédits des artistes souvent obligatoires |
| [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | Dessin et animation pixel art | MIT | Actif |
| [VRM Add-on for Blender](https://github.com/saturday06/VRM-Addon-for-Blender) | Avatars anime VRM | MIT ou GPL-3.0 | Actif |
| [UniVRM](https://github.com/vrm-c/UniVRM) | VRM dans Unity | MIT | Actif |
| [three-vrm](https://github.com/pixiv/three-vrm) | VRM dans three.js | MIT | Actif |

## Générer un modèle 3D par IA (en local)
| Outil | Usage | Licence | À savoir |
|---|---|---|---|
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | Image vers 3D | MIT (dépôt) | Demande une grosse carte graphique |
| [TripoSR](https://github.com/VAST-AI-Research/TripoSR) | Image vers 3D rapide | MIT | Plus ancien, moins détaillé |
| [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | Image vers 3D texturée | Licence communautaire Tencent | ⛔ Gratuit, mais **interdit dans l'Union européenne, au Royaume-Uni et en Corée du Sud**. Là-bas, prendre TRELLIS.2. Ailleurs, accord de Tencent requis au-delà d'un million d'utilisateurs par mois |

**À ne jamais proposer pour un jeu vendu** : [ActionMesh V2](https://huggingface.co/facebook/ActionMeshV2) (Meta), qui transforme une vidéo en modèle animé. Sa licence FAIR Noncommercial Research interdit l'usage commercial, y compris pour ce qu'on crée avec. Pour animer depuis une vidéo, prendre FreeMoCap, ou MetaHuman Animator dans Unreal.

## Rig et animation
| Outil | Usage | Licence | À savoir |
|---|---|---|---|
| [Mesh2Motion](https://github.com/Mesh2Motion/mesh2motion-app) | Rig + animations dans le navigateur | Code MIT, art CC0 | Le plus simple pour débuter |
| [UniRig](https://github.com/VAST-AI-Research/UniRig) | Rig automatique par IA, même créatures | MIT | GPU NVIDIA, 8 Go de VRAM minimum annoncés |
| [GameRig](https://github.com/Arminando/GameRig) | Rig Blender prêt pour moteur | GPL-2.0 | Basé sur Rigify |
| [Robust Weight Transfer](https://github.com/sentfromspacevr/robust-weight-transfer) | Faire suivre un habit ou une armure par le corps, Blender | GPL-3.0 | Prendre le fichier prévu pour sa version de Blender |
| [FreeMoCap](https://github.com/freemocap/freemocap) | Capture de mouvement par webcam | AGPL-3.0 | Actif |
| [kimodo_motion](https://github.com/atticus-lv/kimodo_motion) | Texte vers animation dans Blender | GPL-3.0 | Le modèle NVIDIA a sa propre licence |
| [MotionMatching](https://github.com/JLPM22/MotionMatching) | Motion matching pour Unity | MIT | Actif en 2026 |

## Voix et visage
| Outil | Usage | Licence | À savoir |
|---|---|---|---|
| [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | Formes de bouche depuis un son | Voir LICENSE.md du dépôt | Idéal en 2D |
| [uLipSync](https://github.com/hecomi/uLipSync) | Lèvres en temps réel, Unity | MIT | |
| [Kokoro](https://github.com/hexgrad/kokoro) | Voix par IA à partir d'un texte, en local | Apache-2.0 | Peu de choix en français |
| [MeloTTS](https://github.com/myshell-ai/MeloTTS) | Voix par IA à partir d'un texte, en local | MIT | Plusieurs langues, dont le français |

## Alléger et préparer
| Outil | Usage | Licence | À savoir |
|---|---|---|---|
| [Instant Meshes](https://github.com/wjakob/instant-meshes) | Retopologie automatique | Voir licence du dépôt | Ancien (2019), encore utilisable |
| [meshoptimizer](https://github.com/zeux/meshoptimizer) | Alléger les modèles | MIT | Actif |
| [glTF Transform](https://github.com/donmccurdy/glTF-Transform) | Optimiser les GLB pour le web | MIT | Actif |

## Contrôleurs et hitbox
| Outil | Usage | Licence | À savoir |
|---|---|---|---|
| [ecctrl](https://github.com/pmndrs/ecctrl) | Déplacement de perso, web | MIT | React Three Fiber |
| [RaycastHitboxV4](https://github.com/Swordphin/raycastHitboxRbxl) | Hitbox d'épée Roblox | MIT | Dépôt inchangé depuis 2021 |

## Relier Claude aux logiciels (MCP)
| Outil | Pour | Licence | À savoir |
|---|---|---|---|
| [MCP for Blender](https://github.com/ahujasid/blender-mcp) | Blender | GPL-3.0 | Le plus connu. ⚠ Certaines fonctions coûtent des crédits, voir `06-moteurs.md` › Blender MCP |
| [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) | Blender 5.1 ou plus | GPL-3.0 | Officiel, gratuit : lit la scène, lance des scripts, prend des captures. En installer un seul des deux |
| [MCP for Unity](https://github.com/CoplayDev/unity-mcp) | Unity | MIT | Communautaire |
| [Godot AI](https://github.com/hi-godot/godot-ai) | Godot | MIT | Communautaire |
| [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp) | Roblox | Intégré à Studio | Officiel. L'ancien dépôt GitHub est archivé |
| Unreal MCP plugin | Unreal 5.8 | Inclus dans le moteur | Officiel, expérimental |
| [threejs-devtools-mcp](https://github.com/DmitriyGolub/threejs-devtools-mcp) | three.js / R3F | MIT | Communautaire : inspecte et modifie la scène live, matériaux, shaders et perf dans le navigateur |
| [game-assets](https://github.com/Rare-Works/game-assets) | Chercher des assets libres | MIT | Vérifie les licences CC0 / CC-BY |

## Packs gratuits et listes
- [Quaternius Universal Animation Library](https://quaternius.itch.io/universal-animation-library) : plus de 120 animations humanoïdes, CC0 selon sa page
- [KayKit Character Animations](https://kaylousberg.itch.io/kaykit-character-animations) : animations stylisées, CC0
- [magictools](https://github.com/ellisonleao/magictools) : grande liste de ressources de jeu
- [awesome-3d-skills](https://github.com/zhuyansen/awesome-3d-skills) : MCP et skills 3D pour IA

