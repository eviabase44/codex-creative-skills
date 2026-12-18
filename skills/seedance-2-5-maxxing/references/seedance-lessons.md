> UGC Engine exception (29 October 2026): read `ugc-engine/references/ugc-production-standard.md`. U01–U08 supersede conflicting historical defaults here, especially facial marks, dark screens, face-free openings, off-lens gaze and no-music outputs.

# Seedance 2.5 lessons


## Timing and structure

- Prose durations ("about 5 seconds") are ignored. A 3-shot 10 s prose clip returns in roughly equal thirds whatever lengths are written (4 takes measured). Timecodes in the house format (`0:05 to 0:10`) held on every house-format take (cuts at 4.96/9.71, 4.92/9.83).
- The POV or device shot gets the least time unless it is explicitly the longest, and even then make its length in the edit if the single run resists.
- One 30 s generation will render 6 coherent shots with casting and light holding, but it spreads its budget evenly and the last two beats collapse into one generic shot. A 10-shot, 30 s fast cut with three location cutaways rendered in full (Sep 15 v4 and v6), so the shot count is not the problem; the un-renderable payoff is.
- When a 30 s run collapses, split at a named second and lock a FRAME that is identical in both parts; retime part B from 0:00.
- Over-direction on the Weave LinkedIn tool (ten numbered shots, durations, per-shot casting repeats, long kill lists) made renders stiff and caused label and caption bugs; a ~300-word prose brief fixed it there. On direct Seedance 2.5 runs the full house format is right.

## Payoffs

- The model cannot render a state change as a payoff. "Drywall gone, electrician on the back wall" rendered men carrying boards in; "the finished shop" rendered generic driving. Every before/after payoff failed in every take.
- Make the payoff an arrival or an action: the person we watched answer the phone walks in the door in the same wardrobe; the hero takes a bite of the donut; the dog's tail thumps twice.
- Put the physical proof in frame for the button line (the phone in the hand; a line landed on "a man grinning at nothing" without it).
- A rewind, a reverse, a split-screen's cut, a match cut: edit conventions. Seedance cannot perform a rewind (failed three times, invented a board member shouting). Write the Tier B edit and give the model a plate that the edit can use.

## Casting and identity

- Casting drifts when a second described character is added; put the hero's identity first, repeat it in every shot where the face is visible, keep the second person minimal and "looks nothing like [hero]".
- Negated wardrobe backfires: "no hat, cap, beanie or hard hat" produced a beanie in two consecutive renders. State it positively ("his head is uncovered in all 10 shots and his short grey-brown hair is clearly visible") and repeat inside the shots.
- Skin tone and ethnicity hold when written positively and locked in DO NOT ("Black man, deep brown skin" + "no change of skin tone"; "East Asian woman, light warm skin, straight black bob" + "no change to her ethnicity").
- Age drifts young over a 30 s single shot (Marisol lost about 25 years). Restate age markers in later shots.
- A character-bible photo as `reference_1` held casting across 3 shots. A chore-jacket photo read as fashion, so set the reference to the face and write the wardrobe in text.
- Gender flipped on a one-person epilogue ("Ruth" rendered as a man); repeat "the woman" in the shot text and lock it.
- Groups: four people drop to three unless the prompt counts them and names who sits where.
- A dog's identity is as fragile as a face; name the one physical mark (folded right ear) and reject any take where it flips.

## Text, screens, logos, graphics

- Seedance renders on-screen text with typos, every time. UI copy, supers, captions, lockups and end cards are composites. Native text is test-only.
- A lit phone screen renders garbled SMS text; a steep angle is not enough. Screens stay dark and switched off; the message is carried by the buzz and the voice.
- A large blank white phone screen invites a graphic (a green checkmark despite a kill list). Give the blank screen its own block naming checkmark, tick, icon, symbol, interface.
- A laptop left undescribed renders with the Apple logo on the lid. Write "bare brushed grey metal lid, no print".
- If the prompt mentions supers, notification cards or a wordmark, the model draws them, garbled ("Ochias", "Flour depto", "BaceCode."). If a markdown script or notes doc is pasted, its labels render on screen (four separate leaks).
- A wired logo image lands as a 1.25 s opening title card or on clothing; "starts directly on the office, no title card" and "plain polo, no print" fix it, or hold the first real frame over the card in ffmpeg. The Weave tools' logo slot ships pre-loaded; the operator must clear it.
- Signage garbles ("Turnes & Beirs", "BONTIELS"); keep signs out of focus or out of frame, or inpaint and re-letter in the edit (`sign_replace.py`, `facade_fix.py` in the superagent10s pipeline).
- Tools held close enough that printed scale markings are out of frame, or the numbers garble.
- A small print on a t-shirt or a bill face up will carry garbled printing; say "plain" and "face down".
- Shot headers with digits ("SHOT 2, 3 to 6 s") were printed top-left as labels on the Weave LinkedIn tool; quoted per-shot VO was burned in as captions there. Write durations in words on that tool.

## Negation

- A negated noun is still a prompt token. "Invisible microphone", "imaginary cowboy hat" rendered the prop (cowboy hat four times). "No radio, no speaker, no headphones" invites them and risks the copyright filter. Describe the empty hand, the quiet room.
- Keep DO NOT to behaviors and continuity locks plus two or three world negatives. Long kill lists of nouns render their nouns.

## Dialogue and audio

- The second character's opening line drops (first second measured −42 dB RMS; dropped in 4 of 13 first plates). Fix: "The very first sound of the film, from frame 1, is X already talking", stated in THE VOICES and again in the shot.
- An unseen speaker's line gets lip-synced by whoever is in frame. Put the speaker in frame with the mouth visible and say "only the host says it, everyone else silent".
- "Close to the camera and therefore close to the microphone" made an off-camera opening line intelligible 3 of 3.
- A visitor line over about 20 words pushes the last beat off the end; cap it and say "both beats must be heard in full".
- Q and A exchanges garble (question said twice, reply landed early). The assistant states; it does not ask.
- The whole inner voice can come back in another language (Mandarin). "All spoken audio in this clip is in English" in the header.
- Mispronunciations: "leads in Slack" transcribed as "leaders in Shake" in two independent takes. Keep brand-ish nouns out of spoken lines; put them in composite text.
- "Hush" made the guide whisper; ask for "normal volume, never a whisper" when the scene is quiet.
- Speech density: ~130 words in 30 s rushed and muffled; 55 to 85 words is the working range for a dialogue 30 s; under 25 for a 15 s Barrie.
- Lip sync measured fine on raw plates; when it looks off after compositing, the audio was re-timed without the picture (or vice versa). Re-time both, verify with an onset-vs-cut check.

## Camera words

- "Camera on a tripod" drew a tripod in the room. Say "locked off, no drift".
- "Red-orange halation" lit the room red. Halation only on highlights, or leave it to the grade.
- Pretty set dressing (amber lamps, fireplace, rain lit by a streetlight, halation around every light, golden window light) produced stock tableaux: centered lamp and fireplace, pints in a row, everyone grinning, model-glossy skin, god rays. Lived-in ordinary rooms, flat dusk light, ordinary friends with specific looks.
- "Hold the object in the identical position, size and angle on both sides of the cut" made a phone float in mid-air, oversized and pinned to frame space while the truck moved behind it. The portal is an edit: put the object on a named surface in each world and match at the cut.
- A follow shot from behind into a crowd avoids a room of AI faces.
- Native two-universe split screen in one 30 s pass works (both halves held timing and casting), but it is a hard story to review; the project owner prefers linear.
- Ground-level and dog-height cameras hold when stated as a height in centimeters and repeated as a rule ("on the street the camera is always at dog height, 50cm").

## Performance

- The device must never be touched when UI is composited later: "thumb stays on the edge, never touches the screen". A tap on UI that does not exist reads as a fake ad.
- A "Superagent!" rally cry was too over the top; a warm aside with a grin and a small head shake landed ("Superagents, man. Gotta love 'em.").
- Heroes are composed and capable, never weak or sad ("they have their shit together"); dry half-smile, eyes drift off lens working out the fix, decisive nod back.
- A finger count started on the middle finger until the count was described explicitly (index alone, V, three, four spread).

## Reference images and multi-angle sheets

- Attaching 12 turnaround sheets and naming every character and space by sheet name in brackets kept an ensemble consistent across three runs.
- The reference sets the face; wardrobe in text wins over wardrobe in the photo.

## Append below (date, finding, film)
- Oct 13 2026, slide-friend 30s (3 takes, Nautilus, 9:16): 10-shot dialogue 30s held every line in all 3 takes and cuts within 0.5s of the timecodes. A laptop a character closes on camera grew a lid logo in 3 of 3 despite "bare brushed grey metal"; plan an inpaint. "Faded cornflower-blue" cardigan rendered teal 3 of 3. Recurring background characters at a meeting table got duplicated (two Toms) or recast (Tom as a white man) in 2 of 3; name the table count and repeat each returning person's identity clause in the meeting shot. A soda can close-up always prints a garbled label.


Twelve renders of the same three prompts (Seedance 2.5 v4 to v6, Veo 3.1, MiniMax, Seedance Mini) all read as slop to the project owner, and no register change (shorter lines, pauses, enthusiasm, product on screen) moved it. The shared factor was the premise: a person at their workplace, a lit generic app, one sentence to someone off camera. That is the stock AI-testimonial template and every model renders it as such. Faces in MCU for ten of fifteen seconds also maximise the uncanny surface. Running the project owner’s STMG loop (im-not-creative skill: Steal, Twist, Mix, Granny) on the premise, not the prompt, produced hands-and-object-led clips (diary into a box of diaries, muddy glove on a big button, two tags one scanner) that transcribed clean, kept Base44 inside five seconds and dropped the slop surface. Rule: before writing the sentence, the premise must pass the Granny test with the sound off and an object, not a face, must carry the story for the first ten seconds. Workwear still grows logos (a "plain dark green fleece with no print" came back navy with a chest patch) and "the side of his grin" still turns the head to the lens; write the chest blank and keep the face out of the shot framing.
- Oct 30 2026, Pantry dinner Test 09B (Studio ugc_factory, Seedance 2.5, 30 s 9:16, Selfie preset, one app screenshot in the Product slot, no character image): the house format split into Studio's three fields (scene text, shots with "Maya, <delivery>, says her next line here" placeholders, lines only in the Dialogue field) landed all 6 lines in order with no doubled reads; first word 0.90 s, brand 4.24 s, "nothing is spoken from 0:22 to 0:30" held. A self-shot down view written as "she holds the filming phone in her right hand pointed down at the app phone in her left, her chin and mouth at the top edge" rendered as a true down shot 1 of 1 and reproduced the attached UI legibly. But the screen stayed static under two visible taps: "the button changes after the touch" is not enough; write the before and after screen states as two sentences or plan the composite. Consecutive shots written as "same frame" render as one continuous take (no cut), so only 4 of 6 written cuts exist; harmless here. A phone lifted fast reads as a green striped tube in 1 fps stills; check at 4 fps before calling it an invented prop. "She picks the phone up and glances down at it" became a screen-to-lens product pose; say "screen toward her".
- Oct 30 2026, Pantry Test 09B v2 (Studio ugc_factory): Studio's gateway now pre-checks speech density per shot and refuses before rendering, no charge: "Shot 3 contains 19 words plus two distinct screen interactions in five seconds. Allow approximately 7–8 seconds for that shot or shorten its dialogue." It had folded a 14-word line from a 4 s shot into the following 5 s device shot. Keep any shot with a UI interaction at 6 s or more and its line under about 10 words, and keep every talking shot under about 3 words per second, or the run is refused. Also: the UGC factory form is a live shared draft per workspace; a second agent or person using the same tool overwrites fields, drops the Product image and re-renders the DOM mid-fill. Fill all three fields, re-attach the image and verify every field by script in the same pass as pressing Run.
- Oct 30 2026, Pantry Test 09B v2 take: writing the two screen states as sentences ("When the thumb lifts, the screen has changed to a recipe page with one large pale-yellow button") rendered a real UI response after the tap 1 of 1 (the second state, "turns dark green", did not). "Screen toward her" removed the show-to-lens pose. Repeating the light state inside shots 6 and 7 ("same dim window and under-shelf light as shot 5") held the time jump to the end (v1 had brightened the window). But a 6 s opening shot with a 16-word line came back with the first word at 1.9 s and a doubled opener ("Ugh, I hate. I hate…"), pushing Base44 to 9.2 s; keep the opening shot at 5 s and the first line at 12 words or fewer so the model has no room to pad. "No music" twice (SOUND and DO NOT) did not stop a tonal bed on the Studio Selfie preset: the 25–30 s tail showed the same persistent tonal peaks as v1's piano bed. Plan a stem-separation pass in post or write the soundscape positively without the word music.
- Oct 30 2026, Pantry Test 09B v3 (two takes, same prompt and seed 1729, Studio ugc_factory): same seed did not give the same film; framing, light level and the opener differed, so a seed is not a consistency lock on this route. "She holds the filming phone in her right hand pointed down at the app phone" rendered the filming phone's own camera interface (red shutter, gallery thumbnail, flip icon) across the bottom of the down shot in 1 of 2; write the down shot without naming the filming phone and state positively that the picture holds only the phone, her hand, her chin and the board. The opener stuttered ("I hate. I hate…") in 2 of 4 takes even with "repeat, restart or stutter a line" in DO NOT and a 5 s opener; "Ugh" is the fragile word. First word landed at 1.46 s in both takes despite "her first word is heard at 0:00"; budget 1.5 s of silence at the head on this preset. Removing the word music and writing the room sound positively lowered but did not clearly remove the tonal bed (18 and 31 persistent peaks vs 26 to 39 before). Cut-time accuracy was the best yet: 4.92/10.00/15.46/20.00 against 5/10/16/20.
- Oct 30 2026, Pantry Test 09B v4 (Studio ugc_factory, Selfie): writing the down shot as "a handheld view straight down onto the black phone in her left hand… The picture holds only the phone, her hand, her chin and the board", with no mention of the filming phone, removed the camera-interface overlay 1 of 1 and still rendered the UI response. The opener is the unstable beat on this preset: across four takes the first word landed at 0.90, 1.88, 1.46 and 2.82 s, with a stutter in two and a dropped first word in one; a hard first word ("Dinner.") was simply trimmed. Plan the first 1.5 to 3 s as silent chewing or cut the head in the edit; do not spend runs on it. "Screen toward her" held in 2 of 3 takes, then the screen-to-lens product pose came back; treat shot 2 as a 1-in-3 risk too. Shots from 10 s on (down shot, theft, time jump, bowl look) landed in 4 of 4 takes with cuts within 0.5 s, so a multi-take assembly at the written cut points is the reliable path. Whisper printed "I'm sorry" at 29.5 s on a half second measuring −44 dBFS: a hallucination, check level before believing a tail word.
- Oct 30 2026, UGC Engine V1 variations: six identical r2 briefs with only the hook changed, sent headless through Studio's gateway_video (no preset, no seed), recast the presenter in 4 of 6 ("Asian American woman, 31, light warm skin" came back as a visibly different woman) while both Studio UGC-preset runs with seed 1729 held her. For a series with one creator, use the preset form with a fixed seed, not the headless tool. The Studio brief check (speech budget) refused a brief twice that it had accepted earlier the same evening; moving the off-screen line on camera and trimming two silent shots by a second each got it through. Studio's UGC factory draft is shared per user across sessions: another agent editing the form between presses changed what Run submitted. Kling 4 on the same brief (ElevenLabs route, 30 s) kept all lines and beats but ignored the casting line and merged mid-film cuts; Gemini Omni 1.1 gave the most natural read but caps at 10 s.
- Oct 30 2026, Pantry Test 09B v5 (Studio ugc_factory, Selfie, seed 1729): restoring the opener text that had produced the fastest start (v1's "already chewing… talks while finishing the bite, wipes a seed off her lip with her thumb" plus the linter's hoist sentence) gave a clean, unstuttered opener; the first word still landed at 2.26 s. "The plain black back of the phone faces the camera" held the phone away from the lens 1 of 1 after "screen toward her" had failed 1 of 3. With v4's down-shot wording the device shot stayed clean and the UI responded again. Six takes: shots from 10 s on landed 6 of 6; the opener was clean in 3 of 6; expect 1.5 to 3 s of silent head on this preset and trim it in the edit.
