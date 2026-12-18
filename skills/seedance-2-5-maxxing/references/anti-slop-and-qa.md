# Anti-slop pre-flight and render QA

## Pre-flight (before any credits are spent)

Run `scripts/lint_prompt.py` first; then read the prompt once as the model will, top to bottom, and check:

**Story**
- Can a viewer with the sound off tell what the problem is and that it got solved? If the answer needs a caption or a callback, rewrite.
- Is the ask said out loud by someone in frame?
- Is the payoff an action or arrival with physical proof in frame?
- Is there exactly one idea and at most one joke?
- Is the first spoken line hoisted ("The very first sound of the film, from frame 1, is…")?

**Look**
- "Competent documentary, not beautiful. Skin unretouched." present (or the cinematic-realism equivalent with motivated practicals named by position).
- No fireplaces, candles, god rays, sunbeams, haze, lens flare, bokeh, rain lit by streetlights, golden hour, neon, rim light, three-point, "cinematic", "beautiful", "8k".
- One lens, one light side, one camera support, stated once in THE LOOK and not contradicted in a shot.
- Rooms are lived in and specific (plaster dust on the knees, an oak-cabinet kitchen, a folding chair outside a laundromat).

**People**
- Hero first, age, ethnicity and skin tone positive, one physical mark, wardrobe with colors, "same X in every one of the N shots".
- Identity restated inside every face shot. Second person minimal and "looks nothing like".
- Groups counted and seated. Who is in which shots stated.

**Text and screens**
- No writing anywhere stated positively. Screens dark (or a blank white block naming checkmark, tick, icon, symbol, interface; or green with four white tracker marks).
- Laptop lids bare brushed grey metal. Signs out of focus or out of frame.
- No lockup, super, caption, notification card, end card or UI copy anywhere in the file. No markdown.
- Trademark words out (see `base44-rules-for-video.md`).

**Dialogue**
- Spoken words counted; under ~2.8 words per second of film; Barrie under 25 words in 15 s.
- Each line once, no overlaps, replies after questions, the assistant states rather than asks.
- "All spoken audio is in English" in the header. "No music" unless music-led.
- Only people with visible mouths speak; off-camera voices named as coming from a phone or doorway.

**Negatives**
- DO NOT is behaviors and continuity locks; fewer than about 12 negated nouns; no "imaginary X" or "invisible X".

**Tool**
- Cost quoted and approved. Aspect set in the tool, not only in the text. Logo input cleared unless wanted. Reference image attached when casting matters. Prompt under the 4,500-character hard cap (the linter errors above it); some Weave tools truncate around 4,000, check the tool's limit.

## Render QA (every take, before showing the project owner)

1. `ffprobe` duration, size, fps. Compare with what was ordered.
2. Transcribe with mlx-whisper, word timestamps. Every written line present, in order, at roughly the written time. Note any dropped first line, any language flip, any mispronounced noun.
3. Detect cuts (`select=gt(scene,0.12),showinfo`) and compare to the timecodes. Note which shot got squeezed.
4. Casting: step through the face shots; check the physical mark, hair, garment, skin tone, age, gender. Reject the take if the anchor flips.
5. Payoff: is it the arrival or action written, with the proof in frame?
6. Text and screens: any lettering, logo, lid mark, lit screen, drawn icon? Note position and whether a composite or inpaint can cover it.
7. Sound off: lens gaze, end smile, head tilt on the payoff, gesture on every stress, a push-in, three-point light, glossy skin. Any yes goes back to DELIVERY and DO NOT.
8. Performance, per ai-acting-director: does the response come after the stimulus; does the gaze fit the geography; does the expression read at this shot size; is there room to register, decide and respond; does the emotional state carry across cuts; does the delivery match the register written. Separate a performance problem from a render defect (changing face, hand deformation).
9. Composite check (when applicable): tracked UI rides the plate without jitter (rigid per-frame fit, no chaining); bubbles never cover the face; re-timed segments carry their audio with them; onset-vs-cut verified.

Write the findings as: timestamp → what the viewer perceives → the fix. Then change the smallest set of lines, re-run one plate, not all, and log the durable finding in `seedance-lessons.md`.

## Iteration rules

- Approve the first film of a format before a batch runs on it. Pause when the project owner asks.
- One pasteable file per film; archive the old one the moment a new one exists.
- A story that fails the filter or collapses four times is swapped, not polished.
- Quote time honestly and plan batches to land in about 75 minutes: start writing, references and tooling at the same time; never gate delivery on a tooling agent.
- Send plates as soon as they land; the project owner reviews fast and redirects early.
