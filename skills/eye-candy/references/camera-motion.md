# Camera motion — moves and rigs

How each Eyecandy motion technique reads, when a story earns it, how to write it so a video model renders it, and how it likes to be cut. GIF references live in `library/<slug>.md`; the counts are how many examples the site holds.

Two habits that keep motion dynamic instead of busy:
- **One move per shot, with a start and end frame.** Movement that has a destination feels directed. Movement that drifts feels like a screensaver.
- **Motion has to change something.** Reveal, approach, follow, or leave. If the frame at the end shows the same information as the frame at the start, the move was decoration.

## Push and pull

**Dolly (`dolly-shot`, 131)** — Eyecandy folds steadicam, technocrane and anything that looks like a rail move in here. Push-in: commitment, a thought forming, "look closer". Pull-out: letting go, revealing context, endings. Sub-types: *Steadicam* (floating follow), *Technocrane* (big sweeping arm moves: opening and closing images), *Crash Dolly* (a fast physical rush toward the subject, more violent than a zoom because the perspective changes), *Infinite Dolly* (a push that never arrives; hallways, dreams).
Prompt: `slow dolly in from medium shot to close-up over the full clip, camera on rails, subject centered, lens does not zoom`. For crash: `camera rushes forward at the subject in under a second, stops hard at ECU`.
Cuts: push-ins want to land on a hold or a reaction; pull-outs want to end a scene. Pairs with Central Framing, Tableau, Object Portal.

**Zoom (`zoom-in`, 264)** — the lens changes, the camera does not; perspective stays flat, so it reads as looking rather than moving. Sub-types on the site: *Crash Zoom* (60: shock, comedy, Wright/Tarantino punctuation), *Slow Zoom* (22: dread and interiority, Kubrick; the viewer notices it late), *Super Zoom* (40: impossible range, from planet to pore; often stitched), *Yo-Yo Zoom* (12: in then out, a double take), *Infinite Zoom* (39: a tunnel that never ends; pairs with Infinite Loop 11, Object Portal 14), *Zoom out* (42: reveal of scale or of how small someone is).
Prompt: `crash zoom into her eyes, lens zooms in under half a second, camera fixed, slight overshoot and settle`. `slow zoom in over eight seconds from wide to medium, camera locked off, no movement`.
Cuts: a crash zoom cuts on the settle frame or into a crash cut. A slow zoom should not be interrupted; hold it.

**Dolly Zoom (`dolly-zoom`, 53)** — dolly in while zooming out (or reverse). Subject size holds, background warps. Realization, dread, the floor dropping out (Vertigo, Jaws, Goodfellas). Once per piece. Prompt: `dolly zoom: the camera pushes toward the subject while the lens zooms out, the subject stays the same size while the background stretches away behind them`. Pairs with Epiphany (2) and Close-Up.

**Double Dolly (`double-dolly`, 20)** — Spike Lee's move: subject and camera both ride dollies moving together, so the person glides without walking. Dissociation, being carried by fate, a trance. Eyecandy's page describes it as a dolly zoom plus a dolly; the classic Lee version (Malcolm X, 25th Hour) has no zoom, and some later ones add one. Prompt the glide, and add the zoom only if the beat wants the background to warp too. Prompt: `subject stands still on a moving platform with the camera, both glide forward together, feet do not move, background slides past`. Pairs with First-Person and Snorricam (2 each).

## Around

**Arc (`arc-movement`, 214)** — orbit at constant distance. Hero introduction, product scrutiny, a decision while the world turns. Sub-types: *X-Axis Arc* (99: the usual horizontal orbit), *Y-Axis Arc* (10: the camera swings over the top or under the subject), *Arc spin* (4: fast full revolutions). Prompt: `smooth 180° orbit clockwise around the subject at constant distance and height, subject centered, background sliding behind`. Half arcs reveal; full orbits hypnotize and tire quickly. Pairs with Void (28), Bullet Time (28), FPV Drone (13). The arc-into-transition variant lives in `cuts-and-transitions.md`.

**Bullet Time (`bullet-time`, 48)** — time freezes, camera orbits. The peak instant. Prompt: `time is frozen: the jumping figure hangs in mid-air, water drops suspended, while the camera orbits 120° around her`. AI engines render this best as image-to-video with an explicit "nothing in the scene moves, only the camera".

**Lazy Susan (`lazy-susan`, 73)** — camera at the center of a table pans to each face in turn, as if on a turntable. Ensembles, dinners, a chorus of reactions. Sub-types: *Locked-on Lazy Susan* (the pan keeps each subject locked center), *Stationary camera* (the camera holds and the table rotates). Prompt: `camera at the center of the round table rotates on its own axis at steady speed, passing from face to face`. Pairs with Motion Blur (9), Echo print (6), Speed Ramp (6): the pan is often ramped so it snaps between faces.

**Camera Roll (`camera-roll`, 67)** — rotation about the lens axis, usually 180°. Waking, falling, a flip in state or allegiance. Sub-type *Whip Roll* is the fast version used as a transition. Prompt: `camera rolls 180° about the lens axis over two seconds, the room turns upside down, subject stays centered`. Pairs with Overhead (10): an overhead that rolls is a signature music-video move.

## Alongside and behind

**Tracking (`tracking`, 196)** — following a moving subject. Eyecandy splits it into *Towards camera* (27: character walks at us; introductions, confidence, threat) and *Away from Camera* (46: we follow behind; journey, anticipation, loneliness). Kill Bill, Grand Budapest, French Dispatch are the site's references. Prompt: `camera tracks backward at walking pace, subject walks toward lens keeping constant distance, on the center line`. Pairs with Altered state (22), Ground Level (20), Stop Motion (16).

**Trucking (`trucking`, 104)** — lateral move parallel to the subject or along a row. Surveying a lineup, a wall, a street of windows; car chases. Prompt: `camera trucks right at constant speed parallel to the subject, background parallaxing, subject held on the left third`. Pairs with Void (10), Slow Motion (8), Set Transition (5).

**Pedestal (`pedestal`, 33)** — pure vertical travel, no tilt. Rising from a table to a face, descending into a scene. Prompt: `camera pedestals up from the tabletop to eye level, lens stays level`. Anderson uses it for deadpan reveals.

**Tilt (`tilt`, 62)** — the camera nods. Up: awe, scale, a body reveal. Down: judgment, descent to detail. *Whip Tilt* (4) is the fast vertical punctuation. Prompt: `tilt up from the boots to the face, ending in a medium close-up`.

**Pan (`pan`, 49)** — rotation left or right in place. Survey, hand-off between two subjects. *Yo-Yo pan* (3): pan away and back (Anderson). Prompt: `slow pan left to right across the room, camera fixed in place, ending centered on the door`.

**Whip Pan (`whip-pan`, 52)** — fast pan with blur streaks (Whiplash, La La Land). Punctuation, comedy timing, hiding a cut. *Yo-yo Whip* (5) snaps away and back. Prompt: `whip pan right in a quarter second with heavy horizontal motion blur, landing sharply on the new subject`. Pairs with Ultra Wide (4), which stretches the streaks.

## Rigs and impossible cameras

**FPV Drone (`fpv-drone`, 75)** — first-person flight: dives, threads gaps, flips. Scale plus speed; the "one continuous take through the whole place" reel. Prompt: `FPV drone shot, wide lens, dives from the rooftop, flies through the open window and along the corridor at speed, slight banking`. Pairs with Aerial (17), Arc (13), Pass Through (5).

**Aerial (`aerial`, 44)** — the wide view from above and far. Establishing, ending, isolation. Prompt: `aerial drone shot at 80 m, slow forward drift over the coast road, camera tilted 30° down`.

**Pass Through (`pass-through`, 32)** — camera goes through an object or a person: keyhole, mouth, wall, crowd. Entering a world. Prompt: `the lens passes through the keyhole and continues into the room without a cut`. Pairs with Probe (5), FPV (5), Typography (6: flying through letters).

**Probe (`probe-lens`, 22)** — macro lens on a long tube; travels between small objects at insect scale. Food, mechanisms, product. Prompt: `probe lens macro travelling between the watch gears, wide depth, tiny scale`.

**Bolt Cam (`bolt-cam`, 18)** — a high-speed robot arm that whips from wide to macro in one move. Splashes, hits, product hero shots. Prompt: `high-speed robotic camera move: whips from a wide of the dancer to a macro of the sweat on her lip in one motion, then freezes`.

**Snorricam (`snorricam`, 93)** — body-mounted rig facing the actor; the face is fixed, the world swings (Requiem for a Dream). Panic, intoxication, euphoria. Sub-types: *on front* (24) and *on back* (19). Prompt: `snorricam: camera rigidly mounted to the actor's chest facing his face, his face fixed in center frame while the street lurches behind him`. Pairs with Altered state (14), Thermal (8), Nervousness (6 tagged).

**Fixed Cam (`fixed-camera`, 179)** — the camera is attached to an object, so the object is constant and the world changes (a spinning bottle, a car hood, a guitar). Comedy, product, a prop's journey. Prompt: `camera rigidly mounted to the skateboard, the board never moves in frame while the ground and legs blur past`. Pairs with Fast Motion (12), Jump cut (7).

**Locked-On (`locked-on`, 55)** — post stabilization pins one point (a head, a ball) to frame center while everything else moves (Beats by Dre). Obsession, dance, sport. *Locked-on shadow box* (7) puts the pinned subject in a small centered box. Prompt (engines rarely do this natively; plan the stabilization in post): `subject's head stays exactly at frame center throughout while the body and background move`.

**Handheld (`shaky-cam`, 92)** — immediacy, documentary, panic. A whole-sequence decision. Prompt: `handheld with subtle sway` or `aggressive handheld, frame jitter`. Pairs with Vintage (13), Feedback (10).

**Wandering (`wandering`, 13)** — the camera walks through the space like a visitor. Tours, memory palaces, "meanwhile" passes. Prompt: `camera wanders forward through the apartment at walking pace, gentle sway, no subject`.

**Omnidirectional (`omnidirectional`, 33)** — 360° capture reprojected; *Tiny Planet* (21) curls the horizon into a circle. Playful establishers, music-video interludes. Prompt: `tiny planet projection: the park curls into a sphere with the subject standing on top, sky wrapping around`.

## Choosing a move for a beat

| Beat | Move that carries it |
|---|---|
| Realization | slow push-in; dolly zoom if the realization changes everything |
| Introduction of a character | tracking toward camera; low-angle tilt up; arc |
| Introduction of a place | aerial, FPV dive, or pedestal down into the street |
| Panic / intoxication | snorricam; handheld; whip roll |
| Product hero | arc; probe travel; bolt cam whip; fixed cam on the product |
| Ensemble at a table | lazy susan; overhead |
| Journey | tracking away; trucking past windows; hyperlapse |
| Ending | pull-out; aerial rising; freeze frame |
