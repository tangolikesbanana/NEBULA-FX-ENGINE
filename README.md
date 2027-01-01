# NEBULA-FX-ENGINE

A learning-focused technical-art playground combining procedural VFX, animation tools, and Roblox development.

## Version 0.1 — Particle Lab

The first release is a browser-based particle playground with:
- Interactive particle field and burst effects
- Adjustable particle count, speed, size, gravity, and color
- Motion trails and a simple animated camera drift
- No build tools or external dependencies required

## Run it

1. Download or clone this repository.
2. Open `web/index.html` in a modern browser.
3. Use the controls to experiment. Try **Burst** or **Reset**.

You can also use GitHub's **Code → Download ZIP** to get the project.

## Project structure

```
NEBULA-FX-ENGINE/
├── web/
│   └── index.html
├── python/
│   └── nebula_math.py
├── roblox/
│   ├── ParticleController.lua
│   └── CameraShake.lua
└── README.md
```

## Next milestones

- [ ] Add preset effects (orbit, vortex, shockwave)
- [ ] Add save/load for effect settings
- [ ] Add a timeline and keyframe animation
- [ ] Add Roblox example place setup and usage guide
- [ ] Add export options for rendered clips

## Learning note

This is an evolving starter project. The browser demo is the easiest place to experiment first. The Python and Roblox modules are reusable foundations, not a complete game engine.
