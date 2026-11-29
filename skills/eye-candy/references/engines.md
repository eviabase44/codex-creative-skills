# Engines — what renders, what gets edited

Eyecandy techniques split into three tiers for AI video. Knowing the tier before writing saves a generation budget and tells the user honestly what happens in the editor. Per-engine phrasing (Veo, Kling, Runway, Sora, Seedance, Luma, Higgsfield) is in the camera-language skill's `references/engines.md`; this file only adds what eye candy needs.

## Tier A — prompt it in one shot (engines render these reliably)

Camera moves and rigs: dolly, push/pull, zoom (crash, slow), dolly zoom (state the mechanics), arc/orbit, tracking toward/away, trucking, pedestal, tilt, pan, whip pan (as an in-shot move), FPV drone, aerial, handheld, snorricam (describe the fixed face), fixed cam (describe the fixed object), wandering, camera roll.
Framing and POV: every size and angle, overhead, ground level, worms-eye, dutch, first-person, object POV, fourth-wall aside and direct, voyeur, tableau, central framing, silhouette, spotlight, void, shadow box (describe the empty field).
Optics and light: shallow focus, rack focus (name the trigger), fisheye, ultra wide, tilt shift, haze, halation, hard light, color shift (state the before, the trigger, the after), reflections, underwater, thermal, night vision, x-ray (as a look).
Worlds: every aesthetic (altered state, dreamcore, weirdcore, magical realism, dystopian, maximalism, vintage, video game, pixel art, generative), levitation, falling, scale shift, duplication (state count and sameness), morphing, transformation, stop motion look, animation styles, diorama, cinemagraph (state what moves and what is frozen).
In-shot transitions: object portal, pass through, set transition, conveyor, seamless wipe by a passing object, whip out of frame, roll into black, screen transition (push into a screen).

Write these with a start frame and an end frame. Tier A techniques fail when the prompt names the technique without describing what the camera and subject physically do.

## Tier B — generate the parts, finish in the edit

Match cut, match motion, match split, split screen, screen in screen (composited), jump cut, quick cuts, flash cut, crash cut, freeze frame, speed ramp, stutter, boomerang, infinite loop, wigglegram, step-print, echo print, motion blur (as post), datamosh, feedback/glitch, masking, collage, mixed media, double exposure, typography, floating UI, gesture (the UI half), ratio switch, vignette, light flash (as post), locked-on stabilization, lazy susan (often stitched), time slice, bullet time (if the engine drifts, use image-to-video from a still).

For each Tier B technique the deliverable has two halves: the shot prompts (Tier A language) and an EDIT line saying exactly what the editor does (cut point, speed curve, mask, overlay, hold length). Never imply the engine will produce the cut.

## Tier C — describe, but plan for a specialist tool

Photogrammetry / NeRF fly-throughs, slit-scan, kaleidoscope, zoetrope, architexture (moving murals on a real wall), projections on real bodies, omnidirectional / tiny planet, probe-lens macro at true scale, bolt cam speed. Engines can imitate the look; note in the plan that the reference look comes from a specific pipeline and offer the nearest Tier A substitute (arc for photogrammetry, fisheye for tiny planet, slow zoom for bolt cam).

## Phrasing rules that matter for eye candy specifically

- **Name the mechanics, then the effect.** "The camera pushes in while the lens zooms out so the subject stays the same size and the background stretches" beats "dolly zoom" alone on every engine. Add the name after the mechanics; some engines know it.
- **Fixed things need the word "rigidly".** Fixed cam, snorricam, locked-on: "rigidly mounted", "never moves in frame", "stays pinned to center".
- **State what does not move.** Bullet time, cinemagraph, freeze frame: engines animate everything unless told otherwise.
- **Quantify.** Orbit degrees, zoom duration, slow-motion ratio, number of clones, cant angle, fps of stop motion, height off the ground.
- **One world per prompt.** If the shot changes world (portal into a trip), describe the boundary: "at the moment the lens passes the pupil the color saturates and the walls begin to ripple".
- **Engines misspell.** Do not prompt in-world text; leave flat space for typography and add it in the edit. Exception: a single large word in a known font on a known surface, and even then expect retries.
- **Photosensitivity.** Flash cuts, light flashes, strobing datamosh, and rapid whip transitions between bright and dark frames: the threshold is three luminance flashes per second. Count the flashes in each run of fast cuts, state the rate in the edit notes, add the warning to the deliverable, and offer a reduced version. Do not describe a rate above 3 Hz as safe.
- **Respect the engine's length.** The skeleton runs long. Kling and Luma ignore the tail of a 200-word prompt, so for those engines fold FRAME, ACTION and CAMERA into one 80 to 150 word paragraph, move DO NOT into the negative field, and keep the Eyecandy name and the join frame. Count the words before claiming a prompt is within range.
- **Seedance multi-shot.** The one engine where a Tier B cut can be written in one prompt: number the shots, write "cut to:" between them, describe the match explicitly. Still keep the EDIT line as a fallback.
- **Image-to-video for joins.** Render the join frame once as a still (the matched object in position), use it as the end of A and the start of B. This is the most reliable way to get a match cut from any engine.

## Higgsfield presets

Higgsfield's preset menu maps almost one-to-one onto this library (crash zoom, dolly zoom, arc, FPV, bullet time, snorricam, whip pan, 360 orbit, super dolly, fisheye, and more). When the target is Higgsfield, pick the preset by Eyecandy name, keep the prompt to subject, action, environment, light, and do not fight the preset with a second move.
