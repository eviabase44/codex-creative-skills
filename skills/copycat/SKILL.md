---
name: copycat
description: Recreate a supplied motion-graphics video or GIF by exporting every frame, editing the reference frames with the requested content, and reassembling the original timing while preserving texture, layout, material and motion. Use when the user says use Copycat, with Copycat, copy this animation, or asks to transfer a reference to new branding or a new subject. Supports video and image sequences; native editable reconstruction is a separate mode when requested.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

# Copycat

Copycat is the user's reference-to-animation workflow: **export every video/GIF frame → replace the requested content within those reference frames → verify frame fidelity → reassemble and export on the original timeline**. The reference supplies both motion and visual design: composition, typography, paper/material texture, grunge, creases, lighting, shadows, crops and imperfections. Change the requested content while retaining those qualities.

For content swaps, edit the source frames themselves by default. Merely measuring their bounding boxes and timing, then making a fresh simulation, mesh animation or approximate redraw, does not meet this workflow. Use reconstruction when native editability requires it or the user explicitly requests it; do not silently substitute it for reference-frame editing. If frame editing cannot meet the requested fidelity, explain the concrete limitation before proposing a different method.

## Invocation and intake

Recognize “use copycat,” “with copycat,” and `$copycat`. You may suggest Copycat when someone wants to recreate a reference animation with new content. Explain the inputs plainly; do not begin a media-generation job just because it might be relevant.

Minimum useful inputs:

1. **Motion reference:** a video or animated GIF, or an accessible downloadable link.
2. **Replacement content:** the new designs/images, or a description of the subject and assets to generate.

Request only missing information that changes the work. Reuse already supplied files and decisions when the user says “same images,” “same font,” or “same workflow.” Do not ask them to attach known, accessible files again. If attachments are needed, ask in ordinary text; text-only question tools cannot accept uploads.

Helpful optional inputs:

- Logo/brand files and colors; an actual `.ttf` or `.otf` for exact typography.
- New theme, headlines, labels, ending copy and URL, or permission to adapt those to the new subject.
- Output dimensions/aspect ratio, frame rate, and whether to keep the source audio.
- Desired finish: clean, reference-matched, grain/grit/texture, halation, or deliberate stepped motion.
- Deliverables: MP4, GIF, numbered image sequences, and/or a fully editable After Effects project.

If preferences are absent, match the reference's aspect ratio, timing, frame rate and visual finish; keep supplied source audio when present; choose MP4 as the primary preview. Texture, grain, grunge, distressed ink and material imperfections are part of reference fidelity, not optional decoration. Do not clean them away unless requested. Do not force a past job's 12 fps, font, logo, subject or platform onto a new job.

Suggested intake wording:

> “Copycat recreates the motion of a reference using your content. Send the video or GIF and the images/designs you want used—or describe the new subject. Add your logo and font if you have them. You can also specify the new wording, frame rate, texture, audio, and whether you need an editable After Effects project.”

## Workflow

### 1. Inspect and break down the reference

- Probe actual dimensions, frame rate, frame count, timestamps, video duration and audio duration. Check GIF frame delays and variable-frame-rate sources; do not infer FPS from appearance.
- Extract **every decoded reference frame** into a numbered sequence without introducing duplicate/interpolated frames. Preserve a timestamp manifest.
- Keep a source-frame-to-output-frame manifest. Reuse a consistent edit for visually identical held/reversed frames where appropriate, while retaining every original frame entry and duration; do not discard real pose, texture or lighting changes.
- Inspect an overview contact sheet, then dense frames around each cut, wipe, overshoot, typography change and unusual transition. Use those frames to understand motion, not only the first and last images.
- Record a shot map with frame/time ranges, original visual role, replacement visual, copy, transforms, layering, masks and transitions. Track clear control points or window corners when useful.
- Record the visual style as well: exact text block locations, headline width/weight/condensation, serif/sans contrast, microcopy, outlines/icons, paper grain, distressed print, crease geometry, shadow depth and background texture.
- Use `scripts/analyze_reference.py` for metadata, timestamps, extraction and contact sheets when local FFmpeg is available. Read [the motion reference](references/motion-reconstruction.md) for timing and rendering details.
- Read [frame replacement](references/frame-replacement.md) before editing the source sequence.

### 2. Map the new content to the animation

- Treat each original frame as the edit target, not merely as inspiration. Replace the requested screen, object, print or scene content while preserving its visual role, layout and material treatment.
- Adapt the complete vocabulary to the new subject: big titles, tiny labels, technical annotations, transitions and ending copy. Avoid leaving stray words from the original theme.
- Preserve supplied artwork proportions and meaningful content. Crop deliberately to fit moving windows; do not stretch screenshots, logos or objects unintentionally.
- Use the exact provided font file when one is specified. Otherwise match the reference's typographic character rather than substituting a familiar brand font by habit. Verify font identity and rendering when using local fonts. Keep a supplied wordmark as supplied artwork rather than recreating it by typing the brand name.
- Use the available image-generation/editing capability and its relevant instructions for raster edits. Establish consistent replacement artwork, then edit the corresponding source frames using that artwork and neighboring frames as continuity references. Print must follow the actual surface folds, perspective and occlusion. Do not independently invent each frame or animate only a new master image in place of the reference sequence.

### 3. Replace frames and preserve continuity

- Produce a replacement for each decoded source frame, grounded in that frame's original pose. Preserve the source silhouette, creases, self-occlusion, texture, lighting, negative space and layer relationships except where the requested content change requires otherwise.
- Preserve grunge and worn ink as material features that travel with the surface. An unrelated grain overlay on a smooth recreated object does not restore reference fidelity.
- Keep repeated artwork consistent across frames. Small contact-sheet batches can help preserve continuity, but keep fixed cell boundaries and an explicit frame index map; check that the editor did not rearrange poses, change scale or merge cells.
- Reassemble the edited frames at their original timestamps. Keep source holds, abrupt changes and deliberately stepped motion; do not add smoothing, crossfades, optical flow or interpolated poses unless requested.

### Native reconstruction, when requested

- For explicitly requested native reconstruction, choose an implementation that preserves the required timing and editability: animated layers, masks, shape paths, meshes or compositing. State what source details cannot be retained with that method.
- Recreate layering, entrances/exits, image-window dimensions, camera moves, letter movement, flashes and transition overlap. Carry one consistent subject through wide shots, macros, component views and technical treatments.
- Match the source FPS unless the user specifies another rate. For 12/24 fps or another requested cadence, sample by timeline time and respect deliberate stepped movement. Document rounding to whole output frames; do not simply change playback speed or add unintended optical flow.
- Apply the requested finish coherently across images, text and background. Distinguish warm halation around bright edges from general blur; use animated grain, restrained grit/dust and texture at output resolution. Keep typography readable.
- Keep an editable representation of the scene while building. If After Effects editability is requested, read [the editable export reference](references/after-effects.md) before choosing a rendering-only approach.

### 4. Render, inspect and correct

- Render short representative samples first, including dense transition frames, small labels and the start/end. Then render the full sequence and assemble the requested video/GIF.
- Compare aligned source and replacement frames side by side, and use overlays or silhouette comparisons where useful. Check material texture/grunge, folds, shadows and typography/layout fidelity separately from dimensions and timing. Matching FPS, centers and bounding boxes alone is not sufficient.
- Check cropping, text substitution, font fidelity, logo distortion, alpha halos, label/node collisions, black gaps, missing frames, cadence, final-frame truncation and audio sync.
- Compare against the source at aligned timestamps. Verify dimensions, encoded FPS, frame count, duration and successful decoding. Watch or sample the finished motion as well as inspecting still frames.
- Preserve source audio unless directed otherwise. Verify the audio tail separately; a video can finish before its audio stream. Avoid silently clipping it.
- State reconstruction limits honestly. Matching motion and layout with new imagery is different from a pixel-identical copy. Do not claim a native project or render was tested if the relevant app was unavailable.

### 5. Deliver and retain reusable work

- Show a playable preview and link the finished deliverables. Retain numbered original/rebuilt frames and package them when requested or useful for the user's workflow.
- Keep the shot map, timing/frame map, source assets and generation prompts with a useful project handoff. Do not expose intermediate implementation files as the main product.
- For editable exports, include the font and assets needed to reopen the project where authorized; use portable paths and a short opening/editing guide.
- In revisions, reuse valid source analysis and accepted artwork. When the user rejects an approximate reconstruction, return to the original exported frames instead of continuing to polish the approximation.

## Origin examples

These are examples from the workflow's creation, not universal defaults:

- Replace animated website screens with five supplied store/app designs and adapt the headlines.
- Recreate a recap animation as **September Recap — Base44**, using the real logo, Dazzed SemiBold, supplied interface images, generated scenes, and gritty texture.
- Revise that recap to **12 fps** with the actual attached font plus halation, grit and texture.
- Recreate a flower-study animation as a retro-bicycle film, matching its **30 fps** source: flower → roadster; botanical macros → bicycle parts; *In Bloom* → *In Motion*; *Living Geometry* → *Rolling Geometry*; *Floral Studies* → *Frame Studies*.
