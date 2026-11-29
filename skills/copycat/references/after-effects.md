# Editable After Effects delivery

Read whenever the user asks for an After Effects file, `.aep`, `.aepx`, or fully editable motion.

## What “editable” requires

Build live text in the specified font, separate replaceable artwork, native masks, shape paths and keyframes wherever practical. Keep adjustment/effect layers and audio separate. Group shots into clear compositions and mark the major sections. A flattened MP4 or image sequence imported into AE does not satisfy a request for editable elements.

Image files can remain raster footage. Explain this boundary if the user expects to change the internal illustration or photograph as vector objects. Pixel graphics made by code can be native shape rectangles; generated ASCII can be live characters. Do not require these heavy conversions for every job when they add no useful editability.

## Check the actual capability

Verify whether After Effects is installed/accessible before promising a saved native project. Prefer saving and reopening a real `.aep` through After Effects when available. Check representative renders and missing-font/asset warnings in the app.

If AE is unavailable, create a self-contained **ExtendScript `.jsx` project builder** and asset package that builds native compositions and saves an `.aep` when run in AE. Identify it clearly as a builder, not as an already generated or verified `.aep`. Do not rename JSON, JSX, XML or a video to `.aep`. Tell the user that running the builder and validating its render in AE remain necessary.

Adobe documents **File → Scripts → Run Script File** in its [script instructions](https://helpx.adobe.com/after-effects/desktop/automate-in-after-effects/automate-animation/scripts.html) and links the [AE scripting guide](https://ae-scripting.docsforadobe.dev/). Verify APIs/effect match names for the target version when needed.

## Portable construction

- Package the builder, relative-path asset folder, needed fonts, motion data and short opening guide together. Include a finished-video reference only as a disabled guide/comparison layer.
- Keep the user's real logo as an independent asset; use live text for editable titles.
- Map reference frame 1 to AE time 0 and preserve scene in/out points. Set the correct composition FPS and dimensions.
- Store motion as native transforms/path keyframes rather than requiring an external runtime at playback. For sample-by-sample motion, use a documented linear or held interpolation choice appropriate to the cadence.
- Fit large live type using source bounds and exposed width/height controls where the reference intentionally stretches type. Keep ordinary labels at their true font sizes.
- Crop source contact sheets in asset compositions so the full original remains available. Convert world-space clipping shapes into image-layer coordinates when applying masks to transformed footage.
- When using indexed AE property groups, adding a property can invalidate old object references. Finish configuring a new property before adding siblings, or reacquire it by index.
- Keep film effects independently adjustable. Native grain/halation can approximate a custom rendered finish without reproducing every original random pixel; state that difference.
- Do not overwrite an existing user project. Build in a new project or a clearly separated, authorized project area; save to a new path or numbered filename.

## Verification boundaries

A script syntax check, asset-path check, offline API simulation or layer-data replay is useful but is not an After Effects runtime test. Report those accurately. A project builder should check dependencies, display progress, stop with a useful error and preserve partial work for recovery.

When AE is available, inspect the actual native file and render before calling the export complete. Check font substitution, raster alpha, nested composition scaling/cropping, effects, final-frame duration and audio tail. Keep a comparison reference optional and disabled in the final render.
