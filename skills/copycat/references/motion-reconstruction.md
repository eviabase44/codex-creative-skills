# Motion reconstruction

Read for frame extraction, tracking, rendering and verification.

For Copycat's default reference-frame replacement mode, retain the exported source frames as edit targets and follow [frame replacement](frame-replacement.md). The reconstruction techniques below apply to source analysis, compositing, or an explicitly requested native reconstruction; they do not authorize substituting a new simulation for source-frame edits.

## Working record

Use a project-local working directory and a separate deliverables directory. Keep:

- `reference-frames/00001.png` onward, with decoded timestamps.
- A shot map (CSV or JSON), including inclusive frame ranges.
- Original brand/font/design assets, and generated artwork with prompts/reference inputs.
- Motion data or layer/keyframe source.
- Rebuilt numbered frames, final video, and representative contact sheets.

Use a logical coordinate system tied to the reference, then scale to the delivery dimensions. This makes motion measurements reusable. Frame numbers start at 1; their zero-based timeline time is `(frame - 1) / fps` for constant-rate sources. Use actual timestamps for VFR/GIF inputs.

## Analysis helper

```sh
python3 scripts/analyze_reference.py /absolute/path/reference.mp4 --out /absolute/path/work/reference
```

Requires FFmpeg/FFprobe. Pillow adds contact sheets; extraction and metadata still work without it. The helper reads the source, writes new analysis output, and never changes the source. It preserves decoded frame count with passthrough extraction. `--metadata-only` skips extraction. A manifest records original timestamps and per-frame durations. Use a new output folder for a changed source.

Contact sheets are an overview. Inspect extra frames around fast cuts, and do not assume one thumbnail represents the whole shot. A high-FPS input may require fewer seconds between overview thumbnails.

## Content and layers

Classify elements as raster artwork, live text, logo, shape/vector graphics, masks, effects, or audio. Keep these roles distinct when editability matters. A generated photograph is replaceable footage; it is not made internally editable by putting it in a composition.

For a new physical subject, make a coherent asset set appropriate to the reference's flow: whole object, macro detail, component views, stylized/technical views and ending treatment. Maintain model, orientation, materials and lighting across generated assets. Use built-in image generation for image generation/editing; code can build native grids, labels, paths and compositing.

Common motion details to measure:

- Crop windows: center, width, height, image placement, corner nodes and outline width.
- Object/scene motion: position, scale, rotation, pivot and easing/overshoot.
- Titles: visible glyph bounds, line breaks, letter order, screen exits and overlap.
- Curves and connections: start/end attachment and Bézier control points.
- Transitions: exact first/last visible frame, masks, flashes and stacked shot overlap.

Draw labels above frames/nodes or place them clear of controls. Keep generated text out of the image when exact typography is required.

## Cadence and audio

Preserve the reference clock. If the user changes FPS, choose the output frame count from the requested duration and frame rate and document any fractional-frame rounding. Sample existing motion at the new frame times; do not use output FPS as an accidental time-stretch factor.

Explicitly distinguish a 12 fps stepped aesthetic from smooth 24/30 fps motion. Audio generally runs at normal speed through either. Preserve the reference audio when requested or when continuing that established choice. Check both the video endpoint and audio tail before muxing/exporting.

## Useful verification

- Probe the result rather than trusting encoder settings.
- Decode the entire output to detect corruption.
- Match the frame count to the chosen timeline; check the first/last numbered frame.
- Compare aligned frames at major poses and transitions, not image-similarity metrics across unrelated replacement pictures.
- For a layer-data export, replay representative scenes and compare against the original render. This validates exported data, not the target application's rendering.
- View transparent artwork composited over actual light and dark backgrounds. RGB values under transparent pixels are not necessarily visible defects.
- Verify the requested font file was actually used and detect fallback fonts before delivering.

Deliver concise context: resolution, FPS, duration, important creative substitutions and material export limitations. Preserve details in the handoff files.
