# Method selection and moving proofs

## Feasibility by shot

| Source behavior | Candidate method | Required proof | Common false positive |
| --- | --- | --- | --- |
| Static or moving planar UI | Source-frame regional replacement with tracked corners and masks | Corners, crop, perspective, occlusion, exact text and attached elements stay coherent | A fresh screen centered inside a similar rectangle |
| Kinetic typography | Source-frame edits or authorized native text/shape reconstruction | Glyph positions, line widths, reveals, overlap and timing agree through motion | Same words and font with different choreography |
| Deforming printed surface | Source-frame edits with consistent artwork; validated mesh/UV mapping where suitable | Same silhouette, folds, self-occlusion, material and moving print | Smooth cloth or newly invented folds |
| Rotating object or moving photographic camera | Validated sequence editing, or authorized scene/camera/object reconstruction | Identity, rotation, parallax, occlusion, materials and lighting persist across the whole test | New footage carrying its own unrelated internal camera motion |
| Collage or complex match cut | Source-based layers, tracked windows and source transition masks | Every visible asset, its attached labels, stacking order and both sides of the cut | Timing the cut to audio while subject size/direction jumps |

These are routing hypotheses, not claims that a particular tool can execute them. Verify tool availability and test the actual method. Source project files are valuable when available; do not demand them for a simple replacement that can be done without them. If exact replacement requires unavailable information or tooling, identify that need before scaling production.

## Smallest useful proof

Choose a short interval containing the difficult behavior, not a flattering held frame. Usually seconds suffice. Include the approach to a cut and its exit when testing transitions. Judge the same time range in original and replacement; retain normal-speed playback, aligned frames, and any useful overlays.

Inspect these independently:

- Layout and geometry: boundaries, spacing, silhouette and negative space.
- Perspective and layering: crop, parallax, occlusion and attached labels.
- Appearance: required texture, light, shadows, type character and material.
- Temporal continuity: identities, fine features and geometry do not change accidentally between frames.
- Transitions: source timing and match-cut relationships survive content changes.
- Content: requested substitutions are complete and the new subject makes sense.

An identical source region may remain pixel-identical when the brief allows it. A requested image swap can legitimately change pixels inside that region. Define structural tolerances for the actual project; do not impose one arbitrary numerical score across different material and shot types.

## Reusing a proof

A proof may cover related shots when they use the same tested technique and carry no untested risk. Explain that relation in `coverage_reason`. A frontal UI replacement does not cover a 3D camera orbit. A static screen does not cover a deforming surface. An accepted asset establishes identity, not success for every later transform.

After a source, asset, target, method, constraint or shot-map change, the contract fingerprint changes. Reinspect affected samples and update evidence. Unaffected proofs can be re-attested after checking that the change does not invalidate their coverage; do not regenerate good work unnecessarily.

## Failed samples

Keep a short failure record: sample/time, observed defect, probable cause, proposed change, retest result. Retry only with a credible change to the cause. If no available method meets the core requirement, report the specific limitation and feasible alternatives without launching another full production run. This is a capability boundary, not a demand for repeated user approvals.

Do not add optical flow or smoothing to hide geometric drift. When those techniques are explicitly requested, validate them for warping, occlusion errors and intended cadence.
