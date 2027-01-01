# 08 · Free tools for characters

Everything listed here can be downloaded for free. A tool marked ⛔ is restricted to certain countries: do not suggest it to a user who is not allowed to use it. Tools without a clear license are left out.

Repositories and licenses checked on December 26, 2026. Read the license again before selling a game: it can change.
A GPL/AGPL license covers the TOOL. For exported models, read the tool's license page.

## Creating a character
| Tool | Use | License | Good to know |
|---|---|---|---|
| [MPFB2](https://github.com/makehumancommunity/mpfb2) | Realistic human in Blender | GPLv3 code, base assets announced as CC0 | Active. First choice for realism |
| [CharMorph](https://github.com/Upliner/CharMorph) | Adjustable human in Blender | Mixed (including AGPL) | Last commit October 2024 |
| [LPC Spritesheet Generator](https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator) | Animated 2D pixel art character | GPL-3.0 code, images under various open licenses | Crediting the artists is often required |
| [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | Pixel art drawing and animation | MIT | Active |
| [VRM Add-on for Blender](https://github.com/saturday06/VRM-Addon-for-Blender) | VRM anime avatars | MIT or GPL-3.0 | Active |
| [UniVRM](https://github.com/vrm-c/UniVRM) | VRM in Unity | MIT | Active |
| [three-vrm](https://github.com/pixiv/three-vrm) | VRM in three.js | MIT | Active |

## Generating a 3D model with AI (locally)
| Tool | Use | License | Good to know |
|---|---|---|---|
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | Image to 3D | MIT (repository) | Needs a powerful graphics card |
| [TripoSR](https://github.com/VAST-AI-Research/TripoSR) | Fast image to 3D | MIT | Older, less detailed |
| [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | Image to textured 3D | Tencent community license | ⛔ Free, but **forbidden in the European Union, the United Kingdom and South Korea**. There, use TRELLIS.2. Elsewhere, Tencent's agreement is required above one million users per month |

**Never suggest for a game you sell**: [ActionMesh V2](https://huggingface.co/facebook/ActionMeshV2) (Meta), which turns a video into an animated model. Its FAIR Noncommercial Research license forbids commercial use, including for what you create with it. To animate from a video, use FreeMoCap, or MetaHuman Animator in Unreal.

## Rig and animation
| Tool | Use | License | Good to know |
|---|---|---|---|
| [Mesh2Motion](https://github.com/Mesh2Motion/mesh2motion-app) | Rig + animations in the browser | MIT code, CC0 art | The simplest way to start |
| [UniRig](https://github.com/VAST-AI-Research/UniRig) | Automatic AI rig, even for creatures | MIT | NVIDIA GPU, at least 8 GB of VRAM announced |
| [GameRig](https://github.com/Arminando/GameRig) | Engine-ready Blender rig | GPL-2.0 | Based on Rigify |
| [Robust Weight Transfer](https://github.com/sentfromspacevr/robust-weight-transfer) | Make clothes or armor follow the body, Blender | GPL-3.0 | Take the file made for your Blender version |
| [FreeMoCap](https://github.com/freemocap/freemocap) | Motion capture by webcam | AGPL-3.0 | Active |
| [kimodo_motion](https://github.com/atticus-lv/kimodo_motion) | Text to animation in Blender | GPL-3.0 | The NVIDIA model has its own license |
| [MotionMatching](https://github.com/JLPM22/MotionMatching) | Motion matching for Unity | MIT | Active in 2026 |

## Voice and face
| Tool | Use | License | Good to know |
|---|---|---|---|
| [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | Mouth shapes from a sound | See LICENSE.md in the repository | Ideal in 2D |
| [uLipSync](https://github.com/hecomi/uLipSync) | Real-time lips, Unity | MIT | |
| [Kokoro](https://github.com/hexgrad/kokoro) | AI voices from text, runs locally | Apache-2.0 | Few French voices |
| [MeloTTS](https://github.com/myshell-ai/MeloTTS) | AI voices from text, runs locally | MIT | Several languages, including French |

## Lightening and preparing
| Tool | Use | License | Good to know |
|---|---|---|---|
| [Instant Meshes](https://github.com/wjakob/instant-meshes) | Automatic retopology | See the repository license | Old (2019), still usable |
| [meshoptimizer](https://github.com/zeux/meshoptimizer) | Make models lighter | MIT | Active |
| [glTF Transform](https://github.com/donmccurdy/glTF-Transform) | Optimize GLB files for the web | MIT | Active |

## Controllers and hitboxes
| Tool | Use | License | Good to know |
|---|---|---|---|
| [ecctrl](https://github.com/pmndrs/ecctrl) | Character movement, web | MIT | React Three Fiber |
| [RaycastHitboxV4](https://github.com/Swordphin/raycastHitboxRbxl) | Roblox sword hitbox | MIT | Repository unchanged since 2021 |

## Connecting Claude to software (MCP)
| Tool | For | License | Good to know |
|---|---|---|---|
| [MCP for Blender](https://github.com/ahujasid/blender-mcp) | Blender | GPL-3.0 | The best known. ⚠ Some features cost credits, see `06-moteurs.md` › Blender MCP |
| [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) | Blender 5.1 or later | GPL-3.0 | Official, free: reads the scene, runs scripts, takes screenshots. Install only one of the two |
| [MCP for Unity](https://github.com/CoplayDev/unity-mcp) | Unity | MIT | Community-made |
| [Godot AI](https://github.com/hi-godot/godot-ai) | Godot | MIT | Community-made |
| [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp) | Roblox | Built into Studio | Official. The old GitHub repository is archived |
| Unreal MCP plugin | Unreal 5.8 | Included in the engine | Official, experimental |
| [threejs-devtools-mcp](https://github.com/DmitriyGolub/threejs-devtools-mcp) | three.js / R3F | MIT | Community-made: inspects and edits live scenes, materials, shaders and perf in the browser |
| [game-assets](https://github.com/Rare-Works/game-assets) | Search for free assets | MIT | Checks CC0 / CC-BY licenses |

## Free packs and lists
- [Quaternius Universal Animation Library](https://quaternius.itch.io/universal-animation-library): over 120 humanoid animations, CC0 according to its page
- [KayKit Character Animations](https://kaylousberg.itch.io/kaykit-character-animations): stylized animations, CC0
- [magictools](https://github.com/ellisonleao/magictools): large list of game resources
- [awesome-3d-skills](https://github.com/zhuyansen/awesome-3d-skills): 3D MCPs and skills for AI

