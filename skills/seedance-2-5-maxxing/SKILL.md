---
name: seedance-2-5-maxxing
description: "Create, revise and diagnose Seedance 2.5 videos, ads, films, plates, teasers, episodes and pasteable video prompts, including Base44, Superagent, Base Code, Builder and Barrie marketing. Use for briefs, scripts, reference recreations, casting drift, missing dialogue and render QA. Chains Camera Language, Eye Candy, AI Acting, performance/lip-sync, applicable brand rules and composition skills; produces a timecoded prompt, separate build sheet, lint and rendered-media review. For UGC Engine, apply its production standard first: front-camera talking heads, early spoken Base44, actual app on an actor-held device, real interactive cutaways, clean eye areas, music and optimistic editing. UGC Engine uses Image Bible as written direction and attaches only actual story-app visuals; other formats follow their explicit look requirements."
---

# Seedance 2.5 maxxing

Plan a Seedance 2.5 film with clear, testable targets: timecodes hold, casting holds, every line lands, the look is competent documentary rather than AI gloss, and the story reads without any UI. This skill is the standing order the project owner used to give piece by piece ("use camera language and eyecandy", "use the ai acting skills", "full detailed Seedance 2.5 description", "apply the image bible", "stay on brand"). It runs all of them, in the right order, and ends with two files: a pasteable prompt and a build sheet.

This is a directing workflow, not a model preset. Use installed companion skills where available; see `references/skill-chain.md` for fallback guidance. Run the lint command from this skill’s folder.

Read `references/house-format.md` before writing any prompt. Read `references/seedance-lessons.md` before writing any shot. Everything else is loaded when its step calls for it.

## UGC Engine precedence

When running UGC Engine, read `ugc-engine/references/ugc-production-standard.md` before all layers. Its U01–U19 requirements override this skill's generic dark-screen, physical-mark, off-lens, object-led-opening and no-music defaults. Use iPhone front-camera talking heads, actual app references on a hand-held demonstration device in generation, real interactive cutaways, no invented facial blemishes, relevant music and upbeat editing. Use Image Bible and Location Bible descriptively throughout this chain; attach only actual story-app visuals. Do not upload Bible photos or prior/generated presenter frames. Apply the current standard's task-led acting, plausible ordinary camera and conversational cadence corrections. Verify the rendered media, not just the prompt.

## Why the pipeline exists

Seedance 2.5 attempts to render what it is told and improvises the rest, and its improvisation is stock footage: god rays, fireplaces, grinning friends, glossy skin, a slow push-in, a centered lamp. Short prose prompts produce that ("very ai slop", Sep 27 2026). Over-directed shot lists on the wrong tool produce burned-in labels and stiff reads. The house format is the middle: a full timecoded description that holds shot timing and casting while reading like a film treatment, with anti-slop lines that keep the picture real. The sibling skills supply the vocabulary the format is written in, and the build sheet keeps the editor-only material out of the model, because pasting notes into Seedance has rendered their labels on screen four times.

## Workflow

Run every step. For a single 5 to 10 s plate, steps 2, 5 and 6 shrink to a few lines each, but they still run.

### 1. Intake

Extract from the brief and the conversation: duration, aspect ratio, platform, who is in it, what product moment it proves, which claims are allowed (brief and product page only), references, the tool it will run on and its cost, and whether it joins an existing series (then its locked format wins: Barrie v7, job-moment Option B, Meta day v4, Base Code, It Just Worked v3; see `references/base44-rules-for-video.md`). Missing facts get the most cinematic sensible default, stated in one line in the build sheet. Default duration is 15 s; go to 30 s when the story needs it, never pad.

### 2. Brand layer (any Base44 piece)

Read `references/base44-rules-for-video.md`. It condenses the brand voice guide for spoken lines, the base44-motion-v1 rules that apply to live plates, the per-series locked formats, and how to describe unbranded props. Spoken lines obey the voice guide (builders, go live, no exclamation, specific over generic, the builder owns the verb). Claims come only from the brief or product page; anything else is flagged, not invented. Nothing brand-rendered goes in the prompt: lockups, end cards, UI copy and supers are composites. Barrie pieces follow the Barrie format exactly.

### 3. Story

Write a logline and one paragraph "why it isn't generic". Then the spine. the project owner’s rules, learned from takes she rejected:

- Show the problem. The character says the ask out loud (10 words or fewer for a 10 to 15 s piece). Riddles and callbacks-only endings read as "I don't get the stories at all".
- The payoff is a literal action or an arrival, never a state change. Seedance cannot render "the drywall is gone"; it renders Vic walking in through the door in the same vest.
- One idea per film. One pun or button line at most. Visuals carry the humor; keep the words out of the way (Barrie: under 25 spoken words in 15 s; the Dean 30 s carries 84 and is the ceiling).
- Structures that work: Pledge > Turn > Prestige for 10 to 15 s (plant, problem and ask, result as action); 10 hard-cut shots in 30 s with cutaways for a fast story; one locked frame returned to before and after for a gag. Base44 brand genres (presenter, parable, montage, manifesto) are in base44-motion-v1 `references/guidelines/00-overview.md` §4.
- Open cold on the first sound. Hoist the first spoken line into its own sentence ("The very first sound of the film, from frame 1, is X already talking") or it drops.

### 4. Look layer (image-bible)

Read `image-bible/references/style-guide.md` once per session. Pick the direction (A workplaces, B hands and making, C slow everyday, D outdoors, E direct flash, F styled) and translate it into the prompt's LOOK paragraph: motivated window or doorway light with real falloff, cream, olive, faded blue and credible skin, lived-in rooms, small purposeful gestures, 35 to 50 mm feel, subtle grain. Then add the anti-slop lines verbatim: "Competent documentary, not beautiful. Skin unretouched." plus the specifics of this world. Casting comes from the character bible (`marketing/output/video/references/character-bible/index.md`) or the Barrie lock, written positively with a stable hair, wardrobe or accessory anchor per person; never invent a facial scar, birthmark or eye-area blemish and repeated inside the shots where the face is visible.

### 5. Camera layer (camera-language)

Invoke `camera-language` (or read `camera-language/SKILL.md` and `references/engines.md` §Seedance). Produce the Continuity Bible (WORLD, IDENTITY vs STATE, LOOK, LIGHT side, CAMERA GRAMMAR, AXIS, NEVER) and the shot list (`# Size Angle Move Lens Dur Beat Cut`). House defaults for Seedance realism: one lens (35 mm, or 50 mm for cinematic realism), handheld on the shoulder with 2 to 3 mm sway or locked off, eye level, key from one side all film, nobody looks at the lens unless the format says so, one camera move per shot at most and usually none. Keep IDENTITY verbatim and STATE per shot; this is what stops the renderer from recasting when a tote moves.

### 6. Dynamics layer (eye-candy)

Invoke `eye-candy` (or read `eye-candy/SKILL.md`). Write the visual thesis in one sentence, the restraint budget (1 signature, 1 join grammar, 1 exception per 15 to 30 s), the Cut Map with exact Eyecandy technique names, the joins with their tier, and two or three GIF references from `references/library/`. Seedance specifics: an in-shot join is written as mechanics on a named surface in each world; never ask it to hold an object in the same frame position across a world change (the phone floated in mid-air). Tier B joins get an EDIT line. Loud devices are spent once, at the turn. The thesis, Cut Map, joins and references live in the build sheet, never in the prompt.

### 7. Performance layer (ai-acting-director and ai-video-talking-shots)

Read `ai-acting-director/SKILL.md` for every human beat: trigger → interpretation → attempt → visible consequence, and a beat table (Beat | Stimulus | Observable response | Line | State at cut) in the build sheet. Show the attempt to manage the emotion, not the emotion. One eyeline target per person. For anyone who speaks, invoke `anthropic-skills:ai-video-talking-shots`: a state card independent of the dialogue, the line re-punctuated (one repair at most), delivery one notch under the text, three involuntary behaviors, gaze off lens, and its kill list folded into DELIVERY and DO NOT. For Seedance, convert involuntary behavior into timed beats inside the shot text ("0:04 gaze break") rather than prose. Only the people in frame with visible mouths speak; an unseen speaker's line gets lip-synced onto whoever is in frame.

### 7b. Motion graphics branch (copycat, image-copycat, the motion study)

Runs alongside steps 5 to 7 whenever the piece has a composite (device screen, bubble, card, prompt box, end card, supers), copies a reference animation, or derives a post from one of the nine Base44 films. Read `references/motion-graphics-branch.md`. Seedance only supplies the plate (dark, white or green screen with four tracker marks); the graphic is built with the Codex `copycat` skill (source-frame editing by default, `copycat2` when fidelity verification is asked for), Base44-native elements come through `image-copycat` and the measured recipes of the Base44 motion study (`audit/effective-guidance.md` first), and the result is written into the build sheet's composite plan with its source segment, cadence, locked elements and fonts. Measure the motion, never eyeball it.

### 8. Write the prompt

Follow `references/house-format.md` section by section: header, THE STORY, WHAT IS IN FRAME, THE VOICES, THE PEOPLE, THE LOOK IDENTICAL IN ALL SHOTS, THE N SHOTS with `0:00 to 0:05` timecodes and dialogue under each shot, DELIVERY, SOUND, DO NOT. Plain text, no markdown, no digits in shot labels other than the numbering and timecodes, one pasteable file per film named `<slug>-seedance.txt`. **Use the 4,500-character house budget**; the linter fails above it, so write tight from the first draft: one identity clause per face shot, one line per secondary person, DO NOT as behaviors and locks only. Then run:

```bash
python3 scripts/lint_prompt.py <file.txt> --duration 30
```

Fix every error and read every warning. The linter catches slop vocabulary, negated props, trademark words, markdown leaks, timecode gaps, missing "English", "tripod", and speech density.

### 9. Write the build sheet

`<slug>-build-sheet.md`, from `assets/templates/build-sheet-template.md`: logline and why it isn't generic, visual thesis and budget, Continuity Bible, Cut Map, joins, acting table, Eyecandy references, edit notes (music, composites, the one lever), render plan (tool, cost, aspect, reference image, split point if the single run collapses), and "what to check in the render". The build sheet is for people and the editor; the model never sees it.

### 10. Render plan and QA

`references/anti-slop-and-qa.md` has the pre-flight list and the post-render checks. Render through the tool the brief names (Provider checks are in `references/skill-chain.md`); quote the credit cost and get an explicit approve for every run. On return: ffprobe the duration, transcribe every take (mlx-whisper in a venv, never guess from levels), measure cut times against the written timecodes, check casting against the face reference, hair and wardrobe, check the first line and the payoff, QA with the sound off for ad grammar (lens gaze, end smile, push-in, clean skin). Fix with the smallest change, re-run one plate not all, and append any new durable finding to `references/seedance-lessons.md` so the next film starts ahead.

## Output

Always these three things, in this order:

1. `<slug>-seedance.txt`: the prompt only, pasteable, plain text. One file per film; superseded versions move to an `archive/` folder so nothing wrong can be pasted.
2. `<slug>-build-sheet.md`: everything else.
3. A short note in chat: logline, duration and shot count, spoken word count, the tool and cost, and the one risk to watch in the take.

When the request is a review of an existing prompt or take, deliver the diagnosis as beat → what the viewer perceives → the fix, then the corrected prompt file.

## Decision rules

- **the project owner’s decisions beat every rule here.** When she sets a format for a series, write in it; when she rejects a treatment, do not bring it back. Her standing decisions are in `references/base44-rules-for-video.md` and base44-motion-v1 `references/decisions.md`.
- **Positive over negative.** A negated noun is still a token: "no hat" grew a beanie twice, "imaginary cowboy hat" rendered the hat four times. Describe the uncovered head, the empty hand, the plain polo. DO NOT holds a few behaviors and continuity locks, not a list of props.
- **Dark screens, blank surfaces, no text.** Seedance misspells everything and invents graphics when a screen is lit or a logo is mentioned. Phones stay dark and are heard; laptops are "bare brushed grey metal" lids or white screens for composite; signage is out of focus; every piece of brand type is a composite.
- **Timecodes hold only in the house format.** Prose asks for "about 5 seconds" are ignored; a 3-shot 10 s prose clip comes back in equal thirds. Write `0:05 to 0:10` and keep the structure.
- **Repeat identity inside the shots.** Once in THE PEOPLE is not enough; the face shots restate the hair, the accessory and the garment. Put the hero first when two people share a prompt and keep the second person minimal.
- **Budget the words.** Speech above roughly 2.8 words per second of film rushes the read and pushes the last beat off the end. Cut the script before you speed anything up.
- **4,500 characters is the ceiling for the pasteable description.** Every film, every length. Cut adjectives, set dressing and repeated prohibitions first; never cut timecodes, dialogue, the identity clause or the anti-slop lines to fit.
- **One file to paste.** Never paste a markdown script, notes, or super labels into the model. Never attach a logo input you do not want rendered; tell the operator to clear it.
- **Payoff needs its own time.** In a 30 s single run the model spreads its budget evenly and the last two beats collapse into one generic shot; give the payoff a full shot and, if it keeps collapsing, render it as its own clip or split the film at a named second.
- **Flag, do not invent.** Real brand names, product claims not in the brief, and features not on the product page go to the project owner or claim-checker before the render.

## Reference files

- `references/house-format.md`: the prompt template, section rules, word budgets, two worked exemplars.
- `references/skill-chain.md`: where every sibling skill lives, what to take from it, the order of precedence, tools and model ids.
- `references/seedance-lessons.md`: every durable Seedance 2.5 finding from Sep 2026 onward, grouped. Append to it.
- `references/base44-rules-for-video.md`: brand voice for spoken lines, motion-v1 rules for plates, locked series formats, filter-safe wording.
- `references/anti-slop-and-qa.md`: pre-render lint and post-render QA checklists, the iteration rules.
- `references/motion-graphics-branch.md`: copycat, copycat2, image-copycat and the Base44 motion study: paths, when the branch runs, how a graphic is measured, built and married to the plate.
- `assets/templates/`: the Dean 30 s (10 shots, dialogue) and The Route 30 s (12 shots, ensemble) prompts as exemplars; the build-sheet template.
- `scripts/lint_prompt.py`: static checks on a prompt file.
- `evals/evals.json`: three test briefs.
