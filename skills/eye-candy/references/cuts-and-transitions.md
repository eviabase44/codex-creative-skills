# Cuts and transitions — the eye candy grammar

A cut is a decision about what the viewer is denied and what they are given next. Eye candy cuts do that job loudly: the join itself carries meaning (a match cut says "these two things are the same thing"), or energy (a whip transition says "keep up"). The failure mode is decoration: a transition that says nothing about the story, repeated until it is wallpaper. Every technique below is listed with the story reason that earns it, how to build it as prompts for a video model, and how to finish it in the edit.

Table of contents: two rules · the join types · building a cut across two AI shots · transition sub-types (Eyecandy's list) · rhythm patterns · the restraint budget.

## Two rules

**1. A cut needs a motive and a match.** Motive: why we leave this shot now (the action completed, a look, a sound, a question). Match: what carries across the join (shape, motion, color, sound, eyeline, screen position). A cut with both is invisible or delicious. A cut with neither is a jump the viewer registers as an error.

**2. Pick one transition grammar per piece.** Music videos that work choose a family (whips, or portals, or match cuts) and repeat it with variation. Mixing every family reads as a template reel. Decide the grammar in the plan, write it down, and give yourself one exception at the climax.

## The join types

### Straight cut on action
The default. End shot A mid-gesture, start shot B inside the same gesture from a new size or angle. The movement hides the cut. Every other technique here is a deliberate departure from this.

### Match Cut (`library/match-cut.md`, 83 GIFs)
Two shots joined by a shared shape, position, color, or movement, across different times or places. It argues equivalence: the bone becomes the satellite; the spinning tire becomes the record. Earn it when the story wants a rhyme (then/now, here/there, small/large). Build: the *end frame* of A and the *start frame* of B must have the matched object in the same screen position, same size, same orientation, and ideally the same direction of motion. In a prompt, write both frames explicitly and describe the object geometrically ("a circle filling the center third"). Reference: Everything Everywhere All at Once, Watchtower of Turkey, Delta – Runways.

### Match motion (`library/match-motion.md`, 43)
The camera's move continues across the cut into a new location: a pan that starts in Istanbul and finishes in Cappadocia. It says "one world, many places" and is the engine of travel montages. Build: same move, same speed, same direction, same lens in both prompts; cut in the middle of the move where motion blur is highest. Reference: Watchtower of Turkey (28 GIFs), Watchtower of China.

### Jump cut (`library/jump-cut.md`, 39)
Same framing, time removed. It exposes the edit and therefore feels nervous, comic, or confessional (vlogs, Godard). Earn it for waiting, for a monologue that jumps ahead, for showing a process without the boring bits. Build: one prompt, one framing; in the edit remove the middle; keep at least 3 jumps or it looks like a mistake. Pairs with Fixed Cam (7).

### Quick Cuts (`library/quick-cuts.md`, 88)
Frenetic sequences of very short shots, often inserts, cut to sound (Edgar Wright's fridge, gear-up, and routine montages). Earn it for a process, a ritual, a comic list. Build: 4 to 8 inserts, each 6 to 12 frames at 24 fps, matched light and palette, each one a hard sound. In AI video generate each insert as its own 2 to 3 s clip and trim to the beat. Pairs with Close-Up (16), Match motion (7).

### Flash Cut (`library/flash-cut.md`, 101)
A burst of stills or micro-shots flashed inside a scene, then back. Memory, trauma, hype, subliminal advertising. Eyecandy carries a photosensitivity warning on this page; you should too. The accessibility threshold (WCAG, Harding test) is three luminance flashes per second: count every hard cut between bright and dark frames, whip transitions and light flashes included, and keep any run above that rate under one second or offer a reduced version. Build: 3 to 5 images, 2 to 4 frames each, often with a white or black frame between; return to the original shot at the same frame you left. Pairs with Shadow Box (11), Fast Motion (10).

### Crash cut / Crash Transition (`library/crash-transition.md`, 6; `library/transition.md` sub-section)
A crash zoom that ends in a cut to a new scene; the zoom supplies the motion blur that hides the join. Shock, comedy, whiplash energy. Build: prompt A ends with "fast crash zoom into [object] until it fills the frame"; prompt B starts on a similar fill (a dark object → dark room; a face → face) and pulls out or holds.

### Freeze Frame (`library/freeze-frame.md`, 23)
Time stops on one frame, usually with a title or narration (Tarantino, Scorsese). Character intros, endings, comic stops. Build: prompt the action; in the edit hold the chosen frame; typography pairs with it 9 times in the library.

### Conveyor (`library/conveyor.md`, 68)
Sets or scenes slide past on one axis like a belt: the old scene leaves frame as the new one enters. Timelines, product lines, before/after. Build in one AI shot: "the whole room slides left out of frame on a track while the next room slides in from the right, camera static". Or build in the edit: two clips with matching horizontal motion, wiped along a moving edge. Pairs with Transitions (20), Set Transition (11), Bullet Time (5).

### Set Transition (`library/set-transition.md`, 45)
The set itself changes form, often practically: walls lift, floors drop, a room folds into a street. Theatre magic; a reveal of context. Build in one shot: "the back wall of the kitchen tilts away like a hinged flat, revealing the desert behind". Reference: A$AP Rocky – Kids Turned Out Fine, Old Spice – Questions.

### Object Portal / Frame Portal (`library/object-portal.md`, 77)
An object in frame becomes a doorway to another scene: the camera pushes into a pupil, a bottle, a phone, a mouth, and comes out somewhere else. Entering a memory, a fantasy, a product's world. Build: A ends with "push in on the [object] until its interior fills the frame, dark"; B starts "emerging from darkness into [new scene], camera pulling back". Zoom pairs 14 times. Reference: A$AP Rocky – A$AP Forever, Nike x End Clothing.

### Whip Transition (Transitions sub-section, 19)
Whip pan out of A, whip pan into B in the same direction. The blur is the join. Energy, comedy, sequence of places. Build: both prompts end/start with "whip pan right, heavy motion blur"; cut in the blur. Whip Pan (`library/whip-pan.md`) pairs with Ultra Wide, which exaggerates the streak.

### Roll Transition (Transitions sub-section, 16)
The camera rolls about the lens axis and the roll carries into a new scene, often upside-down to right-side-up. Dreams, mind flips, falling asleep. Build: "camera rolls 180° clockwise as the frame goes dark" → "camera completes the roll to level, new location". Camera Roll (`library/camera-roll.md`) pairs with Overhead (10).

### Arc Transition (Transitions sub-section, 11)
An orbit continues around a subject and the world behind them has changed when we come back around. Time passage, transformation, "meanwhile". Build: prompt A orbits 0→180° with the subject's back to camera at the cut; prompt B completes 180→360° in the new world.

### Screen Transition (Transitions sub-section, 19)
A screen inside the frame (phone, TV, window) grows to become the frame. Mediated reality, jumping into someone's feed. Build: A "push in on the phone screen showing [B's opening frame] until it fills the frame"; B opens on exactly that frame.

### Seamless Transition (Transitions sub-section, 37)
The generic invisible join: an object wipes the frame (a passing bus, a door, a hand over lens) and the scene behind it has changed. Build: A ends with "a person in black walks across the lens filling the frame"; B starts "the person clears frame revealing the new room". Match the wipe direction and speed.

### Shape Transition (Transitions sub-section, 7)
A graphic shape (circle, letter, hole) masks between scenes. Motion-graphic feel; ads and kinetic typography.

### Wipe Transition (Transitions sub-section, 35)
A visible edge travels across the frame replacing one scene with the next (A$AP Ferg, Kendrick Lamar). Playful, retro. Build in the edit; or in-shot with a physical wipe (a door sliding shut).

### Infinite Transition (Transitions sub-section, 10)
The transition never lands: scene into scene into scene, endlessly, often via infinite zoom or dolly. Trance, satire of consumption, the feeling of scrolling. Build: chain Object Portal prompts where each B is the next A.

### Boomerang (`library/boomerang.md`, 6) and Infinite Loop (`library/infinite.md`, 25)
Loops as punctuation. Boomerang: ~1 s forward then reversed, on a beat. Infinite loop: the last frame matches the first; AI video can be prompted "seamless loop, ends where it starts" and finished in the edit.

### Speed Ramp (`library/speed-ramping.md`, 53) and Stutter (`library/stutter.md`, 3)
Not cuts, but they behave like cuts inside a shot: a ramp puts a hit where a cut would; a stutter repeats frames like a stuck record. Ramp into the cut (fast → slow → cut) to make a cut feel inevitable.

## Building a cut across two AI-generated shots

Engines render one continuous take per prompt (Seedance is the exception). So an eye candy cut is two prompts plus an edit note. Write, for every join:

```
JOIN n→n+1: [type]. MATCH: [what carries: shape/motion/position/color/sound].
A ENDS ON: [exact last frame: subject position, size, motion direction, light].
B OPENS ON: [exact first frame, matching the above].
EDIT: [cut point: "on the blur peak" / "on the frame the object fills 100%" / "on the drum hit"; any dissolve, mask, or speed change done in the editor].
```

Rules that keep joins renderable:
- Put the matched element in the same screen position and size in both prompts, stated in thirds or percentages.
- Match the direction and speed of motion; a whip left cannot join a whip right.
- Generate B first if it is the harder image, then describe A's end frame to match it.
- Image-to-video: render the join frame as a still once, use it as A's end frame and B's start frame.
- Keep light, lens family, and palette identical across the join unless the change is the point (color shift).
- Blur, black, white, or a wiping object hide imperfect matches. Use them when the match is approximate.

## Rhythm patterns

- **Build → hit → release.** Quick cuts or a speed ramp accelerating into one long held shot (slow motion, arc, tableau). Almost every good music video section is this shape.
- **Rhyme every 8.** In a piece with a strong beat, place the signature transition on the same beat of each bar or phrase, so it becomes structure rather than a trick.
- **Escalate the same device.** Whip → whip → whip-roll → whip into black. Portal into a bottle → portal into an eye → portal into the sun. Repetition with growth reads as authorship.
- **Hold after a cut that means something.** A match cut needs 1.5 to 2 s of hold on B for the rhyme to register. Do not cut again immediately.
- **Silence the join at the climax.** The biggest moment usually wants the plainest cut or no cut. Eye candy earlier buys credibility for restraint later.

## The restraint budget

Count techniques, not shots. A 15 s social clip carries one signature technique and one transition grammar. A 30 s ad carries one signature, two supporting, one grammar. A 3 min music video carries a signature per section and a grammar per section, with one crossover moment. Anything over that is a showreel, and showreels do not tell stories.
