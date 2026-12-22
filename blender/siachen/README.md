# Siachen rescue: Blender (Cycles) shot

Separate from the voxtoon reels; nothing here is used by them.

- `human.py` rigged soldier in snow gear (MakeHuman base mesh via the `anny` package, skins/eyes from MakeHuman 1.1.1)
- `scene.py` glacier, peaks, ice blocks, digging/probing animation, cast list
- `shot.py` sky, sun, snowfall, FPV drone camera (`KEY`), render settings
- `bake.py` cloth simulation of one suit to PC2; `build.py` writes the .blend; `r.py` renders frames
- Edit `RENDER` (frames, samples, width) and push to render on GitHub Actions; frames come back as artifacts.
