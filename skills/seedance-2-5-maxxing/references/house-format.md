> UGC Engine exception (29 October 2026): read `ugc-engine/references/ugc-production-standard.md`. U01–U08 supersede conflicting historical defaults here, especially facial marks, dark screens, face-free openings, off-lens gaze and no-music outputs.

# The house format: a Seedance 2.5 description

The template is the project owner’s `superagent-30s-v6-DEAN.txt` (Sep 15 2026, approved: "minor issues", all 10 shots and 10 lines landed). Copies of it and of "The Route" (Sep 29, 12 shots, ensemble, dog hero) sit in `../assets/templates/`. Read one before writing; match its register, which is a film treatment written for a crew, not a keyword list.

Plain text only. No markdown, no bullets, no bold, no tables, no headings with `#`. The model has rendered pasted markdown labels on screen.

## Section order and rules

### Header (one paragraph)

Duration, aspect, frame rate, shot count, cut style, opening rule, language.

> A 30-second film cut fast, 16:9 widescreen, 24fps. 10 shots in 30 seconds. Most shots are 2 to 3 seconds long. Every cut is hard and on action. No dissolves, no fades, no slow motion. The film starts on the first shot with no title card and no fade from black. All spoken audio is in English.

"All spoken audio is in English" is mandatory: a whole inner voice came back in Mandarin once. "No title card" is mandatory when any image input is attached: the logo lands as a 1.25 s opening card otherwise.

### THE STORY (one paragraph)

The whole film in four to six sentences, present tense, ending with the pace or feeling it should have ("The pace is the point. It should feel like a morning that suddenly got shorter."). This is the paragraph that keeps a 10-shot generation coherent; the model reads it as the arc.

### WHAT IS IN FRAME (one paragraph)

The positive statement of the world's surfaces: only the rooms and people, nothing drawn or overlaid, no writing on any garment or wall, phone screens dark and switched off, phones real-sized and held or lying on a surface. Written as facts about the world, not prohibitions, with two or three short negatives at most. Write this block even for a single plate: it is what stops the invented graphics and the Apple logo on the lid.

If a white screen is needed for a composite: "every phone screen in this film is a plain blank white rectangle, with no icon, symbol, checkmark, text or interface on it" in its own block, naming the things it has drawn before (checkmark, tick, icon, symbol, interface).

### THE VOICES (short list in prose)

Who speaks, what they sound like, where the voice comes from, which shots they are heard in. Lips in sync only for the people in frame whose mouths are visible. The Superagent, when it speaks, is "a calm, even, unhurried adult female voice that comes out of a phone. Warm but neutral. Never bright, never salesy, never robotic. It says what it is doing, briefly, and never sounds pleased with itself." It states; it does not ask (Q and A exchanges garbled).

### THE PEOPLE (one paragraph per person)

NAME in capitals, then age, ethnicity and skin tone written positively, build, hair stated as visible, a stable hair, wardrobe or accessory detail (a watch strap or ordinary glasses); do not invent facial marks, wardrobe with colors, and the sentence "wears this same X in every one of the N shots". Secondary people get two lines and "looks nothing like [hero]". Say which shots each person appears in. Casting that held: "Black man, deep brown skin" with "no change of skin tone" in DO NOT; "East Asian woman, light warm skin, straight black bob" with "no change to her ethnicity".

Use the character bible for look and attitude (composed, has it handled, never tired or sad); write the identity text per film. For Barrie use the locked look verbatim.

### THE LOOK, IDENTICAL IN ALL N SHOTS (one paragraph)

Film stock and grain, color, camera support and sway, lens, height, light source and side, then the anti-slop sentence pair and the camera-move lock:

> 35mm color negative film, fine 500-speed grain, soft halation on daylight, slightly lifted blacks, muted natural color. Handheld on the shoulder, 2 to 3mm of sway, eye level, one 35mm lens. Competent documentary, not beautiful. Skin unretouched. Hard daylight, always from frame-left, in every shot including the cutaways. No push-in, no dolly, no zoom, no crane, no rack focus. Nobody ever looks at the lens.

For the "cinematic realism" register the project owner asked for on the Hollow Oak film: motivated practicals named by position, 50mm at T2.8 with natural falloff, feature-style controlled handheld. Halation only on highlights (a "red-orange halation" line lit the whole room red). Image-bible palette words belong here: warm wood, muted olive, faded blue, credible skin. Never: tripod (it rendered a tripod in the room; say "locked off"), rim light, three-point, haze, sunbeams, god rays, lens flare, bokeh, shallow depth of field as a mood, rain lit by streetlights, candles, fireplaces, golden hour.

### THE N SHOTS

One numbered block per shot:

```
4. 0:07 to 0:13. MEDIUM of Dean in the olive-green work shirt, head uncovered and hair visible, phone up at his chest, thumb held on it, talking into it fast, eyes down.
DEAN: "I need a hand on the back wall before nine and this drywall gone. And push my dentist from eleven to three."
```

Rules for the block:

- Number, then the timecode `M:SS to M:SS`, contiguous from 0:00 to the stated duration. Timecodes in this form held on every house-format take; "about 5 seconds" never did.
- Size word in capitals (CU, MEDIUM, WIDE, INSERT, two-shot) then angle, then move if any. Camera-language sizes; eye-candy mechanics for any technique, named by what the camera and subject physically do.
- Hero identity restated in every shot where the face is visible (hair, accessory, garment), as a clause, not a paraphrase.
- STATE carried: where the phone is, what the hand holds, what has been added to the bag, who is in the room.
- One continuous beat per shot. Where the gesture starts and ends so the next shot can match it.
- The payoff shot carries the physical proof in frame (the phone in the hand for the button line, the donut clearly visible, the uniform on the hanger).
- Dialogue under the shot as `NAME, delivery note: "line"`. Lines said once, no overlaps, a reply never lands before its question. Keep a visitor line under about 20 words. Say "both beats must be heard in full" when two speeches share a shot.
- Count the people. A group of four drops to three unless the prompt counts them and seats them.
- Inserts: hands repeat skin tone and cuff color only. Tools held close enough that printed scale markings are out of frame.
- Performance beats as timed clauses inside the text ("stops moving", "one short laugh through his nose, his mouth tightens, eyes shine, no tears"), from the acting table.

### DELIVERY (one paragraph)

Register per speaker, one notch under the text: dry, quiet, fast; half asleep; brisk and friendly; neutral. Then the universal lines: every line clearly audible, each said once, no two lines overlap. For a talking shot, fold in the talking-shots method: stress on the qualifier not the payoff word, no rising inflection, no end smile, eyeline off lens unless the format is to-lens.

### SOUND (one paragraph)

Only the rooms, the work and the voices, listed concretely (a phone buzzing on wood, a compressor, a van cab, dryers, nails on wooden stairs). "No music" unless the piece is music-led; Seedance invents a score otherwise, and the edit adds the real track. "Cuts are hard on picture and sound together."

### DO NOT (one paragraph)

Few, specific, and mostly about behavior and continuity, not props:

- edit grammar (dissolve, fade, wipe, slow motion, freeze, holding a shot longer than written, collapsing into fewer long shots)
- dialogue (repeat a line, reply before the question)
- overlays and writing (draw anything on the picture; writing or marks on garments, vehicles, walls; invent a business name)
- continuity locks stated positively inside the negative ("Dean's head stays uncovered and his hair visible in all 10 shots")
- casting (do not let X resemble Y; do not change face, hair, skin, ethnicity or clothes between shots)
- performance (look into the lens, smile while speaking, rising commercial inflection)
- camera (push-in, dolly, zoom, crane, rack focus; three-point or rim lighting; symmetrical centered framing; clean studio audio)

Two or three world negatives at the very end ("No music. No night, no rain, no lens flare."). More than that and the list starts rendering its nouns.

## Word budgets

| Piece | Prompt words | Spoken words | Shots |
|---|---|---|---|
| 10 s plate, 1 to 2 shots | 350 to 700 | 0 to 15 | 1 to 3 |
| 15 s, 3 shots (It Just Worked v3, Meta day) | 700 to 1,100 | 15 to 25 | 3 |
| 15 s Barrie | 600 to 900 | under 25 | 4 beats |
| 30 s fast cut (Dean) | 1,300 to 1,700 | 55 to 85 | 10 to 12 |
| 30 s ensemble (The Route) | 900 to 1,200 | 40 to 55 | 12 |

Every row is also subject to the 4,500-character cap below, which in practice holds a 30 s prompt to about 750 to 800 words.

Above about 2.8 spoken words per second the read rushes and the final beat falls off the end.

**Hard cap: 4,500 characters for the whole pasteable description, every film, every duration (the project owner, Oct 7 2026: "never write seedance2.5 detailed descriptions over 4500 characters").** The linter fails above it. A 30 s film at 4,500 characters is roughly 750 to 800 words, so the budgets above are ceilings only when they fit under the cap; the cap wins. The Route exemplar (4,470 characters, 12 shots) is the length model. The Dean exemplar is over the cap and is kept for its register and section order, not its length. To fit: one clause of identity per face shot, not a sentence; IN FRAME as one paragraph; secondary people in one line each; DO NOT as behaviors and locks only; cut adjectives before cutting timecodes or dialogue.

## The prose-brief fallback

On the Weave "Linkedin mid-funnel videos" tool (Sep 14 2026) a ~300-word prose brief beat shot lists: no burned captions, no printed timecodes, better performances. That tool prints digit shot headers as labels and burns quoted per-shot VO as captions. If a tool shows those bugs, keep the house format's content but: write durations in words, state narration once as "heard and never shown", and drop the per-shot numbering. On direct Seedance 2.5 runs (weave_run_model, Higgsfield, the app) the full timecoded format is the standard and the timecodes hold.

## Splitting a film

When a single 30 s run collapses the last beats: split at a named second between two beats, keep the header, THE PEOPLE and THE LOOK identical in both halves, retime part B from 0:00, and name a FRAME that is locked identical in both parts so the join is invisible. the project owner prefers one 30 s run when it holds; the split is the fallback, not the plan.
