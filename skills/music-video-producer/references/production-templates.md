# Shot and timing templates

Use only the fields the task needs. A production clip may contain several internal shots; give those sub-IDs so the edit list is unambiguous.

## Timing table

| Clip / internal shot | Song section / cue | Timeline in / out frames | Used frames | Planned generated length | Selected source in / out | Action payoff | Audio mode | Join / reason |
|---|---|---|---|---|---|---|---|---|

Declare timeline frame rate and master version above the table. Out points are exclusive. Source ranges are measured after generation at the source's own rate. Record retiming separately if explicitly chosen; do not confuse a source frame number with a timeline frame number. Planned ranges remain estimates until media is inspected.

## Prompt architecture

This eleven-part structure is adapted from the archive. Shorten it for simple shots. Lens, light, and performance choices must agree with one another.

```text
SHOT ID / TARGET DURATION / ASPECT RATIO

SCENE CONTEXT
The observable story beat and its place in the sequence.

ACTIVE REFERENCES
Actual attached references and their roles; repeat fixed identity anchors.
Use only reference controls verified for the destination tool.

LOCATION MAP
Foreground, midground, background, fixed landmarks, source of light,
axis of action, and relevant distances.

FIRST FRAME AND SPATIAL BLOCKING
Who is already visible, position and size in frame, body orientation,
eyeline, physical contact, and current prop/wardrobe state.
An empty opening or reveal is valid when the story calls for it.

FORMAT MODE
Continuous take; or explicitly supported internal shots with IDs and cuts.
Specify real-time motion or the intended acquisition/edit speed treatment.

OPTICS
Shot size, lens/perspective character, camera-to-subject distance,
focus target, and visible depth-of-field outcome.

CAMERA
Height, side of the action axis, one motivated move per continuous shot,
start/end framing, and tracking relationship to the subject.

ACTION TIMING
Stimulus, observable response, meaningful action, then readable payoff.
Anchor singing to supplied audio; distinguish planned times from guarantees.

PHYSICS
The important contact, weight transfer, resistance, or material response.
Use a few visible consequences rather than a catalogue of simulation terms.

LIGHTING
Motivated source, world position, direction, softness, exposure intent,
and how it affects face and material. Preserve source position across cuts.

POSITIVE LOCKS / END STATE
Essential population, identity, world, and look facts; final gaze, hands,
props, motion direction, and join composition. Add targeted exclusions only
where they prevent a plausible conflict. Include the planned edit separately.
```

Focal length and aperture are valid when useful. The archive instead uses diagonal field of view, distance, and visible effect. Neither representation guarantees the generated optics. Field of view alone does not determine depth of field or perspective: distance and image magnification matter. Check that a requested full-body composition physically fits the stated field and distance. Brand camera names describe a requested look, not proof of acquisition hardware.

## Join design

Record `outgoing action/frame → cut cue → incoming action/frame → story reason`.
For a match cut name the matched element, screen position, size, and motion.
For a straight cut preserve intelligible geography or establish a deliberate change.
Generate transitions in parts when they require editing; do not promise an unsupported model will execute the cut.
