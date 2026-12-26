# 12 · Vehicles

Recommended order: a cube that drives well, then suspension, camera, sound, final model, damage. Tune the handling before the visuals.
Use together with `07-genres.md` › Racing and vehicles, and Flight, space, naval.

## Driving
- arcade versus simulation handling: easy or realistic, decide this first
- torque curve: engine force by revs
- gear ratios: gears of the gearbox
- automatic gearbox logic: automatic shifting
- engine braking: the engine slows the car down
- brake bias: split between front and rear
- handbrake turn: turn using the handbrake
- drivetrain type: front-, rear- or four-wheel drive
- limited-slip differential: power shared between the wheels
- speed-sensitive steering: gentler steering at high speed
- counter-steer assist: help with steering against a skid
- traction control and ABS: stops wheels from spinning or locking
- downforce: pressed toward the ground
- drag coefficient: air resistance
- low center of mass: avoids rollovers
- anti-roll bar: limits body roll
- suspension stiffness and damping: spring and shock absorber
- slip angle: angle at which tires slide
- air control: control while in the air
- auto-upright assist: put back on its wheels
- respawn on track: return to the road

## Model and animation
- separate wheel meshes: separate wheels, pivot at the center
- wheel spin and steer animation: wheels that spin and turn
- steering wheel sync: steering wheel that follows
- working dashboard gauges: gauges that work
- opening doors and trunk: doors and trunk
- driver IK pose: hands on the wheel
- body roll and pitch: leaning body
- suspension travel animation: wheels that move up and down
- detachable parts: bumpers and doors that fall off
- vehicle LOD chain: simplified versions
- glass and interior split: separate windows and interior
- brake and turn lights: brake lights and turn signals

## Effects and sounds
- tire smoke: smoke from the tires
- exhaust backfire: exhaust flames
- dirt spray by surface: dirt, snow, water thrown up
- headlight cones: visible headlight beams
- engine load layers: engine straining or easing off
- turbo whistle: whistling turbo
- gear shift sound: changing gear
- tire screech by slip: squeal depends on the slide
- wind noise by speed: wind depends on speed
- collision sound by force: impact depends on force

## Damage
- vehicle health zones: engine, wheels, bodywork
- scratch and dent mask: scratches and dents
- tire puncture: flat tire
- engine smoke stages: white smoke, then black
- vehicle explosion sequence: fire, delay, explosion
- crash camera: accident camera

## Types of vehicles
- motorcycle lean balance: leaning motorcycle
- truck and trailer hitch: truck with a trailer
- tank tracks: caterpillar tracks
- independent turret aiming: separate turret
- hovercraft physics: floats above the ground
- helicopter collective and cyclic: climb and tilt
- plane stall: loss of lift
- train on spline: train on a rail
- boat wake: trail behind the boat
- horse as vehicle: living mount, with refusals and fatigue
- bicycle pedaling sync: pedals matched to speed
- mine cart ride: mine cart on rails

## Traffic and pursuit
- traffic spawn radius: cars created out of sight
- lane change behavior: changing lanes
- traffic light phases: coordinated lights
- police pursuit AI: chase in tiers
- ramming and roadblock: crash and roadblock
- parked car variety: varied parked cars
- AI racing spline: line the opponents follow
- overtaking logic: passing another car

## Equivalents by software

| Need | Unity | Unreal | Blender | Roblox |
|---|---|---|---|---|
| Wheels | Wheel Collider or raycast | Chaos Vehicles | model only | CylindricalConstraint or raycast |
| Suspension | Wheel Collider or spring by script | Chaos wheel settings | not applicable | SpringConstraint |
| Steering | steerAngle | Steering Setup | bone or pivot | HingeConstraint as a servo |
| Driver's seat | script and animation | Character attached to the vehicle | seated pose | VehicleSeat |
| Fixed route | Splines package | Spline Component | curve | points by script |
| Networking | server or driver authority | Network Physics, check for your version | not applicable | Network ownership given to the driver |

With Blender MCP: model to scale in meters, separate wheels, centered pivots, front of the vehicle facing the right way, GLB or FBX export.
