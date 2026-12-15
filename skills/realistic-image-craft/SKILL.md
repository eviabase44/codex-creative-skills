---
name: realistic-image-craft
description: Create or edit realistic photographs with actual real-photo inputs, original scene design, visual checks against close copying, reference/before/after comparisons, and verified resolution. Default for photographic image requests and keyframes; preserve explicit edit invariants. Not for code-first app layouts, logos, or diagrams.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# Realistic Image Craft

Build believable photographs and verify their actual resolution. Adapted from Curious Refuge's [How to Create the Most Realistic AI Images Possible](https://www.youtube.com/watch?v=gEHe1-1futI), with corrections and additional resolution safeguards. Read [source notes](references/video-notes.md) for attribution, demonstrated settings, or uncertain claims.

This is an instruction workflow, not a trained model, LoRA, Photoshop plugin, or guarantee of realism.

## Standing user correction — 2026-12-08

For future photographic image requests, **always inspect and supply real photographs as actual image inputs**, make the result visually distinct from those sources, and show the **actual references alongside an honest before and after**. Read [real-reference and originality protocol](references/real-reference-protocol.md) for selection, input roles, the close-copy rejection gate and comparison semantics. These are required workflow steps, not optional presentation extras.

Better lighting does not excuse copying the source person, pose, motorcycle placement and composition. This correction supersedes the older Image Bible copy-then-remix/five-location-changes default and app-only visual-input restrictions for photographic image generation/editing, including generated keyframes. Keep compatible aesthetic guidance. It does not change code-first app-layout workflows or authorize a new image batch when only updating this skill.

## Establish the job

- **Create:** Design an original scene from the brief; supply inspected real photos for bounded lighting, optics, material and physical-behavior evidence. Do not use one source as a scene template.
- **Edit:** Start from the actual image; identify what changes and what must survive. A realism upgrade does not authorize replacing the person, reframing, or redesigning a product.
- **Finish/enlarge:** Preserve the approved image while achieving delivery size and photographic treatment. Do not regenerate an accepted composition merely to enlarge it.
- **Prompt only:** Deliver the requested prompt without starting generation.

Infer purpose, medium, crop and needed detail from the request. Express target size as pixels and aspect ratio. If unspecified, state a 3840-pixel long-edge delivery target, preserving the chosen ratio, subject to available tools; report an unmet target honestly. A 4K UHD landscape request means 3840 × 2160, not a generic “4K” label. Ask only when a missing input blocks execution.

## Apply the user's visual direction

For new photography, read `~/.codex/skills/image-bible/SKILL.md` and its relevant guide. Keep its reference exclusions, warm tactile editorial direction, natural directional light, believable materials and lived-in settings, but apply the newer originality protocol instead of copying a source construction or making a fixed count of substitutions. Library eligibility is not proof that an image is a real photograph; verify provenance before counting it as one. Give women equal creative weight across comparable roles. Explicit current subject, identity, setting, medium and edit invariants take precedence.

For an existing-image edit, the source is the primary visual contract. Do not introduce character remixes or five location changes into a preservation request. Product-only and empty-room briefs remain so. Clean digital photography stays clean; film, flash and vintage scanning are optional branches.

## Use a supported execution route

Use the built-in `image_gen` tool for ordinary generation and editing, following its live schema and the installed `imagegen` skill. Inspect local inputs first. Use its supported local-reference or recent-conversation-image mechanism; do not invent masks, seeds, resolution controls or LoRA inputs. Preserve existing transparency unless asked otherwise.

Pass the actual real-photo files on every generation/edit call, including refinements that also use a generated continuity frame. Generated images never substitute for real photographic evidence. A real user-supplied edit base can itself satisfy the photographic-input requirement. If the selected route cannot accept the required images, report the capability gap; do not silently proceed text-only or claim attachment. Technical export/resampling is not a new generation call.

The video's Nano Banana Pro/Freepik workflow is a historical example, not a mandatory engine or lasting “best model” claim. If the user selects another provider, inspect its current capabilities, reference limits, dimensions, costs and edit semantics. Do not silently switch to a paid API/CLI or another service to achieve size. Explain concrete capability gaps and supported alternatives.

## Build photographic causes into the prompt

Use [prompt patterns](references/prompt-patterns.md) as needed. Prefer concrete observations to stacks of quality adjectives:

1. **Subject/action:** Visible behavior, hand/object contact, gaze and candid activity; preserve the requested cast.
2. **Scene/composition:** Camera height/distance, perspective, framing, depth layers, physical scale and story-relevant objects.
3. **Light:** Source direction/size, shadow softness and falloff, bounce, highlights and reflections. Subjects, inserts and environment share the light.
4. **Optics:** Coherent field of view, focus plane and depth of field. Lens/aperture terms describe intended appearance; do not invent EXIF or claim a generated image was captured by a real camera.
5. **Materials/finish:** Plausible skin, hair, fabric, glass, metal and wood at the visible scale. Avoid waxy skin, uniformly etched pores, excessive microcontrast, repeated textures and unnaturally perfect surfaces. Add only medium-appropriate imperfections.

### Learn from real photographs without reconstructing them

Inspect the actual photos and separate observed light, focus, material response and physically plausible behavior from inferred camera settings. Assign each input a narrow permitted role and explicit non-transfer features. Design the subject, action, viewpoint, spatial arrangement and setting from the story, independently of any single source. Carry this separation into the actual prompt, not only the notes. A new face, different crop, recoloring or background swap alone is not sufficient originality.

Written analysis supplements attached photographs; it does not replace them. Only a current, explicit request to preserve or recreate a particular supplied source permits retaining that source's specified identity/composition. A request for the same mood, realism or photographic style is not such permission. Preserve edit invariants and product/identity requirements where the user actually specifies them.

### Edit without drifting

Label the base image and each insert/reference. State **change**, **preserve** and **integration**. Match scale, perspective, occlusion, contact shadows, reflections, sharpness and grain. For historical scenes, inspect period references rather than assuming familiar packaging or logos are era-correct.

Make focused corrections and re-check preserved regions. Keep the original and a separate edited version. Use masking only when actually supported; otherwise issue precise regional instructions and inspect for drift. Prompt wording alone does not prove exact identity, lettering or untouched pixels.

## Review before enlargement

Inspect full composition and detail scale. Compare a small set of variants if requested or authorized; do not impose the tutorial's four-image batch universally. Check anatomy, hand/object contact, gaze, geometry, spatial scale, shadows, reflections, texture, edges, focus, text/branding and edit invariants.

Compare every candidate side by side with **every actual reference** using the [originality gate](references/real-reference-protocol.md#reject-close-copies-before-finishing). Reject a recognizable reconstruction before enlargement, even when it looks photographic. Redesign its structural similarities and regenerate with the real inputs; do not try to disguise a copied arrangement with grain or retouching. Record realism and originality as separate pass/fail/uncertain judgments. Do not promote a rejected near-copy into a continuity master.

Record pass/fail/uncertain for material requirements. Make targeted corrections within scope and spending authorization; avoid unbounded retries. If a material defect persists, disclose it rather than calling the asset ready. AI-detector scores are not an acceptance criterion.

## Finish and verify

Read [finishing and resolution](references/finishing-and-resolution.md) for enlargement, blur/grain, film/scan effects or high-resolution delivery.

Prefer a supported native size that meets the brief. An economical preview around 2K is an option, not a required downgrade. Correct geometry first; enlarge only if needed, conservatively, and re-check faces, hands, lettering and texture. Distinguish native generation, generative upscale and ordinary resampling. Preserve the original.

Measure the file rather than trusting its filename, prompt or UI quality label. The read-only helper requires Python 3 and Pillow:

```bash
python3 <skill-dir>/scripts/inspect_image.py /absolute/path/final.png --min-long-edge 3840
python3 <skill-dir>/scripts/inspect_image.py /absolute/path/final.png --exact-size 3840x2160
```

It reports stored/displayed dimensions, orientation, format, bytes, profile/transparency information and SHA-256. Exit 0 means read success and any supplied pixel constraints passed; 1 means read failure; 2 means constraint failure. Without a target it reports metadata only. Pixel counts do not establish sharpness, realism or native generation. DPI metadata does not add detail.

## Deliver

Always show an inline or locally rendered comparison with **actual reference image(s) | before | after**, with full-image access to the sources. Define before honestly: supplied edit base, rejected prior attempt, or initial generated pass. For a new request, retain the initial pass and show the final refinement; if no refinement was warranted, label the same retained image as unchanged. Never fabricate a degraded before or relabel a different scene as a controlled edit. Label fresh rebuilds and generated continuity inputs separately. Follow the detailed comparison rules in the protocol.

Include source IDs/links, each input's role and attachment order, exact submitted prompts, what photographic qualities transferred, what was independently designed, visual review findings, measured dimensions and native-versus-upscaled status. Keep notes and comparison labels outside the delivered photograph; preserve the requested image aspect ratio. Do not claim guaranteed untraceability, legal clearance or source independence from an unvalidated similarity score.

Follow the current user’s delivery and storage preferences. Keep private review materials and source archives separate from finished deliverables.
