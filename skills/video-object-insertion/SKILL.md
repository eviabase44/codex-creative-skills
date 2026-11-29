---
name: video-object-insertion
description: Insert supplied logos, graphics, labels, or 3D objects into existing video at specified times and locations, with surface or camera tracking, occlusion, material and lighting matching, and a verified composite. Use for a logo on a wall, a graphic wrapped around a curved object, or a prop added to footage. Does not apply to ordinary screen-space titles or captions.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

## UGC Engine handoff

When this skill is used by UGC Engine, read [its production standard](../ugc-engine/references/ugc-production-standard.md). The actual build must be supplied to generation for U03. A tracked screen repair may retain exact UI, but a post-only insert cannot be mislabeled as native in-generation proof. Record source and repair provenance. Image Bible is applied as written direction only; attach only actual story-app visuals to generation, following the current production standard. These are scoped UGC Engine requirements; preserve other briefs.


# Video Object Insertion

Produce an actual tracked video composite and an editable project when the inputs and tools permit. A prompt, scene setup, or attractive still is an intermediate artifact, not a completed video insertion. Choose available tools automatically unless the user specifies an application. Distinguish verified execution from a proposed workflow.

## Intake and shot assessment

Obtain the source video, supplied asset or reference, the intended interval, and the target surface or location. Accept plain language, a marked frame, or a frame with a selected region; do not require coordinates when the target is clear. A single timecode might identify the placement reference frame rather than the entire visibility interval: resolve this distinction when necessary. Ask only for missing information that changes the result; continue independent inspection.

Inspect the actual video and asset. Record resolution, rotation, pixel aspect, frame rate/time base, frame count, audio, color metadata, shot boundaries, and the placement reference frame. Use `scripts/vfx_job.py probe VIDEO --scan-frames` for frame timing when practical; use `doctor` to discover tools. A version check does not prove that an application can launch, render, or access a plugin license.

Record the requested interval as integer, zero-based plate frames with an exclusive out point and rational frame rate. Record the user's original timecode and whether it is source-relative, timeline-relative, or embedded timecode. Keep reference frame, insertion in/out, and tracking handles separate. See [job format and timing](references/job-format.md). The helper `timecode` converts elapsed seconds and explicit SMPTE notation; it does not infer the user's time origin.

Split solves at cuts. Track extra handles where available. Assess usable texture, motion blur, compression, rolling shutter, stabilization/zoom, parallax, reflections, deformation, and occluders. A camera rotation without translation cannot determine scene depth; a low-error camera solve alone does not validate depth or scale. Single-view reconstruction and lighting estimates are approximate unless supported by measured data.

## Select the representation

| Request / evidence | Approach | Read |
|---|---|---|
| Graphic on a flat, rigid wall, sign, or screen | Planar track and corner pin, with surface shading and foreground masks | [Planar and curved graphics](references/surface-graphics.md) |
| Graphic on a cylinder, sphere, or other curved rigid object | Object/camera tracking plus fitted proxy geometry and UV/decal mapping | [Planar and curved graphics](references/surface-graphics.md) |
| Graphic on fabric or a deforming surface | Verified mesh/deformation tracking and warp; use an available licensed tool or an explicit approximation | [Planar and curved graphics](references/surface-graphics.md) |
| New solid object occupying scene depth | Camera solve, scaled placement, renderable geometry, matched lighting, shadow/reflection interaction, holdouts | [3D insertion](references/3d-insertion.md) |
| Rich static capture with translational coverage; scene reconstruction materially helps | Optional Gaussian splat or other reconstruction for reference/background/proxy work | [3D insertion](references/3d-insertion.md) |

Gaussian splatting is optional. Standard splats encode captured appearance; they do not automatically recover editable materials, illumination, solid collision geometry, or physically correct shadows for new objects. Never promise those properties just because a splat was reconstructed. A reference photograph is also not a ready-to-render 3D model: create or source the needed asset through an available authorized workflow and disclose unseen-side assumptions.

## Execution

1. **Verify a working route.** Prefer Blender for camera/object solves and geometry rendering, and an available compositor for planar tracking and finishing. After Effects/Mocha and Resolve/Fusion are options, not assumed dependencies. Confirm specific tools and licenses before relying on them. Check current official documentation or local APIs when syntax matters. Do not install paid software or assume external generation credits. If a route fails, use a viable local alternative within scope; explain a concrete dependency when none works.
2. **Make a shot record.** Preserve observed camera movement, perspective, lens distortion, focus behavior, lighting direction, edit points, and object state. Read the available sibling `../camera-language/SKILL.md` and `../eye-candy/SKILL.md`; apply continuity and story-motivated restraint to this existing shot. Do not invent camera motion, lens metadata, cuts, or effects. Read `../image-bible/SKILL.md` and its guide for photographic assets; match the existing plate first. New, otherwise unspecified photography inherits its warm tactile materials and motivated light. Exact artwork stays exact. Read `../ai-acting-director/SKILL.md` only when adding or altering a character performance. If siblings are missing, state that and preserve these requirements directly.
3. **Prove the track with simple geometry.** Inspect a diagnostic grid or proxy across the interval, including the start/end, maximum perspective change, and occlusion events. Track the wall for a wall insert, the object for a moving object, and static background for camera motion. Separate moving subjects from camera-solve tracks. Record drift, lost-track spans, solve residuals, scale assumptions, and the chosen coordinate frame. Repair failed spans before polishing materials.
4. **Integrate the asset.** Preserve supplied shape, lettering, proportions, and brand colors as the underlying asset. Set the physical treatment: paint, sticker, printed label, raised sign, screen emission, metal, plastic, etc. Track geometry before shading. Use holdout masks/geometry for objects crossing in front. Match shadows, reflections, roughness, exposure, motion blur, focus blur, grain, and compression characteristics as relevant. Work in a declared color pipeline; avoid double display transforms and alpha fringes.
5. **Render and inspect a short diagnostic range.** Include the hardest motion/occlusion moment. Self-review and correct it. This is a quality checkpoint, not a mandatory user approval gate. A visibly sliding insert, swimming UVs, edge halos, changing lettering, missing contact shadow, or impossible foreground overlap is an unfinished shot.
6. **Finish the full interval and master.** Preserve timing, audio, original cuts, framing, and the rest of the plate except requested changes and necessary physical interaction. Use lossless intermediates or an appropriate high-quality mezzanine. Keep original source files untouched. For full master exports and editable handoff, apply the available sibling `../video-finishing-handoff/SKILL.md`.

## Helpers and capability boundaries

- `scripts/vfx_job.py`: tool inventory, footage inspection, timecode conversion, and structural job validation. It does not solve a track or grade visual quality. `check --probe` additionally verifies frame count, rate, geometry, orientation, and timing against the actual plate.
- `scripts/blender_insert.py`: imports a static GLB/GLTF/OBJ into an existing aligned Blender scene, attaches it to a named anchor, gates visibility to the interval, and saves a new project. It requires an existing camera/anchor/lighting setup and explicit static-asset confirmation. It does not estimate any of them or create final compositing passes. Run with `--disable-autoexec`; see [3D insertion](references/3d-insertion.md).
- Curved decals, tracking, light matching, and final composites use the verified native application workflow. Do not describe them as built-in functions of these helpers. If a required operation cannot run, finish the preparation that can run and label the remaining dependency and artifact status honestly.

## Delivery checks

Check the moving result, not only stills. Inspect the entire inserted interval at normal speed when playback is available and scrub difficult frames. Verify exact first/last visible frames, stable surface attachment, depth order, object scale, shading continuity, logo integrity, contact, blur and grain. Check both sides of cuts and any exit/re-entry after occlusion. Technical validation, sampled images, and full motion review are separate evidence; report which were actually performed.

Deliver a playable composite, the editable native project and assets when requested or useful, and a concise placement manifest with tool versions, source/frame mapping, estimates, and verification status. Do not ship an unreviewed preview as a final. If no video has been supplied, deliver the skill/setup and ask for the video, asset, interval, and intended location; do not invent a successful production test.
