# Engines

How to phrase camera language for specific video generators. Read the section for the named tool once the shot list exists. The skeleton in SKILL.md stays the same; what changes is length, vocabulary the engine responds to, and the kill list.

Table of contents: shared rules · Veo · Kling · Runway · Sora · Seedance · Luma · Higgsfield · image-to-video · character consistency · kill lists · Remotion and live plates.

## Shared rules (all engines)

- **One shot, one move, one beat.** Each prompt describes a single continuous camera take. Multi-shot prompts produce internal cuts you cannot control.
- **Say "camera does not cut" and "single continuous take."** Without it, engines editorialize.
- **Subject and shot type first.** Early tokens are weighted. Open with `SIZE, angle, move.` then the subject.
- **Name a duration** that the engine supports; over-long asks get a slow-motion or looping artefact.
- **Restate world, light, and character in every prompt.** Engines have no memory between generations; the Continuity Bible text is that memory.
- **Describe the start frame and the end frame.** "Begins on X, ends on Y" is the most reliable way to get a controlled move.
- **Concrete verbs, no evaluative adjectives.** "Cinematic", "beautiful", "epic", "8k" are noise; they compete with real instructions.
- **Avoid two subjects doing different things** in one shot unless one is background; engines merge or duplicate them.
- **Aspect ratio in the prompt and in the settings.** Framing described for 9:16 fails if rendered 16:9.

## Veo (Google)

Strengths: photoreal light, long prose prompts, native audio, good adherence to named camera moves and lens terms. Handles 8 s clips well.
- Write in full sentences; Veo reads paragraphs better than keyword lists.
- Uses filmic terms directly: "dolly in", "tracking shot", "shallow depth of field", "35mm lens", "anamorphic". Say them.
- State ambient sound if audio is on ("room tone, rain on glass, no music") or it invents music.
- Sensitive to "the camera" as an explicit subject; write "The camera slowly pushes in from a medium shot to a medium close-up."
- For dialogue, put the line in quotes and say "no subtitles".
Kill list: `no text, no subtitles, no captions, no watermark, no lens flare, no slow motion, no cuts, no additional people, no camera shake`.

## Kling

Strengths: motion quality, character consistency across image-to-video, long generations (5 or 10 s). Prefers moderate-length prompts; very long paragraphs get partially ignored.
- Lead with subject, then action, then camera, then environment, then style. Keep to about 80 to 150 words.
- Camera terms it follows: "push in", "pull out", "pan left/right", "tilt up/down", "tracking shot", "static shot", "handheld". Use these exact phrases.
- Professional mode responds to lens and aperture; standard mode mostly ignores them, so keep the depth-of-field description in words ("background softly blurred").
- Negative prompt field exists; put the kill list there rather than in the main prompt.
- Motion brush / camera control panel (when available): set the move there and keep the prompt's camera line matching.
Kill list (negative prompt): `text, subtitles, watermark, logo, extra fingers, deformed hands, blurry face, morphing, flicker, camera shake, jump cut, multiple scenes`.

## Runway (Gen-3/Gen-4)

Strengths: image-to-video fidelity, camera control tools, quick iteration. Short prompts work best; the reference image carries most of the look.
- Structure: `[camera movement]: [establishing scene]. [additional details].` Runway's own docs favor this order.
- Camera terms: "low angle static shot", "handheld tracking shot", "slow zoom in", "FPV", "dolly out", "orbit". It also has explicit camera control sliders (horizontal, vertical, pan, tilt, zoom, roll); set them to match the prompt.
- Avoid describing what should not happen in the main prompt; Runway tends to render negations. Keep the kill list minimal and phrased as positives ("steady camera", "single continuous take").
- For Gen-4, provide reference images for each character and location and reference them by tag.
Kill list (phrase positively): `steady camera, single continuous take, no text on screen, natural motion speed`.

## Sora (OpenAI)

Strengths: long, complex prose; multi-element scenes; storyboard tool for sequencing. Tends toward smooth, floaty motion.
- Write detailed prose paragraphs. Sora follows spatial descriptions ("on the left third", "in the background") well.
- Use the storyboard feature for a sequence: one card per shot, each card containing the full skeleton prompt, timed to the shot list's durations. Keep character text identical across cards.
- Explicitly restrain movement: "the camera is locked off on a tripod" or "a very slow dolly in"; Sora adds drift otherwise.
- Say "realistic motion speed, no slow motion."
Kill list: `no text, no captions, no watermark, no slow motion, no morphing, no camera shake, no cuts, no additional characters`.

## Seedance (ByteDance)

Strengths: multi-shot native generation, strong adherence to shot-size vocabulary, dialogue lip sync. Because it can generate multiple shots in one clip, it is the one engine where a sequence prompt is valid, but only if you write the cuts explicitly.
- For single shots, use the standard skeleton.
- For a native multi-shot clip, write each shot as a numbered paragraph with its own SIZE/angle/move header and an explicit "cut to:" between them; keep the Continuity Bible at the top once, then reference it ("same Maya, same lamp key frame-right").
- Responds to "medium close-up", "over-the-shoulder", "low angle", "handheld", "dolly in", "rack focus".
Kill list: `no subtitles, no text, no watermark, no scene change unless written, no additional people, consistent character appearance`.

## Luma (Dream Machine / Ray)

Strengths: smooth camera moves, keyframe (start and end image) control, loops.
- Use start and end frames for controlled moves: render or select a start image and an end image, then prompt the motion between them.
- Camera keywords it recognizes: "camera orbit left/right", "camera push in", "camera pull out", "camera pan", "crane up/down", "static". Put the keyword phrase early.
- Keep prompts short; the images do the describing.
Kill list: `no text, no morphing, no extra limbs, steady motion`.

## Higgsfield

Strengths: preset camera moves (dolly, crash zoom, arc, FPV drone, bullet time, etc.) selected from a menu. The prompt describes the scene; the preset is the move.
- Choose the preset that matches the shot list's Move column; do not also describe a conflicting move in the prompt.
- Prompt: subject, action, environment, light. Keep camera language to size and angle since the preset owns the move.
Kill list: `no text, no watermark, no additional people`.

## Image-to-video

The recommended path for continuity. Generate or select a still per shot (same character reference, same lens look, same light), then animate it.
- The still fixes size, angle, lens, and light; the prompt then needs only ACTION, CAMERA (move), and the kill list.
- Generate the stills as a set with one prompt template and one seed or one reference image so they match; describe the bible once per still.
- For OTS pairs and match cuts, render the two stills together as a contact sheet when the image model supports it, then crop.
- Describe the move relative to the still: "starting exactly from this frame, the camera slowly pushes in as she looks up."

## Character consistency

Engines forget faces between generations. Use every available lock:
1. **Verbatim description.** The CHARACTERS block from the bible, identical in every prompt. Ten to twenty words, with two unusual specifics (a chipped front tooth, a red thread bracelet). Unusual details anchor better than generic ones.
2. **Reference images** where the engine supports them (Kling elements, Runway references, Veo ingredients, Sora cameos). Same reference in every shot.
3. **Image-to-video from matched stills** (above).
4. **Same seed** when exposed, with the same character text.
5. **Wardrobe as identity.** A distinctive garment is more stable than a face. Give every character one.
6. **Avoid profile-to-profile flips.** A face seen from the left in one shot and the right in the next gives the engine two chances to be wrong; keep singles on the same side of the axis (which continuity already demands).

## Kill lists

Base list to append to every prompt (adapt per engine above):
```
DO NOT: cut or change shot inside the clip; add text, subtitles,
captions, logos, or watermarks; add people not described; change
the character's clothing, hair, or face; move the light source;
add lens flares; use slow motion; shake the camera; morph objects;
change the time of day.
```
Add scene-specific items (for example "no steam if the cup is cold", "laptop stays closed").

## Remotion, motion graphics, and live plates

When the "camera" is virtual (Remotion, After Effects, a 3D scene) the same language applies and is even more literal: a push-in is a scale and translate on the scene layer, a rack focus is a blur swap between layers, a tilt is a rotation of the camera rig. Write the shot list identically and hand the Move column to the animator or the code as easing curves: slow push-in = ease-in-out scale from 1.00 to 1.08 over the shot. Continuity rules for light and screen direction still hold for composited plates and UI screenshots (the UI's scroll direction and the cursor's travel are screen direction).
