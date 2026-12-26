# VTuber 3D Production Skill

**v0.3 · Blender / VRM 1.0 · Public source edition**

[한국어](README.ko.md) · [SKILL.md](SKILL.md) · [Validation](VALIDATION.md)

An early agent skill for anime-style 3D avatar head studies, mesh and material modeling, existing-rig preservation, facial-expression and spring-motion review, and VRM handoff. It is distinct from the [2D/Live2D production skill](https://github.com/Michael09011/vtuber-production-skill) and the more advanced [Hair Production Skill](https://github.com/Michael09011/vtuber-hair-production-skill).

## Install

```sh
git clone https://github.com/Michael09011/vtuber-3d-production-skill.git ~/.codex/skills/vtuber-3d-production-skill
```

Alternatively place the directory in your project's `.agents/skills/` directory. Read [SKILL.md](SKILL.md).

## Use and test

- Blender 4.3.2: run with automatic scripts disabled (`-Y`). Load `scripts/surface.py` in a new controller with `s` set to the Blender scene; set lighting/materials and import `math` functions as used by the script. Call modeling helpers with your own approved references.
- Run `scripts/render.py` in that namespace with an empty, explicit `OUTPUT_DIR`. `MODE=test` renders four previews; `MODE=movie` makes frames; other modes save a blend and nine views.
- For a local authorized VRM 1.0, install the pinned runtime dependencies: `cd runtime && npm ci --ignore-scripts --no-audit --no-fund`. Install Python Playwright and Chromium separately. From the repository root, set `MODULES` to the absolute `runtime/node_modules` directory, `OUTPUT_DIR` to a new directory, and run `python scripts/runtime_review.py /path/to/avatar.vrm`. Optional `HEAD_Y`, `HEAD_HALF_EXTENT`, `HAIR_JOINT`, `CHROMIUM_BIN` tune the review; inspect the actual captures.
- Run `blender -b -Y --python-exit-code 1 --python tests/smoke_blender.py` to exercise a synthetic scene without a donor model.

## Limitations and rights

This is the existing v0.3 experimental toolset, not a one-click full-character generator. Automatic full humanoid rigging and VRM export are **not implemented**; use the manual [handoff](references/handoff.md) and a separately installed Blender VRM Add-on. The clearance and stress probes are specialized; static contacts do not prove dynamic or real-device compatibility. See [VALIDATION.md](VALIDATION.md).

Only the source, documentation and synthetic test code are distributed under [Apache-2.0](LICENSE). No character artwork, model, texture, proprietary input, or vendor package is included. Dependency and asset rights are separate.
