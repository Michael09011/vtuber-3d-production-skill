---
name: vtuber-3d-production-skill
description: Build and visually review anime avatar heads in Blender from private orthographic or illustrated sheets. Use for directional hair, MToon look development, preserving a supplied rig, approval gates and VRM handoff.
metadata:
  version: "0.3"
---

Work offline in a new folder with versioned outputs. Run Blender with -Y. Inspect inputs before enabling scripts. Record source ownership and never send sheets to generators.

1. Mark pupil centers, inner and outer corners, jaw break, ear holes, crown, part and hair tips in each view. Rotate the eye line to horizontal for measurements only. Divide distances by visible cheek width. Record occlusion and uncertain depth. Fill templates/brief.md. Resolve structural details from the designated sheet. Preserve emotional cues from the portrait.
2. Use local coordinates with Z up, gaze along negative Y, eye midpoint at origin and cheek width near 2. Use scripts/surface.py inside a new Blender scene with a scene variable s. Loft jaw and cranium through measured sections with grid. Check chin projection in profile. Keep separate globes and corneal layers. Route closed loops around the eyes and mouth before deformation. Test lid arcs against eyeball radius and lip seal against internal teeth. A closed neutral study may need retopology.
3. Design parting and gravity flow first. Use lock with ordered control points, half-width, local outward axis and thickness ratio. Check root gaps from above. Change silhouette per region. Keep U around each strand and V along it. Use mat with hair=True and a shade color for tangent highlights. Inspect normals and film the orbit. Use the MToon comparison procedure in README.md. Do not bake specular bands to base color.
4. Run scripts/render.py with model scene s and imports from surface.py in scope. Preserve prior sheets. Compare at equal camera scale and illumination. Check face, top, both profiles and rear. Make one annotated regression record per revision. Run tests/check.py in a separate Blender process. Viewer inspection is mandatory.
5. Obtain head approval before body work. Obtain appearance approval before rigging. Follow references/handoff.md when authorized. Label all untested platforms.

## Existing rig path
When a user supplies a rigged avatar, prefer that asset and skip anatomical lofting. Inspect its metadata, texture origins and any third-party tool licenses. Never package the supplied file or plugin with the skill. See references/hybrid.md for migration checks.

## Hair revision
For a frozen character use references/hair.md, scripts/clearance.py and scripts/stress.js with the review harness. Preserve the input model and compare before and after under identical camera and motion settings.
