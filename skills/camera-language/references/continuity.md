# Continuity

Continuity is the set of agreements that let an audience believe consecutive shots are one continuous event seen from different places. When it holds, cuts are invisible. When it breaks, the audience feels a bump they cannot name and stops believing in the space. For AI video the stakes are higher: each shot is rendered independently, so the only continuity that exists is the continuity written into every prompt.

Table of contents: spatial rules (180°, screen direction, eyelines, 30°) · temporal rules (match on action, time and light) · physical continuity (wardrobe, props, hair, weather) · the consistency block · deliberate violations · a review checklist.

## Spatial rules

### The 180° rule (the line of action)
Draw an imaginary line through the scene's main relationship: between two people talking, along a character's path of travel, between a person and what they look at. Keep the camera on one side of that line for the whole scene. Then A is always frame-left and B always frame-right, a walker always travels the same direction, and a looker always looks the same way.

Cross the line and the characters swap sides between cuts; the audience reads it as them having moved or as the room having flipped.

**How to set it.** The first shot that shows two elements in relation fixes the line (usually the master or the first two-shot). Write in the Continuity Bible: "Axis: A at frame-left, B at frame-right. Camera on the [window] side." Then every single says "camera on the window side of the axis; she faces frame-right."

**Legal ways to cross.**
- Move the camera across the line *inside* a shot (a dolly or arc) so the audience travels with it.
- Cut to a **neutral shot** on the line itself: a subject walking straight at or straight away from camera, or a shot with a single subject looking directly into the lens. After a neutral shot you may resume on either side.
- Insert a cutaway with no directional content (an insert of an object from above) and re-establish the new geography with a wide immediately after.
- Have a character visibly cross to the other side in a wide, which re-draws the line.

### Screen direction
A subject moving left→right keeps moving left→right in every subsequent shot until a neutral shot or a visible re-blocking changes it. This is how the audience knows two shots are the same journey. Entering a room: if she exits shot 1 frame-right, she enters shot 2 frame-left. Reverse it and she appears to have turned around.

For journeys with a map logic (going somewhere then coming back), the return trip runs in the opposite direction. That is the one time a flip is expected.

### Eyeline match
When A looks off frame, the next shot shows what A sees, from roughly where A's eyes are, and the object of the look is on the opposite side from where A looked. A looks frame-right and slightly down; the cup is on the left of frame, seen from slightly above. In conversation: A looks frame-right, B looks frame-left, at matching heights. If both look the same direction they appear to be looking at a third thing.

Eyeline height carries status. Standing A looks down at seated B; the shot of B is from slightly above, and the shot of A is from slightly below, from B's height.

### The 30° rule
Consecutive shots of the same subject need a change of at least 30° in camera angle or a clear change in size (two rungs of the ladder). Less than that and the cut reads as a jump cut: the subject seems to twitch in place. Fix by changing the angle, changing the size, or cutting away to something else in between.

### Geography and re-establishing
After a run of close shots, especially if characters have moved, cut back to a wide so the audience can re-place everyone. Any time a new person or object enters the scene, show where they are in relation to what we already know.

## Temporal rules

### Match on action
Cut in the middle of a movement, with the movement continuing in the next shot. She reaches for the cup in the MS; the INS starts with her hand already in motion and completes the grasp. The action itself hides the cut. To write it: end shot N's ACTION line with the gesture in progress ("her hand is halfway to the cup as the shot ends") and begin shot N+1 from inside it ("her hand closes on the cup"). Overlap the described action by a beat; the edit will trim.

### Time of day and light
Inside a scene, time is frozen. The sun does not move, the shadows do not lengthen, the sky color does not shift. Restate time of day and the key light direction in every shot. If the scene spans time on purpose (a montage, a wait), make the light change visibly and in one direction.

### Light continuity
The key source stays put. If the window is frame-right in the master, every single has the key on the side of the face nearer the window. When a character turns around, the lit side of their face changes: that is correct, because the source has not moved. What must not happen is the window being on the left in one shot and the right in the next.

Practical lights in frame (lamps, screens, neon) keep the same color and state (on or off).

### Sound and rhythm (for edit notes)
- **Straight cut**: image and sound change together. Default.
- **J-cut**: next shot's sound arrives before its image. Pulls the audience forward; good into a new location.
- **L-cut**: current shot's sound continues over the next image. Good out of dialogue onto a reaction.
- **Match cut**: shape or motion in shot N rhymes with shot N+1 (a round cup to a round moon). A transition of meaning.
- **Hold**: let the last frame sit; use before a fade.

## Physical continuity

Anything visible on a person or in a room must be the same in every shot of the scene:
- **Wardrobe**: garment, color, how it is worn (jacket open or closed, sleeves rolled, hood up). Name colors specifically.
- **Hair**: length, part, whether it is tied. Note wind.
- **Props**: what is in which hand; the cup is half full and stays half full; the phone is face-down. Track state changes across shots explicitly ("cup now on the table, left of her hand").
- **Position**: who sits where, which chair, facing which way.
- **Weather and environment**: rain in the wide means wet streets in the CU. Steam from the cup is present in every shot of the cup.
- **Makeup and wounds**: a cut on the left cheek stays on the left cheek. Mirror shots reverse the world; say so.

For AI video, physical continuity is achieved by repeating the locked IDENTITY text verbatim and by carrying a separate STATE line forward shot to shot. Do not paraphrase the identity between shots; the renderer treats a paraphrase as a new person. Do not put state (what is in the hands, where the bag is, whether the coat is buttoned) inside the identity text; the moment state changes you would have to either contradict yourself or paraphrase, and both break continuity. In an insert where the face is out of frame, keep the parts of the identity that are in frame (skin tone, cuff color, ring, watch) so the hand belongs to the same person.

## The consistency block

Every shot prompt should end with a CONTINUITY line restating the four things renderers most often drift on:

```
CONTINUITY: travel/look direction [left→right]; eyeline [frame-right,
slightly down]; camera on the [door] side of the axis; [wardrobe/prop
state]. Same light, same time, same lens family as shot [n-1].
```

Add "Camera does not cut" to every CAMERA line; without it, engines invent edits inside the clip and destroy the shot you planned.

## Deliberate violations

Rules are broken for meaning. Each break should be a decision written in the shot list:
- **Crossing the line** to signal that a relationship has flipped or that a character is disoriented.
- **Jump cuts** (breaking the 30° rule on purpose) for elapsed time, anxiety, or comedy: repeated jump cuts of someone waiting.
- **Short-siding** (no look room) to make a character feel hemmed in or to point at something unseen behind them.
- **Reversing screen direction** to mark a return journey or a reversal of fortune.
- **Lighting shift inside a scene** to mark a change of state (a door opens, a lamp comes on).

Write the violation and its purpose in the `Cut` column so the reader knows it is deliberate.

## Review checklist

Use this when auditing a set of shots. For each consecutive pair, ask:

1. Are both shots on the same side of the line of action? (Where is A, where is B, which way does the walker walk?)
2. Does the look direction in shot N land on the correct side of frame in shot N+1?
3. Is the angle or size change between shots of the same subject at least 30° or two rungs?
4. Does the action continue across the cut, or does it repeat or skip?
5. Is the key light on the same side of the room? Same time of day, same weather?
6. Same lens family, same depth of field for the same size, same bokeh character?
7. Same wardrobe, hair, props, and prop state? Same character description text?
8. Does the movement vocabulary match the bible (no sudden handheld, no zoom in a dolly-only scene)?
9. Are the heights consistent for the two characters' singles?
10. Is there a re-establishing shot after the characters moved?

Report each failure as: shot pair, rule, what the viewer will perceive, the fix. Prefer fixes that change one shot rather than re-planning the sequence.
