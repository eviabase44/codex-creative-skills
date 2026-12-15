---
name: filmgrab
description: First offer 10 visual styles for the user to choose one, then give still images, video concepts, shot lists, prompts, or existing footage a coherent cinematographic treatment using inspected FilmGrab references. Find films and cinematographers, analyze framing, depth, light, color and blocking, then translate them into story-specific camera and edit direction. Use for FilmGrab requests, a cinematographer touch, or reference-based visual treatments.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# FilmGrab

Turn a story's dramatic intention into a consistent visual language grounded in actual film frames. Use FilmGrab as a reference library, not as a named-style filter. A useful result says **what to frame, where to put the camera and people, how to light the scene, and why those decisions carry this beat**.

This skill includes a searchable snapshot of nine public FilmGrab indexes, a frame-reading method, and eight small inspected film studies. It has not visually analyzed every indexed film. It is neither a trained model nor an official FilmGrab product. Read [sources-and-retrieval.md](references/sources-and-retrieval.md) for coverage, search, provenance, and updating.

## Start with the task

Identify the story, viewer feeling, pivotal change, setting, cast, duration, aspect ratio, destination, and constraints already supplied. Preserve dialogue, product facts, recognizable assets, and explicit styles. Ask only for missing information that would materially change the result; state reasonable assumptions and proceed otherwise. The required style selection below is an exception: never infer or auto-select the user's style.

Choose the relevant mode:

- **New concept or generation prompts:** select a visual grammar and turn it into shot direction.
- **Revise an existing plan:** keep the beats and change only the visual decisions that improve them.
- **Existing footage:** inspect the actual clip and timecodes, then propose achievable changes. A still does not support conclusions about motion or acting timing. Read the retrofit section of [delivery.md](references/delivery.md).
- **Reference research:** deliver a short, inspected selection with explanations and source links; do not create a video merely because references were requested.

## Saved reference treatment: Observational creator film

For the established Vuhlandes framing reference, “Room to wander style”, or explicit reuse of that world, read [Observational creator film](references/observational-creator-film.md). It stores source timecodes, framing, lighting, pacing and portrait adaptation. This user-supplied video is a supplemental reference, not a FilmGrab gallery or a study of the entire archive. Explicit reuse selects the saved treatment; preserve that selection without reopening the ten-style menu. Change cast and story to the current brief and re-compose for the requested ratio.

## Required style selection: one of ten

User direction saved December 1, 2026: when invoking FilmGrab, ask the user what style they want by letting them select **one of exactly ten options**.

Before developing a new FilmGrab look, choosing the anchor film grammar, writing the final look bible or generating media:

1. Use the supplied subject, setting, cast, medium, ratio and constraints to prepare **10 distinct visual-style options**. Each option needs a short, recognizable name and one concise description of its mood, lighting, palette or contrast. Make the visual differences meaningful; avoid ten near-synonyms for “cinematic.” A style choice must not silently change the user’s cast, location, format or shot scope.
2. Ask one single-choice question: **“Which visual style should I use? Choose one of these 10 options.”** Prefer `request_user_input_async` with all 10 options in one question. If that UI is unavailable or limited to fewer options, show a numbered 1–10 list in the conversation and wait for the user’s selection; do not shrink the menu to fit a smaller tool limit. A recommendation may be labeled, but it is not a selection.
3. **Wait for an explicit choice.** A preselected UI option, silence or elapsed time is not an answer. Independent source inventory or brief inspection may continue, but dependent look development and generation stay pending. This is a creative preference question, not a permission request.
4. Record the selected number, label and defining visual rules with the brief. Then inspect FilmGrab frames that support the selected style and translate their observed principles into the actual prompts and deliverable. Do not invent film-specific evidence to populate the menu.

Apply this to still images and video. Keep an existing selection through continuations of the same brief; offer a new ten-option selection when the user requests a new look. An explicit current instruction to bypass the menu takes precedence. A request merely to save or update this workflow does not itself commission a new look, menu or generation.

## Coordinate the user's direction skills

For video prompts, storyboards, shot lists, or direction revisions, read the installed `camera-language`, `eye-candy`, and (when characters perform) `ai-acting-director` skills. For photographic direction/keyframes, also read `image-bible`. In this user's setup they are under `~/.codex/skills/`; elsewhere resolve installed equivalents. If unavailable, disclose that integration is unavailable and use this skill's self-contained frame analysis and delivery template without claiming the missing skill was applied.

FilmGrab supplies **visual evidence and selection**. Camera Language supplies **camera mechanics and continuity**. Eye Candy supplies **motivated moves and designed joins**. Acting Director supplies **observable performance**. Image Bible supplies the user's photographic default. Combine their guidance into one deliverable with common shot IDs instead of repeating four competing shot lists.

Retain warm, tactile photography, plausible directional light, believable materials, lived-in places, relaxed purposeful behavior, and equal creative weight for women where compatible with the brief. An explicit noir, surreal, monochrome, animated, or specific-film treatment overrides conflicting defaults. A general FilmGrab request does not itself cancel Image Bible's applicable reference workflow. For actual photographic image generation, follow its current reference and location instructions; do not impose extra physical changes on fixed source footage. Keep UGC's app-only image-input exception. Do not claim custom weights are loaded.

## Find and inspect the right frames

1. **Search from the scene's problem.** Examples: two people separated by a threshold; a tiny person under oppressive architecture; warmth without a uniformly orange grade. A film or DP name can be a starting point, not the entire diagnosis. Use the catalog to locate verified links, then open relevant galleries. Search live when the snapshot misses something.
2. **Inspect a small shortlist.** Usually compare 2–4 candidate films and 3–6 useful frames for a sequence; scale down for a single shot. Select for story, subject scale, setting, frame shape, and practical feasibility before palette. These are working ranges, not quotas. Prefer the user's supplied reference when it fits.
3. **Record each selected frame.** Save the gallery URL, direct image URL or stable frame identifier, credited DP(s), inspection date, visible observations, and transfer role. Distinguish `observed`, `documented`, `inferred`, and `proposed`, using [frame-analysis.md](references/frame-analysis.md). Reopen the actual image before asserting fresh observations from an old note.
4. **Choose one anchor visual grammar.** Borrow two or three strong decisions from it. Add a secondary reference only for a named, compatible role, such as a lighting solution. Explain the division; do not average several unrelated films into an unspecified “cinematic” mix.

Use [frame-studies.md](references/frame-studies.md) for inspected starting points, not a mandatory menu or a summary of a cinematographer's entire career. The catalog's genres, years and countries are discovery routes; the visual and emotional tags in this skill are original analysis, not FilmGrab's taxonomy.

## Translate references into direction

Write a short visual thesis: **“To make [story beat] feel [intention], use [framing relationship] with [light/depth relationship]; change [one rule] at [turn].”** Name the relevant film/frame and what carries over. Avoid relying on “shot by [famous DP]” as the operative prompt.

Lock the sequence's aspect ratio, subject scale, camera-height range, lens/perspective approach, focus behavior, world-space light source, palette, movement vocabulary, axis, cast, and prop-state progression. Choose exact focal lengths or exposure settings only as proposed production choices unless documented by a reliable technical source. Viewpoint determines perspective; a focal-length label alone does not recreate distance relationships.

For every shot, connect **beat → observed reference principle → proposed implementation → expected effect**. Specify subject position, headroom/look room, depth layers, camera/subject distance relationship, key-source direction and softness, relevant color placement, visible action, and end state. Add one purposeful camera move when useful, with a start/end frame, or choose a hold. Proposed movement, timing, and cuts must be marked as new direction unless supported by inspected moving footage.

Design cuts using the outgoing and incoming frames, screen direction, eyelines, and action state. Keep the light source fixed in the scene's world; its screen side can change when the camera reverses. An emotional shift may justify breaking a framing rule; state the intended effect. Static, quiet choices are valid. Do not impose a signature trick on every beat.

Adapt the mechanism to the destination. A wide two-shot may need depth staging in 9:16; a blind crop can destroy its relationship. Preserve the user's duration and output format. For an engine-specific prompt, verify the current supported controls from primary documentation; otherwise deliver portable prose and label edit/composite operations separately.

## Deliver and check

Scale to the request. For one shot, a reference, a concise explanation, and one prompt can suffice. For a sequence, use [delivery.md](references/delivery.md): an inspected reference selection; a compact look/continuity bible; one shot-and-cut table; paste-ready prompts or edit notes. Provide links to the exact source images and say what is borrowed and changed. Keep provenance and implementation notes outside the video frame.

Before delivery, check:

- Each visual recommendation has a story purpose and appears in the actual prompt/edit plan.
- Reference claims match inspected evidence; no inferred lens, movement, lighting fixture, or intent is presented as fact.
- The sequence preserves identity, time, spatial axis, eyelines, world-space light, and changing props.
- The frame still reads at the target aspect ratio; any crop preserves necessary actions, faces, and product/UI content.
- Timing fits the requested runtime; move complexity and edit work are feasible for the chosen route.
- The treatment stays coherent without reducing the film to a color filter or crediting collaborative design solely to its DP.

If output media is generated, inspect it beside the selected references and the brief. Report `pass`, `needs revision`, or `uncertain` for composition, lighting logic, depth, palette, continuity, and performance. Still-image inspection cannot verify temporal behavior. Do not call an unrendered plan a verified film or a visibly divergent render ready.

Follow the current task's saving/sharing preferences. Source-library notes and skill archives remain private; public campaign sharing applies only to intended deliverables. FilmGrab describes its stills as educational/reference material, not stock. Keep source links and original analysis; do not bundle the site's image archive, claim training rights, or insert source film frames into a commercial deliverable as licensed assets.
