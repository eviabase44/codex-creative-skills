---
name: camera-language
description: Turn video ideas into cinematic shot lists, storyboards, and ready-to-use shot prompts with explicit camera choices and consistent characters, lighting, screen direction, and continuity. Use for video prompts, scene breakdowns, cinematic direction, and continuity reviews.
---

## Portable installation

This public edition includes this skill's instructions and bundled helpers/references. Resolve sibling skills through the current Codex skill catalog; install them separately when a workflow requires them. Historical approvals and paid-service preferences do not grant a new user permission to spend, publish, or access private accounts. Use the current user's brief, connected tools and authorization. External project libraries and licensed media are included only where explicitly stated; report unavailable dependencies accurately.

## UGC Engine handoff

When this skill is used by UGC Engine, read [its production standard](../ugc-engine/references/ugc-production-standard.md). Enforce varied phone-shot angles (U06), tidy modern imperfect homes (U10), window/practical light only (U11), casting/wardrobe/hardware (U13–U15) and clean eye areas (U05). Include face-plus-device app visibility at 2–3s (U03) and on-camera app input/response (U16). The latest angle direction permits over-shoulder and device close-ups; it supersedes the older all-frontal/all-selfie restriction. Preserve axis, screen direction, hands and light-source continuity. Image Bible is applied as written direction only; attach only actual story-app visuals to generation, following the current production standard. These rules are scoped to UGC Engine; preserve other briefs.


# Camera Language

Take a simple prompt and return shots a director of photography would sign off on: every shot has a stated size, angle, movement, lens, and light, and every cut obeys continuity, so the sequence reads as one film rather than a stack of unrelated clips.

## Using this skill in Codex

Invoke as `$camera-language` or ask for Camera Language. This skill writes shot plans and prompts; it requires no external tools, paid service, other skill, or API key. Use the user's requested format and creative choices when they differ from the defaults below. Resolve reference paths relative to this skill folder.

Writing prompts for a named video model does not imply that its service is connected or authorize generating a video. Treat the engine notes as prompting guidance; check current documentation if the request depends on a model's available settings or API parameters.

## Why this matters

A video model, or a person with a camera, will render exactly the camera decisions it is given and improvise the rest. Improvised decisions are where footage falls apart: the lens changes between shots, the character crosses the line and swaps sides of frame, light comes from a new direction, the second shot is a wide when the moment wanted a close-up. None of that is visible in the prompt "a man walks into a coffee shop and looks sad". All of it is visible in the result.

Camera language fixes this because each term is a compact, unambiguous instruction. "MCU, eye level, slow push-in, 50mm" is four decisions the renderer no longer has to guess. Continuity rules fix the rest: they say which of those decisions must stay the same from shot to shot, and which may change and why.

Every camera decision is also a claim about meaning. Shot size says how close we are to a person's inner life. Angle says who holds power. Movement says where attention is going and how much energy the moment has. Lens says how the world feels around the subject. Choose them for the beat, not for variety.

## Workflow

1. **Read the prompt for beats, not shots.** Extract: who is in it (lock a physical description per character), where it is, the sequence of actions, the emotional arc (where it starts, where it turns, where it lands), the platform and aspect ratio, the target tool, the total duration, and any style references. If a required fact is missing, choose the most cinematic sensible default, state it in one line, and continue. Do not stop to ask unless the answer would change everything (for example, a dialogue scene with no indication who is talking to whom).

2. **Decide the visual grammar once.** Before any shot, write the Continuity Bible (see §Output). Pick one lens family, one movement vocabulary, one light source logic, one palette, one aspect ratio, and the line of action. Repeat the fixed world and identity facts verbatim in each shot prompt's corresponding sections so the renderer sees the same world each time; update changing state per shot. Read `references/lenses-and-focus.md` to pick the lens family for the mood.

3. **Assign one shot per beat.** Follow the size progression logic in `references/shot-sizes.md`: establish the space when it is new, get closer as the emotion tightens, cut to the detail that carries meaning, widen again to release or to end. A beat that changes location or time gets a fresh establishing or wide shot. A beat that is about a decision or a feeling gets a close-up. A beat about an object gets an insert.

4. **Set angle, movement, lens for each shot, with a reason.** Use `references/angles-and-framing.md` and `references/movement.md`. The default is the simplest shot that carries the beat: eye level, static or a single slow move. Add a low angle, a dutch tilt, a whip pan only when the beat earns it. For AI video: one camera move per shot, never two.

5. **Run the continuity pass.** Walk the shot list with `references/continuity.md` open. Check the 180° line, screen direction, eyelines, the 30° rule between consecutive shots of the same subject, match on action across cuts, light direction and time of day, wardrobe and props. Fix by changing the shot, not by adding a caption.

6. **Write the shot prompts.** One fenced block per shot, following the skeleton in §Shot prompt skeleton, phrased for the named tool using `references/engines.md`. If no tool is named, write engine-agnostic prose.

7. **Close with edit notes.** State how each shot cuts to the next (straight cut on action, J-cut, match cut, hold) and name the one or two levers the user could change to get a different feel. Keep this to a few lines.

For a single-shot request, do steps 1, 2 (a three-line bible), 4, and 6. For a review request, skip to step 5 and report each violation as: shot number, rule broken, what the viewer will perceive, the fix.

## Output

Always deliver these three parts in this order. Use the same shot numbering everywhere.

### 1. Continuity Bible

```
CONTINUITY BIBLE
WORLD: [location, time of day, weather, era] — restated in every shot.
IDENTITY: [NAME]: [age, build, hair, skin, face detail, wardrobe garments with colors, a stable hair, clothing or accessory anchor; do not invent facial marks]. Fixed for the whole video. Repeat verbatim in every shot where the face is visible; in inserts and hands-only shots repeat the skin tone, the garment at the wrist, and the anchor if it is in frame.
STATE (tracked per shot, never inside IDENTITY): [where each prop is, what each hand holds, coat open or closed, bag on shoulder or on chair, cup level, screen on or off]. Update it in every shot's CONTINUITY line so the previous shot's end state is the next shot's start state.
LOOK: [aspect ratio]; [lens family, e.g. "35mm and 50mm spherical, T2.8"]; [palette]; [grain/texture]; [contrast]
LIGHT: [motivating source and direction, e.g. "window key from frame-left, soft, warm; cool fill from interior practicals"] — the key stays on the same side all scene.
CAMERA GRAMMAR: [movement vocabulary, e.g. "slow dolly and static only; no handheld; no zooms"]; [height: mostly eye level]
AXIS: line of action runs [between A at frame-left and B at frame-right / along the counter from door (left) to window (right)]. Camera stays on the [door] side. Travel direction: [left→right].
NEVER: [things the sequence does not do: cuts inside a shot, lens flares, slow-motion, text, extra people]
```

### 2. Shot List

A table with these columns: `#`, `Size`, `Angle`, `Move`, `Lens`, `Dur`, `Beat`, `Cut`. Sizes use the standard abbreviations (EWS, WS, FS, MFS, MS, MCU, CU, ECU, INS, OTS, POV; see `references/shot-sizes.md`). `Cut` says how this shot leaves into the next.

### 3. Shot Prompts

One fenced code block per shot so each can be pasted into the tool.

## Shot prompt skeleton

Order matters. Most engines weight early tokens more heavily, so the shot's identity comes first and boilerplate last.

```
SHOT [n] — [SIZE], [angle], [movement]. [duration]s, [aspect ratio].

FRAME: [what is in frame at the start; subject position on the thirds;
headroom; lead room in direction of look or travel; foreground element
if any]. [SUBJECT NAME], [IDENTITY text verbatim; never add prop or
position state here, that belongs in CONTINUITY].

ACTION: [what happens in this shot, one continuous beat; where the
gesture is at the start and at the end so the next shot can match it].

CAMERA: [lens] at [aperture], [height], [single move with start and
end: "static" | "slow push-in from MS to MCU over the shot" | "dolly
right tracking with subject, keeping them on the left third"]. Focus
on [target]; [rack focus if any, with trigger]. Camera does not cut.

LIGHT: [key source and side, quality, color]; [fill]; [any practical
in frame]. Same as the previous shot.

WORLD: [location, time, weather — from the bible].

CONTINUITY: [screen direction of travel]; [eyeline direction]; [which
side of the axis the camera is on]; STATE: [prop and wardrobe state at
the start of this shot, and any change during it, so shot n+1 can
start from where this one ends].

DO NOT: [engine kill list from references/engines.md, plus scene
specifics].
```

Write in present tense, concrete nouns, no adjectives that a camera cannot render ("beautiful", "cinematic", "emotional"). Say what the light does, not that it is moody.

## Decision rules

These are the choices that most often go wrong. Apply them by default and deviate only with a reason you can write down.

**Size.** New place or new time gets a wide before anything closer. A decision, a realization, or a reaction gets a CU. The thing a character looks at or touches, when it matters, gets an insert. Never jump more than two sizes between consecutive shots of the same subject unless the jump is the point (a smash-in to ECU for shock). Do not end a scene on the tightest shot unless the scene is about being trapped; widen to release.

**Angle.** Eye level is neutral and is the default. Low angle grants power or scale; high angle takes it away or isolates. Dutch tilt is unease, and it is spent after one use per sequence. OTS belongs to conversation and to watching someone watch. POV is only for what a character sees, and it must be preceded or followed by a shot of them looking.

**Movement.** Movement needs a motive: the subject moves, attention shifts, or the emotion changes. A push-in intensifies; a pull-out isolates or reveals. Tracking keeps pace with a subject and keeps them on the same third. Handheld is a whole-sequence choice, not a per-shot one. In AI video, one move per shot with a stated start and end frame; two moves in one prompt produce a drifting, undirected camera.

**Lens.** Pick one family for the sequence (for example 35/50/85). Wide lenses stretch space and put the viewer inside it; long lenses compress space, flatten backgrounds, and observe from outside. A close-up on a 24mm and a close-up on an 85mm are different emotional statements; do not mix them on the same face in the same scene.

**Light.** The key stays on the same side of the subject across a scene. If a character turns around, the key is now on their other cheek and that is correct; the source did not move. Time of day is a hard lock inside a scene.

**Identity vs state.** Keep the character's fixed identity and their changing state in separate sentences, always. If "tote on his right shoulder" lives inside the identity text, shot 4 will either repeat it after he has hung the tote on a chair, which is a contradiction the renderer resolves at random, or paraphrase the identity to fix it, which the renderer treats as a new person. Identity is repeated verbatim; state is rewritten per shot from the previous shot's end.

**Continuity.** The first two-shot fixes the line of action. All later singles stay on the same side of it. A character walking left-to-right keeps walking left-to-right until a neutral shot (head-on or tail-away) or a visible camera move across the line gives permission to flip. When A looks frame-right, B looks frame-left. Cut on action: end shot N mid-gesture and start shot N+1 from inside the same gesture.

**Rhythm.** Wide shots need more time to read (3 to 5 s); close-ups read fast (1.5 to 3 s). An insert is short. Give the emotional peak the longest hold.

## Reference files

Read the relevant file when the step calls for it; do not load them all up front.

- `references/shot-sizes.md` — the ten sizes from establishing to insert, what each communicates, when to use it, progression patterns.
- `references/angles-and-framing.md` — camera height and angle, shot population (single, two-shot, OTS, POV), composition rules (thirds, headroom, lead room, depth, balance).
- `references/movement.md` — every camera move, what it means, how to write it so it renders, dolly vs zoom, handheld vs stabilized.
- `references/lenses-and-focus.md` — focal length psychology, depth of field, aperture, rack focus, choosing a lens family.
- `references/continuity.md` — the rules that make cuts invisible: 180°, 30°, screen direction, eyelines, match on action, light and wardrobe continuity, and how to break them on purpose.
- `references/sequence-patterns.md` — ready-made shot progressions for common scene types (arrival, conversation, reveal, product demo, montage, chase, emotional beat, ending) and a full worked example.
- `references/engines.md` — how to phrase prompts for Veo, Kling, Runway, Sora, Seedance, Luma, Higgsfield; image-to-video; character consistency; kill lists.

## Speaking characters

Keep dialogue and performance in the ACTION section: who speaks, the exact supplied words, intended delivery, gaze, gestures, and the start/end performance state. Preserve the CAMERA, LIGHT, and CONTINUITY sections. If the user requests a dedicated performance skill and it is available, combine its performance guidance with this camera plan. No separate performance skill is required.

## Example

Input: "a woman walks into a coffee shop, orders, sits by the window and looks out sadly. for veo, 9:16"

Reasoning in brief: four beats (arrival, order, sitting, looking out). New space, so open wide. Order is transactional, medium. Sitting is the turn toward interior life, tighten. Looking out is the emotional peak, CU, then release on a wide from outside the window so the scene ends where it started in scale but with new meaning. Axis: door frame-left, counter center, window frame-right; travel left→right throughout. Lens family 35/50/85. Key: window light from frame-right, overcast. Camera grammar: static and slow dolly only.

Shot list:

| # | Size | Angle | Move | Lens | Dur | Beat | Cut |
|---|------|-------|------|------|-----|------|-----|
| 1 | WS | eye level | static | 35mm | 4s | She enters frame-left, walks toward counter | cut on her second step |
| 2 | MS | eye level, OTS barista | static | 50mm | 3s | She orders, small nod | cut as she turns right |
| 3 | FS→MS | eye level | slow dolly right, tracking | 35mm | 4s | She carries cup to window table, sits | cut as she sets cup down |
| 4 | CU | eye level, slightly below | slow push-in | 85mm | 4s | She looks out frame-right, eyes settle, one slow blink | hold, then cut |
| 5 | INS | high | static | 85mm | 2s | Cup, steam, her fingers loosen on it | cut |
| 6 | WS | eye level, exterior | static | 35mm | 4s | Through glass, she is small in the window, street reflection | fade |

Then six prompt blocks following the skeleton, each restating WORLD, the IDENTITY text, the frame-right key, and "travel and look are left→right; camera on the door side of the axis." Shot 5, the hand insert, repeats only the skin tone, the coat cuff color, and the ring from IDENTITY. The STATE line moves the tote from shoulder (shots 1 to 3) to stool back (shots 3 to 6) and keeps the cup half full and steaming from shot 2 on.
