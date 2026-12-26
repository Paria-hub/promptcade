# 13 · Mobile and touch

Plan for this from the start if the game targets phones. On Roblox, always plan for touch.

## Controls
- floating joystick: stick that appears under the thumb
- fixed joystick: stick in a fixed place
- swipe gestures: slide to act
- tap, double tap and long press: different kinds of press
- pinch to zoom: two-finger zoom
- touch camera drag zone: right half of the screen for the camera
- thumb zone layout: buttons within thumb reach
- 48 dp touch targets: buttons large enough, about 9 mm
- finger occlusion: hide nothing under the finger
- auto-aim for touch: assisted aiming
- auto-attack option: automatic attack
- one-handed mode: playable with one hand
- gyroscope aiming: aim by moving the phone
- multi-touch handling: several fingers at once
- customizable button layout: movable buttons
- light haptic tap: small vibration

## Screen
- portrait versus landscape: orientation to choose at the start
- notch and home bar margins: nothing under the notch
- aspect ratio range: from 4:3 to 21:9
- larger mobile text: larger text than on PC
- simplified mobile HUD: less information

## Performance
- 30 or 60 fps target: clear target
- battery and heat budget: game that does not heat up too much
- render scale: image computed at a smaller size
- baked lighting first: precomputed light first
- mobile shader variants: simplified shaders
- transparent effects limit: little overlapping smoke
- small install size: light download
- low memory device test: try it on an old phone
- tile-based GPU awareness: avoid stacked fullscreen effects

## Usage
- interruption handling on call: pause when a call comes in
- resume state: pick up where you left off
- short session design: 2 to 5 minute sessions
- offline mode: playable without a network
- permission minimalism: ask for the strict minimum

## Equivalents by software

| Need | Unity | Unreal | Roblox |
|---|---|---|---|
| Touch buttons | On-Screen Controls | Touch Interface | buttons through ContextActionService |
| Reading the fingers | EnhancedTouch | Enhanced Input, touch events | UserInputService |
| Safe area | Screen.safeArea | Safe Zone | ScreenInsets |
| Simulating a phone | Device Simulator | Mobile Previewer | Studio device emulator |
| Vibration | Handheld.Vibrate | Force Feedback | HapticEffect |
| Frames per second | Application.targetFrameRate | mobile framerate settings | handled by Roblox |

Blender and Blender MCP: light models, one palette or atlas, LOD versions, few materials.
