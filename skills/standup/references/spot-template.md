# Spot handoff and original worked example

Use only the sections needed by the request. Timings are planned targets until a read or render verifies them. No generator is assumed to support a particular duration, native speech, identity reference, or multi-shot control.

## Handoff template

```text
BRIEF: subject; audience; language; platform; aspect ratio; runtime; tone;
performer; brand facts and CTA if any; generator if known.
COMIC ENGINE: recognizable truth; specific opinion; audience assumption;
reveal; extension/callback; what the performer wants from the room.
SCRIPT: exact spoken words, separate from directions.
TIMING: word count; scratch spoken rate; speech time; nonverbal time;
non-overlapping end/CTA time; total; measured or estimated.
PERFORMANCE: listener positions; stress changes; act-out geography;
mic hand; active holds; starting/ending state.
CONTINUITY BIBLE: world; fixed identity; wardrobe; set geography;
light source position; palette; lens family; camera grammar; per-shot state.
VISUAL THESIS: the single main visual choice and why the joke needs it.
CUT MAP: time; beat; shot size/angle/lens/move; action; next join and cause.
SOUND: original voice; room; audience; music; effects; stems if supported.
CAPTIONS: reveal timing; readable placement; post-production responsibilities.
PROMPTS: self-contained blocks for each generated shot.
QA: language/comprehension; runtime; original wording; cause/reaction;
mic/hand/face/wardrobe continuity; lip sync; audio; CTA if relevant.
```

Prompt skeleton:

```text
SHOT [number] — [size], [angle], [one movement or static].
[duration target], [aspect ratio].
WORLD / IDENTITY: repeat the locked description verbatim.
FRAME: composition, headroom, hands and visible stage details.
DIALOGUE: exact words for this shot.
PERFORMANCE: listener target, behavior in order, stress, and hold after its cause.
CAMERA / LIGHT: intended lens and focus, height, source position and quality.
CONTINUITY: mic/hand/prop/gaze state at start and end; camera geography.
SOUND: voice, room, desired crowd response; music only if intended.
JOIN: A ends / B begins; cut cue; audio bridge; work performed in edit.
EXCLUSIONS: only the few likely failures for this shot.
```

## Original example: “Free time” · 30 seconds

This is a newly written demonstration of the method, not a quote or adaptation of a source routine. A desk-reviewed example does not establish live laugh success.

**Assumptions:** English, 9:16 social spot, fictional woman performer, small club, no brand or product claim. The persona wants credit for being organized while admitting she created her own problem. The engine is useful automation turning free time into social obligation, followed by a self-own.

**Exact dialogue:**

> My calendar found me thirty minutes of free time. Then it invited six people. One of them declined. Honestly, he's the only one who understood the meeting. I accepted. I didn't want to look unavailable during my free time.

**Timing:** 39 spoken words, allocated 19 seconds of speech, 9 seconds of holds, 2 seconds of end card. Implied speech rate: approximately 123 WPM. This is an estimate for rehearsal and edit; adjust wording/holds to the actual read.

| Time | Function and exact line | Observable performance | Sound/picture |
|---|---|---|---|
| 0–5 | Setup: “My calendar found me thirty minutes of free time.” | Address near-center listener with modest pride; free hand opens once | S1 medium-full, static; ordinary room ambience |
| 5–6 | Thinking beat | Glance briefly toward the open hand, reconsider | Stay on performer |
| 6–8 | Punch: “Then it invited six people.” | Hand closes; state the fact with disappointed precision | First laugh may begin after “people” |
| 8–10 | Recognition hold | Let the audience respond; small exhale, no frozen pose | Hold S1; restrained group laugh |
| 10–12 | Tag setup: “One of them declined.” | Find a listener slightly left of center | Cut to S2 MCU before the new line |
| 12–13 | Beat | Small approving nod | No new applause cue |
| 13–17 | Tag: “Honestly, he's the only one who understood the meeting.” | Stress “understood”; defend the absent person's decision | Hold face and mic, allow expression to finish |
| 17–19 | Response hold | One corner of the mouth lifts after the thought | Laugh decays before next important words |
| 19–25 | Self-own/callback: “I accepted. I didn't want to look unavailable during my free time.” | Return to center listener; touch chest once on the admission, then let hand fall | S3 medium, static; protect final “free time” |
| 25–28 | Final hold | Try to maintain dignity; receive the room's response | Largest desired laugh, still proportionate to club |
| 28–30 | No speech | Post-produced title card: “FREE TIME” | L-cut the laugh tail, then natural fade |

The exact distribution of speech within each window needs a spoken read. If the final phrase is rushed, shorten an earlier hold or revise the tag; do not speed up the whole performance.

### Continuity and visual thesis

**World:** small evening comedy club; olive curtain; worn wood stage; amber practical lamp at rear stage-right; nearby audience mostly out of frame. Warm directional stage key from front stage-left, neutral skin color, restrained contrast, tactile fabric and wood. This adapts Image Bible to an indoor stage.

**Fixed identity:** original fictional woman, about 40, medium-brown skin, short dark curls, olive overshirt over an ecru T-shirt, charcoal trousers, small silver ring on left hand. Keep this identity and wardrobe identical across shots.

**State:** black handheld microphone in anatomical right hand, maintained near the mouth; left hand performs the gestures. No mic stand, cable, drink, or stool interaction is needed for this spot.

**Camera:** 50/85mm-equivalent family; face and hands readable; static coverage. Master slightly audience-left of center; closer camera farther audience-left, on the same side of the performer-to-center-listener axis. End on a medium view to release the confession. No orbit or unexplained screen-direction reversal.

**Visual thesis:** the frame holds steady while the performer's confident explanation collapses; two straight cuts mark new thoughts. Restraint budget: one grammar, zero decorative transitions. Caption text arrives with speech and never shows the reveal early.

### Prompt 1 · planned 0–10 seconds

```text
Medium-full, audience eye level, static 50mm-equivalent view. Target 10 seconds, 9:16.
Small evening comedy club; olive curtain; worn wood stage; amber lamp at rear stage-right.
Original fictional woman, about 40, medium-brown skin, short dark curls, olive overshirt
over an ecru T-shirt, charcoal trousers, small silver ring on left hand.
Warm directional stage key from front stage-left; natural skin and tactile clothing.
She holds a black mic near her mouth in her right hand. Her left hand is initially relaxed.
She tells a near-center listener: “My calendar found me thirty minutes of free time.”
She opens her left hand with small pride, considers it, and says with disappointed precision:
“Then it invited six people.” Her left hand closes, then relaxes. She exhales and receives
the audience response without a fixed grin. Keep face and hand legible. Camera does not cut.
Original conversational voice, quiet club ambience, a modest laugh after the reveal, no music.
End with left hand lowered and gaze near center. Do not invent dialogue, text, or a new prop.
```

### Prompt 2 · planned 10–19 seconds

```text
Medium close-up, eye level, static 85mm-equivalent view from audience-left. Target 9 seconds, 9:16.
Small evening comedy club; olive curtain; worn wood stage; amber lamp at rear stage-right.
Original fictional woman, about 40, medium-brown skin, short dark curls, olive overshirt
over an ecru T-shirt, charcoal trousers, small silver ring on left hand.
Warm directional stage key from front stage-left; natural skin and tactile clothing.
Same black mic in right hand near mouth; left hand lowered. Keep mouth and mic visible.
After the prior laugh settles she looks slightly left of center: “One of them declined.”
She gives a small approving nod, then says: “Honestly, he's the only one who understood the meeting.”
Stress “understood.” A small smile develops after the thought; she stays attentive during the laugh.
Camera does not cut. Original conversational voice and the same club ambience, no music.
End with gaze returning toward center and left hand still lowered. Do not invent speech or text.
```

### Prompt 3 · planned 19–28 seconds

```text
Medium shot, eye level, static 50mm-equivalent master angle. Target 9 seconds, 9:16.
Small evening comedy club; olive curtain; worn wood stage; amber lamp at rear stage-right.
Original fictional woman, about 40, medium-brown skin, short dark curls, olive overshirt
over an ecru T-shirt, charcoal trousers, small silver ring on left hand.
Warm directional stage key from front stage-left; natural skin and tactile clothing.
Same black mic in right hand near mouth; left hand starts lowered. Gaze settles on center listener.
She admits: “I accepted. I didn't want to look unavailable during my free time.”
On the admission her left hand touches her chest once, then falls. She tries to retain her dignity
and watches the audience understand the contradiction. Hold through the response; no extra line.
Camera does not cut. Original conversational voice, same room ambience, a proportionate final laugh,
no music. Finish with mic steady and left hand down. No generated captions or changing wardrobe.
```

**Joins and finishing:** S1 ends / S2 begins with the mic steady and left hand down; cut after the first laugh has become intelligible response, before the next line. S2 ends / S3 begins with attention returning to center; cut at the new admission. Keep room sound continuous and match the action states. Create the 28–30 second card in the edit; carry the actual final laugh tail under it. Use current generator limits to choose feasible clip boundaries; these durations are target editorial lengths, not engine guarantees.

**Desk QA:** one premise, two extensions, final callback to free time, all crowd responses follow their triggers, 30-second budget sums correctly, no borrowed source wording or unsupported brand claims. **Still untested:** actual spoken duration, laugh effectiveness, lip sync, render continuity, and final mix.
