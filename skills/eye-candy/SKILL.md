---
name: eye-candy
description: Make video sequences dynamic and story-driven using the full Eyecandy technique library (eyecannndy.com, 136 techniques, 6,400 GIFs), covering camera moves and rigs (dolly zoom, snorricam, FPV, arc), framing and POV (object POV, fourth wall, overhead), cuts and transitions (match cut, match motion, whip and roll transitions, object portal, set transition, crash cut, flash cut), speed (ramps, step-print, bullet time), optics, light and aesthetic worlds. Turns an idea into a visual thesis, a Cut Map (shot, technique, join, reason), prompts for Veo, Kling, Runway, Sora, Seedance, Luma or Higgsfield with matched join frames, edit notes and GIF references. Use whenever a video, reel, ad, music video or shot list should feel more dynamic, punchier or less flat, or needs cool transitions or creative cuts; when asked how to shoot or cut a beat (hook, reveal, drop, realization); when asked what a shot is called or for GIF examples; or to review shot prompts for pacing. Trigger on casual asks (make this pop).
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

## UGC Engine handoff

When this skill is used by UGC Engine, read [its production standard](../ugc-engine/references/ugc-production-standard.md). Enforce snappy optimistic editing with no dead time (U08), relevant music (U07), an exact product cut at 6.000s (U09), a brief human interruption (U12), prompt typing aligned to VO with a designed match cut (U18), and a clean full-screen build (U19). Keep real app actions readable (U04/U16). Use restrained action cuts and matched join frames; do not pad the duration with silence or promise generator-accurate cut timing. Image Bible is applied as written direction only; attach only actual story-app visuals to generation, following the current production standard. These rules are scoped to UGC Engine; preserve other briefs.


# Eye Candy

Turn a video idea into a sequence whose cuts and camera choices carry the story, using Eyecandy's library of 136 named techniques as the vocabulary. Output a visual thesis, a Cut Map, per-shot prompts with matched join frames, edit notes, and GIF references the user can watch.

## Why this skill exists

A dynamic video is not a video with many techniques. It is a video where each technique is a sentence in the story: the dolly zoom is the realization, the match cut is the rhyme, the whip transition is the tempo. Eyecandy (Jacobi's library at eyecannndy.com) gives those sentences names and 6,400 examples, but it does not say when to use them. This skill supplies the when, the how-to-prompt, and the restraint.

Video models render one continuous take per prompt. So most eye candy lives in the join between two prompts, and the join has to be designed: the end frame of shot A and the start frame of shot B written to match. Skip that and the transition is a hope, not a plan.

## Workflow

1. **Read for beats and format.** Extract: the format (social hook, ad, music video section, narrative scene, manifesto, explainer), duration, aspect ratio, target engine, the story beats in order (hook, establish, turn, climax, end), the emotional arc, and any named references. Missing facts get the most cinematic sensible default, stated in one line.

2. **Write the visual thesis.** One sentence: "This piece is [signature technique] because [story reason], joined by [transition grammar], living in [world]." Choose the signature from the beat that matters most, using `references/story-mapping.md` (beats → techniques, feelings → techniques, formats → default grammars). Set the restraint budget from `references/cuts-and-transitions.md`: roughly one signature per 15 s of social, one signature plus two supporting per 30 s ad, one signature and one grammar per music-video section.

3. **Assign a technique to each beat, and a join to each cut.** Open the family file for anything you are not certain of: `camera-motion.md`, `framing-and-pov.md`, `cuts-and-transitions.md`, `time-and-speed.md`, `optics-light-texture.md`, `worlds-and-styles.md`. `technique-index.md` is the one-page map of all 136 with prompt phrases. Escalate a repeated device rather than adding new ones (ladders are in story-mapping). Every row must have a story reason that fits in one clause.

4. **Check render tier.** `references/engines.md` says which techniques a model renders in one shot (Tier A), which are generated in parts and finished in the edit (Tier B), and which need a specialist pipeline (Tier C). Tier B and C items get an explicit EDIT line; never imply the engine will make the cut.

5. **Write the prompts.** One fenced block per shot using the skeleton below. Describe mechanics, not names ("camera pushes in while the lens zooms out, subject stays the same size"), then add the name. Quantify moves. For every join, write A's end frame and B's start frame so the matched element sits in the same screen position, size, and direction of motion. If the camera-language skill is available, build its Continuity Bible first and prepend it; its continuity pass (axis, eyelines, light side, identity vs state) applies to every shot here.

6. **Pull references.** For the signature and each transition, cite two or three GIFs from `references/library/<slug>.md` (title plus URL) so the user can watch the move before rendering. `python3 scripts/lookup.py "<technique>"` prints description, sub-types, pairings and sample GIFs; `--feeling fear`, `--title "Severance"`, `--pairs "whip pan"` search the other way.

7. **Close with edit notes.** Cut points, speed curves, holds, sound cues, and a photosensitivity note if flash cuts or light flashes are used. Name the one lever that would change the feel most.

For a review request ("make these shots more dynamic"), skip to step 3: keep the user's beats, propose a thesis, then rewrite the Cut Map and only the prompts that change, explaining each change as beat → technique → reason. For a lookup ("what is that shot called", "show me examples of X"), answer from the index and library and stop.

## Output

Deliver in this order, same shot numbering throughout.

### 1. Visual thesis
One sentence, plus the restraint budget as a count ("1 signature, 1 grammar, 1 texture").

### 2. Cut Map
| # | Beat | Size / angle | Technique (Eyecandy name) | Dur | Join into next | Story reason |
Each Join names the type from `cuts-and-transitions.md` and the matched element.

### 3. Shot prompts
One fenced block per shot:

```
SHOT [n] — [SIZE], [angle], [move]. [duration]s, [aspect ratio]. TECHNIQUE: [Eyecandy name].

FRAME (start): [subject position in thirds, size, what is in frame, light side].
ACTION: [one continuous beat; where the gesture is at start and end].
CAMERA: [mechanics of the move with numbers: degrees, seconds, ratio, height;
"camera does not cut"].
WORLD / LOOK: [aesthetic world if any; lens family; palette; texture technique
and what triggers it].
FRAME (end): [exact last frame — this is the join frame for shot n+1].
DO NOT: [engine kill list + scene specifics].
```

### 4. Joins
```
JOIN n→n+1: [type]. MATCH: [shape / motion / position / color / sound].
B OPENS ON: [first frame of n+1 matching FRAME (end) of n].
EDIT: [cut point, speed change, mask, overlay, hold; or "in-shot, no edit"].
TIER: A / B / C.
```

### 5. References
Two or three GIFs per signature and per join type: "Title — URL (library/<slug>.md)".

### 6. Edit notes
Rhythm, sound, holds, photosensitivity, the one lever.

## Decision rules

**Story first.** No technique without a beat. If the reason clause is empty, cut the technique. Eyecandy's own description of Split Diopter says it "needs to serve a purpose in the story"; apply that to all 136.

**One grammar.** Pick one transition family per piece or per section (whips, or portals, or match cuts) and repeat it with escalation. Give yourself one exception at the climax. Mixing families reads as a template reel.

**Loud things are singular.** Dolly zoom, dutch angle, camera roll, datamosh, set transition, bullet time: once per piece unless escalation is the design. Spend them at the turn.

**Design the join frames.** A match cut, match motion, whip or portal only works when A's end frame and B's start frame are written to the same position, size, and motion direction. Generate the harder shot first and describe the other to match it, or render the join frame as a still and use it for both (image-to-video).

**Mechanics before names.** Engines follow "the camera orbits 180° at constant distance" more reliably than "arc shot". Say what the camera and subject physically do, quantified; then add the Eyecandy name for the human reader and for Higgsfield presets.

**Contrast makes speed.** Slow motion needs real time around it; a freeze needs motion before it; a ramp needs a beat to land on. A whole clip at one altered speed is a mood, not a story.

**Worlds are chosen once.** Altered state, dreamcore, vintage, void: declare the world in the thesis, restate it in every prompt, and treat any switch as a cut with a portal, morph, or datamosh that the story motivates.

**Face carries feeling; rig carries the body's state; composition carries social feeling.** From the site's own tags: Close-Up dominates every emotion, Snorricam owns nervousness and excitement, Two Shot and Central Framing own awkwardness, Epiphany plus Zoom own surprise. Reach for the frame that matches the layer of feeling.

**Hold after meaning.** A match cut needs 1.5 to 2 s on B for the rhyme to land. The climax usually wants the plainest cut and the longest hold; eye candy earlier buys restraint later.

**Be honest about tiers.** Say which techniques the engine renders and which the editor builds. The deliverable is prompts plus an edit plan, never prompts pretending to be an edit.

**Safety notes travel with the work.** Flash cuts, light flashes and strobing glitch get a photosensitivity warning (Eyecandy prints one on its Flash Cut page) and a reduced alternative.

## Reference files

Read what the step needs; do not load everything.

- `references/technique-index.md` — all 136 techniques and their sub-types by family, with feel, when, and prompt phrase. Start here for a lookup.
- `references/cuts-and-transitions.md` — the join grammar: match cut, match motion, jump, quick, flash, crash, freeze, conveyor, set transition, object portal, the nine transition sub-types, loops, ramps; how to build a cut across two AI shots; rhythm patterns; the restraint budget.
- `references/camera-motion.md` — moves and rigs with mechanics-first prompt phrasing and a beat → move table.
- `references/framing-and-pov.md` — sizes, compositions, heights, POV families (first-person vs object POV vs fourth wall), light-based framing.
- `references/time-and-speed.md` — slow/fast motion, ramps, step-print, echo print, wigglegram, cinemagraph, stop motion.
- `references/optics-light-texture.md` — focus, lenses, light, reflections, sensor looks; texture as state change.
- `references/worlds-and-styles.md` — aesthetic worlds, typography and UI, compositing and VFX, animation styles.
- `references/story-mapping.md` — beats → techniques, Eyecandy's feelings → techniques, formats and default grammars, escalation ladders, the visual thesis.
- `references/engines.md` — render tiers (in-shot vs edit vs specialist), phrasing rules for eye candy, Higgsfield presets. Per-engine syntax is in camera-language's engines file.
- `references/library/INDEX.md` and `references/library/<slug>.md` — every reference GIF per technique (source title, direct GIF URL, sub-section, co-tagged techniques, feeling tags); `feelings.md` groups 397 clips by emotion.
- `scripts/lookup.py` — command-line search of the dataset. `scripts/build_library.py` regenerates the library from `assets/eyecandy_dataset.json`.

## Working with other skills

- **camera-language** owns shot sizes, lenses, continuity (180°, eyelines, light side, identity vs state) and per-engine syntax. Build its Continuity Bible first when the piece has characters and more than three shots; eye candy sits on top as technique choices and joins.
- **ai-video-talking-shots** owns performance when someone speaks to camera; fourth wall, direct address and object POV framing come from here.
- **2d-animation** owns character animation craft; the Animation and Stop Motion library files here supply looks and references.

## Example

Input: "15 second vertical hook for a coffee brand, a woman's chaotic morning until the first sip, for Kling"

Thesis: This piece is Fixed Cam on the coffee cup because the cup is the one constant in her chaos, joined by whip transitions between rooms, living in warm handheld realism; one texture (slow motion at the sip). Budget: 1 signature, 1 grammar, 1 texture.

Cut Map:

| # | Beat | Size / angle | Technique | Dur | Join into next | Story reason |
|---|---|---|---|---|---|---|
| 1 | Hook | ECU, eye level | Crash Zoom into the alarm clock | 1.5s | Whip Transition right (blur) | chaos starts loud |
| 2 | Chaos 1 | MS, camera on cup | Fixed Cam: cup rigid in frame, kitchen lurches | 3s | Whip Transition right | the cup is the anchor |
| 3 | Chaos 2 | MS, camera on cup | Fixed Cam: cup rigid, hallway, keys, dog | 3s | Whip Transition right | escalation, same grammar |
| 4 | Chaos 3 | MS, camera on cup | Fixed Cam: cup rigid, front door, bag, phone | 2.5s | Speed Ramp into slow | build to the hit |
| 5 | Release | CU, slightly low | Slow Motion (4x) the first sip, static | 3.5s | hold, freeze frame | the only calm frame |
| 6 | Tag | Frame held | Freeze Frame + title space upper third | 1.5s | cut to black | logo lands on stillness |

Then six prompt blocks. Shot 2's FRAME (end) reads "cup fills the lower-center third, handle frame-right, kitchen behind blurring into a whip pan right"; shot 3's FRAME (start) reads "cup in the same lower-center position, handle frame-right, hallway resolving out of a whip pan right." Joins 1→2, 2→3, 3→4 are Whip Transition, Tier A in-shot with an EDIT line "cut on the peak blur frame". Join 4→5 is Speed Ramp, Tier B: "generate shot 5 at real time; ramp 1.0 → 0.25 over the first 12 frames in the edit." References: Fixed Cam (The Gentlemen, ScHoolboy Q – Dope Dealer), Whip Pan (Grand Budapest Hotel, H&M – Hotel Hennes), Freeze Frame (The King of Comedy). Edit note: whip direction is always right so the rooms read as one corridor; the sip is the only shot without camera motion.
