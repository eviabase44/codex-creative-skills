# Read the frame, then propose the shot

## Evidence labels

| Label | Supports | Does not establish |
|---|---|---|
| Observed | Visible placement, apparent contrast, visible light sources, focus hierarchy, palette, occlusion | Actual camera settings, unseen rigs, intent, earlier/later movement |
| Documented | Film credits or technical facts stated by a cited source | That every shot used the same lens/setup |
| Inferred | A plausible interpretation, explicitly qualified, with visual evidence | A verified production fact |
| Proposed | A new decision for this user's scene | A claim about how the reference was made |

An image filename is a locator, not a timecode. Gallery order is not proof of consecutive shots. A featured thumbnail may have a different crop from the full image. Identify what was actually inspected. Exact lens, aperture, film stock, sensor, exposure, LUT, fixture, and camera move need documentation or must be proposed/unknown.

## Frame reading grid

Read from the largest relationship to the smallest detail. Record only dimensions that affect the task.

| Dimension | Observe | Translate into an actionable choice |
|---|---|---|
| Frame and balance | Aspect shape, subject centroid and size, horizon, headroom, empty area, visual weight | Position and scale people/objects; specify which empty area remains and why |
| Social geometry | Distance between people, overlap, shared/separate planes, thresholds and barriers, gaze targets | Stage the relationship; let a changed gap or shared plane mark the emotional turn |
| Depth | Foreground occlusion, middle-ground action, background structure, convergence, relative scale | Camera position and actor distances first; proposed lens/field of view second |
| Focus | Which meaningful planes are legible, blur distribution, reflective surfaces | Pick a focus target and reason; a rack needs an action trigger and is a new temporal decision |
| Light | Brightness hierarchy, visible practicals, shadow edges, illuminated surfaces, highlight placement | Motivating source, world position, soft/hard quality, falloff, fill control and separation |
| Color | Dominant field, accent location, warm/cool relationships, skin separation | Assign color roles to set, wardrobe, object and light; preserve neutrals and readable skin |
| Shape and repetition | Doorframes, grids, diagonals, circles, silhouette, repeated objects | Choose the set/camera relation that creates the geometry; do not expect grading to make it |
| Texture | Skin, cloth, wood, glass, visible diffusion or grain-like structure | Material choices and restrained finish; distinguish actual texture from compression artifacts |
| Performance | Gaze, body orientation, gesture phase, object contact, relative posture | Observable behavior scaled to framing; its cause and timing come from the new story |

For position, rough fractions or normalized coordinates are useful only when precision matters: subject at x≈0.7, eyes near y≈0.4, foreground occupying the left quarter. Label measurements approximate unless actually measured. Do not overload a prompt with mutually competing coordinates.

## Connect geometry to story

These are hypotheses for the current scene, not universal meanings of camera angles.

| Story need | Candidate mechanism | Check before choosing |
|---|---|---|
| Intimacy | Near viewing distance; shared plane; environmental detail falls away | Does the scene need connection or uncomfortable intrusion? Keep the listener's geography clear. |
| Isolation | Subject small relative to space; separation by a threshold; negative space with purpose | A huge empty area may read as freedom rather than loneliness; use the action/context to decide. |
| Concealed tension | Partial occlusion; mismatched gaze; one subject behind another; compressed apparent depth | Do not obscure the plot action or a required product interaction. |
| Authority or vulnerability | Relative scale; camera height; spatial control; blocked exits | Low/high angle alone is insufficient; consider posture and the environment. |
| Relief | Open a previously blocked sightline; share the frame; widen at the resolution | A wider frame can also intensify abandonment; choose according to the beat. |
| Wonder | Human scale against a larger field; a controlled bright area; reveal hierarchy | Keep the required subject legible; do not reduce wonder to indiscriminate haze. |
| Procedural clarity | Clean silhouette; visible hand/object relation; readable action plane | Style must support instructional timing and accurate object/UI state. |
| Graphic comedy | Deliberate symmetry/repetition disrupted by an action | Timing requires motion evidence or a proposed edit; a still does not prove the joke. |

## Transfer strength

Default to a coherent touch: two or three structural decisions that survive changes of cast, setting, and subject. A stronger treatment can coordinate composition, light, palette, costume/set roles, and depth across the whole sequence. Exact recreation is a separate brief and must preserve the user's requested source geometry; use the applicable Copycat workflow if requested.

Do not equate a named DP with one eternal look. Describe “the shadow-and-face relationship in these Arrival frames,” not “Bradford Young always does X.” Credit the film and its DP(s); note production/costume design when those elements carry the borrowing. Inspect more work before making a broader comparative claim.

## Aspect ratio translation

Record reference ratio and target ratio separately. Test the entire action envelope, not only the opening still. For vertical delivery, preserve relational geometry through foreground/background staging, subject distance, camera height, or separate coverage as needed. Mark these as adaptations. Letterbox only when consistent with the destination. Safe text areas are layout constraints, not a reason to push a face into an arbitrary corner.

## Compact reference record

```text
ID / film / credited DP(s):
Gallery URL / direct image URL or frame filename:
Inspected on / reference shape / inspection limits:
Observed: frame structure; depth; light; palette; meaningful gesture.
Documented: credits and any verified technical facts with links.
Inferred: interpretation and confidence; alternative reading if relevant.
Proposed transfer: two or three choices and the story beat they serve.
Do not transfer: unrelated subject, costume, era, brand, or unsuitable geometry.
Unknown: camera settings, motion, sequence timing, or source provenance gaps.
```
