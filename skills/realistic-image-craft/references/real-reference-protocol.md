# Real references, original pictures, visible comparisons

Mandatory user workflow, saved 2026-12-08. Apply to photographic image creation and editing, including generated keyframes. Current explicit instructions override corresponding defaults; do not turn a logo, illustration or code-first UI request into photography.

## Select photographic evidence

1. Start with the brief's subject, action, environment and format. Write a provisional scene and camera arrangement before choosing a hero reference; do not let a found photograph become the story.
2. Find real, relevant photography with traceable source pages, preferably a photographer, publication, manufacturer or documented shoot. Inspect full images, not just search snippets. Record photographer/credit when available, source URL, exact image URL/file, and why it is considered photographic. Do not label generated renders, AI stock, or provenance-uncertain library images as verified real photos.
3. For new scenes, normally select two or three complementary photos from different shoots or sources, with different compositions. One can teach directional light/exposure, another real material/contact behavior or environmental scale. Several pictures of the same person and bike from one shoot do not create meaningful source diversity. More references are not automatically better.
4. If the user supplies only one real photograph, retain it as an input and supplement when helpful to avoid treating it as the full template. For a preservation edit, the real base may be the only necessary photo. Do not introduce irrelevant subjects just to meet a reference count.
5. Preserve originals. An analysis/detail crop may clarify material evidence, but identify it as a crop, keep the full source accessible, and record exactly which version was attached. Removing context from the displayed comparison is not an originality strategy.

Use a compact input ledger:

| ID | Actual file / source | Evidence and role | May transfer | Must not transfer |
|---|---|---|---|---|
| R01 | Inspected real photograph | Lighting evidence | Shadow falloff, highlight behavior | Person, frozen gesture, composition, distinctive props |
| R02 | Inspected different shoot | Materials/contact evidence | Cloth response, grip/contact plausibility | Exact outfit, prop arrangement, setting |
| B00 / G01 | Supplied base / generated continuity frame | Edit target / continuity | Only authorized invariants | Never count a generated image as a real photo |

These are role examples, not universal subjects. Keep the full actual list, including repeated inputs across calls.

## Design a new photograph

Write an independent design for:
- **Subject:** original character appearance and clothing, or the user's specified identity/product. Do not import a reference model merely because the face looks real.
- **Action:** a motivated gesture, contact and eyeline from the brief. Avoid copying a distinctive source pose and hand/prop arrangement.
- **Camera and composition:** a new camera position, subject scale, placement, foreground/background relationship and negative-space structure.
- **Setting and objects:** story-specific spatial layout, object relationships and background landmarks.

These decisions should work together as a believable scene, not as random substitutions. Preserve the user's explicit motorcycle ride, subject, cast, brand, mood and format; reference diversity is not permission to change the assignment. Generic photographic properties such as soft window light or shallow focus can transfer. The recognizable bundle of one source's person, pose, framing, location and props must not.

Lead the generation prompt with the original scene. Then label each reference's bounded role and exclusions. Do not instruct “closely reconstruct,” “keep the same person and bike,” or “preserve this composition” for an ordinary new scene. A long negative list cannot repair a prompt that first asks for a copy.

Attach the real images through the supported image-input mechanism on every generative call. Also attach the actual edit base or generated continuity image when needed, with distinct labels. Do not silently switch to text-only. In a prompt-only job, deliver the actual selected references and intended input order without claiming generation occurred.

## Reject close copies before finishing

Compare the actual candidate against each reference at matched viewing size and at thumbnail scale. Inspect:
- recognizable face/appearance and wardrobe;
- pose, eyeline, silhouette and hand/prop arrangement;
- camera angle, crop, subject position, occlusion and overall image structure;
- distinctive object design/placement, background landmarks and spatial relationships.

Ask whether a viewer could reasonably identify the output as that photograph re-rendered or lightly altered. If so, **fail it**, even if the skin, hands and lighting look excellent. A different face alone, a different road, mirroring, recoloring, a new aspect ratio or added grain does not repair a recognizable scene copy. A low automated similarity score does not prove originality; do not invent a numerical originality threshold.

When it fails, name the inherited structural features, redesign them, and regenerate from the original brief and real-photo evidence. Do not reuse the failed near-copy as a continuity master. Prefer at most two focused structural correction rounds after the initial candidate; if similarity persists, report the unresolved failure and replace the problematic references or explain the capability limit rather than delivering it as accepted. Do not incur unapproved external costs.

A user-requested preservation edit is judged differently: keep the authorized identity/composition and ensure new inspiration sources have not contaminated it. A specific, current request for exact recreation may override the default originality target for that source; “use real refs,” “same style,” and “use this for light” do not.

Record **realism**, **brief fit**, **originality versus each source**, **edit invariants**, and **dimensions** separately as pass/fail/uncertain with observed evidence. Never promise absolute untraceability or hide source credit. The aim is a visibly independent picture with transparent influences.

## Show the actual inputs beside before and after

For every delivered photographic generation/edit:
- Include a visible comparison: **Actual photographic reference(s) | Before | After**. Show all actual photos used, with readable IDs; provide full-image access. Put generated continuity inputs in a separately labeled area, never among real-photo references.
- **Existing edit:** before is the unmodified supplied base.
- **Redo:** before is the actual previous attempt. Label a fresh reconstruction as a rebuild, not a controlled retouch or proof that a filter caused the improvement.
- **New creation:** save the initial generated pass as before, then the final refined pass as after. Both must use real-photo inputs and the originality constraints. Do not deliberately make the first pass poor. If the initial pass needs no change, show it in both states and label “initial pass retained unchanged”; do not imply an improvement.
- **Prompt-only/no generation:** show the selected sources and clearly mark before/after “not generated.” Do not fabricate image results.
- Preserve the requested aspect ratio for delivered photos. Reference images retain their original aspect ratio in the comparison so their composition is visible; review-board canvases may be wider.
- Save exact prompts, actual input paths/IDs and order, original/final files, source credits, allowed transfers, independent design choices and observed originality findings. Show original sources even when the output is deliberately dissimilar; presentation honesty is not the same as visual copying.
- Verify real pixel sizes and label native generation, generative enlargement or ordinary resampling. Follow the current Drive delivery and private-archive preferences.

## Known failure to prevent

The December 2026 motorcycle rebuild used the same apparent rider, chestnut hair, black jacket, blue touring-bike foreground, lap-held black helmet, seated posture and backlit framing as the Tecnic photograph. Replacing the background with a Berlin road and changing expressions did not make it an independent image. Treat that set as a rejected near-copy example, not an approved style/identity asset. Future work may learn the photographic exposure/material behavior while designing a different rider, action, camera relationship and scene structure.
