# Nebula FX

A small side project for learning VFX, animation, and game tools. I'm starting with simple experiments and adding things as I figure them out.

## The particle study

The browser demo is the easiest thing to try right now. It's a 2D particle field where you can:

- Change the number and size of particles
- Adjust their speed and gravity
- Pick a color
- Make a burst from the middle or wherever you click
- Pause the simulation or turn on a basic vortex

It's plain HTML, CSS, and JavaScript, so there's nothing to install.

## Run it

1. Download the repo with **Code → Download ZIP**, or clone it.
2. Unzip it.
3. Open `web/index.html` in Chrome or another modern browser.

## What's in here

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

The Python file has a few basic math helpers for animation. The two Roblox modules are small examples for particle emitters and camera shake.

## Things I'd like to try next

- More interesting particle shapes and effects
- Saving settings as presets
- A simple timeline for animation
- Better Roblox examples
- Eventually, a 3D version

This is still early. The browser demo is a 2D experiment, not a full VFX editor or game engine.