# Validation — v0.3 public edition

Rechecked 2026-12-26 in Linux with Blender 4.3.2 and Python 3.

- All 18 existing source files were matched to their original Git blob hashes before public-only edits.
- Python compilation and JavaScript syntax checks passed.
- Asset-free Blender smoke scene: grid/strand mesh, UV, material, shape-key-preserving warp, armature weights and mesh audit passed; zero small faces reported in the fixture.
- Four Blender Workbench preview angle renders succeeded in a fresh output directory.
- Locked npm runtime dependencies installed successfully: Three.js 0.180.0 and three-vrm 3.4.2. Dependencies are not bundled.
- The fresh live Chromium/MToon runtime test was blocked because the browser executable was unavailable in this environment. Runtime capture, motion probe and actual VRM export/reimport are **not reverified for this public edition**. The original helper is an experimental review tool; inspect captures and run it in a supported environment.
- The workflow does not implement automatic whole-body generation, automatic complete rigging or automatic VRM export. The manual handoff and separate VRM add-on remain necessary.

Only generic code, synthetic fixtures, instructions and dependency manifests are distributed. No real avatar assets, runtime captures, personal paths, rig or texture files are included.
