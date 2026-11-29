# Camera Movement

Movement is energy and attention. A static frame lets the audience look; a moving frame tells them where to look and how urgently. Every move needs a motive: the subject moves, attention shifts to something new, or the emotional pressure changes. Unmotivated movement reads as a screensaver.

For AI video, one move per shot, with a stated start position and end position. Two moves in one prompt gives a camera that drifts without direction, and most engines will also try to invent a cut.

## Vocabulary

### Static / locked off
No movement. The tripod shot. Calm, observational, confident, formal. Lets performance and composition do the work. Use it more than you think; a static shot after a run of moving ones lands like a held breath.
Write: `static, locked off`.

### Pan
Camera rotates horizontally on its axis; the position does not change. Follows a subject across a space, or reveals what is beside something. Slow pans survey; fast pans (whip pans) are punctuation.
Write: `slow pan left to right, following her from the door to the counter, ending with her centered`.

### Tilt
Camera rotates vertically. Tilt up reveals height (a building, a person standing over the camera); tilt down reveals what is below or descends toward a detail. A tilt up a body is a classic reveal of a character.
Write: `tilt up from her boots to her face, ending in MCU`.

### Push-in (dolly in)
Camera physically moves toward the subject. Intensifies, commits, enters someone's head. Slow push-ins on a face during a realization are the most reliable emotional move in the language.
Write: `slow push-in from MS to MCU over the full shot, centered on her eyes`.

### Pull-out (dolly out)
Camera moves away. Isolates, reveals context, lets go of a character, ends things. A pull-out from a CU to a wide as a scene ends is a farewell.
Write: `slow pull-out from CU to WS, subject stays on the right third as the room opens up`.

### Truck / track / dolly sideways
Camera moves laterally, usually parallel to a moving subject. Keeps pace with a walk; makes a still subject feel surveyed or passed by. Maintain the subject on the same third throughout.
Write: `dolly right tracking with him at walking pace, keeping him on the left third, background parallaxing`.

### Pedestal / boom
Camera moves vertically without tilting. Rising from a table to a face, or descending from a sign to a doorway. Smooth and architectural.
Write: `pedestal up from the tabletop to eye level`.

### Crane / jib
Large vertical and arcing moves. Openings and endings: rising above a crowd, descending from a skyline to a window. Expensive-feeling; use sparingly and never twice in a sequence.
Write: `crane down from above the rooftops to the second-floor window, ending framed on the window at eye level`.

### Arc / orbit
Camera circles the subject. Half arcs (90° to 180°) reveal a second side of a face or a space; full orbits are stylized and quickly tiring. Arcing around a character who is still while the world turns behind them is a moment of decision or vertigo.
Write: `slow 90° arc from her left profile to frontal, keeping her centered, background sliding behind`.

### Tracking / following
Camera follows behind or leads in front of a moving subject. Following from behind is journey and anticipation; leading from in front reads their face as they travel.
Write: `steadicam following two steps behind at shoulder height, she walks toward the window`.

### Handheld
Operator-held; small irregular movement. Immediacy, documentary, anxiety, intimacy. It is a sequence-wide decision: mixing handheld and locked-off shots in one scene reads as an error unless the switch marks a change in state (calm to panic). State the intensity: "subtle handheld sway" vs "aggressive handheld".
Write: `handheld, low-frequency sway, no shake`.

### Steadicam / gimbal
Stabilized, floating movement that can go anywhere. Dreamlike and continuous. Long takes through spaces.
Write: `stabilized float, moving forward at walking pace through the doorway`.

### Zoom
Focal length changes; the camera does not move. Perspective stays fixed, so the image magnifies without the depth relationships changing. Feels like looking through binoculars: surveillance, 70s cinema, comedy (crash zoom). Not interchangeable with a push-in. Slow zooms are eerie; crash zooms are jokes or shocks.
Write: `slow zoom in from MS to CU, camera fixed`.

### Dolly zoom (Vertigo effect)
Dolly in while zooming out (or the reverse). Subject stays the same size; the background stretches or collapses. Realization, dread, the ground shifting. Once per film.
Write: `dolly zoom: push in while zooming out, subject size constant, background stretches away`.

### Whip pan
Very fast pan, image blurs. Transitions, energy, comedy. Use as an edit device: whip pan out of shot N, whip pan into shot N+1 in the same direction.
Write: `whip pan right out of frame at the end of the shot`.

### Rack focus
Not a camera move, but written in the CAMERA line: focus shifts from one plane to another. Redirects attention within a static frame: from the phone in the foreground to the face behind it. Name the trigger.
Write: `rack focus from the cup in the foreground to her face as she looks up`.

### Roll
Camera rotates around the lens axis; horizon spins. Disorientation, falling, dreams. Rare.

### Drone / aerial
Establishing scale from above; travel over landscapes. Keep the move simple (forward, rising, orbiting) and slow.

## Choosing a move

| Beat | Move |
|---|---|
| Arriving, entering, journey | tracking or following; or a static wide the subject walks into |
| Realization, decision, dread | slow push-in on a CU |
| Isolation, ending, letting go | slow pull-out |
| Revealing something beside or behind | pan or arc |
| Revealing height or a face from the body | tilt up |
| Surveying a space or a table | slow pan, high angle, or pedestal |
| Panic, chaos | handheld (sequence-wide) |
| Dream, memory | stabilized float, slow, low |
| Comedy button, shock | crash zoom, whip pan |
| Attention shifting between two things in one frame | rack focus |

When in doubt, static. The beat has to want the move.

## Movement continuity

- **Speed**: if the camera tracks a walking subject at their pace in shot 3, it does not sprint in shot 4 unless they did.
- **Direction**: a camera move that travels left→right across a cut should continue left→right in the next moving shot. Reversing direction across a cut is a visual stutter.
- **Grammar consistency**: pick the movement vocabulary in the Continuity Bible (for example "static and slow dolly only") and stay inside it. The audience learns the rules of the camera in the first three shots; breaking them later is noticed, so do it only to signal a change.
- **One move, start and end**: write where the camera begins and where it ends. "Slow push-in" alone is a direction without a destination; "slow push-in from MS to MCU, ending with the eyes on the upper third" is a shot.
- **Handoffs**: a move can end where the next shot begins in size, which makes the cut invisible (push-in ends at MCU; next shot opens on a CU from a new angle). Use this to build momentum.

## Writing moves for renderers

Present tense, one verb, spatial anchors. Good: "Camera dollies right at walking pace, keeping her on the left third; the counter slides past in the background." Bad: "Dynamic cinematic camera movement following the character." The second sentence contains no instruction.

Give the move the whole shot. Renderers handle "slow push-in over the full 5 seconds" far better than "push in, then hold" (two states) or "push in quickly at the end" (a timing they will misplace).
