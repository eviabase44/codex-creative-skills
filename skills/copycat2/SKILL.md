---
name: copycat2
description: Recreate a supplied motion reference with replacement content using source-frame editing, tested motion samples, and evidence-based production and delivery checks. Use when the user invokes Copycat2 or requests reference-faithful animation replacement with fidelity verification. Native editable reconstruction is a separate, explicitly requested mode. Honor an explicit invocation of the original Copycat instead of silently switching skills.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

# Copycat2

Transfer a reference animation to the user's content while preserving the requested visual design and motion. Use actual decoded reference frames as the visual ground truth. This skill adds feasibility testing and executable review checks to Copycat; it does not create an exact-motion video-editing capability that the available tools lack.

**A failed fidelity sample blocks scaling that method to the full film.** Correct the demonstrated cause and retest, or identify the specific missing capability. Never conceal failure with unrelated footage, a fresh layout inside similar bounds, a new transition, or another full render.

## Intake and scope

Reuse supplied references, content, brand files, fonts and prior decisions. Ask only for missing information that changes the work. Do not make users repeat an established brief. User instructions override defaults below.

Minimum inputs are a video/GIF (or accessible downloadable link) and replacement content or a description of it. Useful optional inputs are an actual font file, logo, dimensions, FPS, audio, permissible shot selection, and required editability.

Without contrary instructions, preserve source aspect ratio, timing, cadence, sound and visual finish, including texture, lighting and imperfections. Do not import this skill's originating project's subject, brand, font, 12 fps, model labels or duration into other work. Keep provided wordmarks as artwork. Distinguish new film titles from text already belonging to the depicted product UI.

If instructions call for all imagery to change and exact motion to remain, treat both as requirements. Do not quietly relax either. User-approved shot selection may omit unsuitable shots; it does not permit changing retained shots' motion unnoticed.

## 1. Inspect and establish the contract

1. Run `scripts/analyze_reference.py SOURCE --out NEW_ANALYSIS_DIR`. It exports every decoded frame and its timing without resampling. Inspect overview contact sheets, complete representative motion, and dense frames around cuts, overshoots, masks and occlusion.
2. Make a shot map. For each selected shot record its source range, output range, narrative role, replacement asset, and what changes versus what must remain. Record framing, typography hierarchy, internal object/camera motion, layer order, surface/material treatment, light/shadow, and transition overlap where present.
3. Record which changes or new inserts are authorized and why. Keep selected source frames mapped to output timestamps, including repeated holds, reversed motion and requested cadence changes. New inserts must have an explicit null source mapping, not fabricated source provenance.
4. Create a compact `job.json` using [the review contract](references/review-contract.md). Asset and reference hashes identify what was actually reviewed. This record is production evidence, not extra copy to put in the film.

Read [frame replacement](references/frame-replacement.md) before edits. Read [motion reconstruction](references/motion-reconstruction.md) for tracking, cadence and rendering. Do not infer source FPS from how the motion looks.

## 2. Select and prove the method

Classify each shot before promising full production. Read [method selection and proof samples](references/methods-and-proofs.md).

- **Source-frame edit:** Edit the actual source pose with established replacement artwork and neighboring accepted frames as references. Verify consistent identities and geometry across the sequence. Independent still generation is not proof of temporal consistency.
- **Tracked replacement:** Replace a region on the actual source frames with measured perspective, crop, occlusion and motion. Preserve surrounding source detail unless its replacement is requested. A matching outer rectangle is insufficient when the imagery inside moves differently.
- **Native reconstruction:** Use only when requested or authorized. Rebuild the required layers, camera, object motion, materials and effects, and disclose what cannot be preserved. A flattened MP4 alone does not reveal hidden geometry or original keyframes.
- **Authorized insert:** Use for genuinely new material requested by the user, preserving the surrounding edit's visual continuity. Do not relabel a failed reference recreation as an insert.

Available tools must demonstrate the needed result. A moving 3D subject replacement may require source scene/project access, camera/object reconstruction, or a validated temporally consistent editing system. More assertive prompting does not supply these capabilities.

Render short moving proofs before committing the full sequence: include each distinct method and its hardest relevant risks, especially camera movement, deformation, dense layouts and transitions. Simple tasks may need only one proof. Compare aligned source/output playback at full speed and frame by frame; inspect internal motion as well as screen boundaries. A proof may cover multiple shots only when the same method, asset behavior and risks genuinely transfer; record the reason.

Run `scripts/review_gate.py job.json --stage proof`. Do not begin a full render on failure. This is an internal production check, not a requirement to ask the user to approve every sample. User-facing confirmation is needed only when an unresolved creative choice or scope change requires it.

If a proof fails, record the cause and try a specific corrective change. If the same cause recurs without a credible remedy, stop repeating that method and state the missing capability. Do not turn a failed proof into a polished full-film approximation.

## 3. Build stable, reusable replacements

Establish a consistent asset set before propagating edits. Keep artwork, photographs, exact text, supplied logos, masks, effects and audio identifiable. Record stable asset IDs and file hashes. Use the appropriate image-generation skill for raster edits; use deterministic typography and compositing where exact lettering is needed.

Reusable means what is actually provided: a raster composition is not a native editable website or a 3D scene. Preserve accepted designs across shots rather than regenerating their identity each frame. Include coherent wide, macro and component views when the same subject appears at different scales.

Elements that belong together must share transforms and clipping. For example, a requested model strip beneath a design belongs to the same moving composition, outside its UI, aligned to its bottom edge. Do not independently clamp labels to the viewport or move them apart from their asset. Preserve supplied artwork proportions and crop deliberately.

For replacement frames, retain the source silhouette, layering, folds, occlusion, texture and lighting where required. Material wear travels with the material. An unrelated grain overlay does not restore missing surface detail. Reject edits that rearrange contact-sheet cells, change poses, invent folds, alter identities or leave old content behind.

## 4. Assemble the film and inspect fidelity

Reassemble using the source timestamps and authorized edit decisions. Sample by time when the user changes FPS; document whole-frame rounding without changing playback speed. Preserve deliberate stepped motion, holds and abrupt changes. Add smoothing, crossfades or interpolated poses only when requested and verified against that intent.

Inspect match cuts as connected motion: outgoing and incoming subject placement, scale, direction, crop, negative space and overlap. A cut on a beat alone is not evidence of a visual match cut. Preview the neighborhood on both sides of every modified transition.

Compare the finished sequence against the reference in aligned playback and dense transition frames. Judge geometry, appearance, internal motion, typography, identity and storytelling separately. Use tracked edges or masked comparisons for structure; whole-frame similarity across deliberately different imagery is not a reliable fidelity score.

Record specific visual observations in the review contract. Missing, failed or stale checks block delivery. The gate verifies records and technical facts; it cannot see beauty or prove that a claimed visual inspection happened. Never fill in passing reviews without actually inspecting their evidence.

Run `scripts/review_gate.py job.json --stage delivery`. It checks proof coverage, evidence/asset hashes, complete frame mapping, encoded dimensions/FPS/frame count/duration, audio presence/tail, and full decoding. Also inspect font fallback, logo distortion, labels, alpha/background seams, clipping, original-content remnants, cadence and audio sync. Content and motion requirements are not satisfied merely because encoding passes.

## 5. Deliver with accurate boundaries

Deliver the playable film and useful reusable assets, plus the source/output comparison when helpful. Retain source frames, replacement frames, timing and shot maps, asset provenance, prompts, proof samples and review results. Describe actual editability and material limitations. Do not call a failed core requirement complete or conceal it behind the word “review.” A user-requested diagnostic may show a failed sample if clearly identified as such.

For After Effects delivery, read [editable export](references/after-effects.md). Validate in the actual application before claiming a tested native project. A builder is a builder, not a tested `.aep`.

## Maintaining this skill

Use [regression cases](references/regression-cases.md) when changing production behavior. Test observable results and refusal to scale failed methods, not just whether instructions contain expected phrases. Run `python3 -m unittest discover -s tests -v` from this skill directory for the executable checks. Those tests verify the gate, not generative fidelity. Keep new rules tied to demonstrated failure modes; do not add unrelated approval steps or universal creative restrictions.
