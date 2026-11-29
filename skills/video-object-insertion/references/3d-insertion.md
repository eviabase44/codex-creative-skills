# 3D insertion and optional reconstruction

## Solve and stage

Choose the simplest geometry that reproduces the visible perspective and interactions. Track static scene features across image regions and depth layers, rejecting moving objects and reflections. Use the installed application's documented camera solver, lens calibration and scene orientation tools. Blender's ordinary perspective solve needs at least eight suitable shared tracks, but meeting the count is not proof of a good solve. Inspect residuals and attach a proxy to the intended surface; check apparent slide over the whole shot. A tripod/pure-rotation solve does not recover translation or metric depth. Zoom, rolling shutter, and stabilization may require different calibration or a local approximation.

Set a ground/surface plane, an origin, and scale using a known dimension when available. Otherwise label scale as estimated and judge it against visible contact and perspective. A depth map predicted from one image is relative evidence, not surveyed geometry. Preserve the solve's coordinate basis, unit scale, camera intrinsics, frame origin, distortion model and any crop. Keep camera solving and moving-object pose solving separate.

Use supplied renderable geometry where possible. Inspect units, axes, pivot, normals, UVs, material textures, alpha mode and texture color spaces. For image references, distinguish a flat billboard from a reconstructed 3D asset; unseen sides are assumptions. Do not fabricate an asset-generation service or claim that a single reference yields the exact model. Preserve supplied brand marks by using the source graphic as a texture or vector geometry.

## Lighting and compositing

Build lights from visible evidence: key direction, size/softness, fill, exposure, white balance, and practical sources. HDRI or gray/chrome-ball reference improves estimates when provided; do not require them for every shot or imply exact lighting recovery without them. Set roughness, metalness/transmission and texture scale according to the physical object. A shadow catcher needs correctly oriented receiver geometry and lights. It does not automatically reconstruct the environment's reflections or complete indirect illumination.

Render the inserted object with alpha and the interaction passes the shot needs: contact/cast shadow, reflection, occlusion/holdout, and useful object IDs/depth. A physically plausible cast shadow may extend beyond the object's mask. Use foreground rotoscoping or holdout geometry so real objects hide the insert correctly. Reflections in mirrors/glass need explicit geometry/environment treatment; do not claim a simple overlay handles them.

Match the plate's focus, lens distortion, shutter blur and grain. Undistort/track/render/redistort consistently when using a calibrated pinhole camera. Scene-linear compositing, correct alpha interpretation and one intended display transform prevent black fringes and double tone mapping. Existing display-referred footage must be handled deliberately, not treated as raw scene-linear light. Preserve camera moves, source audio and timing.

## Native Blender helper

First build and verify a tracked/lit `.blend` scene aligned to the working plate, with a named camera and an Empty or other anchor whose local coordinates represent the placement surface. The helper consumes this actual scene; it cannot create a solve from a video alone.

```text
python3 scripts/vfx_job.py check job.json --probe
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/blender_insert.py -- --job job.json
```

The helper supports a static GLB/GLTF/OBJ and `mode: object3d`. Confirm `static_asset: true`; the helper rejects imported object or shape-key animation data, constraints or drivers, and physics modifiers rather than silently changing their time mapping. It rejects animated assets only within those detectable categories; inspect external caches and unsupported setups yourself. For animated products, use the native scene workflow and record timing explicitly.

It preserves imported hierarchy, attaches root objects under a new placement Empty, applies the declared local transform relative to the anchor, and gates render visibility with frame-driven expressions. Imported cameras and lights are disabled for rendering; the named solved camera remains active. Visibility gating controls the inserted asset only, not compositor passes, shadow-receiver inclusion, source edits or final master assembly. Preserve the resulting project's dependencies and correct relative paths when packaging.

The helper saves a new scene and an adjacent `.insertion.json` receipt. It retains the template's lights, materials, render settings and compositor. It does not synthesize shaders from `material_intent`, select render passes, or render final output. Do these in the native project, then verify the actual composite. Do not render every frame until a short diagnostic range passes inspection.

If background Blender exits while initializing graphics, inspect the crash first. On the machine checked during skill creation, a restricted launch failed during Metal discovery and a permitted normal launch succeeded. This is an observation, not a guarantee about future failures; do not disable safety controls or modify global preferences. Use normal execution permissions or a working GUI route as available.

## Gaussian splatting decision

Use reconstruction when static scene coverage and camera translation support it and it offers a concrete benefit: environment reference, a reusable background, or a starting point for proxy geometry. Keep the original plate as the final background when no new camera view is requested. Do not reconstruct the entire environment for an easy wall logo.

Check generator/renderer availability, GPU requirements, export format, coordinate alignment, and licensing before committing. The original 3DGS implementation has specific CUDA/software requirements; an Apple Silicon Blender installation does not establish a working splat-training stack. Select a verified compatible route or disclose the missing dependency.

A conventional splat's view-dependent colors contain captured illumination. Relighting, physically consistent new shadows/reflections, editable material recovery, reliable mesh extraction and dynamic scenes require additional methods. A splat can assist the scene; the new object still needs appropriate geometry, lighting and compositing. Do not promise those additional methods unless the actual tools are available and verified.

Primary references, checked 2026-10-07; verify installed-version details when executing:

- [Blender camera solver constraint](https://docs.blender.org/manual/en/5.0/animation/constraints/motion_tracking/camera_solver.html)
- [Adobe camera tracking and scene data](https://helpx.adobe.com/after-effects/desktop/work-with-3d-composition/3d-camera-tracker-effect/tracking-3d-camera-movement.html)
- [Original 3D Gaussian Splatting project](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)
- [Original implementation and requirements](https://github.com/graphdeco-inria/gaussian-splatting)
