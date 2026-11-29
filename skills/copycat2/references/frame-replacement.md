# Reference-frame replacement

The source sequence is the visual ground truth. Every output frame must correspond to a decoded reference frame, with changes limited to the new brief. A generated or simulated object with similar bounds and timing is a different animation.

## Establish the edit

Inspect representative held, partially folded/moving and densely occluded frames at full resolution. Write two short lists: what changes (for example copy, logo and paper color), and what remains (for example paper silhouette, folds, shadows, typography hierarchy, background, grain and crop).

When needed, make a representative source-frame edit to establish the replacement artwork and finish. Use it for continuity across the actual source-frame edits. Keep all small labels and ending copy in scope; keep supplied logo proportions and identity intact.

For printed objects, preserve ink wear, surface fibre, creases and uneven lighting. New lettering belongs on the same surface: it bends, fragments and disappears behind the same folds. Hidden print should remain hidden rather than being exposed to make the text readable. Preserve headline density, width, placement and serif/sans relationships unless instructed to redesign them.

## Edit and map the sequence

- Export all decoded frames and their timestamps before generation.
- An edit batch may contain individual frames or a small fixed-grid contact sheet. Keep the sheet's exact rows, columns, cell bounds and source-frame indices. Include the actual source frames as edit targets, established artwork as a separate reference, and the supplied brand assets.
- Reuse the same edited result for truly repeated visual poses to avoid flicker, retaining a separate timeline entry for every decoded frame. Do not merge distinct paper silhouettes, shadows or textures just because they look similar in a thumbnail.
- Inspect edited batches before slicing: no missing/reordered panels, changed framing, new folds, smooth cloth substitutions, lingering old words, logo drift or inconsistent print.
- If a frame edit drifts, correct that frame or small batch using the source and adjacent accepted edits. Do not conceal drift by synthesizing a new transition.
- Keep a manifest with source index/time, edited asset/cell, any registration/crop and final output index/time. Retain source and replacement sequences.

## Assemble and verify

Reassemble the replacements on the source timeline. Repeated source poses stay repeated; preserve abrupt pose changes and stepped animation. A 30 fps file can contain stepped motion—do not make it artificially smooth.

Before full export, compare representative source/edit pairs for silhouette, fold intersections, light/shadow structure, text-block positions and tactile finish. Check typography and logo identity on held frames; check occlusion and coherence through moving frames. View the assembled sequence to catch flicker or sudden scale/color changes that stills miss.

Keep the source frame count, duration and audio tail unless changed by the user. State any remaining local image-edit differences honestly; direct frame editing improves fidelity but does not itself prove pixel identity.
