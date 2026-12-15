---
name: superagent-capture
description: Use when the user says Superagent Capture, Superagent Capture skill, or $superagent-capture. Create Base44 Superagent video inserts, UGC product flows and prototype walkthroughs with the reusable Superagent Capture studio. Automatically use for Superagent videos, scripts, storyboards, prompting shots and demos even when not named. Use the approved story-person welcome screen with Base 1, match-cut into preparation, reuse captured Copycat modules, change story content, and append the user's default Superagent UGC ending. Distinct from regular Base44 app-builder PromptCapture and from creating a live agent.
---

## Portable installation

The code, slots, timings, portrait validation and isolated project generator are included. Source footage, private opening screenshot, exports and ending masters are external. After creating a project, follow [MEDIA.md](assets/studio/MEDIA.md) in the copy before preview or rendering. Historical reference checks describe the original studio. Reverify your own inputs.

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# Superagent Capture

Use this dedicated studio for Base44 Superagent. The user requested the same modular logic as PromptCapture, retaining Superagent's own design and flows. The working template is `assets/studio/`; do not substitute the builder interface or recreate an approximate UI from scratch.

Read [library.json](references/library.json) and the studio's [brief contract](assets/studio/references/brief-contract.md). The baseline is the user-selected [Superagent film](https://www.youtube.com/watch?v=nzx7rbeZqMQ), all product shots after 0:17, plus four supplied screenshots. Read [the approved opening rule](references/opening-flow.md) before building any new story flow. It establishes the depicted marketing UI, not current live product capabilities. Nine observed modules (530 selected source frames at 24 fps, 960 × 540) plus the approved 144-frame mobile opening. The first product frame is 17.416667 seconds.

## Invocation and reuse

The user named this **Superagent Capture** on 2026-12-11. Recognize “Superagent Capture”, “Superagent Capture skill”, and `$superagent-capture`, case-insensitively. “Superagent PromptCapture” and `$superagent-promptcapture` remain legacy aliases for this same tool.

Use it the same way as canonical PromptCapture: reuse the saved studio and modular flows, make an isolated story project, substitute the current script's content, preview/verify, and render or integrate the selected shots into the requested video. A call to this skill means execute the relevant work, not merely explain the workflow or rebuild the tool. Keep automatic use for relevant Superagent shots and the saved ending for every complete Superagent UGC. Honor the requested scope; naming the skill alone does not authorize a new unrelated video, publication, or live agent action.

## Start a story project

Author the current script's coherent story brief first, using its person, agent, prompt, tasks and outcome. Preserve supplied exact copy. Work in a copy; never change the installed template for one campaign.

```sh
python3 /absolute/skill/scripts/new-project.py --output /absolute/task/work/superagent --brief /absolute/story-brief.json
# Only to inspect the explicit test story:
python3 /absolute/skill/scripts/new-project.py --output /absolute/task/work/superagent --example
python3 /absolute/task/work/superagent/scripts/server.py 4187
```

Open http://127.0.0.1:4187. The server binds locally. It needs Python/Pillow/NumPy, FFmpeg, Node/Playwright with Chrome for the approved opening and macOS Arial (or explicit licensed font paths). See the template README for portable setup. First launch extracts a regenerable ~110 MB cache; the installed package stays compact.

The studio supports module selection, presets, text replacement, source/result comparison, playback/scrubbing, ordering/removal, brief import/export, format/framing/audio choices and MP4 export. Each render saves exact content, complete source/output frame mapping and checks. It never connects accounts, runs a real agent, sends messages, or calls a hidden model service.

## Approved opening — 11 December 2026

Start **each story’s Superagent product flow** once with the approved supplied mobile welcome screen, before the selected task modules. Change the greeting name and entered prompt to the current person, situation and desired outcome. The model control is always the PromptCapture **Base 1** mark, label and chevron; never show the source screenshot’s model identifier. Use the installed `opening` module, then continue to the relevant story modules. This is the start of the product flow, not necessarily frame zero of the entire ad or its UGC hook.

The approved 6-second opening at 24 fps is: welcome 0–15; type 16–63; read 64–87; circle-tap submit 88–91; match-cut zoom 92–103; original preparation frames 469–493 at opening frames 104–128; hold source 493 at 129–143. Preserve the complete source-screen layout, backdrop, mascot and composer geometry. The front-on zoom matches the mascot’s screen position/scale into the original preparation animation; do not substitute a generic spinner or regenerate the animation. The earlier source “Connected…” and “Amplified…” phases are not part of this approved opener. Reduced motion uses a direct cut instead of the zoom; it retains native source preparation.

`content.openingName` and `content.openingPrompt` are required; never inherit Camille, Miles or Maya for an unrelated story. Fit the name at its approved size and the prompt within two lines; shorten unsuitable copy explicitly rather than truncate or shrink. `includeOpening` defaults true for `ugc` and `prototype`, false for standalone `insert`. Explicit `opening` in a sequence is deduplicated and moved first. A whole-flow export may omit it only with `includeOpening:false, openingOwner:"parent"`, recording that the parent edit supplies it once. Do not repeat this six-second opening before every small insert in the same story. New requested setup is `opening → agent-card → connections`; the three-stage `activation` module remains available only when deliberately selected. Historical specifically requested original setup remains `legacy-setup`, with its original declared ranges; do not silently rewrite old edit evidence.

The opening is a source-screen reconstruction, with Geist replacement text and authored timing, **not an original video shot or verified original font**. Preparation keeps real source pixels, cropped/magnified 2.7×, with an authored hold and feather on empty outer edges. The graphic join is an approved approximate mascot match, not identical artwork. `opening/preview.js` is the approved canvas implementation. Its screenshot, 25 source frames, pinned GSAP/Lenis and licensed Geist fonts travel with isolated projects. Portrait flows containing the opening render at 1080 × 1920; other source modules are fitted/upscaled from 960 × 540, not newly native HD. Desktop/square fit the approved portrait composition intact; a native desktop adaptation needs its own inspected source.

Source/result review shows the unmodified screenshot before the cut and original preparation frames afterward. Keep source-image provenance separate from video time: opening frames 0–103 have `sourceFrame:null`; 104–128 map to 469–493; 129–143 map repeatedly to 493. `timebase:authored-opening-v1` and per-frame phase make this explicit. The final edit must show all 144 opening frames in order once at its declared product-flow start; an explicit timing adaptation needs new review.

The opening asset is silent. The ending still excludes every source-audio stream, removed “Just imagine…” line/caption and audio tail. Preserve the newer final-mix rule: the **ad’s own approved audio** continues through the ending, including its natural CTA if present. The opening approval does not restore source-ending sound or mute the final ad’s own mix.

Validate the story identity, exact Base 1 control, readable prompt, tap/zoom/preparation join, 144-frame mapping and final sequence placement. For each complete UGC variant, check the actual final EDL and decoded evidence, not merely a rendered source asset. No new universal approval gate is introduced; this opening was approved by the user on 2026-12-11.

## Choose modules

| Module ID | Use | Story substitution |
|---|---|---|
| `opening` | Required start of each story product flow | Current person and task prompt; fixed Base 1 |
| `activation` | Optional original three-stage preparation | Three loading messages |
| `agent-card` | Select an agent | Name/status |
| `connections` | Greet, prompt, connect tools | Greeting, prompt, reply; source integration cards stay |
| `files` | Add files | Prompt only; source thumbnails stay |
| `context-montage` | Show work context | Source-only campaign artwork; needs a replacement pass for a different story |
| `agent-call` | Join a call | Agent name; full source retains original people |
| `script-result` | Return an artifact | Heading, body, summary, attachment, actions |
| `proactive-message` | Proactively follow up | Agent name, greeting, message |
| `ending` | Default UGC close | Clean portrait collage → mascots → Base44 |

Eight modules have 21 supported text slots, including the two required opening fields. The montage and ending have no text controls. Select only modules needed for the story. Do not present original participants or unrelated source documents as the new person's assets; omit those modules until their imagery is adapted when the brief requires it. Omitted fields retain source copy: review remaining labels for context.

Use the approved opening first for each story. A new full `setup` flow is `opening` → `agent-card` → `connections`; other story flows also begin with `opening`. Legacy explicitly requested source-only setup retains `activation` → `agent-card` → `connections` under `legacy-setup`. Check actual final EDL coverage and encoded readability for all required modules. See [requested-flow coverage](../ugc-engine/references/requested-flow-coverage.md). Preserve story/task state across transitions. The source result is a script artifact, not the builder's app reveal. A distinct app displayed as a result needs the actual story-specific App Design Library prototype, built beforehand and labeled as a new follow-on state.

## Default ending for every Superagent UGC

The user selected the ending from the product/mascot collage in their screenshot through the final Base44 logo. The landscape source spans **1385–1487 inclusive**, **57.708333–62.000 seconds**, **103 frames / 4.291667 seconds at 24 fps**.

End each complete ad once with the 103-frame Superagent module at 24 fps. Use the clean portrait edit below for vertical ads. The landscape master covers frames 1385–1487. The canonical ending asset contains no source voice, music, SFX, audio tail or captions for the removed “Just imagine…” line. Always layer the ad’s own approved story audio bed continuously through the entire end card. The natural presenter CTA may continue over the ending at native speed and level; caption that actual speech without covering the composition. Do not stop the CTA or fade story music just because the ending picture starts. A short fade is allowed at the final output tail after the words. Legacy/imported settings cannot restore source ending audio. Do not append the regular Base44 outro. Verify the source asset has no audio stream, all 103 picture frames appear once and last, and the final ad carries only its own approved audio across the ending.

Keep `kind: "ugc"` and `includeEnding: true` for complete UGCs. The engine appends the ending once and locks it last. Individual inserts may omit it if the parent edit appends it once. Follow the relevant frame map for motion, logo, colors and content. Exclude all source ending audio and removed-source-line captions; do not replace it with an invented CTA. Current explicit user direction can override this default. Use the approved source-pixel portrait reflow for new vertical ads. Keep square/desktop and explicitly requested legacy fits intact; do not invent another crop or layout.

## Apply Copycat faithfully

The user explicitly requested Copycat. Read `../copycat/SKILL.md` when extending captures. This template uses **decoded source-frame editing**, not a fresh geometric simulation. Reuse source video, timing map and measured per-frame text tracks. All selected frames retain the source camera motion, mascot art, pointer, texture and cut cadence.

Only supported glyph strips are patched. Arial is a measured substitute; original font identity is unverified. Texture fill inside edited strips can differ locally. Do not claim pixel identity or native font/source editing. Show the actual source beside the result, including moving comparisons and dense transition frames. Mask checks support but do not establish visual fidelity.

Honor source geometry, cropping, hierarchy and spacing. Overlong copy must fail clearly or receive a verified reflow/timing adaptation; do not silently shrink or truncate. The phone reference is a close-up that crops its final line. The approved opening reconstructs the supplied native mobile screen; other portrait modules fit the source footage and are not native mobile reconstructions.

Read Camera Language and Eye Candy for video direction: retain observed front-on UI, source moves, action cuts and cursor continuity. Cut clearly into/out of inserts and allow results to read within the wider edit. Do not add arbitrary zooms, optical flow or the builder's 12 fps cadence. Captured pointers stay; newly authored desktop pointers use approved Tahoe assets and native mobile interactions use circle taps. No standalone angled typing.

The capture asset’s default audio is silent; the final editor layers the ad’s own approved audio through the ending. Optional source audio applies only to original non-opening, non-ending modules; the ending stays silent in every mode, including legacy `audio: "ending"` briefs. For new portrait ads use `assets/studio/assets/superagent-ending-mobile-silent.mp4`; retain `assets/studio/assets/superagent-ending-silent.mp4` for landscape/source or explicit legacy use. Its adjacent JSON records provenance and verification. Requested typing audio uses the canonical PromptCapture licensed recording, aligned to actual typing; never synthetic typing sounds. Read performance/photography skills when the wider video actually needs actors or photographic generation.

## Render and verify

```sh
python3 /absolute/project/scripts/engine.py --brief /absolute/project/brief.json --out /absolute/task/outputs/superagent-insert.mp4
```

Check every changed field through its full visibility interval, first/last frames, pointer, wrap/clipping and joins. Inspect every changed encoded frame for retained source glyphs, vertical fill streaks, seams and corrupted adjacent icons; a mask/fit PASS does not establish visual approval. Include dense motion and OCR-dropout frames, not only first/middle/last samples. The installed tracked-text repair has baseline/all-slot regression evidence; regenerating archived tracks requires the same visual checks. Inspect the encoded video and source/result comparisons. Verify dimensions, 24 fps, frame count/duration and full decode. An ending-only source MP4 must have no audio stream. In the complete ad, verify continuous approved story audio through the ending, any natural CTA and its captions, and absence of all source ending audio/removed-line captions. Do not test the final mix for total silence. Verify the encoded result, not just a mute setting. Use [ending audio verification](references/ending-audio-contract.md) and its isolated regression test to check the two audio layers. Review the saved exact brief and frame map. The source is 960 × 540, not native HD; upscaling does not add source detail.

For a native clickable product prototype, code observed states with meaningful task controls/back/close/state retention, one inspected composition per screen. Label custom follow-on states. Use pinned GSAP/Lenis appropriately, retain resting geometry, keyboard/focus, natural touch and reduced motion. The existing studio is an interactive flow editor and preview, not that live product prototype. Missing states require [capture-workflow.md](references/capture-workflow.md), not invented functionality.

Route regular builder shots to `../promptcapture/SKILL.md`. Mixed videos keep separate product surfaces. The user need not name this skill for a Superagent prompting/demo shot or UGC ending.

Follow the current user’s sharing instructions. Keep sources and working archives restricted. Record verification and provenance separately from the export.

## Clean portrait ending

Use the current studio master `assets/studio/assets/superagent-ending-mobile-silent.mp4` for vertical ads. Refresh older project copies from this skill. The default `mobile_reflow` uses the approved full-screen 1080 × 1920 adaptation at 24 fps, with 103 frames and no audio stream. Keep the ad’s own audio and spoken captions going over the ending. Keep captions clear of the art.

- Exclude the blue “BRIEF # / PROJECT / CAMPAIGN” table. On zero-based frames 24–48 the clean background from frame 23 replaces only [696,1164,894,1276) in pixel coordinates. Preserve “Done”, the orange agent below it and all other collage elements.
- Keep the scattered-agent flicker at frame 49. Hard cut on frame 50 to the original seven-agent row at source-module frame 54. Keep the original glyph shuffle into Base44. Lock scale at 872/410 and map source center (480,270) to (540,960) throughout the transition. Fill the portrait edges with the source background. Never zoom the logo, redraw it, or add an extra end card.
- Use source-module frames 0–49, then 54–102, then hold 102 for four extra frames. The adjacent JSON and `superagent-ending-mobile-frames.json` describe each frame. Preserve the landscape master for desktop, square and an explicitly requested historical `legacy_fit` only.
- Studio checks the encoded portrait ending automatically. For an externally assembled ad run `python3 assets/studio/scripts/mobile_ending.py /path/to/final.mp4` from the skill root. Block delivery on a master mismatch, table remnants, lost neighbouring art or altered shuffle. Check the final audio separately.
